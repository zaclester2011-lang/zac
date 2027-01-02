"""Makes expeditions/SULAWESI-4-WEEK-PLAN.pdf from content.py.   python3 tools/trip_pdf/build.py"""
import base64, html, json, os, subprocess
import content as C
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'../../expeditions/SULAWESI-4-WEEK-PLAN.pdf')
land=json.load(open(f'{H}/land.json')); ic=json.load(open(f'{H}/icons.json')); e=html.escape
WD=['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday']; wd=lambda n: WD[(n-1)%7]
assert [x for d in C.DAYS for x in d['n']]==list(range(1,30)); ALL=[w for d in C.DAYS for w in d['w']]; assert len(ALL)==43 and set(ALL)==set(C.W)
icon=lambda k,c='': f'<svg class="ic {c}" viewBox="0 0 24 24">{ic[k]}</svg>'
def font(f,fam,w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{H}/{f}-latin-{w}-normal.woff2','rb').read()).decode()}) format('woff2')}}"
FONTS=''.join([font('bricolage-grotesque','Bricolage',w) for w in(600,800)]+[font('figtree','Figtree',w) for w in(400,600,700)])

# ---------- maps ----------
def seamap(W_,H_,lon0,lon1,lat1,body,halo=1.0,uid='m'):
    k=W_/(lon1-lon0); X=lambda lo:(lo-lon0)*k; Y=lambda la:(lat1-la)*k
    d=''
    for p in land:
        xs=[X(a) for a,_ in p]; ys=[Y(b) for _,b in p]
        if max(xs)<-60 or min(xs)>W_+60 or max(ys)<-60 or min(ys)>H_+60: continue
        d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in zip(xs,ys))+'Z'
    s=f'<svg class="map" viewBox="0 0 {W_} {H_}" width="{W_}" height="{H_}"><rect width="{W_}" height="{H_}" fill="#073B47"/>'
    for w,c in((64,'#0A4955'),(42,'#0D5E68'),(25,'#14808A'),(12,'#22AFA9'),(4.5,'#7FE3D2')): s+=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w*halo:.1f}" stroke-linejoin="round"/>'
    s+=f'<path d="{d}" fill="#F3F6E8"/>'
    return s+body(X,Y)+'</svg>'
def label(x,y,t,side,size=15,col='#fff',dx=12):
    a,ox,oy={'r':('start',dx,size*.34),'l':('end',-dx,size*.34),'t':('middle',0,-dx),'b':('middle',0,dx+size*.72)}[side]
    return f'<text x="{x+ox:.1f}" y="{y+oy:.1f}" text-anchor="{a}" class="ml" style="font-size:{size}px">{e(t)}</text>'
def legmap(L,W_=500,H_=280):
    a,b,c,d=L['box']; need=W_/H_; w,h=b-a,d-c
    if w/h<need: m=(a+b)/2; w=h*need; a,b=m-w/2,m+w/2
    else: m=(c+d)/2; h=w/need; d=m+h/2
    def body(X,Y):
        P=[(X(p[2]),Y(p[1])) for p in L['pts']]; s=''
        for kind,ix in L['path']: s+=f'<path d="M{"L".join(f"{P[i][0]:.1f} {P[i][1]:.1f}" for i in ix)}" fill="none" stroke="#FFC533" stroke-width="3" stroke-linecap="round" stroke-dasharray="{"1 8" if kind=="boat" else "none"}"/>'
        for p,(x,y) in zip(L['pts'],P): s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#FFC533" stroke="#06303B" stroke-width="2.5"/>'+label(x,y,p[0],p[3])
        return s
    return seamap(W_,H_,a,b,d,body,1.25)
