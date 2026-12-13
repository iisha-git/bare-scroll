# -*- coding: utf-8 -*-
# Generates /tmp/anim/anim.html : all 16 Bare Scroll screens in one stage,
# every element animatable, driven by window.renderAt(t).
import os, math, json

OUT = os.path.dirname(os.path.abspath(__file__))
STOPS = [(0.00,(56,206,124)),(0.30,(26,160,152)),(0.55,(88,96,140)),
         (0.78,(166,62,102)),(1.00,(224,51,79))]
def ramp(t):
    t=max(0.0,min(1.0,t))
    for i in range(len(STOPS)-1):
        a,ca=STOPS[i]; b,cb=STOPS[i+1]
        if a<=t<=b:
            f=(t-a)/(b-a)
            return "#%02X%02X%02X"%tuple(int(round(ca[j]+(cb[j]-ca[j])*f)) for j in range(3))
    return "#E0334F"
CRIMSON="#E0334F"; DOT_OFF="#1B1B1B"

# 06 headline: her line, one string. Swap it and rebuild; no typed line breaks.
LINE06 = "Worry not. Those hours come back, every night."

def ring(cx,cy,r,n=24,filled=12,size=19):
    out=[]
    for i in range(n):
        ang=math.radians(-90+i*360.0/n)
        x=cx+r*math.cos(ang)-size/2; y=cy+r*math.sin(ang)-size/2
        col=ramp(i/max(1,filled-1)) if i<filled else DOT_OFF
        out.append((x,y,col,size))
    return out

def scatter(x0,y0,cols,pitch,size,count,lost):
    # sequential: the phone's days fill in reading order from the top left
    out=[]
    for i in range(count):
        c=i%cols; r=i//cols
        x=x0+c*pitch+(pitch-size)/2; y=y0+r*pitch+(pitch-size)/2
        out.append((x,y,CRIMSON if i<lost else DOT_OFF,size,i<lost))
    return out

def grid(x0,y0,cols,rows,pitch,size,count,fill,mode="flat"):
    out=[]
    for i in range(count):
        c=i%cols; r=i//cols
        x=x0+c*pitch+(pitch-size)/2; y=y0+r*pitch+(pitch-size)/2
        col=CRIMSON if i<fill else DOT_OFF
        out.append((x,y,col,size,i<fill))
    return out

R3=ring(540,1150,330)
D4=scatter(88,620,18,50.2,16,365,182)
G5=grid(90,760,10,8,90,44,80,40)

# 24 ring dots -> 24 of the 04 dots, chosen spread out
m34=[min(365-1,int(i*365/24)) for i in range(24)]
# 80 life dots <- nearest same-colour day dots
used=set(); m45=[]
for j,(x,y,c,s,isred) in enumerate(G5):
    best=None;bd=1e18
    for i,(x2,y2,c2,s2,r2) in enumerate(D4):
        if r2!=isred or i in used: continue
        d=(x-x2)**2+(y-y2)**2
        if d<bd: bd=d;best=i
    used.add(best); m45.append(best)

def dots_html(prefix, arr, cls=""):
    o=[]
    for i,(x,y,c,s,*rest) in enumerate(arr):
        o.append('<div data-a id="%s%d" style="position:absolute;left:%.1fpx;top:%.1fpx;width:%dpx;height:%dpx;border-radius:50%%;background:%s"></div>'%(prefix,i,x,y,s,s,c))
    return "".join(o)

