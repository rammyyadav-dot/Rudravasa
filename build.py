from pathlib import Path
import json,re,os,datetime
site='https://rudravasatours.com'
phone=os.getenv('DESK','')
assert not phone or re.fullmatch('[1-9][0-9]{7,14}',phone)
def read(name):return [v.split('|') for v in Path(name+'.txt').read_text().splitlines()]
places=read('places')
routes=read('routes')
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
def url(kind,name):return '/'+kind+'/'+slug(name)+'/'
def link(kind,name):return f'<a href="{url(kind,name)}">{name}</a>'
def options(items):return ''.join(f'<option>{i}</option>' for i in items)
wa='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 18a10 10 0 1 1 4 3l-6 1z"/><path d="M8 6Q4 12 15 18L18 15 14 13 13 14 10 11 11 9Z" fill="currentColor" stroke="none"/></svg>'
logo='<a class="logo" href="/"><svg viewBox="0 0 50 50" fill="none" stroke="currentColor" stroke-width="2"><circle cx="25" cy="10" r="8" fill="#ff6b00" stroke="none"/><path d="M25 41Q7 27 25 10Q43 27 25 41ZM25 41Q6 40 3 19Q22 23 25 41Q44 40 47 19Q28 23 25 41ZM10 46H40"/></svg>Rudravasa</a>'
header=f'<header>{logo}<nav><a href="/#circuits">Circuits</a><a href="/#destinations">Destinations</a><a href="/#process">How it works</a><a href="/#agents">For agents</a></nav><button data-open>{wa} WhatsApp <span>Concierge</span></button></header>'
policy='Accommodation, private AC road transport, airport or station pickup and guided sightseeing are the baseline for a quote. Request vegetarian, Jain or sattvic meals in advance. Special puja offerings, camera and monument fees, Nepal visas and porterage are extra unless expressly included. All routes are suggestions. Confirm services in writing before booking.'
def art(i):
 sky,land,ink=[('#f7d2ad','#d88358','#763c31'),('#d7e6ea','#859b96','#304758'),('#ffe4bd','#dea97d','#845849'),('#f4dfbc','#d4a549','#72512c'),('#e8d7cc','#a78a81','#4a4053'),('#f6d5ba','#c78059','#793f2f'),('#cddedb','#8ca4a2','#2a5257'),('#dde4ef','#7e93a3','#33475b')][i]
 dome=['M-34 0Q-29 -52 0 -94Q29 -52 34 0','M-59 0A59 59 0 0 1 59 0H12V-70H-12V-58','M-35 0L-12 -77H12L35 0','M-29 0Q-55 -37 0 -72Q55 -37 29 0','M-45 0Q-58 -39 0 -79Q58 -39 45 0','M-22 0V-65L0 -99L22 -65V0','M-54 0L0 -44L54 0','M-36 0L-17 -82H17L36 0'][i]
 towers=''
 for x,y,k in [(190,162,.52),(370,153,.68),(247,151,.78),(312,133,1)]:
  towers+=f'<g transform="translate({x} {y}) scale({k})"><path fill="{ink}" d="{dome}Z M-3 0V-105H3V0Z M-47 0H47V80H-47Z"/><path stroke="{sky}" stroke-width="3" d="M-46 4H46M-45 10H45M-29 51V23M-14 51V23M0 51V23M14 51V23M29 51V23"/></g>'
 return f'<svg aria-hidden="true" viewBox="0 0 400 225"><path fill="{sky}" d="M0 0H400V225H0Z"/><circle cx="104" cy="86" r="42" fill="#fff4db"/><path fill="{land}" d="M0 128L65 103 163 151 230 94 300 142 400 82V225H0Z"/>{towers}<path fill="{ink}" d="M0 178L400 165V202H0Z"/><path stroke="{sky}" stroke-width="3" d="M0 187H166M44 194H311M174 211H397M15 217H220"/></svg>'
