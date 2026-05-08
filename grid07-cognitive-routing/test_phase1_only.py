import numpy as np
from sentence_transformers import SentenceTransformer

print("="*60)
print("TESTING PHASE 1 - PERSONA MATCHING")
print("="*60)

# Load embedding model
print("\n1. Loading AI model for embeddings...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("✅ Model loaded successfully!")

# Bot personas
bots = {
    "bot_a": "I believe AI and crypto will solve all human problems. I am highly optimistic about technology.",
    "bot_b": "I believe late-stage capitalism and tech monopolies are destroying society. I am highly critical of AI.",
    "bot_c": "I strictly care about markets, interest rates, trading algorithms, and making money."
}

# Generate embeddings
print("\n2. Creating bot personality vectors...")
bot_embeddings = {}
for bot_id, persona in bots.items():
    bot_embeddings[bot_id] = model.encode(persona)
    print(f"   ✓ {bot_id} vector created")

# Test posts
test_posts = [
    "OpenAI just released a new model that might replace junior developers.",
    "Bitcoin prices surge as institutional investors enter the market.",
    "The Federal Reserve announces interest rate hike."
]

print("\n3. Testing post routing...")
print("-"*40)

for post in test_posts:
    print(f"\n📝 Post: {post}")
    post_embedding = model.encode(post)
    
    print("   Similarity scores:")
    for bot_id, bot_emb in bot_embeddings.items():
        similarity = np.dot(post_embedding, bot_emb) / (np.linalg.norm(post_embedding) * np.linalg.norm(bot_emb))
        print(f"      {bot_id}: {similarity:.4f}")
    
    # Find best match
    best_bot = max(bot_embeddings.keys(), key=lambda x: np.dot(post_embedding, bot_embeddings[x]) / (np.linalg.norm(post_embedding) * np.linalg.norm(bot_embeddings[x])))
    print(f"   🎯 Best match: {best_bot}")

print("\n" + "="*60)
print("✅ Phase 1 test complete!")