import numpy as np

class SCAgent:
    """Supply chain AI agent with sense-plan-act loop."""
    def __init__(self, name="SC-Agent"):
        self.name = name
        self.state = {}
        self.actions_log = []

    def sense(self, data):
        """Ingest current state data."""
        self.state = data
        anomalies = []
        for metric, value in data.items():
            if isinstance(value, (int, float)):
                if metric == "fill_rate" and value < 95: anomalies.append(f"Low fill rate: {value:.1f}%")
                if metric == "days_of_stock" and value < 7: anomalies.append(f"Low DOS: {value:.1f} days")
                if metric == "otd" and value < 93: anomalies.append(f"OTD below target: {value:.1f}%")
        return anomalies

    def plan(self, anomalies):
        """Generate action plan from anomalies."""
        actions = []
        for a in anomalies:
            if "fill rate" in a.lower(): actions.append({"type": "restock", "priority": "high", "reason": a})
            elif "dos" in a.lower(): actions.append({"type": "emergency_order", "priority": "critical", "reason": a})
            elif "otd" in a.lower(): actions.append({"type": "expedite", "priority": "medium", "reason": a})
        return sorted(actions, key=lambda x: {"critical": 0, "high": 1, "medium": 2}.get(x["priority"], 3))

    def act(self, actions):
        """Execute planned actions."""
        results = []
        for action in actions:
            results.append({"action": action["type"], "status": "executed", "priority": action["priority"]})
            self.actions_log.append(action)
        return results

    def run_cycle(self, data):
        """Complete sense-plan-act cycle."""
        anomalies = self.sense(data)
        actions = self.plan(anomalies)
        results = self.act(actions)
        return {"anomalies": len(anomalies), "actions_taken": len(results), "details": results}

if __name__ == "__main__":
    agent = SCAgent("Inventory-Agent")
    data = {"fill_rate": 91.5, "days_of_stock": 4.2, "otd": 89.0, "inventory_turns": 6.5}
    result = agent.run_cycle(data)
    print(f"Anomalies: {result['anomalies']}, Actions: {result['actions_taken']}")
    for d in result["details"]: print(f"  [{d['priority']}] {d['action']}: {d['status']}")
