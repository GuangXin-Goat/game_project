# 图书管理系统 - Web项目

## 项目介绍
这是一个用于课程结课作品的图书管理系统Web应用，部署在Railway平台上。

## 功能特性
- 📚 图书列表展示
- 🔧 学校API连接测试
- 📝 GitHub仓库操作指南

## 技术栈
- **后端**: Flask (Python)
- **前端**: HTML + CSS + JavaScript
- **部署**: Railway
- **Web服务器**: Gunicorn

## 项目结构
```
web_app/
├── app.py              # Flask应用主文件
├── requirements.txt    # Python依赖
├── Procfile           # Railway部署配置
├── .gitignore         # Git忽略文件
├── README.md          # 项目说明
└── templates/
    └── index.html     # 前端页面
```

## 本地运行
1. 安装依赖:
```bash
pip install -r requirements.txt
```

2. 运行应用:
```bash
python app.py
```

3. 访问: http://localhost:5000

## 部署到Railway
1. 将项目推送到GitHub
2. 在Railway中创建新项目
3. 连接GitHub仓库
4. Railway会自动检测Python项目并部署

## Railway项目链接
(部署完成后会更新此链接)

## 作者信息
- 学号: [你的学号]
- 姓名: [你的名字]
- 课程: Web开发课程
- 学期: 2024-2025学年