#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学校API测试脚本
用于测试学校API Key在校园网环境下的访问
"""

import requests
import json
import sys
from datetime import datetime

class SchoolAPITester:
    def __init__(self, api_key, base_url=None):
        self.api_key = api_key
        self.base_url = base_url or "https://api.school.edu.cn"  # 替换为实际API地址
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        self.test_results = []
    
    def test_network_connection(self):
        """测试基础网络连接"""
        print("\n🔍 测试1: 网络连接测试")
        try:
            response = requests.get(self.base_url, timeout=10)
            result = {
                "test_name": "网络连接",
                "status": "✓ 通过" if response.status_code < 500 else "✗ 失败",
                "status_code": response.status_code,
                "response_time": f"{response.elapsed.total_seconds():.2f}s",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            print(f"   状态码: {response.status_code}")
            print(f"   响应时间: {result['response_time']}")
            print(f"   结果: {result['status']}")
            self.test_results.append(result)
            return response.status_code < 500
        except requests.exceptions.ConnectionError:
            print("   ✗ 连接失败: 无法连接到服务器")
            print("   💡 请检查:")
            print("      1. 是否连接到校园网")
            print("      2. API地址是否正确")
            print("      3. 网络连接是否正常")
            self.test_results.append({"test_name": "网络连接", "status": "✗ 失败", "error": "连接错误"})
            return False
        except requests.exceptions.Timeout:
            print("   ✗ 连接超时")
            self.test_results.append({"test_name": "网络连接", "status": "✗ 失败", "error": "超时"})
            return False
        except Exception as e:
            print(f"   ✗ 未知错误: {str(e)}")
            self.test_results.append({"test_name": "网络连接", "status": "✗ 失败", "error": str(e)})
            return False
    
    def test_api_authentication(self):
        """测试API认证"""
        print("\n🔍 测试2: API认证测试")
        
        # 尝试访问需要认证的端点
        test_endpoints = [
            "/health",
            "/status", 
            "/user/info",
            "/api/v1/status"
        ]
        
        for endpoint in test_endpoints:
            try:
                url = f"{self.base_url}{endpoint}"
                response = requests.get(url, headers=self.headers, timeout=10)
                
                if response.status_code == 200:
                    print(f"   ✓ 认证成功 (端点: {endpoint})")
                    result = {
                        "test_name": "API认证",
                        "status": "✓ 通过",
                        "endpoint": endpoint,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    self.test_results.append(result)
                    return True
                elif response.status_code == 401:
                    print(f"   ✗ 认证失败: API Key无效或已过期")
                    self.test_results.append({"test_name": "API认证", "status": "✗ 失败", "error": "401 未授权"})
                    return False
                elif response.status_code == 403:
                    print(f"   ✗ 权限不足: API Key无权访问此端点")
                    self.test_results.append({"test_name": "API认证", "status": "✗ 失败", "error": "403 禁止访问"})
                    return False
            except requests.exceptions.RequestException as e:
                print(f"   ⚠ 端点 {endpoint} 测试失败: {str(e)}")
                continue
        
        print("   ℹ 所有测试端点都无法访问，可能需要调整API地址")
        self.test_results.append({"test_name": "API认证", "status": "⚠ 需要确认", "error": "端点不可用"})
        return False
    
    def test_api_functionality(self):
        """测试API功能"""
        print("\n🔍 测试3: API功能测试")
        
        # 根据实际API调整测试
        test_cases = [
            {"name": "GET请求测试", "method": "GET", "endpoint": "/api/v1/data"},
            {"name": "POST请求测试", "method": "POST", "endpoint": "/api/v1/query", "data": {"test": "data"}},
        ]
        
        for test_case in test_cases:
            try:
                url = f"{self.base_url}{test_case['endpoint']}"
                if test_case['method'] == "GET":
                    response = requests.get(url, headers=self.headers, timeout=10)
                else:
                    response = requests.post(url, headers=self.headers, json=test_case.get('data', {}), timeout=10)
                
                print(f"   {test_case['name']}: ", end="")
                if response.status_code == 200:
                    print("✓ 成功")
                    self.test_results.append({
                        "test_name": test_case['name'],
                        "status": "✓ 通过",
                        "endpoint": test_case['endpoint']
                    })
                else:
                    print(f"✗ 失败 (状态码: {response.status_code})")
                    self.test_results.append({
                        "test_name": test_case['name'],
                        "status": "✗ 失败",
                        "endpoint": test_case['endpoint'],
                        "status_code": response.status_code
                    })
            except Exception as e:
                print(f"✗ 错误: {str(e)}")
                self.test_results.append({
                    "test_name": test_case['name'],
                    "status": "✗ 失败",
                    "error": str(e)
                })
    
    def test_response_format(self):
        """测试响应格式"""
        print("\n🔍 测试4: 响应格式测试")
        try:
            # 尝试获取示例数据来检查响应格式
            response = requests.get(f"{self.base_url}/api/v1/sample", headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    print("   ✓ 响应为有效的JSON格式")
                    print(f"   响应结构: {json.dumps(data, indent=2, ensure_ascii=False)[:200]}...")
                    self.test_results.append({
                        "test_name": "响应格式",
                        "status": "✓ 通过",
                        "format": "JSON"
                    })
                    return True
                except json.JSONDecodeError:
                    print("   ✗ 响应不是有效的JSON格式")
                    print(f"   响应内容: {response.text[:200]}...")
                    self.test_results.append({
                        "test_name": "响应格式",
                        "status": "✗ 失败",
                        "error": "无效JSON"
                    })
                    return False
        except Exception as e:
            print(f"   ⚠ 无法测试响应格式: {str(e)}")
            self.test_results.append({
                "test_name": "响应格式",
                "status": "⚠ 跳过",
                "error": str(e)
            })
            return False
    
    def generate_report(self):
        """生成测试报告"""
        print("\n" + "="*60)
        print("📊 测试报告摘要")
        print("="*60)
        
        passed = sum(1 for result in self.test_results if "✓ 通过" in result.get("status", ""))
        failed = sum(1 for result in self.test_results if "✗ 失败" in result.get("status", ""))
        total = len(self.test_results)
        
        print(f"总测试数: {total}")
        print(f"通过: {passed}")
        print(f"失败: {failed}")
        print(f"成功率: {(passed/total*100):.1f}%" if total > 0 else "成功率: 0%")
        
        print("\n详细结果:")
        for result in self.test_results:
            status_symbol = "✓" if "✓ 通过" in result.get("status", "") else "✗" if "✗ 失败" in result.get("status", "") else "⚠"
            print(f"  {status_symbol} {result.get('test_name', '未知测试')}: {result.get('status', '无状态')}")
        
        # 生成JSON报告
        report = {
            "test_date": datetime.now().isoformat(),
            "api_key_preview": self.api_key[:10] + "..." if len(self.api_key) > 10 else "***",
            "base_url": self.base_url,
            "summary": {
                "total_tests": total,
                "passed_tests": passed,
                "failed_tests": failed,
                "success_rate": f"{(passed/total*100):.1f}%" if total > 0 else "0%"
            },
            "detailed_results": self.test_results
        }
        
        # 保存报告到文件
        filename = f"api_test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 详细报告已保存到: {filename}")
        
        return report

def main():
    print("🎓 学校API测试工具")
    print("="*60)
    
    # 获取API Key
    api_key = input("请输入学校API Key: ").strip()
    if not api_key:
        print("❌ 错误: API Key不能为空")
        sys.exit(1)
    
    # 可选: 自定义API地址
    custom_url = input("请输入API基础地址 (直接回车使用默认地址): ").strip()
    base_url = custom_url if custom_url else None
    
    # 创建测试器
    tester = SchoolAPITester(api_key, base_url)
    
    # 运行测试
    print("\n开始测试...")
    print("-"*60)
    
    tester.test_network_connection()
    tester.test_api_authentication()
    tester.test_api_functionality()
    tester.test_response_format()
    
    # 生成报告
    report = tester.generate_report()
    
    # 最终建议
    print("\n💡 建议:")
    if report['summary']['passed_tests'] == report['summary']['total_tests']:
        print("   ✓ 所有测试通过！API Key可以正常使用。")
    elif report['summary']['passed_tests'] > 0:
        print("   ⚠ 部分测试通过，请检查失败的测试项目。")
    else:
        print("   ✗ 所有测试失败，请检查:")
        print("      1. 网络连接（确保在校园网内）")
        print("      2. API Key是否正确且有效")
        print("      3. API地址是否正确")
        print("      4. 联系API管理员获取帮助")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n测试被用户中断")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 发生未预期的错误: {str(e)}")
        sys.exit(1)