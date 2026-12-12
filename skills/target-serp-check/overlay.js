// Target.com search page overlay. Paste into a browser JavaScript tool (e.g. Claude in Chrome javascript_tool)
// on https://www.target.com/s?searchTerm=<keyword>, run as an async function body.
// Set config first:  window.__tsx = {mode: 'page1' | 'organic', n: 12, ours: ['<TCIN>', ...], watch: ['<TCIN>', ...], zoom: 0.62}
// It numbers tiles, tags AD / BANNER AD / MODULE, outlines ours red and watch orange, adds a label bar,
// and returns one compact line per tile. window.__tsxSummary holds one JSON line for the week-over-week log.
// Read-only: it edits only the page in your own tab for the screenshot. Target changes its markup; if no tiles
// are found, inspect a product tile and update LINK below.
const C = window.__tsx || {}, MODE = C.mode || 'page1', N = C.n || 12, ZOOM = C.zoom || 0.62;
const OURS = C.ours || [], WATCH = C.watch || [], KW = new URL(location.href).searchParams.get('searchTerm');
const LINK = '[data-test="product-listing-gallery-desktop-image-link"]';
for (let y = 0; y < 9000; y += 900) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 350)); } // lazy-load tiles
window.scrollTo(0, 0);
document.querySelectorAll('.tsx-ovl').forEach(e => e.remove());
let first = document.querySelector(LINK);
if (!first) return 'No product tiles found: selector changed or the page did not load.';
while (first.parentElement.querySelectorAll(LINK).length < 2) first = first.parentElement;
const grid = first.parentElement, kids = [...grid.children];
const store = (document.querySelector('[data-test="@web/StoreName"], [aria-label*="store" i]')?.innerText || '').trim().slice(0, 40);
const zip = (document.body.textContent.match(/Ship to\s*(\d{5})/) || [])[1] || '';
let org = 0, sp = 0, pos = 0; const rows = [];
kids.forEach(c => {
  c.style.display = ''; c.style.outline = ''; c.style.position = 'relative';
  const a = c.querySelector(LINK), t = c.innerText;
  const kind = c.querySelector('[data-module-type="ListingPageDisplayAd"]') ? 'banner' : !a ? 'module'
    : /deals in|related to your search/i.test(t.slice(0, 60)) ? 'module' : /sponsored/i.test(c.textContent) ? 'sponsored' : 'organic';
  if (kind === 'module' || kind === 'banner') {
    if (MODE === 'organic' || pos >= N) { c.style.display = 'none'; return; }
    const tag = document.createElement('div'); tag.className = 'tsx-ovl';
    tag.textContent = kind === 'banner' ? 'BANNER AD' : 'MODULE: ' + t.split('\n')[0].slice(0, 40);
    tag.style.cssText = 'position:absolute;top:4px;left:4px;z-index:60;font:bold 14px Arial;color:#fff;background:#666;padding:2px 8px;border-radius:5px';
    c.appendChild(tag); rows.push({ kind, text: t.split('\n')[0].slice(0, 60) }); return;
  }
  const tcin = (a.href.match(/A-(\d+)/) || [])[1]; pos++;
  const r = { kind, page_pos: pos, organic: kind === 'organic' ? ++org : null, ad_slot: kind === 'sponsored' ? ++sp : null, tcin,
    title: a.getAttribute('aria-label') || '', price: (t.match(/\$[\d.]+(\s*-\s*\$[\d.]+)?/) || [])[0] || '',
    unit: (t.match(/\(\$[\d.]+\/[a-z ]+\)/) || [])[0] || '', bought: (t.match(/[\d.]+k?\+ bought in last month/i) || [])[0] || '',
    badge: [...new Set(t.match(/Bestseller|Highly rated|New at|Top rated|Sale/g) || [])].join(', '),
    deal: (t.match(/(Buy \d[^\n]*|Save \d+%[^\n]*|\d+% off[^\n]*|reg \$[\d.]+)/) || [])[0] || '',
    rating: (t.match(/([\d.]+) out of 5 stars/) || [])[1] || '', reviews: (t.match(/\(([\d,]+)\)/) || [])[1] || '' };
  rows.push(r);
  const isO = OURS.includes(tcin), isW = WATCH.includes(tcin);
  if (MODE === 'organic' && (kind === 'sponsored' || (r.organic > N && !isO))) { c.style.display = 'none'; return; }
  if (MODE === 'page1' && pos > N && !isO) { c.style.display = 'none'; return; }
  if (isO || isW) c.style.outline = `5px solid ${isO ? '#d00000' : '#ff8c00'}`;
  const tag = document.createElement('div'); tag.className = 'tsx-ovl';
  tag.textContent = (MODE === 'organic' ? `#${r.organic}` : `#${pos}`) + (kind === 'sponsored' ? ' AD' : '') + (isO ? ' OURS' : isW ? ' WATCH' : '');
  tag.style.cssText = `position:absolute;top:4px;left:4px;z-index:60;font:bold 18px Arial;color:#fff;padding:3px 9px;border-radius:6px;background:${isO ? '#d00000' : isW ? '#ff8c00' : kind === 'sponsored' ? '#cc0000' : '#333'}`;
  c.appendChild(tag);
});
// Declutter so two rows fit one screenshot: hide sticky bars, cart buttons, fulfillment lines; zoom out.
[...document.querySelectorAll('body *')].forEach(e => { const st = getComputedStyle(e).position; if (st === 'fixed' || st === 'sticky') e.style.setProperty('display', 'none', 'important'); });
grid.querySelectorAll('button').forEach(b => { if (/add to cart|choose options|check stores/i.test(b.innerText)) (b.closest('div') || b).style.display = 'none'; });
document.body.style.zoom = String(ZOOM);
const date = new Date().toISOString().slice(0, 10);
const lab = document.createElement('div'); lab.className = 'tsx-ovl'; lab.id = 'tsx-lab';
lab.style.cssText = 'font:bold 17px Arial;padding:8px 12px;background:#fff3cd;border:1px solid #e0c060;margin:6px 0';
lab.textContent = (MODE === 'organic' ? `Top ${N} ORGANIC (ads, banners, modules hidden)` : `Page 1, first ${N} tiles in page order (AD = sponsored)`)
  + ` - "${KW}" - target.com, ship to ${zip}${store ? ', ' + store : ''}, ${date}. Red = ours${WATCH.length ? ', orange = watch' : ''}.`;
