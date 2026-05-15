with open('legalease-india-v3.html', 'r') as f:
    content = f.read()

css_old = ".page{display:none;}\n.page.active{display:block;animation:fadeIn .4s ease;}"
css_new = """/* Full Page Carousel Setup */
.full-page-viewport { overflow: hidden; width: 100%; position: relative; }
.full-page-track { display: flex; transition: transform 0.8s cubic-bezier(0.645, 0.045, 0.355, 1); align-items: flex-start; width: 500%; }
.page { display: block !important; width: 20%; flex-shrink: 0; animation: none !important; }
"""

if css_old in content:
    content = content.replace(css_old, css_new)
else:
    print("Warning: css_old not found!")

# Find pages block
start_idx = content.find('<div id="page-home"')
end_idx = content.find('<!-- ===== FOOTER (shown on all pages) ===== -->')

if start_idx != -1 and end_idx != -1:
    pages_html = content[start_idx:end_idx]
    replacement = f'<div class="full-page-viewport">\n<div class="full-page-track" id="fullPageTrack">\n{pages_html}</div>\n</div>\n'
    content = content[:start_idx] + replacement + content[end_idx:]
else:
    print("Warning: bounds not found!")

js_old = """function showPage(pageId) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  const pg = document.getElementById('page-'+pageId);
  if (pg) { pg.classList.add('active'); window.scrollTo({top:0,behavior:'smooth'}); }
}"""

js_new = """const pageOrder = ['home', 'personal', 'business', 'about', 'contact'];
let currentPageIndex = 0;

function showPage(pageId) {
  const index = pageOrder.indexOf(pageId);
  if (index !== -1) {
    currentPageIndex = index;
    const track = document.getElementById('fullPageTrack');
    if(track) {
      track.style.transform = `translateX(-${index * 20}%)`;
    }
    
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    const pg = document.getElementById('page-'+pageId);
    if (pg) pg.classList.add('active');
    
    window.scrollTo({top:0,behavior:'smooth'});
  }
}

// Auto-carousel loop
setInterval(() => {
  currentPageIndex = (currentPageIndex + 1) % pageOrder.length;
  showPage(pageOrder[currentPageIndex]);
}, 12000); // Slide every 12 seconds
"""

if js_old in content:
    content = content.replace(js_old, js_new)
else:
    print("Warning: js_old not found!")

with open('legalease-india-v3.html', 'w') as f:
    f.write(content)

print("Updated successfully")
