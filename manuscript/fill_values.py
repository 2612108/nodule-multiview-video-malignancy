"""Bài 6 (TLCR): fill {{key}} placeholders and [@cite] keys in manuscript_src.md from results/*.json and refs.json.
Writes manuscript_filled.md. Every number in the text comes from here.   python fill_values.py [--print]"""
import os, json, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../results"
J = lambda f: json.load(open(f"{R}/{f}"))
E, EJ, B, I, ST, GO = J("external.json"), J("external_vjepa2.json"), J("budget.json"), J("interpret.json"), J("cohort_stats.json"), J("gonogo.json")
PC, PJ, V4, V4J, EC = J("probe_cv.json"), J("probe_cv_vjepa2.json"), J("v4_cv.json"), J("v4_cv_vjepa2.json"), J("encoder_compare_vjepa2.json")
V = {}


def f3(x): return f"{x:.3f}"
def ci(d, nd=3): return f"{d['est']:.{nd}f} (95% CI: {d['ci'][0]:.{nd}f}–{d['ci'][1]:.{nd}f})"
def cic(d, nd=3): return f"{d['est']:.{nd}f} ({d['ci'][0]:.{nd}f}–{d['ci'][1]:.{nd}f})"  # compact, for tables headed "AUC (95% CI)"
def _sg(x, nd): t = f"{x:+.{nd}f}"; return t[1:] if float(t) == 0 else t
def cis(d, nd=3): return f"{_sg(d['est'], nd)} (95% CI: {_sg(d['ci'][0], nd)} to {_sg(d['ci'][1], nd)})".replace("-", "−")
def cil(lst, nd=3): return {"est": lst[0], "ci": [lst[1], lst[2]]}
def P(p):  # TLCR P format
    if p is None: return "n/a"
    if p < 0.001: return "P<0.001"
    if p < 0.01: return f"P={p:.3f}"
    if p > 0.99: return "P>0.99"
    return f"P={p:.3f}" if p < 0.1 else f"P={p:.2f}"  # three decimals near 0.05 (TLCR)
def n(x): return f"{x:,}"
def w(x): return ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][x] if 0 <= x < 10 else n(x)  # numbers below 10 in words (TLCR)
def pct(x, nd=1): return f"{100 * x:.{nd}f}%"


# cohorts
L = ST["luna25"]; V.update(luna_n=n(L["n"]), luna_malig=n(L["n_malig"]), luna_pt=n(L["n_pt"]), luna_prev=pct(L["n_malig"] / L["n"]))
S = E["sets"]; ind, lid, al = S["independent"], S["independent_lidc_like"], S["all"]
V.update(nlst_lesions=n(ST["nlst_all_lesions"]), nlst_unlab=n(ST["nlst_unlabelled"]), all_n=n(al["n"]), all_malig=n(al["n_malig"]), all_pt=n(al["n_pt"]),
         ind_n=n(ind["n"]), ind_malig=n(ind["n_malig"]), ind_pt=n(ind["n_pt"]), ind_benign=n(ind["n"] - ind["n_malig"]), ind_prev=pct(ind["n_malig"] / ind["n"]),
         ovl_pt=n(al["n_pt"] - ind["n_pt"]), ovl_n=n(al["n"] - ind["n"]), lid_n=n(lid["n"]), lid_malig=n(lid["n_malig"]), lid_pt=n(lid["n_pt"]))
NI = ST["nlst_independent"]; assert NI["n"] == ind["n"] and NI["n_malig"] == ind["n_malig"]
so = NI["sources"]; V.update(src_lidc=n(so["lidc_annot_nlst501"]["n"]), src_lidc_malig=n(so["lidc_annot_nlst501"]["n_malig"]), src_sybil=n(so["nlst_sybil"]["n"]), src_seg=n(so["nlstseg"]["n"]))
q = lambda v: f"{v[1]:.1f} mm (IQR, {v[0]:.1f}–{v[2]:.1f} mm)"
V.update(diam_all=q(NI["diam_q"]), diam_malig=q(NI["diam_q_malig"]), diam_benign=q(NI["diam_q_benign"]))
V.update(lidc_n=n(ST["lidc"]["n"]), lidc_pt=n(ST["lidc"]["n_pt"]), cir_n=n(I["cir"]["n_nodules"]), cir_spk=n(I["cir"]["n_with_spikes_ge20"]))
H2 = E["hypotheses"]["H2"]; V.update(brock_n=n(H2["n"]), brock_malig=n(H2["n_malig"]), brock_prev=pct(H2["n_malig"] / H2["n"]))

# go/no-go (development only)
V.update(go_mean=f3(GO["mean_axis"]), go_pool=f3(GO["pooled_13"]), go_ortho=f3(GO["orthogonal_3_pooled"]))

# development OOF
PV2, V4V2, EV2, EC3 = J("probe_cv_videomaev2.json"), J("v4_cv_videomaev2.json"), J("external_videomaev2.json"), J("encoder_compare3.json")
for enc, pc, v4 in (("vm", PC, V4), ("vj", PJ, V4J), ("v2", PV2, V4V2)):
    for k in ("V1", "V2", "V3", "B1", "B7"): V[f"oof_{enc}_{k}"] = f3(pc["settings"][k]["luna25_oof_auc"])
    for k in ("V4", "V4top1", "V4top3"): V[f"oof_{enc}_{k}"] = f3(v4["luna25_oof_auc"][k])
    V[f"conc_{enc}"] = f"{v4['luna25_weight_concentration_mean']:.2f}"
V["cgrid"] = ", ".join(str(c) for c in PC["C_grid"])

# external AUCs
for setn, sd in (("ind", ind), ("lid", lid), ("all", al)):
    for k, d in sd["auc"].items(): V[f"auc_{setn}_{k}"] = ci(d); V[f"auce_{setn}_{k}"] = f3(d["est"])
    for k, d in sd["diff_V4"].items(): V[f"d_{setn}_{k}"] = cis(d)
for k, d in EJ["sets"]["independent"]["auc"].items(): V[f"aucj_ind_{k}"] = ci(d); V[f"aucje_ind_{k}"] = f3(d["est"])
for k, d in EJ["sets"]["independent"]["diff_V4"].items(): V[f"dj_ind_{k}"] = cis(d)
V["delong_p"] = P(ind["diff_V4"]["CNN"]["delong"][1])
V["p_fmcib"] = P(ind["diff_V4"]["FMCIB"]["p_two"])

# ---- amendment A4/A5 results (size adjustment, strata, Brock on linked nodules, DLCS held-out, ablations)
EC_ = {"videomae-base": "vm", "vjepa2": "vj", "videomaev2": "v2"}; AR_ = {"planar": "pl", "fixed": "fx", "adaptive": "ad"}
ST_ = {"<6": "lt6", "6-<10": "6_10", "10-<20": "10_20", ">=20": "ge20"}
SA = J("size_adjusted.json"); NIa = SA["nlst_independent"]
for szk, sz in (("ann", NIa["annotated"]), ("auto", NIa["automatic"]), ("luna", SA["luna25_cv"]["automatic"])):
    V[f"sa_{szk}_size"] = ci(dict(est=sz["size_only"]["auc"], ci=sz["size_only"]["ci"]))
    for mk, md in sz["models"].items():
        arm, enc = mk.split("_", 1); t = f"{AR_[arm]}_{EC_[enc]}"
        V[f"sa_{szk}_{t}"] = cis(md["dAUC_vs_size"]); V[f"sa_{szk}_{t}_comb"] = f3(md["score_plus_size"])
V["sa_ann_max"] = f"{max(md['dAUC_vs_size']['est'] for md in NIa['annotated']['models'].values()):.3f}"
for k, d in SA["strata"].items():
    enc, mode, st = k.split("|"); t = f"{EC_[enc]}_{AR_[mode]}_{ST_[st]}"
    V[f"sst_{t}_n"] = n(d["n"]); V[f"sst_{t}_m"] = w(d["n_malig"]); V[f"sst_{t}_b"] = w(d["n_benign"])
    if "diff" in d: V[f"sst_{t}"] = cis(d["diff"]); V[f"sst_{t}_pl"] = f3(d["auc_planar"]); V[f"sst_{t}_r"] = f3(d["auc_rendered"])
BL = J("brock_linked.json"); V.update(bl_n=n(BL["n"]), bl_m=n(BL["n_malig"]), bl_pt=n(BL["n_pt"]))
for k, key in (("Brock (FH=0, primary)", "br"), ("Annotated diameter", "ann"), ("Automatic diameter", "auto"), ("CNN", "cnn"),
               ("Planar V3 (VideoMAE-base)", "pl"), ("Rendered V3 fixed", "fx"), ("Rendered V3 adaptive", "ad")):
    V[f"bl_{key}"] = f3(BL["auc"][k])
    if k in BL["diff_vs_brock0"]: V[f"bl_d_{key}"] = cis(BL["diff_vs_brock0"][k])
assert abs(BL["auc"]["Brock (FH=1, bound)"] - BL["auc"]["Brock (FH=0, primary)"]) < 1e-12
T10 = BL["threshold_10pct"]
V.update(bl_fh0_sens=pct(T10["Brock FH=0"]["sens"]), bl_fh0_spec=pct(T10["Brock FH=0"]["spec"]), bl_fh1_sens=pct(T10["Brock FH=1"]["sens"]),
         bl_fh1_spec=pct(T10["Brock FH=1"]["spec"]), bl_fh0_nb=f3(T10["Brock FH=0"]["net_benefit"]), bl_fh1_nb=f3(T10["Brock FH=1"]["net_benefit"]))
