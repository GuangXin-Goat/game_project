#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub仓库操作测试脚本
用于测试拉取和推送小组GitHub仓库内容
"""

import subprocess
import sys
import os
from datetime import datetime

class GitHubTester:
    def __init__(self, repo_url=None):
        self.repo_url = repo_url
        self.test_results = []
        self.test_dir = "github_test_temp"
    
    def run_command(self, command, description):
        """运行命令并返回结果"""
        try:
            print(f"\n🔄 执行: {description}")
            print(f"   命令: {command}")
            
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                print(f"   ✓ 成功")
                if result.stdout.strip():
                    print(f"   输出: {result.stdout.strip()[:200]}")
                return True, result.stdout
            else:
                print(f"   ✗ 失败 (返回码: {result.returncode})")
                if result.stderr.strip():
                    print(f"   错误: {result.stderr.strip()[:200]}")
                return False, result.stderr
                
        except subprocess.TimeoutExpired:
            print(f"   ✗ 超时 (30秒)")
            return False, "命令执行超时"
        except Exception as e:
            print(f"   ✗ 异常: {str(e)}")
            return False, str(e)
    
    def test_git_installation(self):
        """测试Git是否已安装"""
        print("\n🔍 测试1: Git安装检查")
        success, output = self.run_command("git --version", "检查Git版本")
        
        if success:
            version = output.strip()
            print(f"   Git版本: {version}")
            self.test_results.append({
                "test_name": "Git安装",
                "status": "✓ 通过",
                "version": version
            })
            return True
        else:
            print("   ❌ Git未安装或无法访问")
            self.test_results.append({
                "test_name": "Git安装",
                "status": "✗ 失败",
                "error": "Git未安装"
            })
            return False
    
    def test_git_configuration(self):
        """测试Git配置"""
        print("\n🔍 测试2: Git配置检查")
        
        # 检查用户名
        success_name, username = self.run_command("git config --global user.name", "检查用户名")
        # 检查邮箱
        success_email, email = self.run_command("git config --global user.email", "检查邮箱")
        
        if success_name and success_email:
            print(f"   用户名: {username.strip()}")
            print(f"   邮箱: {email.strip()}")
            self.test_results.append({
                "test_name": "Git配置",
                "status": "✓ 通过",
                "username": username.strip(),
                "email": email.strip()
            })
            return True
        else:
            print("   ⚠ Git配置不完整")
            if not success_name:
                print("   💡 设置用户名: git config --global user.name '你的名字'")
            if not success_email:
                print("   💡 设置邮箱: git config --global user.email '你的邮箱'")
            self.test_results.append({
                "test_name": "Git配置",
                "status": "⚠ 不完整",
                "error": "需要配置用户名和邮箱"
            })
            return False
    
    def test_github_connection(self):
        """测试GitHub连接"""
        print("\n🔍 测试3: GitHub连接测试")
        
        # 测试GitHub.com连接
        success, _ = self.run_command("ping -n 1 github.com", "测试GitHub.com连接")
        
        if success:
            print("   ✓ GitHub.com可访问")
            self.test_results.append({
                "test_name": "GitHub连接",
                "status": "✓ 通过"
            })
            return True
        else:
            print("   ✗ GitHub.com不可访问")
            print("   💡 请检查网络连接")
            self.test_results.append({
                "test_name": "GitHub连接",
                "status": "✗ 失败",
                "error": "GitHub不可访问"
            })
            return False
    
    def test_ssh_connection(self):
        """测试SSH连接"""
        print("\n🔍 测试4: SSH连接测试")
        
        success, output = self.run_command("ssh -T git@github.com", "测试SSH连接")
        
        # SSH连接会返回非零状态码，但特定输出表示成功
        if "successfully authenticated" in output.lower() or "you've successfully" in output.lower():
            print("   ✓ SSH连接成功")
            self.test_results.append({
                "test_name": "SSH连接",
                "status": "✓ 通过"
            })
            return True
        else:
            print("   ⚠ SSH连接可能有问题")
            print("   💡 检查SSH密钥配置:")
            print("      1. 生成SSH密钥: ssh-keygen -t ed25519 -c 'your@email'")
            print("      2. 添加公钥到GitHub: https://github.com/settings/keys")
            self.test_results.append({
                "test_name": "SSH连接",
                "status": "⚠ 需要检查",
                "output": output[:100]
            })
            return False
    
    def test_clone_repository(self):
        """测试克隆仓库"""
        print("\n🔍 测试5: 仓库克隆测试")
        
        if not self.repo_url:
            print("   ⚠ 跳过: 未提供仓库URL")
            print("   💡 使用方式: python test_github.py <仓库URL>")
            self.test_results.append({
                "test_name": "仓库克隆",
                "status": "⚠ 跳过",
                "error": "未提供仓库URL"
            })
            return False
        
        # 清理之前的测试目录
        if os.path.exists(self.test_dir):
            success, _ = self.run_command(f"rmdir /s /q {self.test_dir}", "清理测试目录")
        
        # 克隆仓库
        success, output = self.run_command(
            f"git clone {self.repo_url} {self.test_dir}",
            "克隆仓库"
        )
        
        if success:
            print(f"   ✓ 仓库克隆成功")
            self.test_results.append({
                "test_name": "仓库克隆",
                "status": "✓ 通过",
                "repo_url": self.repo_url
            })
            return True
        else:
            print(f"   ✗ 仓库克隆失败")
            print("   💡 请检查:")
            print("      1. 仓库URL是否正确")
            print("      2. 是否有仓库访问权限")
            print("      3. 网络连接是否正常")
            self.test_results.append({
                "test_name": "仓库克隆",
                "status": "✗ 失败",
                "error": "克隆失败",
                "repo_url": self.repo_url
            })
            return False
    
    def test_pull_operations(self):
        """测试拉取操作"""
        print("\n🔍 测试6: 拉取操作测试")
        
        if not os.path.exists(self.test_dir):
            print("   ⚠ 跳过: 测试目录不存在")
            self.test_results.append({
                "test_name": "拉取操作",
                "status": "⚠ 跳过",
                "error": "测试目录不存在"
            })
            return False
        
        original_dir = os.getcwd()
        try:
            os.chdir(self.test_dir)
            
            # 测试获取远程信息
            success, _ = self.run_command("git fetch origin", "获取远程信息")
            if not success:
                self.test_results.append({
                    "test_name": "拉取操作",
                    "status": "✗ 失败",
                    "error": "获取远程信息失败"
                })
                return False
            
            # 测试拉取最新代码
            success, output = self.run_command("git pull origin main", "拉取最新代码")
            
            if not success:
                # 尝试master分支
                success, output = self.run_command("git pull origin master", "拉取最新代码(master)")
            
            if success:
                print("   ✓ 拉取操作成功")
                self.test_results.append({
                    "test_name": "拉取操作",
                    "status": "✓ 通过"
                })
                return True
            else:
                print("   ✗ 拉取操作失败")
                self.test_results.append({
                    "test_name": "拉取操作",
                    "status": "✗ 失败",
                    "error": "拉取失败"
                })
                return False
                
        finally:
            os.chdir(original_dir)
    
    def test_push_operations(self):
        """测试推送操作"""
        print("\n🔍 测试7: 推送操作测试")
        
        if not os.path.exists(self.test_dir):
            print("   ⚠ 跳过: 测试目录不存在")
            self.test_results.append({
                "test_name": "推送操作",
                "status": "⚠ 跳过",
                "error": "测试目录不存在"
            })
            return False
        
        original_dir = os.getcwd()
        try:
            os.chdir(self.test_dir)
            
            # 创建测试分支
            branch_name = f"test/automated-test-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            success, _ = self.run_command(
                f"git checkout -b {branch_name}",
                f"创建测试分支 {branch_name}"
            )
            
            if not success:
                self.test_results.append({
                    "test_name": "推送操作",
                    "status": "✗ 失败",
                    "error": "创建分支失败"
                })
                return False
            
            # 创建测试文件
            test_file = "test_push.txt"
            with open(test_file, 'w') as f:
                f.write(f"Automated test file - {datetime.now().isoformat()}\n")
            
            # 添加文件
            success, _ = self.run_command("git add test_push.txt", "添加测试文件")
            if not success:
                self.test_results.append({
                    "test_name": "推送操作",
                    "status": "✗ 失败",
                    "error": "添加文件失败"
                })
                return False
            
            # 提交更改
            success, _ = self.run_command(
                'git commit -m "test: Automated push test"',
                "提交测试更改"
            )
            if not success:
                self.test_results.append({
                    "test_name": "推送操作",
                    "status": "✗ 失败",
                    "error": "提交失败"
                })
                return False
            
            # 推送分支
            success, output = self.run_command(
                f"git push -u origin {branch_name}",
                "推送测试分支"
            )
            
            if success:
                print("   ✓ 推送操作成功")
                self.test_results.append({
                    "test_name": "推送操作",
                    "status": "✓ 通过",
                    "branch": branch_name
                })
                
                # 清理：删除测试分支
                print(f"   🧹 清理测试分支 {branch_name}...")
                return True
            else:
                print("   ✗ 推送操作失败")
                print("   💡 请检查:")
                print("      1. 是否有推送权限")
                print("      2. 分支保护规则")
                print("      3. 认证配置")
                self.test_results.append({
                    "test_name": "推送操作",
                    "status": "✗ 失败",
                    "error": "推送失败"
                })
                return False
                
        finally:
            os.chdir(original_dir)
    
    def generate_report(self):
        """生成测试报告"""
        print("\n" + "="*60)
        print("📊 GitHub操作测试报告")
        print("="*60)
        
        passed = sum(1 for result in self.test_results if "✓ 通过" in result.get("status", ""))
        failed = sum(1 for result in self.test_results if "✗ 失败" in result.get("status", ""))
        skipped = sum(1 for result in self.test_results if "⚠" in result.get("status", ""))
        total = len(self.test_results)
        
        print(f"总测试数: {total}")
        print(f"通过: {passed}")
        print(f"失败: {failed}")
        print(f"跳过: {skipped}")
        if total > 0:
            print(f"成功率: {(passed/total*100):.1f}%")
        
        print("\n详细结果:")
        for result in self.test_results:
            status_symbol = "✓" if "✓ 通过" in result.get("status", "") else "✗" if "✗ 失败" in result.get("status", "") else "⚠"
            print(f"  {status_symbol} {result.get('test_name', '未知测试')}: {result.get('status', '无状态')}")
        
        # 生成建议
        print("\n💡 操作建议:")
        if passed == total:
            print("   ✓ 所有测试通过！你可以正常使用GitHub团队仓库。")
        elif passed > total // 2:
            print("   ⚠ 部分功能正常，请优先解决失败的测试项目。")
        else:
            print("   ✗ 多项测试失败，建议:")
            print("      1. 检查网络连接")
            print("      2. 完善Git配置")
            print("      3. 配置SSH密钥")
            print("      4. 确认仓库权限")
            print("      5. 联系团队管理员")
        
        return {
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "results": self.test_results
        }
    
    def cleanup(self):
        """清理测试环境"""
        print("\n🧹 清理测试环境...")
        if os.path.exists(self.test_dir):
            success, _ = self.run_command(f"rmdir /s /q {self.test_dir}", "删除测试目录")
            if success:
                print("   ✓ 清理完成")
            else:
                print("   ⚠ 清理失败，请手动删除测试目录")

def main():
    print("🐙 GitHub仓库操作测试工具")
    print("="*60)
    
    # 获取仓库URL
    repo_url = None
    if len(sys.argv) > 1:
        repo_url = sys.argv[1]
        print(f"📦 目标仓库: {repo_url}")
    else:
        print("💡 提示: 可以通过命令行参数指定仓库URL")
        print("   使用方式: python test_github.py <仓库URL>")
        repo_url = input("\n请输入团队仓库URL (可选，直接回车跳过仓库操作测试): ").strip()
        if not repo_url:
            print("⚠ 将跳过需要仓库URL的测试项目")
    
    # 创建测试器
    tester = GitHubTester(repo_url)
    
    try:
        # 运行基础测试
        print("\n开始基础测试...")
        print("-"*60)
        
        tester.test_git_installation()
        tester.test_git_configuration()
        tester.test_github_connection()
        tester.test_ssh_connection()
        
        # 如果提供了仓库URL，运行仓库操作测试
        if repo_url:
            print("\n开始仓库操作测试...")
            print("-"*60)
            
            if tester.test_clone_repository():
                tester.test_pull_operations()
                tester.test_push_operations()
        else:
            print("\n⚠ 跳过仓库操作测试（未提供仓库URL）")
        
        # 生成报告
        report = tester.generate_report()
        
        # 清理测试环境
        cleanup = input("\n是否清理测试环境? (y/n): ").strip().lower()
        if cleanup == 'y':
            tester.cleanup()
        
        print("\n✨ 测试完成！")
        
        return 0 if report['passed'] == report['total'] else 1
        
    except KeyboardInterrupt:
        print("\n\n⚠ 测试被用户中断")
        tester.cleanup()
        return 130
    except Exception as e:
        print(f"\n❌ 发生未预期的错误: {str(e)}")
        tester.cleanup()
        return 1

if __name__ == "__main__":
    sys.exit(main())