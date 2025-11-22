# 进制转换工具 (Number Base Converter)

一个功能强大的任意进制转换工具，支持2-62进制之间的相互转换。

## 功能特性

### 核心功能
- ✨ **任意进制转换**: 支持2-62进制之间的任意转换
- 🚀 **常用进制快捷转换**: 二进制(2)、八进制(8)、十进制(10)、十六进制(16)
- 🎯 **自定义进制**: 支持用户自定义源进制和目标进制
- 📊 **批量转换**: 支持同时转换到多个目标进制
- 🔢 **浮点数支持**: 支持小数的进制转换
- ⚡ **实时转换**: 输入即时显示转换结果

### 扩展功能
- 📝 **转换历史**: 记录最近的转换历史，方便查看
- 💾 **导出功能**: 支持导出转换结果为文本文件
- 🎨 **美观界面**: 现代化的响应式Web界面
- ✅ **输入验证**: 智能验证输入的合法性
- 📖 **进制说明**: 提供各进制的字符集说明
- 🌙 **深色模式**: 支持明暗主题切换

## 技术栈

- **后端**: Python 3.x + Flask
- **前端**: HTML5 + CSS3 + JavaScript (原生)
- **通信**: RESTful API

## 安装部署

### 环境要求
- Python 3.7+
- pip

### 安装步骤

1. 克隆或下载项目
```bash
cd D:\python\进制转换工具
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 运行服务器
```bash
python app.py
```

4. 访问应用
打开浏览器访问: `http://localhost:5000`

## 使用说明

### 基本转换
1. 在"输入数值"框中输入要转换的数字
2. 选择源进制（2-62）
3. 选择目标进制（2-62）
4. 点击"转换"按钮或按Enter键
5. 查看转换结果

### 批量转换
- 点击"快速转换全部"按钮，一次性转换到所有常用进制

### 浮点数转换
- 直接输入带小数点的数字，如: `10.5`
- 系统会自动处理整数部分和小数部分

### 转换历史
- 所有转换记录会自动保存在历史记录中
- 点击历史记录可以快速查看之前的转换

## 进制字符集说明

- **2-10进制**: 使用数字 0-9
- **11-36进制**: 使用数字 0-9 + 字母 A-Z
- **37-62进制**: 使用数字 0-9 + 大写字母 A-Z + 小写字母 a-z

示例:
- 16进制: 0123456789ABCDEF
- 36进制: 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ
- 62进制: 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz

## API 接口

### 转换接口
```
POST /api/convert
Content-Type: application/json

{
    "value": "1010",
    "from_base": 2,
    "to_base": 10
}

Response:
{
    "success": true,
    "result": "10",
    "input": "1010",
    "from_base": 2,
    "to_base": 10
}
```

### 批量转换接口
```
POST /api/convert_all
Content-Type: application/json

{
    "value": "255",
    "from_base": 10
}

Response:
{
    "success": true,
    "results": {
        "binary": "11111111",
        "octal": "377",
        "decimal": "255",
        "hexadecimal": "FF"
    }
}
```

## 项目结构

```
进制转换工具/
├── app.py                 # Flask后端主程序
├── converter.py           # 进制转换核心逻辑
├── requirements.txt       # Python依赖
├── README.md             # 项目说明文档
├── static/               # 静态资源
│   ├── css/
│   │   └── style.css     # 样式文件
│   └── js/
│       └── main.js       # 前端JavaScript
└── templates/            # HTML模板
    └── index.html        # 主页面

```

## 常见问题

### Q: 支持负数吗？
A: 目前主要支持正数转换，负数请先转换正数部分，然后手动添加负号。

### Q: 最大支持多大的数？
A: Python的整数没有位数限制，理论上支持任意大的整数。

### Q: 小数精度是多少？
A: 小数部分默认保留10位，可在代码中调整。

## 开发计划

- [ ] 支持负数转换
- [ ] 添加科学计数法支持
- [ ] 提供命令行版本
- [ ] 添加单元测试
- [ ] 支持更多导出格式

## 许可证

MIT License

## 作者

进制转换工具开发团队

---
**享受转换的乐趣！** 🎉

