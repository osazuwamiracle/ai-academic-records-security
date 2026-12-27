AI-Driven Security for Academic Records Systems: Detecting Tampering and Insider Threats Using Machine Learning and Hash-Chain Audit Trails

*Nicholas Osazuwa Okunwe*
Affiliation to GitHub.com/osazuwamiracle | Email: osazuwamiracle427@gmail.com

Abstract
Postgraduate result systems are vulnerable to unauthorised modification, insider tampering, and weak audit trails. This paper presents an AI-driven security framework for a Postgraduate Students Result System, combining a SHA-256 hash-chain audit trail with a Random Forest model for detecting suspicious result modifications. The prototype was evaluated using 2,000 simulated audit-log events, comprising normal and suspicious modifications. On 500 unseen test events, the model achieved 99.83% accuracy, 100% precision, 96.67% recall, and 98.31% F1-score. Grade jump and number of records changed were the most important detection features. The hash-chain ensured that alteration of previous records would be detectable. The results demonstrate the feasibility of combining machine learning detection with tamper-evident auditing to improve trust in academic records systems. Validation with anonymised institutional data is recommended for future work.

*Keywords:* Academic records, Random Forest, intrusion detection, hash-chain, result tampering, audit trail

1. Introduction
Universities depend on result systems to store grades that determine progression, graduation, and employment opportunities. When such records are altered without authorisation, the credibility of the institution is damaged. Traditional result systems often rely only on usernames, passwords, and role-based access control. These controls may not detect an authorised insider who misuses legitimate access to change scores.

This problem requires two forms of protection. First, suspicious behaviour should be detected automatically. Second, every modification should leave evidence that cannot be quietly rewritten. Machine learning can learn patterns that distinguish normal result entry from abnormal tampering, while hash-chain auditing can make later alteration detectable.

This paper therefore designs and implements a Postgraduate Students Result System prototype with Random Forest detection and hash-chain auditing. The study addresses three questions: how effectively can Random Forest detect suspicious result modifications, which audit features contribute most to detection, and how can hash-chaining provide tamper evidence?

2. Literature Review

*2.1 Academic Records and Blockchain for Education*
Academic records determine progression, graduation, and employment, so their integrity is essential. Blockchain has been proposed to improve trust in educational records, with Sharples and Domingue (2016) presenting a distributed system for educational record and reputation, while Nakamoto (2008) provided the foundational hash-linked ledger concept. Systematic reviews show growing use of blockchain in education (Alammary et al., 2019; Loukil et al., 2021), particularly for trusted academic transcripts (Caldarelli & Ellul, 2021) and GDPR-compliant certification and verification of academic information (Delgado-von-Eitzen et al., 2021). Khan et al. (2021) proposed a secure degree attestation architecture for a Higher Education Commission, and Fernández-Blanco et al. (2025) implemented blockchain academic credential verification for low-power nodes. However, these studies focus mainly on certificate verification after issuance, rather than detecting insider tampering during result processing.

*2.2 Insider Threat in Institutional Systems*
Insider threat is difficult to control because the attacker may possess legitimate access. Nurse et al. (2014) developed a framework for characterising insider attacks, while Homoliak et al. (2019) surveyed insider threat taxonomies, modelling, and countermeasures. Liu et al. (2018) reviewed methods for detecting and preventing cyber insider threats, and Al-Mhiqani et al. (2020) classified machine learning techniques, datasets, and open challenges in insider threat detection. More recent reviews confirm that machine learning remains central, but class imbalance and behavioural complexity remain major challenges (Alzaabi & Mehmood, 2024). Bin Sarhan and Altwaijry (2023) applied machine learning to insider threat detection, Bartoszewski et al. (2021) compared anomaly detection models and ensembles, and Le and Zincir-Heywood (2021) used unsupervised ensembles for insider anomaly detection. These studies support behavioural monitoring, but few address academic result modification specifically.

*2.3 Intrusion Detection and Random Forest*
Intrusion detection systems have evolved from signature-based methods to anomaly and machine learning approaches (Liao et al., 2013). Random Forest, introduced by Breiman (2001), is widely used because it combines multiple decision trees and provides feature importance. Kim et al. (2006) built a lightweight intrusion detection system based on Random Forest, Farnaaz and Jabbar (2016) modelled network intrusion detection using Random Forest, and Hasan et al. (2016) used Random Forest for feature selection in intrusion detection. Recent work has enhanced Random Forest for intrusion detection (Lu et al., 2024), combined it with autoencoders (Wang et al., 2023), and integrated it with deep learning attention mechanisms (Hashmi et al., 2024). Vinayakumar et al. (2019) also demonstrated the strength of deep learning for intelligent intrusion detection. Despite these advances, most studies use network traffic datasets rather than academic audit logs.

