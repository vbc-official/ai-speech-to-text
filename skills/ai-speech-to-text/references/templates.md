# AI Speech to Text - Bilingual Reference Templates

## 1. English Example: Product Sync Meeting Cleanup (Clean Read)

### Transcript Metadata
- **Mode**: Clean Read (fillers and false starts removed)
- **Language**: English
- **Speakers**: `[Sarah - PM]`, `[David - Eng Lead]`
- **Domain Context**: Cloud infrastructure & release planning

### Raw ASR Input (Sample)
> um okay so sarah here yeah so we need to ship the cooper netties cluster update by friday wait no thursday because of the uh billing api freeze david can you confirm if the cash layer is ready

### Cleaned & Diarized Transcript
```text
[00:00:00] [Sarah - PM]:
Okay, we need to ship the Kubernetes cluster update by Thursday because of the billing API freeze. David, can you confirm if the cache layer is ready?

[00:00:12] [David - Eng Lead]:
The Redis cache layer passed staging tests this morning. We just need [unclear 00:00:18: 20 minutes?] to run the final smoke check before deployment.

[00:00:24] [Sarah - PM]:
Great. Please post the green status in the release channel once the smoke check finishes.
```

### Correction & Flagged Items Log
| Timestamp | Raw ASR Output | Corrected Text | Reason |
| :--- | :--- | :--- | :--- |
| 00:00:03 | `cooper netties` | `Kubernetes` | Phonetic ASR misrecognition |
| 00:00:08 | `cash layer` | `cache layer` | Homophone correction in tech context |
| 00:00:18 | `(inaudible)` | `[unclear 00:00:18: 20 minutes?]` | Flagged for human confirmation |

---

## 2. Vietnamese Example: Hiệu Đính Phỏng Vấn Podcast (Clean Read)

### Thông tin bản ghi
- **Chế độ**: Clean Read (lược bỏ từ đệm `à`, `ừm`, `kiểu như`, giữ nguyên ý nghĩa)
- **Ngôn ngữ**: Tiếng Việt (có thuật ngữ tiếng Anh chuyên ngành)
- **Người nói**: `[Host - Minh]`, `[Khách mời - Lan]`
- **Ngữ cảnh**: Phỏng vấn quy trình sản xuất nội dung số

### Văn bản gỡ băng thô (Đầu vào)
> à chào mọi người thì hôm nay mình có mời chị lan trưởng nhóm côn tên của bên abc đến chia sẻ về việc dùng ây ai để tối ưu ét ô thì chị lan ơi không biết là quy trình bên mình hiện tại đang chạy như thế nào ạ

### Văn bản đã hiệu đính & phân tách người nói
```text
[00:00:00] [Host - Minh]:
Chào mọi người. Hôm nay mình mời chị Lan, Trưởng nhóm Content của ABC, đến chia sẻ về việc ứng dụng AI để tối ưu SEO. Chị Lan ơi, quy trình bên mình hiện tại đang triển khai như thế nào ạ?

[00:00:14] [Khách mời - Lan]:
Chào Minh và các bạn. Thực tế đội ngũ bên chị dùng AI cho khâu nghiên cứu từ khóa và lập dàn ý, còn phần viết sâu vẫn do biên tập viên đảm nhận để giữ đúng giọng văn thương hiệu.

[00:00:29] [Host - Minh]:
Vậy khâu kiểm tra dữ kiện và chỉnh sửa cuối cùng mất khoảng bao lâu ạ?
```

### Nhật ký hiệu đính thuật ngữ & lỗi đồng âm
| Thời gian | Bản gỡ băng thô | Văn bản chuẩn hóa | Ghi chú |
| :--- | :--- | :--- | :--- |
| 00:00:05 | `côn tên` | `Content` | Phiên âm tiếng Anh bị đọc theo âm Việt |
| 00:00:08 | `ây ai` | `AI` | Chuẩn hóa tên công nghệ |
| 00:00:10 | `ét ô` | `SEO` | Chuẩn hóa thuật ngữ viết tắt |
| 00:00:01 | `à... thì...` | *(đã lược bỏ)* | Xử lý theo chế độ Clean Read |
