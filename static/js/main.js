// 全局变量
let conversionHistory = [];

// DOM元素
const elements = {
    inputValue: document.getElementById('inputValue'),
    fromBase: document.getElementById('fromBase'),
    toBase: document.getElementById('toBase'),
    convertBtn: document.getElementById('convertBtn'),
    convertAllBtn: document.getElementById('convertAllBtn'),
    clearBtn: document.getElementById('clearBtn'),
    resultSection: document.getElementById('resultSection'),
    singleResult: document.getElementById('singleResult'),
    multipleResults: document.getElementById('multipleResults'),
    resultValue: document.getElementById('resultValue'),
    decimalValue: document.getElementById('decimalValue'),
    binaryResult: document.getElementById('binaryResult'),
    octalResult: document.getElementById('octalResult'),
    decimalResult: document.getElementById('decimalResult'),
    hexadecimalResult: document.getElementById('hexadecimalResult'),
    inputError: document.getElementById('inputError'),
    historyList: document.getElementById('historyList'),
    clearHistoryBtn: document.getElementById('clearHistoryBtn'),
    themeToggle: document.getElementById('themeToggle'),
    toast: document.getElementById('toast')
};

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    loadHistory();
    attachEventListeners();
});

// 主题切换
function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
        elements.themeToggle.querySelector('.theme-icon').textContent = '☀️';
    }
}

elements.themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('dark-theme');
    const isDark = document.body.classList.contains('dark-theme');
    elements.themeToggle.querySelector('.theme-icon').textContent = isDark ? '☀️' : '🌙';
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
    showToast(isDark ? '已切换到暗色模式' : '已切换到亮色模式', 'success');
});

// 绑定事件监听器
function attachEventListeners() {
    // 转换按钮
    elements.convertBtn.addEventListener('click', performConversion);
    elements.convertAllBtn.addEventListener('click', performBatchConversion);
    elements.clearBtn.addEventListener('click', clearAll);

    // 输入框回车键
    elements.inputValue.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            performConversion();
        }
    });

    // 实时验证输入
    elements.inputValue.addEventListener('input', () => {
        validateInput();
    });

    elements.fromBase.addEventListener('change', () => {
        validateInput();
        updateBaseButtons('fromBase');
    });

    elements.toBase.addEventListener('change', () => {
        updateBaseButtons('toBase');
    });

    // 进制快捷按钮
    document.querySelectorAll('.base-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const target = btn.dataset.target;
            const value = btn.dataset.value;
            elements[target].value = value;
            updateBaseButtons(target);
            validateInput();
        });
    });

    // 复制按钮
    document.querySelectorAll('.copy-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const targetId = btn.dataset.target;
            const text = document.getElementById(targetId).textContent;
            copyToClipboard(text);
        });
    });

    // 历史记录
    elements.clearHistoryBtn.addEventListener('click', clearHistory);

    // 帮助和关于链接
    document.getElementById('helpLink').addEventListener('click', (e) => {
        e.preventDefault();
        showToast('💡 输入数值 → 选择进制 → 点击转换', 'success');
    });

    document.getElementById('aboutLink').addEventListener('click', (e) => {
        e.preventDefault();
        showToast('进制转换工具 v1.0 - 支持2-62进制', 'success');
    });
}

// 更新进制按钮状态
function updateBaseButtons(targetId) {
    const value = elements[targetId].value;
    document.querySelectorAll(`.base-btn[data-target="${targetId}"]`).forEach(btn => {
        btn.classList.toggle('active', btn.dataset.value === value);
    });
}

// 验证输入
function validateInput() {
    const value = elements.inputValue.value.trim();
    const fromBase = parseInt(elements.fromBase.value);

    if (!value) {
        elements.inputError.textContent = '';
        return true;
    }

    if (!fromBase || fromBase < 2 || fromBase > 62) {
        elements.inputError.textContent = '源进制必须在2-62之间';
        return false;
    }

    // 调用API验证
    fetch('/api/validate', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            value: value,
            base: fromBase
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success && !data.valid) {
            elements.inputError.textContent = `输入的数值不符合${fromBase}进制格式`;
        } else {
            elements.inputError.textContent = '';
        }
    })
    .catch(error => {
        console.error('验证错误:', error);
    });

    return true;
}

