"""CNN flow figure of the final report (Fig. 2): the chart CNN on the original 234 x 234 chart.

Usage: python Report/figures/make_cnn_flow.py [out.pdf]
Shapes follow MindFlow/code/chartcnn/models.py (776,450 parameters on any input height)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["Arial","Helvetica","DejaVu Sans"]})
EDGE="#2e1a47"
def cuboid(ax,x,y,fw,h,dx,dy,front,side,top):
    # front face bottom-left (x,y)
    ax.add_patch(Polygon([(x,y),(x+fw,y),(x+fw,y+h),(x,y+h)],fc=front,ec=EDGE,lw=1))
    ax.add_patch(Polygon([(x+fw,y),(x+fw+dx,y+dy),(x+fw+dx,y+h+dy),(x+fw,y+h)],fc=side,ec=EDGE,lw=1))
    ax.add_patch(Polygon([(x,y+h),(x+fw,y+h),(x+fw+dx,y+h+dy),(x+dx,y+h+dy)],fc=top,ec=EDGE,lw=1))
fig=plt.figure(figsize=(15.6,3.6)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,15.6); ax.set_ylim(0,3.6); ax.axis("off")
cy=2.2  # vertical centre of blocks
D=(1.05,0.75)  # perspective offset for the 78 width columns (input 234 -> larger)
P1,P2,P3="#55088a","#8a4fc4","#d9c8ec"
items=[  # x, front width, height, depth scale, colours, title, shape
 (0.3,0.13,1.75,1.3,("#262626","#5a5a5a","#8c8c8c"),"Input","1 × 234 × 234"),
 (2.75,0.26,1.65,1.0,(P1,P2,P3),"Conv block 1","64 × 42 × 78"),
 (5.0,0.45,1.18,1.0,(P1,P2,P3),"Conv block 2","128 × 21 × 78"),
 (7.35,0.72,0.80,1.0,(P1,P2,P3),"Conv block 3","256 × 10 × 78"),
 (10.0,0.72,0.42,1.0,(P2,P3,"#ece3f6"),"Pooled","256 × 4 × 78"),
]
ends=[]
for x,fw,h,s,c,t,sh in items:
    dx,dy=D[0]*s*0.9,D[1]*s*0.9
    y=cy-(h+dy)/2
    cuboid(ax,x,y,fw,h,dx,dy,*c)
    xc=x+(fw+dx)/2
    ax.text(xc,0.6,t,ha="center",fontsize=21,weight="bold"); ax.text(xc,0.05,sh,ha="center",fontsize=18,color="#444")
    ends.append((x,x+fw+dx))
# vector
vx=12.45; ax.add_patch(Polygon([(vx,cy-0.85),(vx+0.18,cy-0.85),(vx+0.18,cy+0.85),(vx,cy+0.85)],fc=P3,ec=EDGE,lw=1))
ax.text(vx+0.09,0.6,"Vector",ha="center",fontsize=21,weight="bold"); ax.text(vx+0.09,0.05,"79,872",ha="center",fontsize=18,color="#444")
# outputs
ox=13.75
for yy,lab in ((cy+0.3,"large"),(cy-0.3,"small")):
    ax.add_patch(Circle((ox,yy),0.17,fc="#8a00e0",ec=EDGE,lw=1)); ax.text(ox+0.3,yy,lab,va="center",fontsize=19)
ax.text(ox+0.35,0.6,"Output",ha="center",fontsize=21,weight="bold"); ax.text(ox+0.35,0.05,"P(large), P(small)",ha="center",fontsize=18,color="#444")
starts=[e[0] for e in ends[1:]]+[vx,ox-0.25]; stops=[e[1] for e in ends]+[vx+0.18]
labels=["5×3 conv","5×3 conv","5×3 conv","avg pool","flatten","linear"]
for a,b,l in zip(stops,starts,labels):
    m=(a+b)/2; ax.annotate("",xy=(b-0.08,cy-0.2),xytext=(a+0.08,cy-0.2),arrowprops=dict(arrowstyle="-|>",color="#555",lw=2,mutation_scale=16))
    ax.text(m,cy+0.02,l,ha="center",fontsize=14.5,color="#444")
import sys
out = sys.argv[1] if len(sys.argv) > 1 else "cnn_flow.pdf"
fig.savefig(out, bbox_inches="tight")
