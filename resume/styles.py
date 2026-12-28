"""Page styling, kept in Python so the build has a single language."""

CSS = """
:root{--navy:#1d3a53;--navy-deep:#16314a;--ink:#2b2b2b;--steel:#5d728b;--rule:#b9c2cd;--body:#3c3c3c;--side:33.5%}
*{box-sizing:border-box}
body{margin:0;padding:28px 16px 60px;background:#e9ecf1;color:var(--body);font:400 13.5px/1.5 "Lato",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3,h4,p,ul{margin:0;padding:0}
ul{list-style:none}
a{color:inherit;text-underline-offset:2px}
a:focus-visible,.btn:focus-visible{outline:3px solid #ffb915;outline-offset:2px}

.toolbar{position:absolute;top:18px;right:18px;z-index:5}
.btn{font:700 12px "Montserrat",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:var(--navy);border:0;border-radius:999px;padding:12px 20px;cursor:pointer;box-shadow:0 6px 18px rgba(29,58,83,.32)}
.btn:hover{background:var(--navy-deep)}

.sheet{width:210mm;min-height:297mm;margin:0 auto;display:grid;grid-template:auto 1fr/var(--side) minmax(0,1fr);grid-template-areas:"side head" "side main";background:linear-gradient(to right,var(--navy) var(--side),#fff var(--side));box-shadow:0 12px 40px rgba(20,40,60,.18)}
.head{grid-area:head;padding:40px 40px 0}
.sidebar{grid-area:side;padding:34px 26px 40px;color:#fff;overflow-wrap:anywhere}
.main{grid-area:main;padding:28px 40px 44px}

.avatar{display:block;width:168px;height:168px;margin:0 auto 34px;border-radius:50%;object-fit:cover;border:5px solid #fff;background:#fff;box-shadow:0 6px 16px rgba(0,0,0,.25)}
.sidebar section{margin-bottom:28px}
.sidebar h2,.main h2{font:700 19px/1.25 "Montserrat",sans-serif;letter-spacing:.12em;text-transform:uppercase;padding-bottom:8px;margin-bottom:14px;break-after:avoid;break-inside:avoid}
.sidebar h2{font-size:17px;letter-spacing:.1em;border-bottom:1px solid rgba(255,255,255,.32);overflow-wrap:normal}
.main h2{color:var(--navy);border-bottom:1.5px solid var(--rule)}
.contact li{display:grid;grid-template-columns:16px 1fr;gap:12px;margin-bottom:12px}
.contact svg{width:16px;height:16px;margin-top:2px;fill:none;stroke:#fff;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.sidebar h3{font-size:13.5px;margin-bottom:2px;break-after:avoid}
.sidebar .group{margin-bottom:13px;break-inside:avoid}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}

h1{font:800 38px/1.05 "Montserrat",sans-serif;text-transform:uppercase;color:#4a4a4a}
h1 .prefix{display:block;font-size:18px;font-weight:600;margin-bottom:4px}
h1 .last{display:block;color:var(--steel);font-weight:600}
.role{font:600 20px/1.3 "Montserrat",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#6b6b6b;margin-top:8px}
.qual{margin-top:4px;font-weight:700;color:#5a5a5a}
.head::after{content:"";display:block;width:92px;height:4px;border-radius:2px;background:var(--navy);margin-top:14px}

.main section{margin-bottom:28px}
.main section:last-child{margin-bottom:0}
.main h3{font:700 15.5px/1.35 "Montserrat",sans-serif;color:var(--ink);break-after:avoid}
.main h4{font:700 13.5px/1.4 "Lato",sans-serif;color:var(--ink);break-after:avoid}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;break-after:avoid}
.date{white-space:nowrap;font-weight:700;color:#666}
.sub{font-weight:700;color:#5a5a5a;margin-bottom:6px;break-after:avoid}
.entry{margin-bottom:20px}
.entry:last-child{margin-bottom:0}
.label{font-weight:700;color:var(--ink);margin-top:6px;break-after:avoid}
.bullets{margin-top:6px}
.bullets li{position:relative;padding-left:16px;margin-bottom:5px;break-inside:avoid}
.bullets li::before{content:"";position:absolute;left:2px;top:8px;width:5px;height:5px;border-radius:50%;background:#8a96a4}
.sidebar .bullets li::before{background:#fff}
.stack{margin-top:6px}
.item{margin-top:12px;break-inside:avoid}
.links{margin-top:3px;color:var(--navy);font-weight:700}
.skill{margin-bottom:12px;break-inside:avoid}
b{color:var(--ink)}

@media screen and (max-width:830px){
 body{padding:0}
 .sheet{width:100%;min-height:0;grid-template:none/minmax(0,1fr);grid-template-areas:"head" "side" "main";background:#fff;box-shadow:none}
 .head{padding:72px 24px 28px}
 .sidebar{background:var(--navy);padding:30px 24px}
 .main{padding:30px 24px 40px}
 .toolbar{top:14px;right:14px}
 h1{font-size:32px}
}
@media screen and (max-width:480px){.row{display:block}}

@page{size:A4;margin:0}
@media print{
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 html{background:linear-gradient(to right,var(--navy) var(--side),#fff var(--side))}
 body{padding:0;background:none}
 .toolbar{display:none}
 .sheet{width:100%;min-height:0;box-shadow:none;background:none}
 .head{padding-top:12mm}
 .sidebar,.main{-webkit-box-decoration-break:clone;box-decoration-break:clone;padding-bottom:11mm}
 .sidebar{padding-top:11mm}
 .main{padding-top:9mm}
 p{orphans:3;widows:3}
 body{font-size:12px;line-height:1.42}
 .avatar{width:140px;height:140px;margin-bottom:24px}
 .main section,.sidebar section{margin-bottom:18px}
 .main h2{font-size:16px}
 .sidebar h2{font-size:15px}
 .main h2,.sidebar h2{padding-bottom:5px;margin-bottom:9px}
 .main h3{font-size:13.5px}
 .main h4,.sidebar h3{font-size:12px}
 .entry{margin-bottom:13px}
 .skill,.item{margin-bottom:0;margin-top:8px}
 .bullets li{margin-bottom:2.5px}
 .bullets li::before{top:6px}
 .label,.stack,.bullets{margin-top:3px}
}
"""
