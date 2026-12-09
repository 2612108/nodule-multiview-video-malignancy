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
INK, MUTED, GRID = "#222222", "#666666", "#DDDDDD"; GRIS = "#7F7F7F"
C1, C2, C3, C4 = "#0072B2", "#D55E00", "#009E73", "#7F7F7F"   # Okabe-Ito blue, vermillion, green; gray


def save(fig, name):
    fig.savefig(f"{O}/{name}.png", dpi=600, bbox_inches="tight", facecolor="white"); fig.savefig(f"{O}/{name}.pdf", bbox_inches="tight"); plt.close(fig)
    from PIL import Image as _I; _im = _I.open(f"{O}/{name}.png"); _I.alpha_composite(_I.new("RGBA", _im.size, "white"), _im.convert("RGBA")).convert("RGB").save(f"{O}/{name}.png", dpi=(600, 600))  # JMI: no alpha channel


# Figure 1: participant/nodule flow
def fig1():
    fig, ax = plt.subplots(figsize=(7.0, 5.0)); ax.axis("off"); ax.set_xlim(0, 10.3); ax.set_ylim(-1.2, 6)
    def box(x, y, w, h, t):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=INK, lw=0.8))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=7, color=INK)
    def arr(x1, y1, x2, y2): ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", lw=0.7, color=INK, shrinkA=0, shrinkB=0))
    L, N = ST["luna25"], E["sets"]
    box(0.1, 4.6, 3.0, 1.1, f"Development: LUNA25\n{L['n']:,} nodules ({L['n_malig']:,} malignant)\n{L['n_pt']:,} participants\n5-fold participant-level CV")
    box(3.8, 4.6, 3.0, 1.1, f"NLST expert annotations\n{ST['nlst_all_lesions']:,} lesions")
    arr(5.3, 4.6, 5.3, 3.85)
    box(7.2, 3.85, 3.0, 0.75, f"Excluded: no reference standard\n{ST['nlst_unlabelled']:,} lesions")
    arr(5.3, 4.2, 7.2, 4.2)
    box(3.8, 2.75, 3.0, 1.1, f"Labeled lesions\n{N['all']['n']:,} nodules ({N['all']['n_malig']:,} malignant)\n{N['all']['n_pt']:,} participants")
    arr(5.3, 2.75, 5.3, 1.95); arr(5.3, 2.35, 7.2, 2.35)
    box(7.2, 2.0, 3.0, 0.75, f"Excluded: participant in LUNA25\n{N['all']['n_pt'] - N['independent']['n_pt']:,} participants, {N['all']['n'] - N['independent']['n']:,} nodules")
    box(3.8, 0.85, 3.0, 1.1, f"NLST independent set\n(participants not in LUNA25)\n{N['independent']['n']:,} nodules ({N['independent']['n_malig']:,} malignant)\n{N['independent']['n_pt']:,} participants")
    box(7.2, 0.85, 3.0, 1.1, f"Brock-linked subset\n{E['hypotheses']['H2']['n']:,} nodules\n({E['hypotheses']['H2']['n_malig']:,} malignant)")
    arr(6.8, 1.4, 7.2, 1.4)
    box(0.1, 0.85, 3.0, 1.1, f"Interpretability: LIDC-IDRI\n{ST['lidc']['n']:,} nodules, {ST['lidc']['n_pt']:,} participants\nCIRDataset: {I['cir']['n_nodules']:,} nodules")
    DL_ = J("dlcs_heldout.json"); RV_ = J("review_p6.json")["excluded"]
    box(0.1, -1.1, 3.0, 1.4, f"Held-out test: DLCS (Duke)\n{DL_['n_nodules']:,} nodules\n{DL_['n_participants']:,} participants\n{DL_['n_cancer_participants']:,} with cancer")
    SN = DL_["single_nodule_participants"]; arr(3.1, -0.4, 3.8, -0.4)
    box(3.8, -0.95, 3.0, 1.1, f"Sensitivity subset: one nodule\n{SN['n']:,} participants\n({SN['n_malig']:,} with cancer)\nlabel applies to the nodule")
    # models trained on LUNA25 are applied (frozen) to every evaluation set: trunk in the gap between the columns
    ax.plot([1.6, 1.6, 3.45, 3.45], [4.6, 4.35, 4.35, 0.58], color=INK, lw=0.7)
    ax.text(3.38, 3.3, "trained models applied", rotation=90, fontsize=6, ha="right", va="center", color=INK)
    arr(3.45, 1.4, 3.8, 1.4)  # -> NLST independent set
    ax.plot([3.45, 1.6], [2.25, 2.25], color=INK, lw=0.7); arr(1.6, 2.25, 1.6, 1.95)  # -> LIDC-IDRI (enters from the top)
    ax.plot([3.45, 1.6], [0.58, 0.58], color=INK, lw=0.7); arr(1.6, 0.58, 1.6, 0.3)  # -> DLCS (enters from the top)
    ax.text(7.25, 3.75, f"({RV_['independent']:,} in participants not in LUNA25,\n{RV_['total'] - RV_['independent']:,} in LUNA25 participants)", fontsize=6, va="top", color=INK)
    save(fig, "Figure_1")


