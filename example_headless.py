"""
Headless模式使用示例

演示如何在无GUI环境下使用Cookie进行爬取
"""
from actuate import get_driver
from cookie_manager import CookieManager
import time


def example_headless_crawl():
    """Headless模式爬取示例"""

    print("=" * 60)
    print("Headless模式爬取示例")
    print("=" * 60)

    # 创建headless浏览器实例（自动加载Cookie）
    print("\n1. 初始化Headless浏览器...")
    driver = get_driver(headless=True, use_cookies=True)

    try:
        # 访问雪球用户主页
        print("\n2. 访问雪球用户主页...")
        test_url = "https://xueqiu.com/u/1955602780"  # 示例用户
        driver.get(test_url)
        time.sleep(3)

        # 检查是否登录成功
        print("\n3. 检查登录状态...")
        page_source = driver.page_source

        if "退出" in page_source or "logout" in page_source.lower():
            print("✓ 登录状态有效，可以正常爬取")

            # 获取页面标题
            print(f"\n页面标题: {driver.title}")

            # 这里可以添加实际的爬取逻辑
            print("\n✓ Headless模式工作正常！")
            print("现在可以运行 main.py 进行实际爬取")

        else:
            print("✗ 未检测到登录状态")
            print("请先运行 login_helper.py 保存Cookie")

    except Exception as e:
        print(f"\n✗ 发生错误: {str(e)}")

    finally:
        print("\n4. 关闭浏览器...")
        driver.quit()
        print("✓ 示例运行完成")


def example_cookie_management():
    """Cookie管理示例"""

    print("\n" + "=" * 60)
    print("Cookie管理示例")
    print("=" * 60)

    cookie_manager = CookieManager()

    # 示例1：检查Cookie文件是否存在
    import os
    if os.path.exists(cookie_manager.cookie_file):
        print(f"\n✓ Cookie文件存在: {cookie_manager.cookie_file}")

        # 读取Cookie信息
        import json
        with open(cookie_manager.cookie_file, 'r') as f:
            data = json.load(f)
            print(f"  - 保存时间: {data.get('saved_at', '未知')}")
            print(f"  - Cookie数量: {len(data.get('cookies', []))}")
    else:
        print(f"\n✗ Cookie文件不存在: {cookie_manager.cookie_file}")
        print("  请运行: python login_helper.py")


if __name__ == "__main__":
    print("\n请选择示例：")
    print("1. Headless模式爬取示例")
    print("2. Cookie管理示例")

    choice = input("\n请输入选项 (1/2): ").strip()

    if choice == "1":
        example_headless_crawl()
    elif choice == "2":
        example_cookie_management()
    else:
        print("无效选项")