CSS = """
@font-face{font-family:'Inter';src:url('inter-latin.woff2') format('woff2');font-weight:100 900;font-style:normal;}
*{box-sizing:border-box;-webkit-font-smoothing:antialiased;}
html,body{margin:0;padding:0;background:#000;overflow:hidden;}
.phone{position:relative;width:1080px;height:2400px;background:#000;overflow:hidden;
  font-family:'Inter',sans-serif;color:#fff;}
.brand{position:absolute;top:100px;left:88px;font-size:23px;font-weight:500;color:#3B3B3B;letter-spacing:0.005em;}
.content{position:absolute;left:88px;right:88px;top:300px;}
.label{font-size:23px;font-weight:500;letter-spacing:0.16em;color:#6E6E6E;text-transform:uppercase;}
h1{font-size:78px;font-weight:600;letter-spacing:-0.035em;line-height:1.05;margin:38px 0 0;}
h1.sm{font-size:62px;letter-spacing:-0.03em;line-height:1.08;}
.lead{font-size:33px;line-height:1.5;color:#9A9A9A;letter-spacing:-0.008em;margin:44px 0 0;font-weight:400;}
.foot{position:absolute;left:88px;right:88px;bottom:92px;}
.cta{height:128px;border-radius:64px;background:#fff;color:#000;font-size:31px;font-weight:600;
  letter-spacing:-0.012em;position:relative;overflow:hidden;}
.cta span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;}
.alt{position:relative;overflow:hidden;height:34px;line-height:34px;margin-top:36px;text-align:center;font-size:27px;color:#5C5C5C;font-weight:450;letter-spacing:-0.005em;}
.alt span{position:absolute;inset:0;}
.hero{position:absolute;left:88px;right:88px;top:0;height:2400px;display:flex;flex-direction:column;justify-content:center;}
h1.xl{font-size:106px;letter-spacing:-0.045em;line-height:1;margin:0;}
.caption{position:absolute;left:88px;right:88px;text-align:center;font-size:30px;line-height:1.45;color:#8A8A8A;letter-spacing:-0.005em;}
.pickrow{position:absolute;left:88px;right:88px;top:1320px;display:flex;}
.pickcell{width:226px;text-align:center;}
.picknum{font-size:96px;font-weight:600;letter-spacing:-0.04em;line-height:1;}
.picknum span{display:inline-block;}
.pickunit{font-size:24px;font-weight:450;margin-top:18px;letter-spacing:0.01em;}
.pickbar{width:56px;height:3px;margin:26px auto 0;border-radius:2px;}
.rowset{position:absolute;left:88px;right:88px;}
.row{display:flex;align-items:center;justify-content:space-between;height:158px;}
.row .nm{font-size:40px;font-weight:500;letter-spacing:-0.02em;}
.row .sub{font-size:25px;color:#6E6E6E;font-weight:450;margin-top:10px;letter-spacing:0;}
.toggle{width:104px;height:58px;border-radius:29px;position:relative;flex:0 0 auto;background:#242424;}
.toggle .knob{position:absolute;top:6px;left:6px;width:46px;height:46px;border-radius:23px;background:#5A5A5A;}
.field{height:112px;border-radius:56px;background:#121212;display:flex;align-items:center;padding:0 44px;
  font-size:30px;color:#5A5A5A;letter-spacing:-0.005em;position:absolute;left:88px;right:88px;}
.list{position:absolute;left:88px;right:88px;}
.lrow{display:flex;align-items:center;justify-content:space-between;height:132px;}
.lrow .nm{font-size:36px;font-weight:450;letter-spacing:-0.015em;}
.state{font-size:25px;font-weight:500;letter-spacing:0.02em;}
.sumrow{display:flex;align-items:baseline;justify-content:space-between;height:104px;}
.sumrow .k{font-size:31px;color:#6E6E6E;font-weight:400;}
.sumrow .v{font-size:31px;color:#fff;font-weight:500;letter-spacing:-0.01em;}
"""

def cell(i,v,sel):
    if i==2:
        num='<span id="s02-n2a">12</span><span id="s02-n2b">+</span>'
    else:
        num='<span id="s02-n%d">%s</span>'%(i,v)
    return ('<div class="pickcell" data-a id="s02-c%d"><div class="picknum" style="color:%s">%s</div>'
            '<div class="pickunit" data-a id="s02-u%d" style="color:%s">hours</div>'
            '<div class="pickbar" data-a id="s02-b%d" style="background:%s"></div></div>')%(
            i,"#FFFFFF" if sel else "#2B2B2B",num,i,"#6E6E6E" if sel else "#2B2B2B",i,"#FFFFFF" if sel else "transparent")

def row(name,sub,tgid,knid,on=True):
    return ('<div class="row" data-a id="%s-r"><div><div class="nm" id="%s-nm">%s</div>'
            '<div class="sub">%s</div></div>'
            '<div class="toggle" id="%s"><div class="knob" id="%s"></div></div></div>')%(tgid,tgid,name,sub,tgid,knid)

def lrow(i,name):
    return '<div class="lrow" data-a id="%s"><div class="nm">%s</div><div class="state" style="color:%s">Blocked</div></div>'%(i,name,CRIMSON)

def sumrow(i,k,v):
    return '<div class="sumrow" data-a id="s15-r%d"><div class="k">%s</div><div class="v">%s</div></div>'%(i,k,v)

H=[]
H.append('<div class="brand" data-a id="brand">bare scroll</div>')

# 01
H.append('''<div id="s01"><div class="hero">
<h1 class="xl" data-a id="s01-h1" style="transform-origin:0 0">bare<br>scroll</h1>
<div class="lead" data-a id="s01-lead" style="margin-top:56px;max-width:820px">Blocks the parts you keep falling into. Leaves the rest of your phone alone.</div>
</div></div>''')

# 02
H.append('<div id="s02"><div class="content"><div class="label" data-a id="s02-label">Your day</div>'
 '<h1 data-a id="s02-h1">How much of a day does the phone get?</h1></div>'
 '<div class="pickrow">%s</div></div>'%("".join(cell(i,v,i==2) for i,v in enumerate(["3+","8+","12+","16+"]))))

# 03
H.append('<div id="s03"><div class="content"><div class="label" data-a id="s03-label">Your day</div>'
 '<h1 class="sm" data-a id="s03-h1">Twenty-four hours in a day.</h1></div>'
 + dots_html("s03-d",R3) +
 '<div style="position:absolute;left:0;top:1040px;width:1080px;text-align:center">'
 '<div data-a id="s03-big" style="font-size:210px;font-weight:600;letter-spacing:-0.05em;line-height:1">12</div>'
 '<div data-a id="s03-biglbl" style="font-size:28px;color:#6E6E6E;margin-top:6px;letter-spacing:0.01em">hours on the phone</div></div>'
 '<div class="caption" data-a id="s03-caption" style="top:1660px">Twelve of them are the phone&#8217;s. Every dot is an hour.</div></div>')

