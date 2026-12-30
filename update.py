"""Redraws the profile SVGs from live GitHub data. Needs GITHUB_TOKEN."""
import base64,json,os,datetime,urllib.request,xml.dom.minidom as X
from xml.sax.saxutils import escape
USER=os.environ.get('GH_USER','tanishqaryan9');O=''
def R(x,y,w,h,f,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace";SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
def T(x,y,s,sz,f,ff=SANS,w=400,e=''):return f'<text x="{x}" y="{y}" font-family="{ff}" font-size="{sz}" font-weight="{w}" fill="{f}" {e}>{s}</text>'
F=dict(zip("ABCDEHIJLMNOPQRSTUVY0279> ",[
"01110 10001 10001 11111 10001 10001 10001","11110 10001 10001 11110 10001 10001 11110","01111 10000 10000 10000 10000 10000 01111","11110 10001 10001 10001 10001 10001 11110","11111 10000 10000 11110 10000 10000 11111",
"10001 10001 10001 11111 10001 10001 10001","111 010 010 010 010 010 111","00111 00010 00010 00010 00010 10010 01100","10000 10000 10000 10000 10000 10000 11111","10001 11011 10101 10101 10001 10001 10001",
"10001 10001 11001 10101 10011 10001 10001","01110 10001 10001 10001 10001 10001 01110","11110 10001 10001 11110 10000 10000 10000","01110 10001 10001 10001 10101 10010 01101","11110 10001 10001 11110 10100 10010 10001",
"01111 10000 10000 01110 00001 00001 11110","11111 00100 00100 00100 00100 00100 00100","10001 10001 10001 10001 10001 10001 01110","10001 10001 10001 10001 10001 01010 00100","10001 10001 01010 00100 00100 00100 00100",
"01110 10001 10011 10101 11001 10001 01110","01110 10001 00001 00010 00100 01000 11111","11111 00001 00010 00100 01000 01000 01000","01110 10001 10001 01111 00001 00010 01100",
"100 010 001 010 100 000 000","000 000 000 000 000 000 000"]))
F["K"]="10001 10010 10100 11000 10100 10010 10001"
F.update({'1': '00100 01100 00100 00100 00100 00100 01110', '3': '11110 00001 00001 01110 00001 00001 11110', '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110', '6': '00110 01000 10000 11110 10001 10001 01110', '8': '01110 10001 10001 01110 10001 10001 01110'})
def P(x,y,s,u,f):
    o=''
    for c in s:
        g=F[c].split()
        for j,r in enumerate(g):
            for i,v in enumerate(r):
                if v=='1':o+=R(round(x+i*u,1),round(y+j*u,1),u,u,f)
        x+=(len(g[0])+1)*u
    return o
def save(n,w,h,body,css=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+(f'<style>{css}</style>' if css else '')+body+'</svg>'
    X.parseString(s);open(O+'assets/'+n+'.svg','w').write(s)
def card(x,y,w,h):return R(x,y,w,h,'#171b21','rx="14" stroke="#2a3038"')
CSS=".c{animation:c 22s linear infinite}@keyframes c{from{transform:translateX(-14px)}to{transform:translateX(48px)}}.s{animation:s 14s linear infinite}@keyframes s{to{transform:translateY(-37.8px)}}.m{animation:m 2.4s ease-out infinite}@keyframes m{to{transform:translateY(-6px);opacity:0}}.w{transform-origin:42px 78px;animation:w 5s ease-in-out infinite}@keyframes w{50%{transform:rotate(2deg)}}.b{transform-origin:184px 90px;animation:b 3.6s ease-in-out infinite}@keyframes b{50%{transform:scaleY(1.06)}}.t{transform-origin:176px 87px;animation:t 2.8s ease-in-out infinite}@keyframes t{50%{transform:rotate(-14deg)}}.z{animation:z 3s ease-out infinite}@keyframes z{from{opacity:0}30%{opacity:1}to{transform:translate(4px,-8px);opacity:0}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
def room(n,wall,stripe,trim,floor,line,frame):
    o='<clipPath id="r"><rect width="880" height="448" rx="12"/></clipPath><clipPath id="k"><rect x="10" y="14" width="48" height="38"/></clipPath><clipPath id="m"><rect x="84" y="30" width="56" height="32"/></clipPath><g clip-path="url(#r)"><g transform="scale(4)" shape-rendering="crispEdges">'
    o+=R(0,0,220,90,wall)+''.join(R(x,0,8,90,stripe,'opacity=".35"') for x in range(0,220,16))+R(0,88,220,2,trim)+R(0,90,220,22,floor)
    for y,s in((95,-2),(101,-6),(107,-10)):o+=''.join(R(s+46*i,y,44,1,line) for i in range(5))
    o+=R(8,12,52,42,frame)+R(10,14,48,38,'#8cc2fa')+'<g clip-path="url(#k)">'+R(44,19,8,8,'#f9da68')+R(43,21,10,4,'#f9da68')+'<g class="c">'+R(12,20,12,3,'#fff')+R(14,18,7,2,'#fff')+'</g></g>'+R(33,14,2,38,frame)+R(10,32,48,2,frame)+R(6,54,56,3,trim)
    o+=R(65,10,85,13,frame)+R(66,11,83,11,'#f2ead8')+P(69,13,'TANISHQ ARYAN',1,'#2b2118')
    o+=f'<circle cx="192" cy="16" r="7" fill="#f2ead8" stroke="{frame}" stroke-width="1.2"/><path d="M189 14L192 16L196.8 13.2" fill="none" stroke="#2b2118" stroke-width=".9"/>'
    for y in(44,62):o+=R(170,y,44,2,trim)+R(170,y+2,44,1,trim,'opacity=".7"')
    for x,y,w,c in((x,y,w,LANGS[i]) for i,(x,y,w) in enumerate(((171,32,7),(179,34,5),(185,35,3),(189,32,3),(193,32,3))[:len(LANGS)])):o+=R(x,y,w,44-y,c)+R(x,y+2,w,1,'#000','opacity=".3"')
    o+=R(82,28,60,36,'#3d4352')+R(84,30,56,32,'#131b34')+'<g clip-path="url(#m)"><g class="s">'
    o+=''.join(T(86,round(35+4.2*i,1),escape(s),2.6,'#c9d1d9' if s[:1]=='$' else '#8fdc9b',MONO) for i,s in enumerate(LOG*2))+'</g></g>'
    o+=R(66,66,92,4,'#664b36')+R(66,70,92,2,'#533b2c')+R(70,72,3,18,'#533b2c')+R(151,72,3,18,'#533b2c')+R(96,63,32,3,'#3d4352')+R(97,63,30,1,'#636a7a')
    o+=R(138,58,6,8,'#d9d2c3')+R(144,60,2,3,'#d9d2c3')+''.join(R(x,54,1,3,'#c9d1d9',f'class="m" style="animation-delay:{d}s"') for x,d in((139,0),(141,.5),(143,1)))
    o+=R(74,38,2,28,'#555a63')+R(70,34,12,5,'#f2cc60')+'<polygon points="70,39 82,39 92,66 62,66" fill="#f2cc60" opacity=".09"/>'+R(36,78,12,12,'#925e3e')+R(35,78,14,2,'#724b35')
    o+='<g class="w">'+''.join(R(*r,'#529d4f') for r in((41,62,2,16),(36,66,6,3),(43,64,7,3),(34,71,7,3),(44,70,6,3)))+'</g>'
    o+=''.join(R(*r,'#30353d') for r in((110,74,18,3),(124,60,3,16),(117,77,3,13)))
    o+='<g class="b">'+R(176,84,16,6,'#e1aa69')+R(188,81,6,5,'#e1aa69')+R(188,80,2,2,'#bb8448')+R(192,80,2,2,'#bb8448')+R(178,86,10,1,'#bb8448')+'</g><g class="t">'+R(170,86,7,2,'#bb8448')+'</g><g class="z"><path d="M196 72.5H200L196 77H200" fill="none" stroke="#9198a1" stroke-width=".8"/></g></g>'
    o+=T(866,438,'tanishqaryan.vercel.app',10,'#fff',SANS,600,'text-anchor="end" opacity=".6"')+'</g>'
    save(n,880,448,o,CSS)

Q="""query($u:String!,$from:DateTime!){user(login:$u){name avatarUrl(size:40) followers{totalCount} pullRequests{totalCount}
 year:contributionsCollection(from:$from){contributionCalendar{totalContributions}}
 last:contributionsCollection{totalCommitContributions contributionCalendar{weeks{contributionDays{contributionCount contributionLevel}}}}
 repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,orderBy:{field:PUSHED_AT,direction:DESC}){totalCount nodes{name isFork stargazerCount
 primaryLanguage{name color} defaultBranchRef{target{... on Commit{history(first:5){nodes{messageHeadline committedDate author{user{login}}}}}}}}}}}"""
def fetch():
    now=datetime.datetime.now(datetime.timezone.utc)
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':Q,'variables':{'u':USER,'from':f'{now.year}-01-01T00:00:00Z'}}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    r=json.load(urllib.request.urlopen(req))
    if 'errors' in r:raise SystemExit(r['errors'])
    u=r['data']['user'];img=urllib.request.urlopen(u['avatarUrl'])
    u['avatar']=f"data:{img.headers.get_content_type()};base64,"+base64.b64encode(img.read()).decode()
    return u
def streaks(days):
    best=run=0
    for d in days:
        run=run+1 if d else 0;best=max(best,run)
    # today may still be empty, so it does not break the streak
    cur=0
    for d in reversed(days if days and days[-1] else days[:-1]):
        if not d:break
        cur+=1
    return cur,best
def draw(u):
    global LOG,LANGS
    repos=[r for r in u['repositories']['nodes'] if not r['isFork'] and r['name'].lower()!=USER.lower()]
    commits=[]
    for r in repos:
        ref=r['defaultBranchRef']
        for c in (ref['target']['history']['nodes'] if ref else []):
            if (c['author']['user'] or {}).get('login','').lower()==USER.lower():commits.append((c['committedDate'],r['name'],c['messageHeadline']))
    commits.sort(reverse=True)
    LOG=['$ git log --oneline']+[f'{n}: {m}'[:44] for _,n,m in commits[:8]]
    LOG+=['']*(9-len(LOG))
    count={}
    for r in repos:
        l=r['primaryLanguage']
        if l:k=(l['name'],l['color'] or '#888888');count[k]=count.get(k,0)+1
    LANGS=[c for (_,c),_ in sorted(count.items(),key=lambda x:-x[1])[:5]]
    room('room-dark','#212433','#2a2e40','#533b2c','#382c24','#2e241e','#14151c')
    room('room-light','#efe6d6','#e6dac6','#6f4628','#c79a6b','#b88a5c','#3d3226')
    weeks=u['last']['contributionCalendar']['weeks']
    cur,best=streaks([d['contributionCount'] for w in weeks for d in w['contributionDays']])
    stars=sum(r['stargazerCount'] for r in u['repositories']['nodes'])
    now_on=escape(commits[0][1]) if commits else 'something new'
    G='#66bb5f'
    o=card(1,1,878,229)+P(36,40,'> ABOUT',3,G)+T(36,106,escape(u['name'] or USER),30,'#f4f6f8',w=700)+T(36,141,f'Full Stack Developer | Spring Boot | React | Python',17,'#d5dae0')
    o+=T(36,190,f"{u['followers']['totalCount']} followers · {u['repositories']['totalCount']} repositories · ★ {stars} stars",13,'#8b929c',MONO)
    o+=f'<image href="{u["avatar"]}" x="730" y="58" width="120" height="120" style="image-rendering:pixelated"/>';save('about',880,231,o)
    o=card(5,1,870,83)
    for x,v,l in((30,u['last']['totalCommitContributions'],'COMMITS'),(232,u['pullRequests']['totalCount'],'PULL REQS'),(434,stars,'STARS'),(636,f'{best}D','BEST STREAK')):o+=P(x,17,str(v),4,'#f4f6f8')+P(x,57,l,2,'#8b929c')
    save('stats',880,85,o)
    color={'NONE':'#1d222a','FIRST_QUARTILE':'#1f432b','SECOND_QUARTILE':'#2e6b38','THIRD_QUARTILE':'#52a44e','FOURTH_QUARTILE':'#6fd064'}
    o=card(1,1,878,263)+P(36,39,'> ACTIVITY',3,G)
    for i,w in enumerate(weeks[-26:]):
        for j,d in enumerate(w['contributionDays']):o+=R(36+i*16,87+j*16,13,13,color[d['contributionLevel']])
    for y,l,v in((92,'CURRENT STREAK',f'{cur} days'),(150,'BEST STREAK',f'{best} days'),(208,'THIS YEAR',u['year']['contributionCalendar']['totalContributions'])):o+=T(595,y,l,12,'#8b929c',MONO)+T(595,y+25,v,23,'#f4f6f8',w=700)
    save('activity',880,265,o)
if __name__=='__main__':
    os.makedirs('assets',exist_ok=True);draw(fetch())
