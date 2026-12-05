"""Preview styles for the Kiyaan Gaming site: one site, ten looks, picked with the style bar.

Used by tools/build_preview.py. Every style shares the same simple pages (the home page is the banner
slideshow, the games, a short studio note and the enquiry box); each style changes the colours, fonts,
buttons, cards, banner frame and backgrounds, keeping the signature look of its design-canvas mockup.
It writes preview/themes.css and gives the style bar and the small script in each page's head that
applies the saved style before the page paints.

The choice is kept in localStorage ('kg-style'); a link with ?style=<key> opens the site in that style.
Once a style is chosen, keep its rules, delete the others, and remove the style bar and head script in
build_preview.py and the style-bar block at the end of preview/site.js.
"""
import json
import re

G = 'https://fonts.googleapis.com/css2?family='
THEMES = [
    dict(key='original', label='Original (navy)', font=None),
    dict(key='warm', label='1 · Warm Earth', font=G + 'Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='neon', label='2 · Neon Glass', font=G + 'Inter:wght@400;500;600;700;800&display=swap'),
    dict(key='leaf', label='3 · Leaf & Clay', font=G + 'Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='softclay', label='4 · Soft Clay', font=G + 'Nunito:wght@500;600;700;800;900&display=swap'),
    dict(key='ultraviolet', label='5 · Ultraviolet', font=G + 'Outfit:wght@400;500;600;700;800&display=swap'),
    dict(key='paper', label='6 · Paper Landscape', font=G + 'Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='dream', label='7 · Dreamscape', font=G + 'Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Caveat:wght@600&display=swap'),
    dict(key='peach', label='8 · Peach & Steel', font=G + 'Bebas+Neue&family=Raleway:wght@500;600;700&display=swap'),
    dict(key='lavender', label='9 · Lavender Clay', font=G + 'Nunito:wght@500;600;700;800;900&display=swap'),
]
KEYS = [t['key'] for t in THEMES]


def head_script(root):
    fonts = {t['key']: t['font'] for t in THEMES if t['font']}
    return ('<script>(function(){var K=' + json.dumps(KEYS) + ',F=' + json.dumps(fonts) + ',t;'
            'try{var q=new URLSearchParams(location.search).get("style");'
            'if(q&&K.indexOf(q)>-1){localStorage.setItem("kg-style",q);t=q}else{t=localStorage.getItem("kg-style")}}catch(e){}'
            'if(K.indexOf(t)<0)t="original";document.documentElement.setAttribute("data-theme",t);'
            'window.KG_FONTS=F;if(F[t]){var l=document.createElement("link");l.rel="stylesheet";l.id="theme-font";l.href=F[t];'
            'document.head.appendChild(l)}})();</script>\n'
            f'<link rel="stylesheet" href="{root}themes.css">')


def style_bar():
    opts = ''.join(f'<option value="{t["key"]}">{t["label"]}</option>' for t in THEMES)
    arrow = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="{}"/></svg>'
    return (f'<div class="style-bar" role="region" aria-label="Preview style">'
            f'<span class="sb-label">Preview style</span>'
            f'<button type="button" class="sb-step" data-step="-1" aria-label="Previous style">{arrow.format("M15 6l-6 6 6 6")}</button>'
            f'<label class="sb-pick"><span class="sr-only">Style</span><select class="sb-select">{opts}</select></label>'
            f'<button type="button" class="sb-step" data-step="1" aria-label="Next style">{arrow.format("M9 6l6 6-6 6")}</button>'
            f'</div>')



# Each style for the rest of the site: colours and fonts (the stylesheet's tokens) and a few component rules.
TOKENS = {
    'warm': dict(bg='#F2E6D6', surface='#FBF6EE', surface2='#EFE3D0', line='#E0D2BC', line2='#D5C4AA', line3='#BFAE93', text='#0F3D3A', text2='#2F5652', muted='#4E6B67', accent='#0B6466', accent_hover='#0F7476', on_accent='#F2E6D6', head="Oswald, 'Arial Narrow', sans-serif", body='Inter, system-ui, sans-serif'),
    'neon': dict(bg='#0C0D11', surface='#17191F', surface2='#1F2229', line='#2C3038', line2='#3A3F49', line3='#555B67', text='#F3F4F7', text2='#C9CCD4', muted='#A7ABB6', accent='#FF8A73', accent_hover='#FFA898', on_accent='#FFFFFF', head='Inter, system-ui, sans-serif', body='Inter, system-ui, sans-serif'),
    'leaf': dict(bg='#4E7A56', surface='#2F6B5A', surface2='#24574D', line='#3F7A66', line2='#5A8D78', line3='#79A893', text='#F4E6D2', text2='#DCE8DF', muted='#CFE0D8', accent='#F2D2AE', accent_hover='#FFE6C8', on_accent='#3A2416', head='Fraunces, Georgia, serif', body='Inter, system-ui, sans-serif'),
    'softclay': dict(bg='#AEBCCB', surface='#D5DFE9', surface2='#DCE5EE', line='#C1CEDA', line2='#B3C2D1', line3='#8FA2B5', text='#1F3042', text2='#2F4558', muted='#3C5066', accent='#164A4E', accent_hover='#0E3A3D', on_accent='#FFFFFF', head='Nunito, system-ui, sans-serif', body='Nunito, system-ui, sans-serif'),
    'ultraviolet': dict(bg='#2B1A5E', surface='#3E2690', surface2='#2C1B70', line='#5A3FB0', line2='#6E52C2', line3='#8E74D6', text='#F5F0FF', text2='#E6DDFA', muted='#D8CCF2', accent='#F2C6FF', accent_hover='#FFFFFF', on_accent='#FFFFFF', head='Outfit, system-ui, sans-serif', body='Outfit, system-ui, sans-serif'),
    'paper': dict(bg='#F3E6D3', surface='#FBF7F0', surface2='#F7F1E7', line='#EADFCF', line2='#DCCDB8', line3='#BFAE93', text='#22403C', text2='#3E5A55', muted='#5D716D', accent='#1E4D4A', accent_hover='#2A6A65', on_accent='#FFFFFF', head='Fraunces, Georgia, serif', body='Inter, system-ui, sans-serif'),
    'dream': dict(bg='#1A1230', surface='#2A1F47', surface2='#34285A', line='#463A6C', line2='#584B80', line3='#7465A0', text='#F6F1FF', text2='#D9CDEE', muted='#CDBBEB', accent='#D3B2FF', accent_hover='#E9D6FF', on_accent='#1F1440', head="'Plus Jakarta Sans', system-ui, sans-serif", body="'Plus Jakarta Sans', system-ui, sans-serif"),
    'peach': dict(bg='#EADFC8', surface='#F3EBDA', surface2='#E3D6BA', line='#D3C3A3', line2='#3F5A62', line3='#3F5A62', text='#3F5A62', text2='#2B3E44', muted='#4D6066', accent='#9E4A33', accent_hover='#7E3826', on_accent='#EADFC8', head="'Bebas Neue', Impact, sans-serif", body='Raleway, system-ui, sans-serif'),
    'lavender': dict(bg='#CBBDEB', surface='#FFF9F6', surface2='#F6EDEE', line='#E8DDF0', line2='#D9CBEF', line3='#B7A6E0', text='#2E2A4F', text2='#4A4570', muted='#5A5078', accent='#6A4FD0', accent_hover='#5A3FC0', on_accent='#FFFFFF', head='Nunito, system-ui, sans-serif', body='Nunito, system-ui, sans-serif'),
}

# FULL makes a section's background reach the screen edges (a border-image outset), whatever the page width.
FULL = 'border-image:{} fill 0//0 100vmax'

SVG_HILLS = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 120' preserveAspectRatio='none'%3E"
             "%3Cpath d='M0 50 C240 10 420 80 640 45 C860 10 1060 70 1440 30 L1440 120 L0 120Z' fill='%239CC3AC'/%3E"
             "%3Cpath d='M0 80 C260 40 480 110 720 75 C960 40 1180 100 1440 65 L1440 120 L0 120Z' fill='%232F6B67'/%3E"
             "%3Cpath d='M0 105 C300 80 560 120 800 100 C1040 80 1250 115 1440 98 L1440 120 L0 120Z' fill='%23F3E6D3'/%3E%3C/svg%3E\")")
SVG_WAVES = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 70' preserveAspectRatio='none'%3E"
             "%3Cpath d='M0 30 C260 0 480 60 720 30 C960 0 1180 55 1440 25 L1440 70 L0 70Z' fill='%23E6D3B5'/%3E"
             "%3Cpath d='M0 50 C300 25 560 70 800 48 C1040 28 1250 66 1440 46 L1440 70 L0 70Z' fill='%231E4D4A'/%3E%3C/svg%3E\")")

CARDS = '.game-card .name,.game-card .status,.game-card .status.live{color:inherit}\n.game-card .status{opacity:.85}\n.game-card img{border:0;border-radius:12px}\n'

EXTRA = {
    'warm': CARDS + f"""
body{{overflow-x:clip}}
.site-header{{background:#0B6466;border-bottom:0;color:#F2E6D6}}
.nav a{{font-family:var(--font-head);text-transform:uppercase;letter-spacing:.06em;font-size:17px}}
@media (max-width:640px){{.nav a{{font-size:15px;letter-spacing:.03em}}}}
.nav a:hover,.nav a[aria-current="page"]{{color:#DFAF34}}
h1,h2{{text-transform:uppercase;letter-spacing:0}}
.page-head{{max-width:none;padding:56px max(24px,calc(50% - 568px));background:#0B6466;color:#F2E6D6}}
.page-head h1{{color:#DFAF34;font-size:clamp(44px,7vw,96px);line-height:.92}}
.page-head .lede{{color:#F2E6D6}}
.btn{{background:#DFAF34;color:#0F3D3A;border-radius:999px;font-family:var(--font-head);text-transform:uppercase;letter-spacing:.06em;font-size:18px}}
.btn:hover{{background:#F4B13B}}
body.home .hero{{padding-bottom:30px;{FULL.format('linear-gradient(#0B6466,#0B6466)')}}}
.hero-banner{{border:0;border-radius:24px}}
.hero-arrow{{background:#DFAF34;color:#0F3D3A;border:0}}
.hero-arrow:hover{{background:#F4B13B;color:#0F3D3A}}
.hero-nav .dot{{background:rgba(242,230,214,.35)}}
.hero-nav .dot[aria-current="true"]{{background:#DFAF34}}
.hero-pause{{color:#F2E6D6;border-color:rgba(242,230,214,.4)}}
body.home #games{{{FULL.format('linear-gradient(162deg,#B7C2A6 0 45%,#E0745E 45% 100%)')}}}
body.home #games .section-head h2{{color:#0F3D3A;font-size:clamp(40px,5vw,64px)}}
body.home #games .arrow-link{{color:#0F3D3A}}
.game-card{{padding:10px 10px 12px;border-radius:20px;background:#0F3D3A;color:#FFFFFF;box-shadow:0 14px 26px rgba(40,30,20,.24)}}
.game-card:nth-child(4n+2){{background:#F4B13B;color:#0F3D3A}}
.game-card:nth-child(4n+3){{background:#C4563F;color:#FFFFFF}}
.game-card:nth-child(4n+4){{background:#F2E6D6;color:#0F3D3A}}
.band{{background:#DFAF34;border:0}}
.band h2{{color:#0B6466;font-size:clamp(40px,5vw,64px);line-height:.95}}
.band p,.band .arrow-link{{color:#0F3D3A}}
.cta-box{{background:#0B6466;border:0;border-radius:26px}}
.cta-box h2{{color:#DFAF34}}
.cta-box p{{color:#F2E6D6}}
.site-footer{{background:#0F3D3A;color:#C9D8D2;border-top:0}}
.site-footer p,.site-footer .footer-nav a{{color:inherit}}
""",
    'neon': CARDS + """
body{background:radial-gradient(900px 500px at 0% 30%,rgba(255,61,127,.16),transparent 70%),radial-gradient(800px 600px at 100% 10%,rgba(90,60,180,.22),transparent 70%),#0C0D11}
.site-header{background:rgba(255,255,255,.04);border-bottom:1px solid rgba(255,255,255,.1)}
.btn{background:radial-gradient(120% 140% at 50% 0%,#E8664F,#C9301C 70%);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 5px 0 #8E2414,0 10px 24px rgba(255,80,50,.45)}
.btn:hover{background:radial-gradient(120% 140% at 50% 0%,#F07A64,#D33A25 70%)}
.hero-banner{border:1px solid rgba(255,255,255,.18);border-left:3px solid #FF3D8B;border-radius:22px;box-shadow:-10px 0 34px rgba(255,61,139,.35),0 30px 60px rgba(0,0,0,.6)}
.hero-arrow{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.3);color:#FFFFFF;backdrop-filter:blur(10px)}
.hero-arrow:hover{background:rgba(255,255,255,.16);color:#FFFFFF;border-color:#FF6B57}
.hero-nav .dot[aria-current="true"]{background:#FF6B57}
.game-card{position:relative;padding:10px 10px 12px;border-radius:18px;background:linear-gradient(165deg,rgba(190,196,206,.16),rgba(120,126,138,.06));border:1px solid rgba(255,255,255,.18)}
.game-card::before{content:"";position:absolute;left:-2px;top:24px;width:4px;height:34px;border-radius:4px;background:#FF9A3C;box-shadow:0 0 14px #FF9A3C}
.game-card:nth-child(4n+2)::before{background:#3CE0FF;box-shadow:0 0 14px #3CE0FF}
.game-card:nth-child(4n+3)::before{background:#B06BFF;box-shadow:0 0 14px #B06BFF}
.game-card:nth-child(4n+4)::before{background:#FF3D8B;box-shadow:0 0 14px #FF3D8B}
.band{background:transparent;border:0}
.band .split{margin-block:24px;padding:clamp(28px,4vw,48px);border-radius:24px;background:linear-gradient(165deg,rgba(190,196,206,.12),rgba(120,126,138,.05));border:1px solid rgba(255,255,255,.16)}
.cta-box,.demo-panel,.contact-grid aside{border-radius:24px;background:linear-gradient(165deg,rgba(190,196,206,.12),rgba(120,126,138,.05));border:1px solid rgba(255,255,255,.18);box-shadow:inset 0 2px 0 rgba(255,61,139,.5)}
""",
    'leaf': CARDS + f"""
body{{overflow-x:clip}}
.site-header{{background:#2F6B5A;border-bottom:0}}
.btn{{background:linear-gradient(180deg,#F2D2AE,#DDB088);color:#3A2416;border-radius:999px;box-shadow:0 8px 16px rgba(0,0,0,.25),inset 0 1px 0 rgba(255,255,255,.6)}}
.btn:hover{{background:linear-gradient(180deg,#F7DDBE,#E4BC96)}}
body.home .hero{{padding-bottom:30px;{FULL.format('linear-gradient(100deg,#2F6B5A 0 60%,#6E4632 60%)')}}}
.hero-banner{{border:0;border-radius:24px;box-shadow:0 24px 50px rgba(0,0,0,.35)}}
.hero-arrow{{background:#F2D2AE;color:#3A2416;border:0}}
.hero-arrow:hover{{background:#FFE6C8;color:#3A2416}}
.hero-nav .dot[aria-current="true"]{{background:#F2D2AE}}
.game-card{{padding:10px 10px 12px;border-radius:20px;background:#93B77C;color:#1B3A2A;box-shadow:0 16px 28px rgba(0,0,0,.22)}}
.game-card:nth-child(4n+2){{background:#6E4632;color:#F7EADB}}
.game-card:nth-child(4n+3){{background:#C9946A;color:#2A1A10}}
.game-card:nth-child(4n+4){{background:#5B3826;color:#F7EADB}}
.band{{background:#24574D;border:0}}
.cta-box{{background:#E6CBA8;border:0;border-radius:26px}}
.cta-box h2,.cta-box p{{color:#3A2416}}
.cta-box .btn{{background:#6E4632;color:#F7EADB}}
.site-footer{{background:#1F4A35;border-top:0;color:#CFE0D8}}
.site-footer p,.site-footer .footer-nav a{{color:inherit}}
""",
    'softclay': CARDS + """
body{background:linear-gradient(160deg,#B4C2D0,#93A6BA)}
.site-header{background:linear-gradient(180deg,#344D68,#2A4058);border-bottom:0;color:#EEF3F8;box-shadow:0 10px 24px rgba(30,48,66,.25)}
.nav a:hover,.nav a[aria-current="page"]{color:#9FE0E2}
.btn{background:linear-gradient(180deg,#4E9CA2,#2F7178);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -3px 0 rgba(0,40,45,.25),0 8px 16px rgba(30,70,80,.35)}
.hero-banner{border:10px solid #D5DFE9;border-radius:32px;box-shadow:inset 0 2px 0 #FFFFFF,0 18px 36px rgba(30,48,66,.3)}
.hero-arrow{background:linear-gradient(180deg,#F2F6FA,#CBD7E2);color:#2F7178;border:0;box-shadow:inset 0 2px 0 #FFFFFF,0 8px 16px rgba(30,48,66,.3)}
.hero-arrow:hover{color:#1F3042;background:#FFFFFF}
.hero-nav .dot[aria-current="true"]{background:#2F7178}
.game-card{padding:10px 10px 12px;border-radius:22px;background:#A7D9D3;color:#1F3042;box-shadow:inset 0 2px 0 rgba(255,255,255,.7),inset 0 -4px 8px rgba(30,50,70,.14),0 10px 20px rgba(30,48,66,.24)}
.game-card:nth-child(4n+2){background:#D9E3EC}
.game-card:nth-child(4n+3){background:#E6F0F7}
.game-card:nth-child(4n+4){background:#B3B2D9}
.band{background:transparent;border:0}
.band .split,.cta-box,.demo-panel,.contact-grid aside{border-radius:26px;background:linear-gradient(165deg,#E2EAF2,#C4D1DE);border:0;box-shadow:inset 0 2px 0 rgba(255,255,255,.75),inset 0 -4px 8px rgba(30,50,70,.12),0 12px 24px rgba(30,48,66,.24)}
.band .split{margin-block:24px;padding:clamp(28px,4vw,48px)}
.site-footer{background:#2A4058;color:#D3DEE8;border-top:0}
.site-footer p,.site-footer .footer-nav a{color:inherit}
""",
    'ultraviolet': CARDS + """
body{background:linear-gradient(135deg,#4B2BB8 0%,#7A2FB8 28%,#3A2A9C 55%,#1F3F9E 75%,#139CA0 100%)}
.site-header{background:linear-gradient(155deg,#6B40C2,#2C1B70);border-bottom:0;box-shadow:0 8px 0 #1B103F,0 24px 40px rgba(10,2,38,.5)}
.btn{background:linear-gradient(90deg,#B23FB8,#6A3FD0);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 4px 0 rgba(0,0,0,.38),0 10px 16px rgba(10,2,38,.4)}
.hero-banner{border:0;border-radius:26px;box-shadow:2px 2px 0 #2A1868,4px 4px 0 #251558,6px 6px 0 #21134D,8px 8px 0 #1D1143,10px 10px 0 #170E37,36px 50px 60px rgba(10,2,38,.6)}
.hero-arrow{background:#FFFFFF;color:#4A2BA8;border:0;box-shadow:0 4px 0 rgba(0,0,0,.38),0 10px 16px rgba(10,2,38,.4)}
.hero-arrow:hover{background:#F2E9FF;color:#4A2BA8}
.hero-nav .dot[aria-current="true"]{background:#F2C6FF}
.game-card{padding:10px 10px 12px;border-radius:20px;background:linear-gradient(155deg,#6B40C2,#2C1B70);color:#FFFFFF;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),3px 3px 0 #21134D,6px 6px 0 #170E37,18px 24px 34px rgba(10,2,38,.5)}
.band{background:transparent;border:0}
.band .split,.cta-box,.demo-panel,.contact-grid aside{border-radius:26px;background:linear-gradient(155deg,#6B40C2,#2C1B70);border:0;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),4px 4px 0 #21134D,8px 8px 0 #170E37,30px 40px 50px rgba(10,2,38,.5)}
.band .split{margin-block:24px;padding:clamp(28px,4vw,48px)}
.site-footer{background:rgba(20,10,60,.55);border-top:0}
""",
    'paper': CARDS + f"""
body{{overflow-x:clip;background:linear-gradient(180deg,#F3A77C 0,#F8D2A6 300px,#F3E6D3 620px)}}
.site-header{{background:#1E4D4A;border-bottom:0;color:#EAF1EE}}
.nav a:hover,.nav a[aria-current="page"]{{color:#FBE29C}}
.btn{{background:#1E4D4A;color:#FFFFFF;border-radius:999px}}
.btn:hover{{background:#2A6A65}}
body.home .hero{{position:relative;padding-bottom:120px}}
body.home .hero::after{{content:"";position:absolute;z-index:-1;left:50%;bottom:0;width:100vw;height:150px;transform:translateX(-50%);background:{SVG_HILLS} bottom/100% 100% no-repeat}}
.hero-banner{{border:0;border-radius:22px;box-shadow:0 26px 50px rgba(60,40,30,.3)}}
.hero-arrow{{background:#FBF7F0;color:#1E4D4A;border:0;box-shadow:0 8px 18px rgba(60,40,30,.25)}}
.hero-arrow:hover{{background:#FFFFFF;color:#1E4D4A}}
.hero-nav .dot[aria-current="true"]{{background:#1E4D4A}}
.game-card{{padding:10px 10px 12px;border-radius:18px;background:#FBF7F0;border:1px solid #EADFCF;box-shadow:0 14px 28px rgba(60,40,30,.16)}}
.band{{background:#1E4D4A;color:#EAF1EE;border:0;--accent:#FBE29C;--text:#EAF1EE;--text-2:#D6E4DF;--muted:#C4D6D0;--line:#3A6A66}}
.band h2{{color:#FBE29C}}
.band p,.band .arrow-link{{color:#EAF1EE}}
.cta-box,.demo-panel,.contact-grid aside{{border-radius:20px;background:#FBF7F0;border:1px solid #EADFCF;box-shadow:0 18px 36px rgba(60,40,30,.16)}}
.site-footer{{position:relative;background:#1E4D4A;color:#D6E4DF;border-top:0;margin-top:70px}}
.site-footer::before{{content:"";position:absolute;left:0;right:0;top:-69px;height:70px;background:{SVG_WAVES} bottom/100% 100% no-repeat}}
.site-footer p,.site-footer .footer-nav a{{color:inherit}}
""",
    'dream': CARDS + f"""
body{{overflow-x:clip;background:radial-gradient(900px 600px at 80% 0%,#5B3FA8,transparent 70%),linear-gradient(180deg,#24173F,#150F2A 60%,#1C1236)}}
.site-header{{background:rgba(255,255,255,.06);border-bottom:1px solid rgba(255,255,255,.16)}}
.btn{{background:#FFFFFF;color:#1F1440;border-radius:999px;box-shadow:0 10px 24px rgba(10,4,40,.35)}}
.btn:hover{{background:#EDE3FF}}
body.home .hero{{position:relative;padding-bottom:40px;{FULL.format('linear-gradient(180deg,#5B3FA8 0%,#9C5CC4 45%,#E68A93 80%,#3A2A6A 100%)')}}}
.hero-banner{{border:1px solid rgba(255,255,255,.3);border-radius:26px;box-shadow:0 0 40px rgba(190,140,255,.45),0 30px 60px rgba(20,8,50,.5)}}
.hero-arrow{{background:#FFFFFF;color:#1F1440;border:0;box-shadow:0 10px 24px rgba(10,4,40,.35)}}
.hero-arrow:hover{{background:#EDE3FF;color:#1F1440}}
.hero-nav .dot{{background:rgba(255,255,255,.4)}}
.hero-nav .dot[aria-current="true"]{{background:#FFFFFF}}
.hero-pause{{color:#FFFFFF;border-color:rgba(255,255,255,.5)}}
.game-card{{padding:10px 10px 12px;border-radius:20px;background:linear-gradient(160deg,rgba(150,100,230,.35),rgba(255,255,255,.05));border:1px solid rgba(255,255,255,.22);box-shadow:0 20px 40px rgba(8,2,30,.45)}}
.band{{background:transparent;border:0}}
.band .split,.cta-box,.demo-panel,.contact-grid aside{{border-radius:24px;background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.22);box-shadow:0 20px 40px rgba(8,2,30,.45)}}
.band .split{{margin-block:24px;padding:clamp(28px,4vw,48px)}}
""",
    'peach': CARDS + """
h1,h2{font-weight:400;letter-spacing:.01em}
.page-head h1{font-size:clamp(48px,8vw,110px);line-height:.9}
.section-head h2,.split h2,.cta-box h2{font-size:clamp(40px,5vw,64px);line-height:.95}
@media (max-width:640px){.split h2,.cta-box h2{font-size:34px}}
.site-header{border-bottom:1.5px solid #3F5A62}
.btn{background:#3F5A62;color:#EADFC8;border-radius:999px}
.btn:hover{background:#2B3E44}
.hero-banner{border:1.5px solid #3F5A62;border-radius:28px}
.hero-arrow{background:#FE8254;color:#2B3E44;border:1.5px solid #3F5A62}
.hero-arrow:hover{background:#FF9B74;color:#2B3E44;border-color:#3F5A62}
.hero-nav .dot[aria-current="true"]{background:#FE8254}
.game-card{padding:10px 10px 12px;border-radius:24px;background:#FE8254;color:#2B3E44;border:1.5px solid #3F5A62}
.game-card:nth-child(even){background:#3F5A62;color:#EADFC8}
.band{background:transparent;border:0;text-align:left}
.cta-box,.demo-panel,.contact-grid aside{border-radius:28px;border:1.5px solid #3F5A62;background:transparent}
.site-footer{border-top:1.5px solid #3F5A62}
""",
    'lavender': CARDS + """
body{background:linear-gradient(160deg,#D8CCF2,#C0AEE8)}
.site-header{background:linear-gradient(180deg,#A897EC,#8C77DD);border-bottom:0;color:#FFFFFF;box-shadow:0 10px 24px rgba(110,80,150,.25)}
.nav a:hover,.nav a[aria-current="page"]{color:#FFF1A8}
.btn{background:linear-gradient(180deg,#9F86F2,#7457D6);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -3px 0 rgba(50,20,120,.25),0 8px 16px rgba(100,70,200,.35)}
.hero-banner{border:10px solid #FFF9F6;border-radius:32px;box-shadow:0 18px 36px rgba(110,80,150,.3)}
.hero-arrow{background:#FFFFFF;color:#6A4FD0;border:0;box-shadow:inset 0 -3px 6px rgba(110,80,150,.15),0 8px 16px rgba(110,80,150,.3)}
.hero-arrow:hover{background:#F4EEFF;color:#5A3FC0}
.hero-nav .dot[aria-current="true"]{background:#7457D6}
.game-card{padding:10px 10px 12px;border-radius:22px;background:#F1EAFC;color:#2E2A4F;box-shadow:inset 0 2px 0 rgba(255,255,255,.8),inset 0 -4px 8px rgba(110,80,150,.12),0 10px 20px rgba(110,80,150,.2)}
.game-card:nth-child(4n+2){background:#FDE7E6}
.game-card:nth-child(4n+3){background:#FFF6DD}
.game-card:nth-child(4n+4){background:#E8EEFB}
.band{background:transparent;border:0}
.band .split,.cta-box,.demo-panel,.contact-grid aside{border-radius:26px;background:#FFF9F6;border:0;box-shadow:inset 0 2px 0 #FFFFFF,0 12px 24px rgba(110,80,150,.2)}
.band .split{margin-block:24px;padding:clamp(28px,4vw,48px)}
.site-footer{background:#8C77DD;color:#FFFFFF;border-top:0}
.site-footer p,.site-footer .footer-nav a{color:inherit}
""",
}


# Styles that draw the contact page's side box need room inside it.
for _k in ('neon', 'softclay', 'ultraviolet', 'paper', 'dream', 'peach', 'lavender'):
    EXTRA[_k] += '.contact-grid aside{padding:22px 24px}\n'

def scope(key, css):
    """Put html[data-theme="key"] in front of every selector; @media blocks keep their query."""
    out, i = [], 0
    for m in re.finditer(r'@media([^{]+)\{((?:[^{}]*\{[^{}]*\})*)\s*\}', css):
        out.append(scope(key, css[i:m.start()]))
        out.append(f'@media{m.group(1)}{{' + scope(key, m.group(2)) + '}')
        i = m.end()
    if out:
        out.append(scope(key, css[i:]))
        return '\n'.join(x for x in out if x)
    return '\n'.join(', '.join(f'html[data-theme="{key}"] {s.strip()}' for s in sel.split(',')) + '{' + body + '}'
                     for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css))