if os.path.exists(f"{R}/dlcs_heldout.json"):
    DL = J("dlcs_heldout.json"); PL_ = DL["participant_level"]; SN_ = DL["single_nodule_participants"]
    V.update(dl_nod=n(DL["n_nodules"]), dl_pt=n(DL["n_participants"]), dl_ca=n(DL["n_cancer_participants"]), dl_prev=pct(DL["n_cancer_participants"] / DL["n_participants"]),
             dl1_n=n(SN_["n"]), dl1_m=n(SN_["n_malig"]))
    for lvl, dd in (("dl", PL_), ("dl1", SN_)):
        for k, d in dd["auc"].items():
            kk = k
            for a_, b_ in AR_.items(): kk = kk.replace(a_ + "_", b_ + "_")
            for a_, b_ in EC_.items(): kk = kk.replace(a_, b_)
            V[f"{lvl}_auc_{kk}"] = ci(d); V[f"{lvl}_auce_{kk}"] = f3(d["est"])
        for k, d in dd["R1"].items():
            arm = k.split(" - ")[0]; mode, enc = arm.split("_", 1); t = f"{AR_[mode]}_{EC_[enc]}"
            V[f"{lvl}_r1_{t}"] = cis(d); V[f"{lvl}_rep_{t}"] = "replicated" if d["replicated"] else "not replicated"
        for enc, c_ in EC_.items(): V[f"{lvl}_dcnn_{c_}"] = cis(dd[f"best_rendered_{enc}_minus_cnn"])
    V["dl_n_rep"] = w(sum(d["replicated"] for d in PL_["R1"].values()))
if os.path.exists(f"{R}/dlcs_cohort.json"):
    DC = J("dlcs_cohort.json"); V.update(dc_age=f"{DC['age_q'][1]:.0f} years (IQR, {DC['age_q'][0]:.0f}–{DC['age_q'][2]:.0f})", dc_female=pct(DC["female"]),
        dc_black=pct(DC["race"]["Black or African American"]), dc_box=f"{DC['box_q'][1]:.1f} mm (IQR, {DC['box_q'][0]:.1f}–{DC['box_q'][2]:.1f} mm)",
        dc_lr4=n(sum(v for k, v in DC["lungrads"].items() if k.startswith("4"))))

if os.path.exists(f"{R}/dlcs_extra.json"):
    X = J("dlcs_extra.json")
    for k, d in X["R1_holm"].items(): V[f"x_holm_{k}"] = P(d["p_holm"])
    for c in ("lr", "box", "cnn", "sybil"):
        V[f"x_auc_{c}"] = ci(X["auc"][c]); V[f"x_auce_{c}"] = f3(X["auc"][c]["est"]); V[f"x_lr4_{c}"] = f3(X[f"{c}_auc_lr4"]["est"]); V[f"x_one_{c}"] = f3(X[f"{c}_auc_one"]["est"])
    V["x_lrbox"] = ci(X["lr_box_oof_auc"]); V["x_cnt"] = ci(X["count_only_oof_auc"])
    for nm, d in X["subsets"].items(): V[f"x_n_{nm}"] = n(d["n"]); V[f"x_ca_{nm}"] = n(d["ca"])
    for k in ("pl_vm", "pl_vj", "pl_v2", "fx_vm", "fx_vj", "fx_v2"):
        d = X[k]
        for c in ("lr", "box", "cnn", "sybil"):
            if f"minus_{c}" in d: V[f"x_{k}_m{c}"] = cis(d[f"minus_{c}"])
        V[f"x_{k}_add"] = cis(d["added_over_lr_box"]); V[f"x_{k}_cnt"] = cis(d["added_over_count"])
        for nm in ("one", "multi", "lr3", "lr4"): V[f"x_{k}_{nm}"] = ci(d[f"auc_{nm}"]); V[f"xe_{k}_{nm}"] = f3(d[f"auc_{nm}"]["est"])
        cb = d["calibration"]; V[f"x_{k}_slope"] = f"{cb['slope']:.2f}"; V[f"x_{k}_citl"] = f"{cb['citl']:.2f}".replace("-", "−")
        for t in ("5", "10"):
            nb = cb["net_benefit"][t]; V[f"x_{k}_nb{t}"] = f3(nb["model"]); V[f"x_nb{t}_all"] = f3(nb["treat_all"]).replace("-", "−")
            V[f"x_{k}_sens{t}"] = pct(nb["sens"]); V[f"x_{k}_spec{t}"] = pct(nb["spec"])
V["a6_fade"] = ""
if os.path.exists(f"{R}/dlcs_fade.json"):
    DF = J("dlcs_fade.json"); V["a6_fade"] = f"In DLCS, the planar fade ablation (VideoMAE-base) reached {ci(DF['auc'])}, a change of {cis(DF['diff'])} from planar V3."
AB = J("ablations.json")
for r_, d in AB["reference_auc"].items(): V[f"ab_ref_{r_}_luna"] = ci(d["luna25"]); V[f"ab_ref_{r_}_nlst"] = ci(d["nlst"])
for v_, d in AB["ablations"].items():
    if "nlst" in d:
        V[f"ab_{v_}_nlst"] = ci(d["nlst"]["auc"]); V[f"ab_{v_}_nlst_d"] = cis(d["nlst"]["diff"]); V[f"ab_{v_}_luna"] = ci(d["luna25"]["auc"]); V[f"ab_{v_}_luna_d"] = cis(d["luna25"]["diff"])
        V[f"abe_{v_}_nlst"] = f3(d["nlst"]["auc"]["est"]); V[f"abe_{v_}_luna"] = f3(d["luna25"]["auc"]["est"])


if all("nlst" in d for d in AB["ablations"].values()):
    V["abl_abstract"] = ("In NLST ablations with VideoMAE-base, the gain came from fading the context around the nodule rather than from lighting: "
        f"the fade alone changed the planar AUC by {V['ab_fade_nlst_d']}, and removing it from the rendering changed the AUC by {V['ab_nofade_nlst_d']}.")
    V["abl_discussion"] = ("In the NLST ablations, most of the gain was associated with the fade of the context "
        f"around the nodule: the same fade changed the planar AUC by {V['ab_fade_nlst_d']} and its removal changed the rendered AUC by {V['ab_nofade_nlst_d']}, "
        f"while removing the key light and surface shading changed it by only {V['ab_unlit_nlst_d']}. Path tracing itself was not removed in any arm.")
    V["abl_results"] = ("### Rendering ablations\n\n"
        f"The ablations used VideoMAE-base with fixed zoom (Table S8). The references were planar V3 ({V['ab_ref_planar_nlst']} in NLST; {V['ab_ref_planar_luna']} in LUNA25 cross-validation) "
        f"and rendered fixed V3 ({V['ab_ref_rendered_nlst']}; {V['ab_ref_rendered_luna']}). JPEG compression of the planar clips changed the NLST AUC by {V['ab_jpeg_nlst_d']}. "
        f"Applying the renderer's focus-and-context fade to the planar block raised it by {V['ab_fade_nlst_d']}, to {V['abe_fade_nlst']}, and raised the LUNA25 AUC by {V['ab_fade_luna_d']}. "
        f"In the rendered arm, turning off the key light and surface shading changed the NLST AUC by {V['ab_unlit_nlst_d']}, a 180° orbit by {V['ab_half_nlst_d']}, "
        f"and removing the fade by {V['ab_nofade_nlst_d']} (LUNA25: {V['ab_nofade_luna_d']}).")
# hypotheses
Hy = E["hypotheses"]
V.update(h1=cis(Hy["H1"]), h1_p=P(Hy["H1"]["p_holm"]), h2=cis(Hy["H2"]), h2_p=P(Hy["H2"]["p_holm"]), h2_p_raw=P(Hy["H2"]["p"]),
         h2_v4=ci(Hy["H2"]["auc_V4"]), h2_brock=ci(Hy["H2"]["auc_Brock"]), h3=cis(Hy["H3"]), h3_p=P(Hy["H3"]["p_holm"]))
assert not Hy["H1"]["supported"] and not Hy["H2"]["supported"] and Hy["H3"]["supported"] and not Hy["H4"]["supported"]
HJ = EJ["hypotheses"]; V.update(hj1=cis(HJ["H1"]), hj2=cis(HJ["H2"]), hj2_p=P(HJ["H2"]["p"]), hj2_v4=ci(HJ["H2"]["auc_V4"]), hj3=cis(HJ["H3"]))

V.update(h2_v4_e=f3(Hy["H2"]["auc_V4"]["est"]), h2_br_e=f3(Hy["H2"]["auc_Brock"]["est"]))
d15 = E["subgroups_independent"]["size >=15 mm"]; V["sg_size_15_mm_n_benign"] = n(d15["n"] - d15["n_malig"])
# H4 / interpretability
Li = I["lidc"]
for k in ("spiculation", "lobulation", "margin", "malignancy"):
    for m in ("concentration", "oblique_weight"):
        d = Li[f"{m}_vs_{k}"]; V[f"rho_{m[:4]}_{k[:4]}"] = f"{d['rho']:+.2f}".replace("-", "−"); V[f"p_{m[:4]}_{k[:4]}"] = P(d["p"])
