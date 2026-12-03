"""
汪昱帆遗留的神秘代码，似乎用不上
"""
from __future__ import annotations

import sys

from main import main, parse_args


def _run() -> int:
    print(
        "[deprecated] running_web.py 已废弃，可能被移除！"
        "请改用 main.py！",
        "正在启动 main.py...\n",
        file=sys.stderr,
    )
    main(parse_args(sys.argv[1:]))
    return 0


if __name__ == "__main__":
    raise SystemExit(_run())
