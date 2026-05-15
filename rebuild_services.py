import re

with open('legalease-india-v3.html', 'r') as f:
    content = f.read()

# 1. Update CSS
css_old = """/* ===== SERVICE OVERVIEW GRID (MARQUEE) ===== */
.svc-marquee-container{overflow:hidden;white-space:nowrap;width:100%;position:relative;padding:20px 0;}
.svc-marquee-container::before, .svc-marquee-container::after {content:'';position:absolute;top:0;width:100px;height:100%;z-index:2;pointer-events:none;}
.svc-marquee-container::before{left:0;background:linear-gradient(to right, var(--blue-dark), transparent);}
.svc-marquee-container::after{right:0;background:linear-gradient(to left, var(--blue-dark), transparent);}
.svc-grid{display:flex;gap:22px;width:max-content;animation:scrollMarquee 40s linear infinite;}
.svc-marquee-container:hover .svc-grid{animation-play-state:paused;}
@keyframes scrollMarquee{0%{transform:translateX(0);}100%{transform:translateX(calc(-50% - 11px));}}
.svc-card{width:280px;flex-shrink:0;background:#ffffff;border:1.5px solid rgba(255,255,255,0.1);border-radius:var(--radius);overflow:hidden;cursor:pointer;transition:var(--transition);display:flex;flex-direction:column;white-space:normal;}
.svc-card:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg);border-color:var(--gold);}
.svc-icon-wrap{height:140px;display:block;background-image:url('assets/service_card_bg.png');background-size:cover;background-position:center;position:relative;overflow:hidden;}
.svc-icon-wrap::after{content:'';position:absolute;inset:0;background:linear-gradient(to bottom, rgba(0,18,51,0.1) 0%, rgba(0,18,51,0.8) 100%);}
.svc-body{padding:20px 18px;flex:1;display:flex;flex-direction:column;background:var(--blue-dark);color:#fff;}
.svc-body h3{font-size:16px;font-weight:700;color:#fff;margin-bottom:8px;line-height:1.35;}
.svc-body p{font-size:13px;color:rgba(255,255,255,0.75);line-height:1.7;margin-bottom:16px;flex:1;}
.svc-link{font-size:13px;color:var(--gold);font-weight:700;display:inline-flex;align-items:center;gap:5px;transition:var(--transition);}
.svc-link:hover{gap:8px;color:#fff;}"""

