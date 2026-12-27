"""embed_demo.py: see how embeddings score meaning. A learning script."""
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

question = "What must a rollback plan contain?"
others = [
    "The plan must list the concrete steps to undo the release and name the rollback owner.",
    "Someone other than the author must approve the release.",
    "The cafeteria serves lunch at noon.",
]

question_vector = model.encode(question)
other_vectors = model.encode(others)

print(f"Each sentence becomes a list of {len(question_vector)} numbers.\n")

scores = util.cos_sim(question_vector, other_vectors)[0]
for sentence, score in zip(others, scores):
    print(f"{float(score):.2f}  {sentence}")