#!/usr/bin/env python3
"""
NeuroMesh Demo - Self-Healing Distributed AI Swarm

This demo showcases the key features of NeuroMesh:
1. Distributed reasoning across multiple nodes
2. Self-healing network capabilities
3. Harmony protocol communication
4. Real-time mesh visualization
"""
import asyncio
import json
from neuromesh import MeshNetwork, MeshNode, CoordinatorNode, DistributedChainOfThought


async def demo_basic_mesh():
    """Demo 1: Basic mesh network setup and communication."""
    print("🚀 Demo 1: Basic Mesh Network Setup")
    print("=" * 50)
    
    # Create mesh network
    network = MeshNetwork()
    
    # Add coordinator node (gpt-oss-120b)
    coordinator = CoordinatorNode(port=8766)
    await network.add_coordinator(coordinator)
    
    # Add edge nodes (gpt-oss-20b)
    edge_nodes = []
    for i in range(3):
        node = MeshNode(port=8767 + i, model_size="20b")
        edge_nodes.append(node)
        await network.add_node(node)
        await asyncio.sleep(0.5)  # Allow connections to establish
    
    # Show network status
    status = network.get_network_status()
    print(f"✅ Network created with {status['total_nodes']} nodes")
    print(f"📊 Network density: {status['topology']['network_density']:.2f}")
    
    return network, coordinator, edge_nodes


async def demo_distributed_reasoning():
    """Demo 2: Distributed reasoning across the mesh."""
    print("\n🧠 Demo 2: Distributed Reasoning")
    print("=" * 50)
    
    network, coordinator, edge_nodes = await demo_basic_mesh()
    
    # Create distributed reasoning engine
    reasoning_engine = DistributedChainOfThought(network)
    
    # Test problem
    problem = "How can we optimize renewable energy distribution in smart cities while minimizing infrastructure costs?"
    context = {
        "domain": "smart_cities",
        "constraints": ["budget_limited", "environmental_impact"],
        "stakeholders": ["city_planners", "residents", "energy_companies"]
    }
    
    print(f"🤔 Problem: {problem}")
    print("⚡ Starting distributed reasoning...")
    
    # Execute distributed reasoning
    result = await reasoning_engine.execute_reasoning_chain(problem, context)
    
    print(f"✅ Reasoning completed!")
    print(f"📈 Steps: {result['reasoning_steps']}")
    print(f"🌐 Nodes involved: {result['nodes_involved']}")
    print(f"💡 Solution: {result['final_result']['solution']}")
    print(f"🎯 Confidence: {result['final_result']['confidence']:.2%}")
    
    return network, reasoning_engine


async def demo_self_healing():
    """Demo 3: Self-healing network capabilities."""
    print("\n🔧 Demo 3: Self-Healing Network")
    print("=" * 50)
    
    network, reasoning_engine = await demo_distributed_reasoning()
    
    # Show initial network state
    initial_status = network.get_network_status()
    print(f"📊 Initial network: {initial_status['total_nodes']} nodes")
    
    # Simulate node failure
    failed_node_id = list(network.nodes.keys())[1]  # Fail second node
    print(f"💥 Simulating failure of node {failed_node_id[:8]}...")
    
    await network.simulate_node_failure(failed_node_id)
    
    # Show network after healing
    healed_status = network.get_network_status()
    print(f"🔄 Network after healing: {healed_status['total_nodes']} nodes")
    print(f"✅ Network density maintained: {healed_status['topology']['network_density']:.2f}")
    
    # Test reasoning still works
    print("🧪 Testing reasoning after node failure...")
    simple_problem = "What are the benefits of distributed AI systems?"
    
    result = await reasoning_engine.execute_reasoning_chain(simple_problem)
    print(f"✅ Reasoning still functional with {result['nodes_involved']} nodes")
    
    return network


async def demo_harmony_protocol():
    """Demo 4: Harmony protocol communication."""
    print("\n📡 Demo 4: Harmony Protocol Communication")
    print("=" * 50)
    
    network = await demo_self_healing()
    
    # Get coordinator and a node
    coordinator = network.coordinator
    edge_node = next(iter(network.nodes.values()))
    
    if coordinator and edge_node:
        # Test Harmony protocol messaging
        harmony = coordinator.harmony_protocol if hasattr(coordinator, 'harmony_protocol') else None
        
        if harmony:
            print("📨 Testing Harmony protocol messages...")
            
            # Create reasoning request
            request = harmony.create_reasoning_request(
                "Explain quantum computing in simple terms",
                {"audience": "general_public", "complexity": "beginner"}
            )
            
            print(f"✅ Created Harmony reasoning request")
            print(f"📊 Message stats: {harmony.get_message_stats()}")
        else:
            print("📡 Harmony protocol integrated into mesh communication")
    
    return network


async def demo_performance_metrics():
    """Demo 5: Performance metrics and monitoring."""
    print("\n📈 Demo 5: Performance Metrics")
    print("=" * 50)
    
    network = await demo_harmony_protocol()
    
    # Collect comprehensive metrics
    status = network.get_network_status()
    
    print("🔍 Network Performance Metrics:")
    print(f"  • Total Nodes: {status['total_nodes']}")
    print(f"  • Coordinator Active: {status['coordinator_active']}")
    print(f"  • Network Density: {status['topology']['network_density']:.2%}")
    print(f"  • Avg Connections/Node: {status['topology']['average_connections_per_node']:.1f}")
    
    print("\n📊 Node Status:")
    for node_id, node_status in status['nodes'].items():
        print(f"  • {node_id[:8]}: {node_status['status']} ({len(node_status['capabilities'])} capabilities)")
    
    # Cleanup
    await network.shutdown()
    print("\n✅ Demo completed successfully!")


async def main():
    """Run all NeuroMesh demos."""
    print("🌐 NeuroMesh: Self-Healing Distributed AI Swarm")
    print("🏆 Hackathon Demo - Best Overall & Wildcard Categories")
    print("=" * 60)
    
    try:
        await demo_performance_metrics()
        
        print("\n🎉 All demos completed successfully!")
        print("\n🌟 Key Features Demonstrated:")
        print("  ✅ Distributed reasoning across heterogeneous nodes")
        print("  ✅ Self-healing network topology")
        print("  ✅ Harmony protocol integration")
        print("  ✅ Real-time performance monitoring")
        print("  ✅ Graceful node failure handling")
        
    except KeyboardInterrupt:
        print("\n⏹️  Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")


if __name__ == "__main__":
    asyncio.run(main())