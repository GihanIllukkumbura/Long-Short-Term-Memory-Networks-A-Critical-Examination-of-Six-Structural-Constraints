# Search and screening protocol

This file records the search strategy used for the literature component of the manuscript. It is
deposited so that the review can be inspected and repeated. It is not a full PRISMA export: the
database result counts were not retained during searching, and no intermediate counts are
reconstructed here. The manuscript reports this omission as a limitation.

## Databases and window

| Database | Purpose |
| --- | --- |
| IEEE Xplore | Architecture, benchmark and systems literature |
| ACM Digital Library | Architecture and NLP literature |
| arXiv | Preprints and foundational technical reports |
| MDPI | Open-access sensor, time-series and industrial monitoring work |
| PubMed | Clinical time-series and physiological-signal work |

Publication window: January 2013 to January 2026, with backward chaining to recover foundational
pre-2013 papers (for example Hochreiter & Schmidhuber, 1997; Bengio et al., 1994).

## Boolean families

Five families were adapted to each database's syntax:

1. `("LSTM" OR "long short-term memory") AND (limitation OR bottleneck OR failure OR constraint)`
2. `"LSTM" AND ("long-range dependency" OR memory OR "copy memory" OR "adding problem" OR pMNIST)`
3. `"LSTM" AND (interpretability OR explainability OR adversarial OR robustness)`
4. `"LSTM" AND (Transformer OR TCN OR S4 OR Mamba OR xLSTM OR GRU OR NTM OR DNC)`
5. `("recurrent neural network" OR RNN) AND ("gradient instability" OR "hyperparameter sensitivity" OR metric)`

Database-specific syntax variants (field codes, truncation and proximity operators) were applied at
the time of searching but were not archived. The five families above are the recorded logic.

## Screening rules

Records were deduplicated by title, DOI/arXiv identifier and first-author/year match.

Title and abstract screening removed:

- hardware-only implementation papers;
- domain-specific applications without architectural analysis;
- papers in which LSTM appeared only as an unexamined baseline.

Full-text screening retained a paper only when a quantitative benchmark, a mechanism claim or an
architecture-level comparison could be extracted.

## Inclusion criteria

1. Peer-reviewed publication, or a preprint that is foundational, highly cited (≥ 50 citations at
   screening) or necessary to represent a current architecture family.
2. Publication between 2013 and January 2026, with backward-chained foundational exceptions.
3. Direct treatment of LSTM architectural properties or behaviour.
4. A quantitative benchmark, mechanism claim or architecture-level comparison that could be
   extracted.

## Exclusion criteria

- Hardware-only implementation papers.
- Domain-specific variants without architectural analysis.
- Papers using LSTM only as an unexamined baseline.
- Reviews used as primary evidence. Reviews were eligible only as tertiary context.

## Preprint rule

A preprint was eligible if it was foundational, had at least 50 citations at screening, or was
necessary to represent a current architecture family (for example RWKV-7). All preprints are
identified in the manuscript's reference list.

## Retrospective classification

Retrospective study list. The 22 primary studies contributed LSTM mechanisms or design comparisons [1], [3], [9], [13]–[15], [17], [34], memory and sequence benchmarks [6]–[8], [11], [12], [16], [24], [26], training behaviour [21], [37], [38] or attribution and robustness results [22], [23], [41]. The 25 supporting references cover background, alternative methods and contextual comparisons [2], [4], [5], [10], [18]–[20], [25], [28]–[33], [35], [36], [39], [40], [44]–[47], review methods [27] and legislation [42], [43]. These groups were reconstructed from the cited evidence. The original search record did not preserve study-level decisions.

The review identified 22 primary studies and 25 supporting references. L4 was rated Critical, L1 Significant and L3 Moderate. Evidence was insufficient to rate L2, L5 and L6. The metric illusion (L4) is an evaluation risk across architectures. Near-chance recall after doubling LSTM width leaves the cause unresolved.

## Known limitation

Database export counts were not retained. The manuscript therefore reports a PRISMA-informed
workflow and a final corpus count rather than a reconstructed flow diagram with invented
intermediate numbers. Screening and coding were single-authored; no inter-rater reliability
statistic is available.

## Numbered references from the revised manuscript

[1] S. Hochreiter and J. Schmidhuber, "Long short-term memory," Neural Computation, vol. 9, no. 8, pp. 1735–1780, 1997.

[2] Y. Bengio, P. Simard, and P. Frasconi, "Learning long-term dependencies with gradient descent is difficult," IEEE Transactions on Neural Networks, vol. 5, no. 2, pp. 157–166, 1994.

