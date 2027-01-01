const SOQNA_TPL_KEY = "soqna_followup_templates_v1";
const SOQNA_TPL_DEFAULT = {
  normal: "السلام عليكم، معاكم من سوقنا. هل تمت بيعة ({title})؟ العمولة 1% = {commission} جنيه.",
  duplicate: "السلام عليكم، لاحظنا نقرتين متقاربتين على ({title})، هل هو نفس المشتري؟",
  small: "السلام عليكم من سوقنا، هل تمت بيعة ({title})؟"
};
const getFollowupTemplates = () => ({ ...SOQNA_TPL_DEFAULT, ...(JSON.parse(localStorage.getItem(SOQNA_TPL_KEY) || "{}")) });
const formatWaPhone = (p = "") => String(p).replace(/[^\d]/g, "");
const detectTemplateKey = (item) => (item.isDuplicate || Number(item.dupCount || 0) > 1) ? "duplicate" : (Number(item.price || 0) < 50000 ? "small" : "normal");
function renderFollowupText(item, key) {
  const tpl = getFollowupTemplates()[key || detectTemplateKey(item)] || SOQNA_TPL_DEFAULT.normal;
  const comm = item.commission ?? (Number(item.price || 0) * 0.01);
  return tpl.replaceAll("{title}", item.title || "الإعلان").replaceAll("{price}", Number(item.price || 0).toLocaleString("en-US")).replaceAll("{commission}", Number(comm).toLocaleString("en-US")).replaceAll("{phone}", item.sellerPhone || "");
}
function renderFollowupActionsHTML(item, i) {
  const k = detectTemplateKey(item);
  return `<div class="soqna-followup-box" data-followup-index="${i}"><select class="soqna-tpl-select"><option value="duplicate" ${k==="duplicate"?"selected":""}>مكرر</option><option value="normal" ${k==="normal"?"selected":""}>عادي/كبير</option><option value="small" ${k==="small"?"selected":""}>صغير</option></select><button type="button" class="soqna-btn-wa" data-action="wa">واتساب</button><button type="button" class="soqna-btn-copy" data-action="copy">نسخ</button></div>`;
}
function bindFollowupEvents(container, items, onStatusChange) {
  if (!container || container.dataset.followupBound === "1") return;
  container.dataset.followupBound = "1";
  container.addEventListener("click", async (e) => {
    const btn = e.target.closest("button[data-action]");
    if (!btn) return;
    const box = btn.closest(".soqna-followup-box");
    const item = items[Number(box?.dataset.followupIndex)];
    if (!item) return;
    const msg = renderFollowupText(item, box.querySelector(".soqna-tpl-select")?.value);
    if (btn.dataset.action === "copy") { await navigator.clipboard.writeText(msg); btn.textContent = "تم ✓"; setTimeout(() => btn.textContent = "نسخ", 1200); }
    if (btn.dataset.action === "wa") { window.open(`https://wa.me/${formatWaPhone(item.sellerPhone)}?text=${encodeURIComponent(msg)}`, "_blank"); onStatusChange?.(item, "تم التواصل"); }
  });
}
