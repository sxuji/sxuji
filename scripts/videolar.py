"""README'deki 'son videolar' bölümünü YouTube RSS'inden günceller."""
import html, re, sys, urllib.request, xml.etree.ElementTree as ET

KANAL = "UCFq5UVG195BiArb8hxXXMXw"
RSS = f"https://www.youtube.com/feeds/videos.xml?channel_id={KANAL}"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
ADET = 3

req = urllib.request.Request(RSS, headers={"User-Agent": "Mozilla/5.0"})
kok = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
videolar = []
for e in kok.findall("a:entry", NS)[:ADET]:
    vid = e.find("yt:videoId", NS).text
    baslik = e.find("a:title", NS).text or ""
    videolar.append((vid, baslik))
if not videolar:
    print("video bulunamadı, README değişmedi"); sys.exit(0)

hucre = []
for vid, baslik in videolar:
    b = html.escape(baslik)
    hucre.append(
        f'<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v={vid}">'
        f'<img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="{b}" width="100%"></a>'
        f'<br><sub>{b}</sub></td>')
blok = "<table><tr>\n" + "\n".join(hucre) + "\n</tr></table>"

yol = "README.md"
metin = open(yol, encoding="utf-8").read()
yeni = re.sub(r"(<!-- VIDEOLAR:BASLA -->\n).*?(\n<!-- VIDEOLAR:BITIS -->)",
              lambda m: m.group(1) + blok + m.group(2), metin, flags=re.S)
open(yol, "w", encoding="utf-8").write(yeni)
print("güncellendi:", [v for v, _ in videolar])
