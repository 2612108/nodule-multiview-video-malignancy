"""Bài 6 equations (native Word OMML), in the order of the @EQ lines in manuscript_src.md."""
from omml import v as V, t as T, cat, sub, sup, frac, par, nary, func, func_lim, hat


def bold(x):  # bold upright vector symbol
    return f'<m:r><m:rPr><m:sty m:val="b"/></m:rPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><m:t>{x}</m:t></m:r>'


def S(b, s):  # subscript helper with italic base and italic index
    return sub(V(b), V(s))


# (1) planar frame j of the clip about axis k
direction = par(cat(func("cos", S("θ", "j")), sub(bold("u"), V("k")), T(" + "), func("sin", S("θ", "j")), sub(bold("w"), V("k"))))
eq1 = cat(S("I", "k,j"), par(cat(V("s"), T(", "), V("t"))), T(" = "), V("V"),
          par(cat(bold("c"), T(" + "), V("s"), sub(bold("a"), V("k")), T(" + "), V("t"), direction)),
          T(",   "), S("θ", "j"), T(" = "), frac(cat(V("j"), V("π")), T("16")), T(",   "), V("j"), T(" = 0, …, 15"))

# (2) emission-absorption compositing along a ray
transm = nary("∏", cat(V("j"), T(" < "), V("i")), "", par(cat(T("1 − "), S("α", "j"))))
alpha = cat(T("1 − "), func("exp", par(cat(T("−"), V("σ"), par(S("h", "i")), T(" Δ")))))
eq2 = cat(V("C"), T(" = "), nary("∑", cat(V("i"), T(" = 1")), V("N"), cat(S("T", "i"), S("α", "i"), S("c", "i"))),
          T(",   "), S("T", "i"), T(" = "), transm, T(",   "), S("α", "i"), T(" = "), alpha)

# (3) V3 probe: mean clip feature, class-weighted L2 logistic regression
zmean = cat(S("z", "n"), T(" = "), frac(T("1"), T("13")), nary("∑", cat(V("k"), T(" = 1")), T("13"), cat(V("f"), par(S("x", "n,k")))))
prob = cat(S("p", "n"), T(" = "), func("sigmoid", par(cat(sup(bold("w"), T("⊤")), sub(hat(V("z")), V("n")), T(" + "), V("b")))))
loss = cat(frac(T("1"), T("2")), sup(par(bold("w"), "‖", "‖"), T("2")), T(" + "), V("C"),
           nary("∑", V("n"), "", cat(sub(V("ω"), S("y", "n")), V("ℓ"), par(cat(S("y", "n"), T(", "), S("p", "n"))))))
eq3 = cat(zmean, T(",   "), prob, T(",   "), func_lim("min", cat(bold("w"), T(", "), V("b")), loss))

# (4) primary contrast and the AUC
ind = lambda x: cat(T("𝟙"), par(x))
gt = ind(cat(S("s", "i"), T(" > "), S("s", "j"))); eq_ = ind(cat(S("s", "i"), T(" = "), S("s", "j")))
pair = par(cat(gt, T(" + "), frac(T("1"), T("2")), eq_))
auc = cat(T("AUC"), par(V("s")), T(" = "), frac(T("1"), cat(sub(V("n"), V("P")), sub(V("n"), V("N")))),
          nary("∑", cat(V("i"), T(" ∈ "), V("P")), "", nary("∑", cat(V("j"), T(" ∈ "), V("N")), "", pair)))
eq4 = cat(T("Δ = AUC"), par(sup(V("s"), T("R"))), T(" − AUC"), par(sup(V("s"), T("P"))), T(",   "), auc)

EQS = [eq1, eq2, eq3, eq4]
