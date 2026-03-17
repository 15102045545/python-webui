# 全局变量 —— 由 data_selector_task 更新，由 ws_broadcaster_task 读取并推送

json_data = None      # 当前选中的 JSON 记录 (dict)
text_data = None      # 当前选中的文本 (str)
number_data = None    # 当前选中的数字 (int)
image_data = None     # 当前选中的图片 {"filename": str, "base64": str}
