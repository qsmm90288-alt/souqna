from pathlib import Path

html = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>سوقنا للمواشي</title>
  <style>
    * { box-sizing: border-box; font-family: Tahoma, Arial, sans-serif; }
    body { margin: 0; background: #f4f7f5; color: #1b241e; padding: 14px; }
    .box { max-width: 720px; margin: 0 auto 14px; background: #fff; border-radius: 12px; padding: 14px; box-shadow: 0 2px 8px rgba(0,0,0,.06); }
    .top { background: #14532d; color: #fff; }
    .top h1 { margin: 0 0 6px; font-size: 1.35rem; }
    .top a { color: #fde68a; text-decoration: none; font-weight: bold; }
    .row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; align-items: center; }
    button, input, select { padding: 9px 12px; border-radius: 8px; border: 1px solid #cbd5e1; font-size: .95rem; }
    button, a.btn { background: #15803d; color: #fff; border: none; cursor: pointer; font-weight: bold; text-decoration: none; display: inline-block; padding: 9px 12px; border-radius: 8px; }
    a.wa-seller { background: #0f766e; }
    button.sec { background: #e2e8f0; color: #0f172a; }
    button.active { outline: 2px solid #0f172a; }
    .card { border: 1px solid #e2e8f0; border-radius: 10px; padding: 12px; margin-top: 10px; background: #fcfdfb; }
    .card-img { width: 100%; max-height: 240px; object-fit: cover; border-radius: 8px; margin-bottom: 8px; background: #eef2ef; }
    .tag { display: inline-block; background: #dcfce7; color: #166534; padding: 2px 8px; border-radius: 6px; font-size: .82rem; font-weight: bold; }
    .price { font-weight: bold; color: #14532d; margin: 6px 0; }
    .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    @media (max-width: 520px) { .grid2 { grid-template-columns: 1fr; } }
  </style>
</head>
<body>
  <div class="box top">
    <h1>سوقنا للمواشي</h1>
    <div>بيع وشراء المواشي فقط (الضأن • الماعز • الأبقار • الإبل)</div>
    <div style="margin-top:8px;">
      الإدارة: <a href="tel:0914212487">0914212487</a> |
      <a href="https://wa.me/249914212487" target="_blank">واتساب الإدارة</a>
    </div>
    <div class="row">
      <button class="sec" onclick="toggleCart()">قائمة الطلب (<span id="cartCount">0</span>)</button>
    </div>
  </div>

  <div class="box">
    <input id="searchInput" type="text" placeholder="ابحث عن ضأن، ماعز، بقرة، إبل أو منطقة..." style="width:100%;" oninput="render()" />
    <div class="row" id="cats">
      <button class="active" onclick="setCat('الكل', this)">الكل</button>
      <button class="sec" onclick="setCat('الضأن', this)">الضأن</button>
      <button class="sec" onclick="setCat('الماعز', this)">الماعز</button>
      <button class="sec" onclick="setCat('الأبقار', this)">الأبقار</button>
      <button class="sec" onclick="setCat('الإبل', this)">الإبل</button>
    </div>
  </div>

  <div class="box" id="cartBox" style="display:none;">
    <h3 style="margin-top:0;">قائمة الطلب</h3>
    <div id="cartItems"></div>
    <div class="row">
      <button onclick="sendWhatsApp()">إرسال الطلب عبر واتساب الإدارة</button>
      <button class="sec" onclick="clearCart()">تفريغ القائمة</button>
    </div>
  </div>

  <div class="box">
    <h3 style="margin-top:0;">عروض المواشي (<span id="listCount">0</span>)</h3>
    <div id="list"></div>
  </div>

  <div class="box">
    <h3 style="margin-top:0;">إضافة عرض مواشي جديد</h3>
    <form onsubmit="addItem(event)">
      <div class="grid2">
        <select id="fCat" required>
          <option value="الضأن">الضأن</option>
          <option value="الماعز">الماعز</option>
          <option value="الأبقار">الأبقار</option>
          <option value="الإبل">الإبل</option>
        </select>
        <input id="fTitle" type="text" placeholder="عنوان العرض" required />
        <input id="fAge" type="text" placeholder="العمر (مثال: سنة / جذع)" />
        <input id="fArea" type="text" placeholder="المنطقة / السوق" />
        <input id="fPrice" type="text" placeholder="السعر" required />
        <input id="fPhone" type="text" placeholder="واتساب البائع (مثال: 0912345678)" />
        <input id="fNote" type="text" placeholder="ملاحظات إضافية" />
        <input id="fImgFile" type="file" accept="image/*" onchange="handleFile(this)" />
      </div>
      <div class="row">
        <button type="submit">نشر العرض</button>
      </div>
    </form>
  </div>

  <script>
    const KEY = "souqna_livestock_final_v1";
    const CART_KEY = "souqna_livestock_final_cart_v1";
    let pendingImg = "";
    const defaults = [
      { id: 1, cat: "الضأن", title: "ضأن محلي

cd ~/souqna && python3 build.py && rm -f build.py && git add index.html && git commit -m "Livestock only app with seller WhatsApp and image" && git push origin main

cd ~/souqna && pwd

cat << 'EOF' > index.html
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>سوقنا للمواشي</title>
  <style>
    *{box-sizing:border-box;font-family:Tahoma,Arial,sans-serif}
    body{margin:0;background:#f4f7f5;color:#1b241e;padding:14px}
    .box{max-width:720px;margin:0 auto 14px;background:#fff;border-radius:12px;padding:14px;box-shadow:0 2px 8px rgba(0,0,0,.06)}
    .top{background:#14532d;color:#fff}
    .top h1{margin:0 0 6px;font-size:1.35rem}
    .top a{color:#fde68a;text-decoration:none;font-weight:bold}
    .row{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}
    button,input,select{padding:9px 12px;border-radius:8px;border:1px solid #cbd5e1;font-size:.95rem}
    button,a.btn{background:#15803d;color:#fff;border:none;cursor:pointer;font-weight:bold;text-decoration:none;display:inline-block;padding:9px 12px;border-radius:8px}
    a.wa-seller{background:#0f766e}
    button.sec{background:#e2e8f0;color:#0f172a}
    button.active{outline:2px solid #0f172a}
    .card{border:1px solid #e2e8f0;border-radius:10px;padding:12px;margin-top:10px;background:#fcfdfb}
    .card-img{width:100%;max-height:240px;object-fit:cover;border-radius:8px;margin-bottom:8px;background:#eef2ef}
    .tag{display:inline-block;background:#dcfce7;color:#166534;padding:2px 8px;border-radius:6px;font-size:.82rem;font-weight:bold}
    .price{font-weight:bold;color:#14532d;margin:6px 0}
    .grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
    @media(max-width:520px){.grid2{grid-template-columns:1fr}}
  </style>
</head>
<body>
  <div class="box top">
    <h1>سوقنا للمواشي</h1>
    <div>بيع وشراء المواشي فقط (الضأن • الماعز • الأبقار • الإبل)</div>
    <div style="margin-top:8px;">
      الإدارة: <a href="tel:0914212487">0914212487</a> |
      <a href="https://wa.me/249914212487" target="_blank">واتساب الإدارة</a>
    </div>
    <div class="row"><button class="sec" onclick="toggleCart()">قائمة الطلب (<span id="cartCount">0</span>)</button></div>
  </div>
  <div class="box">
    <input id="searchInput" type="text" placeholder="ابحث عن ضأن، ماعز، بقرة، إبل أو منطقة..." style="width:100%;" oninput="render()" />
    <div class="row" id="cats">
      <button class="active" onclick="setCat('الكل',this)">الكل</button>
      <button class="sec" onclick="setCat('الضأن',this)">الضأن</button>
      <button class="sec" onclick="setCat('الماعز',this)">الماعز</button>
      <button class="sec" onclick="setCat('الأبقار',this)">الأبقار</button>
      <button class="sec" onclick="setCat('الإبل',this)">الإبل</button>
    </div>
  </div>
  <div class="box" id="cartBox" style="display:none;">
    <h3 style="margin-top:0;">قائمة الطلب</h3>
    <div id="cartItems"></div>
    <div class="row">
      <button onclick="sendWhatsApp()">إرسال الطلب عبر واتساب الإدارة</button>
      <button class="sec" onclick="clearCart()">تفريغ القائمة</button>
    </div>
  </div>
  <div class="box"><h3 style="margin-top:0;">عروض المواشي (<span id="listCount">0</span>)</h3><div id="list"></div></div>
  <div class="box">
    <h3 style="margin-top:0;">إضافة عرض مواشي جديد</h3>
    <form onsubmit="addItem(event)">
      <div class="grid2">
        <select id="fCat" required>
          <option value="الضأن">الضأن</option>
          <option value="الماعز">الماعز</option>
          <option value="الأبقار">الأبقار</option>
          <option value="الإبل">الإبل</option>
        </select>
        <input id="fTitle" type="text" placeholder="عنوان العرض" required />
        <input id="fAge" type="text" placeholder="العمر" />
        <input id="fArea" type="text" placeholder="المنطقة / السوق" />
        <input id="fPrice" type="text" placeholder="السعر" required />
        <input id="fPhone" type="text" placeholder="واتساب البائع (مثال: 0912345678)" />
        <input id="fNote" type="text" placeholder="ملاحظات إضافية" />
        <input id="fImgFile" type="file" accept="image/*" onchange="handleFile(this)" />
      </div>
      <div class="row"><button type="submit">نشر العرض</button></div>
    </form>
  </div>
