import pathlib
p = pathlib.Path("index.html")
html = p.read_text()
banner = '<div style="background:#FFD700;padding:16px;text-align:center;font-weight:bold;border-radius:12px;margin:12px;">عرض مميز - خلي عرضك يظهر اول - 10000 جنيه لمدة 7 ايام <a href="https://wa.me/249912345678?text=داير عرض مميز في سوقنا" style="background:#25D366;color:white;padding:10px 18px;border-radius:20px;text-decoration:none;margin-right:10px;">اطلب الان واتساب</a></div>'
if "عرض مميز" not in html:
    html = html.replace("<body>", "<body>" + banner, 1)
    p.write_text(html)
    print("تم اضافة بانر العرض المميز")
else:
    print("البانر موجود اصلا")
