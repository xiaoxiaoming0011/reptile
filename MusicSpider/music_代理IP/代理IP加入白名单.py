
import re
tata = {"code": 1010,"msg":"当前IP(175.9.143.206)不在白名单内，请先设置IP白名单或联系客户经理"}

ips = re.search(r'\((.+?)\)',tata['msg']).group(1)
print(ips)

