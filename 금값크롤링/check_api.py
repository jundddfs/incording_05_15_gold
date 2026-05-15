import urllib.request
import re

url = 'https://koreagoldx.co.kr/price/gold'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')

    scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
    for s in scripts:
        if '/api/price/chart/list' in s:
            print("Found usage:")
            print(s)
            
except Exception as e:
    print("Error:", e)
