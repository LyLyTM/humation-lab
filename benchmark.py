"""In các bảng kiểm toán cho abstract arXiv:2612.45891."""
from fractions import Fraction

from humation_lab import (
    REDUCTIONS,
    concentrated_toy,
    exact_integer_counts,
    implied_treatment_remaining,
    min_integer_counts,
    poisson_cv_ratio,
    poisson_sd_ratio,
    remaining,
    remaining_ratio,
    rounding_remaining_interval,
    severity_toy,
    sign_test_tail,
)


def pct(fr: Fraction) -> str:
    return f"{float(fr) * 100:.2f}%"


print("== 1. Hai headline ==")
for red in REDUCTIONS:
    print(f"giảm {pct(red)} -> còn {pct(remaining(red))}")
print(f"tỉ lệ còn lại nghiên cứu2/nghiên cứu1 = {remaining_ratio()} "
      f"~ {float(remaining_ratio()):.4f}x; chênh mức giảm 18 điểm")
for p in (79, 61):
    lo, hi = rounding_remaining_interval(p)
    print(f"  {p}% làm tròn: phần còn lại thuộc ({pct(lo)}; {pct(hi)}]")

print("\n== 2. Số nguyên ẩn sau phần trăm ==")
for red, p in zip(REDUCTIONS, (79, 61)):
    b, t = min_integer_counts(p)
    print(f"{p}%: cặp nguyên nhỏ nhất làm tròn khớp {b} -> {t} "
          f"(giảm {pct(Fraction(b - t, b))}); đúng tuyệt đối cần "
          f"{exact_integer_counts(red)}")

print("\n== 3. Ghép cặp n=20 (hoặc 10+10): kiểm định dấu ==")
for n in (20, 10):
    for k in (n, n - 2, (3 * n) // 4):
        print(f"n={n}, {k}/{n} người cải thiện: p một phía "
              f"= {float(sign_test_tail(n, k)):.6f}")

print("\n== 4. 'Ít biến thiên hơn' dưới đồ chơi Poisson ==")
for red in REDUCTIONS:
    r = remaining(red)
    print(f"còn {pct(r)}: SD tự co còn {poisson_sd_ratio(r):.4f}x "
          f"nhưng CV tương đối tăng {poisson_cv_ratio(r):.4f}x")

print("\n== 5. Hiệu ứng học việc/thứ tự (đồ chơi nhân tính) ==")
for learn in (Fraction(4, 5), Fraction(3, 5), Fraction(1, 2),
              Fraction(39, 100)):
    row = [implied_treatment_remaining(remaining(r), learn)
           for r in REDUCTIONS]
    print(f"học việc còn {pct(learn)}: hệ thống hàm ý còn "
          f"{pct(row[0])} / {pct(row[1])}")

print("\n== 6. Đồ chơi phân bố và mức độ ==")
b, t = concentrated_toy()
print(f"tập trung: tổng {b} -> {t} (giảm 79%) với 19/20 người không đổi")
bw, tw = severity_toy()
print(f"mức độ: đếm 100 -> 21 nhưng trọng số {bw} -> {tw} (tệ hơn)")
