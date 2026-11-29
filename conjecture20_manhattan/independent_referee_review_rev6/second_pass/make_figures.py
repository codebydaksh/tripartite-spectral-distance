#!/usr/bin/env python3
"""Reproduce educational illustrations; not proof certificates."""
from pathlib import Path
import csv, collections
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'figures';OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150,'svg.hashsalt':'manhattan-ref6-review'})
NAVY='#173450';BLUE='#297d9b';TEAL='#25817a';ORANGE='#c47b32';GRAY='#64748b';RED='#a53d3d'
def save(fig,name):
    fig.savefig(OUT/(name+'.png'),dpi=180,bbox_inches='tight',facecolor='white')
    fig.savefig(OUT/(name+'.svg'),bbox_inches='tight',facecolor='white',metadata={'Date':None})
    plt.close(fig)
# 1. Structure diagram; explanatory thresholds are derived in report.
fig,ax=plt.subplots(figsize=(10,7.5));ax.set_xlim(0,10);ax.set_ylim(0,10);ax.axis('off')
fig.text(.07,.965,'Manhattan proof: reducing the infinite graph universe',fontsize=18,weight='bold',color=NAVY)
fig.text(.07,.925,'Corrected proof strategy for n ≥ 3; assume a nonbenchmark competitor has σ < Tₙ.',fontsize=11,color=GRAY)
def node(x,y,w,h,text,fc='#edf4f8',ec=BLUE):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=.045,rounding_size=.09',linewidth=1.4,facecolor=fc,edgecolor=ec));ax.text(x,y,text,ha='center',va='center',color=NAVY,fontsize=10.5)
def arrow(x1,y1,x2,y2):ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',lw=1.2,color=GRAY))
node(5,9.1,5.6,.72,'All simple graphs on 3n vertices')
node(5,7.8,5.6,.82,'Cographs (induced P₄ excluded)\nσ ≥ √5 − 1 > Tₙ for noncographs')
node(5,6.35,5.6,.92,'At most two negative eigenvalues\nCograph spectrum avoids (−1, 0)')
node(5,4.94,5.6,.82,'Twin-reduced graph, excluding isolates')
for yy,yy2 in [(8.72,8.22),(7.37,6.82),(5.87,5.36)]:arrow(5,yy,5,yy2)
for x,label in [(1.2,'K₂'),(3.7,'K₃'),(6.3,'Paw'),(8.8,'2K₂')]:
    node(x,3.55,2.1,.65,label,fc='#f5f7fa');arrow(5,4.52,x,3.90)
node(1.2,2.2,2.1,.76,'Bipartite\nexcluded',fc='#f8ebeb',ec=RED)
node(3.7,2.2,2.1,.76,'Tripartite\nProp. 5',fc='#e8f5ef',ec=TEAL)
node(6.3,2.2,2.1,.76,'Paw blow-ups\nProps. 8–10',fc='#e8f5ef',ec=TEAL)
node(8.8,2.2,2.1,.76,'Bipartite\nexcluded',fc='#f8ebeb',ec=RED)
for x in [1.2,3.7,6.3,8.8]:arrow(x,3.2,x,2.6)
node(5,.8,5.6,.8,'No remaining competitor below Tₙ\n(after the manuscript corrections)',fc='#e8f5ef',ec=TEAL)
arrow(3.7,1.8,4.2,1.2);arrow(6.3,1.8,5.8,1.2)
fig.text(.07,.025,'Illustration of the proof dependency chain; not an independent certificate.',color=GRAY,fontsize=9)
save(fig,'01_structural_reduction')
# 2. Benchmark and structural threshold. Use stable cubic eigenvalue of weighted symmetric quotient for display.
n=np.arange(3,201);d=[]
for k in n:
    r=np.linalg.eigvalsh(np.array([[0,k,np.sqrt(k*(k-1)),0],[k,0,np.sqrt(k*(k-1)),0],[np.sqrt(k*(k-1)),np.sqrt(k*(k-1)),0,np.sqrt(k-1)],[0,0,np.sqrt(k-1),0]]));d.append(2*(2*k-r[-1]))