c = I["cir"]; V.update(cir_top=f"{c['mean_cov_top']:.3f}", cir_oth=f"{c['mean_cov_others']:.3f}", cir_md=f"{c['median_diff']:.4f}", cir_frac=pct(c["frac_top_better"]),
                      cir_p=P(c["wilcoxon_p"]), cir_conc=f"{c['cir_weight_concentration_mean']:.2f}")

# calibration, operating point, decision curve
ca = E["calibration_V4_independent"]; V.update(cal_slope=f"{ca['slope']:.2f}", cal_citl=f"{ca['calibration_in_the_large']:.2f}")
caj = EJ["calibration_V4_independent"]; V.update(calj_slope=f"{caj['slope']:.2f}", calj_citl=f"{caj['calibration_in_the_large']:.2f}")
V.update(dec1_pred=pct(ca["deciles"][0]["pred"]), dec1_obs=pct(ca["deciles"][0]["obs"]), dec10_pred=pct(ca["deciles"][-1]["pred"]), dec10_obs=pct(ca["deciles"][-1]["obs"]))
op = E["operating_point_10pct_linked"]
V.update(op_v4_sens=pct(op["V4"]["sens"]), op_v4_spec=pct(op["V4"]["spec"]), op_br_sens=pct(op["Brock"]["sens"]), op_br_spec=pct(op["Brock"]["spec"]))
dc = E["decision_curve"]; t = dc["thresholds"]
def first_above(m, ta):
    for i, th in enumerate(t):
        if m[i] > ta[i] and all(m[j] > ta[j] for j in range(i, len(t))): return th
    return None
fa_v4, fa_cnn = first_above(dc["V4"], dc["treat_all"]), first_above(dc["CNN"], dc["treat_all"])
V.update(dca_v4_from=pct(fa_v4, 0), dca_cnn_from=pct(fa_cnn, 0))
i10, i20 = t.index(0.1), t.index(0.2)
V.update(nb10_v4=f"{dc['V4'][i10]:.3f}", nb10_cnn=f"{dc['CNN'][i10]:.3f}", nb10_all=f"{dc['treat_all'][i10]:.3f}",
         nb20_v4=f"{dc['V4'][i20]:.3f}", nb20_cnn=f"{dc['CNN'][i20]:.3f}", nb20_all=f"{dc['treat_all'][i20]:.3f}")
li = dc["linked"]; assert all(li["V4"][i] >= li["Brock"][i] for i in range(len(t))) and all(li["treat_all"][i] >= li["V4"][i] for i in range(len(t)))
V.update(nb10l_v4=f"{li['V4'][i10]:.3f}", nb10l_br=f"{li['Brock'][i10]:.3f}", nb10l_all=f"{li['treat_all'][i10]:.3f}")

# subgroups
sg = E["subgroups_independent"]
for k, d in sg.items():
    kk = re.sub(r"[^a-z0-9]+", "_", k.lower()).strip("_")
    V[f"sg_{kk}_n"] = n(d["n"]); V[f"sg_{kk}_m"] = n(d["n_malig"])
    for m in ("V4", "CNN", "FMCIB"):
        if m in d: V[f"sg_{kk}_{m}"] = ci(d[m]); V[f"sgc_{kk}_{m}"] = cic(d[m])

# view budget
for r in B["fixed"]: V[f"bud_f{r['n_axes']}"] = ci(r)
for r in B["learned"]: V[f"bud_l{r['n_axes']}"] = ci(r)

# encoder comparison (V-JEPA 2 - VideoMAE), Holm over 4 settings
for k, d in EC["settings"].items(): V[f"enc_{k}"] = cis(d["diff_vjepa2_minus_videomae"]); V[f"enc_{k}_p"] = P(d["p_holm"])

# Table 1 demographics (aggregate, results/table1_stats.json)
T1 = J("table1_stats.json")
for k, d in T1.items():
    V[f"t1_{k}_age"] = f"{d['age_median']:.0f} ({d['age_q1']:.0f}–{d['age_q3']:.0f})"; V[f"t1_{k}_fem"] = f"{n(d['n_female'])} ({pct(d['pct_female'])})"
a_ = T1["brock_linked"]["attenuation"]; V["t1_att"] = f"{n(a_['solid'])} / {n(a_['part_solid'])} / {n(a_['nonsolid'])}"
assert sum(a_.values()) == T1["brock_linked"]["n"]

for k, d in T1.items():
    V[f"t1_{k}_white"] = pct(d["pct_white"]); V[f"t1_{k}_black"] = f"{n(d['n_black'])} participants, {pct(d['pct_black'])}"
    V[f"t1_{k}_wn"] = f"{n(d['n_white'])} ({pct(d['pct_white'])})"; V[f"t1_{k}_bn"] = f"{n(d['n_black'])} ({pct(d['pct_black'])})"
    V[f"t1_{k}_cur"] = f"{n(d['n_current'])} ({pct(d['pct_current'])})"; V[f"t1_{k}_ptn"] = n(d["n_pt"])
    V[f"t1_{k}_z"] = f"{d['z_median']:.1f} ({d['z_q1']:.1f}–{d['z_q3']:.1f})" if "z_median" in d else "—"
# sex / age subgroups (exploratory fairness check, results/subgroup_demo.json)
SD = J("subgroup_demo.json"); _sdk = {"male": "male", "female": "female", "age <65 y": "age_65_y", "age >=65 y": "age_65_y_2"}
for g, d in SD.items():
    for m in ("V4", "CNN", "FMCIB"): V[f"sd_{_sdk[g]}_{m}"] = ci(d[m])
    V[f"sd_{_sdk[g]}_n"] = n(d["n"]); V[f"sd_{_sdk[g]}_m"] = n(d["n_malig"])
assert all(SD[g]["CNN"]["est"] > SD[g]["V4"]["est"] for g in SD)

# rotation test-retest (results/retest.json)
RT = J("retest.json"); V.update(rt_n=n(RT["n"]), rt_pt=n(RT["n_pt"]), rt_malig=n(RT["n_malig"]))
for k in ("V3", "V4"):
    d = RT[k]; V[f"rt_{k}_sd"] = ci(cil([d["sd_prob_mean"], *d["sd_prob_mean_ci"]]))
    V[f"rt_{k}_icc"] = ci(cil([d["icc_logit"], *d["icc_logit_ci"]])); V[f"rt_{k}_dabs"] = ci(cil([d["mean_abs_diff_vs_unrotated"], *d["mean_abs_diff_ci"]]))
    V[f"rt_{k}_auc_min"] = f3(d["auc_rot_min"]); V[f"rt_{k}_auc_max"] = f3(d["auc_rot_max"]); V[f"rt_{k}_auc0"] = f3(d["auc_unrotated"])
    assert d["mean_abs_diff_vs_unrotated"] > d["sd_prob_mean"]

# VideoMAE v2 (third encoder) and the 3-encoder secondary family (Holm over 8 comparisons vs VideoMAE-base)
for k, d in EV2["sets"]["independent"]["auc"].items(): V[f"aucv_ind_{k}"] = ci(d); V[f"aucve_ind_{k}"] = f3(d["est"])
V["hv1"] = cis(EV2["hypotheses"]["H1"])
for key, d in EC3["diff_vs_videomae"].items():
    e, k = key.split("|"); t = "j" if e == "vjepa2" else "v"; V[f"enc3{t}_{k}"] = cis(d); V[f"enc3{t}_{k}_p"] = P(d["p_holm"])
assert all(EC3["diff_vs_videomae"][f"videomaev2|{k}"]["ci"][1] < 0 for k in ("V1", "V2", "V3", "V4"))
assert all(EC3["diff_vs_videomae"][f"vjepa2|{k}"]["ci"][0] > 0 for k in ("V1", "V2", "V3", "V4"))

# mock-review additions (results/review_p6.json, src/review_p6.py)
RV = J("review_p6.json"); SZ = RV["size"]
for s_, kk in (("independent", "ind"), ("lidc_like", "lid")):
    for m in ("size_annot", "size_auto"): V[f"sz_{kk}_{m}"] = ci(SZ[s_]["auc"][m]); V[f"sze_{kk}_{m}"] = f3(SZ[s_]["auc"][m]["est"])
    V[f"sz_{kk}_corr"] = f"{SZ[s_]['corr_auto_annot']:.2f}"
    for st, d in SZ[s_]["strata"].items():
        sk = {"<6": "lt6", "6-<10": "6_10", "10-<20": "10_20", ">=20": "ge20"}[st]
        V[f"st_{kk}_{sk}_n"] = n(d["n"]); V[f"st_{kk}_{sk}_m"] = n(d["n_malig"]); V[f"st_{kk}_{sk}_benign"] = w(d["n"] - d["n_malig"])
        for m in ("V4", "V3", "CNN", "FMCIB", "size_annot"): V[f"st_{kk}_{sk}_{m}"] = ci(d[m]) if m in d else "—"; V[f"ste_{kk}_{sk}_{m}"] = f3(d[m]["est"]) if m in d else "—"; V[f"stc_{kk}_{sk}_{m}"] = cic(d[m]) if m in d else "—"
