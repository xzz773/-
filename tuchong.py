import requests
import re
import os
import time
import random
from hashlib import md5
from requests.exceptions import RequestException
import urllib.robotparser

"""
info:
author:CriseLYJ
github:https://github.com/CriseLYJ/
update_time:2019-3-6
"""

# 建议：将cookie移到环境变量或配置文件中
headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
    'accept-encoding': 'gzip, deflate, br',
    'accept-language': 'zh-CN,zh;q=0.9',
    # 移除硬编码的cookie，或从环境变量读取
    # 'cookie': os.getenv('TUCHONG_COOKIE', ''),
    'dnt': '1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}


def check_robots_permission():
    """检查robots.txt权限"""
    try:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url("https://stock.tuchong.com/robots.txt")
        rp.read()
        return rp.can_fetch("*", "https://stock.tuchong.com/api/free/search/")
    except Exception:
        print("警告：无法读取robots.txt，继续执行")
        return True  # 如果无法检查，默认允许


def get_imageID(term, page):
    try:
        print(f'获取第{page}页图片ID...')
        url = f'https://stock.tuchong.com/api/free/search/?term={term}&page={str(page)}'
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 检查HTTP错误

        # 修复：调用解析函数
        json_data = response.json()
        return parse_imgID(json_data)
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")
        return None
    except Exception as e:
        print(f"未知错误: {e}")
        return None


def parse_imgID(imageID):
    print('解析imageID')
    if not imageID:
        print("没有获取到数据")
        return False

    data = imageID.get('data')
    if not data:
        print("数据格式错误")
        return False

    hits = data.get('hits')
    if hits:
        print(f'找到{len(hits)}个图片ID')
        for item in hits:
            Id = item.get('imageId')
            if Id:
                get_ImageJPG(Id)
        return True
    else:
        print("没有找到图片")
        return False


def get_ImageJPG(id):
    if id:
        try:
            print(f'获取图片 {id} 的详细信息...')
            url = 'https://stock.tuchong.com/free/image/?imageId=' + str(id)
            req = requests.get(url, headers=headers, timeout=10)
            if req.status_code == 200:
                return parse_imgURL(req.text)
            else:
                print(f"请求失败，状态码：{req.status_code}")
                return None
        except Exception as e:
            print(f"获取图片详情失败: {e}")
            return None


def parse_imgURL(html):
    if html:
        print('解析HTML图片URL...')
        # 使用正则表达式提取图片URL
        url = re.findall('<div.*?class="image-cover".*?<img.*?src="(.*?)">.*?</div>', html, re.S)

        if url:
            for item in url:
                print("准备下载...", item)
                download_image(item)
            return True
        else:
            print("未找到图片URL")
            return False
    return None


def download_image(url):
    try:
        urls = 'https:' + url
        print(f"下载图片: {urls}")
        ir = requests.get(urls, headers=headers, timeout=10)
        if ir.status_code == 200:
            save_image(ir.content)
        else:
            print(f"下载失败，状态码：{ir.status_code}")
        return None
    except RequestException as e:
        print(f"下载请求异常: {e}")
        return None
    except Exception as e:
        print(f"下载失败: {e}")
        return None


def save_image(content):
    try:
        # 创建图片文件夹（如果不存在）
        img_dir = "downloaded_images"
        if not os.path.exists(img_dir):
            os.makedirs(img_dir)

        # 生成文件名
        file_name = f"{md5(content).hexdigest()}.jpg"
        file_path = os.path.join(img_dir, file_name)

        if not os.path.exists(file_path):
            with open(file_path, 'wb') as f:
                f.write(content)
            print(f'下载成功: {file_name}')
        else:
            print(f'文件已存在: {file_name}')
    except Exception as e:
        print(f"保存图片失败: {e}")


def main():
    # 检查robots.txt
    if not check_robots_permission():
        print("网站不允许爬取该页面")
        return

    term = input('输入想要搜索的内容: ')
    if not term:
        print("请输入搜索内容")
        return

    total_pages = 6
    successful_pages = 0

    for i in range(1, total_pages + 1):
        print(f"\n{'=' * 40}")
        print(f"开始处理第 {i}/{total_pages} 页")

        result = get_imageID(term, i)
        if result:
            successful_pages += 1

        # 如果不是最后一页，添加延迟
        if i < total_pages:
            delay = random.uniform(1, 3)
            print(f"等待{delay:.2f}秒后继续...")
            time.sleep(delay)

    print(f"\n{'=' * 40}")
    print(f"爬取完成！成功处理 {successful_pages}/{total_pages} 页")


if __name__ == '__main__':
    main()