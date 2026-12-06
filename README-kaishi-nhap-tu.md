# Hướng dẫn kỹ thuật — Kaishi Việt → Nhật, nhập từ

Tài liệu dành cho người muốn dựng lại gói, sửa nghĩa Việt hoặc cập nhật giao diện. **Nếu chỉ muốn học, tải kaishi.apkg và làm theo [README chính](README.md).** Không cần cài các công cụ bên dưới để import bộ thẻ đã phát hành.

## Mục lục

- [Môi trường và chuẩn bị](#môi-trường-và-chuẩn-bị)
- [Dựng bộ thẻ mới](#dựng-bộ-thẻ-mới)
- [Cập nhật giao diện của gói hiện có](#cập-nhật-giao-diện-của-gói-hiện-có)
- [Sửa template và bản dịch](#sửa-template-và-bản-dịch)
- [Kiểm tra dữ liệu](#kiểm-tra-dữ-liệu)
- [Kiểm tra giao diện](#kiểm-tra-giao-diện)
- [Quản lý tệp và đóng góp](#quản-lý-tệp-và-đóng-góp)

## Môi trường và chuẩn bị

### Công cụ

| Công cụ | Dùng để làm gì? |
| --- | --- |
| Git | Lấy mã nguồn. |
| GitHub CLI (`gh`) | Tải tài sản release bằng lệnh; có thể tải thủ công thay thế. |
| Python và các package `anki`, `aqt` cùng phiên bản | Dựng gói và kiểm tra bằng API của Anki. |
| Node.js, Playwright và Chromium | Chỉ cần cho kiểm tra giao diện. |

Môi trường đã chạy: Linux, Python **3.13.18**, Anki/aqt **26.09.4**, Node.js **26.13.1**, Playwright **1.62.1** và Chromium hệ thống. Các ví dụ dưới đây dùng **Bash trên Linux**; điều chỉnh lệnh kích hoạt môi trường và đường dẫn trên hệ điều hành khác.

### 1. Lấy mã nguồn

~~~bash
git clone https://github.com/havanphong784/kaishi.git
cd kaishi
~~~

Nếu đã có bản clone, chuyển tới thư mục đó và cập nhật mã nguồn trước khi làm tiếp. Các đường dẫn tương đối bên dưới đều tính từ thư mục gốc repo.

### 2. Tải dữ liệu từ release

~~~bash
mkdir -p dist
gh release download vi-ja-typing-v1.0.0 \
  --repo havanphong784/kaishi \
  --pattern '*.apkg'
gh release download vi-ja-typing-v1.0.0 \
  --repo havanphong784/kaishi \
  --pattern sha256sums.txt \
  --dir dist
sha256sum --check dist/sha256sums.txt
~~~

Sau bước này, hai tệp sau phải nằm ở thư mục gốc:

- `Kaishi.1.5k.v2.4.3.apkg`: nguồn để dựng mới; trình kiểm tra dữ liệu cũng đọc từ đường dẫn này.
- `kaishi.apkg`: bản nhập từ đã phát hành, làm đầu vào khi cập nhật giao diện hoặc đối chiếu.

Nếu không dùng `gh`, tải hai gói và `sha256sums.txt` từ [trang release](https://github.com/havanphong784/kaishi/releases/tag/vi-ja-typing-v1.0.0), rồi đặt chúng theo các đường dẫn trên. Lệnh kiểm tra checksum giả định tệp checksum ở `dist/sha256sums.txt`.

Các lệnh tải dành cho bản clone chưa có tệp cùng tên. Nếu đã có dữ liệu, giữ bản sao và tải vào nơi khác để so sánh; không ghi đè gói đã tùy chỉnh chỉ để chạy lại hướng dẫn.

### 3. Chọn môi trường Python

**Cách A — môi trường riêng:** ví dụ với Python 3.13 và cùng phiên bản Anki đã dùng để kiểm tra:

~~~bash
python3.13 -m venv dist/venv
source dist/venv/bin/activate
python -m pip install 'anki==26.9.4' 'aqt==26.9.4'
python -c "from anki.collection import Collection; from aqt.sound import av_refs_to_play_icons; print('Anki imports OK')"
~~~

Package `aqt` kéo theo các thư viện Qt; bước cài đặt có thể tải nhiều dữ liệu. Môi trường riêng này không cần mở giao diện Anki.

**Cách B — dùng Python đi kèm Anki:** trên máy đã tạo bản phát hành, lệnh tương ứng là:

~~~bash
PYTHONPATH=/usr/local/share/anki/app_packages \
  /usr/local/share/anki/python/bin/python scripts/build_typing_deck.py --help
~~~

Chỉ dùng đường dẫn trên nếu chúng tồn tại trên máy bạn. Không trộn Python hệ thống với package của một bản Anki khác. Với cách B, thay tiền tố `python` trong các lệnh dựng/kiểm tra bên dưới bằng tiền tố `PYTHONPATH=… /đường/dẫn/python` tương ứng.

## Dựng bộ thẻ mới

Sau khi kích hoạt môi trường Python ở cách A:

~~~bash
python scripts/build_typing_deck.py \
  --source Kaishi.1.5k.v2.4.3.apkg \
  --translations translations/vi.tsv \
  --output dist/kaishi-built.apkg
~~~

Đầu ra dùng tên khác bản phát hành để tránh ghi đè. Script từ chối nếu tệp đầu ra đã tồn tại hoặc trùng với nguồn. Kết quả lệnh là JSON có đường dẫn, dung lượng, SHA-256, số note/thẻ và tên deck.

Quy trình dựng:

1. Import nguồn vào collection tạm.
2. Kiểm tra bảng dịch khớp đúng 1.500 từ theo cặp **Word + Sentence**.
3. Sao chép các trường nguồn, thêm nghĩa Việt và mẫu thẻ nhập từ.
4. Tạo GUID riêng từ GUID gốc và phiên bản định dạng; gán thứ tự mới theo nguồn.
5. Loại thẻ gốc khỏi collection tạm và export đúng 1.500 thẻ cùng media, không kèm lịch học.

Deck tạo ra: **Kaishi 1.5k - Việt → Nhật (Nhập từ)**. Note type: **Kaishi Việt → Nhật - Nhập từ v1**.

**Đây là dựng mới, không phải quy trình bảo toàn đầy đủ định danh của gói đang học.** GUID được tính ổn định từ nguồn, nhưng note type và ID nội bộ được tạo trong collection mới. Nếu chỉ thay giao diện cho người đã import bản nhập từ, dùng chế độ bên dưới.

## Cập nhật giao diện của gói hiện có

Sửa ba tệp trong `templates/vi-ja-typing/`, sau đó lấy **gói nhập từ hiện có** làm đầu vào:

~~~bash
python scripts/build_typing_deck.py \
  --refresh-design kaishi.apkg \
  --output dist/kaishi-redesigned.apkg
~~~

Chế độ này chỉ thay template mặt trước, mặt sau và CSS của note type trong gói. Nó giữ ID note type, ID/GUID note, ID thẻ và các trường dữ liệu; không áp dụng những thay đổi mới trong TSV. Gói xuất không chứa lịch ôn cá nhân.

Kiểm tra bản mới và khả năng cập nhật từ gói cũ:

~~~bash
python scripts/validate_typing_deck.py \
  --package dist/kaishi-redesigned.apkg \
  --previous kaishi.apkg
~~~

Chỉ sau khi đạt kiểm tra mới import gói mới vào Anki. Khi cập nhật deck đang học, **không xóa deck cũ**; sao lưu trước và import lại gói cập nhật. Việc giữ lịch ôn đã được kiểm tra cho luồng cập nhật cùng định danh này, không phải cho mọi thay đổi cấu trúc hay mọi bản dựng mới.

## Sửa template và bản dịch

### Template

| Tệp | Nội dung nên sửa |
| --- | --- |
| `templates/vi-ja-typing/front.html` | Nghĩa Việt, ô nhập, gợi ý và ghi nhận câu trả lời. |
| `templates/vi-ja-typing/back.html` | Đáp án, so khớp kana/kanji, hình, câu ví dụ và âm thanh. |
| `templates/vi-ja-typing/style.css` | Font, kích thước, khoảng cách, màu sáng/tối và bố cục màn hình nhỏ. |

Giữ `{{type:Word}}` để Anki tạo ô nhập/đối chiếu gốc. Giữ trường **Study Key** và cơ chế kiểm tra khóa giữa hai mặt để tránh dùng nhầm câu trả lời của thẻ trước. Hình mặt sau đang nằm trực tiếp trong `.kaishi-picture`, không nằm trong phần đóng/mở.

Nếu đổi hành vi hiển thị có chủ đích, cập nhật cả các kiểm tra tương ứng trong `scripts/validate_typing_ui.cjs`; bộ kiểm tra hiện đang xác nhận hình luôn hiện, không có chú thích thừa và cách đối chiếu của bản đang phát hành.

### Bảng dịch

`translations/vi.tsv` dùng UTF-8, phân tách bằng ký tự tab và có đúng bốn cột theo thứ tự:

| Cột | Vai trò |
| --- | --- |
| `Word` | Khóa từ Nhật gốc; không sửa. |
| `Sentence` | Khóa câu Nhật gốc, có thể có HTML; không sửa hoặc bỏ HTML. |
| `Word Meaning (VI)` | Nghĩa từ tiếng Việt. |
| `Sentence Meaning (VI)` | Nghĩa câu tiếng Việt. |

- Giữ đủ **1.500 bản ghi**, không để trống nghĩa, không tạo cặp Word + Sentence trùng nhau.
- Một số ô có xuống dòng; số dòng vật lý của tệp có thể lớn hơn 1.501. Hãy dùng trình đọc CSV/TSV có hỗ trợ ô được đặt trong dấu nháy, thay vì đếm dòng để suy ra số từ.
- Ưu tiên nghĩa đúng ngữ cảnh câu, dịch tự nhiên và giữ phạm vi nghĩa của dữ liệu nguồn. Không tự thêm thông tin không có căn cứ.
- Khi dùng Python để ghi TSV, dùng `csv.DictWriter` với `delimiter="\t"` và mở tệp với `newline=""` để giữ đúng quy tắc trích dẫn.

Sửa TSV chỉ ảnh hưởng gói **dựng mới** bằng `--source` và `--translations`. Chế độ `--refresh-design` giữ nguyên trường dữ liệu. Việc cập nhật bản dịch hàng loạt trên deck đang học mà vẫn giữ mọi ID chưa có lệnh riêng trong repo; không dùng cập nhật giao diện để kỳ vọng thay nội dung.

## Kiểm tra dữ liệu

Kiểm tra gói phát hành:

~~~bash
python scripts/validate_typing_deck.py --package kaishi.apkg
~~~

Kiểm tra gói vừa dựng mới:

~~~bash
python scripts/validate_typing_deck.py --package dist/kaishi-built.apkg
~~~

Trình kiểm tra luôn đọc nguồn `Kaishi.1.5k.v2.4.3.apkg` ở gốc repo và bảng `translations/vi.tsv`. Nếu đang sửa bản dịch, bảng này phải là bản đã dùng để dựng gói được kiểm tra.

Các kiểm tra chính:

- Chính xác 1.500 note/thẻ, mỗi thẻ render được và chưa có lịch sử ôn trong gói.
- Đúng tên deck/note type, thứ tự, nội dung gốc và nghĩa Việt.
- So khớp nội dung media với nguồn và kiểm tra tính toàn vẹn SQLite.
- Import cùng bộ gốc không thay note/thẻ gốc; import lặp lại không thêm bản trùng.
- Nếu có `--previous`: so sánh ID/nội dung, giả lập thẻ đã học và kiểm tra lịch ôn còn nguyên sau cập nhật.

Script dựng và kiểm tra dùng **collection tạm**, không mở hay sửa profile Anki cá nhân. Script kiểm tra **không** phải công cụ sửa hoặc tự thay gói phát hành.

## Kiểm tra giao diện

Chạy kiểm tra dữ liệu trước. Bước đó tạo dữ liệu mẫu cho kiểm tra giao diện; khi kiểm tra bản mới, dùng `--package` trỏ tới đúng gói mới.

### Chuẩn bị Playwright

~~~bash
npm install --prefix dist/ui-tools --no-save --no-package-lock playwright@1.62.1
~~~

Script mặc định dùng Chromium ở `/usr/bin/chromium`. Nếu máy có Chromium tại đường dẫn này:

~~~bash
NODE_PATH="$PWD/dist/ui-tools/node_modules" \
  node scripts/validate_typing_ui.cjs
~~~

Nếu không có Chromium hệ thống, có thể tải browser đi kèm Playwright rồi chỉ rõ đường dẫn:

~~~bash
./dist/ui-tools/node_modules/.bin/playwright install chromium
chromium_path="$(node -p "require('./dist/ui-tools/node_modules/playwright').chromium.executablePath()")"
NODE_PATH="$PWD/dist/ui-tools/node_modules" \
PLAYWRIGHT_CHROMIUM_PATH="$chromium_path" \
  node scripts/validate_typing_ui.cjs
~~~

Browser vẫn cần các thư viện hệ thống phù hợp trên Linux. Biến `PLAYWRIGHT_CHROMIUM_PATH` phải trỏ tới tệp thực thi có thể chạy trên máy của bạn; việc tải browser không tự thay cấu hình Anki.

### Kết quả

Bản hiện tại có **31 kiểm tra giao diện**: nhập kana/kanji, chuẩn hóa Unicode, đáp án sai/trống, fallback từ đối chiếu gốc, sự kiện IME, gợi ý, không dùng nhầm đáp án cũ, ảnh luôn hiện, sáng/tối và chiều rộng 320/760 px.

Tệp sinh ra nằm trong `dist/kaishi-qa/`:

| Tệp | Nội dung |
| --- | --- |
| `validation.json` | Kết quả kiểm tra dữ liệu. |
| `ui-validation.json` | Kết quả kiểm tra giao diện. |
| `front.html`, `fixtures.json`, ảnh media mẫu | Dữ liệu dùng cho kiểm tra trình duyệt. |
| `front.png`, `back.png`, `mobile-dark.png` | Ảnh chụp để xem lại bố cục. |

Mở ảnh để kiểm tra thêm chữ bị cắt, hình, độ tương phản và bố cục. Các kiểm tra sự kiện IME trong Chromium không chứng minh mọi bộ gõ trên thiết bị thật đều hoạt động giống nhau. AnkiDroid và AnkiMobile chưa được kiểm thử trực tiếp trong đợt này.

## Quản lý tệp và đóng góp

- Giữ nguyên gói nguồn và gói đang dùng; dựng ra tên mới trong `dist/` rồi kiểm tra trước khi thay thế hay import.
- `*.apkg`, `dist/`, cache Python và thư mục worktree được bỏ qua bởi Git. Không đưa gói lớn, môi trường ảo hoặc bản sao lưu cá nhân vào commit.
- Gói APKG của bản phát hành nằm trong **GitHub Releases**. Không cần cấu hình Git LFS để lấy mã nguồn hoặc học bộ thẻ.
- Ảnh minh họa trong README được lưu riêng tại `docs/images/`. Nếu đổi giao diện và phát hành bản mới, cập nhật ảnh, tài liệu và đường dẫn tải để chúng mô tả cùng một bản.
- Khi báo lỗi, ghi rõ phiên bản ứng dụng, hệ điều hành, thiết bị, từ đang học, thao tác gây lỗi và ảnh nếu có. Với lỗi nghĩa Việt, kèm câu Nhật và đề xuất sửa.

Nguồn và ghi công của dữ liệu nền được giữ trong [README gốc](docs/README.upstream.md#credits). Các giới hạn khi học và cách cập nhật trong Anki nằm ở [README chính](README.md).
