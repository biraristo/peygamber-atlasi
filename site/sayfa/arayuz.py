import re
from ortam import S,C
f=C+'index.html';h=open(S+'sayfa/temel.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
def rx(p,b):
    global h
    h,n=re.subn(p,lambda m:b,h,flags=re.S);assert n==1,(n,p[:80])
# ---- CSS
rx(r'header\{position:relative.*?header p\{[^}]*\}\n','''header{position:relative;color:#fff;height:100svh;min-height:660px;overflow:hidden;background:#171b38}
header>svg{position:absolute;inset:0;width:100%;height:100%}.shn.yatay{display:none}@media(min-width:700px) and (min-aspect-ratio:9/10){.shn.dik{display:none}.shn.yatay{display:block}}
.ciz{stroke-dasharray:1;animation:ciz 4.2s .5s cubic-bezier(.45,.05,.4,1) both}@keyframes ciz{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.nur{transform-box:fill-box;transform-origin:center;animation:nur 1.6s ease-out both,nefes 6s 1.6s ease-in-out infinite}@keyframes nur{from{opacity:0;transform:scale(.2)}}@keyframes nefes{50%{opacity:.72;transform:scale(.93)}}
.kp{animation:kirp 6s ease-in-out infinite}@keyframes kirp{50%{opacity:.12}}@media (prefers-reduced-motion:reduce){.ciz,.nur,.kp{animation:none}}
.basla{min-height:50px;padding:10px 28px;margin-top:22px;border:0;border-radius:25px;background:#ffd166;color:#1d1a26;font-weight:600;font-size:17px}.basla:hover{background:#ffdd8c}
.sekme{transition:background .3s,color .3s}.kapakta .sekme{background:#12162ed9;border-top-color:#ffffff26}.kapakta .sekme button{color:#ffffffd0}.kapakta .sekme button[aria-current]{color:#fff}.kapakta .sekme button[aria-current] svg{color:#1d1a26}
.icerik{position:relative;background:#171b38;color:#fff;padding:0 16px 64px}.icerik::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:4px;margin-left:-2px;background:#fff}
.ick{position:relative;max-width:1000px;margin:auto;padding-top:56px;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}.ick>div{grid-column:1/-1;background:#171b38;text-align:center;padding:14px 0 18px}.ick>div p{font-weight:300;margin:8px auto 0;max-width:32em;text-wrap:balance}
.kapi{grid-column:span 2;position:relative;overflow:hidden;min-height:190px;border:0;border-radius:18px;padding:18px;text-align:left;color:#fff;background:var(--f);display:flex;flex-direction:column;justify-content:flex-end;line-height:1.35}.kapi b{font-size:21px;font-weight:600;line-height:1.2}.kapi span{font-size:14.5px;font-weight:400;margin-top:6px;text-wrap:pretty}.kapi:hover b{text-decoration:underline;text-underline-offset:4px}
.kapi.hrk{grid-column:1/-1;min-height:300px;padding:0;background:#c9b083}.kapi.hrk img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}.kapi.hrk>div{position:relative;background:#fffdf9;color:var(--ink);padding:14px 18px;margin:14px;border-radius:12px;max-width:440px;display:flex;flex-direction:column}
.kapi.kuc{min-height:0;grid-column:span 3;background:none;border:1.5px solid #ffffff70;background:#171b38;justify-content:flex-start}.kapi.kuc b{font-size:17px}
@media(max-width:700px){.kapi{grid-column:span 3;padding:16px;min-height:170px}.kapi b{font-size:18px}.kapi.hrk{min-height:320px}.icerik{padding:0 12px 48px}}
@media(max-width:350px){.kapi,.kapi.kuc{grid-column:1/-1;min-height:120px}}
header div{position:relative;max-width:1120px;margin:auto;padding:clamp(28px,5vw,56px) 20px 0;text-align:center}
h1{font-size:clamp(31px,5.4vw,52px);line-height:1.1;font-weight:600;text-wrap:balance;max-width:15em;margin:auto}
header p{max-width:35em;margin:16px auto 0;font-size:17px;font-weight:300;text-wrap:balance}
''')
rx(r'nav\{position:sticky.*?\n\.suz\{[^}]*\}\n','''.dn{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--line)}
.dn ul{max-width:1120px;margin:auto;display:flex;overflow-x:auto;padding:4px 8px;scrollbar-width:none}.dn ul::-webkit-scrollbar{display:none}
.dn li{flex:none}.dn button{height:44px;padding:0 12px;border:0;background:none;color:var(--soft);white-space:nowrap;font-size:14px;border-radius:8px}
.dn button[aria-current]{color:var(--ink);font-weight:600;background:#efe9dd}
.ayar{background:#171b38;color:#fff;padding:20px 16px 4px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center;align-items:center}
.sec2{display:inline-flex;border:1.5px solid #ffffff90;border-radius:24px;padding:3px}.sec2 button{min-height:44px;padding:0 18px;border:0;border-radius:21px;background:none;font-weight:500;font-size:15px}.sec2 button[aria-pressed=true]{background:#ffd166;color:var(--ink)}
[hidden]{display:none!important}
.sec2.koyu{border-color:#857d70}
.sekme{position:fixed;z-index:7;left:0;right:0;bottom:0;display:flex;background:var(--paper);border-top:1px solid var(--line);padding:4px 4px max(4px,env(safe-area-inset-bottom))}
.sekme button{flex:1;min-height:52px;padding:4px 2px;border:0;border-radius:12px;background:none;color:var(--soft);font-size:12px;font-weight:500;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.sekme svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.sekme button[aria-current]{color:var(--ink)}.sekme button[aria-current] svg{background:#ffd166;border-radius:14px;padding:2px 14px;width:52px;height:28px}
.sv{display:inline-flex;align-items:center;gap:6px;font-size:13.5px;font-weight:500;white-space:nowrap;line-height:1.3}.sv svg{width:16px;height:16px;flex:none}
.k .sv{margin-top:10px;color:var(--soft);font-weight:400;font-size:13px;display:inline-flex}
li.aradaki{position:relative;z-index:1;text-align:center;padding:8px 0}
li.aradaki button{min-height:44px;padding:8px 18px;border-radius:22px;border:1.5px solid #ffffff90;background:var(--c);color:#fff;font-size:14.5px}li.aradaki button:hover{border-color:#fff}
.anlat{position:relative;max-width:760px;margin:36px auto 0;padding:0 20px;text-align:center}.anlat h3{font-size:19px;font-weight:600}.anlat p{font-weight:300;font-size:15px;margin-top:4px}
.anlat div{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:14px}.anlat button{min-height:44px;padding:6px 16px;border-radius:22px;border:1.5px solid #ffffff90;background:none;color:#fff}
.donum{font-size:18px;line-height:1.45;font-weight:500;text-wrap:pretty}.p .donum+h4{margin-top:20px}
details{margin-top:18px;border-top:1px solid var(--line)}summary{min-height:48px;display:flex;align-items:center;gap:8px;cursor:pointer;font-weight:600;list-style:none}summary::-webkit-details-marker{display:none}summary::before{content:"";width:9px;height:9px;border-right:2px solid;border-bottom:2px solid;transform:rotate(-45deg);margin:0 4px;transition:transform .15s}details[open]>summary::before{transform:rotate(45deg)}
.ack{min-height:100dvh;background:var(--paper);padding-bottom:110px}
.ikili{max-width:1180px;margin:auto}
.yb{padding:28px 20px 8px;max-width:760px;margin:auto}.yb h2,.yb h3{line-height:1.15}.yb p{margin-top:10px;text-wrap:pretty}.yb .not{color:var(--soft);font-size:14.5px}
.pl{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:12px;padding:16px 20px;max-width:1120px;margin:auto}
.pl button{min-height:84px;text-align:left;border:1.5px solid var(--line);border-radius:16px;background:#fff;padding:14px 16px}.pl button:hover{border-color:#857d70}.pl b{display:block;font-size:18px;font-weight:600;line-height:1.25}.pl span{display:block;font-size:14px;color:var(--soft);margin-top:2px}
.sr{display:flex;gap:3px;height:8px;margin-top:12px}.sr i{border-radius:4px;background:var(--f);min-width:4px}
.evr{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:20px}.evr div{border-top:6px solid var(--f);padding-top:6px;font-size:12.5px;line-height:1.3;color:var(--soft)}.evr b{display:block;font-size:19px;color:var(--ink);font-weight:600}.evr .bosl{border-top-color:#e4ddcf}
.yol{background:var(--f);color:#fff;padding:32px 0 40px}.yol>h3{max-width:760px;margin:auto;padding:0 20px 0 52px;font-size:23px;font-weight:600;line-height:1.2}
.yol>ol{position:relative;max-width:760px;margin:auto;padding:16px 16px 0 52px}.yol>ol::before{content:"";position:absolute;left:28px;top:0;bottom:-40px;width:4px;background:#fff}.yol.son>ol::before{bottom:0}
.yol li{position:relative;margin-top:16px}.yol li::before{content:"";position:absolute;left:-34px;top:20px;width:24px;height:24px;border-radius:50%;background:#ffd166;border:4px solid #fff}.yol li.kisa::before{width:16px;height:16px;left:-30px;background:var(--f);border-width:3px}
.yol li.aradaki{text-align:left}.yol li.aradaki::before{display:none}
.du{background:var(--paper);color:var(--ink);border-radius:16px;padding:20px}.du h4{font-size:19px;font-weight:600;line-height:1.25}.du .rf{font-size:14px;color:var(--soft)}.du h5{margin:18px 0 4px;font-size:15px;font-weight:600}.du p{text-wrap:pretty}
.du .mesaj p+p,.du .mesaj .sv+p{margin-top:12px}.mesaj .sv{margin-top:8px}.du .soz{margin-top:10px}.du .soz .sv{color:var(--soft)}
.olb{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.olb button,.oku{min-height:44px;padding:8px 16px;border:1.5px solid #857d70;border-radius:22px;background:none;text-align:left;font-size:15px}.oku{margin-top:18px;font-weight:500}
.sl{max-width:960px;margin:auto;padding:0 20px}.sl h3{margin:32px 0 4px;font-size:21px;font-weight:600}
.ss{display:grid;grid-template-columns:36px minmax(0,150px) 1fr;gap:12px;align-items:center;width:100%;min-height:52px;padding:6px 0;border:0;border-bottom:1px solid var(--line);background:none;text-align:left}.ss b{font-weight:500}.ss>small{color:var(--soft);font-size:14px;text-align:right}
.cz{position:relative;height:24px;display:block}.cz::before{content:"";position:absolute;left:0;right:0;top:11px;height:2px;background:#e4ddcf}.cz i{position:absolute;top:9px;height:6px;border-radius:3px;background:var(--f);opacity:.45;min-width:6px}.cz u{position:absolute;top:5px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--f)}.cz.gen i{opacity:.9;background:repeating-linear-gradient(90deg,var(--f) 0 6px,transparent 6px 10px)}
.sd{padding:4px 0 22px 48px;border-bottom:1px solid var(--line)}.sd h5{margin:16px 0 4px;font-size:15px;font-weight:600}
.so div{display:flex;justify-content:space-between;gap:12px;padding:6px 0;border-bottom:1px solid var(--line);max-width:460px}.so dt{color:var(--soft)}.bo{margin-top:8px}.bo small{color:var(--soft)}.du .dk{margin-top:14px;padding-left:12px;border-left:3px solid var(--line);font-size:14px;color:var(--soft)}
.lej i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}.lej span{font-size:14px;color:var(--soft)}
.iz{position:relative;height:36px}.iz::before{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:#cfc7b8}.iz i{position:absolute;bottom:0;width:5px;border-radius:2px 2px 0 0;background:var(--f)}
.pl.genis{display:block;max-width:1000px}.pl.genis button{display:grid;grid-template-columns:200px 1fr;gap:16px;align-items:end;width:100%;min-height:58px;border:0;border-radius:0;background:none;padding:8px 0;border-bottom:1px solid var(--line)}.pl.genis button:hover{background:#f4efe5}.pl.genis b{grid-row:1;grid-column:1;font-size:17px}.pl.genis span{grid-row:2;grid-column:1;margin:0;font-size:13px}.pl.genis .iz{grid-row:1/3;grid-column:2}
.ikili.sc .iz{display:none}
.izg{margin-top:28px}.izg h3{font-size:19px;font-weight:600}.izg p{font-size:14.5px;color:var(--soft);margin-top:4px}.kay2{overflow-x:auto;margin:12px -20px 0;padding:0 20px 8px}.kay2 table{border-collapse:collapse;font-size:13px}.kay2 th{position:sticky;left:-20px;background:var(--paper);text-align:left;font-weight:400;line-height:1.25;padding:3px 10px 3px 20px;min-width:172px;max-width:172px;z-index:1}.kay2 td{width:22px;min-width:22px;height:24px;padding:0;text-align:center;border-bottom:1px solid #eee7da}.kay2 td i{display:block;width:14px;height:14px;margin:auto;border-radius:50%;background:var(--f)}.kay2 td i.ilk{background:none;border:4px solid var(--f);width:18px;height:18px}.sno td,.sno th{border:0;color:var(--soft);font-size:11.5px;padding-top:4px}
.ayb{border:0;background:none;padding:10px 0;margin:-10px 0;min-height:44px;font-weight:600;text-decoration:underline;text-decoration-color:#b9ad94;text-underline-offset:4px;text-align:left}header .esr{margin-top:20px}
.muh{margin-top:28px}.muh h3{font-size:19px;font-weight:600}.muh>p{font-size:14.5px;color:var(--soft);margin-top:4px}.mb{margin-top:12px}.mb b{font-size:14px;font-weight:500}.mb div{display:flex;gap:2px;height:30px;margin-top:4px}.mb i{font-style:normal;color:#fff;font-size:13px;font-weight:600;display:flex;align-items:center;justify-content:center;border-radius:4px;min-width:4px;overflow:hidden}
.asl{display:block;min-height:44px;border:0;background:none;padding:0;font-size:14.5px;color:inherit;text-decoration:underline;text-underline-offset:4px}.asm{border-left:3px solid var(--line);padding:4px 14px;margin:0 0 10px;overflow-wrap:anywhere}.asm[dir=rtl]{border-left:0;border-right:3px solid var(--line);font-size:21px;line-height:1.9}
.gls{grid-column:1/-1;color:#1d1a26;border:1.5px solid var(--line);border-radius:18px;background:#fff;padding:14px 18px;text-align:left}.gls small,.gll small{display:block;font-size:14px;color:var(--soft)}.gls b{font-size:18px;font-weight:600}.gls:hover b{text-decoration:underline}.gll{list-style:none;margin:18px 0 0;padding:0}.gll li{padding:16px 0;border-bottom:1px solid var(--line)}.gll b{font-size:18px;font-weight:600}.gll a{display:inline-flex;align-items:center;color:inherit;text-decoration:none}
.yns{position:fixed;z-index:50;left:50%;transform:translateX(-50%);bottom:calc(76px + env(safe-area-inset-bottom));display:flex;align-items:center;gap:12px;background:#171b38;color:#fff;border-radius:26px;padding:6px 6px 6px 20px;white-space:nowrap;box-shadow:0 6px 24px #0005}.yns button{min-height:44px;border:0;border-radius:22px;padding:0 18px;background:#ffd166;color:#1d1a26;font-weight:600}
.dkl{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:14px;margin:22px 0}.dk{min-height:260px;border:0;border-radius:18px;padding:20px;text-align:left;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;background:#132a47 center/cover}.d12{background-image:linear-gradient(#0b1b3333,#0b1b33e6),url(ders-12.svg)!important}.d28{background-image:linear-gradient(#0b26301a,#0b2630eb),url(ders-28.svg)!important}.dk b{font-size:34px;line-height:1.15}.dk span{font-size:17px}.dk em{font-style:normal;font-size:14.5px;margin-top:8px}.dk small{font-size:14.5px}
.dbas{background:#132a47 center/cover;color:#fff;padding:18px 20px 26px}.dbas>div{max-width:1120px;margin:auto}.dbas .dugme{color:#fff;border-color:#fff;margin:0 0 54px;display:block}.dbas small{font-size:14.5px}.dbas h2{font-size:clamp(36px,6vw,60px);line-height:1.1;color:#fff}.dbas p{font-size:18px}
.dgov{max-width:1120px;margin:auto;display:grid;grid-template-columns:270px minmax(0,1fr)}.dgov nav ol{list-style:none;margin:0;padding:20px 12px;position:sticky;top:61px;max-height:calc(100dvh - 61px);overflow:auto}.dgov nav button{width:100%;min-height:52px;text-align:left;border:0;border-radius:10px;background:none;padding:8px 12px}.dgov nav button:hover{background:#f4efe5}.dgov nav [aria-current]{background:#efe9dd}.dgov nav b,.dgov nav span{display:block;line-height:1.3}.dgov nav b{font-weight:600}.dgov nav span{font-size:14px;color:var(--soft)}
.day{padding:20px 0 24px;border-bottom:1px solid var(--line)}.dn{border-left:3px solid #ffd166;padding-left:14px;margin-top:12px}.dn small,.ays .ao small{color:var(--soft);font-size:14px}.drs .apd{margin-top:12px}.soru{background:#fff3cf;border-radius:16px;padding:18px 20px;margin-top:28px}.soru h3{font-size:19px;font-weight:600}.soru p{margin-top:6px;font-size:18px}.ekl{list-style:none;margin:8px 0 0;padding:0}.ekl li{padding:4px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}.ekl a{display:inline-block;padding:9px 0;color:inherit}.ekl span{display:block;font-size:14px;color:var(--soft);padding-bottom:8px}.drs .yan{margin-top:20px}.drs .yan .dugme{max-width:48%}
@media(max-width:820px){.dgov{display:block}.dgov nav{position:sticky;top:0;z-index:3;background:#fffdf9;border-bottom:1px solid var(--line)}.dgov nav ol{position:static;display:flex;gap:6px;overflow-x:auto;padding:8px 12px;max-height:none}.dgov nav li{flex:none}.dgov nav button{max-width:220px}}
.ays h4{margin-top:32px}.ays h5{margin:14px 0 4px;font-size:15px;font-weight:600}.yan{display:flex;justify-content:space-between;gap:8px}.ao{padding:4px 0 16px;border-bottom:1px solid var(--line)}.ao .sat{border:0}.ao p{margin-top:6px}
.dny .dt{display:grid;grid-template-columns:44px 1fr 1fr;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);align-items:start}.dt strong{font-weight:600;padding-top:10px}.dt button{display:block;width:100%;min-height:44px;text-align:left;border:0;background:none;padding:8px 0;font-weight:500;line-height:1.35}.dt small{display:block;font-weight:400;font-size:13px;color:var(--soft)}.dt p{padding-top:10px;font-size:15px;line-height:1.4}
.bant{background:var(--f);color:#fff;border-radius:12px;padding:14px 16px;margin:20px 0 6px}.bant p{font-size:14.5px;margin-top:2px}.bant div{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.bant button{min-height:44px;padding:4px 14px;border-radius:22px;border:1.5px solid #ffffff90;background:none;color:#fff}
.tk{overflow:auto;max-height:78dvh;margin:20px -20px 0;padding:0 20px;border-top:1px solid var(--line)}.tk table{border-collapse:separate;border-spacing:0}.tk th:first-child{position:sticky;left:-20px;background:var(--paper);z-index:1;padding-left:20px;text-align:left;min-width:180px;max-width:220px}.tk thead th{position:sticky;top:0;background:var(--paper);z-index:2;font-size:12.5px;font-weight:500;padding:8px 6px;vertical-align:bottom}.tk thead th:first-child{z-index:3}.tk td,.tk tbody th{border-bottom:1px solid #eee7da}.tk td{text-align:center;min-width:58px}.tk td i{display:inline-block;width:16px;height:16px;border-radius:50%;vertical-align:middle}.tk button{min-height:44px;border:0;background:none;text-align:left;font-size:14.5px;line-height:1.3;padding:6px 8px 6px 0}
.ays [lang=ar]{font:400 clamp(25px,2.8vw,32px)/2.15 "Amiri Quran","Scheherazade New",serif;direction:rtl;text-align:right;margin:8px 0}
.k .es2{display:block;margin-top:6px}
.ap{padding:20px 0;border-top:1px solid var(--line)}.ap h4,.p .ap h4{font-size:18px;font-weight:600;margin:0 0 6px}.ap h5,.du .ap h5{margin:14px 0 2px;font-size:14.5px;font-weight:600}.kr{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:4px}.kr>div+div{border-left:3px solid #ffd166;padding-left:16px}.apd>summary{font-weight:600}
@media(max-width:560px){.kr{grid-template-columns:1fr;gap:4px}.kr>div+div{padding-left:12px}}
.mim .zn{list-style:none;margin:28px 0 0;padding:0;position:relative}.zn::before{content:"";position:absolute;left:10px;top:12px;bottom:12px;width:4px;background:#e4ddcf}.zn>li{position:relative;padding:0 0 32px 44px}.zn>li::before{content:"";position:absolute;left:1px;top:5px;width:22px;height:22px;border-radius:50%;background:var(--paper);border:4px solid #857d70}.zn>li.mrk::before{background:#ffd166;border-color:var(--ink);width:30px;height:30px;left:-3px;top:0}
#ic .zn h3{font-size:19px;line-height:1.25}.zn>li>p{margin-top:4px}.zn .hk{height:240px;border-radius:12px;margin-top:12px}.zn .mesaj{margin-top:12px}.zn .ks{margin-top:4px}.zn blockquote{margin:12px 0 0;padding:14px 16px;background:#f3eee3;border-radius:12px}.zn .buy{background:var(--n);color:#fff;border-radius:16px;padding:20px;margin-top:12px}.zn .buy strong{font-size:21px;font-weight:600;line-height:1.25;display:block}.zn .buy p{margin-top:8px}
[data-kt]{margin-top:22px}.olb [data-kt]{margin-top:0}.ks b a{color:inherit}.ks b a,.ap .ks b a{display:inline-block;padding:11px 0;min-height:44px}.kr h5,.du .kr h5{margin-top:0}.kr p,.yb .kr p{margin-top:2px}.dol{width:100%;border-collapse:collapse;margin-top:12px}.dol td{padding:11px 0;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.35}.dol td:last-child{text-align:right;color:var(--soft);font-size:14px;padding-left:12px}.dol b{font-weight:500}
.esy h4{font-size:19px;margin-top:28px}.ort{font-size:17px;line-height:1.6}.sor{background:#f5efe2;border-radius:14px;padding:14px 16px;margin-top:10px}.sor h5{margin:0 0 4px;font-size:16px;font-weight:600}.sor dl{margin:0;display:block}.sor dl>div{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:12px;padding:8px 0;border-top:1px solid #e0d6c0}.sor dl>div:first-child{border:0}.sor dt{font-weight:600;font-size:15px}.sor dd{margin:0;font-size:14.5px;color:var(--soft)}
.esl{list-style:none;margin:10px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:10px}.esk{border:1px solid var(--line);border-radius:14px;padding:14px 16px;background:#fff;display:flex;flex-direction:column}.esk b{font-weight:600;font-size:16px;line-height:1.3}.esk cite{font-size:14px;color:var(--soft);font-style:italic}.esk cite a{display:inline-block;min-height:44px;padding:4px 0;color:inherit;font-style:normal}[data-kt] h4{font-size:19px;margin-top:28px}.esk p{margin-top:8px}@media(max-width:820px){.y{padding:0 5px}}.p .esk small,.esk small{margin:auto 0 0;padding-top:10px;font-size:13px;color:var(--soft)}.esk .ozg{font-size:14.5px;border-left:3px solid #ffd166;padding-left:10px}.esl+details{border:0;margin-top:6px}
.dgr{font-size:14px;line-height:1.55;color:var(--soft);margin-top:16px}.dgr b{color:var(--ink);font-weight:500}.p .dgr small{display:inline;font-size:12.5px;margin:0}
.zse{margin:12px 0 4px;display:flex;flex-wrap:wrap;justify-content:space-between;font-size:12.5px;color:var(--soft)}.zse div{position:relative;width:100%;height:18px;border-bottom:2px solid #d9cfba;margin-bottom:4px}.zse i{position:absolute;bottom:0;width:3px;height:16px;margin-left:-1px;background:var(--c);border-radius:2px 2px 0 0}
.aps{padding-bottom:110px}.aps h3{font-size:18px;font-weight:600;margin-top:20px}.aps ul:not(.ks){margin:6px 0 0;padding-left:20px;list-style:disc}.aps ul:not(.ks) li{margin-top:4px}
.tan{margin-top:12px}.es{padding:12px 0;border-top:1px solid var(--line)}.es h6{margin:0;font-size:15px;font-weight:600;line-height:1.35}.es cite{font-style:italic;font-weight:500}.es small,.ks small{color:var(--soft);font-weight:400;font-size:13px}.es p{margin-top:6px}.es details{margin-top:4px;border:0}.kars{color:#8a3b3a;font-weight:600}
.ks{list-style:none;margin:6px 0 0}.ks li{padding:8px 0;border-bottom:1px solid var(--line)}.ks li::before,.ks li::after{display:none}.ks b{font-weight:600}.ks p{margin-top:2px}.ks details{margin-top:4px;border:0}.p h5{margin:14px 0 0;font-size:15px;font-weight:600}.fark{background:#fff3cf;border-radius:8px;padding:8px 10px;margin-top:6px!important}
@media(min-width:821px){.ks.iki{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}}
.ky{padding:12px 0;border-bottom:1px solid var(--line)}.ky b,.ky span{display:block}.ky b{font-weight:600}.ky a{color:inherit}.ky span{font-size:14px;color:var(--soft)}.olb [aria-pressed=true]{background:var(--ink);color:#fff}
.yy{margin:24px 0 8px}.yy div{display:flex;align-items:flex-end;gap:3px;height:160px}.yy i{flex:1;font-style:normal;text-align:center;display:flex;flex-direction:column;justify-content:flex-end}.yy b{font-size:13px;font-weight:600}.yy u{display:block;background:#4a3f75;border-radius:4px 4px 0 0}.yy small{font-size:12px;color:var(--soft);border-top:1px solid #857d70}.yy figcaption{font-size:14px;color:var(--soft);margin-top:6px}
.ayar .esr,header .esr{min-height:44px;padding:8px 20px;border-radius:22px;border:1.5px solid #ffffff90;background:#171b3880;color:#fff}
.lej{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:14px}
''')
rx(r'\n#cubuk\{.*?#atlas\[open\][^\n]*\n\.ust\{[^\n]*\n\.ust button[^\n]*\n#ic\{[^}]*\}','\n#ic{display:flex;flex-direction:column;background:var(--paper);min-height:100dvh}#ic.hrt{height:calc(100dvh - 61px);min-height:0}')
r('.pad{padding:18px 20px 40px;','.pad{padding:24px 20px 110px;')
r('#atlas{height:100dvh;border-radius:0}','');r('.ust button{padding:0 11px}','');r('.ha select{width:150px;margin-left:0}footer{padding-bottom:110px}','.ha select{width:150px;margin-left:0}footer{padding-bottom:120px}')
r(''' nav>div{display:block;padding:4px 8px 8px}.suz{margin-top:2px}.suz select{flex:1;width:0}
 html{scroll-padding-top:122px}''',' html{scroll-padding-top:62px}')
r('html{scroll-padding-top:84px;','html{scroll-padding-top:120px;')
r('.acik>.k{position:sticky;top:84px}','.acik>.k{position:sticky;top:126px}')
r('@media(prefers-reduced-motion','''@media(min-width:821px){
 .sekme{position:sticky;top:0;bottom:auto;border-top:0;border-bottom:1px solid var(--line);justify-content:center;padding:6px 12px;gap:4px}
 .sekme button{flex:none;flex-direction:row;gap:8px;min-height:48px;padding:0 18px;font-size:15px}.sekme svg{width:22px;height:22px}.sekme button[aria-current]{background:#ffd166}.sekme button[aria-current] svg{background:none;padding:0;width:22px;height:22px}
 .dn{top:61px}
 .ikili.sc{display:grid;grid-template-columns:270px minmax(0,1fr)}.ikili.sc .pl{position:sticky;top:61px;display:block;height:calc(100dvh - 61px);overflow:auto;padding:16px 12px;border-right:1px solid var(--line);width:100%}
 .ikili.sc .pl button{display:block;width:100%;min-height:52px;border:0;border-radius:10px;background:none;padding:8px 12px}.ikili.sc .pl button:hover{background:#f4efe5}.ikili.sc .pl button[aria-current]{background:#efe9dd}.ikili.sc .pl b{font-size:16px}.ikili.sc .pl .sr{display:none}
 .geri{display:none}#ic,.ack{padding-bottom:0}footer{padding-bottom:64px}
}
@media(max-width:820px){.pl.genis button{grid-template-columns:104px 1fr;gap:10px}.pl.genis b{font-size:15.5px}.ikili.sc .pl{display:none}.ss{grid-template-columns:28px minmax(0,104px) 1fr;gap:10px}.ss>small{font-size:13px}.sd{padding-left:0}#ic.hrt{height:calc(100dvh - 61px - env(safe-area-inset-bottom))}.yol>ol{padding-left:44px;padding-right:12px}.yol>ol::before{left:20px}.yol>h3{padding-left:44px}.du{padding:16px}}
@media(prefers-reduced-motion''')
r('İniş sıralamaları bu surenin yeri konusunda birbirinden çok ayrılıyor.</p>`:""):""}','İniş sıralamaları bu surenin yeri konusunda birbirinden çok ayrılıyor.</p>`:"")+(o.bl?.length?`<details><summary>Bu ayetler ayrı mı indi?</summary>${o.bl.map(x=>`<p>${esc(x)}</p>`).join("")}</details>`:"")+`<button class="oku" data-sure="${o.id.slice(1)}">Surenin yerini gör</button>`:""}')
r(' else if(b.dataset.h)atlas("harita",b.dataset.h);',' else if(b.dataset.h)atlas("harita",b.dataset.h);\n else if(b.dataset.sure)goster("sure",b.dataset.sure);')
# ---- HTML
IK={'hayat':'<path d="M12 3v18"/><circle cx="12" cy="7" r="2.2"/><circle cx="12" cy="16" r="2.2"/><path d="M15 7h5M4 16h5"/>','yol':'<path d="M5 20c0-6 14-5 14-10.500C19 5 12 6 12 4"/><circle cx="5" cy="20" r="1.500"/><circle cx="12" cy="4" r="1.500"/><path d="M19 9.500h.01"/>','sure':'<path d="M12 6.500C10 5 7 4.500 3.500 5v13c3.500-.5 6.500 0 8.500 1.500 2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500v13"/>','harita':'<path d="M12 21c4-5 6.500-8 6.500-11.500a6.500 6.500 0 0 0-13 0C5.500 13 8 16 12 21z"/><circle cx="12" cy="9.500" r="2.300"/>','ara':'<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>'}
r('</head><body>\n<header>','</head><body>\n<nav class="sekme" aria-label="Atlasın bölümleri">'+''.join(f'<button data-v="{v}"><svg viewBox="0 0 24 24" aria-hidden="true">{IK[v]}</svg>{a}</button>' for v,a in (('hayat','Hayatı'),('yol','Peygamberler'),('sure','Sureler'),('harita','Harita'),('ara','Ara')))+'</nav>\n<div id="hayat">\n<header>')
r('Doğumundan vefatına başından geçenler, o olaylar için inen ayetler ve ona anlatılan peygamberler. Bir olaya dokunun, olayı ve ayetlerini okuyun.','Dönüm noktalarından başlayın. Aradaki olayları, her olayın ayetlerini ve ona örnek verilen peygamberleri açarak ilerleyin.</p><button class="esr" data-kay>Bakılan @@N@@ eser ve yayın</button><p hidden>')
rx(r'<nav aria-label="Dönemler">.*?</nav>','<nav class="dn" aria-label="Dönemler"><ul id="donem"></ul></nav>\n<div class="ayar"><div class="sec2" role="group" aria-label="Görünüm"><button data-m="ana" aria-pressed="true">Dönüm noktaları</button><button data-m="hepsi" aria-pressed="false">Bütün olaylar</button></div><select id="tur" aria-label="Olay türü seç" style="color:var(--ink)"></select><button class="esr" data-dny>Aynı yıllarda dünyada</button></div>')
rx(r'<div id="cubuk".*?</dialog>','')
r('</div></footer>','</div><button class="dugme" data-kay>Bütün eserleri görün</button></footer>\n</div>\n<div id="yol" class="ack" hidden></div><div id="sure" class="ack" hidden></div><div id="ic" hidden></div>')
r('<div><h3>Ayet bağları</h3><p>','<div><h3>Güven işareti</h3><p>Her bağın yanında bir halka var. “Ayette açık”: sözü ayetin kendisi söylüyor. “Güçlü”: olay için en az iki tefsir rivayet aktarıyor ve başka bir olay öne sürülmüyor, kıssa için dayanak sağlam bulundu. “Orta”: tek rivayete ya da yaygın bir tefsir yorumuna dayanıyor. “Zayıf”: dayanağı az. “Tartışmalı”: rivayetler başka olaylar da anlatıyor. “Konusu yakın”: ayet bu olay için inmemiştir.</p></div>\n<div><h3>Ayet bağları</h3><p>')
rx(r'Her ayetin yanında olayla ilgisini bir cümleyle yazdık\. .*?Rivayetleri beş tefsirde','Her ayetin yanında olayla ilgisini bir cümleyle yazdık. Rivayetleri beş tefsirde')
r('<div><h3>Etiketler</h3><p>','<div><h3>Dönüm noktaları</h3><p>Hangi olayın dönüm noktası sayılacağını biz seçtik. Seçim bir yorumdur, “Bütün olaylar” görünümünde hiçbir olay eksik değildir.</p></div>\n<div><h3>Etiketler</h3><p>')
# ---- JS
r('let acik=null;const suz={tur:"",kisi:""};','''const SV={a:["Ayette açık",1],g:["Güçlü",.75],o:["Orta",.5],z:["Zayıf",.25],t:["Tartışmalı",-1],y:["Konusu yakın",0]},GS={yuksek:"g",orta:"o",dusuk:"z"};
const sv=(k,ek="")=>`<span class="sv"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" stroke-width="1.600"${k=="y"?' stroke-dasharray="2.200 2.200"':""}/>${SV[k][1]>0?`<circle cx="8" cy="8" r="2.500" fill="none" stroke="currentColor" stroke-width="5" stroke-dasharray="${SV[k][1]*15.708} 15.708" transform="rotate(-90 8 8)"/>`:SV[k][1]<0?'<path d="M8 1v14" stroke="currentColor" stroke-width="1.600"/><path d="M8 1a7 7 0 0 1 0 14" fill="currentColor" opacity=".35"/>':""}</svg>${ek}${SV[k][0]}</span>`;
const ks=(u,d)=>u=="yuksek"&&d=="ayette-acik"?"a":GS[u]||"z";
const as=(a,o)=>a[5]=="V"?"t":a[5]=="Y"?"y":a[5]=="K"?(x=>x?ks(x.u,x.d):null)(o.var.flatMap(v=>v[1]).find(x=>x.n==a[0]&&x.b==a[1]&&x.e==a[2]&&GUV[x.u])):a[3]=="A"?"a":a[3]=="R"&&a[4]>1?"g":"o";
const eniyi=o=>{if(o.tur=="K")return o.gu?ks(...o.gu):null;const l=o.ay.map(a=>as(a,o)).filter(Boolean);return[..."agozty"].find(k=>l.includes(k))};
let acik=null,mod="ana";const suz={tur:""},ACK=new Set;''')
r('${adlar(o)}${etiket(o)}</button>','${adlar(o)}${etiket(o)}${(k=>k&&k!="y"?sv(k,"Bağ: "):"")(eniyi(o))}${(n=>n>1?`<span class="sv es2">${n} eserde geçiyor</span>`:"")(o.tur=="K"?o.es:o.en)}</button>')
r('''+kart(o,j++)).join("")}</ol></section>`}).join("");''','''+kart(o,j++)).join("")}</ol>${ANLAT(e[0])}</section>`}).join("");''')
r('$("ana").innerHTML=E.map','''const ANLAT=ev=>{const m={};V.olay.forEach(o=>{if(o.evre==ev&&o.tur=="K")o.var.forEach(x=>m[x[0]]=(m[x[0]]||0)+1)});const l=Object.keys(m).sort((a,b)=>m[b]-m[a]).slice(0,9);return l.length>2?`<div class="anlat"><h3>Bu yıllarda ona anlatılanlar</h3><p>Bir ada dokunun, kıssası iniş sırasıyla açılsın.</p><div>${l.map(p=>`<button data-yol="${p}">${esc(ad(p))}</button>`).join("")}</div></div>`:""};
$("ana").innerHTML=E.map''')
rx(r'\$\("donem"\)\.innerHTML=.*?\n','''$("donem").innerHTML=E.map(e=>`<li><button data-ev="${e[0]}">${e[2]?e[2].split("-")[0]+" "+({once:"Öncesi",baslangic:"Vahiy",baski:"Baskı",kayip:"Göç",medine1:"Medine",medine2:"Barış"})[e[0]]:"Yılı bilinmeyen"}</button></li>`).join("");\n''')
rx(r'const kisiler=o=>.*?\$\("tur"\)\.innerHTML','''const ts={};V.olay.forEach(o=>{ts[o.tur]=(ts[o.tur]||0)+1;if(o.h)ts.H=(ts.H||0)+1});
$("tur").innerHTML''')
r('${s?`<em>${SINIF[s]}</em>`:""}','${g?sv(g):""}');r('<figcaption><b>${esc(ref(n,b,e))}</b>','<figcaption><button class="ayb" data-ayb="${n}:${b}">${esc(ref(n,b,e))}</button>');r('PARCA=[2,4,6,9,13,18,23,30,43,114]','PARCA=[2,3,4,5,6,7,9,11,14,16,18,20,22,25,28,33,38,43,57,114]');r('const ayet=(n,b,e,k,c,s,t)=>','const ayet=(n,b,e,k,c,s,t,g,tf)=>');r('${BAG(k,c)}</p>','${BAG(k,c)}${tf?.length?": "+tf.map(esc).join(", "):""}</p>')
rx(r'const guc=\(u,d\)=>.*?\n','const guc=(u,d)=>`<span class="guven">${sv(ks(u,d))}<span>${ks(u,d)=="a"?"":DAY[d]||""}</span></span>`;\n')
r("“Hadis var”: Buhârî'de ya da Müslim'de olayı anlatan bir hadis var.","“Hadis var”: Buhârî, Müslim ya da başka bir hadis kitabında olayı anlatan bir hadis var.")
r('.kim{font-size:14px;margin-top:8px}','.kim{font-size:14px;margin-top:8px}.k{overflow-wrap:break-word;min-width:0}')
# panel
r('''<h4>${o.tur=="K"?"O sırada ne oluyordu":"Ne oldu"}</h4><p>${esc(o.anl)}</p>''','''${o.an?`<p class="donum">${esc(o.an)}</p>`:""}${o.bz=="tek"?`<p class="not">Bu olay tek bir habere dayanıyor${o.bk?": "+esc(o.bk):""}.</p>`:o.bz?`<p class="fark">${o.bz=="zayif"?"Bu anlatımın dayanağı zayıf. Kesin bilgi diye okunmamalı.":"Bu anlatım tartışmalı. Kaynakların ayrıldığı yerler aşağıda."}</p>`:""}<h4>${o.tur=="K"?"O sırada ne oluyordu":"Ne oldu"}</h4><p>${esc(o.anl)}</p>''')
r('''<p class="kay">${o.dn?`Bu anlatımı ${esc(o.dn)} metniyle karşılaştırdık.`:"Bu anlatımı henüz bir kaynak metniyle karşılaştıramadık."}</p>`:""}<p class="neden"><b>Neden burada?</b> ${esc(o.nb)}</p>${o.tn?`<h4>Tarihi tartışmalı</h4><p>${esc(o.tn)}</p>`:""}${o.tur!="K"?`<p class="kay">${kaynak(o)}</p>${o.ki''','''`:""}${o.tur!="K"?`${o.ki''')
r('${o.ay.map(a=>ayet(...a)).join("")}</div>`:""}${hadis(o)}${grup(o,"var")}${grup(o,"yok")}${bas(o)}${zinc(o)}</div>`;','''${o.ay.map(a=>ayet(a[0],a[1],a[2],a[3],a[4],a[5],a[6],a[5]?as(a,o):null,a[7])).join("")}</div>`:""}${hadis(o)}${grup(o,"var")}${eserler(o)}${o.hy?`<p class="dgr">${o.hy==1?"Bu olay hadis ve tefsir kitaplarında henüz ayrıca aranmadı. Yukarıda görünmeyen kitaplar onu anlatmıyor demek değildir.":"Hadis ve tefsir kitaplarında arandı, okunan metinlerde karşılığı görülmedi. Bu, hiç geçmiyor demek değildir."}</p>`:""}${bagYaz(o)}${o.kt?`<div data-kt="${o.id}"></div>`:""}${o.tur=="K"&&o.pp?.length?tanikDugme(o.pp,o.id.slice(1),o.es>1?o.es+" eser ne diyor":"Kaynağı ne diyor"):""}
<details><summary>Tarih, sıra ve kaynak</summary><p class="neden"><b>Neden burada?</b> ${esc(o.nb)}</p>${o.tn?`<h4>Tarihi tartışmalı</h4><p>${esc(o.tn)}</p>`:""}${o.tur!="K"?`<p>${o.en?"Kaynaklar yukarıda, eserler bölümünde":kaynak(o)}.${o.dt?` ${o.dn?`Uzun anlatımı ${esc(o.dn)} metniyle karşılaştırdık.`:"Uzun anlatımı henüz bir kaynak metniyle karşılaştıramadık."}`:""}</p>`:""}${bas(o)}</details>
${o.yok.length?`<details><summary>Kanıtı yetmeyen öneriler</summary>${grup(o,"yok")}</details>`:""}${zinc(o)}</div>`;''')
r('return l.length?','return l.length?',2) if False else None
r('''${o[t].map(([p])=>`<button data-t="${t}" data-p="${p}" aria-expanded="false">${esc(ad(p))}</button>`).join("")}</div>''','''${o[t].map(([p])=>`<button data-t="${t}" data-p="${p}" aria-expanded="false">${esc(ad(p))}</button>`).join("")}</div>''')
r('''d.innerHTML=detay(o[b.dataset.t].find(x=>x[0]==b.dataset.p)[1],o);''','''d.innerHTML=detay(o[b.dataset.t].find(x=>x[0]==b.dataset.p)[1],o)+`<button class="oku" data-yol="${b.dataset.p}">${esc(ad(b.dataset.p))} kıssasını baştan izle</button>`;''')
r(''';doldur(li);
 if(suz.kisi){const b=li.querySelector(`[data-p="${suz.kisi}"]`);b&&kisi(b)}};''',';doldur(li);eserDoldur(li)};')
rx(r'const git=id=>\{.*?\n','''const ust=()=>innerWidth>820?122:62;
const git=id=>{goster("hayat");const li=$("o-"+id);if(li.hidden){if(suz.tur){suz.tur="";$("tur").value=""}if(mod=="ana"&&li.dataset.g)ACK.add(li.dataset.g);uygula()}kapat();ac(id);scrollTo({top:li.getBoundingClientRect().top+scrollY-ust(),behavior:"instant"});li.querySelector(".k").focus({preventScroll:true})};
''')
r('''else if(b.dataset.k)atlas("kisi",b.dataset.k);''','''else if(b.dataset.k)atlas("kisi",b.dataset.k);
 else if(b.dataset.yol)goster("yol",b.dataset.yol);
 else if(b.dataset.ar)sabit(b,()=>{ACK.has(b.dataset.ar)?ACK.delete(b.dataset.ar):ACK.add(b.dataset.ar);uygula(1)});''')
rx(r'const uygula=\(\)=>\{kapat\(\);.*?uygula\(\)\}\);\n','''// ana görünümde dönüm noktaları arasındaki olayları grupla
{let g=0;E.forEach(v=>{let gr=[];const bitir=l=>{if(!gr.length)return;g++;const nk=gr.filter(o=>o.tur=="K").length,no=gr.length-nk;gr.forEach(o=>$("o-"+o.id).dataset.g=g);const x=gr[0],ilk=$("o-"+x.id);
  ilk.insertAdjacentHTML("beforebegin",`<li class="aradaki"><button data-ar="${g}" aria-expanded="false" data-ad="${gr.length==1?esc(x.ad):[no?no+" olay":"",nk?nk+" kıssa":""].filter(Boolean).join(" ve ")}"${gr.length==1?" data-tek":""}></button></li>`);gr=[]};
 V.olay.filter(o=>o.evre==v[0]).forEach(o=>{if(o.an)bitir();else gr.push(o)});bitir()})}
const uygula=k=>{k||kapat();if(acik&&mod=="ana"&&!O.get(acik).an&&!ACK.has($("o-"+acik).dataset.g))kapat();const ana=mod=="ana"&&!suz.tur;E.forEach(v=>{let n=0,ks=0;V.olay.filter(o=>o.evre==v[0]).forEach(o=>{const li=$("o-"+o.id),g=ana?!!o.an||ACK.has(li.dataset.g):!suz.tur||(suz.tur=="H"?o.h:o.tur==suz.tur);li.hidden=!g;if(g){li.classList.toggle("sag",n++%2==1);ks+=o.tur=="K"}});
  const s=$(v[0]),bos=!n&&!s.querySelector(".aradaki");s.hidden=ana?bos:!n;const a=s.querySelector(".ara");if(a)a.hidden=ana||!ks});
 document.querySelectorAll("#ana .aradaki").forEach(l=>{const b=l.firstChild,ac=ACK.has(b.dataset.ar);l.hidden=!ana;b.setAttribute("aria-expanded",ac);b.textContent=(ac?"Gizle: ":"tek"in b.dataset?"":"Aradaki ")+b.dataset.ad});
 document.querySelectorAll("[data-m]").forEach(b=>b.setAttribute("aria-pressed",(b.dataset.m=="ana")==(mod=="ana")&&(!suz.tur||b.dataset.m!="ana")));
 $("bos").hidden=!!document.querySelector("li.o:not([hidden])")||ana};
$("tur").addEventListener("change",e=>{suz.tur=e.target.value;if(suz.tur)mod="hepsi";uygula()});
document.querySelector(".sec2").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;mod=b.dataset.m;if(mod=="ana"){suz.tur="";$("tur").value=""}uygula()});
$("donem").addEventListener("click",e=>{const b=e.target.closest("button");if(b)scrollTo({top:$(b.dataset.ev).getBoundingClientRect().top+scrollY-ust()+4})});
''')
r('Bu iki seçime uyan olay yok. Birini değiştirin.</p>\');','Bu türde olay yok.</p>\');uygula();')
# atlas görünümleri
r('const D=$("atlas"),ic=$("ic"),','const ic=$("ic"),')
rx(r'function atlas\(a,x\)\{.*?addEventListener\("resize",\(\)=>D\.open&&hciz\(\)\);','''function atlas(a,x){goster(a,x)}
const cizAra=(a,x)=>{ic.classList.toggle("hrt",a=="harita");
 if(a=="ara"){ic.innerHTML=`<div class="pad"><h2 style="margin-bottom:16px">Atlasta ara</h2><input id="q" type="search" aria-label="Atlasta ara" placeholder="Olay, kişi, yer ya da ayet" autocomplete="off"><button class="dugme" data-a="kisi">Kişi dizini: ${KL.length} kişi</button> <button class="dugme" data-a="kaynak">Eserler ve yayınlar</button> <button class="dugme" data-a="tablo">Hangi olayı kim anlatıyor</button> <button class="dugme" data-a="dunya">Aynı yıllarda dünyada</button><div id="sonuc" aria-live="polite"></div></div>`;$("q").value=sorgu;araCiz();if(innerWidth>820)$("q").focus()}
 else if(a=="kisi")kisiCiz(x);else if(a=="kaynak")kaynakCiz();else if(a=="ayet")ayetCiz(x);else if(a=="dunya")dunyaCiz();else if(a=="tablo")tabloCiz();else if(a=="mimari")mimariCiz(x);else if(a=="ders")dersCiz(x);else if(a=="gelisme")gelismeCiz();else harita(x)};
ic.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const d=b.dataset;
 if(d.ayt)goster("ayet",d.ayt);else if(d.th){tabH=d.th=="1";tabloCiz()}else if("yenile"in d){const[v,x]=adres.split("/");adres="";goster(v,x,1)}else if(d.a)goster(d.a);else if("kt"in d){kt=d.kt;const y=scrollY;kaynakCiz().then(()=>scrollTo({top:y,behavior:"instant"}))}else if(d.git)git(d.git);else if(d.k)goster("kisi",d.k);else if(d.yol)goster("yol",d.yol);else if(d.su)goster("sure",d.su);else if("daha"in d){gos+=400;araCiz()}
 else if(d.g){hs.g=d.g;ic.querySelectorAll("[data-g]").forEach(x=>x.setAttribute("aria-pressed",x==b));hciz()}
 else if(d.y){const y=d.y.split("|");hs.s=y[0];ic.querySelectorAll(".ig").forEach(x=>x.setAttribute("aria-pressed",x==b));hliste(y)}});
ic.addEventListener("input",e=>{if(e.target.id=="q"){sorgu=e.target.value;gos=40;araCiz()}});
ic.addEventListener("change",e=>{if(e.target.id=="hd"){hs.d=e.target.value;hciz();hliste(hs.s?[hs.s]:0)}});
addEventListener("resize",()=>gorunum=="harita"&&hciz());
//@@YOL@@''')
r('s.innerHTML=(k.length?`<h4>Kişiler</h4>','const pp=t.length?Object.keys(V.ad).filter(p=>t.every(y=>sade(ad(p)).includes(y))).slice(0,6):[],sr=Object.keys(V.sure).filter(n=>t.every(y=>sade(V.sure[n]).includes(y))).slice(0,6);\n s.innerHTML=(pp.length?`<h4>Peygamberler ve kıssalar</h4>${pp.map(p=>`<button class="sat" data-yol="${p}"><b>${esc(ad(p))}</b><span>Kıssası iniş sırasıyla</span></button>`).join("")}`:"")+(sr.length?`<h4>Sureler</h4>${sr.map(n=>`<button class="sat" data-su="${n}"><b>${esc(V.sure[n])}</b><span>${n}. sure</span></button>`).join("")}`:"")+(k.length?`<h4>Kişiler</h4>')
r('const m=q.trim().match(/^(.+?)[\\s:]+(\\d+)$/);if(m){','const m=ayk(q);if(m){')
r('const bul=q=>{','const ayk=q=>q.trim().replace(/\\s+(suresi|sûresi|sure)(?=[\\s:.])/i,"").replace(/[.]?\\s*ayet[ia]?$/i,"").match(/^(.+?)[\\s:.]+(\\d+)$/);\nconst bul=q=>{')
r('sade([o.yer,o.yil,o.anl','sade([o.yer,/\\d/.test(sorgu)?o.yil:"",o.anl');r('const dizin=()=>DZ??=','const dizin=()=>')
r('?[t.every(x=>a.includes(x))?0:1,o]:0)','?[t.every(x=>a.includes(x))?0:(o.ki||[]).some(k=>{const s=sade(kad(k)+" "+k);return t.every(x=>s.includes(x))})?1:2,o]:0)')
r('const r=bul(q),','const am=ayk(q),an=am&&(+am[1]||+Object.keys(V.sure).find(s=>sade(V.sure[s]).replace(/[^a-z]/g,"")==sade(am[1]).replace(/ suresi/,"").replace(/[^a-z]/g,""))),r=bul(q),');r(' s.innerHTML=(pp.length?',' s.innerHTML=(an&&V.sure[an]?`<h4>Ayet</h4><button class="sat" data-ayt="${an}:${+am[2]}"><b>${esc(V.sure[an])} ${+am[2]}</b><span>Metni, sırası, olayları, kıssası ve kaynakları</span></button>`:"")+(pp.length?')
r(':k.length?"":`<p class="not">Sonuç yok.',':k.length||pp.length||sr.length?"":`<p class="not">Sonuç yok.')
rx(r' document\.querySelectorAll\("nav a"\).*?\n',''' document.querySelectorAll(".dn button").forEach(a=>a.dataset.ev==s?(a.setAttribute("aria-current","true"),$("donem").scrollTo({left:a.offsetLeft-60})):a.removeAttribute("aria-current"))};\n''')
# ---- açılış ekranı
import kapak
rx(r'<svg viewBox="0 0 1200 640".*?</svg>',kapak.svg())
rx(r'\$\("yildiz"\)\.innerHTML=.*?\n','')
rx(r'<p>Dönüm noktalarından başlayın\..*?<p hidden>.*?</p>|<p>Dönüm noktalarından başlayın\..*?<p hidden></p>','<p>Onun başından geçenler, o günlerde inen ayetler ve ona örnek verilen peygamberler. Hepsi tek bir çizgide.</p><button class="basla" data-basla>Yolculuğa başlayın</button>')
r('<button class="esr" data-dny>Aynı yıllarda dünyada</button>','')
r('<nav class="dn" aria-label="Dönemler">','<div class="icerik" id="icerik"></div>\n<nav class="dn" aria-label="Dönemler">')
r('<button data-m="ana" aria-pressed="true">Dönüm noktaları</button><button data-m="hepsi" aria-pressed="false">Bütün olaylar</button>','<button data-m="hepsi" aria-pressed="true">Bütün olaylar</button><button data-m="ana" aria-pressed="false">Dönüm noktaları</button>')
r('let acik=null,mod="ana";','let acik=null,mod="hepsi";')
r('<strong>${esc(o.ad)}</strong><span>${esc(o.yer)}</span>${adlar(o)}','<strong>${esc(o.ad)}</strong><span>${esc(o.yer)}</span>${o.an?`<span class="oz">${esc(o.an)}</span>`:""}${adlar(o)}')
r('<li class="o${j%2?" sag":""}"','<li class="o${j%2?" sag":""}${o.an?" dn1":""}"')
r('.sag .k{justify-self:start}','.sag .k{justify-self:start}.k .oz{color:var(--ink);font-size:15px;line-height:1.4;margin-top:8px}.dn1 .n{box-shadow:0 0 0 6px #ffffff30}@media(min-width:821px){.dn1 .n{width:32px;height:32px;margin-top:14px}.kapakta .sekme button[aria-current]{color:#1d1a26!important}}@media(max-width:820px){.dn1 .k strong{font-size:17.5px}.k .oz{font-size:14px}}.dn1 .k strong{font-size:21px}')

# ---- harita
r('noktalar=o=>o.tur=="K"?[]:[...new Set(o.yer.split(", ").flatMap(y=>{const v=V.yer[y];return!v?[]:typeof v[0]=="string"?v:[y]}))];','noktalar=o=>o.yn||[];')
r('let DZ,sorgu="",hs={g:"hepsi",d:"",s:""};','let DZ,sorgu="",hs={g:"hepsi",d:"",s:"",k:"o",p:""};')
r('medine:["Medine çevresi",39.4,39.8,24.33,24.56]}','medine:["Medine çevresi",39.4,39.8,24.33,24.56]},GOP={hepsi:["Tümü",27.5,54.5,11.5,42.3],sam:["Filistin ve Ürdün",34.2,36.8,30.1,33.4],misir:["Mısır ve Sînâ",30.2,36,27.2,31.8],irak:["Irak ve Harran",37.5,47.5,30.2,38],hicaz:["Hicaz",34,43.4,20.6,29.4],yemen:["Yemen",42,53,12,20]},GO=()=>hs.k=="p"?GOP:GOR')
r('g=GOR[hs.g],','g=hs.kt||GO()[hs.g],')
rx(r' const say=\{\};OL\.forEach.*?\n',''' const say={},pm=hs.k=="p",YR=pm?PY():V.yer;if(pm)Object.keys(YR).forEach(y=>say[y]=YR[y][3]);else OL.forEach(o=>{if(!hs.d||o.evre==hs.d)noktalar(o).forEach(y=>(say[y]??=[]).push(o))});\n''')
r('const[la,lo]=V.yer[y],[a,b]=XY(la,lo)','const[la,lo]=YR[y],[a,b]=XY(la,lo)')
r('ya=c.y0.every(y=>V.yer[y][2]!="k")','ya=c.y0.every(y=>YR[y][2]!="k")')
r('class="ig${ya?" yk":""}"','class="ig${ya?" yk":""}${pm?" pg":""}"')
r('aria-label="${esc(ad)}, ${n} olay"','aria-label="${esc(ad)}, ${n} ${pm?"peygamber":"olay"}"')
r('const hliste=ys=>{const l=ic.querySelector(".hl");l.scrollTop=0;','const hliste=ys=>{const l=ic.querySelector(".hl");l.scrollTop=0;if(hs.k=="p")return pliste(l,ys);')
r('const harita=async id=>{if(id){const y','''const KS=["Yeri biliniyor","Yeri yaklaşık","Yeri tartışmalı","Gelenekte gösterilen yer"];
const PY=()=>{const m={};Object.entries(HR?.p||{}).forEach(([p,l])=>{if(!hs.p||hs.p==p)l.forEach(z=>{if(!z[8]||z[1]==null)return;const k=Object.keys(m).find(k=>m[k][0]==z[1]&&m[k][1]==z[2])||z[0],e=m[k]??=[z[1],z[2],"y",[]];if(z[5]==0)e[2]="k";if(!e[3].includes(p))e[3].push(p)})});return m};
const pyer=(p,z,b=1)=>`<div class="ao"><p>${b?`<b>${esc(ad(p))}.</b> `:`<b>${esc(z[0])}.</b> `}${esc(z[3])}</p><p class="not">${KS[z[5]]}. ${z[4]?`<button class="ayb" data-ayt="${z[4].split("-")[0]}">${esc(V.sure[z[4].split(":")[0]])} ${esc(z[4].split(":")[1])}</button> `:"Ayette yer adı geçmez. "}${esc(z[7]||"")}</p><small>Dayanak: ${esc(z[6])}</small></div>`;
const pliste=(l,ys)=>{const P=HR?.p||{};if(!ys&&hs.p){l.innerHTML=`<h3>${esc(ad(hs.p))}</h3><p class="not">Yaşadığı ya da orada geçtiği söylenen yerler. Kesikli halkaların yeri kesin değildir.</p>${(P[hs.p]||[]).map(z=>pyer(hs.p,z,0)).join("")}<button class="oku" data-yol="${hs.p}">Kıssasını baştan izle</button>`;return}
 if(!ys){l.innerHTML=`<h3>Peygamberlerin yerleri</h3><p class="not">Bir halkaya dokunun ya da yukarıdan bir ad seçin. Halkadaki sayı, o yerle anılan peygamber sayısıdır. Kesikli halkaların yeri kesin değildir. Bu yerlerin çoğu gelenekten gelir, Kur'an pek azının adını verir.</p>`;return}
 const m=PY();l.innerHTML=ys.filter(y=>m[y]).map(y=>`<h3 style="margin-top:6px">${esc(y)}</h3>${m[y][3].map(p=>P[p].filter(z=>z[1]==m[y][0]&&z[2]==m[y][1]).map(z=>pyer(p,z)).join("")+`<button class="dugme" data-yol="${p}">${esc(ad(p))} kıssası</button>`).join("")}<div style="height:22px"></div>`).join("")};
const pcerc=()=>{hs.kt=null;if(!hs.p)return;const l=Object.values(PY());if(!l.length)return;const la=l.map(z=>z[0]),lo=l.map(z=>z[1]),k=Math.max(1.2,(Math.max(...lo)-Math.min(...lo))*.22,(Math.max(...la)-Math.min(...la))*.22);hs.kt=["",Math.min(...lo)-k,Math.max(...lo)+k,Math.min(...la)-k,Math.max(...la)+k]};
const harita=async id=>{if(id=="peygamberler"||id?.startsWith("p:")){const q=id.slice(2);hs={g:"hepsi",d:"",s:"",k:"p",p:V.ad[q]?q:""};id=""}else if(id&&noktalar(O.get(id)||{}).length){const y''')
r('v[0]<GOR[g][4]),d:"",s:y}}','v[0]<GOR[g][4]),d:"",s:y,k:"o",p:""}}')
r('ic.innerHTML=`<div class="ha">${Object.entries(GOR)','const pm=hs.k=="p";try{HR??=await getir("harita.json")}catch{}pcerc();if(gorunum!="harita")return;\n ic.innerHTML=`<div class="ha ha0"><div class="sec2 koyu" role="group" aria-label="Haritada göster"><button data-hk="o" aria-pressed="${!pm}">Olaylar</button><button data-hk="p" aria-pressed="${pm}">Peygamberler</button></div>${pm?`<select id="hp" aria-label="Peygamber seç"><option value="">Hepsi</option>${Object.keys(HR?.p||{}).filter(p=>HR.p[p].some(z=>z[8])).map(p=>`<option value="${p}"${p==hs.p?" selected":""}>${esc(ad(p))}</option>`).join("")}</select>`:`<select id="hd" aria-label="Haritada dönem seç"><option value="">Tüm dönemler</option>${E.map(e=>`<option value="${e[0]}"${e[0]==hs.d?" selected":""}>${e[1]}</option>`).join("")}</select>`}</div><div class="ha">${Object.entries(GO())')
rx(r'(?<=</button>`\)\.join\(""\)\})<select id="hd" aria-label="Haritada dönem seç"><option value="">Tüm dönemler</option>\$\{E\.map\(e=>`<option value="\$\{e\[0\]\}"\$\{e\[0\]==hs\.d\?" selected":""\}>\$\{e\[1\]\}</option>`\)\.join\(""\)\}</select>(?=</div><div class="hs">)','')
r('aria-pressed="${g==hs.g}">${v[0]}','aria-pressed="${!hs.kt&&g==hs.g}">${v[0]}')
r('else if(d.g){hs.g=d.g;','else if(d.hk){hs={g:"hepsi",d:"",s:"",k:d.hk,p:""};goster("harita",d.hk=="p"?"peygamberler":"")}\n else if(d.g){hs.g=d.g;hs.kt=null;')
r('if(e.target.id=="hd"){','if(e.target.id=="hp")goster("harita",e.target.value?"p:"+e.target.value:"peygamberler");if(e.target.id=="hd"){')
r('.et2{position:absolute;','.ig.pg i{background:#ffd166;border-color:#1d1a26;color:#1d1a26}.ig.pg.yk i{background:#fffdf9;border:2.5px dashed #8a5a00}.ig.pg[aria-pressed=true] i{background:#1d1a26;color:#fff}.ha00{}.hl .ao p.not{margin-top:4px}.hl small{color:var(--soft)}\n.et2{position:absolute;')
r('Haritada gör: ${esc(o.yer)}</button>`:""}','Haritada gör: ${esc(o.yer)}</button>`:""}${o.yf?`<p class="kay">Olayla ilgili öteki yerler: ${o.yf.map(esc).join(", ")}.</p>`:""}')
i0=h.index('const KS=["Yeri biliniyor"');i1=h.index('// harita\nconst GOR');i2=h.index('const cizAra=')
MOD=open(S+'harita/harita.js').read();MOD=re.sub(r'^export ','',MOD,flags=re.M)
assert MOD.count('SINIR = 90')==1;MOD=MOD.replace('SINIR = 90','SINIR = 24')
j=h.index('function atlas(a,x)')
h=h[:i1]+'''// harita: gerçek arazi haritası (mekke-harita/modul)
const HM=(()=>{'''+MOD+'''
return{haritaKur,olaylariHazirla}})();
let HR,HH=null,OYR,PYJ;const hkapat=()=>{HH?.kapat();HH=null};
const harita=async id=>{const p=id?.startsWith("p:")?id.slice(2):"",sec=p&&V.ad[p]?{peygamber:p}:id&&O.has(id)?{olay:id}:null;
 ic.innerHTML=`<div class="ha0"><h2>Harita</h2><select id="hd" aria-label="Haritada dönem seç"><option value="">Tüm dönemler</option>${E.map(e=>`<option value="${e[0]}">${e[1]}</option>`).join("")}</select></div><div class="hm"><p class="hyk">Harita yükleniyor</p></div>`;
 try{[OYR,PYJ]=await Promise.all([OYR||getir("olay-yer.json"),PYJ||getir("peygamber-yer.json")]);const k=ic.querySelector(".hm");if(!k||gorunum!="harita")return;hkapat();
  const m=await HM.haritaKur(k,{olaylar:HM.olaylariHazirla(V.olay,OYR),peygamberYerleri:PYJ,adlar:V.ad,donem:"",secili:sec,olaySec:i=>git(i),peygamberSec:i=>goster("yol",i),kok:"harita/"});if(gorunum!="harita"||!k.isConnected)return m.kapat();HH=m;k.querySelector(".hyk")?.remove()}
 catch(e){console.error(e);ic.querySelector(".hm").innerHTML=HATA("Harita")}};
'''+h[j:]
r('const cizAra=(a,x)=>{','const cizAra=(a,x)=>{hkapat();')
r('if(e.target.id=="hp")goster("harita",e.target.value?"p:"+e.target.value:"peygamberler");if(e.target.id=="hd"){hs.d=e.target.value;hciz();hliste(hs.s?[hs.s]:0)}','if(e.target.id=="hd")HH?.guncelle({donem:e.target.value})')
rx(r'else if\(d\.hk\).*?else if\(d\.y\)\{.*?hliste\(y\)\}','')
r('addEventListener("resize",()=>gorunum=="harita"&&hciz());','')
r('\n.et2{position:absolute;','\n.ha0{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 16px;border-bottom:1px solid var(--line)}.ha0 h2{font-size:22px}.ha0 select{width:190px;margin:0}.hm{flex:1;min-height:320px;position:relative}.hyk{padding:24px;color:var(--soft)}\n.et2{position:absolute;')
h=h.replace('//@@YOL@@',open(S+'sayfa/yol.js').read())
import json;h=h.replace('@@N@@',str(len([x for x in json.load(open(C+'kaynaklar.json'))['k'] if x['o']!='okunmadi'])))
h=h.replace('addEventListener("popstate",oku);','addEventListener("popstate",oku);new IntersectionObserver(x=>document.body.classList.toggle("kapakta",x.at(-1).isIntersecting&&gorunum=="hayat"),{rootMargin:"0px 0px -45% 0px"}).observe(document.querySelector("header"));document.addEventListener("click",e=>{if(e.target.closest("[data-basla]"))$("icerik").scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"instant":"smooth"})});document.addEventListener("click",e=>e.target.closest("[data-mim]")&&goster("mimari"));document.addEventListener("click",e=>e.target.closest("[data-kay]")&&goster("kaynak"));')
open(f,'w').write(h)
