import requests

BASE_URL = "http://shop-xo.hctestedu.com/index.php?s=/index/user/login.html"
HEADERS = {"X-Requested-With": "XMLHttpRequest"}


def login(accounts, pwd):
    """发送登录请求，返回 response 对象。"""
    payload = {"accounts": accounts, "pwd": pwd, "type": "username"}
    return requests.post(BASE_URL, data=payload, headers=HEADERS, timeout=10)


def test_login_success():
    """正向用例：正确账号 + 正确密码，应登录成功。"""
    resp = login("admin", "123456")
    assert resp.status_code == 200
    assert resp.json()["code"] == 0


def test_login_wrong_password():
    """逆向用例：正确账号 + 错误密码，应登录失败。"""
    resp = login("admin", "wrong_password_123")
    assert resp.status_code == 200
    assert resp.json()["code"] == -4


def test_login_empty_account():
    """逆向用例：账号为空，应登录失败。"""
    resp = login("", "123456")
    assert resp.status_code == 200
    assert resp.json()["code"] == -1


def test_login_sql_injection_attempt():
    """安全用例：账号字段尝试 SQL 注入，不应绕过认证。"""
    resp = login("' OR '1'='1", "anything")
    assert resp.json()["code"] != 0, "SQL注入尝试不应登录成功"


if __name__ == "__main__":
    # 手动调试入口：直接运行 python test_login.py 可看到四组请求的真实返回
    # 如果 pytest 断言失败，先用这个看接口实际返回的 code 是多少，再改上面的断言
    cases = [
        ("正确账号+正确密码", "admin", "123456"),
        ("正确账号+错误密码", "admin", "wrong_password_123"),
        ("账号为空", "", "123456"),
        ("SQL注入尝试", "' OR '1'='1", "anything"),
    ]
    for name, accounts, pwd in cases:
        r = login(accounts, pwd)
        print(f"[{name}] HTTP {r.status_code} -> {r.text}")