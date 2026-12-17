def check_status(code: int) -> str:
    return "OK" if code == 200 else "ERROR"

if __name__ == "__main__":
    print(check_status(200))
