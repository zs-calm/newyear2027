# -*- coding: utf-8 -*-
"""给页面加上「默认只读」补丁：

1. 默认隐藏「定制这份祝福」按钮和整个定制面板 -> 收礼人打开链接只能看、不能改；
2. 本人需要改内容时，在链接后加 ?edit=1（或 #edit=1）即可恢复面板。

补丁可重复执行，已打过会直接跳过。
"""
import io
import sys

MARK = 'id="nyRo"'
SNIPPET = (
    '<style id="nyRo">#btnCustom,#sheet{display:none!important}</style>\n'
    '<script>(function(){var s=location.search+location.hash;'
    'if(/(?:[?&#])edit=1/.test(s)){var n=document.getElementById("nyRo");'
    'n&&n.parentNode&&n.parentNode.removeChild(n);}})();</script>\n'
)


def main(path):
    html = io.open(path, encoding='utf-8').read()
    if MARK in html:
        print('already patched, skip')
        return
    idx = html.rfind('</body>')
    if idx < 0:
        idx = html.rfind('</html>')
    if idx < 0:
        raise SystemExit('no </body> or </html> found')
    io.open(path, 'w', encoding='utf-8').write(html[:idx] + SNIPPET + html[idx:])
    print('patched at', idx)


if __name__ == '__main__':
    main(sys.argv[1])
