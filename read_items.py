with open("dugger.txt", "r", encoding = "utf-8") as f:
    lines = f.readlines() # 行の中身が分かる、行数もわかる。

items = []

for line in lines:
    line = line.strip()

    if line != "": 
        items.append(line)

keyword = input("検索ワードを入力してください>>") # キーワード検索

answer = []
for item in items:
    if keyword in item:
        answer.append(item)

for i, item in enumerate(answer,1): # 番号とリストの中身を同時に取り出す
    print(i, item)

with open("dugger.txt", "r", encoding = "utf-8") as f:
    count = sum(1 for line in f) # 行数のみわかる
    print(count)

'''
lines = f.readlines()
count = sum(1 for line in f)
基本はどちらか一つ、後者がメモリ負担が少ない。
'''