# 04
H.append('<div id="s04"><div class="content"><div class="label" data-a id="s04-label">Your year</div>'
 '<h1 class="sm" data-a id="s04-h1">Half a year, every year.</h1></div>'
 + dots_html("s04-d",D4) +
 '<div class="caption" data-a id="s04-caption" style="top:1760px">182 of them are the phone&#8217;s. Each dot is a day.</div></div>')

# 05
H.append('<div id="s05"><div class="content"><div class="label" data-a id="s05-label">Your life</div>'
 '<h1 class="sm" data-a id="s05-h1">Forty years of your life.</h1></div>'
 + dots_html("s05-d",G5) +
 '<div class="caption" data-a id="s05-caption" style="top:1720px">Each dot is a year. Half of them go to the phone.</div></div>')

# 06
H.append('''<div id="s06"><div class="content" style="top:760px">
<h1 data-a id="s06-h1" style="font-size:80px;line-height:1.06;max-width:904px">%s</h1>
<div class="lead" data-a id="s06-lead" style="margin-top:52px;max-width:840px">You have seen the number, which is the hard part. Holding the line from tonight is ours.</div>
</div></div>''' % LINE06)

def headblock(n,label,title,cls,lead,top=760):
    s='<div id="s%02d"><div class="content" style="top:%dpx">'%(n,top)
    if label: s+='<div class="label" data-a id="s%02d-label">%s</div>'%(n,label)
    s+='<h1 class="%s" data-a id="s%02d-h1">%s</h1>'%(cls,n,title)
    if lead: s+='<div class="lead" data-a id="s%02d-lead">%s</div>'%(n,lead)
    s+='</div>'
    return s

# 07
H.append(headblock(7,"The first limit","Forty-five minutes<br>of Reels a day.","sm",
  "Instagram stays open. Only the reels close, at forty-five minutes, and open again at midnight.")+'</div>')

# 08
rows8="".join('<div class="lrow" data-a id="s08-r%d"><div class="nm">%s</div><div class="state" id="s08-v%d" style="color:#FFFFFF;font-size:29px;font-weight:500"></div></div>'%(i,a,i)
              for i,a in enumerate(["Instagram","YouTube","Chrome"]))
H.append(headblock(8,"Permission 1 of 4","How long apps stay open.","sm",
  "It reads how long each app was in front, and nothing inside it.")
  +'<div style="position:absolute;left:88px;right:88px;top:1440px">%s</div></div>'%rows8)

# 09
H.append(headblock(9,"Permission 2 of 4","The one that does the blocking.","sm",
  "Android has no other way to see a reel open. It sees the screen, never what you type.")+'</div>')

# 10
H.append(headblock(10,"Permission 3 of 4","One quiet notice.","sm",
  "It never makes a sound, and if blocking stops the notice goes, so you can see it.")
  +'''<div data-a id="s10-card" style="position:absolute;left:88px;right:88px;top:1400px;background:#131313;border-radius:38px;padding:40px 44px">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <div style="display:flex;align-items:center">
      <div style="width:40px;height:40px;border-radius:11px;background:#3A3A3A;margin-right:18px"></div>
      <div style="font-size:25px;color:#8A8A8A;font-weight:500">Bare Scroll</div>
    </div>
    <div style="font-size:24px;color:#6A6A6A">now</div>
  </div>
  <div data-a id="s10-c2" style="font-size:33px;font-weight:500;letter-spacing:-0.01em;margin-top:30px">Blocking is on</div>
  <div data-a id="s10-c3" style="font-size:26px;color:#8A8A8A;margin-top:10px">Reels 45 min left. 4 channels closed.</div>
</div></div>''')

# 11
H.append(headblock(11,"Permission 4 of 4","Stop the phone from killing it.","sm",
  "Some phones close background apps overnight. These two keep it running.")
  +'<div class="rowset" style="top:1560px">%s</div></div>'%(row("Battery","Unrestricted","s11-tg0","s11-kn0")+row("Autostart","Allowed","s11-tg1","s11-kn1")))

# 12
H.append(headblock(12,"What gets closed","Only the scrolling part.","",None,300)
  +'<div class="rowset" style="top:720px">%s</div>'%(row("Instagram","Reels","s12-tg0","s12-kn0")+row("YouTube","Shorts","s12-tg1","s12-kn1")+row("Snapchat","Spotlight","s12-tg2","s12-kn2"))
  +'<div class="lead" data-a id="s12-lead" style="position:absolute;left:88px;right:88px;top:1250px;margin:0">Everything else in these apps stays open. Messages, stories, the people.</div></div>')

