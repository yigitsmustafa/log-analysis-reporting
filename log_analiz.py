from collections import Counter

file = open(r"C:\Users\musto\OneDrive\Pictures\log.txt", "r", encoding="utf-8")

ip_list = []

for line in file:
    if "ERROR" in line:
        parts = line.split()
        ip = parts[-1]
        ip_list.append(ip)

file.close()

ip_counts = Counter(ip_list)

print("===== LOG ANALİZ RAPORU =====\n")
print("Toplam hatalı giriş sayısı:", len(ip_list))

print("\nIP Bazlı Hata Sayıları:")
for ip, count in ip_counts.items():
    print(f"{ip} -> {count}")

if ip_counts:
    most_common_ip = ip_counts.most_common(1)[0]
    print("\nEn şüpheli IP:", most_common_ip[0])
    print("Hata sayısı:", most_common_ip[1])

print("\nŞüpheli IP Listesi:")
for ip, count in ip_counts.items():
    if count >= 3:
        print(f"{ip} (çok fazla başarısız giriş)")

report_path = r"C:\Users\musto\OneDrive\Pictures\report.txt"

with open(report_path, "w", encoding="utf-8") as report:
    report.write("===== LOG ANALİZ RAPORU =====\n\n")
    report.write("Toplam hatalı giriş: " + str(len(ip_list)) + "\n\n")

    report.write("IP Bazlı Hata Sayıları:\n")
    for ip, count in ip_counts.items():
        report.write(f"{ip} -> {count}\n")

    if ip_counts:
        report.write("\nEn şüpheli IP: " + most_common_ip[0] + "\n")
        report.write("Hata sayısı: " + str(most_common_ip[1]) + "\n")

    report.write("\nŞüpheli IP'ler:\n")
    for ip, count in ip_counts.items():
        if count >= 3:
            report.write(f"{ip}\n")

print("\nreport.txt oluşturuldu.")
print("Konum:", report_path)