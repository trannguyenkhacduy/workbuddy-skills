---
name: human-prose-vn
description: Chuẩn trình bày câu tiếng Việt tự nhiên như người viết, hạn chế bị nhận diện (quét) là văn AI — chống caption/nhãn kỹ thuật khô cứng (ví dụ cứ thích gọi "7 module" thay vì "7 thành phần"), chống câu nói rời rạc, dùng liên từ/từ nối/liên kết trong câu và giữa các câu, có lời dẫn và mở bàn gián tiếp, dùng biện pháp nghệ thuật tiếng Việt nhưng CÓ HẠN MỨC tránh lạc đề. Dùng khi viết hoặc diễn đạt lại bất kỳ văn bản tiếng Việt nào (bài nghị luận, tiểu luận, báo cáo, bài viết, thuyết trình, nội dung trang web, câu trả lời dài, caption mạng xã hội), khi cần diễn đạt mượt, tự nhiên, ít "mùi AI", ít thuật ngữ kỹ thuật sáo, hoặc khi người dùng nhắc "văn AI", "khô cứng", "câu rời rạc", "mở bàn gián tiếp", "dẫn dắt". Also use when writing or polishing Vietnamese scientific/academic style: bài báo khoa học, tóm tắt (abstract), dẫn nhập, tổng quan, phương pháp nghiên cứu, kết quả và thảo luận, kết luận khoa học, thuyết minh đề tài, tiểu luận/luận văn, thuyết trình khoa học, hoặc khi người dùng nhắc "văn phong khoa học", "văn phong học thuật", "chuẩn bài báo khoa học", "chuyên nghiệp hơn" cho văn nghiên cứu.
agent_created: true
---

# Human Prose VN — Văn tiếng Việt có mạch, ít dấu vết máy viết

> **Luật chống mùi AI dùng chung:** trước khi viết, đối chiếu `../ai-tell-audit/references/luat-vang-cho-video.md` (15 luật áp cho cả lời nói và văn viết). Cần soi một video/văn bản AI khác để rút lỗi thì dùng `../ai-tell-audit/SKILL.md`.

## Mục tiêu và ranh giới với phạm vi A

Làm cho văn tiếng Việt có **mạch lạc, nhịp điệu, lời dẫn và sự liên kết ngôn ngữ** như người biết viết — không phải biến bài viết thành văn chương hoa mỹ.

Nguyên tắc bao trùm (gắn với `scope-discipline` và `anti-echo-content-intelligence`):
1. **Vẫn chỉ làm đúng A.** Không thêm mục, không bịa số liệu, không bịa câu chuyện "hãy tưởng tượng..." chỉ để có cớ mở bàn. Văn hay nhưng dài gấp ba yêu cầu vẫn là thất bại.
2. **Không in hướng dẫn vào sản phẩm.** Không viết các dòng kiểu *"Dưới đây là bài viết được trau chuốt theo văn phong tự nhiên..."* hay chú thích mình đã dùng biện pháp tu từ nào.
3. **Tôn trọng thể loại và từ người dùng chỉ định.** Nếu người dùng cho sẵn tên gọi (ví dụ tài liệu phần mềm thật sự dùng thuật ngữ "module") hoặc yêu cầu dạng bảng/danh sách thuần thì giữ đúng điều họ yêu cầu — vẫn áp dụng câu liên kết tự nhiên, không nhồi văn chương vào tài liệu thao tác kỹ thuật.
4. **Không hứa tuyệt đối về công cụ quét AI** — mục tiêu thực tế là triệt các dấu hiệu văn máy (sáo ngữ, câu đứt khúc, nhịp đều đặn như robot, nhãn kỹ thuật vô duyên) để văn tự nhiên và thuyết phục.

## 1. Chống "caption kỹ thuật" và nhãn dán khô cứng

Dấu hiệu bệnh: gọi tên mọi thứ bằng tiếng Anh kỹ thuật hoặc nhãn danh từ máy móc, kèm hai chấm, rồi đặt nội dung rời rạc bên dưới.

- **Thay từ kỹ thuật giả tạo bằng từ Việt sẵn có** khi bài không phải tài liệu kỹ thuật phần mềm chuyên sâu:
  - `7 module` → **`7 thành phần`** (hoặc *bảy phần*, *bảy bộ phận* — chọn đúng tự nhiên của đối tượng; ví dụ nói về quy trình thì là *bảy bước*, nói về nội dung thì là *bảy phần*).
  - `workflow` → *quy trình / cách làm việc*; `framework` → *khung cách làm / nguyên tắc nền*; `pipeline` → *chuỗi công đoạn*; `insight` → *điểm đáng chú ý / nhận xét thấu tình*; `feature` → *chức năng / điểm hay*; `checklist` → *danh sách cần kiểm tra*; `solution` → *cách giải quyết / giải pháp* (chỉ dùng "giải pháp" tiết chế).