# 13
H.append(headblock(13,"YouTube channels","The ones you cannot leave.","",None,300)
  +'<div class="field" data-a id="s13-field" style="top:700px"><span id="s13-ftxt">Paste a channel link</span></div>'
  +'<div class="list" style="top:860px">%s</div>'%("".join(lrow("s13-l%d"%i,n) for i,n in enumerate(["Night Scrolling","Meme Archive","Two Hour Podcast","Study With Me"])))
  +'<div data-a id="s13-add" style="position:absolute;left:88px;right:88px;top:1388px;font-size:32px;color:#5E5E5E;font-weight:450">Add a channel</div></div>')

# 14
H.append(headblock(14,"Sites","Any site you want gone.","",None,300)
  +'<div class="field" data-a id="s14-field" style="top:640px"><span id="s14-ftxt">Type a domain</span></div>'
  +'<div class="list" style="top:800px">%s</div></div>'%("".join(lrow("s14-l%d"%i,n) for i,n in enumerate(["x.com","reddit.com"]))))

# 15
H.append('''<div id="s15"><div class="content">
<div class="label" data-a id="s15-label">Ready</div>
<div style="display:flex;align-items:center;margin-top:38px">
  <div data-a id="s15-dot" style="width:22px;height:22px;border-radius:11px;background:#3ED37F;margin-right:26px"></div>
  <h1 data-a id="s15-h1" style="margin:0">Blocking is on.</h1>
</div></div>
<div style="position:absolute;left:88px;right:88px;top:620px">''' + "".join(sumrow(i,k,v) for i,(k,v) in enumerate([("Reels","45 min a day"),("Shorts","closed"),("Spotlight","closed"),("YouTube channels","4 blocked"),("Sites","2 blocked"),("Battery","unrestricted")])) + '''</div>
<div class="caption" data-a id="s15-caption" style="top:1420px;text-align:left">It runs on its own from here. Every switch is in Block.</div></div>''')

# 16
H.append('''<div id="s16"><div class="content" style="top:700px">
<div class="label" data-a id="s16-label">When it closes</div>
<h1 data-a id="s16-h1" style="font-size:84px;line-height:1.04">That is your<br>forty-five minutes.</h1>
<div class="lead" data-a id="s16-lead" style="margin-top:52px;max-width:820px">Reels stays closed until midnight. Instagram still works.</div>
</div></div>''')

H.append('''<div class="foot"><div class="cta" id="cta"><span id="cta-a">Start</span><span id="cta-b"></span></div>
<div class="alt" id="alt"><span id="alt-a"></span><span id="alt-b"></span></div></div>''')

