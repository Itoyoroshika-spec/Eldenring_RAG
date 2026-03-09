from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "ダガーは素早い攻撃が可能な短剣"

vector = model.encode(text)

print(vector)
print(len(vector))