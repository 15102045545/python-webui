import asyncio
import json as json_module
import websockets

connected_clients = set()


async def handler(websocket):
    """处理新的 WebSocket 连接。"""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            pass  # 客户端不发送有意义的消息，但需要接收循环来检测断开
    finally:
        connected_clients.discard(websocket)


async def broadcast(message_dict):
    """向所有已连接的客户端广播 JSON 消息。"""
    if not connected_clients:
        return
    text = json_module.dumps(message_dict, ensure_ascii=False)
    websockets.broadcast(connected_clients, text)


async def start_server(host="localhost", port=8765):
    """启动 WebSocket 服务器。"""
    async with websockets.serve(handler, host, port):
        await asyncio.Future()  # 永久运行
