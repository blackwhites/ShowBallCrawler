## 项目简介
自动化采集雪球指定用户的最新动态信息，包括：
- 用户发布的实时内容
- 发布时间（精确到分钟级）
- 用户身份标识
- 数据自动持久化为JSON格式

## 功能特性
✅ 支持多用户并行采集
✅ 自动处理网页折叠内容展开
✅ 智能时间解析（兼容相对/绝对时间格式）
✅ 完整的异常处理机制
✅ 持久化存储（自动生成带日期的JSON文件）
✅ **支持Headless模式** - 适用于Linux服务器等无GUI环境
✅ **Cookie持久化** - 登录一次，长期有效

## 环境要求
- Python 3.7+
- Chrome/Chromium 浏览器（headless模式下也需要）
- ChromeDriver（与Chrome版本匹配）

## 依赖安装
```bash
pip install selenium beautifulsoup4
```

## 使用方法

### 方式一：GUI模式（Windows/macOS）
适用于有图形界面的系统，复用系统Chrome登录态

1. 在系统Chrome浏览器中手动登录雪球账号
2. 配置用户列表（编辑 `config.py`）
3. 运行爬虫：
```bash
python main.py
```

### 方式二：Headless模式（推荐用于Linux服务器）
适用于无图形界面的环境，使用Cookie持久化

#### 第一步：首次登录并保存Cookie
```bash
python login_helper.py
```

执行后会打开一个浏览器窗口（需要本地或远程桌面环境），按提示手动登录雪球：
- 支持账号密码登录
- 支持手机验证码登录
- 支持扫码登录

登录成功后，脚本会自动保存Cookie到 `xueqiu_cookies.json`

**如果是纯命令行环境（无法打开浏览器）：**
1. 在本地机器上运行 `login_helper.py` 完成登录
2. 将生成的 `xueqiu_cookies.json` 文件上传到服务器

#### 第二步：配置用户列表
编辑 `config.py`，添加要爬取的雪球用户主页链接：
```python
USER_LIST = [
    "https://xueqiu.com/u/1234567890",  # 用户1
    "https://xueqiu.com/u/0987654321",  # 用户2
]
```

#### 第三步：运行爬虫（headless模式）
```bash
python main.py
```

爬虫会自动：
1. 加载保存的Cookie
2. 验证登录状态
3. 以headless模式爬取数据
4. 保存结果到 `./雪球用户每日信息/YYYY-MM-DD.json`

## 配置说明

### actuate.py - 浏览器驱动配置
```python
# 获取driver实例
driver = get_driver(
    headless=True,      # True=无头模式, False=GUI模式
    use_cookies=True    # True=加载Cookie, False=不加载
)
```

### Cookie管理
- Cookie文件位置：`xueqiu_cookies.json`
- Cookie有效期：根据雪球设置，通常较长时间有效
- 失效处理：如提示Cookie失效，重新运行 `login_helper.py`

## 文件说明
```
ShowBallCrawler/
├── main.py              # 主爬虫程序
├── actuate.py           # 浏览器驱动配置（支持headless和Cookie）
├── config.py            # 用户配置文件
├── cookie_manager.py    # Cookie管理模块
├── login_helper.py      # 登录助手（首次登录用）
├── xueqiu_cookies.json  # Cookie存储文件（自动生成）
└── 雪球用户每日信息/     # 数据输出目录
    └── YYYY-MM-DD.json  # 每日数据文件
```

## 常见问题

### Q1: Linux服务器上没有Chrome怎么办？
安装Chromium（headless Chrome的开源版本）：
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install chromium-browser chromium-chromedriver

# CentOS/RHEL
sudo yum install chromium chromium-headless
```

### Q2: Cookie失效怎么办？
重新运行登录助手保存新Cookie：
```bash
python login_helper.py
```

### Q3: 如何在纯命令行环境（无X11）中获取Cookie？
方案A：在本地机器运行 `login_helper.py`，然后上传 `xueqiu_cookies.json` 到服务器

方案B：使用SSH X11转发（需要本地有X服务器）：
```bash
ssh -X user@server
python login_helper.py
```

### Q4: Headless模式下如何调试？
临时使用GUI模式查看浏览器行为：
```python
# 修改main.py中的get_driver调用
driver = get_driver(headless=False, use_cookies=True)
```

## 技术架构
- **爬虫引擎**: Selenium WebDriver
- **HTML解析**: BeautifulSoup4
- **浏览器**: Chrome/Chromium (headless mode)
- **认证方式**: Cookie持久化（避免重复登录和验证码）
- **数据格式**: JSON