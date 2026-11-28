# Cover letter

Ho Chi Minh City, 28 November 2026

To the Editors, *Translational Lung Cancer Research*

Dear Editors,

We submit the Original Article "Rotating-plane video encoding of lung nodules for malignancy risk on screening CT: development, external validation in the National Lung Screening Trial, and view-level interpretability" for consideration in *Translational Lung Cancer Research*.

Radiologists judge a pulmonary nodule by viewing it in more than one plane, but most deep learning risk models read a fixed axial stack or a 3D cube. We rendered each nodule as short clips of a plane turning about 13 axes through its center and read them with frozen, publicly available video models. The model was developed on the LUNA25 public data set and validated without any tuning in 2,617 nodules from 648 National Lung Screening Trial participants who were not in the development data, against a 3D convolutional neural network, a CT foundation model and the Brock model. The hypotheses, margins and comparators were fixed in a protocol before the external data were scored, and the report follows TRIPOD+AI.

The results are mixed, and we report them as such. Multiple viewing directions clearly outperformed the axial stack, and the video model matched the Brock model and the foundation model, but a dedicated 3D CNN remained better, and the learned view weights did not concentrate on spiculated directions as hypothesized. We think these results, including the negative ones, are useful to readers who are weighing general-purpose pretrained models against task-specific models for nodule risk estimation.

Disclosure of related work: the same external NLST cohort, the in-house 3D CNN and foundation-model comparators and the Brock linkage were also used in a separate manuscript by our group, currently under review at another journal, which addresses a different question (size-independent morphology features) and does not use video encoders, view weighting or any of the analyses reported here. The text, figures and analyses of the present manuscript are original.

This manuscript has not been published and is not under consideration elsewhere. All authors have approved the manuscript and agree with its submission. The study used only publicly available, de-identified data. This research received no specific funding, and the authors have no conflicts of interest to declare.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn

on behalf of Quang-Tuyen Lai and Thanh-Nghia Nguyen