assert SZ["independent"]["auc"]["size_annot"]["est"] > SZ["independent"]["auc"]["CNN"]["est"] > SZ["independent"]["auc"]["V4"]["est"]
so_ = RV["sources_independent"]; V["lid_prev"] = pct(lid["n_malig"] / lid["n"])
V.update(src_med_lidc=f"{so_['lidc_annot_nlst501']['diam_median']:.1f}", src_med_sybil=f"{so_['nlst_sybil']['diam_median']:.1f}", src_med_seg=f"{so_['nlstseg']['diam_median']:.1f}")
TD = RV["years_scan_to_diagnosis_malignant"]; c_ = TD["counts"]; assert TD["n_known"] == TD["n"] == ind["n_malig"]
V.update(tdx_0=n(c_["0"]), tdx_0p=pct(c_["0"] / TD["n"]), tdx_1=n(c_["1"]), tdx_2=n(c_["2"]), tdx_m1=w(c_.get("-1", 0)),
         tdx_syb_later=n(TD["by_source"]["nlst_sybil"]["1"] + TD["by_source"]["nlst_sybil"]["2"]))
assert TD["by_source"]["nlstseg"]["0"] == so_["nlstseg"]["n"] and TD["by_source"]["lidc_annot_nlst501"]["0"] == so_["lidc_annot_nlst501"]["n_malig"]
EX = RV["excluded"]; assert EX["total"] == ST["nlst_unlabelled"]
V.update(ex_total=n(EX['total']), ex_ovl=n(EX['total'] - EX['independent']))
V.update(ex_lidc=n(EX["lidc_like_cancer_participant_not_near_cancer"]), ex_seg=n(EX["nlstseg_nodule_not_tumour"]), ex_ind=n(EX["independent"]))
CB = RV["calibration_V4_independent"]; V.update(cal_slope_ci=f"{CB['slope']:.2f} (95% CI: {CB['slope_ci'][0]:.2f}–{CB['slope_ci'][1]:.2f})",
                                                 cal_citl_ci=f"{CB['citl']:.2f} (95% CI: {CB['citl_ci'][0]:.2f}–{CB['citl_ci'][1]:.2f})")
RC = RV["recalibration_in_the_large_sensitivity"]; ir = RC["thresholds"].index(0.1)
for i_, th in enumerate(RC["thresholds"]):
    tk = f"{int(round(th * 100))}"; V[f"rc_t{tk}_upd"] = f"{RC['nb_V4_updated'][i_]:.3f}"; V[f"rc_t{tk}_orig"] = f"{RC['nb_V4_original'][i_]:.3f}"; V[f"rc_t{tk}_all"] = f"{RC['nb_treat_all'][i_]:.3f}"
V.update(rc_shift=f"{RC['intercept_shift']:.2f}", rc_mean_after=pct(RC["mean_pred_after"]))
V.update(rc_mean_before=pct(RC["mean_pred_before"]), rc_nb10=f"{RC['nb_V4_updated'][ir]:.3f}", rc_nb10_all=f"{RC['nb_treat_all'][ir]:.3f}",
         rc_nb20=f"{RC['nb_V4_updated'][-1]:.3f}", rc_nb20_all=f"{RC['nb_treat_all'][-1]:.3f}")
cs = [d["est"] for d in RV["cnn_seed_auc_independent"].values()]; V.update(cnn_seed_min=f3(min(cs)), cnn_seed_max=f3(max(cs)))
vr = RV["v4_inner_val_auc_runs"]; V.update(v4run_min=f3(vr["min"]), v4run_max=f3(vr["max"]), v4run_med=f3(vr["median"]))
a4, a43 = ind["auc"]["V4"]["est"], ind["auc"]["V4top3"]["est"]; V.update(v4_4d=f"{a4:.4f}", v4top3_4d=f"{a43:.4f}")
# H4 as prespecified is directional (rho > 0): one-sided P in that direction; Holm over H1-H4 with this P
from math import isclose
h4two = I["H4"]["p"]; rho_s = Li["concentration_vs_spiculation"]["rho"]; rho_l = Li["concentration_vs_lobulation"]["rho"]
h4one = max(1 - Li["concentration_vs_spiculation"]["p"] / 2 if rho_s < 0 else Li["concentration_vs_spiculation"]["p"] / 2,
            1 - Li["concentration_vs_lobulation"]["p"] / 2 if rho_l < 0 else Li["concentration_vs_lobulation"]["p"] / 2)
_ps = {"H1": Hy["H1"]["p"], "H2": Hy["H2"]["p"], "H3": Hy["H3"]["p"], "H4": h4one}
_k = sorted(_ps, key=lambda x: _ps[x]); _adj, _run = {}, 0.0
for i_, h_ in enumerate(_k): _run = max(_run, min(1.0, (len(_k) - i_) * _ps[h_])); _adj[h_] = _run
assert isclose(_adj["H1"], Hy["H1"]["p_holm"]) and isclose(_adj["H2"], Hy["H2"]["p_holm"]) and isclose(_adj["H3"], Hy["H3"]["p_holm"], abs_tol=1e-9)
V["h4_p"] = P(_adj["H4"])

# ---------------------------------------------------------------- amendment A3: rendered orbit clips vs planar clips (30/11/2026)
# results/render_cv_compare.json (LUNA25 CV, development) and results/render_external.json (NLST independent + LIDC-protocol subset)
import re as _re
RCV, RNL = J("render_cv_compare.json"), J("render_external.json")
EN = {"videomae-base": "vm", "vjepa2": "vj", "videomaev2": "v2"}; ENL = {"vm": "VideoMAE-base", "vj": "V-JEPA 2", "v2": "VideoMAE v2"}
MD = {"fixed": "fx", "adaptive": "ad"}; ARM = {"planar": "pl", "render_fixed": "fx", "render_adaptive": "ad"}; ZL = {"fx": "Fixed", "ad": "Adaptive"}
def cisc(d, nd=3):  # compact signed difference for tables: +0.013 (−0.002 to +0.028)
    m = lambda x: _sg(x, nd).replace("-", "−")
    return f"{m(d['est'])} ({m(d['ci'][0])} to {m(d['ci'][1])})"
def cc(d, nd=3): return f"{d['est']:.{nd}f} ({d['ci'][0]:.{nd}f}–{d['ci'][1]:.{nd}f})"
def holm(pv):
    k = sorted(pv, key=lambda x: pv[x]); adj, run = {}, 0.0
    for i, h in enumerate(k): run = max(run, min(1.0, (len(k) - i) * pv[h])); adj[h] = run
    return adj
def nm(k):  # 'render_fixed_V3_vjepa2' -> 'fx3_vj'; 'planar_V4_videomaev2' -> 'pl4_v2'
    a, mdl, e = _re.match(r"^(planar|render_fixed|render_adaptive)_(V[34])_(.+)$", k).groups()
    return f"{ARM[a]}{mdl[1]}_{EN[e]}"
# LUNA25 cross-validation (development; CIs only, no hypothesis test)
for e, sh in EN.items():
    cv = RCV["enc"][e]; V[f"rcv_pl3_{sh}"] = f3(cv["planar"]["V3"]); V[f"rcv_pl4_{sh}"] = f3(cv["planar"]["V4"])
    for m, mm in MD.items():
        x = cv["modes"][m]
        V[f"rcv_{mm}3_{sh}"] = f3(x["probe"]["V3"]); V[f"rcv_{mm}4_{sh}"] = f3(x["V4"])
        V[f"rcv_d_{mm}3_{sh}"] = cisc(x["diff_V3_vs_planar"]); V[f"rcv_dc_{mm}3_{sh}"] = cc(x["diff_V3_vs_planar"])
        V[f"rcv_comb_{mm}3_{sh}"] = f3(x["combined_V3"]); V[f"rcv_dcomb_{mm}3_{sh}"] = cisc(x["diff_combined_vs_planar"])
        V[f"rcv_go_{mm}3_{sh}"] = "met" if x["probe"]["V3"] >= cv["planar"]["V3"] + 0.01 else "not met"
    V[f"rcv_gocomb_{sh}"] = "met" if max(cv["modes"][m]["combined_V3"] for m in MD) >= cv["planar"]["V3"] + 0.01 else "not met"
V["rcv_n"] = n(RCV["n"]); V["rcv_malig"] = n(RCV["n_malig"]); V["rcv_go_any"] = "met" if RCV["go"] else "not met"
for sk, lab in (("<6 mm", "lt6"), ("6-<10 mm", "6_10"), ("10-<20 mm", "10_20"), (">=20 mm", "ge20")):
    V[f"rcv_nst_{lab}"] = n(RCV["d_auto_strata"][sk])
# NLST external test (primary = V3 rendered vs planar, Holm over the six V3 contrasts; V4 family Holm over its six)
for setn, sd in (("ind", RNL["sets"]["independent"]), ("lid", RNL["sets"]["lidc_like"])):
    for k, d in sd["auc"].items():
        if k.startswith(("planar", "render")): V[f"r{setn}_{nm(k)}"] = cc(d); V[f"r{setn}e_{nm(k)}"] = f3(d["est"])
    for k, d in sd["diff"].items():
        a, b = k.split(" - ")
        if b.startswith(("planar", "render")): V[f"r{setn}_dd_{nm(a)}"] = cisc(d); V[f"r{setn}_ddt_{nm(a)}"] = cis(d); V[f"r{setn}_ddp_{nm(a)}"] = d["p_two"]
        elif b in ("CNN", "FMCIB"): V[f"r{setn}_d{b}_{nm(a)}"] = cisc(d)
