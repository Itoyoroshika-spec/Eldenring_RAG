with open ("dugger.txt", "r", encoding = "utf-8") as f:
    lines = [line.strip() for line in f] # リスト内包表記
    lines = [line for line in lines if line != ""]

items = []

# 状態管理変数（今読んでいる武器名と説明文を保管する）
currnet_item = None
description_lines = []

for line in lines:
    # 武器名（短い行）
    if len(line) <= 10 and ("剣" in line or "ダガー" in line):
        if current_item: # if current_items != "":　と同じ意味
            items.append({
                "name" : current_item,
                "description" : " ".join(description_lines)
            })
        current_item = line
        description_lines = []
    
    else:
        description_lines.append(line)

# 最後の武器を追加
if current_item:
    items.append({
        "name" : current_item,
        "description" : " ".join(description_lines)
    })


documents = []
for item in items:
    text = item["name"] + " " + item["description"]
    documents.append(text)

print(documents)

# Embeddingに使うライブラリをインストール
from sentence_transformers import SentenceTransformer 

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(documents)

keyword = input("検索>>")
keyword_vector = model.encode(keyword)


# コサイン類似度を調べるライブラリをインポート
from sklearn.metrics.pairwise import cosine_similarity

scores = cosine_similarity([keyword_vector],embeddings)[0]

import numpy as np
best_index = np.argmax(scores)

print("\n検索結果")
print(items[best_index]["name"])
print(items[best_index]["description"])
