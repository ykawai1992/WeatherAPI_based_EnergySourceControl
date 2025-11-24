import requests
from dotenv import load_dotenv
import os
import matplotlib.pyplot as plt

# .envファイルから環境変数を読み込む
load_dotenv()

# .envファイルからAPIキーを取得
api_key = os.getenv("API_KEY")

# ロケーションの設定
location = "Ichinoseki"  # 天気情報を取得したい場所
get_days = 3  # 今日＋明日の天気予報を取得

# APIリクエストのURL
url = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={location}&days={get_days}&aqi=no&alerts=no"

# APIリクエストを送信してJSONデータを取得
response = requests.get(url)
data = response.json()

# 出力データ格納用
time_data = []
control_mode = []
humidity_data = []
temperature_data = []

# 制御ルールの設定
def determine_control_mode(condition):
#    """
#    天気条件に応じて制御モードを返す。
#    - 晴れや曇りなら1（太陽光利用）
#    - 雨や雪なら0（バッテリー利用）
#    """
    sunny_conditions = ["Sunny", "Partly cloudy", "Clear", "Mostly sunny"]
    cloudy_conditions = ["Cloudy", "Overcast"]

    if condition in sunny_conditions:
        return 1
    elif condition in cloudy_conditions:
        return 1  # 曇りも太陽光発電を利用可能とする場合
    else:
        return 0  # 雨や雪などの場合

# 今日と明日の天気予報データを取得
for day in data['forecast']['forecastday']:
    for hour in day['hour']:
        time_data.append(hour['time'])  # 時間を格納
        condition = hour['condition']['text']  # 天候条件
        control_mode.append(determine_control_mode(condition))  # 制御モードを格納
        humidity_data.append(hour['humidity'])  # 湿度を格納
        temperature_data.append(hour['temp_c'])  # 気温を格納

# グラフを作成
plt.figure(figsize=(15, 10))

# 制御モードプロット
plt.subplot(3, 1, 1)
plt.plot(time_data, control_mode, marker='o', label="Control Mode", color='blue')
plt.xticks(rotation=90, fontsize=8)
plt.yticks([0, 1], ["Battery", "Solar"])
plt.ylabel("Control Mode")
plt.title(f"Solar vs Battery Power Control Mode ({location})")
plt.grid()
plt.legend()

# 湿度プロット
plt.subplot(3, 1, 2)
plt.plot(time_data, humidity_data, marker='o', label="Humidity (%)", color='green')
plt.xticks(rotation=90, fontsize=8)
plt.ylabel("Humidity (%)")
plt.title("Humidity Over Time")
plt.grid()
plt.legend()

# 気温プロット
plt.subplot(3, 1, 3)
plt.plot(time_data, temperature_data, marker='o', label="Temperature (°C)", color='red')
plt.xticks(rotation=90, fontsize=8)
plt.ylabel("Temperature (°C)")
plt.title("Temperature Over Time")
plt.grid()
plt.legend()

# グラフを調整して表示
plt.tight_layout()
plt.show()

# プログラム結果を出力
for t, mode, hum, temp in zip(time_data, control_mode, humidity_data, temperature_data):
    print(f"Time: {t}, Control Mode: {mode}, Humidity: {hum}%, Temperature: {temp}°C")
