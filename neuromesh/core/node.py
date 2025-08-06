"""
Core node implementation for NeuroMesh distributed AI system.
"""
import asyncio
import uuid
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum


class NodeStatus(Enum):
    IDLE = "idle"
    PROCESSING = "processing"
    ERROR = "error"
    OFFLINE = "offline"


@dataclass
class NodeInfo:
    node_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: NodeStatus = NodeStatus.IDLE
    capabilities: List[str] = field(default_factory=list)
    load: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)


class Node:
    """Base node class for NeuroMesh network."""
    
    def __init__(self, node_id: Optional[str] = None, capabilities: Optional[List[str]] = None):
        self.info = NodeInfo(
            node_id=node_id or str(uuid.uuid4()),
            capabilities=capabilities or []
        )
        self._tasks: Dict[str, asyncio.Task] = {}
    
    async def start(self):
        """Start the node."""
        self.info.status = NodeStatus.IDLE
        print(f"Node {self.info.node_id} started")
    
    async def stop(self):
        """Stop the node and cleanup."""
        self.info.status = NodeStatus.OFFLINE
        for task in self._tasks.values():
            task.cancel()
        await asyncio.gather(*self._tasks.values(), return_exceptions=True)
        self._tasks.clear()
        print(f"Node {self.info.node_id} stopped")
    
    async def process_task(self, task_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process a task."""
        self.info.status = NodeStatus.PROCESSING
        try:
            # Simulate processing
            await asyncio.sleep(0.1)
            result = {"task_id": task_id, "status": "completed", "result": data}
            return result
        except Exception as e:
            self.info.status = NodeStatus.ERROR
            return {"task_id": task_id, "status": "error", "error": str(e)}
        finally:
            self.info.status = NodeStatus.IDLE
    
    def get_status(self) -> Dict[str, Any]:
        """Get current node status."""
        return {
            "node_id": self.info.node_id,
            "status": self.info.status.value,
            "capabilities": self.info.capabilities,
            "load": self.info.load,
            "active_tasks": len(self._tasks)
        }