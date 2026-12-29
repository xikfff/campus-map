import json,collections,math
data=json.load(open('map.json'))['elements']
nodes={i['id']:(round((i['lon']-114.257)*96000),round((30.4468-i['lat'])*111000)) for i in data if i['type']=='node'}
ways=[i for i in data if i['type']=='way']
def pos(i):
 pts=[nodes[j] for j in i['nodes']] if 'nodes'in i else [nodes[i['id']]]
 return tuple(round(sum(v)/len(v)) for v in zip(*pts))
import subprocess,re,pathlib
boundary=next(w['nodes'] for w in ways if w['id']==491613595)
def inside(n):
 if n in boundary:return True
 x,y=nodes[n]
 crossings=0
 for a,b in zip(boundary,boundary[1:]):
  u,v=nodes[a];p,q=nodes[b]
  if (v>y)!=(q>y) and x<u+(p-u)*(y-v)/(q-v):crossings+=1
 return crossings%2

shapes=[]; roads=[]; adj=collections.defaultdict(set)
for w in ways:
 t=w.get('tags',{}); ns=w['nodes']
 kind='water' if t.get('natural')=='water' else 'field' if t.get('leisure') in ('pitch','track','park','garden') else 'building' if 'building'in t else ''
 if kind and inside(ns[0]):shapes.append([kind,[nodes[n] for n in ns]])
 if t.get('highway') not in ('service','path','footway','steps','pedestrian','living_street','unclassified','tertiary') or t.get('foot',t.get('access')) in ('private','no') or 'tunnel'in t or t.get('area')=='yes':continue
 for a,b in zip(ns,ns[1:]):
  if inside(a) and inside(b):
   adj[a].add(b);adj[b].add(a)
   roads.append((a,b,t.get('name',''),int(t['highway']=='steps')))
# Keep the main connected pedestrian network.
groups=[]; unseen=set(adj)
while unseen:
 group=[unseen.pop()]
 for n in group:
  for j in sorted(adj[n]&unseen):group.append(j);unseen.remove(j)
 groups.append(group)
ids=sorted(max(groups,key=len)); idx={v:i for i,v in enumerate(ids)}
points=[nodes[i] for i in ids]
edges=[[idx[a],idx[b],max(1,round(math.dist(nodes[a],nodes[b]))),s,name] for a,b,name,s in roads if a in idx]
places={}
for i in data:
 name=i.get('tags',{}).get('name','').replace('武汉科技大学(黄家湖校区)','').lstrip('-')
 if not re.fullmatch('教[一二三四五六七八九十]+楼?(二区|三区)?|[南北][一二三四五六七八九十]+宿舍|[南北]苑(餐厅|足球场|篮球场|体育馆)|图书馆|工程实训中心|沁湖礼堂|张之洞塑像|沁湖体育馆|谢师亭|西大门入口|北[12]门|东门|南门|东南门|科大超市.*|菜鸟驿站|梅园|樱园',name):continue
 p=pos(i)
 if name=='菜鸟驿站':name=('南苑' if p[1]>500 else '北苑')+name
 j=min(range(len(ids)),key=lambda j:math.dist(p,points[j]))
 places[name]=[name,*p,j,round(math.dist(p,points[j]))]
P=list(places.values())
print(len(points),len(edges),len(P),[p for p in P if p[-1]>60])
payload=[(len(ids),len(edges),len(P)),*[e[:4] for e in edges],[p[3] for p in P]]
stdin='\n'.join(' '.join(map(str,row)) for row in payload)
subprocess.run(['g++','-std=c++17','-O2','router.cpp','-o','router'],check=True)
out=subprocess.check_output(['./router'],input=stdin,text=True)
trees=[list(map(int,line.split())) for line in out.splitlines()]
js=json.dumps([points,edges,P,shapes,[nodes[i] for i in boundary],trees],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
pathlib.Path('index.html').write_text(pathlib.Path('template.html').read_text().replace('DATA_HERE',js))
