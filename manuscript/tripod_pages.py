"""Add page/line numbers to the TRIPOD+AI checklist from the rendered manuscript PDF (out/Manuscript.pdf).
Line numbers are the continuous line numbers printed in the left margin of the rendered file (none on table pages).
TRIPOD_AI_checklist_src.md -> TRIPOD_AI_checklist.md.  needs PyMuPDF on PYTHONPATH."""
import os, re
import pymupdf
H = os.path.dirname(os.path.abspath(__file__))
A = {  # item -> anchor phrase (start of the sentence/heading that reports it)
 "1": "Path-traced rotating 3D views of lung nodules", "2": "Background: Radiologists view a pulmonary nodule", "3a": "Lung cancer remains the leading",
 "3b": "The intended use is research", "3c": "NLST participants were mostly White", "4": "We tested whether path-traced, rotating 3D renderings of each nodule",
 "5a": "This was a retrospective prediction model", "5b": "NLST enrolled participants between", "6a": "External test set.", "6b": "The reference standard was the NLST outcome",
 "7": "For every nodule, a 64", "8a": "The outcome was malignancy of the nodule", "8b": "The outcome came from the NLST record", "8c": "so outcome assessment was blind",
 "9a": "All index models used the same frozen", "9b": "Thirteen rotation axes through", "9c": "The Brock model (full model", "10": "No formal sample size calculation",
 "11": "Family history of lung cancer is not", "12a": "All model fitting and tuning used", "12b": "participant-level five-fold cross-validation with a fixed split",
 "12c": "used standardized logistic regression", "12d": "V4 was the original primary model", "12e": "Subgroups were formed by attenuation", "12f": "The unit of analysis was the nodule",
 "12g": "Calibration of V4 was assessed after logistic", "13": "class-weighted binary cross-entropy", "14": "by sex and by age", "15": "At a 10% risk threshold, V4 had",
 "16": "The proportion of malignant nodules was", "17": "The study was conducted in accordance", "18a": "Funding:", "18b": "Conflicts of Interest:",
 "18c": "The study protocol and its amendments", "18d": "the study was not registered", "18e": "Data Sharing Statement:", "18f": "Code and derived per-nodule scores",
 "19": "Patients and the public were not involved", "20a": "Figure 1. Flow of nodules", "20b": "Table 1. Characteristics", "20c": "Table 1. Characteristics",
 "21": "On the primary external set (Table 3, Figure 4)", "22": "The same V4 architecture was trained on the rendered clips", "23a": "On the primary external set (Table 3, Figure 4)", "23b": "Within annotated-diameter strata",
 "24": "After recalibration on LUNA25 only", "25": "Path-traced, rotating 3D renderings of a nodule", "26": "There are several limitations", "27a": "Outside research would need",
 "27b": "Outside research would need", "27c": "Future studies should test each rendering element",
}
doc = pymupdf.open(f"{H}/out/Manuscript.pdf"); lines = []  # (page, printed line number or None, text)
for pi, pg in enumerate(doc):
    hgt = pg.rect.height; rows = {}; nums = []
    for w in pg.get_text("words"):
        if w[3] > hgt - 50: continue  # footer (page number)
        if w[0] < 60 and w[4].isdigit(): nums.append((w[1], int(w[4]))); continue  # margin line number
        rows.setdefault(round(w[1]), []).append(w)
    for y in sorted(rows):
        txt = " ".join(w[4] for w in sorted(rows[y], key=lambda w: w[0])); near = [n for yn, n in nums if abs(yn - y) < 4]
        lines.append((pi + 1, near[0] if near else None, txt))
ln = sum(1 for l in lines if l[1] is not None)
flat = " ".join(t for _, _, t in lines); offs = []; pos = 0
for p_, l_, t in lines: offs.append((pos, p_, l_)); pos += len(t) + 1
ns, nmap = [], []  # space-free text with a map back to positions in flat (robust to line breaks inside phrases)
for i, ch in enumerate(flat):
    if not ch.isspace(): ns.append(ch); nmap.append(i)
ns = "".join(ns)
def where(ph):
    q = re.sub(r"\s+", "", ph); j = ns.find(q)
    if j < 0: j = ns.find(q[:20])
    if j < 0: return None
    i = nmap[j]
    for k in range(len(offs) - 1, -1, -1):
        if offs[k][0] <= i: return offs[k][1], offs[k][2]
src = open(f"{H}/TRIPOD_AI_checklist_src.md").read().splitlines(); out = []; miss = []
for row in src:
    m = re.match(r"\| (\w+) \|", row)
    if row.startswith("| Item"): row = row + " Page/line |"
    elif row.startswith("|---"): row = row + "---|"
    elif m and m.group(1) in A:
        w = where(A[m.group(1)]); row = row + ((f" p. {w[0]}, line {w[1]} |" if w[1] else f" p. {w[0]} |") if w else " — |")
        if not w: miss.append(m.group(1))
    elif m: row = row + " — |"
    out.append(row)
open(f"{H}/TRIPOD_AI_checklist.md", "w").write("\n".join(out) + "\n"); print("pages", len(doc), "lines", ln, "missing anchors", miss)
