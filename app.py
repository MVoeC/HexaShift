"""
Flask Web服务器
提供进制转换的RESTful API和Web界面
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from converter import BaseConverter

app = Flask(__name__)
CORS(app)  # 启用跨域支持

# 创建转换器实例
converter = BaseConverter()


@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')


@app.route('/api/convert', methods=['POST'])
def convert():
    """
    进制转换API接口

    请求体:
    {
        "value": "数值",
        "from_base": 源进制,
        "to_base": 目标进制,
        "precision": 小数精度（可选，默认10）
    }
    """
    try:
        data = request.get_json()

        # 获取参数
        value = data.get('value', '').strip()
        from_base = data.get('from_base')
        to_base = data.get('to_base')
        precision = data.get('precision', 10)

        # 验证参数
        if not value:
            return jsonify({
                "success": False,
                "error": "请输入要转换的数值"
            }), 400

        if from_base is None or to_base is None:
            return jsonify({
                "success": False,
                "error": "请指定源进制和目标进制"
            }), 400

        # 转换进制参数为整数
        try:
            from_base = int(from_base)
            to_base = int(to_base)
            precision = int(precision)
        except ValueError:
            return jsonify({
                "success": False,
                "error": "进制必须为整数"
            }), 400

        # 执行转换
        result = converter.convert(value, from_base, to_base, precision)

        if result["success"]:
            return jsonify(result)
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"服务器错误: {str(e)}"
        }), 500


@app.route('/api/convert_all', methods=['POST'])
def convert_all():
    """
    批量转换到常用进制的API接口

    请求体:
    {
        "value": "数值",
        "from_base": 源进制
    }
    """
    try:
        data = request.get_json()

        # 获取参数
        value = data.get('value', '').strip()
        from_base = data.get('from_base')

        # 验证参数
        if not value:
            return jsonify({
                "success": False,
                "error": "请输入要转换的数值"
            }), 400

        if from_base is None:
            return jsonify({
                "success": False,
                "error": "请指定源进制"
            }), 400

        # 转换进制参数为整数
        try:
            from_base = int(from_base)
        except ValueError:
            return jsonify({
                "success": False,
                "error": "进制必须为整数"
            }), 400

        # 执行批量转换
        result = converter.convert_to_common_bases(value, from_base)

        if result["success"]:
            return jsonify(result)
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"服务器错误: {str(e)}"
        }), 500


@app.route('/api/base_info/<int:base>', methods=['GET'])
def base_info(base):
    """
    获取指定进制的信息

    参数:
        base: 进制数
    """
    try:
        result = converter.get_base_info(base)

        if result["success"]:
            return jsonify(result)
        else:
            return jsonify(result), 400

    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"服务器错误: {str(e)}"
        }), 500


@app.route('/api/validate', methods=['POST'])
def validate():
    """
    验证数值在指定进制下是否合法

    请求体:
    {
        "value": "数值",
        "base": 进制
    }
    """
    try:
        data = request.get_json()

        value = data.get('value', '').strip()
        base = data.get('base')

        if not value:
            return jsonify({
                "success": False,
                "valid": False,
                "error": "请输入数值"
            }), 400

        if base is None:
            return jsonify({
                "success": False,
                "valid": False,
                "error": "请指定进制"
            }), 400

        try:
            base = int(base)
        except ValueError:
            return jsonify({
                "success": False,
                "valid": False,
                "error": "进制必须为整数"
            }), 400

        # 验证进制范围
        if not converter.validate_base(base):
            return jsonify({
                "success": False,
                "valid": False,
                "error": f"进制必须在 {converter.min_base}-{converter.max_base} 之间"
            }), 400

        # 验证数值
        is_valid = converter.validate_value(value, base)

        return jsonify({
            "success": True,
            "valid": is_valid,
            "value": value,
            "base": base
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "valid": False,
            "error": f"服务器错误: {str(e)}"
        }), 500


@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({
        "success": False,
        "error": "接口不存在"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return jsonify({
        "success": False,
        "error": "服务器内部错误"
    }), 500


if __name__ == '__main__':
    print("=" * 50)
    print("进制转换工具服务器启动中...")
    print("访问地址: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)

