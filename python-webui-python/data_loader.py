import json
import base64
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_all_data():
    """加载 data/ 目录下的所有 mock 数据，启动时调用一次。"""

    # JSON: 53 条人物记录
    with open(DATA_DIR / "json.json", "r", encoding="utf-8") as f:
        json_list = json.load(f)

    # 文本: 53 行中文短句
    with open(DATA_DIR / "text.txt", "r", encoding="utf-8") as f:
        text_list = [line.strip() for line in f if line.strip()]

    # 数字: 49 个整数
    with open(DATA_DIR / "number.txt", "r", encoding="utf-8") as f:
        number_list = [int(line.strip()) for line in f if line.strip()]

    # 图片: 预编码为 base64，避免每次推送时重复编码
    imgs_dir = DATA_DIR / "imgs"
    image_list = []
    for img_path in sorted(imgs_dir.iterdir()):
        if img_path.suffix.lower() in (".jpg", ".jpeg"):
            raw = img_path.read_bytes()
            b64 = base64.b64encode(raw).decode("ascii")
            image_list.append({
                "filename": img_path.name,
                "base64": b64,
            })

    return json_list, text_list, number_list, image_list
