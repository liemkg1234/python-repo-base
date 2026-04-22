# 🛒 eBay Aggregator & AI Top-K Selection

Hệ thống gồm 2 bước chính:

1. **Get Tổng Hợp (Multi-query Retrieval)**
   → Lấy danh sách item đa dạng (~100 items) từ eBay API bằng nhiều chiến lược khác nhau.
2. **Get Top-K (AI Selection)**
   → Dùng AI + logic để chọn ra **Top 5 item đại diện nhất** cho người dùng.

---

## ⚙️ 1. Get Tổng Hợp – Multi-query Retrieval

### 🧠 Chiến lược query

| Case            | Mục tiêu                         | Ví dụ Param                                          |
| --------------- | -------------------------------- | ---------------------------------------------------- |
| Giá rẻ nhất     | Entry-level hàng rẻ              | `sort=price`                                         |
| Giá cao nhất    | Bản cao cấp / limited            | `sort=-price`                                        |
| Hàng mới nhất   | Hàng mới đăng, còn hàng          | `sort=newlyListed`                                   |
| Seller uy tín   | Chất lượng cao                   | `filter=feedbackScore:[1000..]`                      |
| Đa dạng region  | Mở rộng khu vực                  | `filter=itemLocationCountry:US,JP,GB`                |
| Đa dạng variant | Lấy nhiều model, dung lượng, màu | `q="iphone 15 pro 128gb"`, `q="iphone 15 pro 256gb"` |


## 🧠 2. Get Top-K – AI Selection

Sau khi có danh sách tổng hợp (~100 items), ta dùng AI để chọn **5 item cuối cùng** đại diện cho mọi tình huống người dùng.

### 🎯 Mục tiêu

Top-5 item phải:

* Phản ánh đúng nhu cầu tìm kiếm của user
* Cân bằng giữa relevance, giá, chất lượng, đa dạng
* Bao phủ các lựa chọn: cao cấp, giá rẻ, hợp lý

---

### 🧩 Các case trong Top-K selection

| # | Case               | Mục tiêu                                  | Ghi chú                                  |
| - | ------------------ | ----------------------------------------- | ---------------------------------------- |
| 1 | **Most Relevant**  | Item sát nhất với query                   | Dựa vào embedding similarity             |
| 2 | **Rerank (AI)**    | LLM sắp xếp lại để tối ưu thứ tự hiển thị | Claude / GPT reranking                   |
| 3 | **Best Value**     | Cân bằng giữa giá & chất lượng            | Giá hợp lý + feedback cao                |
| 4 | **Premium Option** | Hàng cao cấp / bản đắt nhất               | Giá top 5% hoặc bản “Pro/Max”            |
| 5 | **Budget Option**  | Hàng rẻ, đáng tin                         | Condition=Used/Refurbished, feedback tốt |

---