[3] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin, "Attention is all you need," in Advances in Neural Information Processing Systems, vol. 30, 2017.

[4] B. Peng et al., "RWKV: Reinventing RNNs for the Transformer era," in Findings of the Association for Computational Linguistics: EMNLP 2023, pp. 14048–14077, 2023.

[5] T. Dao, D. Y. Fu, S. Ermon, A. Rudra, and C. Ré, "FlashAttention: Fast and memory-efficient exact attention with IO-awareness," in Advances in Neural Information Processing Systems, vol. 35, pp. 16344–16359, 2022.

[6] A. Graves, G. Wayne, and I. Danihelka, "Neural Turing machines," arXiv preprint arXiv:1410.5401, 2014.

[7] M. Arjovsky, A. Shah, and Y. Bengio, "Unitary evolution recurrent neural networks," in Proc. 33rd International Conference on Machine Learning (ICML), vol. 48, pp. 1120–1128, 2016.

[8] Q. V. Le, N. Jaitly, and G. E. Hinton, "A simple way to initialize recurrent networks of rectified linear units," arXiv preprint arXiv:1504.00941, 2015.

[9] M. Beck, K. Pöppel, M. Spanring, A. Auer, O. Prudnikova, M. Kopp, G. Klambauer, J. Brandstetter, and S. Hochreiter, "xLSTM: Extended long short-term memory," in Advances in Neural Information Processing Systems, vol. 37, 2024.

[10] K. Cho, B. van Merriënboer, C. Gulcehre, D. Bahdanau, F. Bougares, H. Schwenk, and Y. Bengio, "Learning phrase representations using RNN encoder–decoder for statistical machine translation," in Proc. EMNLP, pp. 1724–1734, 2014.

[11] S. Bai, J. Z. Kolter, and V. Koltun, "An empirical evaluation of generic convolutional and recurrent networks for sequence modeling," arXiv preprint arXiv:1803.01271, 2018.

[12] A. Gu, K. Goel, and C. Ré, "Efficiently modeling long sequences with structured state spaces," in Proc. ICLR, 2022. Updated version, arXiv:2111.00396v3, 5 August 2022, https://arxiv.org/abs/2111.00396v3.

[13] F. A. Gers, J. Schmidhuber, and F. Cummins, "Learning to forget: Continual prediction with LSTM," Neural Computation, vol. 12, no. 10, pp. 2451–2471, 2000.

[14] K. Greff, R. K. Srivastava, J. Koutník, B. R. Steunebrink, and J. Schmidhuber, "LSTM: A search space odyssey," IEEE Transactions on Neural Networks and Learning Systems, vol. 28, no. 10, pp. 2222–2232, 2017. doi: 10.1109/TNNLS.2016.2582924

[15] R. Jozefowicz, W. Zaremba, and I. Sutskever, "An empirical exploration of recurrent network architectures," in Proc. ICML, vol. 37, pp. 2342–2350, 2015.

[16] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, "BERT: Pre-training of deep bidirectional Transformers for language understanding," in Proc. NAACL, pp. 4171–4186, 2019.

[17] M. E. Peters, M. Neumann, M. Iyyer, M. Gardner, C. Clark, K. Lee, and L. Zettlemoyer, "Deep contextualized word representations," in Proc. NAACL, pp. 2227–2237, 2018.

[18] T. B. Brown et al., "Language models are few-shot learners," in Advances in Neural Information Processing Systems, vol. 33, 2020.

[19] S. M. Al-Selwi, M. F. Hassan, S. J. Abdulkadir, A. Muneer, E. H. Sumiea, A. Alqushaibi, and M. G. Ragab, "RNN-LSTM: From applications to modeling techniques and beyond — systematic review," Journal of King Saud University — Computer and Information Sciences, vol. 36, no. 5, p. 102068, 2024. doi: 10.1016/j.jksuci.2024.102068

[20] Y. Tay, M. Dehghani, S. Abnar, Y. Shen, D. Bahri, P. Pham, J. Rao, L. Yang, S. Ruder, and D. Metzler, "Long range arena: A benchmark for efficient Transformers," in Proc. ICLR, 2021.

[21] N. Reimers and I. Gurevych, "Reporting score distributions makes a difference: Performance study of LSTM-networks for sequence tagging," in Proc. EMNLP, pp. 338–348, 2017. doi: 10.18653/v1/D17-1035

[22] S. Jain and B. C. Wallace, "Attention is not explanation," in Proc. NAACL, pp. 3543–3556, 2019.

