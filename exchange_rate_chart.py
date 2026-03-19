import requests
import pandas as pd
import matplotlib.pyplot as plt
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

''' 7-Day CNY to EUR Exchange Rate Trend Chart '''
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

# 绘制图表
plt.figure(figsize=(10, 6))
plt.plot(df_recent['date'], df_recent['CNY_EUR'], marker='o')
plt.title('7-Day CNY to EUR Exchange Rate Trend Chart')
plt.xlabel('Date')
plt.ylabel('CNY/EUR')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('exchange_rate_chart.png')
# plt.show()  # 移除以避免在终端中显示