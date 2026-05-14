import requests
import re
import time
from concurrent.futures import ThreadPoolExecutor

def check_proxy(proxy):
    try:
        proxies = {'http': proxy, 'https': proxy}
        start_time = time.time()
        response = requests.get('http://example.com', proxies=proxies, timeout=5)
        end_time = time.time()
        if response.status_code == 200:
            return proxy, end_time - start_time
    except requests.exceptions.RequestException:
        pass
    return None, None

def main():
    proxies = [
        'http://203.110.84.242:8080',
        'http://203.110.84.242:8081',
        'http://203.110.84.242:8082',
        'http://203.110.84.242:8083',
        'http://203.110.84.242:8084',
        'http://203.110.84.242:8085',
        'http://203.110.84.242:8086',
        'http://203.110.84.242:8087',
        'http://203.110.84.242:8088',
        'http://203.110.84.242:8089'
    ]

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(check_proxy, proxies))

    for result in results:
        if result[0]:
            print(f'Proxy {result[0]} is working, response time {result[1]} seconds')
        else:
            print(f'Proxy does not work')

    working_proxies = [result[0] for result in results if result[0]]

    return working_proxies

def test_proxy_anonymity(proxy):
    try:
        proxies = {'http': proxy, 'https': proxy}
        response = requests.get('http://ip-api.com/json', proxies=proxies, timeout=5)
        data = response.json()
        if data['query'] != data['org']:
            return proxy
    except requests.exceptions.RequestException:
        pass
    return None

def test_proxy_speed(proxy):
    try:
        proxies = {'http': proxy, 'https': proxy}
        start_time = time.time()
        response = requests.get('http://example.com', proxies=proxies, timeout=5)
        end_time = time.time()
        return proxy, end_time - start_time
    except requests.exceptions.RequestException:
        pass
    return None, None

def main2():
    working_proxies = main()
    anonymous_proxies = []
    for proxy in working_proxies:
        anonymous_proxy = test_proxy_anonymity(proxy)
        if anonymous_proxy:
            anonymous_proxies.append(anonymous_proxy)
    for proxy in anonymous_proxies:
        speed = test_proxy_speed(proxy)
        if speed[0]:
            print(f'Proxy {proxy} is anonymous and working, response time {speed[1]} seconds')

main2()