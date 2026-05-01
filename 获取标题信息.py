from DrissionPage import Chromium
browser=Chromium()
tab=browser.latest_tab
#tab.get('http://baike.baidu.com')
#print('tab_html',tab.html)
tab.get('https://www.douban.com/')
print('tab_json',tab.json)
print('tab_title',tab.title)
print('tab_useragent',tab.user_agent)
print('tab_url',tab.url)