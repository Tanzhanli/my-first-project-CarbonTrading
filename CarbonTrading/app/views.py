from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# 首页
def index(request):
    return render(request, 'index.html')

# 登录页（改名叫 login_view，避免和 Django 自带的 login 重名）
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, '用户名或密码错误')
            return render(request, 'login.html')
    else:
        return render(request, 'login.html')

# 购买页
def buy_goods(request):
    return render(request, 'buy_goods.html')

# 咨询页
def ask_center(request):
    return render(request, 'ask_center.html')

# 会员中心
def centerPage_01(request):
    return render(request, 'centerPage_01.html')


# 用户收藏
def centerPage_02(request):
    return render(request, 'centerPage_02.html')

# 智能客服
def customer_ask(request):
    return render(request, 'customer_ask.html')

def customer_page_01(request):
    return render(request, 'customer_page_01.html')

def customer_page_02(request):
    return render(request, 'customer_page_02.html')


def project(request):
    return render(request, 'project.html')

# 注册
def register_view(request):
    if request.method == 'POST':
        # 获取表单数据
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # 基本验证
        if password != confirm_password:
            messages.error(request, '两次输入的密码不一致')
            return render(request, 'login.html')  # 返回登录/注册页面（共用模板）

        if User.objects.filter(username=username).exists():
            messages.error(request, '用户名已存在')
            return render(request, 'login.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, '邮箱已被注册')
            return render(request, 'login.html')

        # 创建用户（密码会自动加密）
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, '注册成功，请登录')
        return redirect('login')  # 跳转到登录页

    # GET 请求直接返回页面（登录页面本身已包含注册面板）
    return render(request, 'login.html')



# 会员中心页面需要登录才能看到
@login_required(login_url='login')
def centerPage_01(request):
    return render(request, 'centerPage_01.html')
# 若在浏览器上未登录还是可进入则
# 清除浏览器 Cookie（测试用）
# 在普通模式下，按 F12 打开开发者工具。切换到 Application（Chrome）或 Storage（Firefox）。
# 找到 Cookies → http://127.0.0.1:8000，删除所有 Cookie。刷新页面，应该会跳转到登录页。

