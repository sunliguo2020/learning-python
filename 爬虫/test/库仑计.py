"""
curl 'http://5ddq.com:8475/esp32/api/exec' \
  -H 'Accept: */*' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6' \
  -H 'Cache-Control: no-cache' \
  -H 'Connection: keep-alive' \
  -H 'Content-Type: application/x-www-form-urlencoded; charset=UTF-8' \
  -b 'PHPSESSID=nqtht5crchcejvrtlhs3e20mbk' \
  -H 'Origin: http://5ddq.com:8475' \
  -H 'Pragma: no-cache' \
  -H 'Referer: http://5ddq.com:8475/esp32/f1?cpuid=3005827969' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0' \
  -H 'X-Requested-With: XMLHttpRequest' \
  --data-raw 'cmd=AT%2BUPDATE' \
  --insecure
"""

import requests

url = 'http://5ddq.com:8475/esp32/api/exec'
headers = {
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'http://5ddq.com:8475',
    'Pragma': 'no-cache',
    'Referer': 'http://5ddq.com:8475/esp32/f1?cpuid=3005827969',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0',
    'X-Requested-With': 'XMLHttpRequest',
}
cookies = {
    #'PHPSESSID': 'nqtht5crchcejvrtlhs3e20mbk',
}
data = {
    'cmd': 'AT+RST',
}

response = requests.post(url, headers=headers, cookies=cookies, data=data, verify=False)

print('status_code:', response.status_code)
print(response.text)