css_new = """/* ===== BIG BLUE CARD & SERVICE MARQUEE ===== */
.bb-card { background: #0c1627; border-radius: 28px; padding: 48px; border: 1px solid rgba(255,255,255,0.05); box-shadow: inset 0 1px 1px rgba(255,255,255,0.1), 0 24px 60px rgba(0,0,0,0.4); margin: 20px 0; position: relative; overflow: hidden; }
.bb-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 300px; background: radial-gradient(circle at 20% -50%, rgba(40,80,180,0.15) 0%, transparent 60%); pointer-events: none; }
.svc-marquee-container { background: #111a2c; border-radius: 24px; padding: 24px; overflow: hidden; white-space: nowrap; width: 100%; position: relative; box-shadow: inset 0 10px 30px rgba(0,0,0,0.5), inset 0 1px 1px rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.03); }
.svc-marquee-container::before, .svc-marquee-container::after { content: ''; position: absolute; top: 0; width: 80px; height: 100%; z-index: 2; pointer-events: none; }
.svc-marquee-container::before { left: 0; background: linear-gradient(to right, #111a2c, transparent); }
.svc-marquee-container::after { right: 0; background: linear-gradient(to left, #111a2c, transparent); }
.svc-grid { display: flex; gap: 24px; width: max-content; animation: scrollMarquee 45s linear infinite; }
.svc-marquee-container:hover .svc-grid { animation-play-state: paused; }
@keyframes scrollMarquee { 0% { transform: translateX(0); } 100% { transform: translateX(calc(-50% - 12px)); } }

.svc-card { width: 310px; flex-shrink: 0; background: #162032; border: 1px solid rgba(255,255,255,0.06); border-radius: 20px; cursor: pointer; transition: var(--transition); display: flex; flex-direction: column; white-space: normal; position: relative; padding: 10px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); }
.svc-card:hover { transform: translateY(-4px); box-shadow: 0 20px 40px rgba(0,0,0,0.5); border-color: rgba(255,255,255,0.15); }

.svc-icon-wrap { height: 160px; border-radius: 14px; position: relative; overflow: hidden; margin-bottom: 16px; background: #000; }
.svc-icon-wrap img { width: 100%; height: 100%; object-fit: cover; opacity: 0.85; transition: var(--transition); }
.svc-card:hover .svc-icon-wrap img { opacity: 1; transform: scale(1.05); }
.svc-icon-wrap::after { content: ''; position: absolute; inset: 0; background: linear-gradient(to top, #162032 0%, transparent 60%); }

.card-badge { position: absolute; top: 12px; left: 12px; background: rgba(50,200,100,0.2); color: #4ade80; font-size: 10px; font-weight: 800; padding: 5px 10px; border-radius: 20px; letter-spacing: 0.5px; z-index: 1; backdrop-filter: blur(4px); border: 1px solid rgba(74,222,128,0.3); }
.card-badge-star { position: absolute; top: 12px; right: 12px; width: 28px; height: 28px; background: rgba(0,0,0,0.4); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: rgba(255,255,255,0.6); font-size: 14px; z-index: 1; backdrop-filter: blur(4px); transition: var(--transition); border: 1px solid rgba(255,255,255,0.1); }
.svc-card:hover .card-badge-star { color: var(--gold); border-color: var(--gold); }
.card-viewing { position: absolute; bottom: 12px; left: 12px; background: rgba(0,0,0,0.7); color: #fff; font-size: 11px; font-weight: 600; padding: 5px 12px; border-radius: 20px; display: flex; align-items: center; gap: 6px; z-index: 1; backdrop-filter: blur(4px); }
.card-viewing::before { content: ''; width: 6px; height: 6px; background: #4ade80; border-radius: 50%; box-shadow: 0 0 6px #4ade80; }

.svc-body { padding: 0 6px; display: flex; flex-direction: column; flex: 1; }
.svc-body h3 { font-size: 17px; font-weight: 700; color: #fff; margin-bottom: 16px; line-height: 1.3; }

.meta-row { background: #0e1522; border-radius: 10px; padding: 12px; margin-bottom: 16px; border: 1px solid rgba(255,255,255,0.03); }
.meta-item { display: flex; align-items: center; gap: 8px; font-size: 12px; color: rgba(255,255,255,0.6); margin-bottom: 8px; }
.meta-item:last-child { margin-bottom: 0; }
.meta-item span { color: #fff; font-weight: 600; }

.feat-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 20px; }
.feat-pill { background: #0e1522; border: 1px solid rgba(255,255,255,0.03); border-radius: 12px; padding: 10px 4px; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 6px; transition: var(--transition); }
.feat-pill:hover { background: #1a2536; border-color: rgba(255,255,255,0.1); }
.feat-icon { font-size: 16px; }
.feat-text { font-size: 9px; font-weight: 700; color: rgba(255,255,255,0.5); text-transform: uppercase; letter-spacing: 0.5px; line-height: 1.2; }
.feat-text.highlight { color: #facc15; }
.feat-text.green { color: #4ade80; }

.price-row { display: flex; justify-content: space-between; margin-bottom: 16px; padding: 0 6px; }
.p-col { display: flex; flex-direction: column; gap: 4px; }
.p-label { font-size: 10px; color: rgba(255,255,255,0.4); text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px; }
.p-val { font-size: 14px; color: #fff; font-weight: 700; }

.btn-deal { width: 100%; background: linear-gradient(to right, #f59e0b, #facc15); color: #000; font-size: 13px; font-weight: 800; padding: 14px; border-radius: 12px; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; transition: var(--transition); box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3); }
.btn-deal:hover { box-shadow: 0 8px 25px rgba(245, 158, 11, 0.5); transform: translateY(-2px); }
"""

if css_old in content:
    content = content.replace(css_old, css_new)
else:
    print("CSS Old not found. Exiting.")
    exit()