IND = RNL["sets"]["independent"]
pv3 = {(e, m): IND["diff"][f"render_{m}_V3_{e} - planar_V3_{e}"]["p_two"] for e in EN for m in MD}
pv4 = {(e, m): IND["diff"][f"render_{m}_V4_{e} - planar_V4_{e}"]["p_two"] for e in EN for m in MD}
A3, A4 = holm(pv3), holm(pv4)
for (e, m) in pv3:
    V[f"rnd_holm3_{MD[m]}_{EN[e]}"] = P(A3[(e, m)]); V[f"rnd_holm4_{MD[m]}_{EN[e]}"] = P(A4[(e, m)])
    V[f"rnd_p3_{MD[m]}_{EN[e]}"] = P(pv3[(e, m)])
assert "rnd_holm3_fx_vm" in V
# strata on NLST (annotated diameter): AUC with CI for every arm
STR = {"<6": "lt6", "6-<10": "6_10", "10-<20": "10_20", ">=20": "ge20"}
for st, sd in IND["strata"].items():
    sk = STR[st]; V[f"rst_n_{sk}"] = n(sd["n"]); V[f"rst_m_{sk}"] = w(sd["n_malig"]); V[f"rst_b_{sk}"] = w(sd["n"] - sd["n_malig"])
    for k, d in sd.get("auc", {}).items():
        key = k if k in ("CNN", "FMCIB", "size_annot") else nm(k)
        V[f"rst_{sk}_{key}"] = f3(d["est"]); V[f"rstc_{sk}_{key}"] = cc(d)
    if "auc" not in sd:
        for key in ("CNN","FMCIB","size_annot"): V[f"rst_{sk}_{key}"] = "—"; V[f"rstc_{sk}_{key}"] = "—"
# Table 3 (primary contrast) and Table S5 (strata with CI): generated rows
rows3 = ["| Encoder, zoom | NLST AUC, planar / rendered | NLST: rendered minus planar (95% CI) | NLST: Holm-adjusted P | LUNA25 CV: rendered minus planar (95% CI) | DLCS AUC, planar / rendered | DLCS: rendered minus planar (95% CI) |", "|---|---|---|---|---|---|---|"]
for e, sh in EN.items():
    for m, mm in MD.items():
        rows3.append(f"| {ENL[sh]}, {ZL[mm].lower()} | {V[f'rinde_pl3_{sh}']} / {V[f'rinde_{mm}3_{sh}']} | {V[f'rind_dd_{mm}3_{sh}']} | {V[f'rnd_holm3_{mm}_{sh}'].replace('P=', '').replace('P', '')} | {V[f'rcv_d_{mm}3_{sh}']} | {V[f'dl_auce_pl_{sh}']} / {V[f'dl_auce_{mm}_{sh}']} | {V[f'dl_r1_{mm}_{sh}'].replace('95% CI: ', '')} |")
V["tab3"] = "\n".join(rows3)
S5 = ["| Model | <6 mm | 6–<10 mm | 10–<20 mm |", "|---|---|---|---|",
      f"| Malignant / benign, n | {V['rst_m_lt6']}/{V['rst_b_lt6']} | {V['rst_m_6_10']}/{V['rst_b_6_10']} | {V['rst_m_10_20']}/{V['rst_b_10_20']} |",
      f"| 3D CNN | {V['rstc_lt6_CNN']} | {V['rstc_6_10_CNN']} | {V['rstc_10_20_CNN']} |",
      f"| FMCIB probe | {V['rstc_lt6_FMCIB']} | {V['rstc_6_10_FMCIB']} | {V['rstc_10_20_FMCIB']} |",
      f"| Annotated diameter | {V['rstc_lt6_size_annot']} | {V['rstc_6_10_size_annot']} | {V['rstc_10_20_size_annot']} |"]
for e, sh in EN.items():
    for pre, lab in (("pl3", "planar V3"), ("fx3", "rendered V3, fixed"), ("ad3", "rendered V3, adaptive")):
        S5.append(f"| {ENL[sh]}, {lab} | {V[f'rstc_lt6_{pre}_{sh}']} | {V[f'rstc_6_10_{pre}_{sh}']} | {V[f'rstc_10_20_{pre}_{sh}']} |")
V["tabS5"] = "\n".join(S5)
# Table 5 (main text): AUC point estimates, strata by annotated diameter
hdr = "| Stratum (n, malignant) | 3D CNN | Annotated diameter | " + " | ".join(f"{ENL[sh]}: {x}" for sh in EN.values() for x in ("planar", "fixed", "adaptive")) + " |"
T5 = [hdr, "|" + "---|" * (3 + 9)]
for st, lab in (("lt6", "<6 mm"), ("6_10", "6–<10 mm"), ("10_20", "10–<20 mm")):
    cells = [V[f"rst_{st}_CNN"], V[f"rst_{st}_size_annot"]]
    for sh in EN.values():
        cells += [V[f"rst_{st}_pl3_{sh}"], V[f"rst_{st}_fx3_{sh}"], V[f"rst_{st}_ad3_{sh}"]]
    T5.append(f"| {lab} ({V[f'rst_n_{st}']}, {V[f'rst_m_{st}']}) | " + " | ".join(cells) + " |")
T5.append("| ≥20 mm (" + V["rst_n_ge20"] + ", " + V["rst_m_ge20"] + ") | — | — | " + " | ".join(["—"] * 9) + " |")
V["tab5"] = "\n".join(T5)


# ---------------------------------------------------------------- post hoc size analyses (1/12/2026; src/dlcs_size_posthoc.py, src/nlst_size_posthoc.py)
def est(d): return f"{d['est']:+.3f}".replace("-", "−")
DS = J("dlcs_size_posthoc.json"); ENL2 = {"vm": "VideoMAE-base", "vj": "V-JEPA 2", "v2": "VideoMAE v2"}
V["dls_box"] = ci(DS["box_oof_auc"])
V["dl_r1_maxupper"] = _sg(max(d["ci"][1] for d in DL["participant_level"]["R1"].values()), 3)
# minimal detectable gain (80% power, two-sided 0.05) from the bootstrap SE (CI width / 3.92) of the six DLCS contrasts (added 4/12/2026)
_se = [(d["ci"][1] - d["ci"][0]) / 3.92 for d in DL["participant_level"]["R1"].values()]
V["dl_mdd_lo"] = f"{2.80 * min(_se):.3f}"; V["dl_mdd_hi"] = f"{2.80 * max(_se):.3f}"
if os.path.exists(f"{R}/jmi_r2_posthoc.json"):  # post hoc analyses after the second JMI mock review (4/12/2026)
    JR = J("jmi_r2_posthoc.json"); NL_ = JR["nlst_added_over_size"]; DL2 = JR["dlcs"]
    for _s in ("vm", "vj", "v2"):
        for _a in ("pl", "fx", "ad"):
            d_ = NL_[f"{_a}_{_s}"]; V[f"jr_lrt_{_a}_{_s}"] = f"{d_['lrt']['chi2']:.1f}"; V[f"jr_lrtp_{_a}_{_s}"] = ("P<0.001" if d_["lrt"]["p"] < 0.001 else f"P={d_['lrt']['p']:.3f}")
            V[f"jr_dll_{_a}_{_s}"] = cisc(d_["d_logloss"]); V[f"jr_dbr_{_a}_{_s}"] = cisc(d_["d_brier"], 4)
        for _a in ("fx", "ad"):
            V[f"jr_rvp_{_a}_{_s}"] = cisc(NL_[f"{_a}_{_s}_vs_pl_logloss"])
            V[f"jr_cadj_{_a}_{_s}"] = cisc(DL2[f"{_a}_{_s}_count_adj"]); V[f"jr_multi_{_a}_{_s}"] = cisc(DL2[f"{_a}_{_s}_multi"])
        V[f"jr_fxlr4_{_s}"] = ci(DL2[f"fx_{_s}_auc_lr4"])
        for _b, _bb in (("luna25_3d", "b3"), ("luna25_2d", "b2")): V[f"jr_pl_{_s}_m{_bb}"] = cisc(DL2[f"pl_{_s}_minus_{_b}"])
    for _b, _bb in (("luna25_3d", "b3"), ("luna25_2d", "b2")):
        V[f"jr_{_bb}_auc"] = ci(DL2[f"{_b}_auc"]); V[f"jr_{_bb}_auce"] = f3(DL2[f"{_b}_auc"]["est"]); V[f"jr_{_bb}_lr4"] = ci(DL2[f"{_b}_auc_lr4"]); V[f"jr_{_bb}_one"] = ci(DL2[f"{_b}_auc_one"])
    U_ = JR["nlst_size_matched_unmatched"]; V.update(jr_um_n=n(U_["n_unmatched"]), jr_um_med=f"{U_['median_diam_unmatched']:.1f}", jr_um_ge20=pct(U_["frac_unmatched_ge20mm"]), jr_ben_max=f"{U_['max_benign_diam']:.1f}", jr_n_multi=n(DL2["n_multi"]), jr_ca_multi=n(DL2["ca_multi"]))
    _ss = JR["nlst_size_only"]; V.update(jr_size_ll=f"{_ss['logloss']:.3f}", jr_size_br=f"{_ss['brier']:.3f}")
