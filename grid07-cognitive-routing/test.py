print("=" * 60)
print("GRID07 - COGNITIVE ROUTING SYSTEM")
print("=" * 60)

# Simple test first
print("\n✅ Python is working!")

# Test imports
try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    print("✅ Imports successful!")
    
    print("\n📦 Loading AI model (first time may take a minute)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("✅ Model loaded!")
    
    # Phase 1 Test
    print("\n" + "=" * 60)
    print("PHASE 1: Persona Matching")
    print("=" * 60)
    
    bots = {
        "bot_a": "AI and crypto will solve all human problems. Optimistic about technology.",
        "bot_b": "Tech monopolies are destroying society. Critical of AI.",
        "bot_c": "Markets, ROI, trading algorithms, making money."
    }
    
    # Generate embeddings
    bot_embeddings = {}
    for bot_id, persona in bots.items():
        bot_embeddings[bot_id] = model.encode(persona)
    
    post = "OpenAI just released a new AI model"
    post_vec = model.encode(post)
    
    print(f"\n📝 Post: {post}")
    print("\nSimilarity scores:")
    
    for bot_id, bot_vec in bot_embeddings.items():
        similarity = np.dot(post_vec, bot_vec) / (np.linalg.norm(post_vec) * np.linalg.norm(bot_vec))
        print(f"   {bot_id}: {similarity:.4f}")
    
    print("\n✅ PHASE 1 COMPLETE!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nRun: pip install sentence-transformers numpy")

print("\n" + "=" * 60)
print("Script execution finished!")