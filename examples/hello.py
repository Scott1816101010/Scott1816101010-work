"""一个简单的示例脚本。

运行方式：python examples/hello.py
"""
from datetime import datetime


def greet(name: str) -> str:
    """返回一句带时间戳的问候。"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"你好，{name}！现在是 {now}"


if __name__ == "__main__":
    print(greet("Boss"))
