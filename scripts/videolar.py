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



def kapak(vid):
    """Büyük kapak varsa onu, yoksa her videoda bulunan küçük kapağı verir."""
    buyuk = f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
    try:
        urllib.request.urlopen(urllib.request.Request(buyuk, method="HEAD"), timeout=15)
        return buyuk
    except OSError:
        return f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg"


def adres(vid):
    return f"https://www.youtube.com/watch?v={vid}"


if len(videolar) == 1:
    # Tek video varken üçte birlik hücre boş durur: kapak solda, başlık sağda.
    vid, baslik = videolar[0]
    b = html.escape(baslik)
    blok = (
        f'<table><tr>\n<td width="60%" valign="top"><a href="{adres(vid)}">'
        f'<img src="{kapak(vid)}" alt="{b}" width="100%"></a></td>\n'
        f'<td width="40%" valign="top">\n<sub>YENİ VİDEO</sub>\n'
        f'<h3><a href="{adres(vid)}">{b}</a></h3>\n'
        f'<a href="{adres(vid)}">videoyu izle →</a>\n</td>\n</tr></table>')
else:
    hucre = []
    for vid, baslik in videolar:
        b = html.escape(baslik)
        hucre.append(
            f'<td width="33%" valign="top"><a href="{adres(vid)}">'
            f'<img src="{kapak(vid)}" alt="{b}" width="100%"></a>'
            f'<br><sub>{b}</sub></td>')
    blok = "<table><tr>\n" + "\n".join(hucre) + "\n</tr></table>"

yol = "README.md"
metin = open(yol, encoding="utf-8").read()
yeni = re.sub(r"(<!-- VIDEOLAR:BASLA -->\n).*?(\n<!-- VIDEOLAR:BITIS -->)",
              lambda m: m.group(1) + blok + m.group(2), metin, flags=re.S)
open(yol, "w", encoding="utf-8").write(yeni)
print("güncellendi:", [v for v, _ in videolar])
