"""
Embedding-based similarity matching for resume analysis
"""

from typing import List, Dict, Optional
import numpy as np

try:
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    SentenceTransformer = None
    cosine_similarity = None


class EmbeddingMatcher:
    """
    Uses sentence embeddings to find semantic similarity between
    resume content and role requirements.
    
    Phase 5: ML Layer implementation
    """
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """
        Initialize embedding model.
        
        Args:
            model_name: Sentence transformer model name
        """
        if not SENTENCE_TRANSFORMERS_AVAILABLE:
            raise ImportError(
                "sentence-transformers and scikit-learn are required. "
                "Install with: pip install sentence-transformers scikit-learn"
            )
        
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name
    
    def compute_similarity(
        self,
        resume_text: str,
        role_requirements: List[str]
    ) -> Dict:
        """
        Compute similarity between resume and role requirements.
        
        Args:
            resume_text: Resume content
            role_requirements: List of requirement strings
        
        Returns:
            Dictionary with similarity scores and matches
        """
        # Generate embeddings
        resume_embedding = self.model.encode([resume_text])
        requirement_embeddings = self.model.encode(role_requirements)
        
        # Calculate cosine similarity
        similarities = cosine_similarity(resume_embedding, requirement_embeddings)[0]
        
        # Find best matches
        best_matches = []
        for idx, similarity in enumerate(similarities):
            best_matches.append({
                'requirement': role_requirements[idx],
                'similarity': float(similarity),
                'match_percentage': round(similarity * 100, 2)
            })
        
        # Sort by similarity
        best_matches.sort(key=lambda x: x['similarity'], reverse=True)
        
        avg_similarity = float(np.mean(similarities))
        
        return {
            'average_similarity': round(avg_similarity, 3),
            'average_match_percentage': round(avg_similarity * 100, 2),
            'matches': best_matches,
            'top_matches': best_matches[:5]  # Top 5 matches
        }
    
    def find_semantic_keywords(
        self,
        resume_text: str,
        target_keywords: List[str],
        threshold: float = 0.5
    ) -> Dict:
        """
        Find semantically similar keywords in resume.
        
        Args:
            resume_text: Resume content
            target_keywords: Keywords to look for
            threshold: Similarity threshold (0-1)
        
        Returns:
            Dictionary with found semantic matches
        """
        # Split resume into sentences/chunks
        resume_chunks = self._chunk_text(resume_text)
        
        # Generate embeddings
        chunk_embeddings = self.model.encode(resume_chunks)
        keyword_embeddings = self.model.encode(target_keywords)
        
        # Find matches
        matches = []
        for kw_idx, keyword in enumerate(target_keywords):
            kw_embedding = keyword_embeddings[kw_idx:kw_idx+1]
            similarities = cosine_similarity(kw_embedding, chunk_embeddings)[0]
            
            max_sim_idx = np.argmax(similarities)
            max_similarity = similarities[max_sim_idx]
            
            if max_similarity >= threshold:
                matches.append({
                    'keyword': keyword,
                    'similarity': float(max_similarity),
                    'matched_chunk': resume_chunks[max_sim_idx],
                    'match_percentage': round(max_similarity * 100, 2)
                })
        
        return {
            'matches': matches,
            'total_keywords': len(target_keywords),
            'matched_keywords': len(matches)
        }
    
    def _chunk_text(self, text: str, chunk_size: int = 200) -> List[str]:
        """Split text into chunks for embedding"""
        sentences = text.split('.')
        chunks = []
        current_chunk = []
        current_length = 0
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            if current_length + len(sentence) > chunk_size and current_chunk:
                chunks.append('. '.join(current_chunk) + '.')
                current_chunk = [sentence]
                current_length = len(sentence)
            else:
                current_chunk.append(sentence)
                current_length += len(sentence) + 2
        
        if current_chunk:
            chunks.append('. '.join(current_chunk) + '.')
        
        return chunks if chunks else [text]
