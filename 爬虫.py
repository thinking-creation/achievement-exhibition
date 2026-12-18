"""爬虫扒音频"""
import requests

url="https://m10.music.126.net/20261218203239/3a159c1edaa8d186bce3085a9b755d5b/yyaac/obj/wonDkMOGw6XDiTHCmMOi/3700898346/83bb/6c6e/7ef0/c0d931f6a3bf81e5d8c0afdd4edbb62f.m4a?vuutv=2cFnAuMfJVKvlK5be6WsiEOY93ph4/Z/EzGBsBEPSBC94/TfJCpsAULQ/8HO6LFJRb+AwSyuiFxWerJ7dFgqjyreiCxFkbfY3eqKaacaqAs="#引号粘贴网址
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"
    }#填入useragent后的值，伪装浏览器

response = requests.get(url,headers=headers)

print(response)#显示200表示请求成功
res = response.content
with open("Are you lost.mp3","wb") as f:
     f.write(res)