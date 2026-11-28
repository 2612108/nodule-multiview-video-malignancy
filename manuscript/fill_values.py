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
def cis(d, nd=3): return f"{d['est']:+.{nd}f} (95% CI: {d['ci'][0]:+.{nd}f} to {d['ci'][1]:+.{nd}f})".replace("+", "+").replace("-", "−")
def cil(lst, nd=3): return {"est": lst[0], "ci": [lst[1], lst[2]]}
def P(p):  # TLCR P format
    if p is None: return "n/a"
    if p < 0.001: return "P<0.001"
    if p < 0.01: return f"P={p:.3f}"
    if p > 0.99: return "P>0.99"
    return f"P={p:.3f}" if 0.045 <= p <= 0.055 else f"P={p:.2f}"
def n(x): return f"{x:,}"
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
        if m in d: V[f"sg_{kk}_{m}"] = ci(d[m])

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

# --------------------------------------------------------------------------------------------------- text fill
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
        return "(" + ",".join(out) + ")"
    body, _, _ = txt.partition("<!--REFERENCES-->")
    body = re.sub(r"\[(@[^\]]+)\]", cite, body)
    refs = "\n".join(f"{i + 1}. {REF[k]}" for i, k in enumerate(order))
    return body + "<!--REFERENCES-->\n" + refs + "\n", miss, order


if __name__ == "__main__":
    if "--print" in sys.argv:
        for k in sorted(V): print(f"{k} = {V[k]}")
    import datetime
    V["title"] = open(f"{H}/manuscript_src.md").readline()[2:].strip(); V["date"] = f"{datetime.date.today():%d %B %Y}".lstrip("0")
    out, miss, order = fill("manuscript_src.md")
    open(f"{H}/manuscript_filled.md", "w").write(out)
    for src in ("supplement_src.md", "cover_letter.md"):
        if os.path.exists(f"{H}/{src}"):
            o2, m2, _ = fill(src); miss += m2; open(f"{H}/{src.replace('_src', '').replace('.md', '')}_filled.md", "w").write(o2.partition("<!--REFERENCES-->")[0])
    unused = [k for k in REF if k not in order]
    print(f"refs cited {len(order)}; unused in refs.json: {unused}; unresolved keys: {miss}")
