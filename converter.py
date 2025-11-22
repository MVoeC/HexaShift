"""
进制转换核心模块
支持2-62进制之间的任意转换，包括整数和浮点数
"""


class BaseConverter:
    """进制转换器类"""

    # 定义62进制的字符集: 0-9, A-Z, a-z
    DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

    def __init__(self):
        """初始化转换器"""
        self.min_base = 2
        self.max_base = 62

    def validate_base(self, base):
        """
        验证进制是否在有效范围内

        Args:
            base: 进制数

        Returns:
            bool: 是否有效
        """
        return self.min_base <= base <= self.max_base

    def validate_value(self, value, base):
        """
        验证数值在指定进制下是否合法

        Args:
            value: 数值字符串
            base: 进制数

        Returns:
            bool: 是否合法
        """
        value = value.upper().strip()

        # 处理小数点
        if '.' in value:
            parts = value.split('.')
            if len(parts) != 2:
                return False
            integer_part, decimal_part = parts
        else:
            integer_part = value
            decimal_part = ""

        # 验证每个字符
        valid_chars = self.DIGITS[:base]
        for char in integer_part + decimal_part:
            if char not in valid_chars:
                return False

        return True

    def to_decimal(self, value, from_base):
        """
        将任意进制转换为十进制

        Args:
            value: 源进制数值字符串
            from_base: 源进制

        Returns:
            float: 十进制数值
        """
        value = value.upper().strip()

        # 分离整数和小数部分
        if '.' in value:
            integer_part, decimal_part = value.split('.')
        else:
            integer_part = value
            decimal_part = ""

        # 转换整数部分
        decimal_value = 0
        for i, digit in enumerate(integer_part):
            digit_value = self.DIGITS.index(digit)
            decimal_value = decimal_value * from_base + digit_value

        # 转换小数部分
        decimal_fraction = 0
        for i, digit in enumerate(decimal_part):
            digit_value = self.DIGITS.index(digit)
            decimal_fraction += digit_value / (from_base ** (i + 1))

        return decimal_value + decimal_fraction

    def from_decimal(self, decimal_value, to_base, precision=10):
        """
        将十进制转换为任意进制

        Args:
            decimal_value: 十进制数值
            to_base: 目标进制
            precision: 小数精度（位数）

        Returns:
            str: 目标进制字符串
        """
        # 分离整数和小数部分
        integer_part = int(decimal_value)
        decimal_part = decimal_value - integer_part

        # 转换整数部分
        if integer_part == 0:
            result_integer = "0"
        else:
            result_integer = ""
            while integer_part > 0:
                result_integer = self.DIGITS[integer_part % to_base] + result_integer
                integer_part //= to_base

        # 转换小数部分
        if decimal_part > 0:
            result_decimal = ""
            count = 0
            while decimal_part > 0 and count < precision:
                decimal_part *= to_base
                digit = int(decimal_part)
                result_decimal += self.DIGITS[digit]
                decimal_part -= digit
                count += 1

            # 去除末尾的0
            result_decimal = result_decimal.rstrip('0')

            if result_decimal:
                return result_integer + "." + result_decimal

        return result_integer

    def convert(self, value, from_base, to_base, precision=10):
        """
        进行进制转换

        Args:
            value: 源进制数值字符串
            from_base: 源进制
            to_base: 目标进制
            precision: 小数精度

        Returns:
            dict: 包含转换结果和状态信息
        """
        # 验证进制
        if not self.validate_base(from_base):
            return {
                "success": False,
                "error": f"源进制必须在 {self.min_base}-{self.max_base} 之间"
            }

        if not self.validate_base(to_base):
            return {
                "success": False,
                "error": f"目标进制必须在 {self.min_base}-{self.max_base} 之间"
            }

        # 验证数值
        if not self.validate_value(value, from_base):
            return {
                "success": False,
                "error": f"输入的数值不符合 {from_base} 进制格式"
            }

        try:
            # 先转换为十进制
            decimal_value = self.to_decimal(value, from_base)

            # 再转换为目标进制
            result = self.from_decimal(decimal_value, to_base, precision)

            return {
                "success": True,
                "result": result,
                "decimal_value": decimal_value,
                "input": value,
                "from_base": from_base,
                "to_base": to_base
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"转换过程中出错: {str(e)}"
            }

    def convert_to_common_bases(self, value, from_base):
        """
        将数值转换为常用进制（2, 8, 10, 16）

        Args:
            value: 源进制数值字符串
            from_base: 源进制

        Returns:
            dict: 包含各常用进制的转换结果
        """
        common_bases = {
            "binary": 2,
            "octal": 8,
            "decimal": 10,
            "hexadecimal": 16
        }

        results = {}
        decimal_value = None

        for name, base in common_bases.items():
            result = self.convert(value, from_base, base)
            if result["success"]:
                results[name] = result["result"]
                if decimal_value is None:
                    decimal_value = result["decimal_value"]
            else:
                return {
                    "success": False,
                    "error": result["error"]
                }

        return {
            "success": True,
            "results": results,
            "decimal_value": decimal_value
        }

    def get_base_info(self, base):
        """
        获取指定进制的字符集信息

        Args:
            base: 进制数

        Returns:
            dict: 进制信息
        """
        if not self.validate_base(base):
            return {
                "success": False,
                "error": "进制超出范围"
            }

        return {
            "success": True,
            "base": base,
            "charset": self.DIGITS[:base],
            "description": self._get_base_description(base)
        }

    def _get_base_description(self, base):
        """
        获取进制的描述信息

        Args:
            base: 进制数

        Returns:
            str: 描述信息
        """
        descriptions = {
            2: "二进制 - 仅使用0和1",
            8: "八进制 - 使用0-7",
            10: "十进制 - 使用0-9",
            16: "十六进制 - 使用0-9和A-F"
        }

        if base in descriptions:
            return descriptions[base]
        elif base <= 10:
            return f"{base}进制 - 使用0-{base-1}"
        elif base <= 36:
            return f"{base}进制 - 使用0-9和A-{self.DIGITS[base-1]}"
        else:
            return f"{base}进制 - 使用0-9、A-Z和a-{self.DIGITS[base-1]}"


# 测试代码
if __name__ == "__main__":
    converter = BaseConverter()

    # 测试基本转换
    print("=== 基本转换测试 ===")
    result = converter.convert("1010", 2, 10)
    print(f"二进制1010 -> 十进制: {result}")

    result = converter.convert("FF", 16, 10)
    print(f"十六进制FF -> 十进制: {result}")

    result = converter.convert("255", 10, 16)
    print(f"十进制255 -> 十六进制: {result}")

    # 测试浮点数转换
    print("\n=== 浮点数转换测试 ===")
    result = converter.convert("10.5", 10, 2)
    print(f"十进制10.5 -> 二进制: {result}")

    # 测试批量转换
    print("\n=== 批量转换测试 ===")
    result = converter.convert_to_common_bases("255", 10)
    print(f"十进制255 -> 各常用进制: {result}")

    # 测试高进制
    print("\n=== 高进制转换测试 ===")
    result = converter.convert("Z", 36, 10)
    print(f"36进制Z -> 十进制: {result}")

    result = converter.convert("100", 10, 62)
    print(f"十进制100 -> 62进制: {result}")

