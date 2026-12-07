# Phân tích và thiết kế: phát hiện danh sách phát bị lặp vòng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `has_loop_v1(head)` | `head`: `Node` hoặc `None` (node đầu danh sách liên kết đơn) | `False` nếu duyệt tới `None`; `True` nếu có lặp vòng (`bool`) | - Bẫy 1 (cuối trỏ về đầu): `True`<br>- Bẫy 2 (node trỏ về chính nó): `True`<br>- Bẫy 3 (`None` hoặc 1 node `next=None`): `False`<br>- Bẫy 4 (bài trùng mã `value`, không lặp node): `False` |
| `has_loop_v2(head)` | `head`: `Node` hoặc `None` | Giống `has_loop_v1(head)` (`bool`) | Giống `has_loop_v1(head)` |
| `count_message(head)` | `head`: `Node` hoặc `None` | `"Danh sách phát có <k> bài."` (`str`) | - Bẫy 3 (`head` là `None`): `"Danh sách phát đang trống."`<br>- Bẫy 3 (1 node `next=None`): `"Danh sách phát có 1 bài."`<br>- Bẫy 4 (trùng mã bài): `"Danh sách phát có <k> bài."`<br>- Bẫy 5 (bị lặp vòng): `"Danh sách phát bị lặp vòng, không thể đếm."` |

## 2. Giải pháp 1: Lưu các node đã đi qua (`set`)

**Ý tưởng:** Duyệt từ `head`, dùng một tập hợp (`set`) để ghi nhớ từng **đối tượng `Node`** đã đi qua (dựa vào định danh node chứ không dựa vào `value`). Nếu gặp lại một node đã có trong tập hợp thì kết luận có lặp vòng (`True`), còn nếu đi tới `None` thì kết luận không lặp vòng (`False`).

**Hình minh họa:**
```text
Danh sách: ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                               ^                 |
                               +-----------------+

Quá trình lưu vào visited:
- Đi qua ZM001 -> visited = {ZM001}
- Đi qua ZM002 -> visited = {ZM001, ZM002}
- ...
- Đi qua ZM005 -> visited = {ZM001, ZM002, ZM003, ZM004, ZM005}
- Từ ZM005 đi tiếp tới ZM003 -> thấy ZM003 đã có trong visited -> trả về True
```

**Mã giả:**
```text
hàm has_loop_v1(head):
    visited = tập rỗng
    current = head
    khi current != None:
        nếu current đã nằm trong visited:
            trả về True
        thêm current vào visited
        current = current.next
    trả về False
```

**Vì sao giải pháp này luôn dừng:** Gọi $n$ là số node phân biệt trong danh sách. Mỗi bước hoặc là thêm một node mới chưa từng gặp vào `visited` (chỉ làm được tối đa $n$ lần), hoặc là gặp lại node đã có trong `visited` và trả về `True` ngay, hoặc là chạm `None` và trả về `False`. Do đó vòng lặp thực hiện tối đa $n + 1$ bước rồi chắc chắn dừng.

## 3. Giải pháp 2: Hai con trỏ nhanh và chậm (Floyd)

**Ý tưởng:** Dùng hai con trỏ `slow` và `fast` cùng xuất phát từ `head`; mỗi lượt `slow` tiến 1 bước còn `fast` tiến 2 bước. Nếu danh sách không có vòng, `fast` sẽ chạm `None`; nếu có vòng, cả hai cùng đi vào vòng và `fast` chạy nhanh hơn `slow` đúng 1 bước mỗi lượt nên chắc chắn sẽ bắt kịp (trùng với) `slow`.

**Hình minh họa:**
```text
Danh sách: ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                               ^                 |
                               +-----------------+

Lượt 0: slow = ZM001, fast = ZM001
Lượt 1: slow = ZM002, fast = ZM003
Lượt 2: slow = ZM003, fast = ZM005
Lượt 3: slow = ZM004, fast = ZM004  (fast đi ZM005 -> ZM003 -> ZM004, gặp slow!) -> trả về True
```

**Mã giả:**
```text
hàm has_loop_v2(head):
    slow = head
    fast = head
    khi fast != None và fast.next != None:
        slow = slow.next
        fast = fast.next.next
        nếu slow == fast (cùng là một node):
            trả về True
    trả về False
```

**Vì sao giải pháp này luôn dừng:**
- Nếu không có vòng, `fast` tiến 2 bước mỗi lượt nên chạm `None` sau tối đa $\lceil n/2 \rceil$ lượt.
- Nếu có vòng độ dài $C \ge 1$, sau tối đa số bước bằng phần trước vòng thì cả `slow` và `fast` đều nằm trong vòng. Từ lúc đó, mỗi lượt khoảng cách theo chiều tiến từ `fast` đến `slow` giảm đi đúng $2 - 1 = 1$ node, nên sau không quá $C$ lượt hai con trỏ bắt buộc phải gặp nhau tại cùng một node và hàm dừng.

