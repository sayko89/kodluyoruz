"""site/index.html'i tools/template.html ve kıyı yolundan üretir.
Kullanım: python tools/build.py tools/coast.txt"""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
land = pathlib.Path(sys.argv[1]).read_text().strip()
html = (root / 'tools' / 'template.html').read_text().replace('__LAND__', land)
(root / 'site' / 'index.html').write_text(html)
print('site/index.html', len(html), 'bayt')
