import os
import joblib
import numpy as np
import time
import datetime

# ==========================================
# 1. CẤU HÌNH ĐƯỜNG DẪN HỆ THỐNG
# ==========================================
# Lấy đường dẫn thư mục hiện tại của file ids_deploy.py (thư mục src)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Đường dẫn đến các file đã lưu ở Bước 3 & 5
# (Dùng os.path.join để tự động tương thích Windows/Linux)
MODEL_PATH = os.path.join(BASE_DIR, '..', 'models', 'random_forest_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, '..', 'models', 'scaler.pkl')
LE_PATH = os.path.join(BASE_DIR, '..', 'models', 'label_encoder.pkl')
LOG_PATH = os.path.join(BASE_DIR, '..', 'alerts.log')

# ==========================================
# 2. KHỞI TẠO HỆ THỐNG
# ==========================================
print("--- [HỆ THỐNG IDS] Đang khởi động... ---")

try:
    # Nạp "bộ não" của hệ thống
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    label_encoder = joblib.load(LE_PATH)
    print("✅ Đã nạp Model và các tham số thành công!")
except FileNotFoundError as e:
    print(f"❌ LỖI: Không tìm thấy file mô hình tại {MODEL_PATH}")
    print("Vui lòng đảm bảo bạn đã hoàn thành Bước 5 và lưu model vào thư mục models/.")
    exit()

# ==========================================
# 3. CÁC HÀM XỬ LÝ CHÍNH
# ==========================================

def generate_suricata_alert(prediction_label, flow_details):
    """
    Tạo log cảnh báo định dạng chuẩn Suricata.
    Ví dụ: [ALERT] 05/02/2026-10:30:00 - Suspicious traffic detected: DDoS. Destination Port: 80
    """
    timestamp = datetime.datetime.now().strftime('%m/%d/%Y-%H:%M:%S')
    dest_port = int(flow_details[0]) # Giả sử Destination Port là cột đầu tiên
    
    alert_msg = f"[ALERT] {timestamp} - Suspicious traffic detected: {prediction_label}. Destination Port: {dest_port}"
    return alert_msg

def process_and_predict(raw_flow):
    """
    Tiền xử lý dữ liệu thô và đưa ra dự đoán.
    """
    # Chuyển dữ liệu về mảng numpy và chuẩn hóa bằng Scaler đã học
    flow_array = np.array(raw_flow).reshape(1, -1)
    flow_scaled = scaler.transform(flow_array)
    
    # Dự đoán nhãn
    pred_idx = model.predict(flow_scaled)[0]
    pred_label = label_encoder.inverse_transform([pred_idx])[0]
    
    return pred_label

# ==========================================
# 4. GIẢ LẬP GIÁM SÁT THỜI GIAN THỰC
# ==========================================

# Ví dụ dữ liệu thô giả lập của một cuộc tấn công (18 đặc trưng bạn đã chọn)
# Cột 0: Destination Port, Cột 1: Flow Duration, ...
example_flows = [
    [80, 1500, 10, 8, 2000, 1500, 200, 180, 1200.5, 12.5, 150.0, 45.2, 0, 1, 0, 0, 1, 0], # Giả lập 1
    [443, 500, 2, 2, 100, 100, 50, 50, 400.0, 4.0, 50.0, 10.0, 0, 0, 0, 0, 0, 0],       # Giả lập 2
]

print("\n--- [GIÁM SÁT] Bắt đầu quét lưu lượng mạng... ---\n")

for i, flow in enumerate(example_flows):
    print(f"[*] Đang phân tích Flow #{i+1}...")
    
    # Dự đoán
    result = process_and_predict(flow)
    
    # Nếu kết quả khác 'BENIGN', bắn cảnh báo
    if result != 'BENIGN':
        alert = generate_suricata_alert(result, flow)
        print(f"\033[91m{alert}\033[0m") # In màu đỏ cho cảnh báo
        
        # Ghi log vào file alerts.log
        with open(LOG_PATH, 'a', encoding='utf-8') as f:
            f.write(alert + '\n')
    else:
        print(f"[OK] {datetime.datetime.now().strftime('%H:%M:%S')} - Traffic sạch (BENIGN)")
    
    time.sleep(1) # Giả lập độ trễ nhận gói tin

print("\n--- [HOÀN TẤT] Kiểm tra file alerts.log để xem chi tiết. ---")