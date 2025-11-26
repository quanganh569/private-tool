# webpentest-private-tools
Hiện tại Osmedeus chỉ có thể chạy ổn định trên `Linux x86_64 (amd64)`

## Option 1: Docker
- Docker sẽ tạo ra máy ảo Linux amd64 để thiết lập cài đặt. Tuy nhiên, việc chạy trong Docker có thể sẽ gây ảnh hưởng performance so với cách 2.
- Chạy lệnh: `docker-compose up --build`

**Tested on:** Kali, Ubuntu

## Option 2: Chạy không cần Docker
- Bộ cài đặt sẽ được cài trên chính machine bạn dùng để chạy lệnh (có thể là máy thật hoặc máy ảo VirtualBox/VMware)
- Set quyền root và chạy lệnh: `./install_without_docker.sh`

**Tested on:** Kali, Ubuntu

# Lưu ý
- Macbook xài chip Apple Silicon: không thể cài đặt được bằng cả hai cách. Hướng duy nhất là thuê một con server Linux :(

# Connection information

```
ssh root@localhost -p 2222
Password: cyberjutsu

# Start Osmedeus Web UI
osmedeus server

# URL
https://localhost:8000/ui/

# User/Pass
osmedeus/cyberjutsu
```
# Troublshoot

## 1. Exit status 137 (out of memory) khi chạy AMASS

Vì `amass` đòi hỏi RAM nhiều khi phải chạy với wordlist lớn. Nên cách workaround tạm thời là ta sẽ tăng SWAP RAM của máy lên 2-4GB. Các bạn vui lòng làm theo hướng dẫn này: https://www.digitalocean.com/community/tutorials/how-to-add-swap-space-on-ubuntu-20-04