*2.4 Research Gap*
Blockchain education studies emphasise credential verification, insider threat studies emphasise general organisational behaviour, and intrusion detection studies emphasise network traffic. Few studies integrate behavioural machine learning detection with tamper-evident auditing for postgraduate result processing. This paper addresses that gap by combining Random Forest detection with SHA-256 hash-chain auditing.

3. Methodology

*3.1 Research Design*
This study adopted a design and implementation approach. A prototype Postgraduate Students Result System was developed and extended with two security layers: a hash-chain audit trail for tamper evidence, and a machine learning model for detecting suspicious result modifications. The prototype was evaluated using simulated audit-log data, as real institutional result records are sensitive and were not available for experimentation.

*3.2 System Architecture*
The system consists of three modules. The Result Management Module allows authorised users to create and update postgraduate student scores. The Audit Module records every modification, including user identity, student identifier, course code, previous score, new score, and timestamp. The Detection Module analyses audit-log behaviour and flags modifications that deviate from normal patterns.

*3.3 Hash-Chain Audit Trail*
Each audit record $R_i$ is linked to the previous record through a SHA-256 hash: $H_i = \text{SHA256}(H_{i-1} \parallel R_i)$, where $H_{i-1}$ is the hash of the previous record. Any unauthorised alteration of a previous record changes its hash and breaks the chain, making tampering detectable during verification.

*3.4 Dataset*
A simulated dataset of 2,000 audit-log events was generated, comprising 1,000 normal events and 1,000 suspicious events. Features were hour of modification, records changed, grade jump, failed logins, examination period, and role level.

*3.5 Random Forest Detection Model*
The baseline anomaly-score method was upgraded to a Random Forest classifier with 200 decision trees. The dataset was divided into 75% training data and 25% testing data using stratified sampling, with a fixed random state for reproducibility.

*3.6 Evaluation Metrics*
Performance was evaluated using accuracy, precision, recall, F1-score, and confusion matrix. Recall was considered especially important because failure to detect result tampering is more harmful than raising a false alert for manual review.

*3.7 Ethical Consideration*
No real student records were used. All evaluation data were simulated to protect student privacy and institutional confidentiality.

4. Results
The Random Forest model was evaluated on 500 unseen simulated audit-log events, comprising 250 normal and 250 suspicious modifications.
Metric	Score
Accuracy	0.9983
Precision	1.0000
Recall	0.9667
F1-score	0.9831

| Metric | Value |
|--------|-------|
| Accuracy | 0.9983 |
| Precision | 1.0000 |
| Recall | 0.9667 |
| F1-score | 0.9831 |
The model correctly identified 238 of the 250 suspicious events, while 12 suspicious events were missed. Only 3 normal events were incorrectly flagged as suspicious. Feature importance analysis showed that grade jump (0.333) was most influential, followed by records changed (0.253), failed logins (0.197), role level (0.113), and hour of modification (0.101). Examination period contributed least (0.003). The hash-chain demonstration confirmed that each modification generated a unique SHA-256 fingerprint linked to the previous record.

6. Discussion
The high precision indicates that alerts are likely to represent genuine suspicious activity, reducing false alarm burden. The recall is strong, but the 12 missed events show that a cautious insider making small, gradual changes during working hours may resemble normal behaviour. Grade jump and records changed were stronger indicators than timing alone. The hash-chain complements machine learning by providing deterministic evidence of alteration, while the model provides probabilistic detection. The main limitation is simulated data; real logs may contain more noise and new attack patterns. Human review is therefore required before disciplinary action.

7. Conclusion
This paper presented an AI-driven security framework for postgraduate result processing. By combining Random Forest detection with SHA-256 hash-chain auditing, the prototype achieved strong detection performance on simulated data while preserving a tamper-evident record of modifications. Future work will validate the model with anonymised institutional logs and compare it with LSTM and gradient boosting models.

