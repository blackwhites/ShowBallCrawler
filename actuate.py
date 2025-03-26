import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

def get_driver():    
    # 创建新浏览器实例（首次运行或原实例已关闭）
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("detach", True)  # 程序执行完毕时保持浏览器不退出
    
    # 动态获取用户数据目录（跨平台兼容）
    if os.name == 'nt':  # Windows
        user_data_dir = os.path.join(os.environ['APPDATA'], 'Google', 'Chrome', 'User Data')
    elif os.name == 'posix':  # macOS/Linux
        user_data_dir = os.path.join(os.environ['HOME'], '.config', 'google-chrome', 'User Data')
    else:
        raise OSError("Unsupported operating system")
    options.add_argument(f"user-data-dir={user_data_dir}")
    
    
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver