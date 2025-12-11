
# Lazy-Diamante

Program/Script designed to assist with Diamante testnet tasks.

## Features

- Auto register (`auto_register.py`)
- Auto make transfer transaction (`auto_tx.py`)
- More features coming soon!

## Follow

Follow [t.me/sdsproject](https://t.me/sdsproject) for more updates!

## How to use Auto Register/Auto Referral

Note: Ensure that Python and Git are installed on your computer/device.

```bash
# windows
git clone [https://github.com/akasakaid/lazy-diamante.git](https://github.com/akasakaid/lazy-diamante.git)
cd lazy-diamante
python -m pip install -r requirements.txt -U

# Linux
git clone [https://github.com/akasakaid/lazy-diamante.git](https://github.com/akasakaid/lazy-diamante.git)
cd lazy-diamante
python3 -m pip install -r requirements.txt -U
````

Create a file named `referral_code.txt` and populate it with your referral code.

If you wish to use proxies, create a file named `proxies.txt` and add your proxies there.

Supported proxy formats:

With authentication:

```
http://user:password@ip_proxy:ip_port
```

Without authentication:

```
http://ip_proxy:ip_port
```

Run the script named `auto_register.py`:

```bash
# windows
python auto_register.py

# linux
python3 auto_register.py
```

## How to use Auto TX

Note: Ensure that Python and Git are installed on your computer/device.

```bash
# windows
git clone [https://github.com/akasakaid/lazy-diamante.git](https://github.com/akasakaid/lazy-diamante.git)
cd lazy-diamante
python -m pip install -r requirements.txt -U

# Linux
git clone [https://github.com/akasakaid/lazy-diamante.git](https://github.com/akasakaid/lazy-diamante.git)
cd lazy-diamante
python3 -m pip install -r requirements.txt -U
```

Create a file named `referral_code.txt` and populate it with your referral code.

If you wish to use proxies, create a file named `proxies.txt` and add your proxies there.

Supported proxy formats:

With authentication:

```
http://user:password@ip_proxy:ip_port
```

Without authentication:

```
http://ip_proxy:ip_port
```

Run the script named `auto_tx.py`:

```bash
# windows
python auto_tx.py

# linux
python3 auto_tx.py
```

The accounts used in the `auto_tx.py` script are retrieved from the `privatekeys.txt` file. If you want to use your main account with this script, simply add your private key to the `privatekeys.txt` file.

## About config.json

The `config.json` file contains the configuration used by the `auto_tx.py` script. See the explanation below:

| Config Name    | Description                                                  |
| -------------- | ------------------------------------------------------------ |
| amount\_to\_send | The amount of tokens to send per transaction.                |
| tx\_per\_account | The number of transactions to perform per account per run.   |

## Thank you
