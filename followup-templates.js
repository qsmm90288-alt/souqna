(function () {
  const TEMPLATES = [
    { id: "dup", label: "مكرر", text: (d) => `سلام عليكم، بخصوص إعلان (${d.title}) في سوقنا، لاحظنا تكرار الطلب/النقرة. هل تمت المعاينة أو الاتفاق؟` },
    { id: "big", label: "عادي/كبير", text: (d) => `سلام عليكم، بخصوص إعلان (${d.title}) بسعر ${d.price} في سوقنا، هل تمت البيعة؟ نرجو تأكيد العمولة 1% (${d.commission}).` },
    { id: "remind", label: "تذكير عمولة", text: (d) => `تحية طيبة، متابعة صفقة (${d.title}) في سوقنا. في حال إتمام البيع نأمل تحويل عمولة المنصة 1%.` }
  ];

  function normPhoneSD(p) {
    const d = String(p || "").replace(/[^0-9]/g, "");
    if (!d) return "";
    if (d.startsWith("249")) return d;
    if (d.startsWith("0")) return "249" + d.slice(1);
    return d;
  }

  function extractCardData(card, idx) {
    const rows = Array.isArray(window.adminLogsCache) ? window.adminLogsCache : [];
    const row = rows[idx] || {};
    const txt = card ? (card.innerText || "") : "";

    const title = row.adTitle || row.title || (txt.match(/🛒\s*([^\n]+)/)?.[1] || "الإعلان").trim();
    const phoneMatch = txt.match(/(?:\+?249|0)[19]\d{8}/);
    const phone = normPhoneSD(row.sellerPhone || row.phone || (phoneMatch ? phoneMatch[0] : ""));
    const priceMatch = txt.match(/السعر:\s*([0-9,]+)/);
    const price = row.price || (priceMatch ? priceMatch[1] : "غير محدد");
    const commMatch = txt.match(/عمولة\s*1%:\s*([0-9.,]+)/);
    const commission = row.commission || (commMatch ? commMatch[1] : "1%");

    const sel = card ? card.querySelector(".soqna-tpl-select, select") : null;
    const tplId = sel ? sel.value : "big";
    const tplObj = TEMPLATES.find(t => t.id === tplId) || TEMPLATES[0];
    const message = tplObj.text({ title, phone, price, commission });

    return { title, phone, message };
  }

  window.renderFollowupActionsHTML = function (item, idx) {
    const opts = TEMPLATES.map(t => `<option value="${t.id}">${t.label}</option>`).join("");
    return `
      <div class="soqna-followup-box" data-idx="${idx}">
        <select class="soqna-tpl-select">${opts}</select>
        <button type="button" class="soqna-btn-copy" data-soqna-copy="1">نسخ</button>
        <button type="button" class="soqna-btn-wa" data-soqna-wa="1">واتساب</button>
      </div>
    `;
  };

  window.bindFollowupEvents = function () {};

  window.soqnaHookAdminLogs = function () {
    const box = document.getElementById("logsList");
    if (!box) return;
    const cards = Array.from(box.children).filter(el => el.classList && el.classList.contains("log-item"));
    cards.forEach((card, idx) => {
      if (!card.querySelector(".soqna-followup-box")) {
        card.insertAdjacentHTML("beforeend", window.renderFollowupActionsHTML({}, idx));
      }
    });
  };

  async function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    const ok = document.execCommand("copy");
    ta.remove();
    return ok;
  }

  if (!window.__soqnaFollowupBound) {
    window.__soqnaFollowupBound = true;
    document.addEventListener("click", async function (e) {
      const copyBtn = e.target.closest(".soqna-btn-copy, [data-soqna-copy]");
      const waBtn = e.target.closest(".soqna-btn-wa, [data-soqna-wa]");
      if (!copyBtn && !waBtn) return;

      e.preventDefault();
      e.stopPropagation();

      const btn = copyBtn || waBtn;
      const boxWrap = btn.closest(".soqna-followup-box");
      const card = btn.closest(".log-item");
      const idx = Number(boxWrap?.dataset?.idx || 0);
      const data = extractCardData(card, idx);

      if (copyBtn) {
        try {
          await copyText(data.message);
          const prev = copyBtn.textContent;
          copyBtn.textContent = "تم ✓";
          setTimeout(() => { copyBtn.textContent = prev || "نسخ"; }, 1600);
        } catch (_) {
          alert("تعذر النسخ تلقائياً");
        }
        return;
      }

      if (waBtn) {
        const targetPhone = data.phone || "249914212487";
        const url = `https://api.whatsapp.com/send?phone=${targetPhone}&text=${encodeURIComponent(data.message)}`;
        window.open(url, "_blank", "noopener,noreferrer");
      }
    }, true);
  }

  if (typeof window.soqnaHookAdminLogs === "function") {
    window.soqnaHookAdminLogs();
  }
})();
