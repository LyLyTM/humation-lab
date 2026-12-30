# humation-lab

Kiểm toán định lượng abstract arXiv:2612.45891 — *Standardizing human
execution for laboratory automation with agentic AI and extended
reality* (Yuxin Shen, Siqi Zhu, Shizhang Wan, Lei Liu, Wei Liang,
Jiqing Zheng, Jianzhu Ma, nộp 29/12/2026). Chỉ đọc abstract chính
thức, không chạy hệ thống gốc; số hữu tỉ chính xác bằng `Fraction`,
thư viện chuẩn thuần.

## Khẳng định gốc trong abstract

Humation kết hợp AI tác tử và thực tế mở rộng (XR) để chuẩn hóa thao
tác người trong phòng thí nghiệm: đồ thị quy trình dùng chung + bộ nhớ
thực thi, **ba agent chuyên biệt** diễn giải hành động người vận hành
và trạng thái thí nghiệm, đánh giá rủi ro so với yêu cầu quy trình, và
quyết định có can thiệp hay không, khi nào, thế nào. Đánh giá mức
agent cho thấy cải thiện hơn baseline ở độ chính xác nhận diện bước,
precision dự đoán rủi ro và chất lượng can thiệp do chuyên gia chấm.
Trong **hai nghiên cứu wet-lab ghép cặp với 20 người tham gia**,
Humation giảm **số sai lệch quy trình 79% và 61%** so với hướng dẫn
thường, với ít biến thiên giữa người vận hành hơn; người tham gia đạt
kết quả thí nghiệm tốt hơn và tự tin hơn. Abstract không in số sai
lệch tuyệt đối, phân bố theo người, độ phân tán/CI, tên quy trình,
kinh nghiệm người tham gia, thứ tự điều kiện có cân bằng hay không,
số lần can thiệp/cảnh báo sai, thời gian thực thi, hay bất kỳ con số
nào cho ba metric mức agent, kết quả thí nghiệm và độ tự tin.

## Phát hiện

- **Chỉ hai con số định lượng cho toàn bộ hệ thống:** −79% và −61%
  nghĩa là còn 21% và 39% sai lệch; nghiên cứu hai còn lại gấp
  13/7 ≈ 1,857 lần nghiên cứu một, chênh nhau 18 điểm phần trăm mà
  abstract không giải thích (quy trình khác? người khác? nền khác?).
  Tính làm tròn nguyên phần trăm, phần còn lại thuộc (20,5%; 21,5%]
  và (38,5%; 39,5%], tỉ lệ còn lại giữa hai nghiên cứu nằm trong
  khoảng 1,79–1,93 lần.
- **Phần trăm không mẫu số:** cặp số nguyên nhỏ nhất mà mức giảm làm
  tròn thành 79% là 14 → 3 sai lệch (78,57%); với 61% là 18 → 7
  (61,11%). Headline tương thích với tổng số sai lệch rất nhỏ, và
  cũng tương thích với hàng trăm — abstract không cho biết ở đâu.
  Nếu nền trung bình là 1 sai lệch/người thì phần còn lại là
  0,21/0,39 sai lệch/người; nếu nền là 10 thì còn 2,1/3,9 — ý nghĩa
  vận hành khác hẳn nhau.
- **"20 người" mơ hồ chia:** hai nghiên cứu ghép cặp với 20 người có
  thể là 20 tổng (10+10) hoặc 20 mỗi nghiên cứu. Kiểm định dấu đồ
  chơi: 15/20 người cải thiện cho p một phía ≈ 0,0207, nhưng 8/10
  chỉ cho p ≈ 0,0547 và 7/10 cho p ≈ 0,1719. Không có phân bố theo
  người nên không biết bao nhiêu người thật sự cải thiện, bao nhiêu
  người tệ đi.
- **Tổng giảm có thể tập trung vào một người:** đồ chơi tổng
  100 → 21 sai lệch (đúng −79%) trong đó một người giảm 80 → 1 còn
  19/20 người không đổi chút nào. Mean/tổng không nói tính đồng đều,
  và khẳng định "ít biến thiên hơn" không kèm SD/IQR/CV nào.
- **"Ít biến thiên" có thể là hệ quả cơ học của mean giảm:** dưới đồ
  chơi Poisson (var = mean), mean còn 21% thì SD tự co còn 0,458 lần
  (−54,2%) kể cả khi không ai đồng đều hơn tương đối — trong khi hệ
  số biến thiên tương đối CV lại *tăng* 2,182 lần. Với còn 39%: SD
  còn 0,624 lần, CV tăng 1,601 lần. Abstract không nói biến thiên
  tuyệt đối hay tương đối.
- **Đếm sai lệch không phải mức độ nghiêm trọng:** đồ chơi 100 sai
  lệch nhẹ trọng số 1 giảm còn 21 sai lệch nghiêm trọng trọng số 10
  là đếm giảm 79% nhưng thiệt hại có trọng số tăng 100 → 210. Sai
  lệch còn lại thuộc loại nào, có sai lệch nghiêm trọng nào bị bỏ
  sót hay không — abstract không in.
- **Hiệu ứng thứ tự/học việc không tách được:** thiết kế ghép cặp mà
  abstract không nói thứ tự điều kiện có được cân bằng
  (counterbalance) hay không. Đồ chơi nhân tính: nếu lần làm thứ hai
  tự giảm một nửa nhờ quen tay (còn 50%), phần của hệ thống chỉ còn
  42%/78% thay vì 21%/39%; nếu học việc tự còn 39% thì nghiên cứu
  hai được giải thích toàn bộ mà hệ thống không cần tác dụng gì.
- **Ba agent, ba metric, không con số:** độ chính xác nhận diện bước,
  precision dự đoán rủi ro, chất lượng can thiệp — 0/3 có giá trị,
  baseline là gì cũng không tên. Không ablation nên đóng góp từng
  agent trong ba agent không biết; precision không recall nên hệ
  thống cảnh báo ít mà đúng vẫn "precision cao" trong khi bỏ sót rủi
  ro. Số lần can thiệp, cảnh báo sai và thời gian thực thi không báo:
  giảm sai lệch bằng cách can thiệp liên tục và làm chậm quy trình
  vẫn khớp mọi con số đã in.
- **Kết quả và độ tự tin định tính:** "kết quả thí nghiệm tốt hơn",
  "tự tin hơn" không thang đo, không hiệu ứng, không kiểm tra hiệu
  chuẩn tự tin — tự tin tăng trong khi năng lực không đổi vẫn khớp
  abstract, và đó là rủi ro an toàn phòng thí nghiệm chứ không phải
  lợi ích tự thân.

## Chạy

```bash
python3 -m unittest -v   # 10 test
python3 benchmark.py     # 6 bảng kiểm toán
```

## English summary

Quantitative audit of the arXiv:2612.45891 abstract (Humation:
agentic AI + XR supervision of human lab execution). The abstract's
only numbers are 79% and 61% procedural-deviation reductions across
two paired wet-lab studies with 20 participants: 21% vs 39% remaining
(a 13/7 ratio), compatible with integer totals as small as 14→3 and
18→7, with improvement concentrated in one operator, with mechanically
shrinking Poisson SD while relative CV rises 2.18x/1.60x, and with
order/learning effects explaining part or all of the second study.
Three agents and three agent-level metrics carry no numbers at all.
Exact `Fraction` arithmetic, standard library only, 10 tests.
