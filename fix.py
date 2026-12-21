t=open('index.html',encoding='utf-8').read()
if 'imgInput' not in t:
    t=t.replace('</body>','<input type="file" id="imgInput" accept="image/*" style="display:none"></body>')
if 'fixSouqna' not in t:
    t=t.replace('</body>','<script>function fixSouqna(){document.body.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;if(b.innerText.length>2){document.getElementById("imgInput").click();}})}fixSouqna();</script></body>')
open('index.html','w',encoding='utf-8').write(t)
print('OK DONE')
