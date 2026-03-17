import asyncio
import random
import logging

import data_loader
import global_state
import ws_server
from pathlib import Path
from datetime import datetime
import asyncio

# 异步队列：日志 Handler 写入，log_pusher_task 消费并通过 WebSocket 广播
log_queue = asyncio.Queue()

logger = logging.getLogger(__name__)


class WebSocketLogHandler(logging.Handler):
    """自定义 Handler，将日志记录放入 asyncio.Queue 供 WebSocket 推送。"""

    def emit(self, record):
        try:
            msg = self.format(record)
            log_entry = {
                "message": msg,
                "level": record.levelname,
                "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            }
            # print(log_entry)
            log_queue.put_nowait(log_entry)
        except Exception:
            self.handleError(record)

async def data_selector_task(json_list, text_list, number_list, image_list):
    """以 1-2 秒随机间隔，从各数据源随机选取内容存入全局变量。"""
    while True:
        delay = round(random.uniform(1, 2), 2)
        await asyncio.sleep(delay)

        global_state.json_data = random.choice(json_list)
        global_state.text_data = random.choice(text_list)
        global_state.number_data = random.choice(number_list)
        global_state.image_data = random.choice(image_list)

        logger.info(
            "已更新全局变量: json=%s, text=%s, number=%d, image=%s",
            global_state.json_data["名称"],
            global_state.text_data[:10],
            global_state.number_data,
            global_state.image_data["filename"],
        )
        logger.warning("这是一个警告日志示例")
        logger.error("这是一个错误日志示例")


async def log_pusher_task():
    """从日志队列中取出日志条目，通过 WebSocket 广播。"""
    while True:
        # await asyncio.sleep(1)
        log_entry = await log_queue.get()
        message = {
            "type": "log",
            "payload": log_entry,
        }
        await ws_server.broadcast(message)


async def ws_broadcaster_task():
    """每隔 1 秒将全局变量内容通过 WebSocket 广播给所有客户端。"""
    while True:
        await asyncio.sleep(1)
        if global_state.json_data is None:
            continue

        message = {
            "type": "data",
            "payload": {
                "json_data": global_state.json_data,
                "text_data": global_state.text_data,
                "number_data": global_state.number_data,
                "image_data": global_state.image_data,
            },
        }
        await ws_server.broadcast(message)

async def self_talking_task():
    """碎碎念，一直不断重复的自言自语，模拟日志输出。日志类型也随机是info、warning、error，内容也随机。"""
    while True:
        await asyncio.sleep(random.uniform(0.1, 1))
        log_type = random.choice(["info", "warning", "error"])
        log_content = random.choice([
            "这是一个自言自语的日志示例。",
            "我在不断地说话，模拟日志输出。",
            "日志类型随机，内容也随机。",
            "希望这些日志能帮助调试和监控系统。",
            "日志记录是开发中非常重要的一部分。",
            "通过日志，我们可以了解系统的运行状态和问题所在。",
            "这是一个有趣的日志示例，展示了自言自语的能力。",
        ])
        if log_type == "info":
            logger.info(log_content)
        elif log_type == "warning":
            logger.warning(log_content)
        else:
            logger.error(log_content)


async def main():
    # 配置日志系统
    log_dir = Path(__file__).resolve().parent.parent / "log"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding="UTF-8"),  # 写入文件
            logging.StreamHandler(),  # 同时打印到屏幕
            WebSocketLogHandler()
        ]
    )

    logger.info("正在加载数据文件...")
    json_list, text_list, number_list, image_list = data_loader.load_all_data()
    logger.info(
        "数据加载完成: %d条JSON, %d条文本, %d个数字, %d张图片",
        len(json_list), len(text_list), len(number_list), len(image_list),
    )

    # 初始化全局变量，确保第一个连接的客户端立即收到数据
    global_state.json_data = random.choice(json_list)
    global_state.text_data = random.choice(text_list)
    global_state.number_data = random.choice(number_list)
    global_state.image_data = random.choice(image_list)
    logger.info("WebSocket 服务器启动在 ws://localhost:8765")

    await asyncio.gather(
        ws_server.start_server("localhost", 8765),
        data_selector_task(json_list, text_list, number_list, image_list),
        ws_broadcaster_task(),
        log_pusher_task(),
        self_talking_task(),
    )


if __name__ == "__main__":
    asyncio.run(main())
