from DrissionPage import Chromium
browser=Chromium()
tab=Chromium().latest_tab
tab.get('http://DrissionPage.cn')
#ele=tab.ele('text=文档').click()
ele=tab.ele('text=文档').next().click()#文档后面对一个元素对应的html
