import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, email.utils
TOPICS = {
 "CBSE": "CBSE board exam OR circular",
 "NEP & Policy": "NEP 2020 OR Ministry of Education India",
 "Exams & Admissions": "NEET OR JEE OR CUET OR admissions India",
 "School Labs & STEM": "school lab OR ATL OR STEM India education",
}
items, seen = [], set()
for cat, q in TOPICS.items():
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:7d", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
    try:
        root = ET.fromstring(urllib.request.urlopen(url, timeout=30).read())
    except Exception as e:
        print("skip", cat, e); continue
    for it in root.iter("item"):
        t = it.findtext("title", "").strip()
        if t in seen: continue
        seen.add(t)
        try: d = email.utils.parsedate_to_datetime(it.findtext("pubDate")).isoformat()
        except Exception: d = ""
        items.append({"cat": cat, "title": t, "link": it.findtext("link", ""), "date": d})
        if sum(1 for i in items if i["cat"] == cat) >= 8: break
items.sort(key=lambda x: x["date"], reverse=True)
json.dump({"updated": datetime.datetime.utcnow().isoformat() + "Z", "items": items}, open("news.json", "w"), ensure_ascii=False, indent=1)
print(len(items), "items")
