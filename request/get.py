import requests

url = 'http://shop-xo.hctestedu.com//'
res = requests.request('get', url)
print('响应结果', res.text)

requests.post()
