"""
NeuroMesh: Self-Healing Distributed AI Swarm

A revolutionary distributed AI system that creates collective intelligence
across heterogeneous hardware using gpt-oss models.
"""

__version__ = "0.1.0"
__author__ = "NeuroMesh Team"

from .core.mesh_node import MeshNode
from .core.coordinator import CoordinatorNode
from .core.mesh_network import MeshNetwork
from .reasoning.distributed_cot import DistributedChainOfThought
from .protocols.harmony_mesh import HarmonyMeshProtocol

__all__ = [
    "MeshNode",
    "CoordinatorNode", 
    "MeshNetwork",
    "DistributedChainOfThought",
    "HarmonyMeshProtocol"
]