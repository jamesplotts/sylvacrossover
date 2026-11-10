import json,math,collections
F='/home/jamesp/.local/share/Steam/steamapps/common/Railroader/Railroader_Data/StreamingAssets/AssetPacksCore/nc-bryson-terrain/Data/Map.json'
m=json.load(open(F)); g=m['graph']; N=g['nodes']; S=g['segments']
def fwd(rot):
    p,y=math.radians(rot[0]),math.radians(rot[1]); return (math.sin(y)*math.cos(p),-math.sin(p),math.cos(y)*math.cos(p))
def norm(v): l=math.sqrt(sum(x*x for x in v)) or 1; return [x/l for x in v]
def ang(a,b): return math.degrees(math.acos(max(-1,min(1,sum(a[i]*b[i] for i in range(3))))))
def tdir(pos,rot,t):
    v=fwd(rot); return v if math.dist([pos[i]+v[i] for i in range(3)],t)<math.dist([pos[i]-v[i] for i in range(3)],t) else [-x for x in v]
def bez(A,B,n=40):
    pa,pb=A['position'],B['position']; vec=[pb[i]-pa[i] for i in range(3)]; mag=math.sqrt(sum(x*x for x in vec)); v4=norm(vec)
    v2=tdir(pa,A['rotation'],pb); v3=tdir(pb,B['rotation'],pa); n1=ang(v2,v4); n2=ang(v3,[-x for x in v4]); n3=n1+n2
    n4=0.35+0.06*min(1,max(0,(n3-45)/45)); c=math.cos(math.radians(n3*0.25)); n7=max(n4,1/(3*c*c)); n8=0.1*(n1-n2)/n3 if n3>3 else 0
    p1=[pa[i]+v2[i]*mag*(n7+n8) for i in range(3)]; p2=[pb[i]+v3[i]*mag*(n7-n8) for i in range(3)]
    return [[sum(w*q[i] for w,q in zip([(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3],[pa,p1,p2,pb])) for i in range(3)] for u in [k/n for k in range(n+1)]]
def seg(sid): s=S[sid]; return bez(N[s['a']],N[s['b']])
def length(pts): return sum(math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1))
