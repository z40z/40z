# Custom Headers
# 默认请求头，模拟浏览器请求，降低被拦截概率
HEADERS = {
     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
     'Accept': 'application/json, text/plain, */*',
     'Content-Type': 'application/json',
     'Connection': 'keep-alive'
 }
# Custom Cookies
# 默认Cookie，无认证场景下可留空
COOKIES = {}
# 默认请求超时时间（秒）
TIMEOUT = 10
# 默认代理配置，无代理时为None
#PROXY= None

#TIMEOUT
#OUTPUT_FILE
#USERAGENT
#WORDLIST
#PROXY


