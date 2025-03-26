from datetime import datetime as dt, timedelta
import datetime
import os
import json
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from bs4 import BeautifulSoup
from config import USER_LIST
from config import MAX_PAGES
from actuate import get_driver

# 记录开始时间
start_time = time.time()

def parse_time(raw_time_str, current_time):
    """解析多种时间格式并返回日期对象"""
    raw_time_str = raw_time_str.strip()
    try:
        if '小时前' in raw_time_str:
            hours = int(raw_time_str.split('小时前')[0])
            return (current_time - datetime.timedelta(hours=hours)).date()
        elif '分钟前' in raw_time_str:
            minutes = int(raw_time_str.split('分钟前')[0])
            return (current_time - datetime.timedelta(minutes=minutes)).date()
        else:
            # 处理绝对时间格式
            formats = [
                "%Y-%m-%d %H:%M",
                "%Y-%m-%d",
                "%m月%d日 %H:%M",
                "%m月%d日"
            ]
            for fmt in formats:
                try:
                    parsed = dt.strptime(raw_time_str, fmt)
                    if '%Y' not in fmt:
                        parsed = parsed.replace(year=current_time.year)
                    return parsed.date()
                except ValueError:
                    continue
            return None
    except Exception as e:
        print(f"时间解析异常: {str(e)}")
        return None

# 在爬取开始前获取基准时间
current_date = dt.now().date()
current_time = dt.now()

driver = get_driver()


# 全局数据存储列表
data_list = []

for user_url in USER_LIST:
    print(f"开始处理用户页面: {user_url}")
    try:
        driver.get(user_url)
        # 等待直到页面主要内容加载完成
        WebDriverWait(driver, 7).until(
            EC.presence_of_element_located((By.CLASS_NAME, "timeline__item"))
        )
    except Exception as e:
        print(f"页面加载失败: {user_url}, 错误信息: {str(e)}")
        continue  

    current_page = 1
    current_index = len(data_list) + 1 

    while current_page <= MAX_PAGES:
        print(f"正在爬取第 {current_page} 页...")

        # 展开所有折叠内容
        expand_buttons = driver.find_elements(By.CSS_SELECTOR, ".timeline__expand__control")
        for btn in expand_buttons:
            try:
                driver.execute_script("arguments[0].click();", btn)
                time.sleep(0.5)
            except Exception as e:
                print(f"展开内容失败: {str(e)}")

        # 解析页面内容
        soup = BeautifulSoup(driver.page_source, "html.parser")
        comments = soup.find_all("article", class_="timeline__item")

        # 提取数据
        for comment in comments:           
            # 判断是否符合当天时间
            time_elem = comment.find("a", class_="date-and-source")
            if not time_elem:
                continue
            raw_time = time_elem.text.split('·')[0].strip()
            parsed_date = parse_time(raw_time, current_time)
            
            if not parsed_date or parsed_date != current_date:
                continue  
            
            user_elem = comment.find("a", class_="user-name")
            content_elem = comment.select_one('div.content.content--description, div.content.content--detail')
            
            data_list.append({
                "用户": user_elem.text.strip() if user_elem else "匿名用户",
                "内容": content_elem.text.strip() if content_elem else "内容解析失败",
                "时间":  time_elem.text.split('·')[0].strip() if time_elem else "时间未知",
                "索引": current_index,
            })
            current_index += 1

        print(f"第 {current_page} 页采集完成，累计数据量: {len(data_list)} 条")
        current_page += 1 
    print(f"用户页面采集完成: {user_url}")

# 保存数据到文件
current_dir = os.path.dirname(os.path.abspath(__file__))
file_dir = os . path . join ( current_dir , "雪球用户每日信息" )
os . makedirs ( file_dir , exist_ok = True ) 
file_name = current_time . strftime ( "%Y-%m-%d" ) + ".json"
file_path = os . path . join ( file_dir , file_name )
try:
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data_list, f, ensure_ascii=False, indent=2)
    print(f"数据保存成功，总计 {len(data_list)} 条")
    end_time = time.time()
    total_time = end_time - start_time
    print(f"程序运行时间：{total_time:.2f} 秒")
except Exception as e:
    print(f"文件保存失败: {str(e)}")
