# 登录模块测试实践（个人项目）

## 被测对象
ShopXO 开源商城登录接口（公开测试环境）：

- 接口：`POST http://shop-xo.hctestedu.com/index.php?s=/index/user/login.html`
- 请求头：`X-Requested-With: XMLHttpRequest`
- 请求体：`accounts`、`pwd`、`type=username`
- 返回：JSON，`code=0` 表示成功，非 0 为各类失败

## 做了什么
- 设计 20 条测试用例，覆盖 **功能、边界值、安全、协议** 四个维度（见 `test_cases.md`）
- 使用 **Postman** 对登录接口进行调试，验证正确密码、错误密码、空账号等场景（截图见 `screenshots/`）
- 使用 **Python + Requests + Pytest** 编写 4 条核心用例的自动化脚本
- 输出测试报告，记录 3 项风险（见 `test_report.md`）

## 如何运行
```bash
pip install -r requirements.txt
pytest test_login.py -v
```

预期输出：`4 passed`。

## 目录结构
```
login-test-portfolio/
├── README.md
├── requirements.txt
├── test_login.py
├── test_cases.md
├── test_report.md
└── screenshots/
    ├── postman_success.png
    ├── postman_wrong_pwd.png
    └── postman_empty_account.png
```

## 关键发现（风险记录）
1. 接口未对连续失败登录进行限制，存在暴力破解风险
2. "账号不存在"与"密码错误"可能返回不同业务码，存在账号枚举风险
3. 超长/特殊字符输入未返回友好错误提示，部分场景返回 5xx