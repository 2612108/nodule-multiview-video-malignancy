"""Bài 6 figures drawn only from results/*.json (aggregate numbers; no patient images). -> manuscript/figures/*.png (600 dpi)
Figure 2 (clip construction with a real LIDC nodule) is dataset-derived and is NOT made here (kept out of git)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

R = "/home/smart/paper6/results"; O = "/home/smart/paper6/manuscript/figures"; os.makedirs(O, exist_ok=True)
J = lambda f: json.load(open(f"{R}/{f}"))
E, EJ, B, I, CS, ST = J("external.json"), J("external_vjepa2.json"), J("budget.json"), J("interpret.json"), J("encoder_compare_vjepa2.json"), J("cohort_stats.json")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
INK, MUTED, GRID = "#222222", "#666666", "#DDDDDD"
C1, C2, C3, C4 = "#0072B2", "#D55E00", "#009E73", "#7F7F7F"   # Okabe-Ito blue, vermillion, green; gray


def save(fig, name):
    fig.savefig(f"{O}/{name}.png", dpi=600, bbox_inches="tight"); fig.savefig(f"{O}/{name}.pdf", bbox_inches="tight"); plt.close(fig)


# Figure 1: participant/nodule flow
def fig1():
    fig, ax = plt.subplots(figsize=(7.0, 4.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    def box(x, y, w, h, t):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=INK, lw=0.8))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=7, color=INK)
    def arr(x1, y1, x2, y2): ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK))
    L, N = ST["luna25"], E["sets"]
    box(0.1, 4.6, 3.0, 1.1, f"Development: LUNA25\n{L['n']:,} nodules ({L['n_malig']:,} malignant)\n{L['n_pt']:,} participants\n5-fold participant-level CV")
    box(3.5, 4.6, 3.0, 1.1, f"NLST expert annotations\n{ST['nlst_all_lesions']:,} lesions")
    arr(5.0, 4.6, 5.0, 3.85)
    box(6.9, 3.85, 3.0, 0.75, f"Excluded: no reference standard\n{ST['nlst_unlabelled']:,} lesions")
    arr(5.0, 4.2, 6.9, 4.2)
    box(3.5, 2.75, 3.0, 1.1, f"Labelled lesions\n{N['all']['n']:,} nodules ({N['all']['n_malig']:,} malignant)\n{N['all']['n_pt']:,} participants")
    arr(5.0, 2.75, 5.0, 1.95); arr(5.0, 2.35, 6.9, 2.35)
    box(6.9, 2.0, 3.0, 0.75, f"Excluded: participant in LUNA25\n{N['all']['n_pt'] - N['independent']['n_pt']:,} participants, {N['all']['n'] - N['independent']['n']:,} nodules")
    box(3.5, 0.85, 3.0, 1.1, f"Primary external set\n(participants not in LUNA25)\n{N['independent']['n']:,} nodules ({N['independent']['n_malig']:,} malignant)\n{N['independent']['n_pt']:,} participants")
    box(6.9, 0.85, 3.0, 1.1, f"Brock-linked subset\n{E['hypotheses']['H2']['n']:,} nodules\n({E['hypotheses']['H2']['n_malig']:,} malignant)")
    arr(6.5, 1.4, 6.9, 1.4)
    box(0.1, 0.85, 3.0, 1.1, f"Interpretability: LIDC-IDRI\n{ST['lidc']['n']:,} nodules, {ST['lidc']['n_pt']:,} patients\nCIRDataset: {I['cir']['n_nodules']:,} nodules")
    save(fig, "Figure_1")


# Figure 3: AUC forest, primary external set, both encoders
def fig3():
    A, AJ, AV = E["sets"]["independent"]["auc"], EJ["sets"]["independent"]["auc"], J("external_videomaev2.json")["sets"]["independent"]["auc"]
    RV = J("review_p6.json")["size"]["independent"]["auc"]
    rows = [("3D CNN", A["CNN"], None, None), ("FMCIB probe", A["FMCIB"], None, None), ("Annotated diameter", RV["size_annot"], None, None), ("Automatic diameter", A["Size"], None, None)]
    rows += [(f"{k} {lab}", A[k], AJ[k], AV[k]) for k, lab in [("V1", "axial only"), ("V2", "3 axes"), ("V3", "13 axes, mean"), ("V4", "learned views")]]
    fig, ax = plt.subplots(figsize=(3.5, 3.7)); y = list(range(len(rows)))[::-1]
    for yi, (lab, a, b, c) in zip(y, rows):
        if b is None:
            ax.errorbar(a["est"], yi, xerr=[[a["est"] - a["ci"][0]], [a["ci"][1] - a["est"]]], fmt="^", color=C4, ms=4.5, lw=1, label="Comparators" if lab == "3D CNN" else None)
        else:
            ax.errorbar(a["est"], yi + 0.22, xerr=[[a["est"] - a["ci"][0]], [a["ci"][1] - a["est"]]], fmt="o", color=C1, ms=4, lw=1, label="VideoMAE" if lab.startswith("V1") else None)
            ax.errorbar(b["est"], yi, xerr=[[b["est"] - b["ci"][0]], [b["ci"][1] - b["est"]]], fmt="D", color=C2, ms=4, lw=1, label="V-JEPA 2" if lab.startswith("V1") else None)
            ax.errorbar(c["est"], yi - 0.22, xerr=[[c["est"] - c["ci"][0]], [c["ci"][1] - c["est"]]], fmt="s", color=C3, ms=3.5, lw=1, label="VideoMAE v2" if lab.startswith("V1") else None)
    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows]); ax.set_xlabel("AUC (95% CI), NLST independent set")
    ax.axvline(A["CNN"]["est"], color=MUTED, lw=0.9, ls="--", zorder=0); ax.grid(axis="x", color=GRID, lw=0.5); ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.35, -0.13), ncol=2, fontsize=6.5)
    save(fig, "Figure_3")


# Figure 4: calibration deciles (V4) and decision curves (independent; Brock-linked)
def fig4():
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.4))
    d = E["calibration_V4_independent"]["deciles"]; ax = axs[0]
    ax.plot([0, 1], [0, 1], color=GRID, lw=0.8); ax.plot([x["pred"] for x in d], [x["obs"] for x in d], "o-", color=C1, ms=3, lw=1)
    ax.set_xlabel("Predicted risk (V4)"); ax.set_ylabel("Observed proportion malignant"); ax.set_title("(A) Calibration", loc="left", fontsize=8)
    dc = E["decision_curve"]; t = dc["thresholds"]; ax = axs[1]
    ax.plot(t, dc["treat_all"], color=C4, lw=1, ls="--", label="Treat all"); ax.plot(t, dc["V4"], color=C1, lw=1.2, label="V4"); ax.plot(t, dc["CNN"], color=C3, lw=1.2, label="3D CNN")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("Threshold probability"); ax.set_ylabel("Net benefit"); ax.set_title("(B) Primary external set", loc="left", fontsize=8); ax.legend(frameon=False, fontsize=6.5)
    li = dc["linked"]; ax = axs[2]
    ax.plot(t, li["treat_all"], color=C4, lw=1, ls="--", label="Treat all"); ax.plot(t, li["V4"], color=C1, lw=1.2, label="V4"); ax.plot(t, li["Brock"], color=C2, lw=1.2, label="Brock")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("Threshold probability"); ax.set_title("(C) Brock-linked subset", loc="left", fontsize=8); ax.legend(frameon=False, fontsize=6.5)
    fig.tight_layout(); save(fig, "Figure_4")


# Figure 5: view budget
def fig5():
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    for key, col, mk, lab in [("fixed", C1, "o", "Fixed axes (mean pooling)"), ("learned", C2, "D", "Learned view weighting")]:
        r = B[key]; x = [v["n_axes"] for v in r]; ax.plot(x, [v["est"] for v in r], mk + "-", color=col, ms=4, lw=1.2, label=lab)
        ax.fill_between(x, [v["ci"][0] for v in r], [v["ci"][1] for v in r], color=col, alpha=0.12, lw=0)
    ax.set_xticks([1, 3, 7, 13]); ax.set_xlabel("Number of rotation axes"); ax.set_ylabel("AUC, NLST independent set"); ax.grid(axis="y", color=GRID, lw=0.5)
    ax.legend(frameon=False, fontsize=7); save(fig, "Figure_5")


# Figure 6: interpretability correlations (LIDC)
def fig6():
    L = I["lidc"]; feats = ["spiculation", "lobulation", "margin", "malignancy"]
    fig, ax = plt.subplots(figsize=(3.5, 2.4)); x = range(len(feats)); w = 0.36
    ax.bar([i - w / 2 for i in x], [L[f"concentration_vs_{f}"]["rho"] for f in feats], w, color=C1, label="Weight concentration")
    ax.bar([i + w / 2 for i in x], [L[f"oblique_weight_vs_{f}"]["rho"] for f in feats], w, color=C2, label="Weight on oblique axes")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xticks(list(x)); ax.set_xticklabels([f.capitalize() for f in feats]); ax.set_ylabel("Spearman rho")
    ax.legend(frameon=False, fontsize=7, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0)); save(fig, "Figure_6")


if __name__ == "__main__":
    for f in (fig1, fig3, fig4, fig5, fig6): f()
    print(sorted(os.listdir(O)))
