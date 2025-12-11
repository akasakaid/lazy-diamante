# Lazy-Diamante

Program/Script yang berfungsi untuk membantu mengerjakan task testnet Diamante

## Fitur

- Auto register (auto_register.py)
- Auto make transfer transaction (auto_tx.py)
- yg lainnya, nanti!

## Follow

Follow [t.me/sdsproject](https://t.me/sdsproject) for more update !

## Cara menggunakan auto register/auto referral

Note: Pastikan komputer/perangkat anda sudah terinstall python dan git.

```
# windows
git clone https://github.com/akasakaid/lazy-diamante.git
cd lazy-diamante
python -m pip install -r requirements.txt -U

# Linux
git clone https://github.com/akasakaid/lazy-diamante.git
cd lazy-diamante
python3 -m pip install -r requirements.txt -U
```

Buat file bernama `referral_code.txt` dan isi dengan kode referral kamu.

Jika kamu ingin menggunakan proxy, buat file bernama `proxies.txt` dan isi dengan proxy yang kamu punya.

Format proxy yang disupport.

Jika memakai autentikasi
```
http://user:password@ip_proxy:ip_port
```
Jika tidak memakai autentikasi
```
http://ip_proxy:ip_port
```

Jalankan script/program dengan nama `auto_register.py` 

```
# windows
python auto_register.py

# linux
python3 auto_register.py
```


## Cara menggunakan auto tx 

Note: Pastikan komputer/perangkat kamu sudah terinstall python dan git.


```
# windows
git clone https://github.com/akasakaid/lazy-diamante.git
cd lazy-diamante
python -m pip install -r requirements.txt -U

# Linux
git clone https://github.com/akasakaid/lazy-diamante.git
cd lazy-diamante
python3 -m pip install -r requirements.txt -U
```

Buat file bernama `referral_code.txt` dan isi dengan kode referral kamu.

Jika kamu ingin menggunakan proxy, buat file bernama `proxies.txt` dan isi dengan proxy yang kamu punya.

Format proxy yang disupport.

Jika memakai autentikasi
```
http://user:password@ip_proxy:ip_port
```
Jika tidak memakai autentikasi
```
http://ip_proxy:ip_port
```

Jalankan script/program dengan nama `auto_tx.py` 

```
# windows
python auto_tx.py

# linux
python3 auto_tx.py
```

Akun yang digunakan discript/program `auto_tx.py` adalah akun wallet yang ada di file `privatekeys.txt`. Jika kamu ingin menggunakan akun utamamu dengan script ini maka masukkan saja privatekey akun kamu ke file `privatekeys.txt`.

## Tentang config.json

File `config.json` berisi tentang konfigurasi yang digunakan di script `auto_tx.py`. Berikut penjelasannya

| Nama Config    | Deskripsi                                                      |
| -------------- | -------------------------------------------------------------- |
| amount_to_send | jumlah token yang dikirim                                      |
| tx_per_account | jumlah transaksi per akun yang dilakukan ketika script dimulai |

## Terima kasih