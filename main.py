import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "diary.csv"

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "diary", "emotion"])

def show_diary():

    if not os.path.exists(FILE_NAME):
        print("まだ日記がありません。")
        return

    df = pd.read_csv(FILE_NAME)

    print("\n=== 日記一覧 ===")
    print(df)
    
def show_emotion_graph():
    if not os.path.exists(FILE_NAME):
        print("まだ日記がありません。")
        return

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("まだグラフにする日記がありません。")
        return

    emotion_counts = df["emotion"].value_counts()

    plt.pie(
        emotion_counts,
        labels=emotion_counts.index,
        autopct="%1.1f%%"
    )

    plt.title("Emotion balance")
    plt.show()

def analyze_emotion(diary):

    positive_words = [
        "楽しい",
        "嬉しい",
        "最高",
        "完成",
        "成功",
        "頑張った"
    ]

    negative_words = [
        "疲れた",
        "辛い",
        "悲しい",
        "失敗",
        "不安"
    ]

    positive_count = 0
    negative_count = 0

    for word in positive_words:
        if word in diary:
            positive_count += 1

    for word in negative_words:
        if word in diary:
            negative_count += 1

    if positive_count > negative_count:
        return "😊 ポジティブ"

    elif negative_count > positive_count:
        return "😢 ネガティブ"

    else:
        return "😐 普通"

def ai_comment(diary):

    if "筋トレ" in diary:
        return "筋トレお疲れ様です！継続は力なりですね💪"

    elif "仕事" in diary:
        return "今日もお仕事お疲れ様でした😊"

    elif "Python" in diary:
        return "Python学習素晴らしいですね🐍"

    elif "GitHub" in diary:
        return "GitHubへの積み上げは未来の財産になります✨"

    else:
        return "今日も一日お疲れ様でした😊"
    
def add_diary():

    diary = input("今日の日記を書いてください:\n")

    emotion = analyze_emotion(diary)
    print(f"\n感情分析結果: {emotion}")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, diary, emotion])

    print("日記を保存しました！")

    comment = ai_comment(diary)

    print("\n🤖 AIコメント")
    print(comment)

while True:

    print("\n1: 日記を書く")
    print("2: 日記を見る")
    print("3: 感情グラフを見る")
    print("4: 終了する")

    choice = input("番号を選んでください: ")

    if choice == "1":
        add_diary()

    elif choice == "2":
        show_diary()
        
    elif choice == "3":
        show_emotion_graph()
        
    elif choice == "4":
        print("アプリを終了します")
        break

    else:
        print("1〜4を選んでください")
        
create_file()
add_diary()