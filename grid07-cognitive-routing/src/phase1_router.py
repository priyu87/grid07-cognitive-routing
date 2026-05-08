import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict

class PersonaRouter:
    def __init__(self):
        print("Initializing Persona Router...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
        self.bots = {
            "bot_a": {
                "description": "Tech Maximalist",
                "persona": "I believe AI and crypto will solve all human problems. I am highly optimistic about technology, Elon Musk, and space exploration. I dismiss regulatory concerns."
            },
            "bot_b": {
                "description": "Doomer / Skeptic",
                "persona": "I believe late-stage capitalism and tech monopolies are destroying society. I am highly critical of AI, social media, and billionaires. I value privacy and nature."
            },
            "bot_c": {
                "description": "Finance Bro",
                "persona": "I strictly care about markets, interest rates, trading algorithms, and making money. I speak in finance jargon and view everything through the lens of ROI."
            }
        }
        
        # Generate embeddings for all bots
        self.bot_embeddings = {}
        for bot_id, bot_data in self.bots.items():
            self.bot_embeddings[bot_id] = self.model.encode(bot_data["persona"])
        
        print(f"✅ Loaded {len(self.bots)} bot personas")
    
    def cosine_similarity(self, vec1, vec2):
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
    
    def route_post_to_bots(self, post_content: str, threshold: float = 0.20) -> List[Dict]:
        """Lowered threshold to 0.20 for all-MiniLM model"""
        post_embedding = self.model.encode(post_content)
        matches = []
        
        for bot_id, bot_emb in self.bot_embeddings.items():
            similarity = self.cosine_similarity(post_embedding, bot_emb)
            if similarity > threshold:
                matches.append({
                    "bot_id": bot_id,
                    "description": self.bots[bot_id]["description"],
                    "similarity_score": round(similarity, 4),
                    "persona_text": self.bots[bot_id]["persona"]
                })
        
        return sorted(matches, key=lambda x: x["similarity_score"], reverse=True)

def test_phase1():
    print("\n" + "="*60)
    print("PHASE 1: Vector-Based Persona Matching")
    print("="*60)
    
    router = PersonaRouter()
    
    test_posts = [
        "OpenAI just released a new model that might replace junior developers.",
        "Bitcoin hits new all-time high amid regulatory ETF approvals",
        "Interest rates expected to rise, signaling potential market correction",
        "Climate change is destroying our planet and tech billionaires don't care"  # Added for bot_b
    ]
    
    for post in test_posts:
        print(f"\n📝 Post: \"{post}\"")
        print("-" * 40)
        
        matches = router.route_post_to_bots(post, threshold=0.20)  # Lower threshold
        
        if matches:
            print(f"✅ Matched {len(matches)} bot(s):")
            for match in matches:
                print(f"   • {match['description']} (ID: {match['bot_id']}) - Score: {match['similarity_score']}")
        else:
            print("❌ No bots matched above threshold")

if __name__ == "__main__":
    test_phase1()