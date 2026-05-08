print("="*60)
print("GRID07 - Running from VS Code")
print("="*60)

# Test Phase 1
try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    
    print("\n✅ Loading AI model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Bot personas
    bots = {
        "bot_a": "AI and crypto will solve all human problems",
        "bot_b": "Tech monopolies are destroying society", 
        "bot_c": "Markets, ROI, and making money"
    }
    
    print("✅ Creating embeddings...")
    post = "OpenAI released a new AI model"
    post_vec = model.encode(post)
    
    print(f"\n📝 Testing post: '{post}'")
    print("\nSimilarity scores:")
    
    for bot_id, persona in bots.items():
        bot_vec = model.encode(persona)
        similarity = np.dot(post_vec, bot_vec) / (np.linalg.norm(post_vec) * np.linalg.norm(bot_vec))
        print(f"   {bot_id}: {similarity:.4f}")
    
    print("\n✅ Phase 1 WORKING!")
    
except Exception as e:
    print(f"Error: {e}")
    print("Run: pip install sentence-transformers numpy")

print("\n" + "="*60)
print("VS Code is ready! Run: python test_complete_system.py")