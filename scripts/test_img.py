import requests
r = requests.get('https://m.media-amazon.com/images/I/811PUKc-XKL.jpg', timeout=15)
print(f'Status: {r.status_code}, Size: {len(r.content)} bytes, Type: {r.headers.get("content-type", "")}')
