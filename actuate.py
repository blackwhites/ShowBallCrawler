import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from cookie_manager import CookieManager


def get_driver(headless=True, use_cookies=True):
    """
    创建并返回配置好的WebDriver实例

    Args:
        headless: 是否使用无头模式（默认True）
        use_cookies: 是否加载本地Cookie（默认True）

    Returns:
        WebDriver实例
    """
    # 创建新浏览器实例（首次运行或原实例已关闭）
    options = webdriver.ChromeOptions()

    # 反爬虫检测配置
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    # Headless模式配置
    if headless:
        print("✓ 使用Headless模式")
        options.add_argument("--headless=new")  # 新版headless模式
        options.add_argument("--no-sandbox")  # Linux环境必需
        options.add_argument("--disable-dev-shm-usage")  # 解决资源限制问题
        options.add_argument("--disable-gpu")  # 禁用GPU加速
        options.add_argument(
            "user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    else:
        options.add_experimental_option("detach", True)  # GUI模式保持浏览器不退出

        # 尝试使用系统Chrome的用户数据目录（仅在非headless模式）
        try:
            if os.name == 'nt':  # Windows
                user_data_dir = os.path.join(
                    os.environ['APPDATA'], 'Google', 'Chrome', 'User Data'
                )
            elif os.name == 'posix':  # macOS/Linux
                user_data_dir = os.path.join(
                    os.environ['HOME'], '.config', 'google-chrome', 'User Data'
                )
            else:
                raise OSError("Unsupported operating system")

            if os.path.exists(user_data_dir):
                options.add_argument(f"user-data-dir={user_data_dir}")
                print(f"✓ 使用系统Chrome用户数据: {user_data_dir}")
            else:
                print("⚠ 系统Chrome用户数据目录不存在，将使用临时配置")
        except Exception as e:
            print(f"⚠ 无法使用系统Chrome用户数据: {str(e)}")

    # 创建驱动
    driver = webdriver.Chrome(options=options)

    if not headless:
        driver.maximize_window()

    # 加载Cookie（如果启用）
    if use_cookies and headless:
        cookie_manager = CookieManager()
        cookie_loaded = cookie_manager.load_cookies(driver)

        if cookie_loaded:
            # 验证Cookie是否有效
            if not cookie_manager.is_cookie_valid(driver):
                print("⚠ Cookie已失效，请运行 login_helper.py 重新登录")
        else:
            print("⚠ 未找到Cookie文件，请先运行 login_helper.py 进行登录")

    return driver