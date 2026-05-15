import re

with open('legalease-india-v3.html', 'r') as f:
    content = f.read()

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
    {"id": "personal2", "name": "Marriage Certificate", "img": "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?auto=format&fit=crop&q=80&w=400", "price": "₹1,499", "tag": "ACTIVE LISTING"},
    {"id": "llp", "name": "LLP Registration", "img": "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&q=80&w=400", "price": "₹5,999", "tag": "POPULAR"},
    {"id": "business", "name": "Annual Compliance", "img": "https://images.unsplash.com/photo-1450101499163-c8848c66ca85?auto=format&fit=crop&q=80&w=400", "price": "On request", "tag": "MANDATORY"}
]

import random

def generate_card(svc):
    viewers = random.randint(2, 9)
    return f'''        <div class="svc-card" onclick="openModal('{svc["id"]}')">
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

new_section_html = f'''<!-- OUR SERVICES -->
<section class="sec" style="background: var(--blue-dark); color: #fff;">
  <div class="wrap">
    <div class="bb-card">
      <div class="sec-hd">
        <div class="sec-tag">✨ LIVE SERVICE SHOWCASE</div>
        <h2>Services that move. Results that matter.</h2>
        <p>Live catalog cards glide from right to left so you can browse fast, spot the best packages, and open any service in one click.</p>
      </div>
      <div class="svc-marquee-container">
        <div class="svc-grid">
{new_cards_html}
{new_cards_html}
        </div>
      </div>
    </div>
  </div>
</section>
'''

start_marker = '<!-- OUR SERVICES -->'
end_marker = '<!-- EXPERT VIDEOS -->'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    content = content[:start_idx] + new_section_html + '\n' + content[end_idx:]
    with open('legalease-india-v3.html', 'w') as f:
        f.write(content)
    print("Replaced section successfully.")
else:
    print("Markers not found.")