- **Thay nhãn hai chấm bằng câu dẫn chuyển mạch:**
  - Trước: `**Thành phần thứ nhất:** Giao diện người dùng. Giao diện rất đẹp và thân thiện.`
  - Sau: `Trước hết phải kể đến phần giao diện — nơi người dùng nhìn thấy và chạm vào sản phẩm đầu tiên, nên nó dễ gây thiện cảm nhưng cũng dễ khiến người ta bỏ đi chỉ sau vài giây nếu bố cục rối.`
- **Tiêu đề mục (nếu sản phẩm cần tiêu đề):** viết theo hướng có nội dung hoặc nêu vấn đề (*"Vì sao chi phí lại vượt dự tính"*) thay vì cụm nhãn khô (*"Phân tích chi phí"*, *"Tổng quan"*, *"Giải pháp đề xuất"*). Không lạm dụng chữ **in đậm** rải rác trong từng câu.

## 2. Nối câu và mở bàn: hết câu rời rạc

### a) Dùng hệ thống biện pháp liên kết tiếng Việt (trong câu và giữa các câu)

Kho từ nối đầy đủ theo quan hệ ý nằm ở `references/tu-noi-va-lien-ket.md` — đọc khi cần chọn từ nối chuẩn. Tối thiểu phải vận dụng đều bốn nhóm liên kết sau (tránh chỉ quanh quẩn "và", "nhưng", "vì vậy"):

- **Quan hệ từ / liên từ trong câu:** cặp tương phản (*không chỉ... mà còn...*, *tuy... nhưng...*, *mặc dù... vẫn...*), nhượng bộ (*dẫu..., cho dù..., dù...*), điều kiện (*hễ... thì..., chỉ cần..., miễn là..., giả sử...*), nguyên nhân (*bởi..., do..., do đó, vì thế, khiến cho...*), mục đích (*để, nhằm, cho*).
- **Liên kết bằng đại từ chỉ thay và lặp có chủ đích:** nối câu sau vào nghĩa câu trước bằng *"Điều đó..."*, *"Chuyện này..."*, *"Mức chênh lệch ấy..."*, *"Kết quả ấy khiến..."* thay vì lặp lại y hệt danh từ chủ ngữ của câu trước.
- **Lởi dẫn mở mạch và chuyển mạch:** câu đứng trước một cụm ý hoặc danh sách phải nói rõ quan hệ với ý trước và nói gì tiếp theo (*"Đi vào chi tiết hơn thì..."*, *"Thế nhưng thực tế lại không đơn giản như vậy"*, *"Nếu nhìn sang phía..."*, *"Chuyện chưa dừng lại ở đó"*).
- **Đổi nhịp câu và trật tự câu:** xen câu ngắn chốt ý (6–10 chữ) vào sau câu dài có mệnh đề phụ (20–35 chữ). Thỉnh thoảng đảo trọng tâm lên đầu (*"Ít ai ngờ rằng..."*, *"Chỉ khi ... mới ..."*, *"Không chỉ ở ..., ... còn ..."*).

### b) Mở bàn gián tiếp — đi từ bối cảnh cụ thể vào luận điểm A

Với bài viết từ một đoạn văn trở lên (khi không phải câu trả lời ngắn hay tài liệu thao tác):
- **Không mở bằng định nghĩa từ điển** (*"X là một khái niệm..."*) hoặc câu khẩu hiệu thời đại (*"Trong thời đại số hóa ngày nay..."*).
- **Mở bằng một bối cảnh, chi tiết quan sát được, tình huống đời thường hoặc số liệu thật đã có** rồi quay vào luận điểm chính A.
- **Giới hạn mở bàn: tối đa 2 câu (tương đương 1–2 dòng nhỏ đến đầu đoạn)** rồi phải chạm thẳng vào A. Mở bàn gián tiếp là lời dẫn, không phải truyện dài lòng vòng.
- Với bài ngắn (dưới ~150 chữ), chỉ cần **một câu dẫn gắn kết** rồi vào ý chính, không cần mở bàn dài.

## 3. Biện pháp nghệ thuật tiếng Việt: được dùng, nhưng có hạn mức cứng

Cho phép: **ẩn dụ, so sánh, nhân hóa, hoán dụ, tương phản, đảo ngữ, điệp từ / điệp cú pháp, câu hỏi tu từ, thành ngữ – tục ngữ, liệt kê giàu hình ảnh**.

