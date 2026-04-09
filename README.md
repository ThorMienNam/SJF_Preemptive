# Thuật Toán SJF Preemptive (Shortest Job First - Ưu Tiên Công Việc Ngắn Nhất)

## 📋 Mục Lục
- [Giới Thiệu](#giới-thiệu)
- [Khái Niệm Cơ Bản](#khái-niệm-cơ-bản)
- [Đặc Điểm Của Thuật Toán](#đặc-điểm-của-thuật-toán)
- [Cách Hoạt Động](#cách-hoạt-động)
- [Ví Dụ Thực Tế](#ví-dụ-thực-tế)
- [Công Thức Tính Toán](#công-thức-tính-toán)
- [Ưu Điểm & Nhược Điểm](#ưu-điểm--nhược-điểm)
- [Độ Phức Tạp](#độ-phức-tạp)
- [Ứng Dụng](#ứng-dụng)

---

## Giới Thiệu

**SJF Preemptive** (hay còn gọi là **SRTF - Shortest Remaining Time First**) là một thuật toán lập lịch CPU trong hệ điều hành. Đây là phiên bản có thể bị gián đoạn (preemptive) của thuật toán SJF (Shortest Job First).

Thuật toán này được sử dụng để xác định thứ tự thực thi các tiến trình nhằm tối ưu hóa hiệu suất của hệ thống.

---

## Khái Niệm Cơ Bản

### Các Thuộc Tính Của Tiến Trình:

| Thuộc Tính | Ký Hiệu | Ý Nghĩa |
|-----------|---------|--------|
| **Process ID** | PID | Mã định danh của tiến trình |
| **Arrival Time** | AT | Thời điểm tiến trình đến hàng chờ |
| **Burst Time** | BT | Thời gian CPU cần thiết để thực thi |
| **Remaining Time** | RT | Thời gian còn lại chưa thực thi |
| **Completion Time** | CT | Thời điểm tiến trình hoàn thành |
| **Turnaround Time** | TAT | Thời gian từ khi đến đến khi hoàn thành |
| **Waiting Time** | WT | Thời gian chờ trong hàng đợi |

### Công Thức:
```
Turnaround Time (TAT) = Completion Time - Arrival Time
Waiting Time (WT) = Turnaround Time - Burst Time
```

---

## Đặc Điểm Của Thuật Toán

### ✅ Đặc Điểm Chính:

1. **Preemptive (Có thể bị gián đoạn)**
   - Một tiến trình đang chạy có thể bị dừng lại
   - Nếu một tiến trình mới đến có thời gian còn lại ngắn hơn

2. **Ưu Tiên Dựa Trên Thời Gian**
   - Luôn chọn tiến trình có thời gian remaining time ngắn nhất
   - Tối ưu hóa average waiting time

3. **Động (Dynamic)**
   - Quyết định bị gián đoạn được đánh giá lại tại mỗi unit time

---

## Cách Hoạt Động

### Thuật Toán Chi Tiết:

```
Bước 1: Sắp xếp tất cả tiến trình theo Arrival Time (tăng dần)

Bước 2: Khởi tạo
  - current_time = 0
  - ready_queue = []
  - current_process = None

Bước 3: Lặp trong khi có tiến trình chưa hoàn thành:
  
  a) Thêm tất cả tiến trình đã đến vào ready_queue
     Điều kiện: arrival_time <= current_time
  
  b) Nếu không có tiến trình đang chạy:
     - Chọn tiến trình có remaining_time ngắn nhất từ ready_queue
     - Bắt đầu thực thi nó
  
  c) Giảm remaining_time của tiến trình hiện tại đi 1
  
  d) Tăng current_time thêm 1
  
  e) Kiểm tra preemption:
     - Nếu tiến trình mới đến có remaining_time < tiến trình hiện tại
     - Thì dừng tiến trình hiện tại, thực thi tiến trình mới
  
  f) Nếu tiến trình hoàn thành:
     - Ghi lại completion_time
     - Chuyển sang tiến trình tiếp theo

Bước 4: Tính toán các chỉ số
  - Turnaround Time
  - Waiting Time
```

---

## Ví Dụ Thực Tế

### Dữ Liệu Đầu Vào:

| PID | Arrival Time | Burst Time |
|-----|--------------|-----------|
| P1  | 0            | 8         |
| P2  | 1            | 4         |
| P3  | 2            | 2         |
| P4  | 3            | 1         |

### Quá Trình Thực Thi:

```
Time: 0   1   2   3   4   5   6   7   8   9   10  11  12  13  14  15
Proc: P1  P1  P3  P3  P4  P2  P2  P2  P2  P1  P1  P1  P1  P1  P1  
```

### Biểu Đồ Gantt:
```
|--P1--|--P3--|P4|--P2--| P1.............|
0     2   4   5  6     10              15
```

### Kết Quả:

| PID | AT | BT | CT | TAT | WT |
|-----|----|----|----|----|-----|
| P1  | 0  | 8  | 15 | 15 | 7   |
| P2  | 1  | 4  | 10 | 9  | 5   |
| P3  | 2  | 2  | 4  | 2  | 0   |
| P4  | 3  | 1  | 5  | 2  | 1   |

### Thống Kê:
- **Average Waiting Time** = (7 + 5 + 0 + 1) / 4 = **3.25**
- **Average Turnaround Time** = (15 + 9 + 2 + 2) / 4 = **7**

---

## Công Thức Tính Toán

### 1. Thời Gian Xoay Vòng (Turnaround Time)
```
TAT = CT - AT
```

### 2. Thời Gian Chờ (Waiting Time)
```
WT = TAT - BT
```

### 3. Trung Bình Thời Gian Chờ
```
Average WT = Σ(WT) / số tiến trình
```

### 4. Trung Bình Thời Gian Xoay Vòng
```
Average TAT = Σ(TAT) / số tiến trình
```

### 5. Thời Gian Phản Ứng (Response Time)
```
Response Time = Thời điểm lần đầu được thực thi - AT
```

---

## Ưu Điểm & Nhược Điểm

### ✅ Ưu Điểm:

| Ưu Điểm | Mô Tả |
|--------|-------|
| **Minimum Average WT** | Giảm thiểu thời gian chờ trung bình |
| **Optimal** | Giải pháp tối ưu cho non-preemptive scheduling |
| **Fair** | Các tiến trình ngắn không phải chờ lâu |
| **Response Time Tốt** | Tiến trình nhỏ được phản hồi nhanh |

### ❌ Nhược Điểm:

| Nhược Điểm | Mô Tả |
|---------|-------|
| **Starvation** | Tiến trình dài có thể bị chờ vô tận |
| **Overhead** | Chi phí context switch cao (preemptive) |
| **Burst Time Unknown** | Khó dự đoán thời gian burst thực tế |
| **Not Prioritized** | Không xem xét độ quan trọng của tiến trình |
| **Overhead Cao** | Frequent preemption dẫn đến overhead cao |

---

## Độ Phức Tạp

### Độ Phức Tạp Thời Gian:
- **Trực tiếp**: O(n²) - n là số tiến trình
- **Với Priority Queue**: O(n log n)

### Độ Phức Tạp Không Gian:
- O(n) - lưu trữ thông tin tiến trình

### Chi Tiết:

```
Sắp xếp: O(n log n)
Vòng lặp chính: O(Σ BT) - tổng burst time
Mỗi lần lặp: O(n) - tìm min remaining time
Tổng: O(Σ BT × n)
```

---

## Ứng Dụng

### 🎯 Nơi Sử Dụng:

1. **Hệ Điều Hành**
   - CPU Scheduling
   - Process Management

2. **Máy Tính Thực Tế**
   - Multi-tasking Systems
   - Time-sharing Systems

3. **Simulation & Modeling**
   - System Performance Analysis
   - Capacity Planning

4. **Các Bài Toán Tối Ưu**
   - Job Scheduling
   - Task Scheduling

---

## Tài Liệu Tham Khảo

- Abraham Silberschatz, Peter B. Galvin - "Operating System Concepts"
- Andrew S. Tanenbaum - "Modern Operating Systems"
- CPU Scheduling Algorithms Documentation

---

**Cập nhật lần cuối**: April 2026

