import os
import json
from flask import Flask, render_template, jsonify, request
from elasticsearch import Elasticsearch
import logging
from dotenv import load_dotenv

# Load environment variables from the root .env file
# Root is one level up from the json-viewer directory
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Elasticsearch Connection using environment variables
ES_HOST = os.getenv("ES_HOST", "http://139.28.47.17:9908")
ES_USER = os.getenv("ES_USER", "elastic")
ES_PASSWORD = os.getenv("ES_PASSWORD", "elasticpassword")
ES_VERIFY = os.getenv("ES_VERIFY_CERTS", "False").lower() == "true"

ES_CLIENT = Elasticsearch(
    ES_HOST,
    basic_auth=(ES_USER, ES_PASSWORD),
    verify_certs=ES_VERIFY,
    request_timeout=30
)

# Paths to the JSON files
RESULTS_FILE = os.path.join(os.path.dirname(__file__), '..', 'test', 'rule_results.json')
ERRORS_FILE = os.path.join(os.path.dirname(__file__), '..', 'test', 'errors.json')

def load_data():
    results = {}
    errors = {}
    if os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE, 'r') as f:
            results = json.load(f)
    if os.path.exists(ERRORS_FILE):
        with open(ERRORS_FILE, 'r') as f:
            errors = json.load(f)
    return results, errors

def process_rules():
    results, errors = load_data()
    all_rules = []
    base_rules_dir = os.path.join(os.path.dirname(__file__), '..', 'rules')
    
    for rule_path, info in results.items():
        parts = rule_path.split('\\')
        category = parts[0] if len(parts) > 1 else "Unknown"
        name = parts[-1]
        nist_id_parts = name.split('-', 2)
        nist_id = f"{nist_id_parts[0]}-{nist_id_parts[1]}" if len(nist_id_parts) > 1 else "N/A"
        
        esql_content = ""
        full_esql_path = os.path.join(base_rules_dir, rule_path)
        if os.path.exists(full_esql_path):
            try:
                with open(full_esql_path, 'r', encoding='utf-8') as f:
                    esql_content = f.read()
            except: pass
                
        all_rules.append({
            "path": rule_path,
            "category": category,
            "name": name,
            "nist_id": nist_id,
            "status": "success" if rule_path not in errors else "error",
            "count": info.get("count", 0),
            "execution_time": info.get("execution_time", ""),
            "data": info.get("data", []),
            "error_msg": errors.get(rule_path, {}).get("error", "") if rule_path in errors else "",
            "esql": esql_content
        })
    return all_rules

@app.route('/')
def index():
    rules = process_rules()
    stats = {
        "total": len(rules),
        "success": len([r for r in rules if r['status'] == 'success' and not r['error_msg']]),
        "error": len([r for r in rules if r['status'] == 'error' or r['error_msg']]),
        "with_data": len([r for r in rules if r['count'] > 0])
    }
    cat_stats = {}
    for r in rules:
        cat = r['category']
        if cat not in cat_stats:
            cat_stats[cat] = {"total": 0, "hits": 0, "errors": 0}
        cat_stats[cat]["total"] += 1
        cat_stats[cat]["hits"] += r['count']
        if r['status'] == 'error' or r['error_msg']:
            cat_stats[cat]["errors"] += 1
    top_rules = sorted([r for r in rules if r['count'] > 0], key=lambda x: x['count'], reverse=True)[:10]
    categories = {}
    for r in rules:
        if r['category'] not in categories:
            categories[r['category']] = []
        categories[r['category']].append(r)
    return render_template('index.html', categories=categories, stats=stats, cat_stats=cat_stats, top_rules=top_rules)

@app.route('/api/query', methods=['POST'])
def execute_raw_query():
    query = request.json.get('query', '')
    if "LIMIT" not in query.upper():
        query += " | LIMIT 100"
    try:
        response = ES_CLIENT.esql.query(query=query)
        columns = [col['name'] for col in response['columns']]
        data = [dict(zip(columns, row)) for row in response['values']]
        return jsonify({"status": "success", "data": data})
    except Exception as e:
        app.logger.error(f"ESQL Query Error: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 400

@app.route('/api/event/full', methods=['POST'])
def fetch_full_event():
    data = request.json
    timestamp = data.get('@timestamp')
    host = data.get('host.name')
    must_filters = []
    if timestamp:
        must_filters.append({"term": {"@timestamp": timestamp}})
    if host:
        must_filters.append({"term": {"host.name": host}})
    if not must_filters:
        return jsonify({"status": "fallback", "full_log": data})
    try:
        res = ES_CLIENT.search(index="updive-*", query={"bool": {"must": must_filters}}, size=1)
        if res['hits']['total']['value'] > 0:
            return jsonify({"status": "success", "full_log": res['hits']['hits'][0]['_source']})
        else:
            return jsonify({"status": "fallback", "full_log": data})
    except Exception as e:
        app.logger.error(f"Full Event Fetch Error: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "True").lower() == "true"
    app.run(debug=debug, port=port)