def quote(city,agent):
 extra='<label>Agency & room split<input name="Agency"></label>' if agent else ''
 return f'''<form class="quote"><h3>{'Net tariff request' if agent else 'Plan your journey'}</h3><small>Price on request</small>{extra}<label>Starting city<input name="Gateway" value="{city}"></label><label>Travel dates<input name="Dates" placeholder="Dates or flexible month"></label><label>Travellers<input name="Group" type="number" min="1" value="2" required></label><label>Meals<select name="Meals">{options(['Vegetarian','Jain','Sattvic','No preference'])}</select></label><label>Route, pace & stay<input name="Requests" placeholder="Stops, mobility, room type"></label><button>{wa} WhatsApp Quote</button><button type="button" class="dark" data-save>Download brief ↓</button><small>{'Review your message before sending.' if phone else 'Choose a recipient in WhatsApp. Direct desk number pending.'}</small></form>'''
pages=[]
def page(path,title,body,desc,city='',faq=[]):
 sku='RUD-%04d'%len(pages)
 agent=path.startswith('/b2b')
 q=quote(city,agent)
 desk=f'<a class="cta dark" href="tel:+{phone}">Call desk</a>' if phone else '<button class="dark" data-open>Trip desk</button>'
 data=[dict(**{'@type':'BreadcrumbList'},itemListElement=[{'@type':'ListItem','position':j+1,'name':n,'item':site+p} for j,(n,p) in enumerate(([('Home','/'),(title,path)] if path!='/' else [('Home','/')]))])]
 if faq:
  data.extend([{'@type':'TouristTrip','name':title,'description':desc,'url':site+path},{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in faq]}])
  body=f'<div class="wrap"><article><a href="/">Home</a> / {title}<h1>{title}</h1><b>{sku} · Price on request</b>{body}<p class="micro">Last reviewed for layout {datetime.date.today()} · Local details pending review. Planning estimates. Recheck local conditions.</p></article><aside>{q}</aside></div>'
 html=f'''<!doctype html><html lang="en-IN"><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Rudravasa</title><meta name="description" content="{desc}"><link rel="canonical" href="{site+path}"><link rel="stylesheet" href="/style.css"><script defer src="/app.js"></script><script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':data})}</script><body data-phone="{phone}" data-trip="{sku} · {title} · {'Net tariff request' if agent else 'Custom quote'}">{header}<main>{body}</main><footer>{logo}<a href="/llms.txt">Travel desk index</a><button data-open>Open trip desk</button></footer><dialog><button onclick="this.parentNode.close()" aria-label="Close">×</button>{q}</dialog><div class="mobile"><button data-open>{wa} WhatsApp Quote</button>{desk}</div></body></html>'''
 f=Path('.'+path+'index.html');f.parent.mkdir(exist_ok=True,parents=True);f.write_text(html)
 pages.append((path,title,sku,city,desc))
def listing(items):return '<ol>'+''.join('<li>'+x+'</li>' for x in items)+'</ol>'
tones=['#B45309','#1E40AF','#15803D','#0F766E','#6D28D9','#002D62','#002D62']
nights=[5,9,5,5,5,5,4,13]
tour=lambda i:routes[i][1]+' from '+routes[i][2]
agent=lambda i:routes[i][1]+' for agents'
gates=[('Varanasi','Delhi','Compare an overnight train to Varanasi Junction with a flight to VNS. Choose a refundable first night if the train arrives before dawn.'),('Bodh Gaya','Patna','Reserve a private road transfer via Jehanabad. A train to Gaya Junction still requires a separate car to Bodh Gaya.')]
cards=filters=''
for i,(faith,name,city,stops,months,note) in enumerate(routes):
 n=nights[i]
 cards+=f'<a class="card" href="{url("circuits",name)}" data-faith="{faith}" data-length="{n} nights" data-gate="{city}">{art(i)}<h3>{name} ↗</h3><span>{faith} · {city} · {n} nights</span><small>Price on request</small></a>'
 if i<7:filters+=f'<button value="{faith}" style="--tone:{tones[i]}">{faith}</button>'
