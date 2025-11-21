"""
Cookie管理模块 - 用于保存和加载雪球登录Cookie
"""
import json
import os
from datetime import datetime


class CookieManager:
    def __init__(self, cookie_file="xueqiu_cookies.json"):
        """初始化Cookie管理器

        Args:
            cookie_file: Cookie保存的文件名
        """
        self.cookie_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            cookie_file
        )

    def save_cookies(self, driver):
        """保存浏览器Cookie到本地文件

        Args:
            driver: Selenium WebDriver实例
        """
        cookies = driver.get_cookies()
        cookie_data = {
            "cookies": cookies,
            "saved_at": datetime.now().isoformat(),
        }

        with open(self.cookie_file, "w", encoding="utf-8") as f:
            json.dump(cookie_data, f, ensure_ascii=False, indent=2)

        print(f"✓ Cookie已保存到: {self.cookie_file}")
        print(f"✓ 保存时间: {cookie_data['saved_at']}")
        print(f"✓ Cookie数量: {len(cookies)}")

    def load_cookies(self, driver):
        """从本地文件加载Cookie到浏览器

        Args:
            driver: Selenium WebDriver实例

        Returns:
            bool: 加载成功返回True，失败返回False
        """
        if not os.path.exists(self.cookie_file):
            print(f"✗ Cookie文件不存在: {self.cookie_file}")
            return False

        try:
            with open(self.cookie_file, "r", encoding="utf-8") as f:
                cookie_data = json.load(f)

            cookies = cookie_data.get("cookies", [])
            saved_at = cookie_data.get("saved_at", "未知")

            # 先访问雪球主页（必须先访问域名才能添加Cookie）
            driver.get("https://xueqiu.com")

            # 添加所有Cookie
            for cookie in cookies:
                # 移除可能导致问题的字段
                cookie.pop('sameSite', None)
                cookie.pop('expiry', None)
                try:
                    driver.add_cookie(cookie)
                except Exception as e:
                    print(f"警告: 添加Cookie失败 - {cookie.get('name')}: {str(e)}")

            print(f"✓ Cookie加载成功")
            print(f"✓ Cookie保存时间: {saved_at}")
            print(f"✓ 已加载 {len(cookies)} 个Cookie")
            return True

        except Exception as e:
            print(f"✗ Cookie加载失败: {str(e)}")
            return False

    def is_cookie_valid(self, driver):
        """检查Cookie是否有效（即是否已登录）

        Args:
            driver: Selenium WebDriver实例

        Returns:
            bool: Cookie有效返回True，否则返回False
        """
        try:
            # 访问需要登录的页面
            driver.get("https://xueqiu.com")
            driver.implicitly_wait(3)

            # 检查页面源码中是否包含登录用户信息
            page_source = driver.page_source

            # 如果页面包含登录按钮或登录链接，说明未登录
            if "登录" in page_source or "login" in page_source.lower():
                # 但需要排除已登录情况下的"登录其他账号"等文本
                if "退出" in page_source or "logout" in page_source.lower():
                    print("✓ Cookie有效，已登录")
                    return True
                else:
                    print("✗ Cookie已失效，需要重新登录")
                    return False
            else:
                print("✓ Cookie有效，已登录")
                return True

        except Exception as e:
            print(f"✗ Cookie验证失败: {str(e)}")
            return False

    def delete_cookies(self):
        """删除本地Cookie文件"""
        if os.path.exists(self.cookie_file):
            os.remove(self.cookie_file)
            print(f"✓ Cookie文件已删除: {self.cookie_file}")
        else:
            print(f"✗ Cookie文件不存在: {self.cookie_file}")
