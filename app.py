def add(a, b):
    """2つの数値を加算する"""
    return a + b


def subtract(a, b):
    """2つの数値を減算する"""
    return a - b


def main():
    result_add = add(10, 20)
    result_subtract = subtract(20, 10)

    print(f"加算結果：{result_add}")
    print(f"減算結果：{result_subtract}")


if __name__ == "__main__":
    main()
