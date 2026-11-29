#!/usr/bin/env python3
"""Trace original engine(), then independently reconstruct its term ledger.
Usage: python audit_engine.py /path/to/extracted/rev6-root [output.csv]
Only execute the prefix before enumeration, in a trusted isolated review copy.
"""
import sys, ast, csv, hashlib, math
from pathlib import Path
from fractions import Fraction as F
if sys.flags.optimize: raise SystemExit('no -O')
root=Path(sys.argv[1]).resolve(); src=root/'conjecture20_manhattan/checks/step3_paw.py'
sys.path.insert(0,str(src.parent))
code=src.read_text(); tree=ast.parse(code)
# Preserve original function bodies. Execute definitions and identity checks only.
prefix=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='N0' for t in node.targets): break
    prefix.append(node)
ns={'__name__':'__referee__','__file__':str(src)}
exec(compile(ast.Module(body=prefix,type_ignores=[]),str(src),'exec'),ns)
assert ns['ok']
record={}
def trace(frame,event,arg):
    if frame.f_code is ns['engine'].__code__ and event=='return': record.update(frame.f_locals)
    return trace
sys.settrace(trace)
try: total,why=ns['engine'](200)
finally: sys.settrace(None)
assert why is None and total < F(1495,100)
# Independent ledger, not the original engine's ub_pow. Rational upper bounds use exact isqrt.
N=200; alpha=F(7,10); T=F(301,300); KC=F(2887,2500); rho=F(77,200)
assert KC**2 >= F(4,3) and rho**2 >= F(4,27)
def upper(x,h):
    q=x**h; k=10**12; r=math.isqrt((q.numerator*k*k)//q.denominator)+1
    out=F(r,k); assert out*out>q
    return out
assert (KC+upper(KC**2+F(N,2),1))**2 <= alpha*N
rows=[]
for p in [3,2,1,0]:
    for powers,v in ns['A'][p].items():
        i,j,k,l,m=powers; rows.append((f'A{p}',str(powers),abs(v)*T**(i+m)*rho**k*KC**l,-2*(4-p),2*j+3*k+l))
rows.append(('12D^2','direct',12*T*T,0,0))
for powers,v in ns['Jrest'].t.items():
    e,i,j,k,l,m=powers; rows.append(('12|s| via J',str(powers),2*abs(v)*T**(i+m)*rho**k*KC**l,2*(e-2),2*j+3*k+l))
assert [(c,a,b) for _,_,c,a,b in rows]==record['terms']
output=[]; totals={}
for label,powers,c,a,b in rows:
    qexp=b-2; nexp=a+max(qexp,0); assert nexp<=0
    val=c*(upper(alpha,qexp) if qexp>0 else 1)*(upper(F(N),nexp) if nexp else 1)
    output.append([label,powers,str(c),str(F(a,2)),str(F(b,2)),str(F(qexp,2)),str(F(nexp,2)),str(val),float(val)])
    totals[label]=totals.get(label,F(0))+val
assert sum(totals.values())==total
p=Path(sys.argv[2]) if len(sys.argv)>2 else Path('engine_term_ledger.csv')
with p.open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['source','powers','coefficient','n_exponent_before','Q_exponent_before','Q_exponent_after_division','n_exponent_after_max','exact_bound_at_200','decimal_display']);w.writerows(output)
print('source SHA256',hashlib.sha256(src.read_bytes()).hexdigest())
print('monomials',len(rows),'max final n exponent',max(F(row[6]) for row in output))
print('domain upper at 200',float((KC+upper(KC**2+100,1))**2),'limit',140)
for k,v in totals.items(): print(k, str(v), float(v))
print('EXACT TOTAL',total,'decimal',float(total)); print('PASS original engine ledger and independent arithmetic agree; exact total < 14.95 < 16')