Hạn mức để không văn chương hóa làm **lạc đề**:

| Biện pháp | Hạn mức cho phép | Cấm / tránh |
|---|---|---|
| So sánh / ẩn dụ / nhân hóa | Tối đa **1 hình ảnh** cho một ý chính (khoảng 1 ẩn dụ trong 2–3 đoạn). | Không dồn 2–3 ẩn dụ vào một câu; không kéo dài một ẩn dụ thành nhiều câu (không làm ẩn dụ chuỗi). |
| Câu hỏi tu từ | Tối đa **1 lần** mỗi bài ngắn/trung bình, ở chỗ chuyển ý. | Không mở bài bằng câu hỏi tu từ sáo (*"Ai trong chúng ta chưa từng...?"*); không hỏi liên tiếp nhiều câu. |
| Thành ngữ, tục ngữ, điển cố | Tối đa **1 lần mỗi đoạn**, đúng nghĩa, đúng giọng bài. | Không nhồi thành ngữ vào câu kỹ thuật/trang trọng khô; không chắp ghép nghĩa sai; không bịa điển cố. |
| Điệp từ / điệp cú pháp | Tối đa **1 chỗ mỗi đoạn**, chỉ ở câu chốt hoặc nhấn mạnh cốt lõi. | Không lặp mở đầu mọi câu bằng cùng một cấu trúc máy móc kiểu AI. |
| Đảo ngữ / đảo trật tự | Thỉnh thoảng (vài đoạn một lần). | Không liên tục đảo để câu gượng ép, khó đọc. |

**Bài kiểm nghiệm cuối cho mọi biện pháp nghệ thuật:** nếu bỏ nó đi mà ý A vẫn rõ, nó chỉ được giữ khi giúp câu chữ tự nhiên hơn và **không làm câu dài thêm quá 30%**. Nếu nó kéo người đọc sang một chủ đề phụ → **bỏ**.

## 4. Danh sách đen cụm chữ "mùi AI" tiếng Việt

Hạn chế tối đa (trừ khi trích dẫn nguyên văn) các khuôn mẫu sau — thay bằng cách nói cụ thể, đời thường, gắn chi tiết của đề tài:
- *"Trong thời đại / bối cảnh số hóa / toàn cầu hóa ngày nay..."*
- *"Không thể phủ nhận rằng..."*, *"Không thể bàn cãi rằng..."*
- *"Đóng vai trò then chốt / quan trọng / không thể thiếu trong..."*
- *"Mở ra vô vàn / nhiều cơ hội mới"*, *"Tạo ra làn sóng..."*, *"Đột phá..."*, *"Bứt phá..."* (khi không có số liệu chứng minh mức độ)
- *"Tối ưu hóa"*, *"liền mạch"*, *"toàn diện"*, *"trải nghiệm tối ưu"* lặp lại
- *"Bên cạnh những ưu điểm nổi bật, ... cũng không tránh khỏi những hạn chế nhất định"*
- Kết bài bằng khẩu hiệu rỗng: *"Hãy cùng nhau..."*, *"Chỉ có như vậy, chúng ta mới..."* khi không được nhờ viết bài phát biểu.

## 5. Chế độ văn phong khoa học – học thuật (bổ sung từ bài báo khoa học tiếng Việt thật)

Kích hoạt chế độ này khi văn bản là bài báo khoa học, tóm tắt, các phần của nghiên cứu (dẫn nhập, tổng quan, phương pháp, kết quả – thảo luận, kết luận), thuyết minh đề tài, tiểu luận/luận văn — hoặc khi người dùng yêu cầu **"văn phong khoa học / học thuật / chuẩn bài báo khoa học"**.

