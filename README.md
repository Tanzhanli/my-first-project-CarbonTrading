##竹韵碳汇通 CarbonTrading
基于 Django 4.2 开发的竹子碳汇交易管理系统，实现碳汇项目管理、交易撮合、用户管理等功能。

##项目介绍
本项目前端页面由学长学姐提供，核心后端架构、数据库设计、前后端交互逻辑由本人独立搭建完成，将半成品前端整合为可运行的完整 Web 系统。


##技术栈
- 后端：Django 4.2.20
- 数据库：MySQL
- 前端：HTML/CSS/JavaScript
  
##项目结构
CarbonTrading/
├── app/                # 业务应用（视图、模型、模板、静态资源）
├── CarbonTrading/      # 项目全局配置
└── manage.py           # Django 项目入口


## 本地运行步骤
1.  安装依赖：`pip install -r requirements.txt`
2.  配置 `settings.py` 中的数据库账号、密码等信息
3.  执行数据库迁移：`python manage.py migrate`
4.  启动服务：`python manage.py runserver`
5.  访问 `http://127.0.0.1:8000/` 即可使用系统
