# Exact interval comparison over NetworkX's 156 graph-atlas representatives of order 6.
import sys
if sys.flags.optimize:
    raise SystemExit('Do not run with python -O')
import networkx as nx
import sympy as s
x=s.symbols('x')
G=nx.complete_multipartite_graph(2,2,2)
H=nx.Graph(); H.add_nodes_from(range(6))
H.add_edges_from([(i,j) for i in [0,1] for j in [2,3]]+[(4,i) for i in range(4)]+[(4,5)])
mu=[-2,-2,0,0,0,4]; out=[]
for g in nx.graph_atlas_g():
    if len(g)!=6 or nx.is_isomorphic(g,G):continue
    p=s.Poly(s.Matrix(nx.to_numpy_array(g,dtype=int)).charpoly(x).as_expr(),x)
    iv=[]
    for (a,b),m in p.intervals(eps=s.Rational(1,10**8)):
        iv.extend([(a,b)]*m)
    assert len(iv)==6
    lo=sum(max(a-t,t-b,0) for (a,b),t in zip(iv,mu))
    hi=sum(max(abs(a-t),abs(b-t)) for (a,b),t in zip(iv,mu))
    out.append((lo,hi,nx.is_isomorphic(g,H),nx.to_graph6_bytes(g,header=False).strip()))
assert len(out)==155
hh=[o for o in out if o[2]]
assert len(hh)==1 and hh[0][1]<min(o[0] for o in out if not o[2])
print('155 competitors, excluding K222; H2 uniquely nearest in atlas.')
for lo,hi,is_h,g6 in sorted(out)[:4]:print(g6, 'H2:',is_h,'exact interval:',lo,hi,'decimal display:',float(lo),float(hi))
