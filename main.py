from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

print("==================================================")
print("      RIKKEI MEDIA STORAGE SYSTEM REPORT")
print("==================================================")

safe_create_dir("media_vault")

success_count = 0
total_files = len(raw_files)

for file in raw_files:
    filename = file["filename"]
    size_bytes = file["size_bytes"]
    upload_date = file["upload_at"]

    print(f"\n[TỆP TIN: {filename}]")

    parsed_date, is_valid, warning = parse_and_inspect_date(upload_date)

    if not is_valid:
        print(f"- Trạng thái phân loại:  THẤT BẠI ({warning})")
        continue

    blocks = calculate_disk_blocks(size_bytes)

    file_type = "audio" if filename.endswith(".mp3") else "video"

    print(f"- Dung lượng thực tế: {size_bytes:,} Bytes")
    print(f"- Số khối phân vùng (4KB Block): {blocks} Blocks")
    print(f"- Trạng thái phân loại:  HỢP LỆ (Lưu vào thư mục '{file_type}')")

    success_count += 1

print("\n==================================================")
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công.")
print("Hệ thống ổn định.")