home=f'''<section class="hero"><b>Private pilgrimages across India</b><h1>India’s tailor-made<br>spiritual DMC</h1><p>From a family’s first darshan to a monastery group’s return visit, we plan around your devotion, walking pace and daily rituals.</p><small>Varanasi · AI illustration</small></section>
<form class="finder"><label>Starting gateway<select id="gate"><option value="">All gateways</option>{options(sorted(set(r[2] for r in routes)))}</select></label><label>Duration<select id="length"><option value="">Any duration</option>{options([str(n)+' nights' for n in sorted(set(nights))])}</select></label><button class="dark">Explore circuits →</button><small>Price on request</small></form>
<section id="circuits"><b>Find your path</b><h2>Sacred circuits</h2><div class="filters"><button value="" class="active">All faiths</button>{filters}</div><div class="grid">{cards}</div><div id="empty" hidden>No matching sample. <button id="reset">Reset filters</button></div></section>
<section class="tint" id="process"><b>How it works</b><h2>A pilgrimage at your pace</h2><div class="grid"><div><h3>01 · Route</h3>Choose a gateway and tell us which sacred places matter most.</div><div><h3>02 · Pace & stay</h3>Allow time for prayer, meals and rest. Share your room and walking preferences.</div><div><h3>03 · WhatsApp desk</h3>Share the brief and request a written itinerary and itemised quote.</div></div></section>
<section id="destinations"><h2>Destination guides</h2><div class="grid">{''.join(link('destinations',p[0]) for p in places)}</div><h3>Gateway transfers</h3><div class="row">{''.join(link('gateways',b+' to '+a) for a,b,c in gates)}</div></section>
<section id="agents" class="tint"><h2>For travel agents</h2><p>Prepare a net tariff request for a group or private departure.</p><div class="row">{''.join(link('b2b',agent(i)) for i in (0,1,3))}</div><h3>What to expect</h3>{policy}</section>'''
page('/','India’s tailor-made spiritual DMC',home,'Explore private multi-faith pilgrimages across India and prepare a customised quote request.')
def detail(kind,title,i,city,desc,overview,plan,stay,reach,faq):
 panels=[overview,listing(plan),stay,reach,''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)]
 tabs=''.join('<button class="'+('active' if not j else '')+'">'+t+'</button>' for j,t in enumerate(['Overview','Suggested Itinerary','Stays','How to Reach','FAQs']))
 content=''.join('<div class="panel"'+(' hidden' if j else '')+'>'+v+'</div>' for j,v in enumerate(panels))
 image='<img src="/assets/river.webp" alt="Illustrated Varanasi waterfront">' if title=='Varanasi' else art(i)
 page(url(kind,title),title,f'<p>{desc}</p>{image}<div class="tabs">{tabs}</div>{content}<h3>Inclusions & exclusions</h3>{policy}',desc,city,faq)
def table(rows):return '<table>'+''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a,b in rows)+'</table>'
def distance(x):
 a,b=x.rsplit(' ',1);return a+' · about '+b+' km'
