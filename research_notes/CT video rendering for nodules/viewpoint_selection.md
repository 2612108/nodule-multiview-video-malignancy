# Best-viewpoint selection and next-best-view for volume data and 3D objects (2005-2026), incl. learned view selection for classification

Context: paper 6 idea. The nodule sits at the center of a "cinema". The model either picks the best seat(s) or aggregates all seats to judge malignancy.
Verification: DOIs were checked against the Crossref API (28/11/2026). Repo licenses were checked with the GitHub API (`gh api repos/...`) on the same day.

## (a) Scoring viewpoint quality for volume renderings (classic visualization line)

### Takeaway
There is a mature line of information-theoretic, hand-crafted "view goodness" scores for direct volume rendering (DVR), from 2005 to 2009: entropy over voxel visibility, feature or importance weighting, and time-varying extensions. DiffDVR (TVCG 2022) made the entropy objective differentiable, so the best viewpoint can be found by gradient descent through a volume renderer. That is the bridge to learned, end-to-end camera selection. None of these scores is task-driven: they measure how much is visible or informative, not how useful a view is for diagnosis.

### Cited Findings
- **Bordoloi & Shen, "View Selection for Volume Rendering", IEEE Visualization 2005, pp. 487-494, DOI 10.1109/VISUAL.2005.1532833.** Entropy-based view "goodness". It combines the transfer function, the data distribution and voxel visibility. It also gives view-similarity measures to partition the view sphere. — [Crossref/OSU PDF](https://web.cse.ohio-state.edu/~shen.94/Research/Gravity/Project_3_files/Bordoloi2005.pdf); [DOI](https://doi.org/10.1109/VISUAL.2005.1532833)
- **Takahashi et al., "A Feature-Driven Approach to Locating Optimal Viewpoints for Volume Visualization", IEEE Vis 2005, DOI 10.1109/VISUAL.2005.1532834.** It decomposes the volume into feature components (interval volumes), finds the optimal view for each, and combines them with weights. — [PDF](https://www.u-aizu.ac.jp/~shigeo/research/viewpoint/vis2005.pdf); [DOI](https://doi.org/10.1109/VISUAL.2005.1532834)
  - Caution: one search summary mixed up the two DOIs above. Crossref confirms 1532833 = Bordoloi & Shen and 1532834 = Takahashi.
- **Viola, Feixas, Sbert, Gröller, "Importance-Driven Focus of Attention", IEEE TVCG 2006, DOI 10.1109/TVCG.2006.152.** It picks characteristic views of a user-selected object (focus), using a viewpoint/object information channel (mutual information). This is conceptually closest to "the nodule is the focus object". — [DOI](https://doi.org/10.1109/TVCG.2006.152)
  - Precursor: Viola, Kanitsar, Gröller, "Importance-driven volume rendering", IEEE Vis 2004, DOI 10.1109/VISUAL.2004.48. — [DOI](https://doi.org/10.1109/VISUAL.2004.48)
- **Ji & Shen, "Dynamic View Selection for Time-Varying Volumes", IEEE TVCG 2006, DOI 10.1109/TVCG.2006.137.** Per-time-step view quality (opacity/color/curvature entropy), then a smooth camera path through good views. This is a "cinematic camera path" precedent. — [PDF](https://web.cse.ohio-state.edu/~shen.94/Research/Gravity/Project_3_files/Ji2006.pdf); [DOI](https://doi.org/10.1109/TVCG.2006.137)
- **Tao, Ma, Shen, Wang et al., "Structure-aware viewpoint selection for volume visualization", IEEE PacificVis 2009, DOI 10.1109/PACIFICVIS.2009.4906856.** — [DOI](https://doi.org/10.1109/PACIFICVIS.2009.4906856)
- Survey of the info-theoretic measures (viewpoint entropy, viewpoint mutual information, the viewpoint information channel) in scientific visualization: Wang & Shen, "Information Theory in Scientific Visualization", Entropy 13(1):254, 2011. — [MDPI](https://mdpi.com/1099-4300/13/1/254); [Viewpoint information channel PDF (UdG)](https://dugi-doc.udg.edu/bitstream/10256/12312/1/Viewpoint-information-channel.pdf)
- **Learned (supervised) viewpoint recommendation for volumes:**
  - Yang et al., "Deep learning-based viewpoint recommendation in volume visualization", J. Visualization 2019, DOI 10.1007/s12650-019-00583-4. — [DOI](https://doi.org/10.1007/s12650-019-00583-4)
  - "CNNs based Viewpoint Estimation for Volume Visualization" (arXiv 1807.07449). It is trained on DVR images from public volumes including CT heads, with 2,352 discretized viewpoints. It is supervised viewpoint classification, not optimized for a downstream task. — [arXiv](https://arxiv.org/abs/1807.07449)
- **Weiss & Westermann, "Differentiable Direct Volume Rendering", IEEE TVCG 2022 (VIS 2021), DOI 10.1109/TVCG.2021.3114769, arXiv 2107.12672.**
  - All continuous DVR parameters are differentiable: camera, transfer function, densities.
  - Memory stays constant because the blending is inverted analytically.
  - Demo: best-viewpoint selection by maximizing differentiable visual entropy. It is compared with 256 random views on a sphere and uses 8 initializations.
  - It also does transfer-function reconstruction from images.
  — [arXiv](https://arxiv.org/abs/2107.12672); [TUM page](https://cs.cit.tum.de/cg/research/publications/2021/differentiable-direct-volume-rendering); [DOI](https://doi.org/10.1109/TVCG.2021.3114769)
  - Code: [github.com/shamanDevel/DiffDVR](https://github.com/shamanDevel/DiffDVR). The LICENSE file is BSD-style ("Redistribution and use in source and binary forms..."), and GitHub reports it as NOASSERTION. Its copyright line still reads "Anonymous for Peer Review". A fork is at swj0418/DiffDVR.

### Inferences
- Entropy-style scores can serve as a non-learned baseline "seat score" for a cinema renderer. For example, rank N candidate seats by the visibility entropy of the nodule voxels after segmentation-masked transfer function weighting. That gives a cheap ablation: learned seat vs entropy-best seat vs all seats.
- Viola 2006 (focus object + mutual information) maps most directly onto "nodule = focus, lung/vessels = context". Its visibility measure could be used to penalize seats where vessels occlude the nodule.
- Ji & Shen 2006 justifies treating an ordered camera path as a video. A smooth orbit is a "dynamic view" sequence, which is the kind of input a video encoder expects.

### Gaps
- Vázquez et al. 2001 ("viewpoint entropy", VMV 2001) is the origin of viewpoint entropy for meshes. I did not verify a DOI. VMV proceedings may not have one.
- I found no published comparison of hand-crafted view-quality scores against diagnostic task performance on medical volumes.

## (b) Learning view selection / attention end-to-end for classification (multi-view 3D recognition)

### Takeaway
- **Fixed-camera aggregators** (MVCNN, GVCNN, view-GCN, ViewFormer) learn how to weight and pool views but not where the cameras go.
- **RotationNet** learns which seat each image came from (latent pose) jointly with the class, and works with partial view sets.
- **MVTN** is the only mainstream method that regresses camera positions end-to-end through a differentiable renderer. It improves every backbone by about 0.8 to 2.2 points on ModelNet40 at negligible cost.
- **Active / next-best-view RL** (Johns 2016; Jayaraman & Grauman 2016/2019) chooses the next seat sequentially under a view budget.

### Cited Findings
- **MVCNN.** Su et al., "Multi-view Convolutional Neural Networks for 3D Shape Recognition", ICCV 2015, DOI 10.1109/ICCV.2015.114.
  - 12 or 80 fixed rendered views, a shared CNN and view max-pooling.
  - ModelNet40: 90.1% (as listed in the RotationNet and MVTN tables).
  - Code: [suhangpro/mvcnn](https://github.com/suhangpro/mvcnn) (MIT) and [jongchyisu/mvcnn_pytorch](https://github.com/jongchyisu/mvcnn_pytorch) (MIT).
  — [DOI](https://doi.org/10.1109/ICCV.2015.114)
- **GVCNN.** Feng et al., CVPR 2018, DOI 10.1109/CVPR.2018.00035. It groups views by discriminability scores before pooling, a form of learned view weighting. ModelNet40: 93.1% (MVTN table). — [DOI](https://doi.org/10.1109/CVPR.2018.00035)
- **Dominant Set Clustering and Pooling.** Wang et al., BMVC 2017, DOI 10.5244/C.31.64. ModelNet40: 93.8%. — [DOI](https://doi.org/10.5244/C.31.64)
- **RotationNet.** Kanezaki, Matsushita, Nishida, CVPR 2018, DOI 10.1109/CVPR.2018.00526; TPAMI 2021 version DOI 10.1109/TPAMI.2019.2922640.
  - Viewpoint labels are latent variables, learned unsupervised from unaligned objects. The class and the pose are predicted jointly.
  - Setups: case (i) has 12 views on a circle; case (ii) has 20 dodecahedron views.
  - Table 5: ModelNet40 97.37%, ModelNet10 98.46%.
  - Caveats on those numbers:
    - A secondary summary says the 97.37% is the maximum over 11 rotation trials, with an average of about 94.68%. I did not see this on the pages I read, so check the paper text before quoting it.
    - MVTN re-ran RotationNet under a unified renderer and got 91.6% with 12 fixed views.
  - Fig. 4 shows accuracy against the number of views used at test time, from 1 to 12 or 20. RotationNet handles partial and sequential view sets. On RGBD it reaches 90.44% instance accuracy from a single view and 97.45% from 12 views (Table 6).
  - Code: [kanezaki/pytorch-rotationnet](https://github.com/kanezaki/pytorch-rotationnet) (BSD-2-Clause) and [kanezaki/rotationnet](https://github.com/kanezaki/rotationnet) (Caffe, BSD-2-Clause).
  — [arXiv 1603.06208](https://arxiv.org/abs/1603.06208); [CVF](https://openaccess.thecvf.com/content_cvpr_2018/html/Kanezaki_RotationNet_Joint_Object_CVPR_2018_paper.html); [DOI](https://doi.org/10.1109/CVPR.2018.00526)
- **view-GCN.** Wei, Yu, Sun, CVPR 2020, DOI 10.1109/CVPR42600.2020.00192; view-GCN++ in TPAMI 2023, DOI 10.1109/TPAMI.2022.3221785.
  - A graph over views built from camera coordinates. It uses hierarchical "view-sampling" to keep discriminative views, which is learned selection over a fixed camera set.
  - ModelNet40: 97.6% reported (20 views, pre-rendered images). MVTN re-ran it at 93.0/93.3% (12/20 views) with its own renderer, so the reported numbers depend strongly on the renderer.
  - Code: [weixmath/view-GCN](https://github.com/weixmath/view-GCN). **No license file**, so default copyright applies. Usable for research comparison; do not redistribute.
  — [DOI](https://doi.org/10.1109/CVPR42600.2020.00192)
- **CVR.** Wei et al., "Learning Canonical View Representation for 3D Shape Recognition with Arbitrary Views", ICCV 2021, DOI 10.1109/ICCV48922.2021.00046. It handles arbitrary, unaligned camera sets by mapping them to canonical view features. Code: [weixmath/CVR](https://github.com/weixmath/CVR) (no license). — [DOI](https://doi.org/10.1109/ICCV48922.2021.00046)
- **Equivariant Multi-View Networks.** Esteves et al., ICCV 2019, DOI 10.1109/ICCV.2019.00165. Group convolution over the discrete rotation group of camera positions. — [DOI](https://doi.org/10.1109/ICCV.2019.00165)
- **MVTN.** Hamdi, Giancola, Ghanem, ICCV 2021, DOI 10.1109/ICCV48922.2021.00007; extended in IJCV 2024 ("MVTN: Learning Multi-View Transformations for 3D Understanding", DOI 10.1007/s11263-024-02283-5, arXiv 2212.13462). Details below are from the ar5iv full text of arXiv 2011.13244.
  - How the cameras are learned:
    - A PointNet encoder (2,048 points, 40-d feature) feeds a small MLP.
    - The MLP regresses azimuth and elevation per view through a scaled tanh.
    - Variants: MVTN-direct, MVTN-circular and MVTN-spherical. The last two learn offsets from the initial layout, bounded to ±180°/M in azimuth.
    - Rendering uses PyTorch3D differentiable mesh or point-cloud renderers at 224×224, with M = 12 or 20 views.
    - Training is end-to-end with any multi-view classifier and needs no view supervision.
  - ModelNet40 overall accuracy:
    - MVTN reaches 93.8% (12 views, best of 4 runs; mean 93.4 ± 0.3).
    - Gains over fixed views (Table 7): MVCNN 90.4→92.6, RotationNet 91.6→93.2, ViewGCN 93.0→93.8.
  - ScanObjectNN: 92.6 (OBJ_BG), 92.3 (OBJ_ONLY), 82.8 (PB_T50_RS).
  - Cost: the regressor alone has about 9K parameters and takes about 0.9 ms. With the PointNet encoder the module is about 1.78 GFLOPs and about 4 ms, against about 44 GFLOPs for MVCNN or ViewGCN.
  - Code: [ajhamdi/MVTN](https://github.com/ajhamdi/MVTN) has **no license file**. Its successor library, [ajhamdi/mvtorch](https://github.com/ajhamdi/mvtorch), is **MIT**, so prefer mvtorch for reuse.
  — [arXiv 2011.13244](https://arxiv.org/abs/2011.13244); [ar5iv full text](https://ar5iv.labs.arxiv.org/html/2011.13244); [DOI](https://doi.org/10.1109/ICCV48922.2021.00007); [IJCV DOI](https://doi.org/10.1007/s11263-024-02283-5)
- **ViewFormer.** Sun et al., "ViewFormer: View Set Attention for Multi-view 3D Shape Understanding", arXiv 2305.00161 (2023).
  - Views are treated as a permutation-invariant set, with Transformer attention across views.
  - 98.8% on ModelNet40 with 2 attention blocks and 4.8M parameters (self-reported, on pre-rendered views).
  - Follow-up: VSFormer, arXiv 2409.09254.
  - Do not confuse it with the unrelated occupancy "ViewFormer" (arXiv 2405.04299).
  — [arXiv](https://arxiv.org/abs/2305.00161); [VSFormer](https://arxiv.org/html/2409.09254v1)
- **Active recognition / next-best-view (RL or learned policy):**
  - Johns, Leutenegger, Davison, "Pairwise Decomposition of Image Sequences for Active Multi-view Recognition", CVPR 2016, DOI 10.1109/CVPR.2016.414. It also predicts the next-best-view. — [DOI](https://doi.org/10.1109/CVPR.2016.414)
  - Jayaraman & Grauman, "Look-Ahead Before You Leap: End-to-End Active Recognition by Forecasting the Effect of Motion", ECCV 2016, DOI 10.1007/978-3-319-46454-1_30. — [DOI](https://doi.org/10.1007/978-3-319-46454-1_30)
  - Jayaraman & Grauman, "End-to-End Policy Learning for Active Visual Categorization", TPAMI 2019, DOI 10.1109/TPAMI.2018.2840991. An RL policy selects camera motions under a budget, jointly with the classifier. — [DOI](https://doi.org/10.1109/TPAMI.2018.2840991)
- **Benchmark origin.** ModelNet: Wu et al., "3D ShapeNets", CVPR 2015, DOI 10.1109/CVPR.2015.7298801. — [DOI](https://doi.org/10.1109/CVPR.2015.7298801)
- **Review.** "Deep Models for Multi-View 3D Object Recognition: A Review" (arXiv 2404.15224, 2024). It lists RotationNet's ModelNet40 figure differently (93.90 mAP, a different metric). — [arXiv](https://arxiv.org/pdf/2404.15224)

### Inferences
- **Reported ModelNet40 numbers are not comparable across papers.** They depend on the renderer, the view count and best-of-N trials (view-GCN 97.6 reported vs 93.0 re-run; RotationNet 97.37 vs 91.6). For our paper, all view strategies should be compared under one renderer, one seed protocol and repeated runs, which follows the MVTN Table 7 design.
- Three ways to realize "pick the best seat", from cheapest to most complex:
  1. **Soft attention over a fixed dense set of seats.** Use view-GCN-style or ViewFormer-style set attention. The attention weights are the "best seat" readout.
  2. **RotationNet-style latent seat assignment.** Gives an argmax seat per case, plus robustness to few views.
  3. **MVTN-style regressed camera offsets** through a differentiable renderer. This learns where the seats are.
- The RL next-best-view methods are heavier to train and probably unnecessary for a single small static object. The value would be "fewer views" or efficiency claims, which are not central here.

### Gaps
- I did not verify the ViewFormer code repository or its license; no official repo was found in the search.
- I could not confirm the RotationNet "max over 11 trials" detail from the pages read (pages 6-7 show the Table 5 numbers only).
- The MVTN IJCV 2024 extension results (e.g., 3D detection, part segmentation) were not read.

## (c) Medical use (CT lesions) and aggregation of multi-view features

### Takeaway
CT nodule work has used many **fixed** 2D views or planes, aggregated by fusion, max-pooling or attention: Setio 2016 (9 planes), MV-KBC 2019, Kang 2017, and 2022-2026 multi-view ViT and SE fusion. I found **no published work that learns camera viewpoints through differentiable (volume) rendering for CT lesion classification.** The closest medical "learned view" work is RL plane localization (3D ultrasound standard planes; landmark agents), which targets navigation, not classification. This is a usable novelty gap for paper 6, but it needs a careful prior-art claim ("to our knowledge").

### Cited Findings
- Setio et al., "Pulmonary Nodule Detection in CT Images: False Positive Reduction Using Multi-View Convolutional Networks", IEEE TMI 2016, DOI 10.1109/TMI.2016.2536809. Fixed planar views, fused by late fusion. — [DOI](https://doi.org/10.1109/TMI.2016.2536809)
- Xie et al., "Knowledge-based Collaborative Deep Learning for Benign-Malignant Lung Nodule Classification on Chest CT" (MV-KBC), IEEE TMI 2019, DOI 10.1109/TMI.2018.2876510. Nine fixed planar views, each with ResNet sub-models, fused adaptively. — [DOI](https://doi.org/10.1109/TMI.2018.2876510)
- Kang et al., "3D multi-view convolutional neural networks for lung nodule classification", PLoS ONE 2017. On LIDC-IDRI, multi-view-one-network beat one-view-one-network. — [PMC5690636](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5690636/)
- Multi-view multi-scale CNN for nodule type classification (Pattern Recognition 2018). It pre-trains a view-independent model, then max-pools over views. — [Stony Brook PDF](https://www3.cs.stonybrook.edu/~qin/research/2018-pr-multi-view-cnns-for-lung-nodule.pdf)
- "Pulmonary Nodule Classification with Multi-View Convolutional Vision Transformer", IJCNN 2022, DOI 10.1109/IJCNN55064.2022.9892716. — [DOI](https://doi.org/10.1109/IJCNN55064.2022.9892716)
- "Multi-Scale Multi-View Model Based on Ensemble Attention for Benign-Malignant Lung Nodule Classification", CISP-BMEI 2022, DOI 10.1109/CISP-BMEI56279.2022.9979905. — [DOI](https://doi.org/10.1109/CISP-BMEI56279.2022.9979905)
- A search summary mentions a 2026 tri-view nodule framework with "View-Weighted Fusion" (learned view contribution, not camera placement). I did not open the full text or verify it. — [PMC10950768 (search hit)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10950768)
- MIP-based multi-view nodule detection (arXiv 1904.05956): projection renderings with fixed directions as CNN input. — [arXiv](https://arxiv.org/pdf/1904.05956)
- RL view/plane navigation in medical volumes (navigation, not classification):
  - Alansary et al., "Evaluating reinforcement learning agents for anatomical landmark detection", Medical Image Analysis 2019, DOI 10.1016/j.media.2019.02.007. — [DOI](https://doi.org/10.1016/j.media.2019.02.007)
  - "Agent With Warm Start and Adaptive Dynamic Termination for Plane Localization in 3D Ultrasound", IEEE TMI 2021, DOI 10.1109/TMI.2021.3069663. — [DOI](https://doi.org/10.1109/TMI.2021.3069663)
- Targeted searches for "learnable viewpoints / differentiable volume rendering / CT classification" returned only MVTN (meshes and point clouds) and the volume-viz viewpoint-estimation paper. Neither applies to medical classification. — [search results incl. arXiv 2212.13462, 1807.07449](https://arxiv.org/abs/2212.13462)

### Inferences — recommended design ("learnable cinema seats + frozen video encoder")
1. **Renderer.** Use a differentiable ray-marching DVR or MIP of the nodule-centered CT patch (e.g., 64³ at 0.7 mm).
   - Options: the DiffDVR approach (BSD-style), or a simple custom PyTorch ray-marcher (trilinear `grid_sample` along rays, front-to-back alpha compositing). A custom one is easiest to control and avoids license ambiguity.
   - PyTorch3D also ships a volume ray-marcher. Its GitHub license is reported as NOASSERTION (BSD-style file); check before use.
   - Learnable transfer function: a small 1D LUT over HU (lung/solid/calcified windows), optionally learned.
2. **Seats.** Parameterize a camera orbit (elevation, azimuth offsets, optional radius/zoom) MVTN-style.
   - Use bounded offsets from a uniform circle or spherical layout, via tanh scaling, ±180°/M.
   - Regress them from a cheap 3D encoder of the patch, e.g., a tiny 3D CNN replacing PointNet.
   - Order the M seats along a smooth path so the rendered sequence is a "video", following Ji & Shen 2006.
3. **Frozen video encoder.** Feed the T = M frames to a frozen video backbone (e.g., VideoMAE / V-JEPA / InternVideo-class). Gradients flow through the frozen encoder to the camera parameters and the transfer function, plus a light head. This is the MVTN principle with a frozen backbone; MVTN itself trained the backbone.
   - Risk: with a frozen encoder, camera gradients may be weak or noisy. Mitigations:
     - Warm-start from a uniform orbit.
     - Use a small learning rate on the camera parameters.
     - Optionally use a Gumbel-softmax "seat selection" over a dense candidate set as a non-gradient-through-renderer alternative.
4. **Aggregation baselines.** Compare under the same renderer, with repeated seeds:
   - (i) mean/max pooling (MVCNN);
   - (ii) attention or set-transformer pooling over per-frame features (ViewFormer-like), whose weights give a "best seat" map;
   - (iii) RotationNet-style best-seat argmax;
   - (iv) temporal modeling by the video encoder;
   - (v) a hand-crafted entropy-best seat (Bordoloi/Viola-style) as a non-learned seat selector.
5. **Report "which seats matter".** Learned camera distributions and attention per seat give an interpretable "best seat" figure. Test whether learned seats cluster at margin-revealing angles, e.g., spiculation/lobulation silhouettes. Watch for size leakage: zoom and radius should be fixed or normalized.

### Gaps
- No direct medical precedent for learned camera placement for CT lesion classification was found. A broader PubMed/Scopus prior-art check is still needed before claiming novelty.
- No evidence found yet on whether frozen video encoders give useful gradients for camera-parameter optimization. This needs a pilot.
- Licenses of the candidate video encoders (VideoMAE, V-JEPA, etc.) were not covered here; they are presumably covered by another research note.
