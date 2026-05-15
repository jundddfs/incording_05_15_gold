import urllib.request
import json
import csv
from datetime import datetime, timedelta

def extract_gold_price_1y():
    url = "https://koreagoldx.co.kr/api/price/chart/list"
    
    # 오늘 기준으로 1년 구하기
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    # POST 요청에 맞게 payload 구성
    payload = {
        "srchDt": "1Y",
        "type": "Au",
        "dataDateStart": start_date.strftime("%Y.%m.%d"),
        "dataDateEnd": end_date.strftime("%Y.%m.%d")
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)',
        'Content-Type': 'application/json; charset=utf-8',
        'Accept': 'application/json'
    }, method='POST')
    
    print(f"[{start_date.strftime('%Y.%m.%d')} ~ {end_date.strftime('%Y.%m.%d')}] 1년치 금 시세를 수집합니다...")
    
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            gold_list = res_data.get('list', [])
            
            if not gold_list:
                print("데이터를 불러오지 못했습니다.")
                return
            
            # CSV로 저장 (utf-8-sig를 사용하여 엑셀에서 한글이 깨지지 않게 설정)
            csv_filename = f"koreagold_1y_{end_date.strftime('%Y%m%d')}.csv"
            with open(csv_filename, mode='w', encoding='utf-8-sig', newline='') as f:
                # 추출할 key들 정의
                fieldnames = ['date', 's_pure', 'p_pure', 's_18k', 'p_18k', 's_14k', 'p_14k', 's_silver', 'p_silver']
                
                # 사용자가 보기 편하게 한글 헤더로 설정
                header_mapping = {
                    'date': '날짜',
                    's_pure': '순금(내가 살때)',
                    'p_pure': '순금(내가 팔때)',
                    's_18k': '18k(내가 살때)',
                    'p_18k': '18k(내가 팔때)',
                    's_14k': '14k(내가 살때)',
                    'p_14k': '14k(내가 팔때)',
                    's_silver': '은(내가 살때)',
                    'p_silver': '은(내가 팔때)'
                }
                
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writerow(header_mapping)
                
                for item in gold_list:
                    row = {k: item.get(k, '') for k in fieldnames}
                    writer.writerow(row)
                    
            print(f"총 {len(gold_list)}건의 데이터를 수집하여 [{csv_filename}] 파일에 저장완료했습니다.")
            
    except Exception as e:
        print("데이터를 수집하는 도중 오류가 발생했습니다:", e)

if __name__ == "__main__":
    extract_gold_price_1y()