if os.path.exists(f"{R}/small_nodule_check.json"):  # renderer check in small nodules (5/12/2026)
    SNC = J("small_nodule_check.json"); _rows = ["| Cohort, size stratum | Nodules | Reference size, median (mm) | Renderer estimate, median (mm) | Ratio, median | At lower clip | Kept radius below half the reference size | Central attenuation below −450 HU, benign / malignant |", "|---|---|---|---|---|---|---|---|"]
    SB_ = J("subsolid_check.json") if os.path.exists(f"{R}/subsolid_check.json") else {}
    for _c, _cl, _ref in (("dlcs", "DLCS", "largest box edge"), ("nlst", "NLST", "annotated diameter")):
        for _k, _kl in (("lt6", "<6 mm"), ("6_10", "6–<10 mm"), ("ge10", "≥10 mm")):
            d_ = SNC[_c][_k]; _rows.append(f"| {_cl} ({_ref}), {_kl} | {n(d_['n'])} | {d_['median_ref']:.1f} | {d_['median_est']:.1f} | {d_['median_ratio']:.2f} | {pct(d_['frac_lower_clip'])} | {pct(d_['frac_keep_lt_halfref'])} | {pct(SB_[f'{_c}_all_{_k}_y0' if _c == 'dlcs' else f'{_c}_{_k}_y0']['frac_below'], 0)} / {pct(SB_[f'{_c}_all_{_k}_y1' if _c == 'dlcs' else f'{_c}_{_k}_y1']['frac_below'], 0)} |")
            V[f"snc_{_c}_{_k}_ratio"] = f"{d_['median_ratio']:.2f}"; V[f"snc_{_c}_{_k}_cut"] = pct(d_["frac_keep_lt_halfref"])
    V["tabS14_small"] = ("**Table S14. Renderer size estimate against the reference size, by size stratum (post hoc, 5 December 2026)**\n\n" + "\n".join(_rows) +
        "\n\nThe renderer size estimate is the blob-filter diameter that sets the fade (tissue kept within 1.5 times the estimated radius plus 3 mm) and the adaptive field of view. Reference size: largest box edge per nodule (DLCS) or annotated diameter (NLST). Lower clip: estimate at the 4 mm minimum. Kept radius: fraction of nodules in which the kept radius was smaller than half the reference size, so that the fade could remove nodule tissue. Central attenuation: mean of the central 3×3×3 voxels; the transfer function renders tissue from −450 HU upward as an opaque surface, so fainter nodules almost vanish in the renders. DLCS classes use the participant label. DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.")
else:
    V["tabS14_small"] = ""
if os.path.exists(f"{R}/subsolid_check.json"):  # faint-nodule check after visual QC (5/12/2026)
    SB = J("subsolid_check.json")
    for _k, _v in SB.items(): V[f"sb_{_k}"] = pct(_v["frac_below"], 0) if _v["frac_below"] is not None else "—"; V[f"sbn_{_k}"] = n(_v["n"])
if os.path.exists(f"{R}/a8.json"):  # amendment A8 (visible ground glass) + LUNA25 baselines on NLST (5/12/2026)
    A8 = J("a8.json"); _e = {"videomae-base": "vm", "vjepa2": "vj", "videomaev2": "v2"}
    for e_, s_ in _e.items():
        V[f"a8_dl_{s_}"] = cisc(A8["F8_dlcs"][e_]); V[f"a8_nl_{s_}"] = cisc(A8["F8_nlst"][e_]); V[f"a8h_dl_{s_}"] = f"{A8['F8_dlcs'][e_]['p_holm']:.2f}"
        V[f"a8_ggrx_nl_{s_}"] = cisc(A8["rgg_minus_rendered_nlst"][e_]); V[f"a8_ggrx_dl_{s_}"] = cisc(A8["rgg_minus_rendered_dlcs"][e_])
    _v = [A8["rgg_minus_rendered_nlst"][e_]["est"] for e_ in _e]; V["a8_ggrx_nl_lo"] = _sg(min(_v), 3).replace("-", "−"); V["a8_ggrx_nl_hi"] = _sg(max(_v), 3).replace("-", "−")
    _v = [A8["F8_dlcs"][e_]["est"] for e_ in _e]; V["a8_dl_lo"] = _sg(min(_v), 3).replace("-", "−"); V["a8_dl_hi"] = _sg(max(_v), 3).replace("-", "−")
    _v = [A8["strata"]["dlcs_lt6"][f"gg_{e_}"]["est"] for e_ in _e]; V["a8_lt6_lo"] = f"{min(_v):.3f}"; V["a8_lt6_hi"] = f"{max(_v):.3f}"
    V["a8_rep"] = "not supported" if not A8["visibility_cue_supported"] else "supported"
    BL = A8["nlst_luna25_baseline"]; V["nb3_auc"] = ci(BL["luna25_3d_auc"]); V["nb2_auc"] = ci(BL["luna25_2d_auc"]); V["nb3_e"] = f3(BL["luna25_3d_auc"]["est"]); V["nb2_e"] = f3(BL["luna25_2d_auc"]["est"])
    V["nb_vj_m2"] = cisc(BL["planar_vjepa2_minus_luna25_2d"]); V["nb_v2_m2"] = cisc(BL["planar_videomaev2_minus_luna25_2d"])
L4P = J("dlcs_lr4_paired.json")  # post hoc paired differences within Lung-RADS 4 (4/12/2026)
for _s in ("vm", "vj", "v2"):
    for _c in ("lr", "sybil", "cnn"): V[f"x_lr4_{_s}_m{_c}"] = cisc(L4P[f"pl_{_s}_minus_{_c}"])
for e_ in ("vm", "vj", "v2"):
    for m_ in ("fx", "ad"): V[f"rind_dd_{m_}3_{e_}_e"] = est(IND["diff"][f"render_{dict(fx='fixed', ad='adaptive')[m_]}_V3_{dict(vm='videomae-base', vj='vjepa2', v2='videomaev2')[e_]} - planar_V3_{dict(vm='videomae-base', vj='vjepa2', v2='videomaev2')[e_]}"])
for k, d in DS["size_adjusted_R1"].items(): V[f"dls_adj_{k}"] = cis(d["diff"]); V[f"dlsc_adj_{k}"] = cisc(d["diff"])
DB = J("dlcs_blob_posthoc.json"); V["dlb_auce"] = f3(DB["auc_participant"]["est"]); V["dlb_auc"] = ci(DB["auc_participant"]); V["dlb_rho"] = f"{DB['spearman_vs_box_nodule']:.2f}"
V["dl_pl_min2"] = f"{min(DL['participant_level']['auc'][f'planar_{e}']['est'] for e in EC_):.2f}"; V["dl_pl_max2"] = f"{max(DL['participant_level']['auc'][f'planar_{e}']['est'] for e in EC_):.2f}"
V["dls_adj_n_excl0"] = w(sum(d["diff"]["ci"][1] < 0 for d in DS["size_adjusted_R1"].values()))
st = DS["box_strata"]
for lab, kk in (("<6", "lt6"), ("6-<10", "6_10"), (">=10", "ge10")):
    V[f"dlst_n_{kk}"] = n(st[lab]["n"]); V[f"dlst_ca_{kk}"] = n(st[lab]["ca"])
    for x, d in st[lab].items():
        if isinstance(d, dict): V[f"dlst_{kk}_{x}"] = f3(d["est"]); V[f"dlstc_{kk}_{x}"] = cc(d) if not x.startswith("fx_minus") else cisc(d)
for kk in ("lt6", "6_10", "ge10"):
    vals = [float(V[f"dlst_{kk}_pl_{e}"]) for e in ("vm", "vj", "v2")]; V[f"dlst_{kk}_plmin"] = f3(min(vals)); V[f"dlst_{kk}_plmax"] = f3(max(vals))
    vals = [float(V[f"dlst_{kk}_fx_{e}"]) for e in ("vm", "vj", "v2")]; V[f"dlst_{kk}_fxmin"] = f3(min(vals)); V[f"dlst_{kk}_fxmax"] = f3(max(vals))
for kk in ("lr4", "lr3"):
    vals = [X[f"pl_{e}"][f"auc_{kk}"]["est"] for e in ("vm", "vj", "v2")]; V[f"x_{kk}_plmin"] = f3(min(vals)); V[f"x_{kk}_plmax"] = f3(max(vals))
rows = ["| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |", "|---|---|---|---|"]
for m, ml in (("fx", "fixed"), ("ad", "adaptive")):
    rows.append(f"| Rendered ({ml}) minus planar, both adjusted for log box size | " + " | ".join(V[f"dlsc_adj_{m}_{e}"] for e in ("vm", "vj", "v2")) + " |")
for lab, kk in (("<6", "lt6"), ("6-<10", "6_10"), (">=10", "ge10")):
    rows.append(f"| Box edge {lab.replace('>=', '≥').replace('-<', '–<')} mm ({V[f'dlst_n_{kk}']} participants, {V[f'dlst_ca_{kk}']} with cancer): planar / rendered fixed AUC | " + " | ".join(f"{V[f'dlst_{kk}_pl_{e}']} / {V[f'dlst_{kk}_fx_{e}']}" for e in ("vm", "vj", "v2")) + " |")
