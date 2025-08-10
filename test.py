        
#!/usr/bin/env python
# -*- coding:utf-8 -*-
#-导入库
from DrissionPage import Chromium, ChromiumOptions

# 创建配置对象
co = ChromiumOptions()
co.set_argument('--auto-open-devtools-for-tabs')



# 创建浏览器对象
browser = Chromium(co)
tab = browser.latest_tab





#访问网页..
tab.get("https://wxhzhwxhzh.github.io/iframe-demo/")

aa=tab.ele('x://iframe[@id="childFrame"]').ele('x://button[@id="clearTable"]')
print(tab.title)
    