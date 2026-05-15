import urllib.request
import json
from datetime import datetime, timedelta

def get_gold_price_1y():
    url = "https://koreagoldx.co.kr/api/price/chart/list"
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    payload = {
        "srchDt": "1Y",
        "type": "Au",
        "dataDateStart": start_date.strftime("%Y.%m.%d"),
        "dataDateEnd": end_date.strftime("%Y.%m.%d")
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={
        'User-Agent': 'Mozilla/5.0',
        'Content-Type': 'application/json; charset=utf-8',
        'Accept': 'application/json'
    }, method='POST')
    
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            gold_list = res_data.get('list', [])
            print(f"Succefully retrieved {len(gold_list)} records.")
            if gold_list:
                print("Latest record:", gold_list[0])
                print("Oldest record:", gold_list[-1])
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    get_gold_price_1y()
