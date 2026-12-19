import os
import sys
import urllib.request

# ==========================================
# GIAO DIỆN & MÀU SẮC (đồng bộ style nro4.py)
# ==========================================
class C:
    H = '\033[95m'; B = '\033[94m'; CY = '\033[96m'; G = '\033[92m'
    Y = '\033[93m'; R = '\033[91m'; E = '\033[0m'; BOLD = '\033[1m'

def p_h(t): print(f"\n{C.CY}{C.BOLD}=== {t} ==={C.E}")
def p_ok(t): print(f"{C.G}[✓] {t}{C.E}")
def p_err(t): print(f"{C.R}[✗] {t}{C.E}")
def p_info(t): print(f"{C.CY}[i] {t}{C.E}")
def wait(): input(f"\n{C.Y}>>> Bấm Enter để tiếp tục...{C.E}")

# ------------------------------------------------------------------------------
# 1. CẤU HÌNH HỆ THỐNG GITHUB
# ------------------------------------------------------------------------------
BASE_URL = "https://raw.githubusercontent.com/acevnpro/rsv_termux/main/"

# Link APK dùng chung cho nhiều bản (để tiện đổi 1 lần áp dụng cho tất cả)
DEFAULT_APK = "https://drive.google.com/file/d/1K1bwBRhiyNLfEMuOo2Yujs2CGe9yMIip/view?usp=sharing"

# ------------------------------------------------------------------------------
# 2. KHAI BÁO DANH SÁCH PHIÊN BẢN (DỄ DÀNG NHÂN BẢN & SỬA LINK)
# ------------------------------------------------------------------------------
# Mẹo: Để thêm bản mới, bạn chỉ cần copy 1 dòng add_version(...) bên dưới!
# Cú pháp: add_version(ID, "Tên hiển thị", "Tên_File.py", "Link_SRC", "Link_APK")

VERSION_LIST = []

def add_ver(id_key, name, file_name, src_link, apk_link=DEFAULT_APK):
    """Hàm bổ trợ giúp thêm phiên bản nhanh chóng"""
    VERSION_LIST.append({
        "id": str(id_key),
        "name": name,
        "file": file_name,
        "drive_src": src_link,
        "drive_apk": apk_link
    })

# --- DANH SÁCH CÁC PHIÊN BẢN (CHỈNH SỬA TẠI ĐÂY) ---
add_ver(1, "nro1.py (bản free của Tuấn TM)", "nro1.py",
        "https://drive.google.com/file/d/1llh3f5vyu_xksMGZIXsu1cr0axTuUbM1/view?usp=sharing",
        "https://drive.google.com/file/d/1lRH7I86uUlqf3MBtfv8aWwo88Y-ucQrP/view?usp=sharing")

add_ver(2, "nro2.py (đang lỗi nhiệm vụ)", "nro2.py",
        "https://drive.google.com/file/d/1wJzyRhii-rw25482R9gOS20ItqXEs9gQ/view?usp=sharing")

add_ver(3, "nro3.py (dùng ok hơi cũ)", "nro3.py",
        "https://drive.google.com/file/d/1xGDGjNTqZHv9e-i1DOw_4wRiRyQp081M/view")

add_ver(4, "nro4.py (dùng ok mới nhất)", "nro4.py",
        "https://drive.google.com/file/d/1kahsNgga4pH0gzFlMtAbvf45Np82Ex1I/view")

add_ver(5, "nro5.py (lỗi kén client)", "nro5.py",
        "https://drive.google.com/file/d/1u8RRcE-zI1LBd4QcudtjyuYUTxpD5qfP/view?usp=sharing")

add_ver(6, "nso.py ( bản ninja school không có apk - giải nén zip lấy jar)", "nso.py",
        "https://drive.google.com/file/d/1OS85oyU63x8BPL9vfbZp0C2B7I5xpmPc/view?usp=sharing",
        "Không có APK (Chỉ có JAR trong ZIP)")

add_ver(7, "nro4.py (bản mod cắt giảm nhiệm vụ - có thể lỗi)", "nro4.py",
        "https://drive.google.com/file/d/1BA1aH1yxZFnq2h8xi98f18yOhR4r6nYu/view?usp=sharing")

add_ver(8, "avt.py (Avata Tea)", "avt.py",
        "https://drive.google.com/file/d/1VJfaGOgUzBdT5vAOuXDl8QzRSQxQRO3s/view?usp=sharing",
        "https://drive.google.com/file/d/1B9cx3X4gWMOvIWwJPNP18ITr_vyN6blO/view?usp=sharing")

add_ver(9, "nro6.py (là bản nâng cấp của nro4 có panel web của henio)", "nro6.py",
        "https://drive.usercontent.google.com/download?id=1kahsNgga4pH0gzFlMtAbvf45Np82Ex1I&export=download&authuser=0")

