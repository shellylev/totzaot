"""Build index.html for GitHub Pages from the app's source page.

Usage:  python tools/build.py <source index.html>
"""
import re
import sys
from pathlib import Path

HEAD = '''<meta name="theme-color" content="#a9dcff">
<meta name="robots" content="noindex">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="תוצאות">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" type="image/png" href="icons/icon-180.png">
<link rel="manifest" href="manifest.webmanifest">
'''
SW = '''<script>
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
</script>
</body>'''

s = Path(sys.argv[1]).read_text(encoding='utf-8')
s = re.sub(r'<meta name="claude:search"[^>]*>\n', '', s)
assert s.count('<link rel="stylesheet"') == 1 and s.count('</body>') == 1
s = s.replace('<link rel="stylesheet"', HEAD + '<link rel="stylesheet"').replace('</body>', SW)
(Path(__file__).parent.parent / 'index.html').write_text(s, encoding='utf-8', newline='\n')
