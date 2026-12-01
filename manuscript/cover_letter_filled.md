# Cover letter

Ho Chi Minh City, 1 December 2026

To the Editors, *Translational Lung Cancer Research*

Dear Editors,

We submit the Original Article "Path-traced versus planar views of lung nodules for frozen video foundation models: development in LUNA25, external validation in NLST and a held-out test in the Duke Lung Cancer Screening dataset (an exploratory study)" for consideration in *Translational Lung Cancer Research*.

Frozen video foundation models can read short clips of a pulmonary nodule. We asked whether path-traced, rotating 3D renderings of each nodule (NVIDIA Clara Viz) are a better input for three such models than planar clips of the same 13 axes. Models were developed on LUNA25, tested without tuning in 2,617 nodules from National Lung Screening Trial (NLST) participants not in the development data, and then tested in a held-out cohort, the Duke Lung Cancer Screening dataset (1,613 participants, 144 with cancer), in which all nodules were annotated by one procedure. Comparators were a 3D convolutional neural network, a CT foundation-model probe, nodule size, the Brock model and, in the held-out cohort, the exam Lung-RADS category. The report follows TRIPOD+AI.

The main finding is negative, and we think it is useful. Rendering raised the AUC of all three encoders in NLST, but in NLST no model added more than 0.002 to annotated nodule size, because benign and malignant nodules came from different annotation sources. In the held-out cohort, rendering lowered the AUC for every encoder and zoom mode, and none of the six prespecified contrasts was replicated. Ablations showed that the NLST gain came from fading the context around the nodule, not from path tracing or lighting. In post hoc analyses of the held-out cohort, planar clips read by a frozen video model added information to the exam Lung-RADS category and box size. The study shows how annotation-source differences can create apparent gains in external validation of nodule models.

The rendered comparison was added by protocol amendment (A3) after the planar NLST results were known; the Methods give the timeline. The size-adjusted, ablation and held-out analyses, with the rule for calling a result replicated, were prespecified in later amendments (A4, A5) before they were run.

Disclosure of related work: our group has two other manuscripts under review at other journals that use some of the same data. One uses the same NLST cohort, 3D network, foundation-model comparator and Brock linkage to study how much of deep learning malignancy estimation is explained by nodule size. The other uses the Duke dataset with the same 3D network and foundation-model scores to study risk estimation within Lung-RADS categories. Neither uses video encoders, rendered or planar clips, or any of the analyses reported here. The text, figures and analyses of the present manuscript are original.

This manuscript has not been published and is not under consideration elsewhere. All authors have approved the manuscript and agree with its submission. The study used only publicly available, de-identified data. This research received no specific funding, and the authors have no conflicts of interest to declare.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn

on behalf of Quang-Tuyen Lai and Thanh-Nghia Nguyen
