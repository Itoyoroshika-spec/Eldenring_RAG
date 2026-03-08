with open ("dugger.txt", "r", encoding = "utf-8") as f:
    lines = [line.strip() for line in f]
    lines = [line for line in lines if line != ""]

items = []

currnet_item = None
description_lines = []

for line in lines:
    # 武器名（短い行）
    if len(line) <= 10 and ("剣" in line or "ダガー" in line):
        if currnet_item: # if current_items != "":　と同じ意味
            items.append({
                "name" : currnet_item,
                "description" : " ".join(description_lines)
            })
        currnet_item = line
        description_lines = []
    
    else:
        description_lines.append(line)

# 最後の武器を追加
if currnet_item:
    items.append({
        "name" : currnet_item,
        "description" : " ".join(description_lines)
    })

keyword = input("検索>>")
for item in items:
    if keyword in item["description"] or keyword in item["name"]:
        print(item["name"])
        print(item["description"])
        print()
