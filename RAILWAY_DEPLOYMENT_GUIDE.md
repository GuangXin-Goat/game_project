# Railway部署完整指南

## 前置准备
1. [x] Web项目已创建完成
2. [x] Git仓库已初始化
3. [ ] GitHub账户已创建
4. [ ] Railway账户已创建

## 部署步骤

### 1. 创建GitHub仓库并推送代码

```powershell
# 配置Git用户信息（首次使用）
git config --global user.name "19026801462"
git config --global user.email "2609189938@qq.com"

# 添加所有文件到暂存区
git add .

# 提交更改
git commit -m "Initial commit: Book management system for Railway deployment"

# 添加远程仓库（替换为你的GitHub仓库地址）
git remote add origin https://github.com/你的用户名/你的仓库名.git

# 推送代码到GitHub
git branch -M main
git push -u origin main
```

### 2. 在Railway部署项目

#### 方法1: 通过Railway网站部署
1. 访问 https://railway.app/
2. 点击 "New Project" 或 "+" 按钮
3. 选择 "Deploy from GitHub repo"
4. 授权Railway访问你的GitHub账户
5. 选择刚才创建的仓库
6. Railway会自动检测Python项目并开始部署

#### 方法2: 通过Railway CLI部署
```bash
# 安装Railway CLI
npm install -g @railway/cli

# 登录Railway
railway login

# 初始化项目
railway init

# 部署项目
railway up
```

### 3. 配置环境变量（如果需要）
在Railway项目的Settings > Variables中添加：
- `PORT`: 自动设置
- 其他自定义环境变量

### 4. 获取部署链接
部署完成后，Railway会提供：
- 项目URL: https://your-project-name.railway.app
- 域名设置: 可在Settings > Domains中配置自定义域名

## 部署检查清单
- [ ] 项目成功推送到GitHub
- [ ] Railway成功构建项目
- [ ] 应用可以正常访问
- [ ] 所有功能正常工作
- [ ] 获取并记录部署链接

## 常见问题解决

### 构建失败
1. 检查 requirements.txt 是否正确
2. 确保所有依赖都可以安装
3. 查看Railway构建日志

### 应用无法访问
1. 检查端口配置（默认5000）
2. 确保Procfile配置正确
3. 查看应用日志

### 环境变量问题
1. 在Railway控制面板中设置环境变量
2. 重启应用使变量生效

## 提交信息
**Railway项目链接**: ___________ (部署后填写)

**GitHub仓库链接**: ___________ (创建后填写)

**部署状态**: □ 待部署 □ 部署中 □ 已部署 □ 部署失败