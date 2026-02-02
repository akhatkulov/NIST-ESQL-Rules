import os
from elasticsearch import Elasticsearch

ES_HOST = "http://139.28.47.17:9908"
ES_USER = "elastic"
ES_PASS = "elasticpassword"

es = Elasticsearch(
    ES_HOST,
    basic_auth=(ES_USER, ES_PASS),
    verify_certs=True,
)

def check_columns(index):
    query = f"FROM {index} | LIMIT 1"
    try:
        response = es.esql.query(query=query)
        columns = [col['name'] for col in response['columns']]
        print(f"Columns for {index}: {columns}")
    except Exception as e:
        print(f"Error checking {index}: {e}")

if __name__ == "__main__":
    check_columns("winlogbeat-*")
    check_columns("auditbeat-*")
    check_columns("packetbeat-*")
    check_columns("filebeat-*")
