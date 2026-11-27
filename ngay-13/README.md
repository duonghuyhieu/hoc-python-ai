# Ngày 13 · MINI: báo cáo doanh thu tiệm bánh ngọt bằng Python thuần

> Python AI 80 ngày · 1. Python cho người đã biết code · video 1 phút 49 giây

## Bạn học gì

MINI: báo cáo doanh thu tiệm bánh ngọt bằng Python thuần

## Đáp án câu đố Ngày 12

```python
from collections import Counter
dem = Counter("lalala")
print(dem["l"], dem["x"])
```

In ra: `3 0`

## Bài học

_Đi theo đúng thứ tự video. Lời giảng là lời đọc trong video; code và kết quả là bản máy đã chạy thật._

### NGÀY 13 · MINI: BÁO CÁO DOANH THU — Đắt nhất = nhiều tiền nhất?

Ba và không — chữ x vắng mặt, Counter đếm là không.

File `buoc_1.py` — chạy: `python buoc_1.py`

```python
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
print(max(don, key=lambda d: d[1]))
```

Kết quả (máy đã chạy thật):

```text
('mochi', 45, 2)
```

Bốn đơn tiệm bánh hôm nay, món đắt nhất là mochi, bốn mươi lăm nghìn. Nhưng flan chỉ mười lăm nghìn mà bán tới mười cái — cuối ngày món nào mang về nhiều tiền hơn?

### Ý chính — BA DÒNG BÁO CÁO — Ba dòng cuối ngày

Muốn chắc, cuối ngày chủ tiệm cần ba dòng: món nhiều tiền nhất, xếp hạng, tổng. Chủ tiệm liếc sổ là thấy, còn Python phải gộp hai đơn flan trước đã. Gộp dùng từ điển mặc định defaultdict, đơn trùng món dồn vào một ô. Xếp hạng nhờ sorted, f-string in thẳng cột, còn tổng dùng sum.

- **defaultdict** — gộp tiền theo món
- **sorted + key** — xếp hạng theo tiền
- **f-string** — in thẳng cột
- **sum** — cộng dòng tổng

Ghi nhớ nhanh: gộp theo món · xếp theo tiền · in thẳng cột

### BƯỚC 1 · GỘP — Gộp tiền theo món

Vậy gộp trước: từ điển mặc định số nguyên, món mới tự bắt đầu từ không. Vòng lặp tách mỗi đơn thành ba tên: món, giá, số lượng. Rồi cộng dồn giá nhân số lượng vào ô của món đó. Flan có hai đơn, bốn và sáu cái — ô flan được bao nhiêu?

File `buoc_2.py` — chạy: `python buoc_2.py`

```python
from collections import defaultdict
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
doanh_thu = defaultdict(int)
for mon, gia, sl in don:
    doanh_thu[mon] += gia * sl
print(doanh_thu["flan"])
```

**Đoán trước khi chạy — Ô flan được bao nhiêu?**

- A. `60`
- B. `90`
- C. `150`

Kết quả (máy đã chạy thật):

```text
150
```

Đáp án đúng: **C**.

Một trăm năm mươi, mochi chỉ chín mươi: món rẻ bán nhiều thắng món đắt.

### BƯỚC 2 · XẾP VÀ IN — Xếp hạng thẳng cột

Thế còn xếp hạng: đưa các cặp món và tiền vào hàm sorted. Thước đo là hàm nhỏ lambda như đầu bài, nhưng tiền đổi dấu nên món nhiều tiền lên trước. Còn f-string canh lề: tên dạt trái sáu ô, tiền dạt phải bốn ô.

File `buoc_3.py` — chạy: `python buoc_3.py`

```python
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
```

Kết quả (máy đã chạy thật):

```text
flan   150k
mochi   90k
pía     30k
```

Flan đứng đầu, pía cuối bảng, thẳng cột như hóa đơn.

### LỖI HAY GẶP — Chuỗi cộng với số

Còn dòng tổng: cộng hết giá trị, rồi nối thẳng vào chữ Tổng.

File `loi_1.py` — chạy: `python loi_1.py`

```python
from collections import defaultdict
don = [("flan", 15, 4), ("flan", 15, 6),
       ("pía", 30, 1), ("mochi", 45, 2)]
doanh_thu = defaultdict(int)
for mon, gia, sl in don:
    doanh_thu[mon] += gia * sl
tong = sum(doanh_thu.values())
print("Tổng: " + tong)
```

Lỗi máy báo (cố ý; rút gọn như trên video):

```text
TypeError: can only concatenate str (not
"int") to str (dòng 8)
```

Chính chỗ này vỡ: chuỗi cộng với số, Python ném lỗi kiểu TypeError. Sửa bằng f-string như bảng trên, hoặc tách bằng dấu phẩy cho Python tự đổi số thành chữ. Mẹo dân code: lỗi trong terminal thì đọc từ dưới lên — dòng cuối là tên lỗi, ngay trên là chỗ hỏng.

## Tóm lại

Tóm lại: gộp theo món, xếp theo tiền, cộng tổng — ba bước là xong. Giờ thì bạn biết vì sao mochi đắt nhất vẫn chỉ xếp thứ hai.

## Câu đố hôm nay

In ra thứ tự nào? Đoán trước, rồi chạy thử. Đáp án ở Ngày 14.

```python
gia = {"pía": 30, "mochi": 45,
       "flan": 15}
print(sorted(gia))
```

## Bài tập

Thêm cột phần trăm doanh thu từng món, làm tròn 1 chữ số bằng round(x, 1).
