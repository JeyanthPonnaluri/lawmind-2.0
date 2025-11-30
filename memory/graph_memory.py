"""Knowledge graph memory system for tracking concepts and relationships"""

import json
from typing import Dict, List, Optional, Set
from pathlib import Path
from datetime import datetime
import networkx as nx
from loguru import logger
from configs import settings


class MemoryGraph:
    """Knowledge graph for storing user interactions and concept relationships"""
    
    def __init__(self, graph_path: Optional[str] = None):
        """Initialize memory graph"""
        self.graph_path = graph_path or settings.memory_graph_path
        self.graph = nx.DiGraph()
        self.load_graph()
        logger.info("Initialized Memory Graph")
    
    def load_graph(self) -> None:
        """Load graph from disk"""
        try:
            if Path(self.graph_path).exists():
                with open(self.graph_path, 'r') as f:
                    data = json.load(f)
                    self.graph = nx.node_link_graph(data)
                logger.info(f"Loaded graph with {self.graph.number_of_nodes()} nodes")
            else:
                logger.info("No existing graph found, starting fresh")
        except Exception as e:
            logger.error(f"Error loading graph: {str(e)}")
    
    def save_graph(self) -> None:
        """Save graph to disk"""
        try:
            Path(self.graph_path).parent.mkdir(parents=True, exist_ok=True)
            data = nx.node_link_data(self.graph)
            with open(self.graph_path, 'w') as f:
                json.dump(data, f, indent=2)
            logger.info(f"Saved graph with {self.graph.number_of_nodes()} nodes")
        except Exception as e:
            logger.error(f"Error saving graph: {str(e)}")
    
    def add_concept(
        self,
        concept_id: str,
        concept_type: str,
        attributes: Optional[Dict] = None
    ) -> None:
        """Add a concept node to the graph"""
        attrs = attributes or {}
        attrs.update({
            "type": concept_type,
            "created_at": datetime.now().isoformat(),
            "access_count": 0
        })
        
        if self.graph.has_node(concept_id):
            # Update existing node
            self.graph.nodes[concept_id].update(attrs)
            self.graph.nodes[concept_id]["access_count"] += 1
        else:
            # Add new node
            self.graph.add_node(concept_id, **attrs)
        
        self.save_graph()
    
    def add_relationship(
        self,
        source: str,
        target: str,
        relationship_type: str,
        attributes: Optional[Dict] = None
    ) -> None:
        """Add a relationship edge between concepts"""
        attrs = attributes or {}
        attrs.update({
            "type": relationship_type,
            "created_at": datetime.now().isoformat()
        })
        
        self.graph.add_edge(source, target, **attrs)
        self.save_graph()
    
    def get_related_concepts(
        self,
        concept_id: str,
        max_depth: int = 2
    ) -> List[Dict]:
        """Get concepts related to a given concept"""
        if not self.graph.has_node(concept_id):
            return []
        
        related = []
        visited = set()
        
        def traverse(node, depth):
            if depth > max_depth or node in visited:
                return
            visited.add(node)
            
            # Get neighbors
            for neighbor in self.graph.neighbors(node):
                edge_data = self.graph.edges[node, neighbor]
                related.append({
                    "concept": neighbor,
                    "relationship": edge_data.get("type", "related"),
                    "depth": depth,
                    "attributes": dict(self.graph.nodes[neighbor])
                })
                traverse(neighbor, depth + 1)
        
        traverse(concept_id, 1)
        return related
    
    def get_concept_history(self, concept_id: str) -> Optional[Dict]:
        """Get history and attributes of a concept"""
        if self.graph.has_node(concept_id):
            return dict(self.graph.nodes[concept_id])
        return None
    
    def add_user_interaction(
        self,
        query: str,
        concepts: List[str],
        session_id: str
    ) -> None:
        """Record a user interaction"""
        interaction_id = f"interaction_{datetime.now().timestamp()}"
        
        # Add interaction node
        self.add_concept(
            interaction_id,
            "interaction",
            {
                "query": query,
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }
        )
        
        # Link to concepts
        for concept in concepts:
            self.add_relationship(interaction_id, concept, "mentioned")
    
    def get_session_context(self, session_id: str, limit: int = 10) -> List[Dict]:
        """Get recent interactions for a session"""
        interactions = []
        
        for node, data in self.graph.nodes(data=True):
            if data.get("type") == "interaction" and data.get("session_id") == session_id:
                interactions.append({
                    "id": node,
                    "query": data.get("query"),
                    "timestamp": data.get("timestamp"),
                    "concepts": list(self.graph.neighbors(node))
                })
        
        # Sort by timestamp and limit
        interactions.sort(key=lambda x: x["timestamp"], reverse=True)
        return interactions[:limit]
    
    def get_frequently_accessed_concepts(self, limit: int = 20) -> List[Dict]:
        """Get most frequently accessed concepts"""
        concepts = []
        
        for node, data in self.graph.nodes(data=True):
            if data.get("type") != "interaction":
                concepts.append({
                    "id": node,
                    "type": data.get("type"),
                    "access_count": data.get("access_count", 0),
                    "created_at": data.get("created_at")
                })
        
        concepts.sort(key=lambda x: x["access_count"], reverse=True)
        return concepts[:limit]
    
    def export_graph_data(self) -> Dict:
        """Export graph data for visualization"""
        nodes = []
        edges = []
        
        for node, data in self.graph.nodes(data=True):
            nodes.append({
                "id": node,
                **data
            })
        
        for source, target, data in self.graph.edges(data=True):
            edges.append({
                "source": source,
                "target": target,
                **data
            })
        
        return {
            "nodes": nodes,
            "edges": edges,
            "stats": {
                "node_count": self.graph.number_of_nodes(),
                "edge_count": self.graph.number_of_edges()
            }
        }
