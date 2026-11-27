from collections import defaultdict
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
doanh_thu = defaultdict(int)
for mon, gia, sl in don:
    doanh_thu[mon] += gia * sl
print(doanh_thu["flan"])