[23] E. Wallace, S. Feng, N. Kandpal, M. Gardner, and S. Singh, "Universal adversarial triggers for attacking and analyzing NLP," in Proc. EMNLP-IJCNLP, pp. 2153–2162, 2019. doi: 10.18653/v1/D19-1221

[24] A. Graves et al., "Hybrid computing using a neural network with dynamic external memory," Nature, vol. 538, no. 7626, pp. 471–476, 2016.

[25] R. Pascanu, T. Mikolov, and Y. Bengio, "On the difficulty of training recurrent neural networks," in Proc. ICML, vol. 28, pp. 1310–1318, 2013.

[26] W. Yin, K. Kann, M. Yu, and H. Schütze, "Comparative study of CNN and RNN for natural language processing," arXiv preprint arXiv:1702.01923, 2017.

[27] M. J. Page et al., "The PRISMA 2020 statement: An updated guideline for reporting systematic reviews," BMJ, vol. 372, p. n71, 2021.

[28] A. Gu and T. Dao, "Mamba: Linear-time sequence modeling with selective state spaces," arXiv preprint arXiv:2312.00752, 2023.

[29] H. I. Fawaz, G. Forestier, J. Weber, L. Idoumghar, and P. Muller, "Adversarial attacks on deep neural networks for time series classification," in Proc. IJCNN, pp. 1–8, 2019. doi: 10.1109/IJCNN.2019.8851936

[30] J. Goh, S. Adepu, M. Tan, and Z. S. Lee, "Anomaly detection in cyber physical systems using recurrent neural networks," in Proc. IEEE HASE, pp. 140–145, 2017. doi: 10.1109/HASE.2017.36

[31] T. Chen, B. Xu, C. Zhang, and C. Guestrin, "Training deep nets with sublinear memory cost," arXiv preprint arXiv:1604.06174, 2016.

[32] D. Bahdanau, K. Cho, and Y. Bengio, "Neural machine translation by jointly learning to align and translate," in Proc. ICLR, 2015.

[33] D. Justus, J. Brennan, S. Bonner, and A. S. McGough, "Predicting the computational cost of deep learning models," in Proc. IEEE International Conference on Big Data, pp. 3873–3882, 2018.

[34] B. Zoph and Q. V. Le, "Neural architecture search with reinforcement learning," in Proc. ICLR, 2017.

[35] R. Geirhos, J.-H. Jacobsen, C. Michaelis, R. Zemel, W. Brendel, M. Bethge, and F. A. Wichmann, "Shortcut learning in deep neural networks," Nature Machine Intelligence, vol. 2, no. 11, pp. 665–673, 2020.

[36] S. Gururangan, S. Swayamdipta, O. Levy, R. Schwartz, S. R. Bowman, and N. A. Smith, "Annotation artifacts in natural language inference data," in Proc. NAACL-HLT, vol. 2, pp. 107–112, 2018.

[37] W. Zaremba, I. Sutskever, and O. Vinyals, "Recurrent neural network regularization," arXiv preprint arXiv:1409.2329, 2014.

[38] J. L. Ba, J. R. Kiros, and G. E. Hinton, "Layer normalization," arXiv preprint arXiv:1607.06450, 2016.

[39] K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," in Proc. CVPR, pp. 770–778, 2016.

[40] R. Xiong, Y. Yang, D. He, K. Zheng, S. Zheng, C. Xing, H. Zhang, Y. Lan, L. Wang, and T. Liu, "On layer normalization in the transformer architecture," in Proc. ICML, vol. 119, pp. 10524–10533, 2020.

[41] H. Strobelt, S. Gehrmann, H. Pfister, and A. M. Rush, "LSTMVis: A tool for visual analysis of hidden state dynamics in recurrent neural networks," IEEE Transactions on Visualization and Computer Graphics, vol. 24, no. 1, pp. 667–676, 2018.

[42] European Parliament and Council, "Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)," Official Journal of the European Union, 2024.

[43] European Parliament and Council, "Regulation (EU) 2016/679 on the protection of natural persons with regard to the processing of personal data (General Data Protection Regulation)," Official Journal of the European Union, 2016.

[44] T. Dao and A. Gu, "Transformers are SSMs: Generalized models and efficient algorithms through structured state space duality," in Proc. ICML, 2024.

[45] B. Peng et al., "RWKV-7 'Goose' with expressive dynamic state evolution," arXiv preprint arXiv:2503.14456, 2025.

[46] W. Merrill, J. Petty, and A. Sabharwal, "The illusion of state in state-space models," in Proc. ICML, 2024.

[47] T. Dao, "FlashAttention-2: Faster attention with better parallelism and work partitioning," in Proc. ICLR, 2024.
