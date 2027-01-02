// 把一串 TeX 轉成 SVG。用法：node tex.js 進.json 出.json，進是 [[tex, 是否獨立成行], …]
const at = process.env.LECTURE_MODULES ? process.env.LECTURE_MODULES + '/' : '';
const need = (p) => require(at + 'mathjax-full/js/' + p);
const { mathjax } = need('mathjax.js'), { TeX } = need('input/tex.js'), { SVG } = need('output/svg.js');
const { liteAdaptor } = need('adaptors/liteAdaptor.js'), { RegisterHTMLHandler } = need('handlers/html.js');
const { AllPackages } = need('input/tex/AllPackages.js');
const fs = require('fs'), a = liteAdaptor();
RegisterHTMLHandler(a);
const d = mathjax.document('', { InputJax: new TeX({ packages: AllPackages }), OutputJax: new SVG({ fontCache: 'none' }) });
const L = JSON.parse(fs.readFileSync(process.argv[2]));
const o = L.map(([t, disp]) => a.innerHTML(d.convert(t, { display: disp, em: 18, ex: 8.6, containerWidth: 640 })));
fs.writeFileSync(process.argv[3], JSON.stringify(o));
console.log(o.filter((x) => /merror|data-mjx-error/.test(x)).length);
