# NeuroMesh Architecture

## Overview

NeuroMesh is a self-healing distributed AI swarm that creates collective intelligence across heterogeneous hardware using gpt-oss models. The system implements a novel distributed chain-of-thought reasoning architecture with automatic network healing capabilities.

## Core Components

### 1. Node Layer (`neuromesh/core/`)

#### `Node` (Base Class)
- Basic node functionality with lifecycle management
- Task processing capabilities
- Status monitoring and reporting

#### `MeshNode` (Enhanced Node)
- WebSocket-based mesh networking
- Peer discovery and connection management
- Message routing and broadcasting
- Supports gpt-oss-20b for edge computing

#### `CoordinatorNode` (Specialized Node)
- Extends MeshNode with coordination capabilities
- Manages distributed reasoning tasks
- Problem decomposition and result synthesis
- Uses gpt-oss-120b for complex reasoning

#### `MeshNetwork` (Network Manager)
- Orchestrates the entire mesh network
- Node lifecycle management
- Self-healing network topology
- Performance monitoring and metrics

### 2. Reasoning Layer (`neuromesh/reasoning/`)

#### `DistributedChainOfThought`
- Implements distributed reasoning across nodes
- Breaks complex problems into subtasks
- Coordinates execution across the mesh
- Synthesizes results from multiple nodes

### 3. Protocol Layer (`neuromesh/protocols/`)

#### `HarmonyMeshProtocol`
- Extended Harmony protocol for mesh communication
- Message routing and delivery
- Request/response patterns
- Protocol versioning and compatibility

### 4. Utilities (`neuromesh/utils/`)

#### `NeuroMeshMonitor`
- Real-time network monitoring
- Performance metrics collection
- Health reporting and alerting

## Network Topology

```
┌─────────────────┐
│  Coordinator    │ ← gpt-oss-120b (Complex reasoning)
│   (Port 8766)   │
└─────────┬───────┘
          │
    ┌─────┼─────┐
    │     │     │
┌───▼─┐ ┌─▼─┐ ┌─▼───┐
│Edge │ │Edge│ │Edge │ ← gpt-oss-20b (Distributed processing)
│8767 │ │8768│ │8769 │
└─────┘ └───┘ └─────┘
```

## Communication Flow

1. **Problem Submission**: Client submits complex problem to coordinator
2. **Decomposition**: Coordinator breaks problem into subtasks using gpt-oss-120b
3. **Distribution**: Subtasks distributed to available edge nodes
4. **Processing**: Edge nodes process subtasks using gpt-oss-20b
5. **Collection**: Results collected back to coordinator
6. **Synthesis**: Coordinator synthesizes final answer
7. **Response**: Final result returned to client

## Self-Healing Mechanisms

### Node Failure Detection
- Heartbeat monitoring between nodes
- Connection timeout detection
- Automatic peer list updates

### Network Healing
- Automatic reconnection of isolated nodes
- Dynamic routing table updates
- Load redistribution after node failure

### Graceful Degradation
- Continued operation with reduced capacity
- Priority-based task scheduling
- Fallback to single-node processing

## Protocol Extensions

### Harmony Protocol Integration
- Message structure standardization
- Routing and delivery guarantees
- Version compatibility handling
- Error recovery mechanisms

## Performance Characteristics

### Scalability
- Horizontal scaling through node addition
- Dynamic load balancing
- Efficient message routing

### Fault Tolerance
- No single point of failure
- Automatic network healing
- Graceful degradation

### Efficiency
- Parallel task processing
- Optimized communication patterns
- Resource-aware task distribution

## Security Considerations

### Network Security
- WebSocket secure connections (WSS) support
- Node authentication mechanisms
- Message encryption capabilities

### Access Control
- Node capability verification
- Task authorization
- Resource usage limits

## Deployment Scenarios

### Edge Computing
- Mobile devices (gpt-oss-20b)
- IoT devices with AI capabilities
- Local processing nodes

### Hybrid Cloud
- Cloud coordinators (gpt-oss-120b)
- Edge processing nodes
- Dynamic scaling based on demand

### Fully Distributed
- Peer-to-peer network topology
- No central coordination required
- Maximum fault tolerance

## Future Enhancements

### Planned Features
- Dynamic model switching based on task complexity
- Advanced routing algorithms
- Machine learning-based load prediction
- Cross-platform mobile applications

### Research Directions
- Emergent behavior analysis
- Collective intelligence metrics
- Adaptive communication protocols
- Quantum-resistant security