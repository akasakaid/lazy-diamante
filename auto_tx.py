import os
import sys
import json
import httpx
import random
import asyncio
from web3 import Web3, Account
from utils import log, ipinfo, http,countdown
from ua_generator import generate as ua_generator


async def auto_tx(privatekey, proxy=None):
    ses = httpx.AsyncClient(proxy=proxy)
    ip = await ipinfo(ses=ses)
    log("import wallet !")
    wallet = Account.from_key(privatekey)
    address = wallet.address
    log(f"address : {address}")
    privatekey = Web3.to_hex(wallet.key)
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "access-token": "key",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Host": "campapi.diamante.io",
        "Origin": "https://campaign.diamante.io",
        "Referer": "https://campaign.diamante.io/",
        "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
        "User-Agent": ua_generator(
            device="desktop", platform="windows", browser="chrome"
        ).text,
    }
    ses.headers.update(headers)
    connect_url = "https://campapi.diamante.io/api/v1/user/connect-wallet"
    connect_data = {
        "address": address,
        "deviceId": "".join([random.choice("ASDFGH0987654321") for _ in range(7)]),
        "deviceSource": "web_app",
        "deviceType": "Windows",
        "browser": "Chrome",
        "ipAddress": ip,
        "latitude": random.uniform(10, 100),
        "longitude": random.uniform(10, 100),
        "countryCode": "Unknown",
        "country": "Unknown",
        "continent": "Unknown",
        "continentCode": "Unknown",
        "region": "Unknown",
        "regionCode": "Unknown",
        "city": "Unknown",
    }
    res = await http(ses=ses, url=connect_url, data=json.dumps(connect_data))
    if res is None:
        return "bad_proxy"
    success = res.json().get("success")
    if not success:
        log("failed connect wallet !")
        return False
    log("success connect wallet !")
    user_id = res.json().get("data", {}).get("userId")
    log(f"user id : {user_id}")
    balance_url = (
        f"https://campapi.diamante.io/api/v1/transaction/get-balance/{user_id}"
    )
    res = await http(ses=ses, url=balance_url)
    balance = res.json().get("data", {}).get("balance")
    log(f"available balance : {balance}")
    log("load config.json ")
    with open("config.json") as r:
        config = json.loads(r.read())
    amount_to_send = config.get("amount_to_send", 0.01)
    total_tx = config.get("tx_per_account", 100)
    log(f"amount pertransfer : {amount_to_send}")
    log(f"total transaction : {total_tx}")
    transfer_url = "https://campapi.diamante.io/api/v1/transaction/transfer"
    with open("accounts.json") as r:
        accounts = json.loads(r.read())
    for _ in range(1, int(total_tx), +1):
        if len(accounts) == 0:
            log("because there is no account in account.json ")
            log("will generate a temporary wallet")
            _wallet = Account.create()
            to_address = _wallet.address
        else:
            to_address = random.choice(accounts)["address"]
        transfer_data = {
            "toAddress": to_address,
            "amount": 0.01,
            "userId": user_id,
        }
        res = await http(ses=ses, url=transfer_url, data=json.dumps(transfer_data))
        if res is None:
            return "bad_proxy"
        success = res.json().get("success")
        if not success:
            log(f"transaction ({_}), check http.log for more info !")
            continue
        log(f"transaction ({_}) success !")
        await countdown(10)


async def main():
    os.system("cls" if os.name == "nt" else "clear")
    print("""

script for auto tx diamante

join t.me/sdsproject for more update!
""")
    require_files = ["proxies.txt", "referral_code.txt", "privatekeys.txt"]
    for reqfile in require_files:
        if not os.path.exists(reqfile):
            open(reqfile, "a")
    if not os.path.exists("accounts.json"):
        open("accounts.json", "w").write("[]")

    proxies = open("proxies.txt").read().splitlines()
    referral_code = open("referral_code.txt").read().splitlines()
    if len(referral_code) == 0:
        print(
            "you haven't set referral code, set your referral code in referral_code.txt file !\n\n"
        )
        sys.exit()
    referral_code = referral_code[0]
    privatekeys = open("privatekeys.txt").read().splitlines()
    print(f"total proxy : {len(proxies)}")
    print(f"referral code : {referral_code}")
    print(f"total privatekeys/account : {len(privatekeys)}")
    print()
    p = 0
    for privatekey in privatekeys:
        while True:
            print("~" * 50)
            proxy = None if len(proxies) == 0 else proxies[p % len(proxies)]
            result = await auto_tx(privatekey=privatekey, proxy=proxy)
            if result == "bad_proxy":
                p += 1
                continue
            p += 1
            break


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        sys.exit()
    except ValueError:
        sys.exit("invalid input value !")