def cover():
    S=[(1,-3.664,121.2,'Kolaka','l'),(2,-4.11,123.1,'Wawonii','r'),(3,-4.98,122.66,'Muna','l'),(4,-1.36,123.2,'Peleng and Banggai Laut','r'),(5,-0.953,122.788,'Luwuk','t'),(6,-3.37,122.43,'Labengki and Sombori','r')]
    def body(X,Y):
        P={n:(X(lo),Y(la)) for n,la,lo,_,_ in S}; K=(X(122.55),Y(-3.975)); M=(X(119.55),Y(-5.06))
        q=lambda a,b,bx,by: f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{bx:.1f} {by:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="#FFC533" stroke-width="2.6" stroke-dasharray="1 8" stroke-linecap="round"/>'
        s=q(M,P[1],X(119.9),Y(-3.9))+q(P[1],K,X(121.9),Y(-3.6))+q(K,P[2],X(122.8),Y(-3.95))+q(K,P[3],X(122.85),Y(-4.4))+q(P[3],M,X(121),Y(-5.9))+q(M,P[5],X(119.9),Y(-2.2))+q(P[5],P[4],X(122.95),Y(-1.2))+q(P[5],K,X(121.4),Y(-2.5))+q(K,P[6],X(122.75),Y(-3.65))
        s+=f'<circle cx="{M[0]:.1f}" cy="{M[1]:.1f}" r="5" fill="#FFC533" stroke="#06303B" stroke-width="2"/>'+label(*M,'Makassar','l',13)
        for n,_,_,t,side in S:
            x,y=P[n]; s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="#FFC533" stroke="#06303B" stroke-width="3"/><text x="{x:.1f}" y="{y+5.6:.1f}" text-anchor="middle" class="mn">{n}</text>'+label(x,y,t,side,17,dx=21)
        return s
    m=seamap(794,1123,118.0,125.9,3.55,body,1.0)
    return f'''<section class="page cover">{m}<div class="ct"><h1>Sulawesi</h1><p>4 week destination</p></div>
    <div class="cf"><div><b>29</b>days</div><div><b>43</b>places to swim and explore</div><div><b>£2,600 to £3,500</b>each, estimated for four people</div></div></section>'''

# ---------- pieces ----------
def chip(s):
    if s is None: return '<span class="chip no">new</span>'
    v=float(str(s).strip('*')); c=['#CFEFE8','#9FE0D5','#4CC4B7','#0F8F8C','#075E68'][(v>=14)+(v>=15)+(v>=16)+(v>=17)]
    return f'<span class="chip" style="background:{c};color:{"#fff" if v>=16 else "#06303B"}">{str(s)}</span>'
def rows(R): return '<table class="tt">'+''.join(f'<tr class="k-{k}"><td class="tm">{e(t)}</td><td class="ti">{icon(k)}</td><td>{e(x)}</td></tr>' for t,k,x in R)+'</table>'
def note(cls,head,L): return f'<div class="note {cls}"><h4>{head}</h4>'+(f'<p>{e(L[0])}</p>' if len(L)==1 else '<ul>'+''.join(f'<li>{e(x)}</li>' for x in L)+'</ul>')+'</div>' if L else ''
def day(d):
    n=d['n']; side=''.join(f'<div class="wa">{chip(C.W[w][0])}<div><b>{e(w)}</b><p>{e(C.W[w][1])}</p></div></div>' for w in d['w'])
    side+=note('ck','Check',d.get('check',[]))+note('gd','Good to know',d.get('good',[]))
    alt=''
    if 'alt' in d: h,p,R=d['alt']; alt=f'<div class="alt"><h4>{e(h)}</h4><p>{e(p)}</p>{rows(R)}</div>'
    tabs=f'<div class="dg"><div>{rows(d["rows"])}<p class="sl">{icon("sleep")}{e(d["sleep"])}</p></div><aside>{side}</aside></div>' if side else f'<div class="dg solo"><div>{rows(d["rows"])}<p class="sl">{icon("sleep")}{e(d["sleep"])}</p></div></div>'
    if alt: tabs=f'<div class="dg two-t"><div>{rows(d["rows"])}<p class="sl">{icon("sleep")}{e(d["sleep"])}</p></div>{alt}</div><div class="under">{side}</div>'
    return f'''<article class="day"><header><span class="dn">{'<small>Day</small>' if len(n)==1 else '<small>Days</small>'}{n[0] if len(n)==1 else f'{n[0]}–{n[1]}'}</span><div><h3>{e(d['t'])}</h3><p>{' and '.join(wd(x) for x in n)}</p></div></header>{tabs}</article>'''
def table(head,R,cls='',w=None):
    cg='<colgroup>'+''.join(f'<col style="width:{x}%">' for x in w)+'</colgroup>' if w else ''
    return f'<table class="gt {cls}">{cg}<thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in R)+'</tbody></table>'
BOX='<span class="bx"></span>'
def page(title,intro,body,cls=''): return f'<section class="page std {cls}"><h2>{title}</h2>'+(f'<p class="in">{intro}</p>' if intro else '')+body+'</section>'

# ---------- front pages ----------
legn={L['id']:i+1 for i,L in enumerate(C.LEGS)}
glance=''
for L in C.LEGS:
    D=[d for d in C.DAYS if d['leg']==L['id']]
    for i,d in enumerate(D):
        n=d['n']; glance+='<tr>'+(f'<th rowspan="{len(D)}"><span>{e(L["title"])}</span></th>' if i==0 else '')+f'<td class="n">{n[0] if len(n)==1 else f"{n[0]}–{n[1]}"}</td><td class="wd">{wd(n[0])[:3]}</td><td><b>{e(d["t"])}</b></td><td>{e(d["sleep"].split(", night 2 in ")[-1])}</td></tr>'
P2=page('The whole trip','Every day on one page. Day 1 is a Saturday, because two of the ferries only work on a Tuesday and a Friday.',f'<table class="gl"><thead><tr><th></th><td>Day</td><td></td><td>Plan</td><td>Sleep</td></tr></thead><tbody>{glance}</tbody></table>')
where={w:(d['n'][0],{'kolaka':'Kolaka','wawonii':'Wawonii','muna':'Muna','peleng':'Peleng','luwuk':'Luwuk','labengki':'Labengki'}[d['leg']]) for d in C.DAYS for w in d['w']}
for w in('Kayangan','Goa Berlian','Gua Allo','Air Kiri'): where[w]=(27,'Sombori')
for w in('Pantai Mandel','Tanjung Gundul','Pasir Panjang (Banggai Laut)','Pantai Oyama'): where[w]=(16,'Banggai Laut')
sc=lambda w: float(str(C.W[w][0]).strip('*')) if C.W[w][0] else 0
order=sorted(ALL,key=lambda w:-sc(w)); scored=[w for w in order if sc(w)]; new=[w for w in order if not sc(w)]
item=lambda w: f'<div class="li">{chip(C.W[w][0])}<div><b>{e(w.replace(" (Labengki)","").replace(" (Banggai Laut)",""))}</b><span>{where[w][1]}, Day {where[w][0]}</span></div></div>'
P3=page('All 43 places, best first','Scores are out of 20 on Zac\'s own scale: 10 for how hidden it feels and 10 for the colour of the water. 15 is the pass mark. A few lower ones are in because they fit the day or are fun.',
 f'<div class="lg">{"".join(map(item,scored))}</div><h3 class="sub">New places with no score yet</h3><p class="in s">Nobody has written enough about these to score them fairly. You find out when you get there.</p><div class="lg">{"".join(map(item,new))}</div><p class="ft">* Batu Belah is Zac\'s own score. The researched score is not done.</p>')
# ---------- legs (packed into pages in the browser) ----------
legs=''
for L in C.LEGS:
    D=[d for d in C.DAYS if d['leg']==L['id']]
    top=f'<div class="lh">{legmap(L)}<div class="lt"><span>{L["days"]}</span><h2>{e(L["title"])}</h2><p>{e(L["text"])}</p></div></div>'
    legs+=f'<div class="leg">{top}{"".join(map(day,D))}</div>'
# ---------- back pages ----------
F=[('1–2','London to Jakarta','17:00 – 15:35 next day'),('3','Jakarta to Makassar','04:35 – 08:00'),('3','Makassar to Kolaka (Sangia Nibandera)','09:45 – 10:45'),('13','Baubau to Makassar','08:40 – 09:50'),('13','Makassar to Luwuk','13:05 – 14:20'),('23','Luwuk to Makassar','15:05 – 16:15'),('23','Makassar to Kendari','17:15 – 18:15'),('28','Kendari to Jakarta','17:20 – 19:15'),('28–29','Jakarta to London','___ : ___ to ___ : ___')]
B=[('4','Kendari to Langara, KMP Bahteramas','11:30 – 15:00','Tuesday: one sailing only'),('7','Langara to Kendari, KMP Bahteramas','07:00 – 12:00','Friday: 07:00 or 16:00'),('7','Kendari to Raha, fast boat','13:00 – 15:30','Leaves from Pelabuhan Nusantara'),('8','Motorboat at Napabale','08:40 – 15:25','Ask about the tunnel'),('12','Wamengkoli to Baubau','18:00 – 19:05','Car ferry'),('13','Luwuk to Salakan','16:00 – 20:00','Check it is running'),('16','Private boat, Banggai Laut','09:00 – 17:15','Book ahead, about Rp 3,000,000'),('17','Salakan to Luwuk, fast boat','16:00 – 18:30','Backup: KMP Dolosi, 15:00 from Saiyong'),('20','Fishing boat to Pulo Dua','09:30 and 14:30','Agree it on the beach'),('24','Kendari to Labengki Nirwana','07:00 – 09:30','Resort books it'),('25–27','Resort speedboat each day','see each day','Resort books it'),('28','Labengki Nirwana to Tanasa','13:00 – 14:20','Private speedboat')]
P4=page('Flights and boats','Tick each one when it is booked.','<h3 class="sub">Flights</h3>'+table(['Day','From and to','Time','Booked'],[(a,f'<b>{e(b)}</b>',c,BOX) for a,b,c in F],'bk',[11,51,27,11])+'<h3 class="sub">Boats</h3>'+table(['Day','Boat','Time','Note','Booked'],[(a,f'<b>{e(b)}</b>',c,e(d),BOX) for a,b,c,d in B],'bk',[9,34,18,28,11])+'<p class="ft">Flight times are from airline listings, and schedules for the summer can still change. The Wawonii ferry times are from the published April and June 2026 timetables. Check every time again the week before.</p>')
HT=[('2','Jakarta, near the airport','1'),('3','Sutan Raja Hotel, Kolaka','1'),('4–6','Homestay Pantai Kampa, Wawonii','3'),('7–10','DJ Hotel, Raha','4'),('11','Kadena Glamping Dive Resort','1'),('12','Zenith Premiere Hotel, Baubau','1'),('13–14','Paisu Pok Lodge, Peleng','2'),('15–16','Wisma Sidapore Jalur Dua, Salakan','2'),('17–22','Swiss-Belinn Luwuk','6'),('23','Claro Hotel, Kendari','1'),('24–27','Labengki Nirwana Resort','4')]
assert sum(int(x[2]) for x in HT)==26
CO=[('London to Jakarta and back','£500 – £800'),('Flights inside Indonesia','£340 – £425'),('Labengki Nirwana, 4 nights, with speedboats','£475 – £1,070'),('The other 22 nights, two rooms','£215 – £410'),('Food','£185 – £275'),('Cars with drivers','£115 – £180'),('Ferries and boats','£50 – £85'),('Insurance, visas, entry fees and kit','£110 – £250'),('10% for surprises','£200 – £350')]
P5=page('Hotels and cost','26 nights in 11 places. Tick each one when it is booked.',table(['Night of day','Hotel','Nights','Booked'],[(a,f'<b>{e(b)}</b>',c,BOX) for a,b,c in HT],'bk',[20,55,13,12])+
 '<h3 class="sub">What it costs each, with four people</h3><div class="cost"><b>£2,600 to £3,500</b><p>Not everything will be the cheapest or the most expensive at once, so this is the likely range. With three people it is about £2,900 to £3,800 each.</p></div>'+
 table(['What','Each'],[(e(a),f'<b>{b}</b>') for a,b in CO],'',[72,28])+'<p class="ft">These are estimates, not quotes. The two that could change most are the resort, where prices online do not agree, and the London flight, which was priced for September and October. August is school holidays and could cost more.</p>')
Y=lambda t:f'<b class="y">{t}</b>'
SD=[('Sat 31 July','Sat 28 August','10:25 – 13:30','Second',Y('12:00 works')),('Sat 14 August','Sat 11 September','11:00 – 13:35','Second','10:45'),('Sat 28 August','Sat 25 September','08:45 – 12:45','First','10:30'),('Sat 11 September','Sat 9 October','09:05 – 12:40','First','09:10'),('Sat 25 September','Sat 23 October','07:30 – 12:00','First','08:45'),('Sat 9 October','Sat 6 November','07:55 – 11:45','First','08:00')]
P6=page('Pick the start date','Tobelo is only open around low tide, so leave on one of these Saturdays in 2027. The Saturdays in between do not work.',
 table(['Leave London','Get home','Tobelo cave open, Day 26','Day 26 timetable','Finish Paisu Batango by, Day 15'],[(f'<b>{a}</b>',b,c,d,f) for a,b,c,d,f in SD],'sd',[20,21,21,16,22])+
 '<div class="pick"><h3>31 July is the best one</h3><p>It is the only start that fits inside the summer holidays, and the only one where the tide suits Paisu Batango at the planned time. The downside is a rougher sea than in autumn. Batu Belah on Day 6 works on every one of these dates.</p></div>'+
 '<h3 class="sub">What the sea and rain are like</h3>'+table(['','August','September','October'],[('Days with waves over 1 m, open sea off Wawonii','83%','42%','2%'),('Usual biggest wave of the day, Labengki and Sombori','0.8 m','0.6 m','0.4 m'),('Rain in the month, Labengki and Sombori','131 mm','102 mm','94 mm'),('Rain in the month, Luwuk','137 mm','112 mm','165 mm')],'nums',[52,16,16,16])+
 '<h3 class="sub">Jewish dates in 2027</h3>'+table(['','Date','What it means for the trip'],[('<b>Tisha B\'Av</b>','Thursday 12 August','On a 31 July start it is Day 13, the long travel day to Peleng'),('<b>Rosh Hashanah</b>','Saturday 2 and Sunday 3 October','Inside the trip if you leave on 11 or 25 September'),('<b>Yom Kippur</b>','Monday 11 October','Inside the trip if you leave on 25 September or 9 October')],'',[22,30,48])+
 '<p class="ft">The tides are our own estimate. They matched the published Kendari tide table to within about 10 minutes, but nobody has published how low the sea must be for the Tobelo cave or Paisu Batango, so ask the boatman and look at a local tide table the week before. Sea and rain are averages from past years, not a forecast.</p>')
CR=[('Danau Napabale','Day 8','A crocodile about 3 m long was moved from the beach there, and people have reported others'),('Lohia jellyfish lake and Randano Ghaghe','Days 8, 9','Salty lakes on the same island, joined to the sea'),('The Mokos','Day 11','Part salt water, same island'),('Gua Maobu and Gua Inoli','Day 12','Same area as Danau Fotu, which has crocodiles. Never swim at Fotu'),('Pantai Oyama','Day 16','Mangroves round it. We found no answer either way'),('Pulo Dua','Day 20','Same coast as a fatal attack at Masama in November 2026')]
PH=[('Apakah ada buaya di sini?','Are there crocodiles here?'),('Apakah aman berenang di sini?','Is it safe to swim here?'),('Jam berapa air pasang?','What time is high tide?'),('Jam berapa air surut?','What time is low tide?'),('Kapalnya berangkat jam berapa?','What time does the boat leave?'),('Berapa harganya?','How much is it?'),('Tolong!','Help!'),('Terima kasih','Thank you')]
P7=page('Stay safe','<b>One rule for every lake, cave and beach:</b> ask somebody local about crocodiles that morning, before anyone gets in. If they say it is not safe, or look unsure, do not swim.',
 '<h3 class="sub">Where it matters most</h3>'+table(['Place','Day','Why'],[(f'<b>{e(a)}</b>',b,e(c)) for a,b,c in CR],'',[32,14,54])+
 '<div class="two"><div><h3 class="sub">Caves, climbs and sea</h3><ul class="ul"><li>Tobelo cave: in and out on the low tide only. The boatman decides.</li><li>Gua Inoli and Uwe Sangkolong are very steep. Not in the rain.</li><li>Kayangan viewpoints: sharp rock, a drop and no rail.</li><li>Check the depth before any jump, and check that the insurance covers it.</li><li>Waterfalls: get out if the water turns brown or starts to rise.</li><li>If the boatman says the sea is too rough, do not go.</li></ul></div><div><h3 class="sub">Emergency numbers</h3>'+table(['Who','Call'],[('Any emergency','<b>112</b>'),('Ambulance','<b>119</b>'),('Search and rescue','<b>115</b>'),('Police','<b>110</b>')],'',[62,38])+'<p class="ft">Phones may not work on the small islands, so also ask each hotel and boatman who they would call.</p></div></div>'+
 '<h3 class="sub">Useful Indonesian</h3><div class="ph">'+''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in PH)+'</div>')
