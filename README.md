# Du_an_ca_nhan

# 🧠 DỰ ÁN GAME LẬT THẺ GHI NHỚ (MEMORY GAME)

## 1. Giới thiệu dự án

Memory Game là trò chơi lật thẻ ghi nhớ được xây dựng bằng ngôn ngữ lập trình Python và thư viện Tkinter.

Trò chơi có bàn chơi gồm 36 thẻ được sắp xếp theo dạng ma trận 6×6. Mỗi biểu tượng xuất hiện hai lần. Người chơi cần lật hai thẻ trong mỗi lượt để tìm ra các cặp thẻ có biểu tượng giống nhau.

Mục tiêu của trò chơi là tìm được tất cả các cặp thẻ trong giới hạn 150 lượt lật.

## 2. Mục tiêu thực hiện

- Vận dụng kiến thức Python để xây dựng một chương trình hoàn chỉnh.
- Làm quen với lập trình giao diện đồ họa bằng thư viện Tkinter.
- Sử dụng các cấu trúc dữ liệu và thuật toán cơ bản.
- Xây dựng trò chơi có khả năng tương tác với người dùng.

## 3. Công nghệ sử dụng

| Công nghệ | Vai trò                   |
| --------- | ------------------------- |
| Python    | Ngôn ngữ lập trình chính  |
| Tkinter   | Xây dựng giao diện đồ họa |
| Random    | Xáo trộn vị trí các thẻ   |
| Colorsys  | Tạo màu sắc cho các thẻ   |

## 4. Các chức năng chính

- **Hiển thị bàn chơi:** Tạo bàn chơi gồm 36 thẻ, được bố trí thành 6 hàng và 6 cột.
- **Xáo trộn thẻ:** Các biểu tượng được sắp xếp ngẫu nhiên mỗi khi bắt đầu trò chơi mới.
- **Lật thẻ:** Người chơi có thể nhấn vào thẻ để hiển thị biểu tượng bên trong.
- **Kiểm tra cặp thẻ:** Chương trình tự động kiểm tra hai thẻ vừa lật có giống nhau hay không.
- **Quản lý lượt chơi:** Người chơi có tối đa 150 lượt lật.
- **Thông báo kết quả:** Hiển thị thông báo khi người chơi chiến thắng hoặc hết lượt.
- **Chơi lại:** Cho phép bắt đầu một ván mới.

## 5. Cấu trúc thư mục

```text
Memory-Game-Tkinter/
│
├── memory_game.py
├── README.md
└── docs/
```

Trong đó:

- `memory_game.py`: File mã nguồn chính của trò chơi.
- `README.md`: Tài liệu giới thiệu và hướng dẫn sử dụng dự án.
- `docs/`: Thư mục lưu báo cáo dự án.

## 6. Hướng dẫn cài đặt và chạy chương trình

**Bước 1:** Cài đặt Python trên máy tính.

**Bước 2:** Tải mã nguồn dự án về máy tính.

**Bước 3:** Mở Terminal hoặc Command Prompt tại thư mục chứa file mã nguồn.

**Bước 4:** Chạy chương trình bằng lệnh:

```bash
python memory_game.py
```

Sau khi chạy lệnh, giao diện trò chơi sẽ được hiển thị.

## 7. Kết quả đạt được

Dự án đã xây dựng được một trò chơi lật thẻ ghi nhớ với giao diện đồ họa trực quan. Người chơi có thể tương tác trực tiếp với các thẻ, theo dõi số lượt còn lại và nhận thông báo kết quả sau mỗi ván chơi.

Thông qua dự án, người thực hiện có cơ hội vận dụng kiến thức Python, tìm hiểu cách xây dựng giao diện bằng Tkinter và rèn luyện tư duy giải quyết vấn đề trong lập trình.

## 8. Hướng phát triển

Trong tương lai, trò chơi có thể được cải tiến bằng một số chức năng:

- Bổ sung nhiều mức độ khó khác nhau.
- Thêm bộ đếm thời gian.
- Lưu lại điểm số và thành tích của người chơi.
- Bổ sung hiệu ứng âm thanh và hình ảnh.
- Cải thiện giao diện để trò chơi sinh động hơn.
