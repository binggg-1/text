import pandas as pd
import json
import plotly.express as px

def generate_dashboard():
    # 1. 讀取清理後的 JSON 資料
    with open('data/cleaned.json', 'r', encoding='utf-8') as f:
        df = pd.DataFrame(json.load(f))

    # 準備繪圖用的長格式資料
    df_long = df.melt(id_vars='Country', value_vars=['Pop_2024', 'Pop_2030', 'Pop_2050', 'Pop_2100'], 
                      var_name='Year', value_name='Population')
    df_long['Year'] = df_long['Year'].str.replace('Pop_', '').astype(int)
    df_regions = df[df['Country'] != 'World']
    world_data = df_long[df_long['Country'] == 'World']

    # 2. 建立 16 個圖表
    figs = [
        px.bar(df_regions, x='Country', y='Pop_2024', title="1. 2024 各區域人口"),
        px.bar(df_regions, x='Country', y='Pop_2100', title="2. 2100 各區域人口", color_discrete_sequence=['indianred']),
        px.pie(df_regions, names='Country', values='Average_Population', title="3. 歷史預測平均人口佔比"),
        px.line(world_data, x='Year', y='Population', markers=True, title="4. 全球總人口成長趨勢"),
        px.line(df_long[df_long['Country'] != 'World'], x='Year', y='Population', color='Country', title="5. 各區域人口趨勢對比"),
        px.scatter(df_regions, x='Country', y='CAGR_Pct', size='Pop_2024', color='Country', title="6. 區域年複合成長率 (CAGR)"),
        px.bar(df_regions, x='Total_Growth_Rate_Pct', y='Country', orientation='h', title="7. 2024-2100 總成長率(%)"),
        px.box(df_long[df_long['Country'] != 'World'], x='Year', y='Population', title="8. 各年份區域人口分佈"),
        px.area(df_regions, x='Country', y='Pop_2030', title="9. 2030 各區域人口面積"),
        px.line_polar(df_regions, r='Pop_2050', theta='Country', line_close=True, title="10. 2050 人口雷達圖"),
        px.scatter(df_regions, x='Pop_2024', y='Pop_2100', color='Country', title="11. 2024 與 2100 人口關聯"),
        px.treemap(df_regions, path=['Country'], values='Pop_2050', title="12. 2050 人口樹狀圖"),
        px.violin(df_long[df_long['Country'] != 'World'], y='Population', color='Year', title="13. 人口密度分佈"),
        px.funnel(world_data, x='Population', y='Year', title="14. 全球人口漏斗圖"),
        px.bar(df_long[df_long['Country'] != 'World'], x='Year', y='Population', color='Country', title="15. 年份/區域堆疊長條圖"),
        px.imshow(df_regions.set_index('Country')[['Pop_2024', 'Pop_2030', 'Pop_2050', 'Pop_2100']], text_auto=True, aspect="auto", title="16. 區域年份人口熱力圖")
    ]

    # 3. 將圖表轉換為 HTML 區塊
    charts_html = ""
    for fig in figs:
        div_html = fig.to_html(full_html=False, include_plotlyjs=False)
        charts_html += '<div class="chart-card">' + div_html + '</div>'

    # 4. 組合最終的 HTML 模板
    html_template = """
    <!DOCTYPE html>
    <html lang="zh-TW">
    <head>
        <meta charset="UTF-8">
        <title>世界人口預測與分析</title>
        <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f2f6; margin: 0; padding: 20px; }
            h1 { text-align: center; color: #1f77b4; margin-bottom: 30px; }
            .grid-container { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; max-width: 1400px; margin: 0 auto; }
            .chart-card { background: white; padding: 10px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); overflow: hidden; }
            @media (max-width: 800px) { .grid-container { grid-template-columns: 1fr; } }
        </style>
    </head>
    <body>
        <h1>🌍 世界人口預測與分析 (2024 - 2100)</h1>
        <div class="grid-container">
            """ + charts_html + """
        </div>
    </body>
    </html>
    """

    # 5. 輸出為 index.html
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print("✅ 成功產出網頁！(index.html)")

if __name__ == "__main__":
    generate_dashboard()