for name,k,a,r,reason,first,main,last,tip,peak in places:
 i=int(k);faith,hub,city,_,months,_=routes[i]
 airport,rail=map(distance,(a,r))
 desc=f'{name} is known for {reason}. Plan two nights, arriving via {a.rsplit(" ",1)[0]} airport or {r.rsplit(" ",1)[0]} station. Consider {months} for sightseeing. Expect heavier crowds around {peak}. For a quieter visit, choose a weekday outside the main celebrations and leave the first evening flexible.'
 etiquette=['Dress modestly and check temple lockers','Keep voices low and ask before photography','','Cover your head and leave shoes outside','','','Check the ashram dress code'][i]
 facts=table(zip(['Tradition','Airport','Railhead','Suggested stay','Etiquette','Best months'],[faith,airport,rail,'2 nights',etiquette,months]))
 plan=[f'Arrival day · Start with {first}. If the transfer runs late, have dinner near the hotel and move this visit to the last day.',f'Full day · Allow the morning for {main}. Leave the afternoon free for rest. Ask the host about evening worship before returning.',f'Departure · Consider {last} only if your onward connection allows. Leave luggage with the hotel and collect it before the transfer.']
 stay=f'''<h3>Choosing a base in {name}</h3><p>Compare a simple guesthouse within walking distance of {first} with a full-service hotel on a road your vehicle can reach. The closest address can still mean stairs, a busy crossing or a long detour with bags. Ask for the distance from the actual drop-off to reception.</p>
 <p>For a family stay, request adjacent rooms and check whether the lift operates before breakfast. For a group, confirm how many twin rooms share a floor, whether the dining room can serve everyone together and where the driver can wait. A premium room category alone tells you little about accessibility.</p>
 <p>If considering a religious guesthouse, check who can stay, what identification is needed, whether bathrooms are private and when the gates close. Match those hours to the visit to {main}. Confirm early arrival and late checkout charges separately.</p>'''
 reach=f'''<h3>Getting to {name}</h3><p>{airport} from the visitor area. {rail} by road from the same general area. These are approximate planning distances. Compare actual services for your dates before selecting a gateway. A direct train with a daytime arrival can leave more time for {first} than a flight with a long connection.</p>
 <p>Send your arrival number and the station name printed on the ticket. For a rail pickup, agree on an exit and a backup meeting point before departure. Ask who will meet you at the platform if you need help with bags. For an airport pickup, allow for baggage collection and give the driver a working contact number.</p>
 <p>During {peak}, ask the driver to check temporary road closures on the morning of travel. If a coach must stop outside the centre, confirm the cost and capacity of smaller vehicles for the last stretch. Keep enough time to reunite the group before the return journey.</p>'''
 faq=[(f'When is {name} busiest?',f'Plan for longer queues during {peak}. Ask about local processions and closures before committing to a timed visit.'),(f'Can I shorten my stay in {name}?',f'With one night, prioritise {main}. Leave {last} for another visit if departure is early.'),('What should a traveller with limited mobility check?',tip)]
 overview=f'''{facts}<h3>Sacred rhythm in {name}</h3>{listing(plan)}
 <h3>Local access and mobility</h3><p>{tip}</p><p>Before setting out for {main}, ask the local host to describe the route from the vehicle to the entrance. Count steps in both directions and identify a seat near the meeting point. If a wheelchair is needed, check the surface, ramp width and whether a companion can enter through the same gate. Verify any senior queue directly with the site. Priority entry cannot be promised.</p>
 <p>For {last}, ask whether an e-rickshaw or other authorised local transfer can reach the entrance. Where a carrying service is appropriate, confirm doli availability and charges locally. Agree on a return point with the driver before the group separates.</p>
 <h3>Prayer and personal belongings</h3><p>{etiquette}. Check whether bags, phones or cameras must stay outside. Take a paper copy of the hotel address and arrange a meeting time in case the group cannot use phones. Ask where to collect shoes before joining a queue, since entrance and exit routes can differ.</p>
 <p>When another community is in prayer, give worshippers room to pass. Ask the attendant before making an offering or photographing a ceremony. If attending at a particular hour is central to the trip, confirm the schedule with the site the previous evening and leave the next appointment open.</p>
 <h3>Meals around your visit</h3><p>For an early departure to {main}, check whether breakfast can be packed. Specify pure vegetarian, Jain or sattvic requirements at the time of enquiry. Tell the kitchen which ingredients to exclude and whether separate preparation is essential. Confirm dinner before sunset if required. Recheck the plan on transfer days when lunch may be outside the hotel.</p>
 <h3>Extend the journey</h3><p>Compare the {link('circuits',hub)} circuit before booking a return ticket. Tell the desk whether {name} is the main purpose of the trip or a stop along the way. Protect a full morning here if the rest of the route involves frequent changes of hotel.</p>'''
 detail('destinations',name,i,name,desc,overview,plan,stay,reach,faq)
