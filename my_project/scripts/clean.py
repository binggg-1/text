import pandas as pd
import json

def process_population_data():
    # 1. 讀取並清理資料
    df = pd.read_csv('data/raw.txt')
    
    # 確保這四個年份的數據為數值格式
    cols = ['Pop_2024', 'Pop_2030', 'Pop_2050', 'Pop_2100']
    for col in cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # 2. 進行計算
    # 計算平均值 (四個時間點的平均)
    df['Average_Population'] = df[cols].mean(axis=1)
    
    # 計算總成長率 (2024 至 2100) : (終值 - 初值) / 初值
    df['Total_Growth_Rate_Pct'] = ((df['Pop_2100'] - df['Pop_2024']) / df['Pop_2024']) * 100
    
    # 計算 CAGR (年複合成長率) : (終值 / 初值) ^ (1 / 年數) - 1
    years_diff = 2100 - 2024 # 相隔 76 年
    df['CAGR_Pct'] = ((df['Pop_2100'] / df['Pop_2024']) ** (1 / years_diff) - 1) * 100

    # 3. 將結果轉換為字典格式，並輸出為 JSON
    result_dict = df.to_dict(orient='records')
    
    with open('data/cleaned.json', 'w', encoding='utf-8') as f:
        json.dump(result_dict, f, indent=4, ensure_ascii=False)
        
    print("✅ 資料處理腳本建立完成！")

if __name__ == "__main__":
    process_population_data()
