const root = document.documentElement;
const theme = document.querySelector('#theme');
theme.hidden = false;
theme.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
theme.addEventListener('click', () => {
  const dark = root.dataset.theme !== 'dark';
  root.dataset.theme = dark ? 'dark' : 'light';
  theme.setAttribute('aria-pressed', String(dark));
  try { localStorage.setItem('dev-theme', root.dataset.theme); } catch {}
});

// Preserve the section when switching language.
const language = document.querySelector('.langs a');
const path = language.getAttribute('href');
function updateLink() { language.href = path + location.hash; }
window.addEventListener('hashchange', updateLink);
updateLink();

// Render a typographic version of the portrait locally, on first request.
const photo = document.querySelector('.photo');
const ascii = document.querySelector('#ascii');
const image = photo.querySelector('img');
const canvas = photo.querySelector('canvas');
function drawPortrait() {
  const cols = 108, rows = 72;
  const sample = document.createElement('canvas');
  sample.width = cols;
  sample.height = rows;
  const src = sample.getContext('2d');
  const w = image.naturalWidth;
  src.drawImage(image, 0, (image.naturalHeight - w) / 2, w, w, 0, 0, cols, rows);
  const pixels = src.getImageData(0, 0, cols, rows).data;
  const glyphs = '  .:,;!+ioox#%8@';
  canvas.width = canvas.height = cols * 12;
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = '#191a17';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.font = 'bold 19px monospace';
  ctx.textBaseline = 'top';
  for (let i = 0; i < cols * rows; i++) {
    const pos = 4 * i;
    const y = (pixels[pos] * .3 + pixels[pos + 1] * .59 + pixels[pos + 2] * .11) / 220;
    const c = Math.min(1, y);
    ctx.fillStyle = 'rgb(' + [240 + 15*c, 87 + 156*c, 40 + 170*c].join(',') + ')';
    ctx.fillText(glyphs[Math.floor(c * (glyphs.length - 1))], (i % cols)*12, Math.floor(i/cols)*18);
  }
}
function enablePortrait() {
  if (image.naturalWidth && location.protocol !== 'file:') ascii.hidden = false;
}
if (image.complete) enablePortrait();
else image.addEventListener('load', enablePortrait, {once: true});
let drawn = false;
ascii.addEventListener('click', () => {
  if (!drawn) { drawPortrait(); drawn = true; }
  ascii.setAttribute('aria-pressed', String(photo.classList.toggle('ascii')));
});

// One square represents one percentage point, not a record from the evaluation set.
const lab = document.getElementById('lab');
const matrix = lab.querySelector('.matrix');
const controls = lab.querySelector('fieldset');
const output = lab.querySelector('output');
const cells = Array.from({length: 100}, () => matrix.appendChild(document.createElement('i')));
function showMethod() {
  const value = controls.querySelector(':checked').value;
  for (const item of lab.querySelectorAll('[data-score]')) item.hidden = item.dataset.score !== value;
  cells.forEach((cell,i) => cell.classList.toggle('hit', i < Number(value)));
  output.value = value + '%';
}
controls.addEventListener('change', showMethod);
window.addEventListener('pageshow', showMethod);
showMethod();
controls.hidden = lab.querySelector('.score').hidden = false;
