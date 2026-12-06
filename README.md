# Kaishi — Việt → Nhật, nhập từ

Bộ thẻ Anki gồm **1.500 từ vựng**: xem nghĩa tiếng Việt, tự nhập từ tiếng Nhật bằng **kana hoặc kanji**, rồi đối chiếu đáp án. Mục tiêu là luyện nhớ và viết lại từ, thay vì chỉ lật thẻ để nhận diện.

Đây là bản tùy chỉnh độc lập từ **Kaishi 1.5k v2.4.3**, không phải bản phát hành chính thức của tác giả Kaishi. Bản được hướng dẫn trong tài liệu này là **vi-ja-typing-v1.0.0**.

**[Tải kaishi.apkg để học](https://github.com/havanphong784/kaishi/releases/download/vi-ja-typing-v1.0.0/kaishi.apkg)** · [Trang phát hành](https://github.com/havanphong784/kaishi/releases/tag/vi-ja-typing-v1.0.0) · [Hướng dẫn kỹ thuật](README-kaishi-nhap-tu.md)

## Mục lục

- [Bộ thẻ có gì?](#bộ-thẻ-có-gì)
- [Giao diện](#giao-diện)
- [Tải đúng tệp](#tải-đúng-tệp)
- [Cài đặt và import](#cài-đặt-và-import)
- [Cách học](#cách-học)
- [Quy tắc kiểm tra đáp án](#quy-tắc-kiểm-tra-đáp-án)
- [Cập nhật và giữ lịch ôn](#cập-nhật-và-giữ-lịch-ôn)
- [Điện thoại và AnkiWeb](#điện-thoại-và-ankiweb)
- [Xử lý lỗi thường gặp](#xử-lý-lỗi-thường-gặp)
- [Mã nguồn và tùy chỉnh](#mã-nguồn-và-tùy-chỉnh)
- [Phạm vi kiểm thử và giới hạn](#phạm-vi-kiểm-thử-và-giới-hạn)
- [Nguồn và ghi công](#nguồn-và-ghi-công)

## Bộ thẻ có gì?

| Thành phần | Nội dung |
| --- | --- |
| Chiều học | Nghĩa tiếng Việt → nhập từ tiếng Nhật |
| Số lượng | 1.500 note, mỗi note có một thẻ luyện từ |
| Đáp án | Chấp nhận từ đích hoặc cách đọc của chính từ đó |
| Mặt trước | Nghĩa Việt, ô nhập, gợi ý nghĩa câu ví dụ |
| Mặt sau | Kết quả đối chiếu, từ, cách đọc, nghĩa Việt, hình, câu ví dụ và âm thanh |
| Hình minh họa | Hiện trực tiếp ở mặt sau, không cần bấm mở |
| Giao diện | Bố cục co giãn theo màn hình, có màu cho chế độ sáng và tối |
| Âm thanh | Có ở mặt sau, tránh lộ cách đọc trước khi trả lời |
| Dữ liệu gốc | Giữ các trường tiếng Nhật, tiếng Anh, hình, âm thanh, ghi chú và dữ liệu pitch accent |
| Học ngoại tuyến | Không cần mạng sau khi tải và import; không cần add-on |

Ghi chú gốc và dữ liệu pitch accent vẫn nằm trong note để tra cứu ở **Browse**, nhưng không được đưa lên giao diện học mặc định.

## Giao diện

**Mặt trước và mặt sau** — ảnh mẫu từ bản xem trước đã dùng để kiểm tra giao diện:

<img src="docs/images/typing-front.png" alt="Mặt trước: nghĩa tiếng Việt và ô nhập tiếng Nhật" width="360"> <img src="docs/images/typing-back.png" alt="Mặt sau: đáp án, hình minh họa luôn hiện và câu ví dụ" width="360">

**Màn hình nhỏ, chế độ tối:**

<img src="docs/images/typing-mobile-dark.png" alt="Giao diện tối ở chiều rộng 320 pixel" width="280">

## Tải đúng tệp

Mở [release vi-ja-typing-v1.0.0](https://github.com/havanphong784/kaishi/releases/tag/vi-ja-typing-v1.0.0), tìm phần **Assets**:

| Tệp | Khi nào cần? |
| --- | --- |
| **`kaishi.apkg`** — khoảng 112 MiB | **Tệp cần tải để import và học bản Việt → Nhật.** |
| `Kaishi.1.5k.v2.4.3.apkg` — khoảng 104 MiB | Gói nguồn gốc, dành cho việc dựng lại hoặc đối chiếu dữ liệu. Không cần tải nếu chỉ học bản nhập từ. |
| `sha256sums.txt` | Mã SHA-256 để kiểm tra tệp tải về. |
| `Source code (zip/tar.gz)` | Mã nguồn; không chứa các gói APKG. |

Chỉ cần tải **kaishi.apkg** để học. Không cần Git, Python, Node.js hoặc Git LFS. Các gói APKG được đính kèm trong Releases và được bỏ qua bởi Git; clone repo sẽ không tự tải chúng.

## Cài đặt và import

Hướng dẫn chính dưới đây dành cho Anki trên máy tính. Có thể tải ứng dụng từ [trang Anki](https://apps.ankiweb.net/).

1. Cài Anki và thêm bàn phím/bộ gõ tiếng Nhật cho hệ điều hành.
2. Tải **kaishi.apkg** từ release ở trên, giữ nguyên phần mở rộng `.apkg`; không cần giải nén.
3. Mở Anki → **File → Import** → chọn tệp vừa tải. Tên menu có thể khác theo ngôn ngữ giao diện.
4. Hoàn tất import và mở deck **Kaishi 1.5k - Việt → Nhật (Nhập từ)**.
5. Chọn học, thử nhập **日本語** hoặc **にほんご** khi gặp nghĩa “Tiếng Nhật”.

Bạn không cần import bộ gốc trước. Bản nhập từ có tên deck, note type và GUID riêng nên có thể tồn tại cùng bộ gốc; lịch ôn của bộ gốc không được chuyển sang bản nhập từ. Lần import đầu, 1.500 thẻ bắt đầu ở trạng thái mới, theo thứ tự của dữ liệu nguồn.

Tên note type để nhận diện trong Browse: **Kaishi Việt → Nhật - Nhập từ v1**.

## Cách học

1. **Đọc nghĩa Việt** ở mặt trước và nhớ lại từ tiếng Nhật.
2. Bấm vào ô nhập nếu cần, chuyển bàn phím sang tiếng Nhật và nhập **kana hoặc kanji**.
3. Nếu nghĩa có thể chỉ nhiều từ, mở **Gợi ý** để đọc nghĩa câu ví dụ. Gợi ý chỉ mở khi bạn chọn.
4. Khi dùng bộ gõ Nhật, **xác nhận chữ đang chọn trước**; sau đó nhấn Enter hoặc nút **Hiện đáp án / Show Answer** của Anki.
5. Đọc kết quả **Đúng**, **Đúng · có gợi ý** hoặc **Chưa đúng**. Nếu nhập sai, câu trả lời của bạn hiện phía trên đáp án chuẩn. Nếu để trống, thẻ không hiện nhãn đúng/sai.
6. Xem từ, cách đọc, hình minh họa và câu ví dụ; nghe lại bằng biểu tượng phát âm thanh.
7. **Tự chọn mức đánh giá của Anki** để lên lịch ôn. Kết quả kiểm tra chữ không tự chọn nút đánh giá.

Các nút **Again / Hard / Good / Easy** phản ánh việc bạn có nhớ được từ và mức độ khó khi nhớ lại. Nếu đã xem gợi ý hoặc chỉ đoán đúng, hãy cân nhắc điều đó khi tự đánh giá; không chỉ dựa vào nhãn “Đúng”.

## Quy tắc kiểm tra đáp án

Với thẻ có từ đích **日本語**, cách đọc **にほんご**:

| Bạn nhập | Kết quả | Giải thích |
| --- | --- | --- |
| `日本語` | Đúng | Khớp từ đích trong trường Word. |
| `にほんご` | Đúng | Khớp trường Word Reading. |
| `ニホンゴ` hoặc `ﾆﾎﾝｺﾞ` | Đúng | Katakana và dạng nửa chiều rộng được chuẩn hóa để đối chiếu. |
| ` にほんご ` | Đúng | Bỏ qua khoảng trắng đầu/cuối. |
| `nihongo` | Chưa đúng | Không chuyển romaji thành kana. Hãy dùng bộ gõ tiếng Nhật. |
| `にほんこ` hoặc `にほんごう` | Chưa đúng | Không bỏ qua lỗi dấu đục, âm dài hoặc chữ nhỏ. |
| Bỏ trống | Không hiện nhãn | Vẫn xem được đáp án và tự đánh giá. |

Bộ kiểm tra dùng chuẩn hóa Unicode **NFKC**, bỏ khoảng trắng đầu/cuối và đổi katakana tương ứng sang hiragana. Nó **không** tự chấp nhận từ đồng nghĩa, mọi cách viết khác của một từ, câu đầy đủ thay cho từ, hoặc khoảng trắng chèn giữa các chữ.

Nếu một nghĩa Việt có nhiều đáp án hợp lý, hãy xem ngữ cảnh, đối chiếu từ đích và tự đánh giá. Đây là phép so khớp văn bản với hai trường dữ liệu, không phải công cụ hiểu và chấm mọi câu trả lời tiếng Nhật.

## Cập nhật và giữ lịch ôn

Phần này áp dụng khi cập nhật **bản nhập từ hiện có** bằng gói được làm từ cùng note type và định danh thẻ, đặc biệt các bản chỉ thay giao diện bằng `--refresh-design`.

1. Sao lưu collection trong Anki trước khi cập nhật, nhất là khi đã tự sửa trường dữ liệu hoặc template. Nếu muốn sao lưu cả hình và âm thanh, hãy export gói collection có kèm media.
2. Tải tệp cập nhật từ Releases và **import lại vào profile đang học**.
3. **Không xóa deck trước khi import**. Tránh đổi note type, xóa các trường hoặc tự tạo lại thẻ nếu mục tiêu là giữ định danh.
4. Kiểm tra một vài thẻ: giao diện, nội dung, số thẻ và lịch ôn.

Đã kiểm tra việc import gói cập nhật giao diện giữ nguyên note, thẻ và lịch ôn của thẻ đã học; import lặp lại cùng gói không tạo thêm bản trùng.

Nếu bạn đã tùy chỉnh template hoặc sửa bản dịch ngay trong Anki, hãy giữ bản sao những thay đổi đó: thao tác cập nhật có thể thay nội dung/template theo lựa chọn import. Không suy rộng kết quả kiểm thử giao diện thành bảo đảm cho mọi bản dựng lại hoặc mọi thay đổi cấu trúc.

## Điện thoại và AnkiWeb

- Có thể import trên máy tính rồi dùng chức năng đồng bộ của Anki để chuyển bộ thẻ sang thiết bị khác; cần đồng bộ đầy đủ cả media. Xem [hướng dẫn đồng bộ](https://docs.ankiweb.net/syncing.html).
- AnkiDroid và AnkiMobile **chưa được kiểm thử trực tiếp trong đợt kiểm tra của dự án**. Trước khi học nhiều, hãy thử ô nhập, bộ gõ Nhật, gợi ý, kết quả đối chiếu và âm thanh trên thiết bị của bạn. Một số ứng dụng có thiết lập riêng cho cách nhập đáp án.
- **AnkiWeb không hỗ trợ ô nhập đáp án gốc như ứng dụng Anki.** Không dùng website AnkiWeb để đánh giá khả năng hoạt động của chế độ nhập từ này. Xem [giới hạn của tính năng nhập đáp án](https://docs.ankiweb.net/templates/fields.html#checking-your-answer).
- Sau khi gói và media đã nằm trên thiết bị, việc hiển thị thẻ và so đáp án không gọi dịch vụ mạng. Tải và đồng bộ vẫn cần kết nối.

## Xử lý lỗi thường gặp

| Hiện tượng | Cách kiểm tra và xử lý |
| --- | --- |
| Clone repo nhưng không có `kaishi.apkg` | Tải tệp ở **Releases → Assets**; tệp lớn không nằm trong Git. |
| Vẫn thấy bộ thẻ Nhật → Anh hoặc chỉ lật thẻ | Kiểm tra đã tải đúng `kaishi.apkg` và đang học deck **Việt → Nhật (Nhập từ)**, không phải bộ gốc. |
| Không gõ được tiếng Nhật, nhập `nihongo` bị sai | Chuyển sang bộ gõ tiếng Nhật và xác nhận chữ đã chuyển đổi trước khi hiện đáp án. |
| Không thấy ô nhập trong Browse/Preview | Hãy thử ở **màn hình học** của Anki; ô nhập gốc không hiển thị trong một số màn hình xem trước. |
| Không thấy ô nhập khi học | Kiểm tra đúng note type, môi trường học, thiết lập nhập đáp án của ứng dụng và việc template còn `{{type:Word}}`. |
| Đã nhập kana nhưng vẫn báo sai | So lại Word Reading, dấu đục, âm dài và chữ nhỏ; kiểm tra xem ứng dụng có đang chỉ hiện so sánh gốc theo Word hay không. |
| Không có nhãn Đúng/Chưa đúng | Câu trả lời trống sẽ ẩn nhãn. Nếu hiện so sánh ký tự gốc thay vì nhãn, phần JavaScript có thể không chạy trong môi trường đó. |
| Hình hoặc âm thanh bị thiếu | Nếu học trên máy đã import trực tiếp, thử import lại gói đầy đủ. Nếu qua đồng bộ, đợi media đồng bộ xong; trên máy tính có thể dùng **Tools → Check Media** để kiểm tra. Không xóa media khi chưa hiểu báo cáo. |
| Hình vẫn phải bấm mở | Kiểm tra đang dùng template của bản nhập từ đã làm mới; hình mặt sau phải hiện trực tiếp. Chỉ phần Gợi ý ở mặt trước dùng đóng/mở. |
| Cập nhật nhưng giao diện chưa đổi | Xác nhận đúng profile/deck và kiểm tra lựa chọn cập nhật note type khi import. Nếu đã sửa cấu trúc, sao lưu rồi đối chiếu template với mã nguồn. |
| Nghĩa Việt chưa tự nhiên hoặc chưa đúng ngữ cảnh | Gửi issue kèm từ, câu Nhật, nghĩa đang có và cách sửa đề xuất; có thể tạm sửa hai trường nghĩa Việt trong Browse. |

Mẫu dùng JavaScript cục bộ để chấp nhận cả kana/kanji. Nếu phần này không chạy, so sánh gốc của Anki vẫn dựa vào **Word**; khi đó khả năng chấp nhận cách đọc hoặc hiển thị trạng thái có thể khác.

## Mã nguồn và tùy chỉnh

~~~text
.
├── README.md                         # Hướng dẫn tải và học
├── README-kaishi-nhap-tu.md           # Hướng dẫn dựng, sửa và kiểm tra
├── scripts/
│   ├── build_typing_deck.py           # Dựng mới hoặc cập nhật giao diện
│   ├── validate_typing_deck.py        # Kiểm tra dữ liệu bằng Anki
│   └── validate_typing_ui.cjs         # Kiểm tra giao diện bằng Playwright
├── templates/vi-ja-typing/
│   ├── front.html                    # Mặt trước
│   ├── back.html                     # Mặt sau
│   └── style.css                     # Kiểu hiển thị
├── translations/vi.tsv               # Nghĩa từ và câu của 1.500 mục
└── docs/
    ├── images/                       # Ảnh minh họa giao diện
    └── README.upstream.md            # README gốc và ghi công
~~~

Chỉ người muốn thay dữ liệu hoặc giao diện mới cần dựng lại. Xem **[hướng dẫn kỹ thuật](README-kaishi-nhap-tu.md)** để cài môi trường, tải gói nguồn, sửa TSV/template, dùng `--refresh-design` và kiểm tra trước khi import.

**Không dùng cách dựng mới để thay cho quy trình cập nhật giao diện cần giữ định danh.** Script dựng mới tạo note type/thẻ trong collection mới; chế độ cập nhật giao diện mới giữ định danh của gói nhập từ đầu vào.

## Phạm vi kiểm thử và giới hạn

Môi trường đã dùng: **Anki/aqt 26.09.4**, **Python 3.13.18** và kiểm tra trình duyệt bằng **Playwright 1.62.1 + Chromium**. Đây là thông tin về môi trường đã kiểm tra, không phải cam kết tương thích với mọi phiên bản hoặc mọi ứng dụng Anki.

- Đủ 1.500 note/thẻ, render được tất cả; thẻ mới chưa có lịch sử học.
- Giữ thứ tự nguồn, trường dữ liệu và bản dịch; so khớp nội dung của **4.354 tệp media** với nguồn.
- Kiểm tra SQLite, import cùng bộ gốc và import lặp lại không sinh thẻ trùng.
- Kiểm tra cập nhật từ gói nhập từ trước đó có giữ định danh và lịch ôn.
- **31 kiểm tra giao diện**: kana/kanji, chuẩn hóa Unicode, đáp án sai/trống, fallback, xử lý sự kiện bộ gõ, gợi ý, ảnh luôn hiện và không tràn ngang ở chiều rộng 320/760 px trong chế độ sáng/tối.

Các kiểm tra trình duyệt không thay cho thử nghiệm trên mọi bộ gõ hoặc thiết bị thật. Bảng nghĩa Việt là dữ liệu hiện có trong dự án, **chưa phải một đợt biên tập lại toàn bộ bản dịch**. Ảnh được giữ từ nguồn nên có thể không diễn tả trọn nghĩa của từng từ.

## Nguồn và ghi công

- Dữ liệu nền: **[Kaishi 1.5k](https://github.com/donkuri/Kaishi)**, gói v2.4.3.
- Bản dịch nghĩa Việt: bảng `translations/vi.tsv` được đưa vào dự án cùng bộ dựng.
- Các tác giả, người hiệu đính, nguồn hình và công cụ tạo dữ liệu gốc được giữ nguyên trong **[README gốc](docs/README.upstream.md#credits)**. Tài liệu đó được lưu để tham khảo bộ thẻ gốc; hướng dẫn sử dụng bản nhập từ nằm ở trang này.

Tài liệu Anki tham khảo: [import gói thẻ](https://docs.ankiweb.net/importing/packaged-decks.html), [nhập và đối chiếu đáp án](https://docs.ankiweb.net/templates/fields.html#checking-your-answer), [sao lưu](https://docs.ankiweb.net/backups.html).
