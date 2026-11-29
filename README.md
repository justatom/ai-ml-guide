# AI และ Machine Learning ฉบับเข้าใจง่าย (พ.ศ. 2569)

ตำราออนไลน์ 16 บทสำหรับวิชา AI และ Machine Learning เรียบเรียงใหม่จากเอกสารสรุปเดิม
เทียบหัวข้อกับเอกสารประกอบวิชา MIT 6.390, Cornell CS 4780, Harvard CS 181, Columbia COMS 4771 และ Princeton COS 324
อัปเดตข้อมูลเครื่องมือและกฎหมาย AI ถึงเดือนพฤศจิกายน 2569 และออกแบบให้อ่านง่ายบนมือถือแบบเครื่องอ่าน e-book

- ปรับขนาดตัวอักษร ระยะบรรทัด ความกว้างบรรทัด แบบอักษร และธีมสี (สว่าง / ซีเปีย / กลางคืน / คอนทราสต์สูง) ได้
- ค้นหาทั้งเล่ม จำตำแหน่งที่อ่านค้างไว้ แตะเพื่อขยายภาพประกอบ
- ทุกบทมีเป้าหมายการเรียนรู้ ตัวอย่างคำนวณที่ตรวจด้วยโปรแกรมแล้ว สรุปท้ายบท แบบทดสอบ คำศัพท์ และแหล่งอ้างอิง
- ทบทวนก่อนสอบ: สรุปสั้น ตารางจำ จุดที่มักสับสน ทริคช่วยจำ เก็งข้อสอบปรนัย 240 ข้อพร้อมเฉลย ข้อสอบอัตนัย 32 ข้อ และข้อสอบจำลองแบบสุ่ม
- ภาพประกอบทุกภาพเป็นแผนภาพ SVG ที่วาดขึ้นใหม่

## สารบัญ

1. ภาพรวม AI และ Machine Learning
2. ข้อมูล สถิติ และคณิตศาสตร์ปูพื้น
3. Linear Regression และ Gradient Descent
4. การวัดผลและทดสอบโมเดล
5. Overfitting, Bias–Variance และ Regularization
6. ความน่าจะเป็นในการเรียนรู้: MLE, MAP และ Naive Bayes
7. Decision Tree
8. Ensemble: Random Forest และ Boosting
9. k-Nearest Neighbors และคำสาปของมิติ
10. Logistic Regression, SVM และ Kernel
11. Neural Network, Representation Learning และ Transformer
12. Unsupervised Learning: Clustering, PCA, Matrix Factorization และ Association Rule
13. Graphical Models และ Hidden Markov Model
14. MDP และ Reinforcement Learning
15. จริยธรรม ความเป็นธรรม และกฎหมาย AI
16. เครื่องมือและมินิโปรเจกต์: Weka, scikit-learn และบทเรียนจากการนำเสนอ

## วิธีเปิดอ่าน

เปิดไฟล์ [`website/index.html`](website/index.html) ในเบราว์เซอร์ได้ทันที หรือที่ GitHub Pages:
https://justatom.github.io/ai-ml-guide/

## แก้ไขเนื้อหา

เนื้อหาแต่ละบทอยู่ใน `website/src/chNN.html` ทบทวนก่อนสอบอยู่ใน `website/src/revNN.html`
รายการสิ่งที่ปรับปรุงอยู่ใน `website/src/chNN-changes.html` และหน้าตาเว็บอยู่ใน `website/src/shell.html`
แก้แล้วสร้างไฟล์ใหม่ด้วย

```bash
cd website/src
python build.py
```

## ข้อควรรู้

- transcript คาบเรียนเป็นการถอดเสียงอัตโนมัติ ตัวเลขบางชุดอาจเพี้ยน ควรตรวจกับชีทของอาจารย์
- ข้อมูลกฎหมายเพื่อการศึกษา ไม่ใช่คำแนะนำทางกฎหมาย

## สัญญาอนุญาตและการให้เครดิต

© 2569 (2026) [justatom](https://github.com/justatom)

เผยแพร่ภายใต้สัญญาอนุญาต [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.th) ดูข้อความเต็มใน [LICENSE](LICENSE)
นำไปใช้ ทำซ้ำ แจกจ่าย ดัดแปลง และใช้เพื่อการค้าได้ โดยต้องให้เครดิต "justatom" พร้อมลิงก์ https://github.com/justatom และระบุว่ามีการแก้ไขหรือไม่
แหล่งอ้างอิงของบุคคลที่สามท้ายแต่ละบทเป็นลิขสิทธิ์ของเจ้าของเดิม