## 4. So sánh

| Tiêu chí | Giải pháp 1 (`set` node đã qua) | Giải pháp 2 (Hai con trỏ Floyd) |
|---|---|---|
| Thời gian (Big-O) | $O(n)$ | $O(n)$ |
| Bộ nhớ dùng thêm (Big-O) | $O(n)$ | $O(1)$ |
| Luôn dừng? | Có, vì mỗi bước thêm 1 node mới vào `set` hoặc gặp lại/chạm `None`, tối đa $n+1$ bước | Có, vì `fast` chạm `None` nếu không có vòng, hoặc rút ngắn khoảng cách với `slow` 1 bước/lượt trong vòng |
| Dễ đọc, dễ bảo trì | Rất trực quan, sát định nghĩa "gặp lại node đã đi qua" | Ngắn gọn, quen thuộc khi đã biết thuật toán Floyd |
| Phù hợp với bối cảnh | Tốn thêm bộ nhớ theo độ dài danh sách trên điện thoại | Rất phù hợp: chạy trên điện thoại, danh sách tới 10.000 bài nhưng chỉ tốn 2 biến con trỏ |

**Với 10.000 bài không lặp vòng, số phần tử phải ghi nhớ của từng giải pháp:**
- Giải pháp 1: phải ghi nhớ **10.000 phần tử** (10.000 tham chiếu node trong `set`).
- Giải pháp 2: chỉ ghi nhớ **2 phần tử** (2 con trỏ `slow` và `fast`), không tăng theo độ dài danh sách.

**Giải pháp được chọn cho `count_message` và lý do:**
Chọn **Giải pháp 2 (`has_loop_v2`)**. Từ bảng so sánh, cả hai đều có thời gian $O(n)$ và đảm bảo luôn dừng, nhưng Giải pháp 2 chỉ tốn bộ nhớ $O(1)$ (2 biến) thay vì $O(n)$ (10.000 phần tử). Điều này tối ưu cho ứng dụng chạy trên điện thoại mỗi lần mở danh sách phát.

## 5. Chạy tay

### Giải pháp 1, danh sách bình thường (`ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None`)

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `visited = {}`, `current = ZM001` |
| Bước 1 | `ZM001` chưa có trong `visited` -> `visited = {ZM001}`, `current = ZM002` |
| Bước 2 | `ZM002` chưa có trong `visited` -> `visited = {ZM001, ZM002}`, `current = ZM003` |
| Bước 3 | `ZM003` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003}`, `current = ZM004` |
| Bước 4 | `ZM004` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003, ZM004}`, `current = ZM005` |
| Bước 5 | `ZM005` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003, ZM004, ZM005}`, `current = None` |
| Kết thúc | `current` là `None` -> trả về `False` |

### Giải pháp 1, danh sách bị lặp vòng về `ZM003` (`ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM003`)

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `visited = {}`, `current = ZM001` |
| Bước 1 | `ZM001` chưa có trong `visited` -> `visited = {ZM001}`, `current = ZM002` |
| Bước 2 | `ZM002` chưa có trong `visited` -> `visited = {ZM001, ZM002}`, `current = ZM003` |
| Bước 3 | `ZM003` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003}`, `current = ZM004` |
| Bước 4 | `ZM004` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003, ZM004}`, `current = ZM005` |
| Bước 5 | `ZM005` chưa có trong `visited` -> `visited = {ZM001, ZM002, ZM003, ZM004, ZM005}`, `current = ZM003` |
| Bước 6 | `current = ZM003` đã có trong `visited` -> trả về `True` |

### Giải pháp 2, danh sách bình thường (`ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None`)

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `slow = ZM001`, `fast = ZM001` |
| Bước 1 | `slow = ZM002`, `fast = ZM003`, `slow is fast` -> `False` |
| Bước 2 | `slow = ZM003`, `fast = ZM005`, `slow is fast` -> `False` |
| Bước 3 | `fast.next` là `None` (dừng vòng lặp) -> trả về `False` |

### Giải pháp 2, danh sách bị lặp vòng về `ZM003` (`ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM003`)

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `slow = ZM001`, `fast = ZM001` |
| Bước 1 | `slow = ZM002`, `fast = ZM003`, `slow is fast` -> `False` |
| Bước 2 | `slow = ZM003`, `fast = ZM005`, `slow is fast` -> `False` |
| Bước 3 | `slow = ZM004`, `fast = ZM004` (`ZM005 -> ZM003 -> ZM004`), `slow is fast` -> `True` -> trả về `True` |
