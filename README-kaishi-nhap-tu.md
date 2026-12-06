# Kaishi — Việt → Nhật, nhập từ

Gói kaishi.apkg có 1.500 thẻ từ, tạo từ Kaishi 1.5k v2.4.3 và bảng nghĩa tiếng Việt trong dự án này. Đây là bản tùy chỉnh độc lập, không phải bản phát hành chính thức của tác giả Kaishi.

## Sử dụng

1. Trong Anki, chọn **File → Import** và mở **kaishi.apkg**.
2. Mở deck **Kaishi 1.5k - Việt → Nhật (Nhập từ)**.
3. Xem nghĩa tiếng Việt, chuyển bàn phím sang tiếng Nhật và nhập từ bằng kana hoặc kanji. Không nhập romaji như “nihongo”.
4. Có thể mở **Gợi ý** để xem bản dịch tiếng Việt của câu ví dụ.
5. Nhấn **Enter** hoặc nút hiện đáp án của Anki để đối chiếu. Khi đang chọn chữ bằng bộ gõ Nhật, xác nhận lựa chọn trước.
6. Mặt sau hiển thị đúng/chưa đúng, từ tiếng Nhật, cách đọc, hình minh họa, câu ví dụ, nghĩa câu và âm thanh. Hình ảnh hiển thị trực tiếp; ghi chú gốc được giữ trong dữ liệu và có thể xem trong Browse.
7. Tự chọn mức đánh giá của Anki để lên lịch ôn; kết quả so đáp án không tự bấm mức đánh giá.

Ví dụ: **tiếng Nhật** → nhập **日本語** hoặc **にほんご**.

Tải kaishi.apkg tại mục Releases của repo, bản vi-ja-typing-v1.0.0. Các gói APKG lớn được đính kèm trong release, không nằm trong bản clone mã nguồn.

## Cập nhật giao diện

Import lại kaishi.apkg để cập nhật giao diện. Không cần xóa deck hiện có. Bản cập nhật giữ nguyên note type, định danh thẻ và trường dữ liệu; đã kiểm tra import cập nhật trên thẻ có lịch ôn mà không đổi lịch học.

Mặt trước được rút gọn còn nghĩa Việt, ô nhập và gợi ý. Mặt sau ưu tiên từ, cách đọc, hình minh họa luôn hiển thị và câu ví dụ; các dòng hướng dẫn và tiêu đề lặp lại đã được bỏ.

## Cách đối chiếu và giới hạn

- Chấp nhận đúng từ đích (Word) hoặc đúng cách đọc của mục đó (Word Reading). Chuẩn hóa Unicode, khoảng trắng đầu/cuối và katakana tương ứng hiragana; không bỏ qua lỗi âm dài hoặc chữ nhỏ.
- Không tự coi mọi từ đồng nghĩa là đáp án đúng. Nếu nghĩa Việt có thể ứng với nhiều từ, hãy xem gợi ý ngữ cảnh và tự đánh giá sau khi hiện đáp án. Giữ nguyên phạm vi nghĩa của dữ liệu nguồn.
- Mẫu dùng ô nhập đáp án gốc của Anki và JavaScript cục bộ để chấp nhận cả kana/kanji; không cần add-on hoặc mạng. Nếu JavaScript bị tắt, Anki vẫn hiển thị đối chiếu gốc theo trường Word.
- Ô nhập cần được mở trong màn hình học của Anki. Màn hình duyệt/in/xem trước có thể hiển thị ô nhập khác màn hình học.
- Gói có tên deck, note type và GUID riêng; import song song không thay đổi thẻ hoặc lịch ôn của bộ gốc. Các thẻ mới bắt đầu với lịch học mới, theo thứ tự của nguồn.
- Không đưa thẻ giới thiệu tiếng Anh của nguồn vào 1.500 thẻ luyện từ. Các trường tiếng Nhật, tiếng Anh, audio, hình ảnh và ghi chú được giữ nguyên; bảng nghĩa Việt là bản đang có trong dự án, chưa phải một đợt biên tập lại toàn bộ bản dịch.

## Dựng lại

Tải cả gói nguồn và gói nhập từ từ release vào thư mục gốc dự án. Nếu có GitHub CLI, dùng:

~~~bash
gh release download vi-ja-typing-v1.0.0 --repo havanphong784/kaishi --pattern '*.apkg'
~~~

Lệnh dưới đây dùng Python đi kèm Anki trên máy đã tạo bộ thẻ; trên máy khác, điều chỉnh đường dẫn đến môi trường Python có thư viện Anki tương ứng.

~~~bash
PYTHONPATH=/usr/local/share/anki/app_packages \
  /usr/local/share/anki/python/bin/python scripts/build_typing_deck.py \
  --source Kaishi.1.5k.v2.4.3.apkg \
  --translations translations/vi.tsv \
  --output kaishi.apkg
~~~

Script từ chối ghi đè tệp đã tồn tại. Dùng tên đầu ra khác khi dựng lại. Nguồn chỉ được import vào collection tạm; script không mở hay chỉnh profile Anki cá nhân.

## Kiểm tra

Chạy kiểm tra dữ liệu bằng cùng môi trường Python của Anki. Script tạo bản xem trước trong thư mục dist/kaishi-qa; bước kiểm tra giao diện cần Node.js, Playwright và Chromium. Có thể đặt PLAYWRIGHT_CHROMIUM_PATH nếu Chromium không nằm tại /usr/bin/chromium.

~~~bash
PYTHONPATH=/usr/local/share/anki/app_packages \
  /usr/local/share/anki/python/bin/python scripts/validate_typing_deck.py
node scripts/validate_typing_ui.cjs
~~~