add_ver(10, "nro4_v2.py (là bản nro4 có thêm hệ thống taiscale dể chơi online )", "nro4v2.py",
        "https://drive.google.com/file/d/1ljDh5OeSz0VxyeC8qxeuXkZVSc0Ti2ck/view?usp=sharing")



# Ví dụ nhân bản bản 8: Chỉ cần bỏ comment dòng dưới và sửa thông tin
# add_ver(8, "nro6.py (bản thử nghiệm)", "nro6.py", "LINK_DRIVE_SRC_HERE")

# Chuyển đổi sang Dictionary để truy xuất nhanh
VERSIONS = {item["id"]: item for item in VERSION_LIST}

# ------------------------------------------------------------------------------
# 3. MÃ NGUỒN XỬ LÝ (KHÔNG CẦN CHỈNH SỬA PHẦN NÀY)
# ------------------------------------------------------------------------------
def display_drive_links(info):
    p_h(f"LINK DRIVE CHO: {info['name'].upper()}")
    print(f" {C.BOLD}📁 Link Drive SRC :{C.E} {C.CY}{info['drive_src']}{C.E}")
    print(f" {C.BOLD}📱 Link Drive APK :{C.E} {C.CY}{info['drive_apk']}{C.E}")
    print(f"{C.CY}{C.BOLD}=========================================={C.E}")
    p_info("Vui lòng copy đường link trên dán vào trình duyệt để tải SRC / APK.")

def download_and_replace(selected_key):
    info = VERSIONS[selected_key]
    selected_file = info["file"]

    display_drive_links(info)

    confirm = input(f"\n{C.Y}Bạn có muốn tải và cài đặt file Python phiên bản này không? (y/n): {C.E}").strip().lower()
    if confirm != 'y':
        p_err("Đã hủy thao tác ghi đè file.")
        wait()
        return False

    url = BASE_URL + selected_file
    current_script = os.path.realpath(__file__)

    p_info(f"Đang tải {selected_file} từ GitHub (acevnpro/rsv_termux)...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')

        with open(current_script, "w", encoding="utf-8") as f:
            f.write(content)

        p_ok(f"Đã chuyển đổi thành công! 'rsv.py' đã được thay thế bằng '{selected_file}'.")
        os.execv(sys.executable, [sys.executable] + sys.argv)

    except Exception as e:
        p_err(f"Lỗi trong quá trình tải hoặc cập nhật: {e}")
        wait()
        return False

def update_self():
    p_h("CẬP NHẬT RSV.PY")
    p_info(f"Bản cập nhật sẽ được tải trực tiếp từ: {BASE_URL}rsv.py")

    confirm = input(f"\n{C.Y}Bạn có muốn cập nhật rsv.py lên bản mới nhất không? (y/n): {C.E}").strip().lower()
    if confirm != 'y':
        p_err("Đã hủy thao tác cập nhật.")
        wait()
        return

    url = BASE_URL + "rsv.py"
    current_script = os.path.realpath(__file__)

    p_info("Đang tải bản mới nhất của rsv.py từ GitHub (acevnpro/rsv_termux)...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            content = response.read().decode('utf-8')

        with open(current_script, "w", encoding="utf-8") as f:
            f.write(content)

        p_ok("Đã cập nhật 'rsv.py' thành công lên bản mới nhất!")
        os.execv(sys.executable, [sys.executable] + sys.argv)

    except Exception as e:
        p_err(f"Lỗi trong quá trình cập nhật: {e}")
        wait()

# ==========================================
# TRÌNH CHẠY CHÍNH (MAIN LOOP)
# ==========================================
def main():
    while True:
        os.system("clear")
        print(f"""{C.CY}{C.BOLD}
==========================================
        RSV TERMUX - RUN SERVER MANAGER
=========================================={C.E}
 {C.G}Chọn phiên bản Python bạn muốn tải và cài đặt
 để thay thế cho 'rsv.py' hiện tại.{C.E}
------------------------------------------""")
        for key, val in VERSIONS.items():
            print(f" [{C.Y}{key}{C.E}] {val['name']}")
        print("------------------------------------------")
        print(f" [{C.G}U{C.E}] Cập nhật rsv.py lên bản mới nhất từ GitHub")
        print(f" [{C.Y}0{C.E}] Thoát")
        print("------------------------------------------")

        choice = input(f"{C.BOLD}Nhập lựa chọn của bạn: {C.E}").strip()
        choice_upper = choice.upper()

        if choice in VERSIONS:
            success = download_and_replace(choice)
            if success:
                break
        elif choice_upper == "U":
            update_self()
        elif choice == "0":
            p_info("Đã thoát chương trình.")
            sys.exit()
        else:
            p_err("Lựa chọn không hợp lệ, vui lòng thử lại!")
            wait()

if __name__ == "__main__":
    main()
