import re
import urllib,urllib.request

s="https://support.rediff.com/"
u=urllib.request.urlopen(s)
data=str(u.read())
m = re.findall(r"[a-z]*@rediff\.co\.in", data)
print(m)