from DrissionPage import Chromium
browser=Chromium()
tab=browser.new_tab()
tab.get('http://www.baidu.com/')
tag_lis=tab.eles('x://*[@id="hotsearch-content-wrapper"]/li')
for li in tag_lis:
    tag_a_link=li.ele('x:./a').attr('href')
    tag_span_title=li.ele('x:./a/span[@class="title-content-title"]').text
    print(tag_a_link,tag_span_title)

