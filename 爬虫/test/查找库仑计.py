# -*- coding: utf-8 -*-
"""
扫描 5ddq.com 上 esp32 库仑计的 cpuid。
如果没有公开的设备列表，就只能通过穷举/探测来发现有效 cpuid。

curl 'http://5ddq.com:8475/esp32/api/data?cpuid=3005827969' \
  -H 'Accept: application/json, text/javascript, */*; q=0.01' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6' \
  -H 'Cache-Control: no-cache' \
  -H 'Connection: keep-alive' \
  -b 'PHPSESSID=nqtht5crchcejvrtlhs3e20mbk' \
  -H 'Pragma: no-cache' \
  -H 'Referer: http://5ddq.com:8475/esp32/f1?cpuid=3017463557' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0' \
  -H 'X-Requested-With: XMLHttpRequest' \
  --insecure
"""

import time
import requests

BASE_URL = 'http://5ddq.com:8475/esp32/api/data'
HEADERS = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Pragma': 'no-cache',
    # 'Referer': 'http://5ddq.com:8475/esp32/f1?cpuid=3017463557',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0',
    'X-Requested-With': 'XMLHttpRequest',
}
COOKIES = {
    # 'PHPSESSID': 'nqtht5crchcejvrtlhs3e20mbk',
}


def fetch_page(cpuid):
    params = {'cpuid': str(cpuid)}
    try:
        resp = requests.get(
            BASE_URL,
            params=params,
            headers=HEADERS,
            cookies=COOKIES,
            timeout=10,
            verify=False,
        )
        return resp
    except requests.RequestException as exc:
        print(f'请求失败: cpuid={cpuid} 异常={exc}')
        return None


def is_valid_response(resp, good_length=None):
    if resp is None:
        return False
    if resp.status_code != 200:
        return False

    text = resp.text
    if '库仑计' in text or 'ESP32' in text or 'cpuid' in text.lower():
        return True

    # 如果页面结构相似，可依据长度判断
    if good_length is not None and abs(len(text) - good_length) < 200:
        return True

    return False


def scan_cpuid_range(start, end, step=1, delay=0.2, good_length=None):
    valid = []
    for cpuid in range(start, end + 1, step):
        resp = fetch_page(cpuid)
        if is_valid_response(resp, good_length=good_length):
            print(f'发现有效 cpuid: {cpuid}  status={resp.status_code} len={len(resp.text)}')
            valid.append(cpuid)
        else:
            print(f'无效 cpuid: {cpuid}  status={resp.status_code if resp else "ERR"}')
        time.sleep(delay)
    return valid


def main():
    # 先验证已知 cpuid 的页面特征
    known_cpuid = 3017463557
    known_resp = fetch_page(known_cpuid)
    if known_resp is None:
        print('无法访问目标服务器，请检查网络或目标是否可达。')
        return
    print(f'已知 cpuid={known_cpuid} status={known_resp.status_code} len={len(known_resp.text)},text={known_resp.text}...')
    known_len = len(known_resp.text)
    print(f'已知 cpuid={known_cpuid} 页面长度={known_len} status={known_resp.status_code}')

    # 在已知 cpuid 附近进行扫描
    # 这里以 3005820000-3005830000 为示例范围，实际可根据业务缩小范围
    valid_cpuid = scan_cpuid_range(3005820000, 3005830001, step=1, delay=0.1, good_length=known_len)
    print('扫描完成，发现有效 cpuid:', valid_cpuid)


if __name__ == '__main__':
    main()
