# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Tran Quang Long  Mã sinh viên: N25DTCN032

Quyết định: **giữ** (đúng ở mọi trường hợp đã kiểm tra), **sửa** (giữ ý tưởng nhưng thay cách triển khai), **loại bỏ** (bỏ cách làm cũ và viết lại).

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký chưa đầy; nhật ký đã đầy | `test_em_note_preserves_oldest_to_newest_order`, `test_em_note_full_log_discards_oldest_line` | Test thứ tự thất bại vì `appendleft` đảo thứ tự. Khi đầy, dòng mới bị đưa lên trái thay vì phải. | **sửa** | Đổi `room.log.appendleft(text)` thành `room.log.append(text)` để dòng mới nằm bên phải và deque tự loại dòng cũ nhất. | Cả 2 test mới đều passed; thứ tự cũ trước, mới sau. |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_when_waiting_is_empty` | Gây `IndexError` do truy cập `room.waiting[0]` khi deque rỗng. | **sửa** | Kiểm tra `if not room.waiting: return None` trước khi truy cập phần tử đầu. | Test hàng rỗng passed; hàng có dữ liệu vẫn trả người đầu và không lấy người đó ra. |
| `move_all_to_backup` | Hàng chờ rỗng, hàng có nhiều phần tử, hàng rất dài | `test_em_move_all_to_backup_on_empty_queue`, `test_em_move_all_to_backup_keeps_order_and_empties_queue`; đo bằng `do_thoi_gian.py` | Kết quả thứ tự vẫn đúng, nhưng dùng `list.pop(0)` lặp lại nên thời gian tăng gần theo bình phương khi n tăng gấp đôi. | **sửa** | Bỏ `queue = list(room.waiting)` và `queue.pop(0)`. Dùng trực tiếp `room.waiting.popleft()` trong vòng lặp. | Các test kết quả passed; thời gian tăng gần tuyến tính theo số phần tử. |
| `waiting_position` | Phần tử đầu, cuối, không tồn tại, hàng dài 1.000 phần tử | Test có sẵn `test_waiting_position`, `test_em_waiting_position_in_large_queue` | Kết quả đúng ở các trường hợp đã kiểm tra. Duyệt deque tuần tự là O(n), phù hợp vì cần tìm vị trí. | **giữ** | Không có dòng sai cần sửa. | Các test passed, trả vị trí tính từ 1 và `None` nếu không tìm thấy. |

## Bảng số đo `move_all_to_backup`

Đo bằng `timeit.repeat`, mỗi kích thước chạy 3 lần và lấy trung vị. Thời gian dưới đây là số đo trên máy chạy bài, đơn vị ms.

| n | Bản AI (ms) | Tỉ lệ so với n trước | Bản đã sửa (ms) | Tỉ lệ so với n trước |
|---|---:|---:|---:|---:|
| 25 000 | 31.615 | 1.00x | 0.900 | 1.00x |
| 50 000 | 126.857 | 4.01x | 1.792 | 1.99x |
| 100 000 | 495.725 | 3.91x | 4.068 | 2.27x |

Nhận xét: Bản AI mất khoảng 4 lần thời gian khi n tăng gấp đôi, phù hợp với O(n²). Bản sửa tăng gần 2 lần, phù hợp với O(n). Số đo thực tế có thể dao động theo máy và tải hệ thống.

## Kết quả kiểm thử cuối cùng

- `python -m pytest -q test_phong_thi.py`: **8 passed**.
- `python -m pytest -q test_ai_phong_thi.py`: **10 passed**.
- `python -m pytest -q`: **18 passed**.
- `python phong_thi.py`: kết quả khớp ví dụ của đề.

## Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Vì các test ban đầu chỉ kiểm tra trường hợp thông thường, chưa kiểm tra thứ tự nhật ký, nhật ký đầy và hàng chờ rỗng. Chúng cũng không đo hiệu năng khi dữ liệu lớn nên không phát hiện được `list.pop(0)` có chi phí O(n) mỗi lần.

## Câu lệnh đã gửi AI và chỗ không đồng ý

- Câu lệnh: “Hãy kiểm tra bốn hàm `note`, `peek_next`, `move_all_to_backup`, `waiting_position` theo các trường hợp hàng chờ rỗng, nhật ký đầy và hàng chờ rất dài. Hãy viết test phản biện, đánh giá độ phức tạp và đề xuất cách sửa mà vẫn giữ đúng cấu trúc deque.”
- Chỗ không đồng ý và bằng chứng: Không đồng ý với cách dùng `appendleft` trong `note` vì nhật ký yêu cầu dòng cũ ở trái, dòng mới ở phải; test thứ tự chứng minh lỗi. Không đồng ý với cách dùng `list.pop(0)` trong `move_all_to_backup` vì số đo cho thấy thời gian tăng khoảng 4 lần khi n tăng gấp đôi; thay bằng `deque.popleft()` cho O(1) mỗi lần lấy.
