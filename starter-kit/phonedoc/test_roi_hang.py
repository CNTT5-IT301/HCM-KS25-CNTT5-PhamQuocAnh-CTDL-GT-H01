"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("may_1")
    q.enqueue("may_2")
    q.enqueue("may_3")

    ket_qua = q.roi_hang("may_3")

    assert ket_qua is True
    assert q.to_list() == ["may_1", "may_2"]
    assert q.size() == 2

    # Kiểm tra tail đã được cập nhật đúng về "may_2" trước khi enqueue thêm
    q.enqueue("may_4")
    assert q.to_list() == ["may_1", "may_2", "may_4"]
    assert q.size() == 3


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("may_1")
    q.enqueue("may_2")

    ket_qua = q.roi_hang("may_1")

    assert ket_qua is True
    assert q.to_list() == ["may_2"]
    assert q.size() == 1

    # Kiểm tra head đã dịch chính xác sang "may_2"
    may_lay_ra = q.dequeue()
    assert may_lay_ra == "may_2"
    assert q.size() == 0
    assert q.to_list() == []

