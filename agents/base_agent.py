"""Base agent class for all LawMind agents"""

from typing import Dict, Any, Optional
from abc import ABC, abstractmethod
from loguru import logger
from services.gemini_client import GeminiClient
from configs import agent_config


class BaseAgent(ABC):
    """Base class for all agents in the system"""
    
    def __init__(self, agent_name: str):
        """Initialize base agent"""
        self.agent_name = agent_name
        self.config = agent_config["agents"].get(agent_name, {})
        
        # Initialize Gemini client
        model_name = self.config.get("model", "gemini-2.0-flash-exp")
        self.gemini = GeminiClient(model_name)
        
        # Agent parameters
        self.temperature = self.config.get("temperature", 0.3)
        self.max_tokens = self.config.get("max_tokens", 8000)
        
        logger.info(f"Initialized {self.config.get('name', agent_name)}")
    
    @abstractmethod
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process input and return output"""
        pass
    
    def get_system_instruction(self) -> str:
        """Get system instruction for this agent"""
        return f"You are the {self.config.get('name', self.agent_name)} in a legal AI system."
    
    def generate_response(
        self,
        prompt: str,
        system_instruction: Optional[str] = None
    ) -> str:
        """Generate response using Gemini"""
        instruction = system_instruction or self.get_system_instruction()
        
        return self.gemini.generate(
            prompt=prompt,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            system_instruction=instruction
        )
    
    def log_execution(self, input_data: Dict, output_data: Dict) -> None:
        """Log agent execution"""
        logger.info(f"{self.agent_name} executed successfully")
        logger.debug(f"Input: {str(input_data)[:200]}...")
        logger.debug(f"Output: {str(output_data)[:200]}...")
