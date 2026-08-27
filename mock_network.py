import random

class MockNetworkManager:
    def __init__(self):
        self.servers = {
            "web-01": {"status": "online", "cpu_usage": 45},
            "web-02": {"status": "offline", "cpu_usage": 0},
            "db-01": {"status": "online", "cpu_usage": 88}
        }

    def check_server_status(self, server_id: str) -> str:
        server = self.servers.get(server_id)
        if not server:
            return f"Error: Server {server_id} not found."
        
        return f"Server {server_id} is {server['status']} with {server['cpu_usage']}% CPU usage."

    def restart_server(self, server_id: str) -> str:
        server = self.servers.get(server_id)
        if not server:
            return f"Error: Server {server_id} not found."
        
        self.servers[server_id]["status"] = "online"
        self.servers[server_id]["cpu_usage"] = random.randint(10, 30)
        return f"Success: Server {server_id} has been restarted."
