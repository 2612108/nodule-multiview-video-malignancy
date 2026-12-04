# Cover letter

Ho Chi Minh City, 4 December 2026

To the Editors, *Computerized Medical Imaging and Graphics*

Dear Editors,

We submit the Full Length Article "Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate" for consideration in *Computerized Medical Imaging and Graphics*.

Video foundation models trained on natural video are now used as frozen feature extractors in medical imaging. We asked whether path-traced, photorealistic renderings of a lung nodule, shown as orbit clips, are a better input for three such models than planar clips of the same viewing axes. This question joins two themes of the journal: medical visualization and foundation models.

The main result is negative, and we think it is useful to readers who build or evaluate imaging models. Rendering raised the AUC of all three encoders in an external set from the National Lung Screening Trial (2,617 nodules). In that set, however, benign and malignant nodules came mostly from different annotation sources and differed greatly in size. Annotated diameter alone reached an AUC of 0.978, and no image score added more than 0.002 to it. Prespecified ablations tied most of the gain to a fade of the context whose radius is set from the renderer's own size estimate; that estimate alone reached an AUC of 0.906. In post hoc checks, no gain was detected after size adjustment or in size-matched nodules; ray casting performed like path tracing, and repeated renders and fold splits left every reading unchanged. In a held-out screening cohort with one annotation procedure for all nodules (Duke Lung Cancer Screening dataset, 1,613 participants), all six rendered-minus-planar differences were negative, and none replicated. The planar clips, read by encoders that had never seen CT, reached AUCs similar to those of the exam Lung-RADS category and a trained 3D CNN; the paired comparisons were post hoc and set no equivalence margin.

We report which analyses were prespecified and which were not. The rendered comparison was added after the planar external results were known, so it is exploratory. The size-adjusted analyses, the ablations and the held-out test, with its rule for replication, were written before they were run. The comparisons with Lung-RADS and Sybil in the held-out cohort were post hoc. A table in the Methods gives the status of each analysis.

The manuscript is a short article (about 4,576 words in the main text, five tables and three figures), with details in one supplementary file. It has not been published and is not under consideration elsewhere. Both authors have approved the manuscript and agree with its submission. The study used only publicly available, de-identified data. This research received no specific funding, and the authors have no competing interests to declare. The analysis code repository is made public at submission.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. Tel: +84 90 178 8455

on behalf of Quang-Tuyen Lai and Thanh-Nghia Nguyen