V["tabS6_dlcs_size"] = ("**Table S6. Post hoc size analyses in DLCS (participant level; 1 December 2026, after the A6 results)**\n\n" + "\n".join(rows) +
    f"\n\nSize adjustment: out-of-fold logistic models of log largest box edge plus the logit of the V3 score (five participant folds); the paired difference compares the rendered and the planar model; participant bootstrap, 2,000 replicates. Log box size alone: out-of-fold AUC {V['dls_box']}. Renderer size estimate alone (participant maximum): AUC {V['dlb_auc']} (Spearman rho {V['dlb_rho']} with box size, per nodule). Within strata (largest box edge per participant), the box edge reached {V['dlst_lt6_box']}, {V['dlst_6_10_box']} and {V['dlst_ge10_box']}. AUC, area under the receiver operating characteristic curve; DLCS, Duke Lung Cancer Screening dataset.")
if os.path.exists(f"{R}/nlst_size_posthoc.json"):
    NS = J("nlst_size_posthoc.json"); rl = NS["renderer_log_diameter"]
    V.update(nls_log_auc=ci(rl["auc"]), nls_log_auce=f3(rl["auc"]["est"]), nls_log_auce2=f"{rl['auc']['est']:.2f}", nls_log_rho=f"{rl['spearman_vs_annotated']:.2f}", nls_log_med_b=f"{rl['median_benign']:.1f}", nls_log_med_m=f"{rl['median_malig']:.1f}")
    for k, d in NS["size_adjusted_R1"].items():
        mode, enc = k.split("_", 1); t = f"{AR_[mode]}_{EC_[enc]}"; V[f"nls_adj_{t}"] = cis(d["diff"]); V[f"nlsc_adj_{t}"] = cisc(d["diff"])
    mt = NS["size_matched"]; assert max(abs(d['diff']['est']) for d in NS['size_adjusted_R1'].values()) < 0.003
    V.update(nlm_pairs=n(mt["n_pairs"]), nlm_dauc=f"{mt['annotated_diameter_auc']:.3f}", nlm_med=f"{mt['diam_median_malig']:.1f}")
    for e, sh in EC_.items():
        V[f"nlm_pl_{sh}"] = f3(mt[f"planar_{e}"]["est"])
        for m in ("fixed", "adaptive"): V[f"nlm_{AR_[m]}_{sh}"] = f3(mt[f"{m}_{e}"]["est"]); V[f"nlm_d_{AR_[m]}_{sh}"] = cis(mt[f"{m}_{e}_minus_planar"]); V[f"nlmc_d_{AR_[m]}_{sh}"] = cisc(mt[f"{m}_{e}_minus_planar"])
    rows = ["| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |", "|---|---|---|---|"]
    for m, ml in (("fx", "fixed"), ("ad", "adaptive")):
        rows.append(f"| Rendered ({ml}) minus planar, both adjusted for log annotated diameter | " + " | ".join(V[f"nlsc_adj_{m}_{e}"] for e in ("vm", "vj", "v2")) + " |")
    rows.append(f"| Size-matched subset ({V['nlm_pairs']} pairs): planar AUC | " + " | ".join(V[f"nlm_pl_{e}"] for e in ("vm", "vj", "v2")) + " |")
    for m, ml in (("fx", "fixed"), ("ad", "adaptive")):
        rows.append(f"| Size-matched subset: rendered ({ml}) minus planar | " + " | ".join(V[f"nlmc_d_{m}_{e}"] for e in ("vm", "vj", "v2")) + " |")
    V["tabS4_nlst_size"] = ("**Table S4. Post hoc size analyses in the NLST external set (1 December 2026, after the A6 results)**\n\n" + "\n".join(rows) +
        f"\n\nRenderer size cue: the image-only blob-filter diameter that sets the fade radius and the adaptive field of view reached an AUC of {V['nls_log_auc']} for malignancy (median {V['nls_log_med_b']} mm in benign and {V['nls_log_med_m']} mm in malignant nodules; Spearman rho with the annotated diameter {V['nls_log_rho']}). Size adjustment: out-of-fold logistic models of log annotated diameter plus the logit of the V3 score (five participant folds). Size matching: each malignant nodule was matched to the benign nodule with the nearest annotated diameter (caliper 1 mm, without replacement); annotated diameter AUC in the matched subset {V['nlm_dauc']}. Participant bootstrap, 2,000 replicates. AUC, area under the receiver operating characteristic curve; NLST, National Lung Screening Trial.")
else:
    V["tabS4_nlst_size"] = ""

# --------------------------------------------------------------------------------------------------- text fill
# ---------------------------------------------------------------- short-paper keys (1/12/2026 rewrite)
def est(d): return f"{d['est']:+.3f}".replace("-", "−")
if os.path.exists(f"{R}/dlcs_heldout.json"):
    for k, d in DL["participant_level"]["R1"].items():
        arm = k.split(" - ")[0]; mode, enc = arm.split("_", 1); V[f"dle_r1_{AR_[mode]}_{EC_[enc]}"] = est(d)
    for k, d in DL["single_nodule_participants"]["R1"].items():
        arm = k.split(" - ")[0]; mode, enc = arm.split("_", 1); V[f"dle1_r1_{AR_[mode]}_{EC_[enc]}"] = est(d)
# Table 3 with the one-nodule DLCS subset (added 5/12/2026 after the third JMI mock review) and its minimal detectable gain
_S1 = DL["single_nodule_participants"]["R1"]
_se1 = [(d["ci"][1] - d["ci"][0]) / 3.92 for d in _S1.values()]; V["dl1_mdd_lo"] = f"{2.80 * min(_se1):.3f}"; V["dl1_mdd_hi"] = f"{2.80 * max(_se1):.3f}"
rows3 = ["| Encoder, zoom | NLST AUC, planar / rendered | NLST: rendered minus planar (95% CI) | NLST: Holm-adjusted P | LUNA25 CV: rendered minus planar (95% CI) | DLCS AUC, planar / rendered | DLCS: rendered minus planar (95% CI) | DLCS one-nodule: rendered minus planar (95% CI) |", "|---|---|---|---|---|---|---|---|"]
_EN3 = {"videomae-base": "vm", "vjepa2": "vj", "videomaev2": "v2"}
for e, sh in _EN3.items():
    for m, mm in (("fixed", "fx"), ("adaptive", "ad")):
        rows3.append(f"| {ENL[sh]}, {m} | {V[f'rinde_pl3_{sh}']} / {V[f'rinde_{mm}3_{sh}']} | {V[f'rind_dd_{mm}3_{sh}']} | {V[f'rnd_holm3_{mm}_{sh}'].replace('P=', '').replace('P', '')} | {V[f'rcv_d_{mm}3_{sh}']} | {V[f'dl_auce_pl_{sh}']} / {V[f'dl_auce_{mm}_{sh}']} | {V[f'dl_r1_{mm}_{sh}'].replace('95% CI: ', '')} | {cisc(_S1[f'{m}_{e} - planar_{e}'])} |")
V["tab3"] = "\n".join(rows3)
V["dc_age_t"] = f"{DC['age_q'][1]:.0f} ({DC['age_q'][0]:.0f}–{DC['age_q'][2]:.0f})"
for k, d in T1.items():
    V[f"t1_{k}_femp"] = pct(d["pct_female"]); V[f"t1_{k}_black_p"] = pct(d["pct_black"])
for v_, d in AB["ablations"].items():
    V[f"abc_{v_}_nlst_d"] = cisc(d["nlst"]["diff"]); V[f"abc_{v_}_luna_d"] = cisc(d["luna25"]["diff"])
for r_, d in AB["reference_auc"].items(): V[f"abe_ref_{r_}_luna"] = f3(d["luna25"]["est"]); V[f"abe_ref_{r_}_nlst"] = f3(d["nlst"]["est"])
V["sze2_ind_size_annot"] = f"{SZ['independent']['auc']['size_annot']['est']:.2f}"; V["dlf_diff"] = cis(DF["diff"]); V["dlf_auc"] = ci(DF["auc"])
V["x_fx_max_add"] = f"{max(X[k]['added_over_lr_box']['est'] for k in ('fx_vm', 'fx_vj', 'fx_v2')):.3f}"
for k in ("pl_vm", "pl_vj", "pl_v2"): V[f"x_{k}_add_e"] = f"{X[k]['added_over_lr_box']['est']:.3f}"
V["n_holm_sig_nlst"] = w(sum(A3[x] < 0.05 for x in A3)); V["N_holm_sig_nlst"] = V["n_holm_sig_nlst"].capitalize()
V["dl_pl_min"] = f3(min(DL["participant_level"]["auc"][f"planar_{e}"]["est"] for e in EC_)); V["dl_pl_max"] = f3(max(DL["participant_level"]["auc"][f"planar_{e}"]["est"] for e in EC_))

