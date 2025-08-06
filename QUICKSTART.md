# NeuroMesh Quick Start Guide

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd neuromesh

# Install dependencies
pip install -r requirements.txt

# Install NeuroMesh
pip install -e .
```

## Basic Usage

### 1. Run the Demo

```bash
python demo.py
```

This will demonstrate all key features:
- Mesh network creation
- Distributed reasoning
- Self-healing capabilities
- Performance monitoring

### 2. Run Tests

```bash
python test_neuromesh.py
```

### 3. Basic API Usage

```python
import asyncio
from neuromesh import MeshNetwork, MeshNode, CoordinatorNode

async def main():
    # Create network
    network = MeshNetwork()
    
    # Add coordinator (gpt-oss-120b)
    coordinator = CoordinatorNode(port=8766)
    await network.add_coordinator(coordinator)
    
    # Add edge nodes (gpt-oss-20b)
    for i in range(3):
        node = MeshNode(port=8767 + i, model_size="20b")
        await network.add_node(node)
    
    # Start distributed reasoning
    task_id = await network.start_distributed_reasoning(
        "How can AI help solve climate change?",
        {"domain": "environmental_science", "urgency": "high"}
    )
    
    # Get result
    result = await network.get_reasoning_result(task_id)
    print(f"Solution: {result['solution']}")
    print(f"Confidence: {result['confidence']:.2%}")
    
    # Cleanup
    await network.shutdown()

asyncio.run(main())
```

## Key Features Demonstrated

### ✅ Distributed Reasoning
- Complex problems split across multiple nodes
- Parallel processing using gpt-oss models
- Collective intelligence emergence

### ✅ Self-Healing Network
- Automatic node failure detection
- Network topology reconstruction
- Graceful degradation

### ✅ Harmony Protocol
- Standardized mesh communication
- Message routing and delivery
- Protocol versioning

### ✅ Real-time Monitoring
- Network health metrics
- Performance tracking
- Node status monitoring

## Architecture Highlights

- **Coordinator Nodes**: Use gpt-oss-120b for complex reasoning and task coordination
- **Edge Nodes**: Use gpt-oss-20b for distributed processing
- **Mesh Networking**: WebSocket-based peer-to-peer communication
- **Chain-of-Thought**: Distributed reasoning across the network

## Hackathon Categories

### 🏆 Best Overall
- Revolutionary distributed AI architecture
- Novel use of gpt-oss models in complementary roles
- Self-healing network capabilities
- Real-world applicability

### 🎯 Wildcard (Most Unexpected Use)
- First truly decentralized AI reasoning network
- AI models thinking collectively across devices
- Emergent intelligence from distributed processing
- Paradigm shift from centralized to mesh AI

## Next Steps

1. **Explore the Code**: Check out the modular architecture in `neuromesh/`
2. **Run Demos**: Experience the self-healing capabilities
3. **Extend Functionality**: Add new node types or reasoning patterns
4. **Deploy**: Test on multiple devices for true distributed operation

## Support

- Check `ARCHITECTURE.md` for detailed technical documentation
- Review demo code for implementation examples
- Examine test files for usage patterns