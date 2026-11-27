"""Vancouver reference strings (TLCR: >3 authors -> first three + et al.). Every DOI checked against Crossref/DataCite
(refs_cache.json, crossref_check.py) on 27/11/2026. -> refs.json"""
import json
R = {
 # epidemiology, screening, guidelines
 "bray": "Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin 2024;74:229-63. doi: 10.3322/caac.21834",
 "nlst": "National Lung Screening Trial Research Team. Reduced lung-cancer mortality with low-dose computed tomographic screening. N Engl J Med 2011;365:395-409. doi: 10.1056/NEJMoa1102873",
 "nelson": "de Koning HJ, van der Aalst CM, de Jong PA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382:503-13. doi: 10.1056/NEJMoa1911793",
 "fleischner": "MacMahon H, Naidich DP, Goo JM, et al. Guidelines for management of incidental pulmonary nodules detected on CT images: from the Fleischner Society 2017. Radiology 2017;284:228-43. doi: 10.1148/radiol.2017161659",
 "lungrads": "Christensen J, Prosper AE, Wu CC, et al. ACR Lung-RADS v2022: assessment categories and management recommendations. Chest 2024;165:738-53. doi: 10.1016/j.chest.2023.10.028",
 "brock": "McWilliams A, Tammemagi MC, Mayo JR, et al. Probability of cancer in pulmonary nodules detected on first screening CT. N Engl J Med 2013;369:910-9. doi: 10.1056/NEJMoa1214726",
 "mayo": "Swensen SJ, Silverstein MD, Ilstrup DM, et al. The probability of malignancy in solitary pulmonary nodules. Arch Intern Med 1997;157:849-55. doi: 10.1001/archinte.1997.00440290031002",
 "brockval": "Chung K, Mets OM, Gerke PK, et al. Brock malignancy risk calculator for pulmonary nodules: validation outside a lung cancer screening population. Thorax 2018;73:857-63. doi: 10.1136/thoraxjnl-2017-211372",
 # deep learning for nodules
 "ardila": "Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. doi: 10.1038/s41591-019-0447-x",
 "venk21": "Venkadesh KV, Setio AAA, Schreuder A, et al. Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT. Radiology 2021;300:438-47. doi: 10.1148/radiol.2021204433",
 "baldwin": "Baldwin DR, Gustafson J, Pickup L, et al. External validation of a convolutional neural network artificial intelligence tool to predict malignancy in pulmonary nodules. Thorax 2020;75:306-12. doi: 10.1136/thoraxjnl-2019-214104",
 "massion": "Massion PP, Antic S, Ather S, et al. Assessing the accuracy of a deep learning method to risk stratify indeterminate pulmonary nodules. Am J Respir Crit Care Med 2020;202:241-9. doi: 10.1164/rccm.201903-0505OC",
 "sybil": "Mikhael PG, Wohlwend J, Yala A, et al. Sybil: a validated deep learning model to predict future lung cancer risk from a single low-dose chest computed tomography. J Clin Oncol 2023;41:2191-200. doi: 10.1200/JCO.22.01345",
 "peeters": "Peeters D, Alves N, Venkadesh KV, et al. Enhancing a deep learning model for pulmonary nodule malignancy risk estimation in chest CT with uncertainty estimation. Eur Radiol 2024;34:6639-51. doi: 10.1007/s00330-024-10714-7",
 "setio16": "Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809",
 "shen17": "Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029",
 "mpv": "Abdelrahman SA, Abdelwahab MM, Sayed MS. Malignancy classification of lung nodule based on accumulated multi planar views and canonical correlation analysis. In: 2018 IEEE International Symposium on Multimedia (ISM). Taichung: IEEE; 2018:21-4. doi: 10.1109/ISM.2018.00012",
 "acs": "Yang J, Huang X, He Y, et al. Reinventing 2D convolutions for 3D images. IEEE J Biomed Health Inform 2021;25:3009-18. doi: 10.1109/JBHI.2021.3049452",
 "hscnn": "Shen S, Han SX, Aberle DR, et al. An interpretable deep hierarchical semantic convolutional neural network for lung nodule malignancy classification. Expert Syst Appl 2019;128:84-95. doi: 10.1016/j.eswa.2019.01.048",
 "reyes": "Reyes M, Meier R, Pereira S, et al. On the interpretability of artificial intelligence in radiology: challenges and opportunities. Radiol Artif Intell 2020;2:e190043. doi: 10.1148/ryai.2020190043",
 "spic": "Choi W, Nadeem S, Alam SR, et al. Reproducible and interpretable spiculation quantification for lung cancer screening. Comput Methods Programs Biomed 2021;200:105839. doi: 10.1016/j.cmpb.2020.105839",
 "cir": "Choi W, Dahiya N, Nadeem S. CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction. In: Medical Image Computing and Computer Assisted Intervention - MICCAI 2022. Lecture Notes in Computer Science. Cham: Springer; 2022:13-22. doi: 10.1007/978-3-031-16443-9_2",
 # foundation and video models
 "fmcib": "Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9",
 "moor": "Moor M, Banerjee O, Abad ZSH, et al. Foundation models for generalist medical artificial intelligence. Nature 2023;616:259-65. doi: 10.1038/s41586-023-05881-4",
 "paschali": "Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597",
 "videomae": "Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732",
 "vjepa2": "Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985",
 "kinetics": "Kay W, Carreira J, Simonyan K, et al. The Kinetics human action video dataset [preprint]. arXiv 2017. doi: 10.48550/arXiv.1705.06950",
 "surgvid": "Lee S, Rahul F, De S. Video-based assessment of surgical skills using frozen pretrained video foundation models. NPJ Digit Med 2026. doi: 10.1038/s41746-026-03249-2",
 "mil": "Ilse M, Tomczak JM, Welling M. Attention-based deep multiple instance learning [preprint]. arXiv 2018. doi: 10.48550/arXiv.1802.04712",
 # methods / statistics / reporting
 "tripod": "Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. doi: 10.1136/bmj-2023-078378",
 "delong": "DeLong ER, DeLong DM, Clarke-Pearson DL. Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach. Biometrics 1988;44:837-45. doi: 10.2307/2531595",
 "vickers": "Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. Med Decis Making 2006;26:565-74. doi: 10.1177/0272989X06295361",
 "calib": "Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med 2019;17:230. doi: 10.1186/s12916-019-1466-7",
 "holm": "Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.",
 "efron": "Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593",
 "varo": "Varoquaux G, Cheplygina V. Machine learning for medical imaging: methodological failures and recommendations for the future. NPJ Digit Med 2022;5:48. doi: 10.1038/s41746-022-00592-y",
 "yu22": "Yu AC, Mohajer B, Eng J. External validation of deep learning algorithms for radiologic diagnosis: a systematic review. Radiol Artif Intell 2022;4:e210064. doi: 10.1148/ryai.210064",
 # datasets
 "lidc": "Armato SG 3rd, McLennan G, Bidaut L, et al. The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): a completed reference database of lung nodules on CT scans. Med Phys 2011;38:915-31. doi: 10.1118/1.3528204",
 "luna16": "Setio AAA, Traverso A, de Bel T, et al. Validation, comparison, and combination of algorithms for automatic detection of pulmonary nodules in computed tomography images: the LUNA16 challenge. Med Image Anal 2017;42:1-13. doi: 10.1016/j.media.2017.06.015",
 "luna25img": "[dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; doi: 10.5281/zenodo.14223624",
 "luna25ann": "[dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; doi: 10.5281/zenodo.14673658",
 "nlsttcia": "[dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; doi: 10.7937/TCIA.HMQ8-J677",
 "idc": "Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180",
 "tcia": "Clark K, Vendt B, Smith K, et al. The Cancer Imaging Archive (TCIA): maintaining and operating a public information repository. J Digit Imaging 2013;26:1045-57. doi: 10.1007/s10278-013-9622-7",
 "sybilds": "[dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; doi: 10.5281/zenodo.15643334",
 "nlstseg": "[dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; doi: 10.5281/zenodo.17362624",
 "lidcnlst": "[dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; doi: 10.7937/Y2DX-E334",
 "cirds": "[dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; doi: 10.5281/zenodo.6762573",
 # Translational Lung Cancer Research
 "tlcr_tao22a": "Tao G, Zhu L, Chen Q, et al. Prediction of future imagery of lung nodule as growth modeling with follow-up computed tomography scans using deep learning: a retrospective cohort study. Transl Lung Cancer Res 2022;11:250-62. doi: 10.21037/tlcr-22-59",
 "tlcr_tao22b": "Tao G, Shi D, Yu L, et al. Longitudinal prediction of lung nodule invasiveness by sequential modelling with common clinical computed tomography (CT) measurements: a prediction accuracy study. Transl Lung Cancer Res 2022;11:845-57. doi: 10.21037/tlcr-22-319",
 "tlcr_ashraf": "Ashraf I, Hur S, Park Y. Future lung cancer prediction using low-dose chest computed tomography. Transl Lung Cancer Res 2023;12:1652-4. doi: 10.21037/tlcr-23-235",
 "tlcr_xie": "Xie J, Wang S, Cheng J, et al. Development and validation of a dual-attention deep learning prediction model for noninvasive differentiation of pulmonary invasive mucinous adenocarcinoma from inflammatory pulmonary nodules. Transl Lung Cancer Res 2026;15:169. doi: 10.21037/tlcr-2026-1-0205",
 "tlcr_miao": "Miao S, Han Z, Wang F, et al. A radiomics nomogram integrated with radiological features for preoperative prediction of lung nodule invasiveness: comparison with Lung-RADS. Transl Lung Cancer Res 2026;15:46. doi: 10.21037/tlcr-2025-1083",
 "tlcr_jiang": "Jiang Q, Jiang X, Wu X, et al. A narrative review on CT-based evaluation and prediction of lung nodule growth: current status and future directions. Transl Lung Cancer Res 2026;15:184. doi: 10.21037/tlcr-2026-0344",
 "tlcr_pan": "Pan W, Li S, Tian B, et al. Artificial intelligence in medical education for pulmonary nodule management: a narrative review. Transl Lung Cancer Res 2025;14:4068-77. doi: 10.21037/tlcr-2025-313",
}
if __name__ == "__main__":
    json.dump(R, open("refs.json", "w"), indent=1); print(len(R), "references")
