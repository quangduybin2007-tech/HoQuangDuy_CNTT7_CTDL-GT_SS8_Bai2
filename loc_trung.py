class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, value):
        node = Node(value)
        if self.tail is not None:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self.size += 1

    def to_text(self):
        parts = []
        node = self.head
        while node is not None:
            parts.append(node.value)
            node = node.next
        return " -> ".join(parts + ["None"])


def remove_duplicates(playlist):
    """Mã AI ban đầu từ đề bài; tự sửa sau khi kiểm chứng."""
    removed = 0
    current = playlist.head
    while current is not None:
        runner = current
        while runner.next is not None:
            if runner.next.value == current.value:
                runner.next = runner.next.next
                removed += 1
            runner = runner.next
        current = current.next
    return removed


def remove_duplicates_fast(playlist):
    """Tự triển khai giải pháp thứ hai sau khi phân tích."""
    raise NotImplementedError


def run_case(codes, algorithm):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    print("Trước khi lọc:", playlist.to_text())
    try:
        print("Số bài đã bỏ:", algorithm(playlist))
    except Exception as error:
        print("Lỗi:", type(error).__name__, str(error))
    print("Sau khi lọc:", playlist.to_text())
    print("size:", playlist.size)
    print("tail.value:", playlist.tail.value if playlist.tail else None)
    print("tail.next:", playlist.tail.next if playlist.tail else None)
    return playlist


if __name__ == "__main__":
    # Ví dụ có sẵn trong đề. Tự bổ sung tối thiểu 6 bộ dữ liệu riêng.
    cases = [
        ["ZM001", "ZM002", "ZM001", "ZM003"],
    ]
    # Sau khi sửa cả hai hàm, bổ sung remove_duplicates_fast vào tuple.
    algorithms = (remove_duplicates,)
    for algorithm in algorithms:
        print("\nHàm:", algorithm.__name__)
        for index, codes in enumerate(cases, 1):
            print(f"\nBộ {index}:", codes)
            run_case(codes, algorithm)