for i,(faith,name,city,stops,months,note) in enumerate(routes):
 sites=stops.split(',');n=nights[i]
 flow=' → '.join(link('destinations',s) if s in [p[0] for p in places] else s for s in sites)
 plan=[f'Arrive in {city}. Meet the driver and confirm the first pickup.']
 for j in range(n-1):
  ix=j*len(sites)//(n-1)
  s=sites[ix]
  p=next((p for p in places if p[0]==s),None)
  plan.append((f'{s} · Allow time for the transfer and ' + (p[6] if p else 'a first visit with a local host')+'.') if j==0 or (j-1)*len(sites)//(n-1)!=ix else f'{s} · Keep a second morning for prayer or rest before the next transfer.')
 plan.append('Arrange onward transport from '+sites[-1]+' with time for a final meal.')
 stay=f'Compare simple guesthouses with lift-equipped hotels in {sites[0]} and {sites[-1]}. Ask for written confirmation of step-free access and meal times. {note}'
 reach=f'Begin in {city}. Compare rail and air connections into the gateway before arranging the road transfer to {sites[0]}. Confirm the onward station separately for {sites[-1]}.'
 faq=[('Which months should I consider?',months+'. Confirm local calendars before booking.'),('What needs advance planning?',note)]
 tiers=table([(str(d)+' days',('Focus on '+sites[0] if d<n+1 else 'Allow time for '+' and '.join([sites[0],sites[-1]])+' with '+str(d-n-1)+' extra rest days')) for d in [5,7,10,14]])
 more=link('tours',tour(i)) if i<7 else 'Request a seasonal quote'
 detail('circuits',name,i,city,f'{faith} · {n} nights from {city}. '+note,flow+'<h3>Compare durations</h3>'+tiers+'<p>'+more+'</p>',plan,stay,reach,faq)
 if i<7:
  detail('tours',tour(i),i,city,f'Suggested {n+1}-day journey from {city} via {stops}. '+note,flow+listing(plan)+link('circuits',name),plan,stay,reach,faq)
 if i in (0,1,3):
  detail('b2b',agent(i),i,city,f'Request a private group net tariff from {city} for {n} nights covering {stops}.',flow+'<h3>Group operations</h3>'+note+'<p>Specify paying guests, tour leaders, single supplements, guide language, baggage and coach size. Request tax, cancellation and validity terms separately. Download the enquiry brief for your supplier.</p>'+link('tours',tour(i)),plan,stay,reach,faq)
for a,b,c in gates:
 i=int(a=='Bodh Gaya')
 detail('gateways',b+' to '+a,i,b,c,'Continue to '+link('destinations',a),['Confirm arrival details in '+b,'Coordinate transfer to '+a,'Check in before sightseeing.'],'Confirm a late check-in at '+a,c,[('How should I travel?',c),('Is the transfer confirmed?','Request a written pickup time and vehicle category.')])
assert len(pages)==len(set(p[0] for p in pages))==35
Path('llms.txt').write_text('# Rudravasa\n\n> India’s tailor-made spiritual DMC. Price on request. Suggested routes only.\n\nContact via the trip desk at '+site+('/ ('+phone+')' if phone else '/ (WhatsApp sharing only, direct number pending)')+'\n\n## Routes and guides\n'+''.join(f'- [{t}]({site+p}) — {sku}\n' for p,t,sku,c,d in pages))
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+site+p+'</loc></url>' for p,*_ in pages)+'</urlset>')
Path('briefs.json').write_text(json.dumps([dict(url=p,h1=t,sku=s,gateway=c,keyword=t+' '+{'b2b':'net tariff','destinations':'pilgrimage guide','gateways':'transfer'}.get(p.split('/')[1],'custom tour'),summary=d) for p,t,s,c,d in pages],ensure_ascii=False,indent=2))