def theme_block(key, tk):
    return (f'html[data-theme="{key}"]{{--bg:{tk["bg"]};--surface:{tk["surface"]};--surface-2:{tk["surface2"]};'
            f'--line:{tk["line"]};--line-2:{tk["line2"]};--line-3:{tk["line3"]};--text:{tk["text"]};--text-2:{tk["text2"]};'
            f'--muted:{tk["muted"]};--accent:{tk["accent"]};--accent-hover:{tk["accent_hover"]};--on-accent:{tk["on_accent"]};'
            f'--font-head:{tk["head"]};--font-body:{tk["body"]}}}\n' + scope(key, EXTRA[key]))


BASE_CSS = """/* Generated by tools/style_themes.py: the preview styles. Do not edit by hand. */

/* Style bar: the same in every style */
.style-bar{position:relative;z-index:50;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;padding:8px 16px;background:#0A0A0C;color:#F2F2F4;font:600 14px/1.2 Inter,system-ui,sans-serif;letter-spacing:0;text-transform:none}
.style-bar .sb-label{opacity:.8;margin-right:4px}
.style-bar .sb-step{width:36px;height:36px;display:inline-grid;place-items:center;border-radius:50%;border:1px solid #3A3A40;background:#1C1C21;color:#FFFFFF;cursor:pointer}
.style-bar .sb-step:hover{background:#2A2A31}
.style-bar .sb-select{height:36px;min-width:200px;border-radius:999px;border:1px solid #3A3A40;background:#1C1C21;color:#FFFFFF;font:inherit;padding:0 14px;cursor:pointer}
.style-bar button:focus-visible,.style-bar select:focus-visible{outline:2px solid #8FBBFF;outline-offset:2px}
@media (max-width: 520px){.style-bar{flex-wrap:nowrap;gap:6px;padding:8px 10px}.style-bar .sb-label{display:none}.style-bar .sb-select{min-width:0;width:100%;max-width:220px}}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""


def themes_css():
    blocks = [BASE_CSS] + [f'/* {t["label"]} */\n' + theme_block(t['key'], TOKENS[t['key']]) for t in THEMES[1:]]
    return '\n\n'.join(blocks) + '\n'
