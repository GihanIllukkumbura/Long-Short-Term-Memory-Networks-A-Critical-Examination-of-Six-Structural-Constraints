"""Run with Python 3.12, Matplotlib and NumPy."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Circle
import numpy as np
root=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
blue,green,pink,gold,peach='#dce7f3','#dff0e3','#f5dcdd','#faebc5','#fbe3d1'
ink='#182636'
def canvas(h):
    global a
    _,a=plt.subplots(figsize=(6,h/72))
    plt.subplots_adjust(0,0,1,1)
    a.set(xlim=(0,432),ylim=(h,0))
    a.axis('off')
def txt(x,y,s,z=9,b=False):
    a.text(x,y,s,ha='center',va='center',fontsize=z,weight='bold' if b else 'normal',color=ink)
def box(x,y,w,h,s,c=blue,z=9):
    a.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=4',fc=c,ec=ink,lw=.75))
    txt(x,y,s,z)
def arrow(x,y,u,v,head=True,c=ink):
    a.annotate('',(u,v),(x,y),arrowprops=dict(arrowstyle='-|>' if head else '-',color=c,lw=.9,shrinkA=0,shrinkB=0,mutation_scale=9))
def save(n):
    plt.savefig(root/'figures'/f'figure{n:02}.png',dpi=600,bbox_inches='tight',pad_inches=.035)
    plt.close()

canvas(160)
red='#bd3236'
box(214,67,330,130,'','#f6f8f6')
arrow(4,23,81,23,False,red);arrow(99,23,177,23,False,red);arrow(195,23,427,23,True,red)
txt(22,12,'$C_{t-1}$');txt(410,12,'$C_t$')
arrow(4,117,281,117,False)
txt(21,106,'$h_{t-1}$')
arrow(39,141,39,117,False);txt(39,151,'$x_t$')
for x,s in zip([90,154,218,281],['σ','σ','tanh','σ']):
    box(x,88,43,20,s,peach)
    arrow(x,117,x,98)
    a.add_patch(Circle((x,117),1.7,color=ink))
arrow(90,78,90,32);txt(100,57,'$f_t$',10)
for x,u,s in [(154,177,'$i_t$'),(218,195,'$g_t$')]:
    arrow(x,78,x,55,False);arrow(x,55,u,55);txt(x+10,67,s,10)
arrow(186,46,186,32)
arrow(281,78,281,55,False);arrow(281,55,319,55,False)
arrow(319,55,319,88,False);arrow(319,88,337,88);txt(300,45,'$o_t$',10)
arrow(346,23,346,42,False,red)
a.add_patch(Circle((346,23),1.7,color=red))
box(346,52,40,20,'tanh',peach)
arrow(346,62,346,79);arrow(355,88,427,88);txt(410,77,'$h_t$')
for x,y,s in [(90,23,'×'),(186,23,'+'),(186,55,'×'),(346,88,'×'),(234,147,'×')]:
    a.add_patch(Circle((x,y),9,fc=gold,ec=ink,lw=.8));txt(x,y,s,11)
box(111,147,25,17,'σ',peach);txt(160,147,'Neural layer')
txt(283,147,'Pointwise op');arrow(335,147,358,147,False,red);txt(389,147,'Cell state')
save(1)

canvas(171)
for y,t in [(39,'$h_{t-1}$\n$\\in\\mathbb{R}^H$'),(111,'$x_t$\n$\\in\\mathbb{R}^I$')]:
    box(24,y,46,34,t);arrow(47,y,63,75+(y-75)/2)
box(105,75,84,54,'Concatenate\n$[h_{t-1},x_t]$\n$\\in\\mathbb{R}^{H+I}$',green)
for j,(title,k) in enumerate(zip(['Forget gate','Input gate','Candidate','Output gate'],'figo')):
    y=18+j*38
    op='σ' if k!='g' else r'\tanh'
    box(241,y,136,32,title+'\n$'+k+f'_t={op}(W_{k}[·]+b_{k})$')
    arrow(147,75,173,y);arrow(309,y,328,y)
box(379,56,102,88,'Cell state\n$C_t=f_t\\odot C_{t-1}$\n$+\\,i_t\\odot g_t$',gold)
box(379,132,102,32,'Hidden state\n$h_t=o_t\\odot\\tanh(C_t)$',gold)
arrow(379,100,379,116)
txt(216,162,r'Each gate: $W\in\mathbb{R}^{H\times(H+I)},\, b\in\mathbb{R}^H$    Parameters: $4H(H+I+1)$    $\odot$ element-wise product',8.5)
save(2)

canvas(129)
steps=['Database searches\nIEEE Xplore, ACM Digital\nLibrary, arXiv, MDPI, PubMed','Deduplication by title,\nDOI or arXiv ID,\nand author/year','Title and abstract\nscreening','Full-text assessment\nagainst Section 3.2 criteria','Backward citation searches\nfor foundational studies','Retrospective classification\n22 primary studies and\n25 supporting references']
for j,s in enumerate(steps):
    x=[66,216,366,366,216,66][j]
    y=24 if j<3 else 87
    box(x,y,130,46,s,blue if j<5 else gold,8.6)
    if j in (0,1):arrow(x+65,y,x+85,y)
    if j in (3,4):arrow(x-65,y,x-85,y)
arrow(366,47,366,64)
txt(216,121,'Intermediate screening counts were unavailable.')
save(3)

canvas(135)
for j,(title,c,items) in enumerate([
 ('Computational',blue,['L1  Sequential processing\nbottleneck','L3  Computational parameter\noverhead']),
 ('Informational',green,['L2  Fixed-capacity memory bottleneck']),
 ('Practical',pink,['L4  Shortcut learning\nand metric illusion','L5  Hyperparameter\nsensitivity and\ninstability','L6  Interpretability\ndeficit and adversarial\nexposure'])]):
    y=22+j*45
    box(216,y,430,40,'',c);txt(47,y,title,9,True)
    w=334/len(items)
    for i,s in enumerate(items):
        box(94+w*(i+.5),y,w-5,34,s,'white',8.3 if j==2 else 9)
save(4)

canvas(144)
txt(105,8,'Recurrent processing',10,True);txt(324,8,'Parallel sequence processing',10,True)
a.axvline(213,color='0.65',ls=':',lw=.8)
for j,t in enumerate(['$h_1$','$h_2$','$h_3$','…']):
    x=17+46*j
    box(x,61,32,33,t);arrow(x+16,61,x+30,61)
txt(196,61,'$h_T$')
for x in range(265,416,47):
    for u in range(265,416,47):
        arrow(x,82,u,41,False,'#9aafca')
    box(x,31,29,20,'',peach);box(x,92,29,20,'')
txt(233,31,'out');txt(233,92,'in')
txt(105,125,'Each step requires the completed previous\nstate. The chain cannot be evaluated\nin parallel.',8.5)
txt(324,125,'Positions are combined without a temporal\nchain during training. Attention cost still\ngrows with length.',8.5)
save(5)

canvas(133)
for j,s in enumerate(['Learning rate\nand schedule','Hidden size\nand depth','Initialisation','Weight decay','Input and recurrent\ndropout','Gradient-clipping\nthreshold','Batch size and\nBPTT truncation']):
    x,y=(54+108*j,17) if j<4 else (70+146*(j-4),116)
    box(x,y,102 if j<4 else 136,31,s)
    arrow(x,32.5 if j<4 else 100.5,216+(x-216)*.72,49 if j<4 else 84)
box(216,66.5,265,35,'LSTM training outcome:\nseed-to-seed differences and instability',gold)
save(9)

canvas(125)
txt(66,7,'Opacity sources',9,True)
for j,s in enumerate(['Temporal coupling','Gate interaction','Saturating compression']):
    y=33+j*37;box(66,y,130,28,s);arrow(131,y,166,70+(j-1)*15)
box(226,70,120,56,'Compressed\nhidden state\n$h_t$',gold)
arrow(286,70,321,70);box(376,70,110,56,'Attribution\ndifficulty',pink)
save(10)

fig,a=plt.subplots(figsize=(6,2.4))
for h in [128,256,512]:
    a.loglog([50,10000],[50/h,10000/h],label=f'H = {h}')
a.set(xlabel='Sequence length T',ylabel='Dimensional ratio T / H',xlim=(50,10000),ylim=(.09,200))
a.axhline(1,color=ink,ls='--',lw=.8);a.text(54,1.15,'T = H')
a.legend(frameon=False,loc='upper left',fontsize=8)
save(6)

with (root/'data/summary.csv').open(encoding='utf-8-sig') as f:
    data={(r['model'],r['hidden']):r for r in csv.DictReader(f) if r['task']=='copy'}
rows=[data[k] for k in [('lstm','128'),('lstm','256'),('gru','128'),('tcn','32'),('transformer','64')]]
def values(k):return np.array([float(r[k]) for r in rows])
names=['LSTM 128','LSTM 256','GRU 128','TCN','Transformer']
fig,axes=plt.subplots(1,2,figsize=(6,2.15),sharey=True)
for a,title,p,c,b,s in zip(axes,['Global accuracy (%)','Copy recall (%)'],['global_accuracy_',''],['#426793','#bd6030'],[83.6,10],['Always blank = 83.6%','Uniform guessing = 10%']):
    m=values(p+'mean')
    a.barh(range(5),m,height=.55,color=c,xerr=values(p+'sd'),error_kw=dict(capsize=2,lw=1))
    a.axvline(b,color=ink,ls='--',lw=.9)
    a.set(yticks=range(5),yticklabels=names,xlim=(0,120),xticks=range(0,101,25),xlabel=s)
    a.set_title(title,fontsize=10)
    for j,v in enumerate(m):a.text(v+values(p+'sd')[j]+3,j,f'{v:.1f}'.removesuffix('.0'),va='center',fontsize=8)
axes[0].invert_yaxis()
fig.subplots_adjust(left=.15,right=.99,wspace=.12)
save(7)

fig,axes=plt.subplots(1,2,figsize=(6,1.94))
for a,title in zip(axes,['All models','Recurrent models']):
    a.axhline(10,color='#905412',ls='--',lw=1)
    a.axvline(83.6,color='black',ls=':',lw=1)
    for j,(n,m,c) in enumerate(zip(names,'os^D+',['#1676c5','#ef8612','#309545','#dc2332','#8143ba'])):
        if j>2 and a is axes[1]:break
        def interval(p):
            x=values(p+'mean')[j]
            return x,[[x-values(p+'min')[j]],[values(p+'max')[j]-x]]
        x,dx=interval('global_accuracy_');y,dy=interval('')
        a.errorbar(x,y,xerr=dx,yerr=dy,fmt=m,color=c,capsize=2,label=n,ms=5,lw=.85)
    a.set_title(title,fontsize=10);a.set_xlabel('Global accuracy (%)')
axes[0].set(xlim=(83,101),ylim=(-4,106),ylabel='Copy recall (%)')
axes[1].set(xlim=(83.45,85.6),ylim=(4,11.5),xticks=[83.5,84,84.5,85,85.5])
fig.subplots_adjust(wspace=.26,left=.09,right=.99)
fig.text(.54,-.16,'Dotted vertical line = always blank (83.6%)     Dashed horizontal line = chance (10%)',ha='center',fontsize=8)
fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.54,-.19),ncol=5,fontsize=8,frameon=False,columnspacing=1,handlelength=1)
save(8)

fig,axes=plt.subplots(1,2,figsize=(6,1.98))
for a,title,y,names,vs,low in [(axes[0],'Permuted MNIST','pMNIST accuracy (%)',['LSTM','TCN','Transformer','S4'],['95.11','97.2','97.9','98.70'],70),(axes[1],'Long Range Arena','LRA average (%)',['Transformer','S4'],['53.66','86.09'],0)]:
    a.bar(names,list(map(float,vs)),width=.64,color=['#4c72b0','#4c72b0','#55a868','#c44e52'][-len(vs):],ec=ink,lw=.6)
    a.set(ylim=(low,102),ylabel=y);a.set_title(title,fontsize=10,pad=10)
    a.tick_params(labelsize=8)
    for j,v in enumerate(vs):a.text(j,float(v)+.008*(102-low),v,ha='center',va='bottom',fontsize=8)
fig.subplots_adjust(left=.08,right=.995,wspace=.32)
save(11)
