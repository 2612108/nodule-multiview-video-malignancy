# Cover letter

Ho Chi Minh City, 5 December 2026

To the Editor, *Journal of Medical Imaging*

Dear Editors,

We submit the research paper "Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate" for consideration in the *Journal of Medical Imaging*.

Video foundation models trained on natural video are now used as frozen feature extractors in medical imaging. We asked whether path-traced, photorealistic renderings of a lung nodule, shown as orbit clips, are a better input for three such models than planar clips of the same viewing axes. The question joins medical visualization and computer-aided diagnosis, both within the scope of the journal.

The main result is negative. Rendering raised the AUC of all three encoders in an external set from the National Lung Screening Trial (2,617 nodules). In that set, however, benign and malignant nodules came mostly from different annotation sources and differed greatly in size. Annotated diameter alone reached an AUC of 0.978, and no image score added more than 0.002 to it. Prespecified ablations tied most of the gain to a fade of the context around the nodule. In a held-out screening cohort with one annotation procedure for all nodules (Duke Lung Cancer Screening dataset, 1,613 participants), all six rendered-minus-planar differences were negative, and none replicated. A post hoc review of the renders showed that the transfer function hid faint nodules, most of which were benign in the first test set but not in the held-out cohort. We think the result is useful to readers who build or evaluate nodule models, because it shows how a test set assembled from several annotation sources can create an apparent gain.

We state which analyses were prespecified and which were not, and a table in the Methods gives the status of each. Post hoc analyses are labeled as such, and we make no equivalence claims.

The main text (Introduction to Conclusions, excluding tables, captions and references) has about 4,860 words, with five tables and three figures, with details in one supplementary file. It has not been published and is not under consideration elsewhere. Both authors have approved the manuscript and agree with its submission. The study used only publicly available, de-identified data. This research received no specific funding, and the authors have no conflicts of interest to declare. The analysis code repository will be made public at submission.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. Tel: +84 90 178 8455

on behalf of Quang-Tuyen Lai and Thanh-Nghia Nguyen