fig,ax=plt.subplots(figsize=(9,5.4));ax.plot(n,d,label='Hₙ distance (numerical illustration)',lw=2.3,color=BLUE);ax.plot(n,1+2/(3*n),label='Proof threshold Tₙ = 1 + 2/(3n)',lw=2,color=ORANGE,ls='--');ax.axhline(np.sqrt(5)-1,color=RED,lw=1.5,ls=':',label='Induced P₄ lower bound √5 − 1');ax.axhline(1,color=GRAY,lw=1,ls='--');ax.set_xscale('log');ax.set_xlabel('n (log scale)');ax.set_ylabel('Manhattan spectral distance');ax.set_title('Benchmark distance and exclusion threshold',loc='left',weight='bold',color=NAVY);ax.legend(frameon=False,fontsize=9);ax.grid(alpha=.18);fig.text(.11,.015,'Exact argument: 1 < σ(Hₙ) < Tₙ for all n ≥ 3. Curves are for visualization only.',fontsize=9,color=GRAY);fig.subplots_adjust(bottom=.16);save(fig,'02_distance_thresholds')
# 3. Exact term ledger contribution and exponent distribution.
rows=list(csv.DictReader((ROOT/'evidence/engine_term_ledger.csv').open()));groups=collections.defaultdict(F)
for r in rows:groups[r['source']]+=F(r['exact_bound_at_200'])
order=['12D^2','12|s| via J','A3','A2','A1','A0'];names=['12D²/Q','12|s|/Q via J','A₃','A₂','A₁','A₀'];vals=[float(groups[k]) for k in order]
fig,ax=plt.subplots(figsize=(9,4.9));cum=0
for v,col,lab in zip(vals,[BLUE,TEAL,ORANGE,'#8a9aad','#a8b3bf','#c2cad3'],names):ax.barh(0,v,left=cum,height=.45,color=col,label=lab);cum+=v
ax.axvline(16,color=RED,lw=2);ax.text(16,.37,'Contradiction threshold 16',ha='right',color=RED,weight='bold');ax.annotate(f'Exact bound ≈ {cum:.6f}\nMargin ≈ {16-cum:.6f}',xy=(cum,0),xytext=(12.2,-.52),arrowprops=dict(arrowstyle='->',color=NAVY),ha='center',color=NAVY);ax.set_xlim(0,16.6);ax.set_ylim(-.95,.75);ax.set_yticks([]);ax.set_xlabel('Upper bound for RHS / Q');ax.set_title('Proposition 9: original engine, traced term by term',loc='left',weight='bold',color=NAVY);ax.legend(loc='upper left',bbox_to_anchor=(0,-.18),ncol=3,frameon=False,fontsize=9);fig.subplots_adjust(bottom=.26);fig.text(.11,.02,'76 terms; 75 decreasing in n, 1 constant. Exact rational sum is below 14.95.',fontsize=9,color=GRAY);save(fig,'03_tail_certificate')
# 4. Coverage bypass, log scale shows count difference without hiding smaller bar.
fig,ax=plt.subplots(figsize=(9,4.8));names=['Weight triples','Root-certified survivors'];y=np.arange(2);full=[5895545,19000];short=[946,78];ax.barh(y-.17,full,.32,label='Required domain',color=BLUE);ax.barh(y+.17,short,.32,label='Shortened run (exit 0)',color=RED);ax.set_xscale('log');ax.set_xlim(25,2e7);ax.set_yticks(y,names);ax.invert_yaxis();ax.set_xlabel('Count (log scale)');ax.set_title('Verification defect: silent coverage truncation',loc='left',weight='bold',color=NAVY);ax.grid(axis='x',alpha=.15);ax.legend(frameon=False,loc='lower right');
for yy,a,b in zip(y,full,short):
    ax.text(a*1.12,yy-.17,f'{a:,}',va='center',color=NAVY,fontsize=10);ax.text(b*1.12,yy+.17,f'{b:,}',va='center',color=RED,fontsize=10)
fig.text(.11,.015,'The shortened run used STEP3_ENUM_NMAX=12 but still claimed n < 200. Fix before release.',fontsize=9,color=GRAY);fig.subplots_adjust(bottom=.17);save(fig,'04_coverage_bypass')
print('Generated four PNG and SVG figures.')
