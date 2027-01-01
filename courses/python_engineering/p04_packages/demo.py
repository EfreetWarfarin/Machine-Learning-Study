import json
import logging
import time

from .policy import limit


def inspect_stock(raw: str, stock: int, logger: logging.Logger, clock=time.time):
    threshold = limit(json.loads(raw))
    # 业务结果独立返回，日志只记录可重放的事实
    low = stock < threshold
    logger.info(json.dumps({"at": clock(), "stock": stock, "low": low}))
    return low


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    inspect_stock('{"limit": 4}', 3, logging.getLogger("book"))
