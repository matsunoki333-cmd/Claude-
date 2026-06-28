def greet(name: str = "世界") -> str:
    return f"こんにちは、{name}さん！よろしくお願いします！"


if __name__ == "__main__":
    print(greet())
