import datetime
import os
import re
import platform
import subprocess
import logging

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    psutil = None
    PSUTIL_AVAILABLE = False

logging.basicConfig(level=logging.INFO)


def get_system_status():
    if not PSUTIL_AVAILABLE:
        return "Monitoring sistem tidak tersedia: psutil tidak terinstall."

    try:
        cpu = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("/")

        return (
            f"[KEAMANAN] {datetime.datetime.now().isoformat(sep=' ', timespec='seconds')}\n"
            f"CPU: {cpu:.1f}% | Mem: {mem.percent:.1f}% ({mem.used // (1024**2)}MB/{mem.total // (1024**3)}GB) | "
            f"Disk (/): {disk.percent:.1f}% ({disk.used // (1024**3)}GB/{disk.total // (1024**3)}GB)"
        )
    except Exception as e:
        logging.error(f"Error getting system status: {e}")
        return "Error monitoring sistem."


def get_network_status(limit=5):
    if not PSUTIL_AVAILABLE:
        return "Monitoring jaringan tidak tersedia: psutil tidak terinstall."

    try:
        conns = psutil.net_connections(kind='inet')
        listen = [c for c in conns if c.status == "LISTEN"]
        est = [c for c in conns if c.status == "ESTABLISHED"]

        top_remote = {}
        for c in est:
            if c.raddr:
                top_remote[c.raddr.ip] = top_remote.get(c.raddr.ip, 0) + 1

        top = sorted(top_remote.items(), key=lambda x: x[1], reverse=True)[:limit]
        top_txt = ", ".join([f"{ip}({cnt})" for ip, cnt in top]) if top else "tidak ada"

        return (
            f"Open port(s): {len(listen)} | Terhubung: {len(est)} | Top remote: {top_txt}"
        )
    except Exception as e:
        logging.error(f"Error getting network status: {e}")
        return "Error monitoring jaringan."


def check_auth_failures(log_path="/var/log/auth.log", limit=5):
    if not os.path.exists(log_path):
        return f"log auth tidak ditemukan di {log_path}"

    try:
        with open(log_path, "r", errors="ignore") as f:
            lines = f.readlines()[-1000:]

        fails = [l for l in lines if re.search(r"Failed password|invalid user|authentication failure", l, re.I)]

        if not fails:
            return "Tidak ada kegagalan autentikasi terbaru di auth log."

        sample = fails[-limit:]
        return "Kegagalan autentikasi terakhir:\n" + "".join(sample)
    except Exception as e:
        logging.error(f"Error checking auth log: {e}")
        return "Error membaca log autentikasi."


def block_ip(ip):
    if not ip:
        return "IP tidak valid untuk diblokir."

    # Gunakan iptables jika tersedia; memerlukan hak root
    command = ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"]

    try:
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return f"IP {ip} berhasil diblokir di firewall (iptables)."
    except Exception as e:
        return f"Gagal memblokir IP {ip}: {e}. Pastikan iptables terpasang dan jalankan dengan sudo."


def get_security_summary():
    if not PSUTIL_AVAILABLE:
        return "Tidak dapat memeriksa keamanan: psutil tidak terinstall."

    try:
        cpu = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("/")

        # Threshold sederhana untuk "aman"
        cpu_ok = cpu < 80
        mem_ok = mem.percent < 90
        disk_ok = disk.percent < 95

        # Cek koneksi jaringan
        conns = psutil.net_connections(kind='inet')
        est = [c for c in conns if c.status == "ESTABLISHED"]
        net_ok = len(est) < 50  # Threshold sederhana, bisa disesuaikan

        # Cek auth failures
        auth_fails = check_auth_failures()
        auth_ok = "Tidak ada kegagalan" in auth_fails or "tidak ditemukan" in auth_fails

        if cpu_ok and mem_ok and disk_ok and net_ok and auth_ok:
            return "Server aman."
        else:
            issues = []
            if not cpu_ok: issues.append(f"CPU tinggi ({cpu:.1f}%)")
            if not mem_ok: issues.append(f"Memori tinggi ({mem.percent:.1f}%)")
            if not disk_ok: issues.append(f"Disk penuh ({disk.percent:.1f}%)")
            if not net_ok: issues.append(f"Koneksi banyak ({len(est)})")
            if not auth_ok: issues.append("Kegagalan autentikasi terdeteksi")
            return f"Server tidak aman. Masalah: {', '.join(issues)}."
    except Exception as e:
        logging.error(f"Error in security summary: {e}")
        return "Error memeriksa keamanan."


def get_detailed_security_report():
    status = get_system_status()
    net = get_network_status()
    auth = check_auth_failures()
    return f"{status}\n{net}\n{auth}"


def guard_loop(poll_interval=60):
    if not PSUTIL_AVAILABLE:
        print("MITA Guard: psutil belum terpasang, jalankan: pip install psutil")
        return

    log_file = None
    if poll_interval > 300:  # > 5 menit
        log_file = f"patrol_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    while True:
        summary = get_security_summary()
        print(f"MITA Guard: {summary}")

        if log_file:
            try:
                with open(log_file, "a") as f:
                    f.write(f"{datetime.datetime.now().isoformat(sep=' ', timespec='seconds')}: {summary}\n")
            except Exception as e:
                logging.error(f"Error writing to log file: {e}")

        try:
            import time
            time.sleep(poll_interval)
        except KeyboardInterrupt:
            break