// 执行单次转换
async function performConversion() {
    const value = elements.inputValue.value.trim();
    const fromBase = parseInt(elements.fromBase.value);
    const toBase = parseInt(elements.toBase.value);

    if (!value) {
        showToast('请输入要转换的数值', 'error');
        elements.inputValue.focus();
        return;
    }

    if (!fromBase || !toBase) {
        showToast('请选择源进制和目标进制', 'error');
        return;
    }

    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                value: value,
                from_base: fromBase,
                to_base: toBase
            })
        });

        const data = await response.json();

        if (data.success) {
            displaySingleResult(data);
            addToHistory({
                type: 'single',
                input: value,
                fromBase: fromBase,
                toBase: toBase,
                result: data.result,
                timestamp: new Date()
            });
            showToast('转换成功！', 'success');
        } else {
            showToast(data.error || '转换失败', 'error');
        }
    } catch (error) {
        showToast('网络错误，请稍后重试', 'error');
        console.error('转换错误:', error);
    }
}

// 执行批量转换
async function performBatchConversion() {
    const value = elements.inputValue.value.trim();
    const fromBase = parseInt(elements.fromBase.value);

    if (!value) {
        showToast('请输入要转换的数值', 'error');
        elements.inputValue.focus();
        return;
    }

    if (!fromBase) {
        showToast('请选择源进制', 'error');
        return;
    }

    try {
        const response = await fetch('/api/convert_all', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                value: value,
                from_base: fromBase
            })
        });

        const data = await response.json();

        if (data.success) {
            displayMultipleResults(data);
            addToHistory({
                type: 'batch',
                input: value,
                fromBase: fromBase,
                results: data.results,
                timestamp: new Date()
            });
            showToast('批量转换成功！', 'success');
        } else {
            showToast(data.error || '转换失败', 'error');
        }
    } catch (error) {
        showToast('网络错误，请稍后重试', 'error');
        console.error('批量转换错误:', error);
    }
}

