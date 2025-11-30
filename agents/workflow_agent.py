"""Workflow Agent - Multi-agent orchestration"""

from typing import Dict, Any, List
from loguru import logger
from .base_agent import BaseAgent
from configs import agent_config


class WorkflowAgent(BaseAgent):
    """Agent for orchestrating multi-agent workflows"""
    
    def __init__(self):
        super().__init__("workflow")
        self.workflows = agent_config.get("workflows", {})
    
    def get_system_instruction(self) -> str:
        return """You are the Workflow Orchestrator Agent for LawMind AI.
Coordinate multiple agents to complete complex legal tasks."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process workflow request"""
        try:
            workflow_name = input_data.get("workflow")
            workflow_input = input_data.get("input", {})
            
            if workflow_name not in self.workflows:
                return {
                    "status": "error",
                    "error": f"Unknown workflow: {workflow_name}"
                }
            
            logger.info(f"Executing workflow: {workflow_name}")
            
            workflow_steps = self.workflows[workflow_name].get("steps", [])
            
            result = {
                "workflow": workflow_name,
                "steps": workflow_steps,
                "execution_plan": self._create_execution_plan(workflow_steps, workflow_input),
                "status": "success"
            }
            
            self.log_execution(input_data, result)
            return result
            
        except Exception as e:
            logger.error(f"Workflow error: {str(e)}")
            return {"status": "error", "error": str(e)}
    
    def _create_execution_plan(self, steps: List[str], workflow_input: Dict) -> List[Dict]:
        """Create execution plan for workflow"""
        plan = []
        
        for i, step in enumerate(steps):
            plan.append({
                "step_number": i + 1,
                "agent": step,
                "status": "pending",
                "input": workflow_input if i == 0 else "output_from_previous_step"
            })
        
        return plan
