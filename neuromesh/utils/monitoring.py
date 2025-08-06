"""
Monitoring and metrics collection for NeuroMesh.
"""
import time
import asyncio
from typing import Dict, Any, List
from dataclasses import dataclass, field


@dataclass
class NetworkMetrics:
    """Network performance metrics."""
    timestamp: float = field(default_factory=time.time)
    total_nodes: int = 0
    active_connections: int = 0
    messages_per_second: float = 0.0
    average_latency: float = 0.0
    reasoning_tasks_completed: int = 0
    network_health: float = 1.0


class NeuroMeshMonitor:
    """Real-time monitoring for NeuroMesh networks."""
    
    def __init__(self, mesh_network):
        self.mesh_network = mesh_network
        self.metrics_history: List[NetworkMetrics] = []
        self.monitoring_active = False
        self.monitor_task = None
    
    async def start_monitoring(self, interval: float = 5.0):
        """Start continuous network monitoring."""
        self.monitoring_active = True
        self.monitor_task = asyncio.create_task(self._monitor_loop(interval))
        print(f"📊 Started NeuroMesh monitoring (interval: {interval}s)")
    
    async def stop_monitoring(self):
        """Stop network monitoring."""
        self.monitoring_active = False
        if self.monitor_task:
            self.monitor_task.cancel()
            try:
                await self.monitor_task
            except asyncio.CancelledError:
                pass
        print("⏹️  Stopped NeuroMesh monitoring")
    
    async def _monitor_loop(self, interval: float):
        """Main monitoring loop."""
        while self.monitoring_active:
            try:
                metrics = await self._collect_metrics()
                self.metrics_history.append(metrics)
                
                # Keep only last 100 metrics
                if len(self.metrics_history) > 100:
                    self.metrics_history.pop(0)
                
                await asyncio.sleep(interval)
            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"⚠️  Monitoring error: {e}")
                await asyncio.sleep(interval)
    
    async def _collect_metrics(self) -> NetworkMetrics:
        """Collect current network metrics."""
        status = self.mesh_network.get_network_status()
        
        # Calculate network health
        expected_connections = max(1, status['total_nodes'] * (status['total_nodes'] - 1) / 2)
        actual_connections = status['topology']['total_connections'] / 2  # Bidirectional
        health = min(1.0, actual_connections / expected_connections) if expected_connections > 0 else 1.0
        
        return NetworkMetrics(
            total_nodes=status['total_nodes'],
            active_connections=int(actual_connections),
            network_health=health,
            reasoning_tasks_completed=getattr(self.mesh_network.coordinator, 'completed_tasks', 0)
        )
    
    def get_current_metrics(self) -> Dict[str, Any]:
        """Get the most recent metrics."""
        if not self.metrics_history:
            return {"error": "No metrics available"}
        
        latest = self.metrics_history[-1]
        return {
            "timestamp": latest.timestamp,
            "total_nodes": latest.total_nodes,
            "active_connections": latest.active_connections,
            "network_health": f"{latest.network_health:.2%}",
            "reasoning_tasks_completed": latest.reasoning_tasks_completed,
            "monitoring_duration": time.time() - self.metrics_history[0].timestamp if len(self.metrics_history) > 1 else 0
        }
    
    def get_health_report(self) -> Dict[str, Any]:
        """Generate a comprehensive health report."""
        if not self.metrics_history:
            return {"error": "No metrics available"}
        
        recent_metrics = self.metrics_history[-10:] if len(self.metrics_history) >= 10 else self.metrics_history
        
        avg_health = sum(m.network_health for m in recent_metrics) / len(recent_metrics)
        avg_nodes = sum(m.total_nodes for m in recent_metrics) / len(recent_metrics)
        
        return {
            "overall_health": f"{avg_health:.2%}",
            "average_nodes": f"{avg_nodes:.1f}",
            "stability": "stable" if avg_health > 0.8 else "degraded" if avg_health > 0.5 else "critical",
            "uptime": time.time() - self.metrics_history[0].timestamp,
            "total_samples": len(self.metrics_history)
        }