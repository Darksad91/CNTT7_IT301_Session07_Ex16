"""Phát hiện danh sách phát bị lặp vòng: danh sách liên kết đơn, hàm chỉ nhận node đầu."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values, loop_to=None):
    """Có sẵn: tạo danh sách từ một list chuỗi, trả về node đầu. Nếu có loop_to, node cuối trỏ về node ở vị trí loop_to (tính từ 0)."""
    nodes = [Node(value) for value in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes[0] if nodes else None


def has_loop_v1(head):
    """Giải pháp 1: Lưu các node đã đi qua vào tập hợp (set) theo tham chiếu đối tượng."""
    # Dùng set lưu trực tiếp các node (so sánh theo định danh node, không so sánh value)
    visited = set()
    current = head
    while current is not None:
        if current in visited:
            return True
        visited.add(current)
        current = current.next
    return False


def has_loop_v2(head):
    """Giải pháp 2: Hai con trỏ nhanh/chậm (Floyd). Nếu có vòng lặp, con trỏ nhanh sẽ bắt kịp con trỏ chậm."""
    # slow đi 1 bước mỗi lượt, fast đi 2 bước mỗi lượt
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def count_message(head):
    """Trả về thông báo đếm số bài, an toàn với danh sách bị lặp vòng (xem đề, mục 2.2)."""
    if head is None:
        return "Danh sách phát đang trống."
    if has_loop_v2(head):
        return "Danh sách phát bị lặp vòng, không thể đếm."

    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return f"Danh sách phát có {count} bài."


if __name__ == "__main__":
    codes = ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"]
    normal = build(codes)
    broken = build(codes, loop_to=2)
    circle = build(codes, loop_to=0)
    repeat = build(["ZM001", "ZM002", "ZM001", "ZM002"])
    for name, head in [("Bình thường", normal), ("Cuối trỏ về giữa", broken), ("Cuối trỏ về đầu", circle), ("Có bài lặp lại", repeat), ("Trống", None)]:
        print(name, "|", has_loop_v1(head), "|", has_loop_v2(head), "|", count_message(head))
