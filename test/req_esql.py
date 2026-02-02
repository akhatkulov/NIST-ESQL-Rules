import os
import json
import pandas as pd
from elasticsearch import Elasticsearch
from datetime import datetime

# 1. Elasticsearch ulanish sozlamalari
ES_HOST = "http://139.28.47.17:9908"
ES_USER = "elastic"
ES_PASS = "elasticpassword"

es = Elasticsearch(
    ES_HOST,
    basic_auth=(ES_USER, ES_PASS),
    verify_certs=True,
)

RULES_DIR = r"/home/me262/Desktop/Projects/NIST-ESQL-Rules/rules"
RESULTS_FILE = "rule_results.json"
ERRORS_FILE = "errors.json"

def run_esql_query(es_client, esql_query):
    """ES|QL so'rovini yuboradi va natijani JSON formatida qaytaradi."""
    try:
        response = es_client.esql.query(query=esql_query)
        
        # Natijalarni ustun nomlari bilan birlashtirish
        columns = [col['name'] for col in response['columns']]
        data = response['values']
        
        results = []
        for row in data:
            results.append(dict(zip(columns, row)))
        
        return {"status": "success", "data": results}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def main():
    all_results = {}
    all_errors = {}
    
    print(f"--- 🔍 NIST ESQL Qoidalarni tekshirish boshlandi ---")
    print(f"Katalog: {RULES_DIR}\n")
    
    # Barcha .esql fayllarni recursively qidirish
    for root, dirs, files in os.walk(RULES_DIR):
        for file in files:
            if file.endswith(".esql"):
                file_path = os.path.join(root, file)
                # Nisbiy yo'lni kalit sifatida ishlatamiz
                relative_path = os.path.relpath(file_path, RULES_DIR)
                
                print(f"⏳ Bajarilmoqda: {relative_path}...")
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        query_content = f.read().strip()
                    
                    if not query_content:
                        continue

                    # So'rovni yuborish
                    result = run_esql_query(es, query_content)
                    
                    if result["status"] == "success":
                        # Faqat natija bo'lsa saqlash yoki bo'sh bo'lsa ham statusni saqlash mumkin
                        # Hozircha bo'sh bo'lmagan natijalarni saqlaymiz
                        all_results[relative_path] = {
                            "execution_time": datetime.now().isoformat(),
                            "count": len(result["data"]),
                            "data": result["data"]
                        }
                        if result["data"]:
                            print(f"  ✅ {len(result['data'])} ta natija topildi.")
                        else:
                            print(f"  ℹ️ Natija yo'q.")
                            
                    else:
                        all_errors[relative_path] = {
                            "execution_time": datetime.now().isoformat(),
                            "error": result["message"]
                        }
                        print(f"  ❌ Xatolik: {result['message'][:100]}...")

                except Exception as e:
                    all_errors[relative_path] = {
                        "execution_time": datetime.now().isoformat(),
                        "error": f"Faylni o'qishda xatolik: {str(e)}"
                    }
                    print(f"  ❌ Fayl xatosi: {str(e)}")

    # Natijalarni JSON fayllarga yozish
    with open(RESULTS_FILE, "w", encoding='utf-8') as f:
        json.dump(all_results, f, indent=4, ensure_ascii=False)
    
    with open(ERRORS_FILE, "w", encoding='utf-8') as f:
        json.dump(all_errors, f, indent=4, ensure_ascii=False)

    print(f"\n" + "="*40)
    print(f"🏁 Tekshiruv yakunlandi!")
    print(f"📝 Natijalar saqlandi: {RESULTS_FILE}")
    print(f"⚠️ Xatoliklar saqlandi: {ERRORS_FILE}")
    print("="*40)

if __name__ == "__main__":
    main()
