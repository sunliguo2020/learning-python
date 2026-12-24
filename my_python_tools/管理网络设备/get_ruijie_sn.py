# -*- coding: utf-8 -*-
"""
@author: sunliguo
@contact: QQ376440229
@Created on: 2025/5/7 7:39
"""
import telnetlib

import paramiko
import time
from getpass import getpass


def get_ruijie_sn(ip, username, password, port=22):
    """
    获取单个锐捷交换机的序列号
    :param ip: 交换机IP地址
    :param username: SSH用户名
    :param password: SSH密码
    :param port: SSH端口，默认22
    :return: 序列号字符串
    """
    try:
        # 创建SSH客户端
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        # 连接设备
        ssh.connect(ip, port=port, username=username, password=password, timeout=10)

        # 获取交互式shell
        shell = ssh.invoke_shell()

        # 发送命令
        shell.send('show version\n')
        time.sleep(2)  # 等待命令执行

        # 读取输出
        output = ''
        while shell.recv_ready():
            output += shell.recv(4096).decode('utf-8', errors='ignore')

        # 关闭连接
        ssh.close()

        # 从输出中提取序列号
        for line in output.split('\n'):
            if 'Serial Number' in line or '序列号' in line or 'SN:' in line:
                sn = line.split(':')[-1].strip()
                return sn

        return "SN not found"

    except Exception as e:
        return f"Error: {str(e)}"


def get_ruijie_sn_telnet(ip, username, password, timeout=10):
    """
    通过Telnet获取单个锐捷交换机的序列号
    :param ip: 交换机IP地址
    :param username: Telnet用户名
    :param password: Telnet密码
    :param timeout: 超时时间，默认10秒
    :return: 序列号字符串
    """
    # enable_password和password相同
    enable_password = password

    try:
        # 创建Telnet连接
        tn = telnetlib.Telnet(ip, timeout=timeout)

        # 检测登录方式并处理
        login_prompt = tn.expect([b"Username:", b"Password:", b"login:"], timeout=5)

        # 情况1：需要用户名+密码
        if login_prompt[0] == 0 or login_prompt[0] == 2:  # Username: 或 login:
            if not username:
                tn.close()
                return "Error: Username required but not provided"
            tn.write(username.encode('ascii') + b"\n")
            tn.read_until(b"Password:", timeout=5)
            tn.write(password.encode('ascii') + b"\n")

        # 情况2：直接密码登录
        elif login_prompt[0] == 1:  # Password:
            tn.write(password.encode('ascii') + b"\n")

        # 等待登录完成
        time.sleep(1)

        # 检查是否需要enable密码
        enable_prompt = tn.expect([b">", b"#", b"Password:"], timeout=3)
        if enable_prompt[0] == 2:  # 需要enable密码
            if not enable_password:
                tn.close()
                return "Error: Enable password required but not provided"
            tn.write(b"enable\n")
            tn.read_until(b"Password:", timeout=5)
            tn.write(enable_password.encode('ascii') + b"\n")
            time.sleep(1)

        # 禁用分页显示
        tn.write(b"terminal length 0\n")
        time.sleep(1)

        # 发送命令
        tn.write(b"show version\n")
        time.sleep(2)  # 等待命令执行

        # 读取输出
        output = tn.read_very_eager().decode('utf-8', errors='ignore')
        # print(output)
        # print('output结束')

        # 退出连接
        tn.write(b"exit\n")
        tn.close()

        # 从输出中提取序列号
        for line in output.split('\r\n'):
            # print(f"line:{line}")
            if 'Serial Number' in line \
                    or '序列号' in line \
                    or 'SN:' in line \
                    or 'System serial number' in line:
                sn = line.split(':')[-1].strip()
                return sn

        return "SN not found"

    except Exception as e:
        return f"Error: {str(e)}"


def batch_get_sn(ip_list, username, password, port=22):
    """
    批量获取锐捷交换机序列号
    :param ip_list: IP地址列表
    :param username: SSH用户名
    :param password: SSH密码
    :param port: SSH端口，默认22
    :return: 包含IP和SN的字典
    """
    results = {}
    for ip in ip_list:
        print(f"Processing {ip}...")
        sn = get_ruijie_sn_telnet(ip, username, password, port)
        results[ip] = sn
        print(f"{ip}: {sn}")

    return results


if __name__ == '__main__':
    # 示例用法
    # username = input("Enter SSH username: ")
    # password = getpass("Enter SSH password: ")
    username = 'admin'
    password = 'ruijie@123'
    # 从文件读取IP列表，或直接定义
    ip_list = [
        '172.29.55.82',
        '172.29.55.61',
        '172.29.55.62',
        '172.29.55.63'

        # 添加更多IP...
    ]

    # 或者从文件读取
    with open('ip_list.txt') as f:
        ip_list = [line.strip() for line in f if line.strip()]

    results = batch_get_sn(ip_list, username, password)

    # 打印结果
    print("\nResults:")
    for ip, sn in results.items():
        print(f"{ip}: {sn}")

    # 可选：保存结果到文件
    with open('sn_results.csv', 'w') as f:
        f.write("IP,Serial Number\n")
        for ip, sn in results.items():
            f.write(f"{ip},{sn}\n")