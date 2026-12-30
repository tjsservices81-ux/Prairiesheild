// New Year mode: a greeting in the top bar of every page and a short burst of
// gold confetti behind the home hero. The Worker adds it while the dates below
// are current, so it appears and disappears without touching any page.
// To reuse it next year, change the two dates.
export const NEW_YEAR = { from: '2026-12-30', until: '2027-01-05' }; // midnight Chicago; "until" is the first day without it

const STYLE = `<style id="new-year">
.ny-greeting{font-weight:700;white-space:nowrap}
.ny-greeting::before,.ny-greeting::after{content:"\\2726";color:var(--gold-soft);margin:0 .45em}
.ny-greeting::after{margin-right:.9em}
@media (max-width:899px){.ny-greeting{display:block;margin-bottom:.15rem}.ny-greeting::after{margin-right:.45em}}
.hero>.ny-confetti{position:absolute;inset:0;overflow:hidden;pointer-events:none}
.ny-confetti i{position:absolute;top:-24px;width:8px;height:14px;border-radius:2px;background:var(--gold);opacity:0;animation:ny-fall 7s linear 2 both}
.ny-confetti i:nth-child(3n){background:var(--gold-soft);width:7px;height:7px;border-radius:50%}
.ny-confetti i:nth-child(4n){background:#fff;width:5px;height:12px}
.ny-confetti i:nth-child(5n){background:#6FB3D2}
@keyframes ny-fall{0%{transform:translate3d(0,0,0) rotate(0);opacity:0}8%{opacity:.85}70%{opacity:.7}100%{transform:translate3d(40px,820px,0) rotate(680deg);opacity:0}}
@media (prefers-reduced-motion:reduce){.ny-confetti{display:none}}
@media print{.ny-confetti,.ny-greeting{display:none}}
</style>`;

const GREETING = '<span class="ny-greeting">Happy New Year from Prairie Shield</span>';

// 32 pieces spread across the hero, each with its own start and speed.
const CONFETTI = `<div class="ny-confetti" aria-hidden="true">${Array.from({ length: 32 }, (_, i) =>
  `<i style="left:${(i * 37 + 3) % 100}%;animation-delay:${((i * 13) % 40) / 10}s;animation-duration:${6 + (i % 5) * 0.7}s"></i>`).join('')}</div>`;

export function addNewYear(rewriter) {
  const html = { html: true };
  return rewriter
    .on('head', { element(el) { el.append(STYLE, html); } })
    .on('.announcement-bar', { element(el) { el.prepend(GREETING, html); } })
    .on('.hero--home', { element(el) { el.prepend(CONFETTI, html); } });
}
