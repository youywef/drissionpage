from DrissionPage import Chromium
browser=Chromium()
tab=browser.latest_tab
tab.get('https://www.baidu.com/')
ele1=tab.ele('x://*[@id="chat-input-area"]')
print(ele1)
ele1.input('刘亦菲').click()
button=tab.ele('x://*[@id="chat-submit-button"]')
button.click()
tab2=browser.new_tab()
tab2.get('https://www.baidu.com/')
print(tab2.ele('x://*[@id="hotsearch-content-wrapper"]/li[2]/a').attr('href'))