
import requests

url = 'http://wsaudio2bssdlbig.kugou.com/202406201500/f8a9ac36bfb39fbad709cbecaa017632/bss/extname/wsaudio/130662757afb11f44c0f9bcc59ce5251.mp3'
response = requests.get(url)
with open('../网易云music.mp3', 'wb')as f:
    f.write(response.content)