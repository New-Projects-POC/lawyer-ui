import re

with open('legalease-india-v3.html', 'r') as f:
    content = f.read()

# 1. CSS Updates
css_target = """/* ===== SERVICE OVERVIEW GRID ===== */
.svc-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;}
.svc-card{background:#fff;border:1.5px solid var(--border);border-radius:var(--radius);overflow:hidden;cursor:pointer;transition:var(--transition);display:flex;flex-direction:column;}
.svc-card:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg);border-color:#c0cfff;}
.svc-icon-wrap{height:130px;display:flex;align-items:center;justify-content:center;font-size:54px;position:relative;overflow:hidden;}
.svc-icon-wrap::after{content:'';position:absolute;bottom:0;left:0;right:0;height:30px;background:linear-gradient(transparent,rgba(255,255,255,.6));}
.svc-body{padding:16px 18px 20px;flex:1;display:flex;flex-direction:column;}
.svc-body h3{font-size:14px;font-weight:700;color:var(--blue-dark);margin-bottom:6px;line-height:1.35;}
.svc-body p{font-size:12.5px;color:var(--gray);line-height:1.7;margin-bottom:12px;flex:1;}
.svc-link{font-size:12.5px;color:var(--orange);font-weight:600;display:inline-flex;align-items:center;gap:5px;transition:var(--transition);}
.svc-link:hover{gap:8px;}"""

css_replacement = """/* ===== SERVICE OVERVIEW GRID (MARQUEE) ===== */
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

content = content.replace(css_target, css_replacement)

# Update sec-hd text colors for dark background explicitly
content = content.replace('.sec-hd h2{font-size:32px;font-weight:800;color:var(--blue-dark);margin-bottom:14px;line-height:1.25;}', '.sec-hd h2{font-size:32px;font-weight:800;color:inherit;margin-bottom:14px;line-height:1.25;}')
content = content.replace('.sec-hd p{font-size:14.5px;color:var(--gray);line-height:1.75;max-width:600px;margin:0 auto;}', '.sec-hd p{font-size:14.5px;color:inherit;opacity:0.8;line-height:1.75;max-width:600px;margin:0 auto;}')

# 2. HTML Updates
start_marker = '<div class="svc-grid">'
end_marker = '    </div>\n    <div style="text-align:center;margin-top:44px;'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker, start_idx)

if start_idx != -1 and end_idx != -1:
    grid_content = content[start_idx + len(start_marker):end_idx]
    
    # Remove emojis and inline styles from svc-icon-wrap
    grid_content = re.sub(r'<div class="svc-icon-wrap"[^>]*>.*?</div>', r'<div class="svc-icon-wrap"></div>', grid_content, flags=re.DOTALL)
    
    # Duplicate for marquee
    new_grid_content = grid_content + grid_content
    
    # Wrap in container
    replacement_html = f'<div class="svc-marquee-container">\n      <div class="svc-grid">{new_grid_content}</div>\n    </div>\n'
    
    content = content[:start_idx] + replacement_html + content[end_idx + 9:]

# 3. Add blue background to the section
content = content.replace('<!-- OUR SERVICES -->\n<section class="sec">', '<!-- OUR SERVICES -->\n<section class="sec" style="background: var(--blue-dark); color: #fff;">')

with open('legalease-india-v3.html', 'w') as f:
    f.write(content)

print("Updated successfully.")
