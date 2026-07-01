# GitHub团队仓库操作完整指南

## 前置准备
- [x] Git已安装
- [x] Git用户信息已配置
- [ ] GitHub个人账户
- [ ] 团队仓库访问权限
- [ ] SSH密钥配置（推荐）

## 1. 获取团队仓库访问权限

### 向团队管理员请求权限
1. 提供你的GitHub用户名
2. 请求添加为协作者（Collaborator）
3. 或者请求加入GitHub团队组织

### 权限类型
- **Read**: 只能查看和拉取代码
- **Write**: 可以查看、拉取和推送代码
- **Admin**: 完整管理权限

## 2. 配置SSH密钥（推荐）

### 生成SSH密钥
```bash
# 生成新的SSH密钥
ssh-keygen -t ed25519 -C "你的邮箱@example.com"

# 或者使用RSA算法
ssh-keygen -t rsa -b 4096 -C "你的邮箱@example.com"
```

### 添加SSH密钥到SSH代理
```bash
# 启动SSH代理
eval "$(ssh-agent -s)"

# 添加私钥
ssh-add ~/.ssh/id_ed25519
```

### 添加公钥到GitHub
1. 复制公钥内容：
```bash
cat ~/.ssh/id_ed25519.pub
```

2. 在GitHub中添加：
   - 访问 https://github.com/settings/keys
   - 点击 "New SSH key"
   - 粘贴公钥内容
   - 保存

## 3. 测试GitHub连接

```bash
# 测试SSH连接
ssh -T git@github.com

# 成功会显示：Hi username! You've successfully authenticated...
```

## 4. 克隆团队仓库

### 使用SSH（推荐）
```bash
git clone git@github.com:组织名/仓库名.git
```

### 使用HTTPS
```bash
git clone https://github.com/组织名/仓库名.git
```

## 5. 日常操作命令

### 查看远程仓库
```bash
git remote -v
```

### 拉取最新代码
```bash
# 拉取并合并
git pull origin main

# 或者先拉取再合并
git fetch origin
git merge origin/main
```

### 查看状态
```bash
git status
```

### 查看分支
```bash
# 查看所有分支
git branch -a

# 查看当前分支
git branch
```

### 创建新分支
```bash
# 创建并切换到新分支
git checkout -b feature/你的功能名

# 或者
git switch -c feature/你的功能名
```

### 添加更改
```bash
# 添加所有更改
git add .

# 添加特定文件
git add 文件名

# 查看将要提交的更改
git status
```

### 提交更改
```bash
# 提交更改
git commit -m "描述你的更改"

# 添加并提交
git commit -am "描述你的更改"
```

### 推送更改
```bash
# 推送当前分支
git push origin feature/你的功能名

# 首次推送设置上游
git push -u origin feature/你的功能名

# 推送到main分支（需要权限）
git push origin main
```

## 6. 团队协作最佳实践

### 分支策略
```bash
# 每个功能使用独立分支
git checkout -b feature/用户管理
git checkout -b bugfix/登录问题
git checkout -b hotfix/紧急修复
```

### 提交信息格式
```bash
# 功能开发
git commit -m "feat: 添加用户注册功能"

# 问题修复
git commit -m "fix: 修复登录页面样式问题"

# 文档更新
git commit -m "docs: 更新API文档"

# 重构
git commit -m "refactor: 优化数据库查询性能"
```

### 拉取前先同步
```bash
# 在推送前先拉取最新代码
git pull origin main
git push origin feature/你的功能
```

## 7. 冲突解决

### 当出现合并冲突时
```bash
# 1. 拉取最新代码
git pull origin main

# 2. 解决冲突（编辑冲突文件）

# 3. 标记冲突已解决
git add 解决冲突的文件

# 4. 完成合并
git commit

# 5. 推送更改
git push origin feature/你的功能
```

## 8. 测试检查清单

### 拉取测试
- [ ] 成功克隆仓库
- [ ] 可以查看仓库内容
- [ ] 可以拉取最新代码
- [ ] 可以查看历史记录

### 推送测试
- [ ] 可以创建新分支
- [ ] 可以提交更改
- [ ] 可以推送到远程仓库
- [ ] 可以在GitHub上看到更改

## 9. 常见问题解决

### 权限被拒绝
```bash
# 检查远程URL
git remote -v

# 更新远程URL
git remote set-url origin git@github.com:组织名/仓库名.git
```

### 推送被拒绝
```bash
# 先拉取最新代码
git pull origin main

# 解决冲突后重新推送
git push origin main
```

### SSH连接问题
```bash
# 检查SSH配置
cat ~/.ssh/config

# 测试SSH连接
ssh -vT git@github.com
```

## 10. 课上抽查准备

### 演示步骤
1. 显示当前Git配置
2. 演示拉取团队仓库最新代码
3. 创建演示分支
4. 修改一个文件
5. 提交并推送更改
6. 在GitHub上显示提交记录

### 准备命令
```bash
# 配置检查
git config --list

# 仓库信息
git remote -v
git branch -a
git log --oneline -5

# 拉取演示
git pull origin main

# 推送演示
git checkout -b demo/课堂演示
echo "测试文件" > test.txt
git add test.txt
git commit -m "demo: 课堂演示测试"
git push -u origin demo/课堂演示
```

## 记录信息
**团队仓库地址**: ___________
**GitHub用户名**: ___________
**权限级别**: ___________
**SSH密钥状态**: □ 已配置 □ 未配置
**最后测试日期**: ___________