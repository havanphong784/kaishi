# Thiết kế: Bản tiếng Việt cho Kaishi 1.5k

## Mục đích
Cập nhật gói Anki Kaishi 1.5k cho người học tiếng Nhật nói tiếng Việt, dựa trên gói nguồn `Kaishi.1.5k.v2.4.3.apkg` trong repo. Mục tiêu là bản dịch tự nhiên, đúng nghĩa theo ngữ cảnh từ và câu ví dụ, không chỉ thay từng từ tiếng Anh bằng từ Việt tương ứng.

## Phạm vi
- Dịch hai trường của 1.500 thẻ từ: `Word Meaning` và `Sentence Meaning`.
- Thêm trường nghĩa tiếng Việt riêng; giữ nguyên các trường tiếng Anh trong dữ liệu gốc.
- Mặt sau thẻ hiển thị nghĩa Việt theo mặc định; không sửa từ/câu tiếng Nhật, furigana, âm thanh, hình ảnh, tần suất, pitch accent hay lịch sử thẻ.
- Ghi chú, ghi chú pitch accent, thẻ giới thiệu và hướng dẫn ngoài hai trường nghĩa không nằm trong phạm vi dịch lần này.
- Không ghi đè gói nguồn. Tạo gói Việt hóa ở đường dẫn riêng.

## Cách tiếp cận đã chọn
1. **Thay các nghĩa tiếng Anh tại chỗ:** ít thay đổi cấu trúc nhưng làm mất nội dung Anh trong bản xuất và khiến đối chiếu/cập nhật khó hơn.
2. **Thêm trường tiếng Việt, giữ trường Anh (đã chọn):** cho phép rà song ngữ, tránh phá dữ liệu nguồn và hỗ trợ cập nhật từ deck mới hơn; cần cập nhật mẫu thẻ để ưu tiên hiển thị tiếng Việt.
3. **Chỉ phát hành bảng dịch riêng:** thuận tiện rà soát cộng đồng nhưng chưa tạo ra deck có thể dùng ngay.

## Ràng buộc và cách làm
- Giữ nguyên định danh và thứ tự 1.500 mục theo gói 2.4.3; khớp dữ liệu bằng nội dung tiếng Nhật thay vì giả định thứ tự của deck cũ.
- Nếu dùng bản Việt hóa cũ làm tài liệu tham khảo, phải kiểm tra từng mục khớp với nguồn hiện tại và chỉnh dịch theo ngữ cảnh; không sao chép mù quáng.
- Lưu bản dịch dạng bảng văn bản có khóa ổn định (từ và câu tiếng Nhật), để có thể rà, sửa và dựng lại deck mà không chỉnh thủ công tệp nhị phân.
- Bản dựng phải giữ nguyên media và các dữ liệu Anki không liên quan; xuất ra `dist/Kaishi.1.5k.Vietnamese.apkg`.

## Kiểm tra chất lượng
- Có đúng một bản dịch nghĩa từ và nghĩa câu cho mỗi thẻ từ; không bỏ sót, nhân đôi hay ghép nhầm câu.
- Bản dịch bám sát từ đích trong câu, giữ sắc thái ngữ dụng/honorific cần thiết và dùng tiếng Việt tự nhiên, nhất quán.
- Kiểm tra các ký hiệu HTML, furigana, âm thanh, hình ảnh và mẫu thẻ không bị hỏng; mở/import thử gói dựng được bằng Anki tương thích.
- Công khai README về cách dựng, phạm vi Việt hóa và giới hạn còn lại để người học biết ghi chú khác vẫn bằng tiếng Anh.

## Chưa bao gồm
Không dịch `Notes`, `Pitch Accent Notes` hoặc tài liệu README; không thay đổi nội dung tiếng Nhật hay các thẻ ngoài 1.500 mục từ vựng.