grid.parentNode.insertBefore(lab, grid);
lab.scrollIntoView();
// window.__tsxShot(i): scrolls to screenshot step i, returns the crop box (viewport px) or null when done.
window.__tsxShot = i => {
  const vis = [...grid.children].filter(c => c.style.display !== 'none' && c.getBoundingClientRect().height);
  const r0 = document.getElementById('tsx-lab').getBoundingClientRect(), r1 = vis[vis.length - 1].getBoundingClientRect();
  const top = r0.top + scrollY, bottom = r1.bottom + scrollY, H = innerHeight, y = top + i * H;
  if (y >= bottom) return null;
  scrollTo(0, y);
  const off = y - scrollY;
  return JSON.stringify({ x: Math.max(0, r0.left - 8), y: off, w: r0.width + 16, h: Math.min(H - off, bottom - y), vw: innerWidth, vh: H });
};
const P = rows.filter(x => x.tcin), name = x => x.title.split(' ').slice(0, 3).join(' ');
window.__tsxRows = rows;
window.__tsxSummary = JSON.stringify({ kw: KW, date, zip, store, results: (document.body.innerText.match(/([\d,]+\+?) results for/) || [])[1] || '',
  tiles: P.length, ads: sp, banners: rows.filter(x => x.kind === 'banner').length,
  our_organic: P.filter(x => OURS.includes(x.tcin) && x.organic).map(x => x.organic),
  our_ads: P.filter(x => OURS.includes(x.tcin) && x.ad_slot).map(x => x.ad_slot),
  ad_holders: P.filter(x => x.ad_slot).map(x => ({ slot: x.ad_slot, tcin: x.tcin, name: name(x) })),
  top10: P.filter(x => x.organic && x.organic <= 10).map(x => ({ rank: x.organic, tcin: x.tcin, name: name(x), price: x.price, unit: x.unit,
    badge: x.badge, bought: x.bought, rating: x.rating, reviews: x.reviews, deal: x.deal })) });
// Compact return (tool output often truncates near 4K characters).
return [`${KW} | ${zip} ${store} | ads ${sp} | organic ${org}`, ...rows.map(r => r.tcin
  ? [r.page_pos, r.kind === 'sponsored' ? 'AD' + r.ad_slot : 'O' + r.organic, r.tcin, OURS.includes(r.tcin) ? 'OURS' : name(r), r.price, r.badge,
     r.bought.replace(' bought in last month', ' bought'), r.deal.slice(0, 30), r.reviews].filter(Boolean).join(' ')
  : r.kind.toUpperCase() + ' ' + (r.text || '').slice(0, 30))].join('\n');