tick=lambda L:'<ul class="tk">'+''.join(f'<li>{BOX}<span>{e(x)}</span></li>' for x in L)+'</ul>'
P8=page('Pack and book','','<div class="two"><div><h3 class="sub">Pack for the water</h3>'+tick(['Mask and snorkel each','Water shoes each','Waterproof head torch each, and spare batteries','Rash guards, so you need less sun cream','Dry bag for phones and passports','A float, for Piala','Quick-dry towels','Thin gloves for the sharp rock'])+
 '<h3 class="sub">Pack for the walks</h3>'+tick(['Closed hiking shoes','3 litres of water each on Moko and hike days','Insect repellent','First aid kit and seasickness tablets','Offline maps on two phones, and a power bank','Cash. The islands may have no cash machine'])+
 '</div><div><h3 class="sub">Book in this order</h3>'+tick(['Choose the start date','Ask Labengki Nirwana for a written price, with the speedboats and the Day 26 tide','London to Jakarta and back','The flights inside Indonesia','Hotels','A driver for each part: Kolaka, Wawonii, Muna, Peleng and Luwuk','The private boat on Day 16','Local guides for Randano Ghaghe, Laumarang and Gua Inoli','Travel insurance that covers boats, caves and jumping'])+
 '<h3 class="sub">Papers and health</h3>'+tick(['Passports with at least 6 months left','Indonesia visa. It is for 30 days and the trip uses about 28, so a missed flight home matters','Travel clinic, 6 to 8 weeks before'])+
 '<h3 class="sub">Who to message</h3><div class="wh"><p><b>Labengki Nirwana</b><br>WhatsApp 0811 4410 733 or 0823 4410 733<br>Labengkinirwana@gmail.com</p><p><b>Banggai Laut boats and guides</b><br>Pokdarwis Lokotoy, 0822 9003 5032<br>Say "Batu Lobang, Desa Pasir Putih" for Tanjung Gundul</p></div></div></div>')
CSS=FONTS+open(f'{H}/style.css').read()
doc=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Sulawesi, 4 week destination</title><style>{CSS}</style><body>{cover()}{P2}{P3}<div id="legs">{legs}</div>{P4}{P5}{P6}{P7}{P8}</body></html>'
tmp=os.environ.get('TRIP_TMP','/tmp')+'/trip.html'; open(tmp,'w').write(doc)
subprocess.run(['node',f'{H}/print.js',tmp,os.path.abspath(OUT)],check=True)