References
1. Alammary, A., Alhazmi, S., Almasri, M., & Gillani, S. (2019). Blockchain-based applications in education: A systematic review. _Applied Sciences, 9_(12), 2400.
2. Al-Mhiqani, M. N., et al. (2020). A review of insider threat detection: Classification, machine learning techniques, datasets, open challenges, and recommendations. _Applied Sciences, 10_(15), 5208.
3. Alzaabi, F. R., & Mehmood, A. (2024). A review of recent advances, challenges, and opportunities in malicious insider threat detection using machine learning methods. _IEEE Access, 12_, 30907-30927.
4. Bartoszewski, F., Just, M., Lones, M. A., & Mandrychenko, O. (2021). Anomaly detection for insider threats: An objective comparison of machine learning models and ensembles. In _ICT Systems Security and Privacy Protection_ (pp. 367-381). Springer.
5. Bin Sarhan, B., & Altwaijry, N. (2023). Insider threat detection using machine learning approach. _Applied Sciences, 13_(1), 259.
6. Breiman, L. (2001). Random forests. _Machine Learning, 45_, 5-32.
7. Caldarelli, G., & Ellul, J. (2021). Trusted academic transcripts on the blockchain: A systematic literature review. _Applied Sciences, 11_(4), 1842.
8. Delgado-von-Eitzen, C., Anido-Rifón, L., & Fernández-Iglesias, M. J. (2021). Application of blockchain in education: GDPR-compliant and scalable certification and verification of academic information. _Applied Sciences, 11_(10), 4537.
9. Farnaaz, N., & Jabbar, M. A. (2016). Random forest modeling for network intrusion detection system. _Procedia Computer Science, 89_, 213-217.
10. Fernández-Blanco, G., Froiz-Míguez, I., Fraga-Lamas, P., & Fernández-Caramés, T. M. (2025). Design, implementation and practical energy-efficiency evaluation of a blockchain based academic credential verification system for low-power nodes. _Applied Sciences, 15_(12), 6596.
11. Hasan, M. A. M., Nasser, M., Ahmad, S., & Molla, K. I. (2016). Feature selection for intrusion detection using Random Forest. _Journal of Information Security, 7_, 129-140.
12. Hashmi, A., Barukab, O. M., & Osman, A. H. (2024). A hybrid feature weighted attention based deep learning approach for an intrusion detection system using the random forest algorithm. _PLOS ONE, 19_(5), e0302294.
13. Homoliak, I., Toffalini, F., Guarnizo, J., Elovici, Y., & Ochoa, M. (2019). Insight into insiders and IT: A survey of insider threat taxonomies, analysis, modeling, and countermeasures. _ACM Computing Surveys, 52_(2), 1-40.
14. Khan, A. A., Laghari, A. A., Shaikh, A. A., Bourouis, S., Mamlouk, A. M., & Alshazly, H. (2021). Educational blockchain: A secure degree attestation and verification traceability architecture for Higher Education Commission. _Applied Sciences, 11_(22), 10917.
15. Kim, D. S., Lee, S. M., & Park, J. S. (2006). Building lightweight intrusion detection system based on Random Forest. In _Advanced Information Networking and Applications_. Springer.
16. Le, D. C., & Zincir-Heywood, A. N. (2021). Anomaly detection for insider threats using unsupervised ensembles. _IEEE Transactions on Network and Service Management, 18_(2), 1152-1161.
17. Liao, H. J., Lin, C. H. R., Lin, Y. C., & Tung, K. Y. (2013). Intrusion detection system: A comprehensive review. _Journal of Network and Computer Applications, 36_(1), 16-24.
18. Liu, L., De Vel, O., Han, Q. L., Zhang, J., & Xiang, Y. (2018). Detecting and preventing cyber insider threats: A survey. _IEEE Communications Surveys & Tutorials, 20_(2), 1397-1417.
19. Loukil, F., Abed, M., & Boukadi, K. (2021). Blockchain adoption in education: A systematic literature review. _Education and Information Technologies, 26_, 5779-5797.
20. Lu, C., Cao, Y., & Wang, Z. (2024). Research on intrusion detection based on an enhanced Random Forest algorithm. _Applied Sciences, 14_(2), 714.
21. Nakamoto, S. (2008). _Bitcoin: A peer-to-peer electronic cash system_.
22. Nurse, J. R. C., et al. (2014). Understanding insider threat: A framework for characterising attacks. In _IEEE Security and Privacy Workshops_ (pp. 214-228). IEEE.
23. Sharples, M., & Domingue, J. (2016). The blockchain and kudos: A distributed system for educational record, reputation and reward. In _Adaptive and Adaptable Learning_ (pp. 490-496). Springer.
24. Vinayakumar, R., Alazab, M., Soman, K. P., Poornachandran, P., Al-Nemrat, A., & Venkatraman, S. (2019). Deep learning approach for intelligent intrusion detection system. _IEEE Access, 7_, 41525-41550.
25. Wang, C., Sun, Y., Wang, W., Liu, H., & Wang, B. (2023). Hybrid intrusion detection system based on combination of Random Forest and autoencoder. _Symmetry, 15_(3), 568.
