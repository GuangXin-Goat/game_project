from flask import Flask, render_template, jsonify, request
import os
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/books', methods=['GET'])
def get_books():
    books = [
        {"id": 1, "title": "Python编程从入门到实践", "author": "Eric Matthes", "publisher": "人民邮电出版社", "available": True},
        {"id": 2, "title": "深入理解计算机系统", "author": "Randal E.Bryant", "publisher": "机械工业出版社", "available": True},
        {"id": 3, "title": "算法导论", "author": "Thomas H.Cormen", "publisher": "MIT Press", "available": False},
        {"id": 4, "title": "设计模式", "author": "Erich Gamma", "publisher": "Addison-Wesley", "available": True}
    ]
    return jsonify(books)

@app.route('/api/test-school-api', methods=['POST'])
def test_school_api():
    api_key = request.json.get('api_key')
    if not api_key:
        return jsonify({"error": "请提供API Key"}), 400
    
    # 这里需要根据实际学校API进行调整
    # 示例：测试API连接
    try:
        # 替换为实际学校API端点
        # response = requests.get('https://school-api.example.com/endpoint', 
        #                        headers={'Authorization': f'Bearer {api_key}'},
        #                        timeout=10)
        # return jsonify({"status": "success", "data": response.json()})
        
        # 模拟API测试
        return jsonify({
            "status": "success", 
            "message": "API Key格式正确",
            "note": "请在校园网环境下测试实际API连接"
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "book-management"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)