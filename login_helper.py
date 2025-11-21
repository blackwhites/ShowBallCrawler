"""
雪球登录助手 - 用于首次登录并保存Cookie

使用方法：
1. 运行此脚本: python login_helper.py
2. 在打开的浏览器中手动登录雪球
3. 登录成功后，脚本会自动保存Cookie
4. 后续运行main.py时会自动使用保存的Cookie
"""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from actuate import get_driver
from cookie_manager import CookieManager


def manual_login():
    """手动登录模式 - 打开浏览器让用户手动登录"""
    print("=" * 60)
    print("雪球登录助手 - 手动登录模式")
    print("=" * 60)
    print("\n请按照以下步骤操作：")
    print("1. 浏览器窗口将自动打开雪球登录页面")
    print("2. 请在浏览器中完成登录（账号密码/手机验证码/扫码等）")
    print("3. 登录成功后，在此终端按Enter键保存Cookie")
    print("=" * 60)

    # 使用非headless模式，方便用户手动登录
    driver = get_driver(headless=False, use_cookies=False)

    try:
        # 访问雪球登录页
        print("\n正在打开雪球登录页面...")
        driver.get("https://xueqiu.com")
        time.sleep(2)

        # 等待用户手动登录
        input("\n请在浏览器中完成登录，登录成功后按Enter键继续...")

        # 验证是否已登录
        print("\n正在验证登录状态...")
        page_source = driver.page_source

        if "退出" in page_source or "logout" in page_source.lower():
            print("✓ 登录成功！")

            # 保存Cookie
            cookie_manager = CookieManager()
            cookie_manager.save_cookies(driver)

            print("\n" + "=" * 60)
            print("✓ Cookie保存成功！")
            print("✓ 现在可以使用headless模式运行main.py了")
            print("=" * 60)
        else:
            print("✗ 未检测到登录状态，请确保已成功登录")
            print("提示: 如果已登录，请在雪球首页停留，然后重试")

    except Exception as e:
        print(f"\n✗ 发生错误: {str(e)}")

    finally:
        # 保持浏览器打开5秒，让用户看到结果
        print("\n浏览器将在5秒后关闭...")
        time.sleep(5)
        driver.quit()


def auto_login_with_password(username, password):
    """
    自动登录模式 - 使用账号密码登录（需要根据雪球实际登录页面调整）

    注意：此方法可能因雪球登录页面变化而失效，且可能遇到验证码

    Args:
        username: 用户名/手机号
        password: 密码
    """
    print("=" * 60)
    print("雪球登录助手 - 自动登录模式")
    print("=" * 60)
    print("\n警告: 自动登录可能遇到验证码，建议使用手动登录模式")
    print("=" * 60)

    driver = get_driver(headless=False, use_cookies=False)

    try:
        # 访问雪球登录页
        print("\n正在打开雪球登录页面...")
        driver.get("https://xueqiu.com")
        time.sleep(2)

        # 点击登录按钮（需要根据实际页面调整选择器）
        try:
            login_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CLASS_NAME, "login-button"))
            )
            login_btn.click()
            time.sleep(2)
        except Exception as e:
            print(f"⚠ 未找到登录按钮: {str(e)}")
            print("请手动点击登录按钮，然后在终端按Enter继续...")
            input()

        # 输入账号密码（需要根据实际页面调整选择器）
        print("\n正在填写登录信息...")

        # 以下代码需要根据雪球实际登录页面的DOM结构进行调整
        # 这只是示例，实际选择器可能不同
        try:
            username_input = driver.find_element(By.NAME, "username")
            password_input = driver.find_element(By.NAME, "password")
            username_input.send_keys(username)
            password_input.send_keys(password)

            # 点击登录提交按钮
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            submit_btn.click()

            time.sleep(5)  # 等待登录完成

        except Exception as e:
            print(f"⚠ 自动填写失败: {str(e)}")
            print("请手动完成登录，然后在终端按Enter继续...")
            input()

        # 验证登录状态
        print("\n正在验证登录状态...")
        page_source = driver.page_source

        if "退出" in page_source or "logout" in page_source.lower():
            print("✓ 登录成功！")

            # 保存Cookie
            cookie_manager = CookieManager()
            cookie_manager.save_cookies(driver)

            print("\n" + "=" * 60)
            print("✓ Cookie保存成功！")
            print("✓ 现在可以使用headless模式运行main.py了")
            print("=" * 60)
        else:
            print("✗ 登录失败，请检查账号密码或手动完成验证")

    except Exception as e:
        print(f"\n✗ 发生错误: {str(e)}")

    finally:
        print("\n浏览器将在5秒后关闭...")
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    print("\n请选择登录模式：")
    print("1. 手动登录（推荐）- 打开浏览器，手动完成登录")
    print("2. 自动登录（实验性）- 使用账号密码自动登录")

    choice = input("\n请输入选项 (1/2，默认1): ").strip()

    if choice == "2":
        print("\n注意: 自动登录功能可能因页面变化而失效")
        username = input("请输入用户名/手机号: ").strip()
        password = input("请输入密码: ").strip()

        if username and password:
            auto_login_with_password(username, password)
        else:
            print("✗ 用户名或密码不能为空")
    else:
        # 默认使用手动登录
        manual_login()
