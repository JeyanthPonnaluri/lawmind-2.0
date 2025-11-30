"""Observability Agent - Logging, tracing, and monitoring"""

from typing import Dict, Any
from datetime import datetime
from loguru import logger
from .base_agent import BaseAgent


class ObservabilityAgent(BaseAgent):
    """Agent for system observability and monitoring"""
    
    def __init__(self):
        super().__init__("observability")
        self.metrics = {
            "total_requests": 0,
            "successful_requests": 0,
            "failed_requests": 0,
            "agent_calls": {}
        }
    
    def get_system_instruction(self) -> str:
        return """You are the Observability Agent for LawMind AI.
Monitor system performance, log events, and ensure safety."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process observability request"""
        try:
            operation = input_data.get("operation", "log")
            
            if operation == "log":
                return self._log_event(input_data)
            elif operation == "metrics":
                return self._get_metrics()
            elif operation == "safety_check":
                return self._safety_check(input_data)
            else:
                return {"status": "error", "error": "Unknown operation"}
                
        except Exception as e:
            logger.error(f"Observability error: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def _log_event(self, input_data: Dict) -> Dict:
        """Log an event"""
        event_type = input_data.get("event_type", "info")
        message = input_data.get("message", "")
        agent_name = input_data.get("agent_name", "unknown")
        
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "agent": agent_name,
            "message": message
        }
        
        if event_type == "error":
            logger.error(f"[{agent_name}] {message}")
            self.metrics["failed_requests"] += 1
        else:
            logger.info(f"[{agent_name}] {message}")
            self.metrics["successful_requests"] += 1
        
        self.metrics["total_requests"] += 1
        self.metrics["agent_calls"][agent_name] = self.metrics["agent_calls"].get(agent_name, 0) + 1
        
        return {
            "operation": "log",
            "log_entry": log_entry,
            "status": "success"
        }
    
    def _get_metrics(self) -> Dict:
        """Get system metrics"""
        return {
            "operation": "metrics",
            "metrics": self.metrics,
            "status": "success"
        }
    
    def _safety_check(self, input_data: Dict) -> Dict:
        """Perform safety check on content"""
        content = input_data.get("content", "")
        
        # Basic safety checks (in production, use more sophisticated methods)
        safety_issues = []
        
        if len(content) > 50000:
            safety_issues.append("Content too long")
        
        is_safe = len(safety_issues) == 0
        
        return {
            "operation": "safety_check",
            "is_safe": is_safe,
            "issues": safety_issues,
            "status": "success"
        }
