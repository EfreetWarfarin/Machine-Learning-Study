import json


def bookstore(path, body, catalog):
    # 内存协议演练，不启动监听端口
    if path != "/lookup":
        return 404, {"error": "route"}
    try:
        item = json.loads(body)
    except json.JSONDecodeError:
        return 400, {"error": "json"}
    if not isinstance(item, dict) or not isinstance(item.get("isbn"), str):
        return 400, {"error": "schema"}
    return 200, {"available": item["isbn"] in catalog}


if __name__ == "__main__":
    print(bookstore("/lookup", '{"isbn":"A"}', {"A"}))
