"""AUC and log-loss progression figure of the final report (Fig. 4), validation 2023, vol_h1.

Usage: python Report/figures/make_progression.py [out.pdf]
Values are copied from the MindFlow result tables (Steps 4a, 6b, 6d, 6f, 6g, 7b+); the dashed line is
GBT-43 (gradient-boosted trees on 43 features) (Step 6b).
"""
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows=[("CNN, plain chart",0.6599,0.6418,"vol"),
("+ volatility band",0.6776,0.6348,"vol"),
("+ MA + 38 numbers (two inputs)",0.6848,0.6313,"vol"),
("+ multi-day RV (Fusion CNN)",0.6881,0.6297,"vol"),
("Canvas-K",0.6866,0.6292,"vol"),
("Canvas-F",0.6894,0.6278,"vol"),
("Canvas-F ×3 (seed ensemble)",0.6898,0.6276,"vol"),
("Canvas-S, distilled (78,914 p.)",0.6892,0.6280,"eff"),
("Canvas-F, 6 channels, half height",0.6889,0.6288,"eff")]
col={"vol":"#1f6f78","eff":"#7fbcc0"}
fig,axs=plt.subplots(1,2,figsize=(3.5,2.6),dpi=300,sharey=True,gridspec_kw={"wspace":0.08})
y=list(range(len(rows)))[::-1]
for ax,j,lo,hi,ref,lab,fmt in [(axs[0],1,0.655,0.701,0.6894,"AUC (higher is better)","{:.4f}"),(axs[1],2,0.6225,0.645,0.6287,"Log loss (lower is better)","{:.4f}")]:
    for yi,r in zip(y,rows):
        v=r[j]; ax.plot([lo if j==1 else hi, v],[yi,yi],color=col[r[3]],lw=2.2,solid_capstyle="butt")
        ax.plot(v,yi,"o",color=col[r[3]],ms=2.5)
        ax.text(v+(0.0007 if j==1 else -0.00035),yi,fmt.format(v),fontsize=4.3,ha="left",va="center")
    ax.axvline(ref,ls="--",color="#b5521b",lw=0.7)
    ax.text(ref,-0.55,"GBT-43",color="#b5521b",fontsize=4.5,ha="center")
    ax.set_xlim(lo,hi); ax.set_xlabel(lab,fontsize=5.5); ax.tick_params(axis="x",labelsize=4.8)
    for s in ("top","right"): ax.spines[s].set_visible(False)
axs[1].invert_xaxis()
axs[0].set_yticks(y); axs[0].set_yticklabels([r[0] for r in rows],fontsize=5)
axs[0].set_ylim(-0.6,len(rows)-0.1)
plt.savefig(sys.argv[1] if len(sys.argv) > 1 else "auc_logloss_progression.pdf", bbox_inches="tight")
