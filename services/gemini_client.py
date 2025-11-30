"""Gemini API client with retry logic and error handling"""

import time
from typing import Optional, Dict, Any, List
from tenacity import retry, stop_after_attempt, wait_exponential
import google.generativeai as genai
from loguru import logger
from configs import settings

# Import quota manager if available
try:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from quota_manager import QuotaManager
    QUOTA_MANAGER_AVAILABLE = True
except ImportError:
    QUOTA_MANAGER_AVAILABLE = False


class GeminiClient:
    """Wrapper for Google Gemini API with enhanced error handling"""
    
    def __init__(self, model_name: Optional[str] = None):
        """Initialize Gemini client"""
        genai.configure(api_key=settings.google_api_key)
        self.model_name = model_name or settings.gemini_model
        self.model = genai.GenerativeModel(self.model_name)
        self.quota_manager = QuotaManager() if QUOTA_MANAGER_AVAILABLE else None
        logger.info(f"Initialized Gemini client with model: {self.model_name}")
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def generate(
        self,
        prompt: str,
        temperature: float = 0.3,
        max_tokens: Optional[int] = None,
        system_instruction: Optional[str] = None,
    ) -> str:
        """Generate text with retry logic and quota management"""
        
        # Check quota before making request
        if self.quota_manager and not self.quota_manager.is_quota_available():
            logger.warning("API quota exceeded, returning fallback response")
            return self._get_fallback_response(prompt)
        
        try:
            generation_config = {
                "temperature": temperature,
                "max_output_tokens": max_tokens or 8000,
            }
            
            if system_instruction:
                model = genai.GenerativeModel(
                    self.model_name,
                    system_instruction=system_instruction
                )
            else:
                model = self.model
            
            response = model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            # Record successful request
            if self.quota_manager:
                self.quota_manager.record_successful_request(len(prompt))
            
            return response.text
            
        except Exception as e:
            error_str = str(e)
            
            # Handle quota exceeded errors
            if "429" in error_str or "quota" in error_str.lower():
                logger.warning("API quota exceeded")
                if self.quota_manager:
                    # Extract retry time if available
                    retry_seconds = 60  # default
                    if "retry in" in error_str:
                        try:
                            import re
                            match = re.search(r'retry in (\d+(?:\.\d+)?)s', error_str)
                            if match:
                                retry_seconds = int(float(match.group(1)))
                        except:
                            pass
                    
                    self.quota_manager.record_quota_exceeded(retry_seconds)
                
                return self._get_fallback_response(prompt)
            
            logger.error(f"Gemini API error: {error_str}")
            return self._get_fallback_response(prompt)
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def generate_with_thinking(
        self,
        prompt: str,
        temperature: float = 0.4,
    ) -> Dict[str, str]:
        """Generate with thinking model (returns thinking + response)"""
        try:
            model = genai.GenerativeModel(settings.gemini_thinking_model)
            
            response = model.generate_content(
                prompt,
                generation_config={"temperature": temperature}
            )
            
            # Extract thinking and final response
            full_text = response.text
            
            # Thinking models typically separate internal reasoning
            if "---" in full_text:
                parts = full_text.split("---", 1)
                return {
                    "thinking": parts[0].strip(),
                    "response": parts[1].strip() if len(parts) > 1 else ""
                }
            
            return {
                "thinking": "",
                "response": full_text
            }
            
        except Exception as e:
            logger.error(f"Gemini Thinking API error: {str(e)}")
            raise
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embeddings for text"""
        try:
            result = genai.embed_content(
                model="models/text-embedding-004",
                content=text,
                task_type="retrieval_document"
            )
            return result['embedding']
        except Exception as e:
            logger.error(f"Embedding error: {str(e)}")
            raise
    
    def embed_query(self, query: str) -> List[float]:
        """Generate embeddings for query"""
        try:
            result = genai.embed_content(
                model="models/text-embedding-004",
                content=query,
                task_type="retrieval_query"
            )
            return result['embedding']
        except Exception as e:
            logger.error(f"Query embedding error: {str(e)}")
            raise
    
    def _get_fallback_response(self, prompt: str) -> str:
        """Generate fallback response when API is unavailable"""
        
        # Simple keyword-based responses
        prompt_lower = prompt.lower()
        
        if "section 420" in prompt_lower:
            return "Section 420 of the Indian Penal Code deals with cheating and fraud. It involves dishonestly inducing someone to deliver property or valuable security. The punishment includes imprisonment up to 7 years, fine, or both. [Fallback response - API quota exceeded]"
        
        elif "bail" in prompt_lower:
            return "Bail is the temporary release of an accused person awaiting trial, sometimes on condition that a sum of money is lodged as guarantee. It can be granted by police, magistrate, or court depending on the offense type. [Fallback response - API quota exceeded]"
        
        elif "ipc" in prompt_lower:
            return "The Indian Penal Code (IPC) is the main criminal code in India. It covers various offenses and their punishments. It was enacted in 1860 and has been amended several times. [Fallback response - API quota exceeded]"
        
        elif "crpc" in prompt_lower or "criminal procedure" in prompt_lower:
            return "The Code of Criminal Procedure (CrPC) governs the procedural aspects of criminal law in India. It covers investigation, trial, and appeals in criminal cases. [Fallback response - API quota exceeded]"
        
        elif "fir" in prompt_lower:
            return "First Information Report (FIR) is a written document prepared by police when they receive information about a cognizable offense. It's the first step in criminal investigation. [Fallback response - API quota exceeded]"
        
        else:
            return f"I understand you're asking about: {prompt[:100]}... Due to API quota limits, I cannot provide a detailed AI-generated response right now. Please try again later or check the demo mode for basic functionality. [Fallback response - API quota exceeded]"
