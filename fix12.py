t=open('index.html',encoding='utf-8').read()
# 1. اجبر العرضين جنب بعض
t=t.replace('.grid2 {',' .grid2 { display:grid; grid-template-columns:1fr 1fr; gap:8px; } .grid2x {')
# 2. امسح كلمة اشتري هسي بالكود
t=t.replace("\u0627\u0634\u062a\u0631\u064a \u0647\u0633\u064a","")
# 3. اضيف سكربت يصلح زر النشر / العرض ويخليه يشتغل حتى لو القديم واقف
fix="<script>function addItem(e){if(e)e.preventDefault();let t=document.getElementById('fTitle');let p=document.getElementById('fPrice');if(!t||!p)return;let v=t.value||'عرض جديد';let items=JSON.parse(localStorage.getItem('souqna_livestock_v1')||'[]');items.push({id:Date.now(),cat:'الضأن',title:v,age:'',area:'',price:p.value||'0',note:''});localStorage.setItem('souqna_livestock_v1',JSON.stringify(items));alert('OK - تم نشر العرض');location.reload();}function viewAd(i){alert('عرض رقم '+i);}window.addItem=addItem;</script>"
if 'window.addItem' not in t:
    t=t.replace('</body>',fix+'</body>')
open('index.html','w',encoding='utf-8').write(t)
print('OK 12 DONE')
