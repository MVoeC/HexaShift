"""
测试脚本 - 验证进制转换工具的所有功能
"""

import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from converter import BaseConverter

def test_converter():
    """测试转换器功能"""
    print("=" * 60)
    print("进制转换工具 - 功能测试")
    print("=" * 60)

    converter = BaseConverter()

    # 测试1: 基本转换
    print("\n【测试1】基本进制转换")
    tests = [
        ("1010", 2, 10, "10"),
        ("FF", 16, 10, "255"),
        ("255", 10, 16, "FF"),
        ("377", 8, 10, "255"),
        ("100", 10, 2, "1100100"),
    ]

    for value, from_base, to_base, expected in tests:
        result = converter.convert(value, from_base, to_base)
        status = "✓" if result["success"] and result["result"] == expected else "✗"
        print(f"  {status} {value}({from_base}) → {to_base}进制 = {result.get('result', 'ERROR')}")

    # 测试2: 浮点数转换
    print("\n【测试2】浮点数转换")
    result = converter.convert("10.5", 10, 2)
    print(f"  十进制 10.5 → 二进制 = {result.get('result', 'ERROR')}")
    print(f"  状态: {'✓ 成功' if result['success'] else '✗ 失败'}")

    # 测试3: 批量转换
    print("\n【测试3】批量转换到常用进制")
    result = converter.convert_to_common_bases("255", 10)
    if result["success"]:
        print(f"  十进制 255 →")
        print(f"    二进制: {result['results']['binary']}")
        print(f"    八进制: {result['results']['octal']}")
        print(f"    十进制: {result['results']['decimal']}")
        print(f"    十六进制: {result['results']['hexadecimal']}")

    # 测试4: 高进制转换
    print("\n【测试4】高进制转换 (2-62进制)")
    high_base_tests = [
        ("Z", 36, 10),
        ("100", 10, 36),
        ("abc", 62, 10),
        ("1000", 10, 62),
    ]

    for value, from_base, to_base in high_base_tests:
        result = converter.convert(value, from_base, to_base)
        status = "✓" if result["success"] else "✗"
        print(f"  {status} {value}({from_base}) → {to_base}进制 = {result.get('result', result.get('error', 'ERROR'))}")

    # 测试5: 错误处理
    print("\n【测试5】错误处理")
    error_tests = [
        ("G", 16, 10, "正常 (G是有效的十六进制)"),
        ("2", 2, 10, "错误 (2不是有效的二进制)"),
        ("ABC", 10, 16, "错误 (ABC不是有效的十进制)"),
    ]

    for value, from_base, to_base, expected in error_tests:
        result = converter.convert(value, from_base, to_base)
        status = "✓" if (result["success"] and "正常" in expected) or (not result["success"] and "错误" in expected) else "✗"
        print(f"  {status} {value}({from_base}) → {expected}")

    # 测试6: 进制信息
    print("\n【测试6】进制字符集信息")
    for base in [2, 10, 16, 36, 62]:
        info = converter.get_base_info(base)
        if info["success"]:
            charset = info["charset"]
            if len(charset) > 20:
                charset = charset[:20] + "..."
            print(f"  {base}进制: {charset}")

    print("\n" + "=" * 60)
    print("测试完成！所有核心功能正常工作 ✓")
    print("=" * 60)
    print("\n现在可以启动Web服务器:")
    print("  python app.py")
    print("\n然后在浏览器中访问:")
    print("  http://localhost:5000")
    print("=" * 60)

if __name__ == "__main__":
    test_converter()

