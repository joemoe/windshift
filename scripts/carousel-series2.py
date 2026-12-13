# Windsysteme Teil 3 (Bise) und Teil 4 (Westlage). Run in /tmp/car: python3 carousel-series2.py
import json
src=open('/tmp/ws/scripts/carousel-series1.py').read()
exec(src.split('# ================= A')[0])

LAKE=json.load(open('/tmp/car/lake.json'))
ST={'lindau':('Lindau',9.684,47.540),'bregenz':('Bregenz',9.746,47.499),'rohrspitz':('Rohrspitz',9.630,47.497),
    'altenrhein':('Altenrhein',9.566,47.485),'fn':('Friedrichshafen',9.4795,47.6454),'kn':('Konstanz',9.1901,47.6774),'gut':('Güttingen',9.2794,47.6017)}
def proj(lon,lat,x0,y0,sc=1477):
    return x0+(lon-9.15)*sc, y0+(47.70-lat)*sc/0.676
def lakemap(x0,y0,data=None,col='#9fb4ff',lab=True,extra=''):
    pts=' '.join(f'{proj(lo,la,x0,y0)[0]:.1f},{proj(lo,la,x0,y0)[1]:.1f}' for lo,la in LAKE)
    s=f'<polygon points="{pts}" fill="#16364a" stroke="#3d6577" stroke-width="3"/>'
    # Hinweis: See geht nach Westen weiter
    xa,ya=proj(9.29,47.63,x0,y0); s+=f'<path d="M{xa:.0f} {ya-30:.0f} L{xa-110:.0f} {ya-60:.0f}" stroke="#3d6577" stroke-width="3" stroke-dasharray="8 8" fill="none"/>'
    s+=extra
    if data:
        for sid,(kn,dd) in data.items():
            n,lo,la=ST[sid]; x,y=proj(lo,la,x0,y0)
            s+=arrow(x,y,(dd+180)%360,max(30,kn*8),col,6)
            s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#e8f1f5"/>'
            if lab:
                off={'lindau':(18,-14),'bregenz':(-60,76),'rohrspitz':(-70,40),'altenrhein':(-200,40),'fn':(16,-18),'kn':(14,-18),'gut':(-40,40)}[sid]
                s+=f'<text x="{x+off[0]:.0f}" y="{y+off[1]:.0f}" font-size="22" font-weight="700" fill="#e8f1f5">{n} <tspan fill="{col}">{kn:.0f} kn</tspan></text>'
    return s

# ================= BISE =================
N=6
cover('bise','Windsysteme · Teil 3','Bise – kalt, stetig, aus Nordost','Der Wind, der Anfang November eine ganze Woche lang blies.',['#9fb4ff','#e8f1f5'],[225,230])
def d2(ty):
    s=''; y=ty+40
    s+=f'<rect x="60" y="{y}" width="960" height="470" rx="22" fill="#112230"/>'
    s+=f'<text x="110" y="{y+70}" font-size="34" font-weight="800" fill="#9fb4ff">H</text><text x="150" y="{y+70}" font-size="22" font-weight="600" fill="#8aa6b3">Hoch im Norden</text>'
    s+=f'<path d="M120 {y+300} Q400 {y+250} 640 {y+330} L1000 {y+330} L1000 {y+380} L120 {y+380}Z" fill="#3d5566"/><text x="700" y="{y+362}" font-size="22" font-weight="700" fill="#c8d7de">Alpen</text>'+f'<text x="700" y="{y+440}" font-size="34" font-weight="800" fill="#ef8a5b">T</text><text x="740" y="{y+440}" font-size="22" font-weight="600" fill="#8aa6b3">tieferer Druck im Süden</text>'
    s+=f'<path d="M160 {y+150} Q260 {y+120} 420 {y+175}" stroke="#3d5566" stroke-width="28" stroke-linecap="round" fill="none"/><text x="170" y="{y+215}" font-size="22" font-weight="700" fill="#8aa6b3">Jura</text>'
    s+=f'<circle cx="840" cy="{y+150}" r="12" fill="#e8f1f5"/><text x="860" y="{y+130}" font-size="22" font-weight="700" fill="#e8f1f5">Bodensee</text>'
    s+=f'<circle cx="250" cy="{y+275}" r="10" fill="#e8f1f5"/><text x="150" y="{y+260}" font-size="22" font-weight="700" fill="#e8f1f5">Genfersee</text>'
    s+=f'<path d="M820 {y+165} Q600 {y+215} 280 {y+270}" stroke="#9fb4ff" stroke-width="10" fill="none" stroke-linecap="round"/>'+arrow(330,y+262,255,40,'#9fb4ff',10)
    s+=f'<text x="470" y="{y+190}" font-size="24" font-weight="800" fill="#9fb4ff">Düse</text>'
    y+=520
    t,y=text(60,y,'Liegt ein Hoch im Norden und tieferer Druck im Süden, strömt kalte Luft von Nordost ins Schweizer Mittelland.',27,500,'#c8d7de',960,1.32); s+=t
    t,y=text(60,y+16,'Zwischen Jura und Alpen wird es immer enger – die Bise wird zum Genfersee hin stärker. Der Bodensee ist ihre Eingangstür.',27,500,'#c8d7de',960,1.32); s+=t
    return s
