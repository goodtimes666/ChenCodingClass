import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

''' 7-Day CNY to EUR Exchange Rate Trend Chart '''
# ugly charm
# test+

# 获取欧洲央行历史汇率数据（过去90天）
url = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.xml'
response = requests.get(url)
response.raise_for_status()

# 解析XML
root = ET.fromstring(response.content)

# 提取数据
data = []
for cube in root.findall('.//{http://www.ecb.int/vocabulary/2002-08-01/eurofxref}Cube'):
    if 'time' in cube.attrib:
        date = cube.attrib['time']
        for rate in cube:
            if rate.attrib.get('currency') == 'CNY':
                eur_cny = float(rate.attrib['rate'])
                cny_eur = 1 / eur_cny
                data.append({'date': date, 'CNY_EUR': cny_eur})

# 创建DataFrame
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

# 获取近7日数据
end_date = datetime.now().date()
start_date = end_date - timedelta(days=6)
df_recent = df[(df['date'].dt.date >= start_date) & (df['date'].dt.date <= end_date)]

# 使用Seaborn绘制科研风格图表
sns.set_style("whitegrid")
sns.set_context("paper", font_scale=1.5, rc={"lines.linewidth": 2.5})
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.figure(figsize=(12, 8))
ax = sns.lineplot(x='date', y='CNY_EUR', data=df_recent, marker='o', linewidth=3, markersize=10, color='darkblue', markerfacecolor='red', markeredgecolor='black', markeredgewidth=1)
ax.fill_between(df_recent['date'], df_recent['CNY_EUR'], alpha=0.3, color='lightblue')
plt.title('7-Day CNY to EUR Exchange Rate Trend Chart', fontsize=18, fontweight='bold', pad=20)
plt.xlabel('Date', fontsize=16, labelpad=10)
plt.ylabel('CNY/EUR', fontsize=16, labelpad=10)
plt.xticks(rotation=45, fontsize=12)
plt.yticks(fontsize=12)
plt.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
plt.tight_layout()
plt.savefig('exchange_rate_chart.png', dpi=300, bbox_inches='tight')
# plt.show()  # 移除以避免在终端中显示