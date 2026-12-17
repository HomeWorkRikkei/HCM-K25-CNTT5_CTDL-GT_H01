"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    for don in ["A", "B", "C"]:
        q.enqueue(don)

    assert q.roi_hang("C") is True
    assert q.tail.value == "B" and q.tail.next is None
    assert q._size == 2

    q.enqueue("D")
    assert q._size == 3
    assert [q.dequeue() for _ in range(3)] == ["A", "B", "D"]
    assert q.head is None and q.tail is None and q._size == 0


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")

    assert q.roi_hang("A") is True
    assert q.head is q.tail and q.head.value == "B"
    assert q._size == 1
    assert q.dequeue() == "B"
    assert q.head is None and q.tail is None and q._size == 0
