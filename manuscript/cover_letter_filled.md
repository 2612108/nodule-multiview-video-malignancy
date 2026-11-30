# Cover letter

Ho Chi Minh City, 30 November 2026

To the Editors, *Translational Lung Cancer Research*

Dear Editors,

We submit the Original Article "Path-traced versus planar views of lung nodules for frozen video foundation models: development in LUNA25, external validation in NLST and a held-out test in the Duke Lung Cancer Screening dataset" for consideration in *Translational Lung Cancer Research*.

Radiologists view a pulmonary nodule from several directions and in three dimensions, but most deep learning risk models read an axial stack or a 3D cube. We rendered each nodule with path tracing (NVIDIA Clara Viz) as orbiting clips, one orbit around each of 13 axes, in fixed and adaptive zoom modes. We compared these rendered clips with planar clips of the same axes, using three frozen, publicly available video encoders. Models were developed on the LUNA25 public data set and tested without tuning in 2,617 nodules from 648 National Lung Screening Trial participants who were not in the development data. Comparators were a 3D convolutional neural network, a CT foundation model probe and nodule diameter. The report follows TRIPOD+AI.

The main finding is that rendering improved the frozen video models on external data, most for the weakest encoder (VideoMAE v2: AUC 0.850 with planar clips and 0.909 with fixed-zoom rendering). The gain is representational. The rendered models did not outperform the 3D convolutional neural network (0.928) or annotated nodule diameter (0.978), and annotated size was very discriminative in this external set because benign and malignant nodules came from different annotation sources. Some results are mixed, and we report them as such: V-JEPA 2 did not improve in the development data, and the gains in the smallest nodules rest on very few malignant cases.

The rendered comparison was added by protocol amendment (A3) after the planar results for the external set were known. The Methods give the timeline, including the commit times of the analysis code, and the comparison is described as exploratory relative to the original protocol. The original planar hypotheses were not supported.

Disclosure of related work: the same external NLST cohort, the in-house 3D CNN and foundation-model comparators and the Brock linkage were also used in a separate manuscript by our group, currently under review at another journal. That manuscript asks how much of deep learning nodule malignancy estimation is explained by nodule size, using a size-matched evaluation. It does not use video encoders, rotating-plane clips, view weighting or any of the analyses reported here. The present manuscript includes only a brief, descriptive size analysis as a check on case mix. Its text, figures and analyses are original.

This manuscript has not been published and is not under consideration elsewhere. All authors have approved the manuscript and agree with its submission. The study used only publicly available, de-identified data. This research received no specific funding, and the authors have no conflicts of interest to declare.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn

on behalf of Quang-Tuyen Lai and Thanh-Nghia Nguyen
