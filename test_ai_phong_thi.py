"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


# Các test phản biện bổ sung (test_em_*)
def test_em_note_preserves_oldest_to_newest_order():
    room = ExamRoom(capacity=2, log_size=3)
    room.log.extend(["DEN HV0001", "VAO HV0001"])
    note(room, "SU_CO HV0002")
    assert list(room.log) == ["DEN HV0001", "VAO HV0001", "SU_CO HV0002"]


def test_em_note_full_log_discards_oldest_line():
    room = ExamRoom(capacity=2, log_size=3)
    room.log.extend(["DONG 1", "DONG 2", "DONG 3"])
    note(room, "DONG 4")
    assert list(room.log) == ["DONG 2", "DONG 3", "DONG 4"]


def test_em_peek_next_when_waiting_is_empty():
    room = room_waiting([])
    assert peek_next(room) is None
    assert list(room.waiting) == []


def test_em_move_all_to_backup_keeps_order_and_empties_queue():
    room = room_waiting(["HV0001", "HV0002", "HV0003", "HV0004"])
    assert move_all_to_backup(room) == ["HV0001", "HV0002", "HV0003", "HV0004"]
    assert list(room.waiting) == []


def test_em_move_all_to_backup_on_empty_queue():
    room = room_waiting([])
    assert move_all_to_backup(room) == []
    assert list(room.waiting) == []


def test_em_waiting_position_in_large_queue():
    codes = [f"HV{i:04d}" for i in range(1, 1001)]
    room = room_waiting(codes)
    assert waiting_position(room, "HV1000") == 1000
    assert waiting_position(room, "HV9999") is None