slide(2,d2,'1 · Entstehung','Ein Hoch im Norden, eine Düse im Westen'); out('bise',2)
def d3(ty):
    data={'lindau':(14.4,44),'fn':(11.6,57),'kn':(10.9,52),'gut':(11.4,46),'altenrhein':(8.5,44),'rohrspitz':(7.2,30),'bregenz':(7.1,23)}
    s=lakemap(60,ty+60,data,'#9fb4ff')
    y=ty+640
    t,y=text(60,y,'3. November, Mittag: Überall Nordost. Vor Lindau 14 kn, in Friedrichshafen, Konstanz und Güttingen 11 kn.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'In der Bregenzer Bucht nur 7 kn: Hier kommt die Bise über Land an und wird gebremst.',28,800,'#9fb4ff',960,1.32); s+=t
    return s
slide(3,d3,'2 · Beispiel 3. November','Der ganze See bläst aus Nordost'); out('bise',3)
def d4(ty):
    labels=['6','','8','','10','','12','','14','','16','','18','','20','']
    bise=[14.5,12.5,12.7,14.8,14.3,15.1,15.3,13.6,13.6,14.2,14.3,14.4,14.5,14.7,13.2,12.9]
    west=[16.7,13.4,9.2,16.3,12.5,20.9,11.8,16.9,18.2,13.4,15.5,10.8,15.8,15.7,18.7,11.0]
    s=chart(110,ty+70,900,360,labels,[('Bise, 3. Nov.',bise,'#9fb4ff',False),('Westlage, 18. Nov.',west,'#ef8a5b',False)],24)
    y=ty+560
    t,y=text(60,y,'Stundenmittel in Lindau: Bei Bise liegt der Wind den ganzen Tag zwischen 12 und 15 kn. Bei Westlage springt er zwischen 9 und 21 kn.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'Darum lieben viele die Bise: Man kann sich auf sie verlassen.',28,800,'#9fb4ff',960,1.32); s+=t
    return s
slide(4,d4,'3 · Stetig','Bise gegen Westwind'); out('bise',4)
def d5(ty):
    days=['Do 29.','Fr 30.','Sa 31.','So 1.','Mo 2.','Di 3.','Mi 4.']; v=[10.9,9.6,11.1,12.6,11.0,11.5,12.2]
    s=''; x0,y0,h=110,ty+90,340
    for i,(d,k) in enumerate(zip(days,v)):
        x=x0+i*130; bh=k/16*h
        s+=f'<rect x="{x}" y="{y0+h-bh:.0f}" width="90" height="{bh:.0f}" rx="10" fill="#9fb4ff" fill-opacity="{0.55 if i!=3 else 1}"/>'
        s+=f'<text x="{x+45}" y="{y0+h-bh-14:.0f}" font-size="24" font-weight="800" fill="#e8f1f5" text-anchor="middle">{k:.0f}</text>'
        s+=f'<text x="{x+45}" y="{y0+h+36}" font-size="21" font-weight="600" fill="#8aa6b3" text-anchor="middle">{d}</text>'
    s+=f'<text x="{x0}" y="{y0-30}" font-size="21" fill="#8aa6b3">Friedrichshafen, Tagesmittel 9–17 Uhr, kn – jeden Tag aus Nordost</text>'
    y=y0+h+110
    t,y=text(60,y,'Solange das Hoch steht, bleibt die Bise. Ende Oktober hielt sie sieben Tage am Stück.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'Mittendrin: unser Segeltag am 1. November von Hard nach Nonnenhorn.',28,800,'#9fb4ff',960,1.32); s+=t
    return s
slide(5,d5,'4 · Ausdauer','Eine Woche Bise'); out('bise',5)
def d6(ty):
    s=''; y=ty+40
    b,y=bullets(y,['Warm anziehen: Die Bise bringt kalte Luft. Bei 12 kn fühlen sich 5 °C deutlich kälter an.','Im Winter oft Hochnebel darüber. Je stärker die Bise, desto höher liegt seine Obergrenze.','Meist trocken. Bringt sie Wolken und Regen, heißt sie „schwarze Bise“.'],dot='#9fb4ff'); s+=b
    s+=f'<rect x="60" y="{y+20}" width="960" height="220" rx="22" fill="#112230" stroke="#9fb4ff" stroke-width="3"/>'
    t,_=text(96,y+82,'Bise oder Westwind?',32,800,'#9fb4ff',890,1.25); s+=t
    t,_=text(96,y+132,'Was segelst du lieber – stetig und kalt oder böig mit Schüben? Schreib es in die Kommentare.',26,500,'#e8dcc4',890,1.32); s+=t
    t,_=text(60,y+310,'Quellen: SRF Meteo, MeteoSchweiz, Messdaten DWD/MeteoSchweiz/GeoSphere. Kein Meteorologe am Werk.',22,500,'#8aa6b3',960,1.3); s+=t
    return s
slide(6,d6,'5 · Für Segler','Was das auf dem Wasser heißt'); out('bise',6)

# ================= WESTLAGE =================
N=6
cover('west','Windsysteme · Teil 4','Westlage – Wind am See, Schnee in Damüls','Warum aus Westen der meiste Wind kommt.',['#ef8a5b','#9fb4ff'],[70,60])
def e2(ty):
    s=''; y=ty+40
    s+=f'<rect x="60" y="{y}" width="960" height="400" rx="22" fill="#112230"/>'
    for r in (40,75,110,145):
        s+=f'<ellipse cx="260" cy="{y+190}" rx="{r*1.3}" ry="{r}" fill="none" stroke="#3d6577" stroke-width="2"/>'
    s+=f'<text x="242" y="{y+204}" font-size="40" font-weight="800" fill="#ef8a5b">T</text><text x="150" y="{y+30}" font-size="21" font-weight="600" fill="#8aa6b3">Tief über der Nordsee</text>'
    for k in range(3): s+=arrow(470+k*150,y+250+k*12,95,110,'#ef8a5b',8)
    s+=f'<circle cx="900" cy="{y+300}" r="12" fill="#e8f1f5"/><text x="840" y="{y+350}" font-size="22" font-weight="700" fill="#e8f1f5">Bodensee</text>'
    s+=f'<path d="M700 {y+60} Q690 {y+160} 640 {y+380}" stroke="#9fb4ff" stroke-width="6" fill="none"/>'
    for k in range(5): s+=f'<path d="M{694-k*12} {y+90+k*60} l22 10 l-22 14Z" fill="#9fb4ff"/>'
    s+=f'<text x="720" y="{y+90}" font-size="21" font-weight="700" fill="#9fb4ff">Kaltfront</text>'
    y+=450
    t,y=text(60,y,'Tiefs ziehen vom Atlantik über Nordeuropa. Am Bodensee kommt der Wind dann aus Südwest bis West – oft mit Regen.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'Zieht die Kaltfront durch, dreht der Wind auf West bis Nordwest und kommt in Schüben, mit Schauern und kräftigen Böen.',27,500,'#c8d7de',960,1.32); s+=t
    return s
slide(2,e2,'1 · Entstehung','Tiefs vom Atlantik'); out('west',2)
def e3(ty):
    data={'fn':(20.9,244),'lindau':(16.9,237),'kn':(15.1,251),'gut':(10.7,252),'altenrhein':(8.2,242),'rohrspitz':(7.4,238),'bregenz':(5.4,140)}
    s=lakemap(60,ty+60,data,'#ef8a5b')
    y=ty+640
    t,y=text(60,y,'18. November, Mittag: Friedrichshafen 21 kn mit Böen bis 43 kn, Lindau 17 kn. Dazu den ganzen Tag Regen.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'Am Südufer kommt der Wind über Land und ist schwächer. Und in Bregenz kam er gar nicht an: Dort wehte schwacher Südost.',28,800,'#ef8a5b',960,1.32); s+=t
    return s
slide(3,e3,'2 · Beispiel 18. November','Am Nordufer bläst es am stärksten'); out('west',3)
def e4(ty):
    s=''; x0,y0=60,ty+60
    ex=''
    for (a,b,c,lab,lx,ly) in [((9.19,47.66),(9.684,47.54),'#ef8a5b','West: ~40 km',300,-10),((9.63,47.575),(9.49,47.482),'#9fb4ff','Bise: ~15 km',-200,60),((9.665,47.492),(9.68,47.545),'#f2c94c','Föhn: ~6 km',30,-30)]:
        x1,y1=proj(*a,x0,y0); x2,y2=proj(*b,x0,y0)
        ex+=f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 14"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="10" fill="{c}"/>'
        ex+=f'<text x="{(x1+x2)/2+lx:.0f}" y="{(y1+y2)/2+ly:.0f}" font-size="24" font-weight="800" fill="{c}">{lab}</text>'
    s+=lakemap(x0,y0,None,extra=ex)
    y=ty+590
    for i,(n,c,v) in enumerate([('West, 20 kn','#ef8a5b','ca. 1 m'),('Bise, 14 kn','#9fb4ff','ca. 0,5 m'),('Föhn, 20 kn','#f2c94c','ca. 0,4 m')]):
        x=60+i*325; s+=f'<rect x="{x}" y="{y}" width="300" height="130" rx="18" fill="#112230" stroke="{c}" stroke-width="3"/>'
        s+=f'<text x="{x+24}" y="{y+48}" font-size="23" font-weight="700" fill="{c}">{n}</text><text x="{x+24}" y="{y+104}" font-size="42" font-weight="800" fill="#e8f1f5">{v}</text>'
    y+=180
    t,y=text(60,y,'Wellen wachsen mit der Strecke, die der Wind über Wasser hat. Von Konstanz bis Lindau sind es rund 40 km.',25,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+10,'Schätzung mit einer Faustformel, keine Messung. Einzelne Wellen sind höher.',21,500,'#8aa6b3',960,1.3); s+=t
    return s
slide(4,e4,'3 · Wellen','Westwind hat den längsten Anlauf'); out('west',4)
def e5(ty):
    s=''; y=ty+40; base=y+380
    s+=f'<rect x="60" y="{base}" width="300" height="24" fill="#2b5876"/><text x="80" y="{base+64}" font-size="22" font-weight="700" fill="#9fd0f0">Bodensee 395 m</text>'
    s+=f'<path d="M360 {base+24} L360 {base} L520 {base-90} L640 {base-170} L760 {base-250} L860 {base-300} L1020 {base-260} L1020 {base+24}Z" fill="#1d3442" stroke="#3d6577" stroke-width="3"/>'
    s+=f'<text x="470" y="{base+64}" font-size="22" font-weight="700" fill="#8aa6b3">Bregenzerwald</text>'
    s+=f'<path d="M520 {base-180} Q620 {base-330} 820 {base-370} Q960 {base-380} 1000 {base-350} L960 {base-300} Q800 {base-300} 560 {base-160}Z" fill="#5d7684" fill-opacity=".9"/>'
    for k in range(9): s+=f'<text x="{640+k*40}" y="{base-240+(k%3)*24}" font-size="26" fill="#e8f1f5">*</text>'
    s+=f'<circle cx="860" cy="{base-300}" r="11" fill="#e8f1f5"/><text x="800" y="{base-240}" font-size="24" font-weight="800" fill="#e8f1f5">Damüls 1430 m</text>'
    for k in range(4): s+=arrow(90+k*70,base-130-k*20,75,60,'#ef8a5b',7)
    s+=f'<text x="80" y="{base-210}" font-size="22" font-weight="800" fill="#ef8a5b">feuchte Westluft</text>'
    y=base+120
    t,y=text(60,y,'Die feuchte Luft der Westlage trifft hinter dem See auf die ersten hohen Berge. Sie muss aufsteigen, kühlt ab und lädt ihre Feuchtigkeit ab.',27,500,'#c8d7de',960,1.32); s+=t
    t,_=text(60,y+16,'Damüls gilt als schneereichstes Dorf der Welt: im Mittel rund 9 Meter Neuschnee pro Winter. Wenn es am See bläst und regnet, schneit es oben oft kräftig.',28,800,'#9fb4ff',960,1.32); s+=t
    return s
slide(5,e5,'4 · Stau am Bregenzerwald','Der Wind am See, der Schnee in Damüls'); out('west',5)
def e6(ty):
    s=''; y=ty+40
    b,y=bullets(y,['Der Wind kommt in Schüben: Mittelwind und Böen können sich verdoppeln. Früh reffen.','Nach der Kaltfront dreht der Wind auf Nordwest – Schauer bringen kurze, harte Böen.','Bei Westwind ist die Welle vor Lindau und Wasserburg am höchsten. Am Südufer ist es ruhiger.'],dot='#ef8a5b'); s+=b
    s+=f'<rect x="60" y="{y+20}" width="960" height="220" rx="22" fill="#112230" stroke="#ef8a5b" stroke-width="3"/>'
    t,_=text(96,y+82,'Segeln oder Skifahren?',32,800,'#ef8a5b',890,1.25); s+=t
    t,_=text(96,y+132,'Bei Westlage hat man am Bodensee die Wahl. Wofür entscheidest du dich? Schreib es in die Kommentare.',26,500,'#e8dcc4',890,1.32); s+=t
    t,_=text(60,y+310,'Quellen: Damüls Tourismus, Messdaten DWD/MeteoSchweiz/GeoSphere. Kein Meteorologe am Werk.',22,500,'#8aa6b3',960,1.3); s+=t
    return s
slide(6,e6,'5 · Für Segler','Was das auf dem Wasser heißt'); out('west',6)
