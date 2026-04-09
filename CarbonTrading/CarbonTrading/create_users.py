from django.contrib.auth.models import User
#批量添加测试用户
test_users = [
    {"username": "admin", "email": "admin@example.com", "password": "admin123"},
    {"username": "user", "email": "user@example.com", "password": "user123"},
    {"username": "13800138000", "email": "13800138000@example.com", "password": "test123"},
    {"username": "12345678910", "email": "12345678910@example.com", "password": "123456"},
]

for user in test_users:
    if not User.objects.filter(username=user["username"]).exists():
        User.objects.create_user(username=user["username"], email=user["email"], password=user["password"])
        print(f"用户 {user['username']} 创建成功")
    else:
        print(f"用户 {user['username']} 已存在")

# 在项目终端进入Django shell就输入：python manage.py shell
#      在Django shell中输入：
# exec(open(r"D:\DjangoProjects\CarbonTrading\CarbonTrading\create_users.py", encoding="utf-8").read())
# 然后会添加用户成功