// 显示单次转换结果
function displaySingleResult(data) {
    elements.resultValue.textContent = data.result;
    elements.decimalValue.textContent = data.decimal_value.toFixed(6);

    elements.singleResult.style.display = 'block';
    elements.multipleResults.style.display = 'none';
    elements.resultSection.style.display = 'block';

    // 滚动到结果区域
    elements.resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// 显示批量转换结果
function displayMultipleResults(data) {
    elements.binaryResult.textContent = data.results.binary;
    elements.octalResult.textContent = data.results.octal;
    elements.decimalResult.textContent = data.results.decimal;
    elements.hexadecimalResult.textContent = data.results.hexadecimal;

    elements.singleResult.style.display = 'none';
    elements.multipleResults.style.display = 'block';
    elements.resultSection.style.display = 'block';

    // 滚动到结果区域
    elements.resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// 清空所有内容
function clearAll() {
    elements.inputValue.value = '';
    elements.inputError.textContent = '';
    elements.resultSection.style.display = 'none';
    elements.inputValue.focus();
    showToast('已清空', 'success');
}

// 复制到剪贴板
async function copyToClipboard(text) {
    try {
        await navigator.clipboard.writeText(text);
        showToast('已复制到剪贴板！', 'success');
    } catch (error) {
        // 降级方案
        const textarea = document.createElement('textarea');
        textarea.value = text;
        textarea.style.position = 'fixed';
        textarea.style.opacity = '0';
        document.body.appendChild(textarea);
        textarea.select();
        try {
            document.execCommand('copy');
            showToast('已复制到剪贴板！', 'success');
        } catch (err) {
            showToast('复制失败', 'error');
        }
        document.body.removeChild(textarea);
    }
}

// 添加到历史记录
function addToHistory(record) {
    conversionHistory.unshift(record);

    // 限制历史记录数量
    if (conversionHistory.length > 10) {
        conversionHistory = conversionHistory.slice(0, 10);
    }

    saveHistory();
    renderHistory();
}

// 渲染历史记录
function renderHistory() {
    if (conversionHistory.length === 0) {
        elements.historyList.innerHTML = '<p class="empty-message">暂无转换历史</p>';
        return;
    }

    elements.historyList.innerHTML = conversionHistory.map((record, index) => {
        const timeStr = formatTime(record.timestamp);

        if (record.type === 'single') {
            return `
                <div class="history-item" onclick="loadHistoryItem(${index})">
                    <div class="history-time">${timeStr}</div>
                    <div class="history-content">
                        ${record.input} (${record.fromBase}进制) → ${record.result} (${record.toBase}进制)
                    </div>
                </div>
            `;
        } else {
            return `
                <div class="history-item" onclick="loadHistoryItem(${index})">
                    <div class="history-time">${timeStr}</div>
                    <div class="history-content">
                        ${record.input} (${record.fromBase}进制) → 批量转换
                    </div>
                </div>
            `;
        }
    }).join('');
}

// 加载历史记录项
function loadHistoryItem(index) {
    const record = conversionHistory[index];
    elements.inputValue.value = record.input;
    elements.fromBase.value = record.fromBase;
    updateBaseButtons('fromBase');

    if (record.type === 'single') {
        elements.toBase.value = record.toBase;
        updateBaseButtons('toBase');
        performConversion();
    } else {
        performBatchConversion();
    }

    showToast('已加载历史记录', 'success');
}

// 清空历史记录
function clearHistory() {
    if (confirm('确定要清空所有历史记录吗？')) {
        conversionHistory = [];
        saveHistory();
        renderHistory();
        showToast('历史记录已清空', 'success');
    }
}

// 保存历史记录到本地存储
function saveHistory() {
    try {
        localStorage.setItem('conversionHistory', JSON.stringify(conversionHistory));
    } catch (error) {
        console.error('保存历史记录失败:', error);
    }
}

// 从本地存储加载历史记录
function loadHistory() {
    try {
        const saved = localStorage.getItem('conversionHistory');
        if (saved) {
            conversionHistory = JSON.parse(saved);
            // 转换时间戳字符串为Date对象
            conversionHistory = conversionHistory.map(record => ({
                ...record,
                timestamp: new Date(record.timestamp)
            }));
            renderHistory();
        }
    } catch (error) {
        console.error('加载历史记录失败:', error);
        conversionHistory = [];
    }
}

// 格式化时间
function formatTime(date) {
    const now = new Date();
    const diff = now - date;

    if (diff < 60000) { // 1分钟内
        return '刚刚';
    } else if (diff < 3600000) { // 1小时内
        return `${Math.floor(diff / 60000)}分钟前`;
    } else if (diff < 86400000) { // 24小时内
        return `${Math.floor(diff / 3600000)}小时前`;
    } else {
        const month = date.getMonth() + 1;
        const day = date.getDate();
        const hour = date.getHours().toString().padStart(2, '0');
        const minute = date.getMinutes().toString().padStart(2, '0');
        return `${month}月${day}日 ${hour}:${minute}`;
    }
}

// 显示提示消息
function showToast(message, type = 'success') {
    elements.toast.textContent = message;
    elements.toast.className = `toast show ${type}`;

    setTimeout(() => {
        elements.toast.classList.remove('show');
    }, 3000);
}

// 工具函数：防抖
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// 导出功能（可选）
function exportResults() {
    const value = elements.inputValue.value.trim();
    if (!value) {
        showToast('没有可导出的结果', 'error');
        return;
    }

    let content = `进制转换结果\n`;
    content += `时间: ${new Date().toLocaleString()}\n`;
    content += `输入: ${value}\n`;
    content += `源进制: ${elements.fromBase.value}\n\n`;

    if (elements.multipleResults.style.display === 'block') {
        content += `二进制: ${elements.binaryResult.textContent}\n`;
        content += `八进制: ${elements.octalResult.textContent}\n`;
        content += `十进制: ${elements.decimalResult.textContent}\n`;
        content += `十六进制: ${elements.hexadecimalResult.textContent}\n`;
    } else if (elements.singleResult.style.display === 'block') {
        content += `目标进制: ${elements.toBase.value}\n`;
        content += `结果: ${elements.resultValue.textContent}\n`;
    }

    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `conversion_${Date.now()}.txt`;
    a.click();
    URL.revokeObjectURL(url);

    showToast('结果已导出', 'success');
}

// 键盘快捷键
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter: 转换
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        performConversion();
    }

    // Ctrl/Cmd + K: 清空
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        clearAll();
    }

    // Ctrl/Cmd + Shift + Enter: 批量转换
    if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key === 'Enter') {
        e.preventDefault();
        performBatchConversion();
    }
});

