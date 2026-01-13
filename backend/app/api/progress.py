from fastapi import WebSocket

class ProgressManager:
    def __init__(self):
        self.connections = {}

    async def connect(self, websocket: WebSocket, job_id: str):
        await websocket.accept()
        self.connections[job_id] = websocket

    async def send(self, job_id: str, message: str, percent: int):
        ws = self.connections.get(job_id)
        if ws:
            await ws.send_json({
                "message": message,
                "progress": percent
            })

    def disconnect(self, job_id: str):
        self.connections.pop(job_id, None)

progress_manager = ProgressManager()
