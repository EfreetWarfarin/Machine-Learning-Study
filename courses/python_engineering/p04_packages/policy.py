def limit(config: dict) -> int:
    # bool 是 int 的子类，库存配置只接受真正的整数
    if not isinstance(config, dict) or type(config.get("limit")) is not int or config["limit"] < 0:
        raise ValueError("invalid limit")
    return config["limit"]