# Figure 4: AUC forest, primary external set: comparators, and planar vs rendered V3 for each encoder (amendment A3)
def fig4_forest():
    A = E["sets"]["independent"]["auc"]; RV = J("review_p6.json")["size"]["independent"]["auc"]; RN = J("render_external.json")["sets"]["independent"]["auc"]
    DL = J("dlcs_heldout.json")["participant_level"]["auc"]
    ENCS = (("videomae-base", "VideoMAE-base", C1), ("vjepa2", "V-JEPA 2", C2), ("videomaev2", "VideoMAE v2", C3))
    rows = [("3D CNN", A["CNN"], GRIS, "^", False), ("FMCIB probe", A["FMCIB"], GRIS, "^", False), ("Annotated diameter", RV["size_annot"], GRIS, "^", False), ("Automatic diameter", A["Size"], GRIS, "^", False)]
    for e, lab, col in ENCS:
        rows += [(f"{lab}, planar", RN[f"planar_V3_{e}"], col, "o", True), (f"{lab}, rendered fixed", RN[f"render_fixed_V3_{e}"], col, "s", False), (f"{lab}, rendered adaptive", RN[f"render_adaptive_V3_{e}"], col, "D", False)]
    rows2 = [("Exam Lung-RADS", DL["lungrads"], GRIS, "v", False), ("3D CNN", DL["cnn"], GRIS, "^", False), ("FMCIB probe", DL["fmcib"], GRIS, "^", False), ("Box size", DL["box_mm"], GRIS, "^", False), ("Automatic diameter", DL["auto_mm"], GRIS, "^", False),
             ("Sybil (post hoc)", J("dlcs_extra.json")["auc"]["sybil"], GRIS, "^", False),
             ("LUNA25 baseline 3D (post hoc)", J("jmi_r2_posthoc.json")["dlcs"]["luna25_3d_auc"], GRIS, "^", False), ("LUNA25 baseline 2D (post hoc)", J("jmi_r2_posthoc.json")["dlcs"]["luna25_2d_auc"], GRIS, "^", False)]
    for e, lab, col in ENCS:
        rows2 += [(f"{lab}, planar", DL[f"planar_{e}"], col, "o", True), (f"{lab}, rendered fixed", DL[f"fixed_{e}"], col, "s", False), (f"{lab}, rendered adaptive", DL[f"adaptive_{e}"], col, "D", False)]
    fig, axs = plt.subplots(1, 2, figsize=(6.75, 5.6), gridspec_kw=dict(wspace=0.95))
    for ax, R_, ttl, xl, ref in ((axs[0], rows, "(a) NLST independent set (nodules)", (0.68, 1.0), A["CNN"]["est"]), (axs[1], rows2, "(b) DLCS held-out cohort (participants)", (0.62, 0.9), DL["cnn"]["est"])):
        y = list(range(len(R_)))[::-1]
        for yi, (lab, d, col, mk, hollow) in zip(y, R_):
            ax.errorbar(d["est"], yi, xerr=[[d["est"] - d["ci"][0]], [d["ci"][1] - d["est"]]], fmt=mk, color=col, mfc="white" if hollow else col, ms=4.2, lw=1, capsize=0)
        ax.set_yticks(y); ax.set_yticklabels([r[0] for r in R_], fontsize=8); ax.tick_params(axis="x", labelsize=8); ax.set_xlabel(f"AUC (95% CI); axis {xl[0]:.2f}–{xl[1]:.2f}")
        ax.axvline(ref, color=MUTED, lw=0.9, ls="--", zorder=0)
        ax.axhline(8.5, color=GRID, lw=0.8); ax.set_xlim(*xl); ax.set_ylim(-0.6, len(R_) - 0.1); ax.set_title(ttl, fontsize=9, loc="left", pad=14)
    save(fig, "Figure_4")


