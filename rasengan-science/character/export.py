import base64
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://localhost:8123/ex.html');pg.wait_for_function('window.OK',timeout=60000)
    open('new.glb','wb').write(base64.b64decode(pg.evaluate('go()')));print(pg.evaluate('info'))
    for n,d in pg.evaluate('pics'):open(f'pic_{n}.png','wb').write(base64.b64decode(d))
    b.close()
