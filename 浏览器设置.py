from DrissionPage import Chromium,ChromiumOptions
co=ChromiumOptions()#创建配置对象（默认为ini，文件中读取配置）
co=ChromiumOptions().set_browser_path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
#配置要连接的浏览器路径，也可改成edge
#co.headless()#无头模式,什么都不显示，看不到浏览器界面
#co.set_argument('--start-maximized')#设置启动时后最大化，快
co.set_argument('--window-size','800,600')#设置窗口大小
co.no_imgs(True).mute(True)#设置不加载图片，静音,无痕模式
#co.incognito()#使用来宾模式打开浏览器,变黑了
#co.set_local_port(9211)#启用本地窗口
#co.set_argument('--no-sandbox')#linux环境下设置无沙盒模式
browser=Chromium(addr_or_opts=co)#以该配置创建页面对象
tab=browser.latest_tab#访问页面
tab.get('http://baike.baidu.com')
#browser.quit()