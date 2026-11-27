# Cố ý sai — chạy để xem lỗi như trong video.
from collections import defaultdict
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
doanh_thu = defaultdict(int)
for mon, gia, sl in don:
    doanh_thu[mon] += gia * sl
tong = sum(doanh_thu.values())
print("Tổng: " + tong)
