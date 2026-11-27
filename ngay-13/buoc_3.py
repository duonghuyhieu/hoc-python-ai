from collections import defaultdict
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
doanh_thu = defaultdict(int)
for mon, gia, sl in don:
    doanh_thu[mon] += gia * sl
xep = sorted(doanh_thu.items(),
             key=lambda x: -x[1])
for mon, tien in xep:
    print(f"{mon:<6}{tien:>4}k")