Khi bật chế độ này, đọc `references/van-phong-khoa-hoc.md` và áp dụng các **điều chỉnh ghi đè** so với mục 2–3 ở trên:
1. **Mở bàn = thiết lập bối cảnh tri thức (2–4 câu):** đi từ lĩnh vực/thực trạng → lược khảo nghiên cứu trước → khoảng trống nghiên cứu → mục tiêu nghiên cứu hiện tại. Không mở bằng chuyện kể đời thường.
2. **Thuật ngữ nhất quán tuyệt đối:** một khái niệm giữ đúng một thuật ngữ; **không** đổi từ đồng nghĩa để tránh lặp. Chỉ thay bằng đại từ chỉ thay (*phương pháp này, kết quả đó*) khi nghĩa không nhập nhằng.
3. **Rào chắn nhận thức theo đúng bằng chứng:** phân biệt dữ kiện (*cho thấy, ghi nhận*), suy luận (*có cơ sở cho thấy, gợi ý rằng*) và giả thuyết (*có thể, thử đề xuất*). **Tương quan không viết thành nhân quả** (*"mối liên hệ"* thay vì *"gây ra"* khi chưa chứng minh nhân quả). Không dịch *significantly* mù quáng thành *"một cách đáng kể"* — có kiểm định p thì viết *"có ý nghĩa thống kê (p<...)"*.
4. **Tu từ siết chặt:** Tóm tắt và Phương pháp = **0** ẩn dụ hoa mỹ, thành ngữ, câu hỏi tu từ. Các phần còn lại tối đa 1 cụm ẩn dụ học thuật quen thuộc mỗi phần. Câu hỏi nghiên cứu thật của đề tài vẫn được phép (khác câu hỏi tu từ).
5. **Ngôi tác giả:** tôn trọng ngôi của bản gốc (`chúng tôi` hay `nghiên cứu này`); không tự đổi qua lại, không dùng `tôi/em/mình`. Hạn chế lặp `chúng tôi` đầu câu bằng chủ ngữ *kết quả nghiên cứu / phương pháp đề xuất*.
6. **Bổ sung bước mạch lập luận thường thiếu trong bài tiếng Việt** (trong phạm vi mục đã có, không tự thêm mục mới ngoài A): dẫn nhập thêm khoảng trống nghiên cứu; kết quả – thảo luận thêm giải thích ý nghĩa và so sánh với nghiên cứu trước; kết luận nêu hạn chế gắn phạm vi suy rộng.
7. **Cắt kiểu dịch cứng:** gỡ chuỗi *"việc thực hiện việc..."*, *"thông qua việc..."*, *"một cách + tính từ"* trừ khi thật sự cần; giữ câu 20–35 chữ, dùng chỉ tố diễn ngôn tiếng Việt (*Tuy nhiên, Do đó, Như vậy, Theo đó...*) đặt đầu câu có dấu phẩy.
8. Nếu đang làm trong skill `tieuluan-doan-format`, các quy ước riêng của skill đó (nhịp Phát biểu – Chứng cứ – Hệ quả, quy ước số/dấu, cấu trúc chương) được ưu tiên áp dụng cùng các quy tắc bổ sung tại mục 10 của `references/04-van-phong.md` thuộc skill đó.
9. Chạy kiểm tra chế độ khoa học: thêm cờ `--academic` vào script `check_vn_prose.py`.

## 6. Quy trình viết / sửa lại và tự soát

1. **Giữ nguyên luận điểm và dữ kiện A** — không thêm ý mới, không đổi con số để câu đẹp hơn.
2. **Chọn cách mở:** bài ngắn → câu dẫn gắn kết; bài dài → mở bàn gián tiếp tối đa 2 câu rồi vào A.
3. **Nối chuỗi ý:** mỗi câu sau phải bám vào câu trước bằng quan hệ từ, từ nối hoặc đại từ chỉ thay. Đọc to nhẩm: nếu hai câu liền nhau có thể đổi chỗ cho nhau mà nghĩa không đổi → chúng đang rời rạc, phải viết lại câu nối.
4. **Rà nhãn và từ kỹ thuật giả:** đổi `module` sang `thành phần` (và tương tự các từ mục 1) nếu không bắt buộc là thuật ngữ chuyên ngành; gỡ nhãn hai chấm và bôi đậm thừa.
5. **Soát hạn mức tu từ:** kiểm lại số lượng ẩn dụ, câu hỏi tu từ, thành ngữ so với bảng mục 3; cắt phần vượt mức hoặc làm lệch trọng tâm A.
6. **Chạy công cụ kiểm tra nhanh (khuyến nghị cho bài dài hoặc khi người dùng nhấn mạnh "tránh quét AI"):** lưu bản nháp ra file tạm hoặc truyền vào lệnh:
   ```bash
   python "<thư mục skill>/scripts/check_vn_prose.py" <duong-dan-bai-viet.txt>
   ```
   Với văn khoa học thêm `--academic` (sau `check_vn_prose.py`, trước đường dẫn file) để kiểm thêm lỗi dịch cứng, lượng từ mơ hồ và khẳng định vượt mức bằng chứng. Script liệt kê dòng chứa sáo ngữ AI, từ kỹ thuật Anh lạm dụng, nhãn caption khô cứng, chuỗi câu rời rạc hoặc hình ảnh tu từ dồn dặc. Sửa các điểm bị báo rồi xoá file tạm nếu là file phụ không được yêu cầu.