JS = r"""
const S=[0,0.0,3.2,7.0,11.4,16.2,19.8,23.2,26.8,30.4,34.8,38.2,41.6,45.2,48.8,52.0,56.0];
const END=59.8;
const D3=@D3@, D4=@D4@, D5=@D5@, M34=@M34@, M45=@M45@;
const $=id=>document.getElementById(id);
const cl=x=>x<0?0:x>1?1:x;
const pr=(t,a,b)=>cl((t-a)/(b-a));
const eio=p=>p<0.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const eout=p=>1-Math.pow(1-p,3);
const eback=p=>{const c=2.70158;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);};
const ein=p=>p*p*p;
const eset=p=>{const c=0.55;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2);};
const W={1:1.25,2:1.35,3:1.5,4:1.6,5:1.0,6:0.75};
function w(i){ return W[i]||1; }
const TX=@TX@;
let ALL=[]; let t=0;
const R={};
const RIDS=['brand','s01-h1','s01-lead','s02-label','s02-h1','s03-label','s03-h1','s04-label','s04-h1',
 's05-label','s05-h1','s06-h1','s06-lead','s07-label','s07-h1','s07-lead','s08-label','s08-h1','s08-lead',
 's09-label','s09-h1','s09-lead','s10-label','s10-h1','s10-lead','s11-label','s11-h1','s11-lead',
 's12-label','s12-h1','s12-lead','s13-label','s13-h1','s14-label','s14-h1','s15-label','s15-h1',
 's16-label','s16-h1','s16-lead'];
function boot(){ ALL=Array.from(document.querySelectorAll('[data-a]'));
  for(const id of RIDS){ const e=$(id); if(!e) continue; const r=e.getBoundingClientRect();
    R[id]={x:r.left,y:r.top,w:r.width,h:r.height}; }
}
function st(id,o){ const e=$(id); if(!e) return;
  let tr='';
  if(o.x||o.y) tr+='translate3d('+(o.x||0)+'px,'+(o.y||0)+'px,0)';
  if(o.s!==undefined&&o.s!==1) tr+=' scale('+o.s+')';
  e.style.transform=tr; e.style.opacity=(o.o===undefined?1:o.o);
  if(o.bg) e.style.background=o.bg;
}
function enter(t,t0,id,dy,dur){ const p=eio(pr(t,t0,t0+(dur||0.55))); st(id,{y:(1-p)*(dy===undefined?26:dy),o:p}); }
function exit(t,t0,id,dy,dur){ const p=eio(pr(t,t0,t0+(dur||0.5))); st(id,{y:-p*(dy===undefined?22:dy),o:1-p}); }
function a(t,tIn,tOut,id,o){ o=o||{}; const dl=o.delay||0, dur=o.dur||0.55, dy=(o.dy===undefined?26:o.dy);
  if(t<tOut){ enter(t,tIn+dl,id,dy,dur); } else { exit(t,tOut,id,dy*0.85,dur*0.62); } }
const TIN=i=>(i===1?0.15:S[i]-0.85), TOUT=i=>(i<16?S[i+1]-1.05:1e9);

const LAB=['','Start','Next','Next','Next','Next','Show me how','That works','Open Usage access',
 'Turn on Accessibility','Allow notifications','Open battery settings','Next','Next','Continue','Done','Close'];
const ALT=['','','','','','','','Change the time','Settings, Special app access, Usage access',
 'Settings, Accessibility, Installed apps','','This is the step most blockers lose.','','','Skip for now','','Five more minutes, once'];

function pill(t){
  let i=0;
  for(let k=1;k<=16;k++){ if(t>=S[k]-0.42) i=k; }
  const swap=S[i]-0.42;
  const out=eio(pr(t,swap-0.15,swap+0.07)), inn=eio(pr(t,swap-0.07,swap+0.15));
  const ca=$('cta-a'), cb=$('cta-b');
  ca.textContent=LAB[i===0?0:i-1]||''; cb.textContent=LAB[i];
  ca.style.transform='translateY('+(-out*118)+'px)'; ca.style.opacity=1;
  cb.style.transform='translateY('+((1-inn)*118)+'px)'; cb.style.opacity=1;
  const aa=$('alt-a'), ab=$('alt-b');
  aa.textContent=ALT[i===0?0:i-1]||''; ab.textContent=ALT[i]||'';
  aa.style.transform='translateY('+(-out*42)+'px)'; ab.style.transform='translateY('+((1-inn)*42)+'px)';
  aa.style.opacity=1; ab.style.opacity=1;
  st('cta',{s:1}); $('cta').style.opacity=1;
  $('alt').style.opacity=(ALT[i]||ALT[i-1])?1:0;
}

function brand(t){
  const p=eio(pr(t,S[2]-0.9,S[2]-0.1));
  st('brand',{y:(1-p)*10,o:p*0.999});
}

function carry(t,tIn,tOut,id,settle){
  const tx=TX[id]; if(!tx) return; const cur=R[id]; if(!cur) return;
  const i=parseInt(id.slice(1,3),10);
  const prev=tx[0], next=tx[1];
  const roll=id.indexOf('-label')>0?8:(id.indexOf('-lead')>0?12:18);
  const same=(a,b)=>(a&&b)?(Math.abs(a)<2&&Math.abs(b)<2):false;
  if(t<tOut){
    const dur=0.62*w(i);
    const p=(settle?eset:eio)(pr(t,tIn,tIn+dur));
    let dx=0,dy=0;
    if(prev&&R[prev]){ dx=R[prev].x-cur.x; dy=R[prev].y-cur.y; }
    if(!prev){ dy=16; }
    else if(same(dx,dy)){ dx=0; dy=roll; }
    const trav=Math.abs(dy)>2||Math.abs(dx)>2;
    const f=!prev?pr(t,tIn,tIn+0.55):(trav?pr(t,tIn+0.02,tIn+0.11):pr(t,tIn+0.08,tIn+0.20));
    st(id,{x:dx*(1-p),y:dy*(1-p),o:cl(f)});
  } else {
    const dur=0.54*w(i);
    const q=eio(pr(t,tOut,tOut+dur));
    let dx=0,dy=0;
    if(next&&R[next]){ dx=R[next].x-cur.x; dy=R[next].y-cur.y; }
    if(!next){ dy=-16; }
    else if(same(dx,dy)){ dx=0; dy=-roll; }
    const g=next?pr(t,tOut+0.02,tOut+0.26):pr(t,tOut,tOut+0.5);
    st(id,{x:dx*q,y:dy*q,o:cl(1-g)});
  }
}
function txt(i,lead,settle){
  const p2=n=>String(n).padStart(2,'0');
  carry(t,TIN(i),TOUT(i),'s'+p2(i)+'-label');
  carry(t,TIN(i),TOUT(i),'s'+p2(i)+'-h1',settle);
  if(lead) carry(t,TIN(i),TOUT(i),'s'+p2(i)+'-lead',settle);
}

function hex2rgb(h){ h=h.replace('#',''); return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)]; }
function mix(c1,c2,p){ const a1=hex2rgb(c1),a2=hex2rgb(c2);
  return 'rgb('+Math.round(a1[0]+(a2[0]-a1[0])*p)+','+Math.round(a1[1]+(a2[1]-a1[1])*p)+','+Math.round(a1[2]+(a2[2]-a1[2])*p)+')'; }

function r01(t){
  if(t>TOUT(1)+1.4) return;
  a(t,TIN(1),TOUT(1),'s01-lead',{dy:30,delay:0.24,dur:0.8});
  if(t<TOUT(1)){
    const pin=eio(pr(t,TIN(1),TIN(1)+0.95));
    st('s01-h1',{y:(1-pin)*44,o:pin});
  } else {
    const cur=R['s01-h1'], br=R['brand'];
    const q=eio(pr(t,TOUT(1),TOUT(1)+0.52));
    if(cur&&br){
      const sc=br.h/Math.max(1,cur.h);
      st('s01-h1',{x:(br.x-cur.x)*q,y:(br.y-cur.y)*q,s:1+(sc-1)*q,o:cl(1-pr(t,TOUT(1)+0.12,TOUT(1)+0.50))});
    } else { st('s01-h1',{y:-q*30,o:1-q}); }
  }
}
function r02(t){
  if(t<S[2]-1.2||t>TOUT(2)+0.9) return;
  txt(2,false);
  const tIn=TIN(2), tOut=TOUT(2);
  for(let i=0;i<4;i++){
    a(t,tIn,tOut,'s02-c'+i,{dy:34,delay:0.26+i*0.075,dur:0.6});
    a(t,tIn,tOut,'s02-u'+i,{dy:16,delay:0.34+i*0.075,dur:0.55});
    a(t,tIn,tOut,'s02-b'+i,{dy:0,delay:0.42+i*0.075,dur:0.5});
  }
}
function r03(t){
  if(t<S[3]-1.3||t>TOUT(3)+0.9) return;
  txt(3,false);
  const tIn=S[3]-0.62;
  for(let i=0;i<24;i++){
    const p=eio(pr(t,tIn+i*0.040,tIn+i*0.040+0.62));
    st('s03-d'+i,{s:0.2+0.8*p,o:p});
  }
  const pb=pr(t,S[3]-0.6,S[3]+0.7);
  st('s03-big',{s:1.0+0.10*(1-eio(pb)),o:eio(pb)});
  a(t,S[3]-0.35,TOUT(3),'s03-biglbl',{dy:14,dur:0.5});
  a(t,S[3]+0.1,TOUT(3),'s03-caption',{dy:18,dur:0.6});
  // 02 numeral flies into the big 12
  const p=eio(pr(t,S[3]-0.95,S[3]-0.05));
  if(p>0&&p<1){
    st('s02-n2a',{x:-113*p,y:-223*p,s:1+1.1875*p,o:1});
    st('s02-n2b',{o:1-p});
    st('s03-big',{s:0.9+0.1*p,o:p});
  }
}
function r04(t){
  if(t<S[4]-1.3||t>TOUT(4)+0.9) return;
  txt(4,false);
  const tA=S[4]-1.0;   // ring -> grid flight
  const pA=eio(pr(t,tA,tA+1.5));
  // travelling ring dots (s03) land on 24 of the year's positions
  if(pA<1.001){
    for(let i=0;i<24;i++){
      const [rx,ry,rc]=D3[i]; const j=M34[i]; const [gx,gy,gc]=D4[j];
      const k=cl(pA*1.06);
      st('s03-d'+i,{x:(gx-rx)*k,y:(gy-ry)*k,s:1-(0.16*k),o:(i<12?1:1-cl(pA*2.4)),bg:mix(rc,gc,k)});
    }
  }
  // the rest of the year pops out of the centre
  const set=new Set(M34);
  for(let i=0;i<365;i++){
    if(set.has(i)) continue;
    const [x,y,c]=D4[i];
    const d=Math.hypot(x-540,y-1150)/760;
    const t0=tA+0.18+d*1.05;
    const p=eio(pr(t,t0,t0+0.56));
    st('s04-d'+i,{s:0.3+0.7*p,o:p});
  }
  // the 24 landing slots stay hidden until the ring dot arrives, then swap
  for(const j of M34){ const p=pr(t,tA+1.0,tA+1.18); st('s04-d'+j,{o:p}); }
  a(t,S[4]-0.5,TOUT(4),'s04-caption',{dy:18,delay:0.15,dur:0.6});
  if(t>TOUT(4)){
    for(let i=0;i<24;i++) st('s03-d'+i,{o:0});
  }
}
function r05(t){
  if(t<S[5]-1.2||t>TOUT(5)+0.9) return;
  txt(5,false);
  const tA=S[5]-1.05;
  const pA=eio(pr(t,tA,tA+1.2));
  const used=new Set(M45);
  for(let j=0;j<80;j++){
    const i=M45[j]; const [x,y,c]=D4[i]; const [gx,gy,gc]=D5[j];
    const k=cl(pA*1.05);
    st('s04-d'+i,{x:(gx-x+14)*k,y:(gy-y+14)*k,s:1+1.75*k,o:1-cl((pA-0.95)*22)});
  }
  for(let i=0;i<365;i++){ if(used.has(i)) continue;
    const [x,y]=D4[i];
    const d=Math.hypot(x-540,y-1000)/700;
    const t0=tA+0.05+d*0.45;
    const p=eio(pr(t,t0,t0+0.45));
    st('s04-d'+i,{s:1-0.75*p,o:1-p});
  }
  for(let j=0;j<80;j++){ const p=pr(t,tA+1.02,tA+1.2); st('s05-d'+j,{o:p}); }
  a(t,S[5]-0.5,TOUT(5),'s05-caption',{dy:18,delay:0.15,dur:0.6});
  if(t>TOUT(5)){ for(let i=0;i<365;i++) st('s04-d'+i,{o:0}); }
}
function r06(t){
  if(t<S[6]-1.7||t>TOUT(6)+0.9) return;
  txt(6,true,true);
  const tA=S[6]-1.5;
  for(let j=0;j<80;j++){
    const [x,y]=D5[j];
    const d=Math.hypot(x-540,y-1000)/560;
    const t0=tA+d*0.11;
    const p=ein(pr(t,t0,t0+0.30));
    st('s05-d'+j,{x:(540-x)*0.46*p,y:(1000-y)*0.46*p,s:1-0.93*p,o:cl(1-pr(t,t0+0.17,t0+0.31))});
  }
  if(t>TOUT(6)){ for(let j=0;j<80;j++) st('s05-d'+j,{o:0}); }
}
function r07(t){ if(t<S[7]-1.2||t>TOUT(7)+0.9) return; txt(7,true); }
function r08(t){
  if(t<S[8]-1.2||t>TOUT(8)+0.9) return;
  txt(8,true);
  const tIn=TIN(8)+0.3, tOut=TOUT(8);
  const mins=[252,106,58];
  for(let i=0;i<3;i++){
    a(t,tIn,tOut,'s08-r'+i,{dy:22,delay:i*0.1,dur:0.55});
    const p=eio(pr(t,tIn+i*0.1,tIn+i*0.1+0.8));
    const m=Math.round(mins[i]*p);
    const e=$('s08-v'+i);
    if(e) e.textContent = p>=0.999 ? (mins[i]>=60?Math.floor(mins[i]/60)+'h '+(mins[i]%60)+'m':mins[i]+'m')
      : (m>=60?Math.floor(m/60)+'h '+(m%60)+'m':m+'m');
  }
}
function r09(t){ if(t<S[9]-1.2||t>TOUT(9)+0.9) return; txt(9,true); }
function r10(t){
  if(t<S[10]-1.2||t>TOUT(10)+0.9) return;
  txt(10,true);
  const tIn=TIN(10)+0.34, tOut=TOUT(10);
  const p=eio(pr(t,tIn,tIn+0.7));
  st('s10-card',{y:(1-p)*150,o:p});
  a(t,tIn+0.22,tOut,'s10-c2',{dy:18,dur:0.5});
  a(t,tIn+0.3,tOut,'s10-c3',{dy:14,dur:0.5});
}
function toggle(t,id,kn,t0,from,to){
  const p=eio(pr(t,t0,t0+0.5));
  const v=from+(to-from)*p;
  const e=$(id), k=$(kn);
  if(!e||!k) return;
  e.style.background=mix('#242424','#FFFFFF',v);
  k.style.transform='translate3d('+(46*v)+'px,0,0)';
  k.style.background=mix('#5A5A5A','#000000',v);
}
function r11(t){
  if(t<S[11]-1.2||t>TOUT(11)+0.9) return;
  txt(11,true);
  const tIn=TIN(11)+0.34, tOut=TOUT(11);
  a(t,tIn,tOut,'s11-tg0-r',{dy:26,delay:0,dur:0.55});
  a(t,tIn,tOut,'s11-tg1-r',{dy:26,delay:0.1,dur:0.55});
  toggle(t,'s11-tg0','s11-kn0',tIn+0.3,0,1);
  toggle(t,'s11-tg1','s11-kn1',tIn+0.42,0,1);
  if(t>tOut+0.3){ toggle(t,'s11-tg0','s11-kn0',0,0,1); toggle(t,'s11-tg1','s11-kn1',0,0,1); }
}
function r12(t){
  if(t<S[12]-1.2||t>TOUT(12)+0.9) return;
  txt(12,false);
  const tIn=TIN(12)+0.3, tOut=TOUT(12);
  for(let i=0;i<3;i++) a(t,tIn,tOut,'s12-tg'+i+'-r',{dy:26,delay:i*0.09,dur:0.55});
  for(let i=0;i<3;i++) toggle(t,'s12-tg'+i,'s12-kn'+i,tIn+0.26+i*0.1,0,1);
  carry(t,TIN(12)+0.05,tOut,'s12-lead');
}
function r13(t){
  if(t<S[13]-1.2||t>TOUT(13)+0.9) return;
  txt(13,false);
  const tIn=TIN(13)+0.26, tOut=TOUT(13);
  a(t,tIn,tOut,'s13-field',{dy:24,dur:0.55});
  for(let i=0;i<4;i++) a(t,tIn,tOut,'s13-l'+i,{dy:20,delay:0.1+i*0.08,dur:0.55});
  a(t,tIn+0.4,tOut,'s13-add',{dy:14,dur:0.5});
}
function r14(t){
  if(t<S[14]-1.2||t>TOUT(14)+0.9) return;
  txt(14,false);
  const tIn=TIN(14)+0.26, tOut=TOUT(14);
  // the field carries up from 700 to 640 and its text changes
  const pf=eio(pr(t,S[14]-1.0,S[14]-0.35));
  st('s13-field',{y:-60*pf,o:1-pf*0.0});
  const sw=pr(t,S[14]-0.62,S[14]-0.34);
  if(sw>0.35){ $('s13-ftxt').textContent='Type a domain'; $('s13-ftxt').style.opacity=1; }
  $('s13-ftxt').style.opacity = sw<0.5?1:1;
  st('s13-field',{y:-60*pf,o:pf<1?1:1});
  a(t,tIn,tOut,'s14-field',{dy:0,dur:0.001});
  for(let i=0;i<2;i++) a(t,tIn,tOut,'s14-l'+i,{dy:18,delay:0.14+i*0.09,dur:0.55});
}
function r15(t){
  if(t<S[15]-1.2||t>TOUT(15)+0.9) return;
  txt(15,false);
  const tIn=TIN(15)+0.1, tOut=TOUT(15);
  const pd=eio(pr(t,tIn+0.1,tIn+0.45));
  st('s15-dot',{s:0.2+0.8*eback(pr(t,tIn+0.1,tIn+0.55)),o:pd});
  for(let i=0;i<6;i++) a(t,tIn,tOut,'s15-r'+i,{dy:24,delay:0.16+i*0.075,dur:0.55});
  a(t,tIn+0.55,tOut,'s15-caption',{dy:16,dur:0.55});
}
function r16(t){
  if(t<S[16]-1.4) return;
  const tIn=TIN(16);
  carry(t,tIn,1e9,'s16-label');
  carry(t,tIn+0.06,1e9,'s16-h1',true);
  carry(t,tIn+0.3,1e9,'s16-lead');
}

function renderAt(tt){ t=tt;
  for(const e of ALL){ e.style.opacity=0; e.style.transform=''; }
  brand(t);
  r01(t);r02(t);r03(t);r04(t);r05(t);r06(t);r07(t);r08(t);r09(t);r10(t);
  r11(t);r12(t);r13(t);r14(t);r15(t);r16(t);
  pill(t);
  // end fade
  const ef=pr(t,END-0.75,END);
  $('cta').parentElement.style.opacity=1;
  document.querySelector('.phone').style.opacity=1-ef;
  document.body.dataset.t=t.toFixed(3);
  return true;
}
window.renderAt=renderAt;
document.fonts.ready.then(()=>{boot(); renderAt(0); window.READY=true;});
"""