# Services Data
services = [
    {"id": "trademark", "name": "Trademark Registration", "img": "https://images.unsplash.com/photo-1589829085413-56de8ae18c73?auto=format&fit=crop&q=80&w=400", "price": "₹6,499", "tag": "BEST SELLER"},
    {"id": "iso9001", "name": "ISO Certification", "img": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&q=80&w=400", "price": "₹14,999", "tag": "ACTIVE LISTING"},
    {"id": "gst", "name": "GST Registration", "img": "https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&q=80&w=400", "price": "₹1,499", "tag": "FAST PROCESS"},
    {"id": "pvtltd", "name": "Company Registration", "img": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&q=80&w=400", "price": "₹7,999", "tag": "RECOMMENDED"},
    {"id": "iec", "name": "Import Export Code", "img": "https://images.unsplash.com/photo-1578575437130-527eed3abbec?auto=format&fit=crop&q=80&w=400", "price": "₹2,999", "tag": "ACTIVE LISTING"},
    {"id": "personal", "name": "Birth Certificate", "img": "https://images.unsplash.com/photo-1519689680058-324335c77eba?auto=format&fit=crop&q=80&w=400", "price": "₹999", "tag": "EASY FILING"},
    {"id": "fssai", "name": "FSSAI Registration", "img": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&q=80&w=400", "price": "₹3,499", "tag": "ACTIVE LISTING"},
    {"id": "copyright", "name": "Copyright Registration", "img": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?auto=format&fit=crop&q=80&w=400", "price": "₹4,499", "tag": "IP PROTECT"},
    {"id": "msme", "name": "MSME Registration", "img": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&q=80&w=400", "price": "₹999", "tag": "GOVT SCHEME"},
    {"id": "personal", "name": "Marriage Certificate", "img": "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?auto=format&fit=crop&q=80&w=400", "price": "₹1,499", "tag": "ACTIVE LISTING"},
    {"id": "llp", "name": "LLP Registration", "img": "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&q=80&w=400", "price": "₹5,999", "tag": "POPULAR"},
    {"id": "business", "name": "Annual Compliance", "img": "https://images.unsplash.com/photo-1450101499163-c8848c66ca85?auto=format&fit=crop&q=80&w=400", "price": "On request", "tag": "MANDATORY"}
]

import random

def generate_card(svc):
    viewers = random.randint(2, 9)
    return f'''      <div class="svc-card" onclick="openModal('{svc["id"]}')">
        <div class="svc-icon-wrap">
          <div class="card-badge">{svc["tag"]}</div>
          <div class="card-badge-star">☆</div>
          <div class="card-viewing">👥 {viewers} CLIENTS VIEWING</div>
          <img src="{svc["img"]}" alt="{svc["name"]}">
        </div>
        <div class="svc-body">
          <h3>{svc["name"]}</h3>
          
          <div class="meta-row">
            <div class="meta-item">⏱ <span>Process:</span> 3-5 Days</div>
            <div class="meta-item">🏛 <span>Govt Fees:</span> Included</div>
          </div>
          
          <div class="feat-grid">
            <div class="feat-pill">
              <div class="feat-icon">🛡️</div>
              <div class="feat-text green">Verified<br>Expert</div>
            </div>
            <div class="feat-pill">
              <div class="feat-icon">📄</div>
              <div class="feat-text">Docs<br>Ready</div>
            </div>
            <div class="feat-pill">
              <div class="feat-icon">⚡</div>
              <div class="feat-text highlight">Fast<br>Dispatch</div>
            </div>
          </div>
          
          <div class="price-row">
            <div class="p-col">
              <div class="p-label">Price</div>
              <div class="p-val">{svc["price"]}</div>
            </div>
            <div class="p-col" style="align-items:flex-end;">
              <div class="p-label">Updated</div>
              <div class="p-val">May 2026</div>
            </div>
          </div>
          
          <button class="btn-deal">Get Started →</button>
        </div>
      </div>'''

new_cards_html = '\n'.join([generate_card(s) for s in services])
# Duplicate for marquee
new_grid_html = f'''      <div class="svc-grid">
{new_cards_html}
{new_cards_html}
      </div>'''

# 3. Replace the entire marquee container and add bb-card
# Find the start of svc-marquee-container
start_idx = content.find('<div class="svc-marquee-container">')
end_idx = content.find('    </div>\n    <div style="text-align:center;margin-top:44px;')

if start_idx != -1 and end_idx != -1:
    old_container = content[start_idx:end_idx]
    
    # We want to wrap the whole content inside wrap into a bb-card
    # Let's find <div class="wrap"> inside the <section class="sec" style="background: var(--blue-dark); color: #fff;">
    sec_start = content.find('<!-- OUR SERVICES -->\n<section class="sec" style="background: var(--blue-dark); color: #fff;">')
    wrap_start = content.find('<div class="wrap">', sec_start) + len('<div class="wrap">\n')
    wrap_end = content.find('</section>', sec_start)
    
    # The structure we want:
    # <div class="wrap">
    #   <div class="bb-card">
    #     <div class="sec-hd">...</div>
    #     <div class="svc-marquee-container">...</div>
    #   </div>
    #   <div style="text-align:center;...</div>
    # </div>
    
    # Let's replace the grid first
    content = content[:start_idx] + f'<div class="svc-marquee-container">\n{new_grid_html}\n    </div>' + content[end_idx:]
    
    # Now wrap with bb-card. 
    # From before <div class="sec-hd"> to after <div class="svc-marquee-container">
    hd_start = content.find('<div class="sec-hd">', sec_start)
    mq_end = content.find('</div>', content.find('<div class="svc-marquee-container">')) # this is tricky because of nested divs
    
    # simpler way:
    content = content.replace('<div class="sec-hd">', '<div class="bb-card">\n    <div class="sec-hd">', 1)
    
    # Close bb-card before the text-align:center div
    content = content.replace('    <div style="text-align:center;margin-top:44px;', '    </div>\n    <div style="text-align:center;margin-top:44px;', 1)
    
with open('legalease-india-v3.html', 'w') as f:
    f.write(content)

print("Updated successfully!")
