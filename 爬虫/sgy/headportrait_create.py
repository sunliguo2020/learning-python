# -*- coding: utf-8 -*-
"""
@author: sunliguo
@contact: QQ376440229
@Created on: 2026/3/13 10:50
"""
from login import login

BASE_HOST = '192.168.1.21'

if __name__ == '__main__':
    # http://192.168.1.21/app1/headportrait/create/1977855/
    session = login(f'http://{BASE_HOST}/account/login/')

    # 初始化计数器，从1开始计数
    count = 1

    # 打开id.txt文件，逐行读取ID
    # encoding='utf-8' 防止中文乱码，errors='ignore'忽略异常字符
    with open('id.txt', 'r', encoding='utf-8', errors='ignore') as f:
        # 遍历文件每一行数据
        for line in f:
            # 去除每行首尾的空格、换行符等空白字符，得到纯净的ID
            id = line.strip()

            # 如果该行是空行，跳过不处理
            if not id:
                continue

            # 拼接请求URL
            url = f'http://{BASE_HOST}/app1/headportrait/create/{id}/'
            # 输出带有序号的提示信息
            print(f"正在处理第 {count} 个ID，请求地址：{url}")

            # 使用已登录的session发送GET请求
            session.get(url)

            # 处理完一个，计数器+1
            count += 1
