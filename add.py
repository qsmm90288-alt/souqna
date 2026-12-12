import pathlib
p = pathlib.Path("index.html")
html = p.read_text()
btn = '<a href="https://wa.me/249912345678?text=سلام، داير استفسر عن عرض في سوقنا" style="position:fixed;bottom:20px;left:20px;background:#25D366;color:white;padding:14px 20px;border-radius:50px;font-weight:bold;z-index:9999;text-decoration:none;">تواصل واتساب</a>'
if "wa.me" not in html:
    html = html.replace("</body>", btn + "</body>")
    p.write_text(html)
    print("تم اضافة زر الواتساب")
else:
    print("الزر موجود اصلا")
