import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.font_manager as fm
import os
import sys

# 폰트 설정 (Windows 한글 깨짐 방지 맑은고딕)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

def create_visualizations(csv_file):
    print(f"[{csv_file}] 파일 분석 및 시각화 생성 중...")
    
    # 데이터 로드
    try:
        df = pd.read_csv(csv_file, encoding='utf-8-sig')
    except Exception as e:
        print("CSV 파일을 읽는데 실패했습니다:", e)
        return

    # 날짜 데이터 처리 (문자열 -> datetime 변환)
    df['날짜'] = pd.to_datetime(df['날짜'])
    # 과거부터 보이도록 정렬
    df = df.sort_values(by='날짜', ascending=True)

    # 1. 순금 살 때 / 팔 때 시세 비교 그래프
    plt.figure(figsize=(10, 6))
    plt.plot(df['날짜'], df['순금(내가 살때)'], label='순금 살 때', color='#FF4500', linewidth=2)
    plt.plot(df['날짜'], df['순금(내가 팔때)'], label='순금 팔 때', color='#1E90FF', linewidth=2)
    plt.title('1년 순금 가격 변화 흐름 (살 때 vs 팔 때)', fontsize=16, fontweight='bold', pad=15)
    plt.xlabel('날짜', fontsize=12)
    plt.ylabel('가격 (원 / 3.75g)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(fontsize=12)
    plt.tight_layout()
    plt.savefig('pure_gold_trend.png', dpi=150)
    plt.close()
    print(" -> 'pure_gold_trend.png' 생성 완료 (순금 트렌드)")

    # 2. 18K / 14K 팔 때 시세 비교 그래프
    plt.figure(figsize=(10, 6))
    plt.plot(df['날짜'], df['18k(내가 팔때)'], label='18K 팔 때', color='#FFD700', linewidth=2)
    plt.plot(df['날짜'], df['14k(내가 팔때)'], label='14K 팔 때', color='#CD853F', linewidth=2)
    plt.title('1년 18K / 14K 금 매입(팔 때) 가격 흐름', fontsize=16, fontweight='bold', pad=15)
    plt.xlabel('날짜', fontsize=12)
    plt.ylabel('가격 (원 / 3.75g)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(fontsize=12)
    plt.tight_layout()
    plt.savefig('18k_14k_trend.png', dpi=150)
    plt.close()
    print(" -> '18k_14k_trend.png' 생성 완료 (18K/14K 트렌드)")

    # 3. 은 시세 그래프 추이
    plt.figure(figsize=(10, 6))
    plt.plot(df['날짜'], df['은(내가 살때)'], label='은 살 때', color='#C0C0C0', linewidth=2, linestyle='-')
    plt.plot(df['날짜'], df['은(내가 팔때)'], label='은 팔 때', color='#696969', linewidth=2, linestyle='--')
    plt.title('1년 은 가격 변화 흐름', fontsize=16, fontweight='bold', pad=15)
    plt.xlabel('날짜', fontsize=12)
    plt.ylabel('가격 (원 / 3.75g)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(fontsize=12)
    plt.tight_layout()
    plt.savefig('silver_trend.png', dpi=150)
    plt.close()
    print(" -> 'silver_trend.png' 생성 완료 (은 트렌드)")

if __name__ == "__main__":
    csv_file = "koreagold_1y_20260515.csv"
    if os.path.exists(csv_file):
        create_visualizations(csv_file)
    else:
        print(f"파일을 찾을 수 없습니다: {csv_file}")