TX = {
 's01-h1':[None,None], 's01-lead':[None,None],
 's02-label':[None,'s03-label'], 's02-h1':[None,'s03-h1'],
 's03-label':['s02-label','s04-label'], 's03-h1':['s02-h1','s04-h1'],
 's04-label':['s03-label','s05-label'], 's04-h1':['s03-h1','s05-h1'],
 's05-label':['s04-label',None], 's05-h1':['s04-h1','s06-h1'],
 's06-h1':['s05-h1','s07-h1'], 's06-lead':[None,'s07-lead'],
 's07-label':[None,'s08-label'], 's07-h1':['s06-h1','s08-h1'], 's07-lead':['s06-lead','s08-lead'],
 's08-label':['s07-label','s09-label'], 's08-h1':['s07-h1','s09-h1'], 's08-lead':['s07-lead','s09-lead'],
 's09-label':['s08-label','s10-label'], 's09-h1':['s08-h1','s10-h1'], 's09-lead':['s08-lead','s10-lead'],
 's10-label':['s09-label','s11-label'], 's10-h1':['s09-h1','s11-h1'], 's10-lead':['s09-lead','s11-lead'],
 's11-label':['s10-label',None], 's11-h1':['s10-h1','s12-h1'], 's11-lead':['s10-lead','s12-lead'],
 's12-label':['s11-label','s13-label'], 's12-h1':['s11-h1','s13-h1'], 's12-lead':['s11-lead',None],
 's13-label':['s12-label','s14-label'], 's13-h1':['s12-h1','s14-h1'],
 's14-label':['s13-label','s15-label'], 's14-h1':['s13-h1','s15-h1'],
 's15-label':['s14-label','s16-label'], 's15-h1':['s14-h1','s16-h1'],
 's16-label':['s15-label',None], 's16-h1':['s15-h1',None], 's16-lead':[None,None],
}
js = (JS.replace("@TX@", json.dumps(TX)).replace("@D3@", json.dumps([[x,y,c] for x,y,c,s in R3]))
         .replace("@D4@", json.dumps([[x,y,c] for x,y,c,s,r in D4]))
         .replace("@D5@", json.dumps([[x,y,c] for x,y,c,s,r in G5]))
         .replace("@M34@", json.dumps(m34))
         .replace("@M45@", json.dumps(m45)))

html = ('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>'
        '<div class="phone">%s</div><script>%s</script></body></html>') % (CSS, "".join(H), js)
open(os.path.join(OUT,"anim.html"),"w").write(html)
print("wrote anim.html", len(html), "bytes")
print("END", 57.6)
