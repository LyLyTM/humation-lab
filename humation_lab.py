"""Kiểm toán định lượng abstract arXiv:2612.45891 (Humation).

Chỉ dùng số trong abstract chính thức: 3 agent chuyên biệt, 2 nghiên
cứu wet-lab ghép cặp với 20 người tham gia, số sai lệch quy trình
giảm 79% và 61% so với hướng dẫn thường. Mọi tỉ lệ dùng Fraction
chính xác; các mô hình đồ chơi được ghi rõ là đồ chơi.
"""
from fractions import Fraction
from math import comb, sqrt

REDUCTIONS = (Fraction(79, 100), Fraction(61, 100))
PARTICIPANTS = 20
STUDIES = 2
AGENTS = 3


def remaining(reduction: Fraction) -> Fraction:
    return 1 - reduction


def remaining_ratio() -> Fraction:
    """Tỉ lệ phần sai lệch còn lại giữa hai nghiên cứu (61% so 79%)."""
    return remaining(REDUCTIONS[1]) / remaining(REDUCTIONS[0])


def rounding_remaining_interval(reduction_pct: int):
    """Khoảng phần còn lại nếu phần trăm nguyên là số đã làm tròn.

    Giảm p% làm tròn nghĩa là mức giảm thật thuộc [p-0,5; p+0,5)%,
    nên phần còn lại thuộc (100-p-0,5; 100-p+0,5]%.
    Trả về (cận dưới mở, cận trên đóng) theo tỉ lệ.
    """
    lo = Fraction(2 * (100 - reduction_pct) - 1, 200)
    hi = Fraction(2 * (100 - reduction_pct) + 1, 200)
    return lo, hi


def min_integer_counts(reduction_pct: int, limit: int = 10000):
    """(baseline, treatment) nguyên nhỏ nhất mà mức giảm làm tròn
    thành reduction_pct. Cho thấy headline tương thích với tổng số
    sai lệch rất nhỏ."""
    lo = Fraction(2 * reduction_pct - 1, 200)
    hi = Fraction(2 * reduction_pct + 1, 200)
    for baseline in range(1, limit + 1):
        for treatment in range(0, baseline + 1):
            red = Fraction(baseline - treatment, baseline)
            if lo <= red < hi:
                return baseline, treatment
    raise ValueError("không tìm thấy trong giới hạn")


def exact_integer_counts(reduction: Fraction):
    """Cặp nguyên nhỏ nhất đạt đúng mức giảm (không làm tròn)."""
    rem = remaining(reduction)
    return rem.denominator, rem.numerator


def sign_test_tail(n: int, k: int) -> Fraction:
    """P(X >= k) với X ~ Binomial(n, 1/2): xác suất một phía của
    kiểm định dấu khi k/n người cải thiện trong thiết kế ghép cặp."""
    return Fraction(sum(comb(n, i) for i in range(k, n + 1)), 2 ** n)


def poisson_sd_ratio(remaining_fraction: Fraction) -> float:
    """Đồ chơi Poisson: var = mean nên SD co theo căn phần còn lại
    một cách cơ học khi mean giảm, kể cả khi không ai đồng đều hơn."""
    return sqrt(float(remaining_fraction))


def poisson_cv_ratio(remaining_fraction: Fraction) -> float:
    """Đồ chơi Poisson: hệ số biến thiên tương đối CV = 1/sqrt(mean)
    lại tăng khi mean giảm."""
    return 1.0 / sqrt(float(remaining_fraction))


def implied_treatment_remaining(observed_remaining: Fraction,
                                learning_remaining: Fraction) -> Fraction:
    """Đồ chơi nhân tính cho hiệu ứng thứ tự/học việc trong thiết kế
    ghép cặp: còn_lại_quan_sát = còn_lại_học_việc * còn_lại_hệ_thống.
    Abstract không nói thứ tự có được cân bằng (counterbalance) hay
    không, nên phần của hệ thống không tách được."""
    return observed_remaining / learning_remaining


def concentrated_toy():
    """Đồ chơi: tổng giảm đúng 79% trong khi 19/20 người không đổi.

    Một người baseline 80 sai lệch giảm còn 1; 19 người còn lại mỗi
    người 20/19... dùng số nguyên: 19 người tổng baseline 20, giữ
    nguyên 20. Tổng 100 -> 21.
    """
    baseline_total = 80 + 20
    treatment_total = 1 + 20
    return baseline_total, treatment_total


def severity_toy():
    """Đồ chơi trọng số mức độ: đếm giảm 79% nhưng thiệt hại tăng.

    Baseline 100 sai lệch nhẹ trọng số 1; treatment còn 21 sai lệch
    nhưng toàn bộ là nghiêm trọng trọng số 10.
    """
    baseline_weighted = 100 * 1
    treatment_weighted = 21 * 10
    return baseline_weighted, treatment_weighted
