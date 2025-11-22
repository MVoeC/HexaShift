# 快速开始指南

## 🚀 快速启动

1. **安装依赖**
```bash
pip install -r requirements.txt
```

2. **启动服务器**
```bash
python app.py
```

3. **访问应用**
打开浏览器，访问: http://localhost:5000

## 📖 使用示例

### 示例1：二进制转十进制
- 输入: `1010`
- 源进制: `2`
- 目标进制: `10`
- 结果: `10`

### 示例2：十进制转十六进制
- 输入: `255`
- 源进制: `10`
- 目标进制: `16`
- 结果: `FF`

### 示例3：浮点数转换
- 输入: `10.5`
- 源进制: `10`
- 目标进制: `2`
- 结果: `1010.1`

### 示例4：高进制转换
- 输入: `Z`
- 源进制: `36`
- 目标进制: `10`
- 结果: `35`

## ⌨️ 快捷键

- `Enter` - 执行转换
- `Ctrl + Enter` - 执行转换
- `Ctrl + K` - 清空输入
- `Ctrl + Shift + Enter` - 批量转换

## 🎯 功能亮点

✅ 支持2-62进制任意转换
✅ 支持浮点数转换
✅ 批量转换到常用进制
✅ 转换历史记录
✅ 深色模式切换
✅ 一键复制结果
✅ 输入实时验证
✅ 响应式设计

## 🛠️ 技术栈

- **后端**: Python 3 + Flask
- **前端**: HTML5 + CSS3 + JavaScript
- **API**: RESTful

## 📝 API文档

### POST /api/convert
单次转换接口

**请求示例**:
```json
{
    "value": "1010",
    "from_base": 2,
    "to_base": 10
}
```

**响应示例**:
```json
{
    "success": true,
    "result": "10",
    "decimal_value": 10,
    "from_base": 2,
    "to_base": 10
}
```

### POST /api/convert_all
批量转换接口

**请求示例**:
```json
{
    "value": "255",
    "from_base": 10
}
```

**响应示例**:
```json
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

## 🔧 故障排除

### 问题: 端口5000已被占用
解决方案: 修改 app.py 中的端口号
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # 改为8000或其他端口
```

### 问题: 无法安装依赖
解决方案: 尝试升级pip
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 📧 反馈

如有问题或建议，欢迎反馈！

---
**祝使用愉快！** 🎉