# ---------------------------------------------------------------- amendment A7 (post hoc; results/a7.json, a7_rsplits.json, a7_dlcs_strata.json)
A7 = J("a7.json"); A7F = A7["families"]; ENS = (("videomae-base", "vm"), ("vjepa2", "vj"), ("videomaev2", "v2"))
def a7get(fam, key): return A7F[fam][key]
V["a7_n_nod"] = n(A7["n"]["nlst_nodules"])
for st in ("nlst", "dlcs"):
    for e, sh in ENS:
        for c, key in (("rfr", f"rfr-planar_{e}"), ("pfr", f"pfr-planar_{e}")):
            d = a7get(f"F7a_{st}", key); V[f"a7_{c}_{st}_{sh}"] = cis(d); V[f"a7c_{c}_{st}_{sh}"] = cisc(d) + ("*" if d["p_holm"] < 0.05 else "")
            V[f"a7h_{c}_{st}_{sh}"] = P(d["p_holm"])
        d = a7get(f"F7b_{st}", f"rc-rendered_{e}"); V[f"a7_rc_{st}_{sh}"] = cis(d); V[f"a7c_rc_{st}_{sh}"] = cisc(d) + ("*" if d["p_holm"] < 0.05 else "")
        for c, key in (("pfd", f"planar_fade-planar_{e}"), ("rnf", f"rnf-rendered_{e}")):
            if key in A7F[f"F7c_{st}"]:
                d = A7F[f"F7c_{st}"][key]; V[f"a7_{c}_{st}_{sh}"] = cis(d); V[f"a7c_{c}_{st}_{sh}"] = cisc(d) + ("*" if d["p_holm"] < 0.05 else "")
# VideoMAE-base NLST fade ablations come from A4.3 (Table 5), marked with a dagger
V["a7c_pfd_dlcs_vm"] = cisc(DF["diff"]) + "†"; V["a7c_pfd_nlst_vm"] = cisc(AB["ablations"]["fade"]["nlst"]["diff"]) + "†"; V["a7c_rnf_nlst_vm"] = cisc(AB["ablations"]["nofade"]["nlst"]["diff"]) + "†"
def rng(fam, pre): xs = [A7F[fam][f"{pre}_{e}"]["est"] for e, _ in ENS if f"{pre}_{e}" in A7F[fam]]; return _sg(min(xs), 3).replace("-", "−"), _sg(max(xs), 3).replace("-", "−")
V["a7_pfr_nlst_lo"], V["a7_pfr_nlst_hi"] = rng("F7a_nlst", "pfr-planar"); V["a7_pfr_dlcs_lo"], V["a7_pfr_dlcs_hi"] = rng("F7a_dlcs", "pfr-planar")
V["a7_rc_nlst_lo"], V["a7_rc_nlst_hi"] = rng("F7b_nlst", "rc-rendered"); V["a7_rc_dlcs_lo"], V["a7_rc_dlcs_hi"] = rng("F7b_dlcs", "rc-rendered")
V["a7_n_pfr_nlst_sig"] = w(sum(A7F["F7a_nlst"][f"pfr-planar_{e}"]["p_holm"] < 0.05 for e, _ in ENS))
V["a7_n_rc_sig"] = w(sum(d["p_holm"] < 0.05 for f in ("F7b_nlst", "F7b_dlcs") for d in A7F[f].values()))
V["a7_n_f7_dlcs_pos_sig"] = w(sum(d["est"] > 0 and d["p_holm"] < 0.05 for f in ("F7a_dlcs", "F7b_dlcs", "F7c_dlcs") for d in A7F[f].values()))
SAN = A7["size_adjusted_nlst"]; V["a7_sa_max"] = f"{max(SAN[f'{c}_{e}']['est'] for c in ('rfr', 'pfr') for e, _ in ENS):.3f}"; V["a7_sa_diam"] = f3(SAN["diameter_alone"]["est"])
RP = A7["repeats"]
V["a7_rep_sd_max"] = f"{max(RP[e][s]['auc_sd'] for e, _ in ENS for s in ('nlst', 'dlcs')):.4f}"
V["a7_rep_icc_min"] = f"{min(RP[e][s]['icc21'] for e, _ in ENS for s in ('nlst', 'dlcs')):.3f}"
V["a7_rep_dsd_max"] = f"{max(RP[e][s]['diff_sd'] for e, _ in ENS for s in ('nlst', 'dlcs')):.4f}"
assert all(len(set(RP[e][s]["ci_excludes_zero"])) == 1 for e, _ in ENS for s in ("nlst", "dlcs"))  # no R1 reading changes across realisations
RS = J("a7_rsplits.json")["summary"]; r1 = {k: v for k, v in RS.items() if k.startswith("R1_") and not k.startswith("R1_luna25")}
assert all(v["n_positive"] == (11 if "_nlst_" in k else 0) for k, v in r1.items())  # sign of every external R1 contrast is the same in all 11 splits
V["a7_split_sd_max"] = f"{max(v['sd'] for v in r1.values()):.3f}"; V["a7_n_splits"] = n(len(J("a7_rsplits.json")["seeds"]))
rows = []
for lab, c, st in (("Rendered, fixed-radius fade − planar", "rfr", "nlst"), ("Planar, fixed-radius fade − planar", "pfr", "nlst"),
                   ("Ray casting − path tracing (rendered)", "rc", "nlst"), ("Planar, size-scaled fade − planar", "pfd", "nlst"),
                   ("Rendered, no fade − rendered", "rnf", "nlst"),
                   ("Rendered, fixed-radius fade − planar", "rfr", "dlcs"), ("Planar, fixed-radius fade − planar", "pfr", "dlcs"),
                   ("Ray casting − path tracing (rendered)", "rc", "dlcs"), ("Planar, size-scaled fade − planar", "pfd", "dlcs"),
                   ("Rendered, no fade − rendered", "rnf", "dlcs")):
    rows.append(f"| {st.upper()} | {lab} | " + " | ".join(V[f"a7c_{c}_{st}_{sh}"] for _, sh in ENS) + " |")
V["tab6"] = "| Set | Contrast (V3, fixed zoom) | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |\n|---|---|---|---|---|\n" + "\n".join(rows)

SS = J("a7_dlcs_strata.json")["strata"]
for tag, k in (("ge", "kernel_group: GE STANDARD"), ("si", "kernel_group: Siemens Br40/I31f/B31f/Bf37")):
    d = SS[k]; xs = [v["est"] for v in d["R1"].values()]
    V[f"a7s_{tag}_n"] = n(d["n"]); V[f"a7s_{tag}_ca"] = n(d["n_cancer"]); V[f"a7s_{tag}_lo"] = _sg(min(xs), 3).replace("-", "−"); V[f"a7s_{tag}_hi"] = _sg(max(xs), 3).replace("-", "−")
REF = json.load(open(f"{H}/refs.json"))


def fill(src):
    txt = open(f"{H}/{src}").read()
    miss = sorted(set(k for k in re.findall(r"\{\{(\w+)\}\}", txt) if k not in V))
    txt = re.sub(r"\{\{(\w+)\}\}", lambda m: V.get(m.group(1), "{{" + m.group(1) + "}}"), txt)
    order = []
    def cite(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        nums = []
        for k in keys:
            if k not in REF: raise KeyError(f"unknown ref {k}")
            if k not in order: order.append(k)
            nums.append(order.index(k) + 1)
        nums = sorted(set(nums)); out = []; i = 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
            out.append(f"{nums[i]}" if j == i else (f"{nums[i]},{nums[j]}" if j == i + 1 else f"{nums[i]}–{nums[j]}")); i = j + 1
        return "[" + ",".join(out) + "]"
    body, _, _ = txt.partition("<!--REFERENCES-->")
    body = re.sub(r"\[(@[^\]]+)\]", cite, body)
    _rf = lambda r: re.sub(r"\s*doi: (\S+)$", r" [doi:\1]", r.replace("[dataset] ", "")) if src == "manuscript_src.md" else r  # SPIE: DOI in brackets
    refs = "\n".join(f"[{i + 1}] {_rf(REF[k])}" for i, k in enumerate(order))
    return body + "<!--REFERENCES-->\n" + refs + "\n", miss, order


if __name__ == "__main__":
    if "--print" in sys.argv:
        for k in sorted(V): print(f"{k} = {V[k]}")
    import datetime
    V["title"] = open(f"{H}/manuscript_src.md").readline()[2:].strip(); V["date"] = f"{datetime.date.today():%d %B %Y}".lstrip("0")
    V.setdefault("art_type", "Full Length Article"); V.setdefault("back_matter", ""); V.setdefault("title_page_extra", "")
    V["Dls_adj_n_excl0"] = V["dls_adj_n_excl0"].capitalize()
    V.update(wc_main="0", wc_abs="0"); out, miss, order = fill("manuscript_src.md")
    _b = out.split("<!--TABLES-->")[0]; _m = _b[_b.index("## 1 Introduction"):]; _m = _m[:_m.index("## Disclosures")]
    _a = _b[_b.index("## Abstract") + 11:_b.index("**Keywords:**")]
    _m = re.sub(r"^#+ .*$", "", _m, flags=re.M); _a = _a.replace("**", "")  # JMI: headings count toward the 250-word limit
    V.update(wc_main=n(len(re.findall(r"\S+", _m))), wc_abs=n(len(re.findall(r"\S+", _a))))
    print("words: main", V["wc_main"], "abstract", V["wc_abs"]); out, miss, order = fill("manuscript_src.md")
    open(f"{H}/manuscript_filled.md", "w").write(out)
    for src in ("supplement_src.md", "cover_letter_src.md", "highlights_src.md"):
        if os.path.exists(f"{H}/{src}"):
            o2, m2, _ = fill(src); miss += m2; open(f"{H}/{src.replace('_src.md', '')}_filled.md", "w").write(o2.partition("<!--REFERENCES-->")[0])
    unused = [k for k in REF if k not in order]
    print(f"refs cited {len(order)}; unresolved keys: {sorted(set(miss))}")
