"""
URL configuration for CarbonTrading project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LogoutView
from app.views import (
    index, login_view, buy_goods, ask_center,
    centerPage_01, centerPage_02, customer_ask,
    customer_page_01, customer_page_02, project,register_view
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),                     # 首页
    path('login/', login_view, name='login'),          # 登录页
    path('register/', register_view, name='register'),  # 新增注册路由
    path('buy_goods/', buy_goods, name='buy_goods'),   # 交易大厅
    path('ask_center/', ask_center, name='ask_center'),# 资讯中心
    path('centerPage_01/', centerPage_01, name='centerPage_01'),  # 会员中心
    path('centerPage_02/', centerPage_02, name='centerPage_02'),  # 用户收藏
    path('customer_ask/', customer_ask, name='customer_ask'),      # 智能客服
    path('customer_page_01/', customer_page_01, name='customer_page_01'),  # 客服支持
    path('customer_page_02/', customer_page_02, name='customer_page_02'),  # 关于我们
    path('project/', project, name='project'),         # 碳汇项目
    # path('logout/', LogoutView.as_view(next_page='index'), name='logout'),  # 退出

]