# Figure 4: calibration deciles (V4) and decision curves (independent; Brock-linked)
def fig4():
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.4))
    d = E["calibration_V4_independent"]["deciles"]; ax = axs[0]
    ax.plot([0, 1], [0, 1], color=GRID, lw=0.8); ax.plot([x["pred"] for x in d], [x["obs"] for x in d], "o-", color=C1, ms=3, lw=1)
    ax.set_xlabel("Predicted risk (V4)"); ax.set_ylabel("Observed proportion malignant"); ax.set_title("(a) Calibration", loc="left", fontsize=8)
    dc = E["decision_curve"]; t = dc["thresholds"]; ax = axs[1]
    ax.plot(t, dc["treat_all"], color=C4, lw=1, ls="--", label="Treat all"); ax.plot(t, dc["V4"], color=C1, lw=1.2, label="V4"); ax.plot(t, dc["CNN"], color=C3, lw=1.2, label="3D CNN")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("Threshold probability"); ax.set_ylabel("Net benefit"); ax.set_title("(b) Primary external set", loc="left", fontsize=8); ax.legend(frameon=False, fontsize=6.5)
    li = dc["linked"]; ax = axs[2]
    ax.plot(t, li["treat_all"], color=C4, lw=1, ls="--", label="Treat all"); ax.plot(t, li["V4"], color=C1, lw=1.2, label="V4"); ax.plot(t, li["Brock"], color=C2, lw=1.2, label="Brock")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("Threshold probability"); ax.set_title("(c) Brock-linked subset", loc="left", fontsize=8); ax.legend(frameon=False, fontsize=6.5)
    fig.tight_layout(); save(fig, "Figure_5")


# Figure 5: view budget
def fig5():
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    for key, col, mk, lab in [("fixed", C1, "o", "Fixed axes (mean pooling)"), ("learned", C2, "D", "Learned view weighting")]:
        r = B[key]; x = [v["n_axes"] for v in r]; ax.plot(x, [v["est"] for v in r], mk + "-", color=col, ms=4, lw=1.2, label=lab)
        ax.fill_between(x, [v["ci"][0] for v in r], [v["ci"][1] for v in r], color=col, alpha=0.12, lw=0)
    ax.set_xticks([1, 3, 7, 13]); ax.set_xlabel("Number of rotation axes"); ax.set_ylabel("AUC, NLST independent set"); ax.grid(axis="y", color=GRID, lw=0.5)
    ax.legend(frameon=False, fontsize=7); save(fig, "Figure_6")


# Figure 6: interpretability correlations (LIDC)
def fig6():
    L = I["lidc"]; feats = ["spiculation", "lobulation", "margin", "malignancy"]
    fig, ax = plt.subplots(figsize=(3.5, 2.4)); x = range(len(feats)); w = 0.36
    ax.bar([i - w / 2 for i in x], [L[f"concentration_vs_{f}"]["rho"] for f in feats], w, color=C1, label="Weight concentration")
    ax.bar([i + w / 2 for i in x], [L[f"oblique_weight_vs_{f}"]["rho"] for f in feats], w, color=C2, label="Weight on oblique axes")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xticks(list(x)); ax.set_xticklabels([f.capitalize() for f in feats]); ax.set_ylabel("Spearman rho")
    ax.legend(frameon=False, fontsize=7, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0)); save(fig, "Figure_7")


if __name__ == "__main__":
    for f in (fig1, fig4_forest, fig4, fig5, fig6): f()
    print(sorted(os.listdir(O)))
