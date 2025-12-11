import os
import sys
import json
import httpx
import random
import asyncio
from faker import Faker
from web3 import Web3, Account
from utils import log, ipinfo, http
from ua_generator import generate as ua_generator


async def register(referral_code, proxy=None):
    ses = httpx.AsyncClient(proxy=proxy)
    ip = await ipinfo(ses=ses)
    log("generate wallet !")
    wallet = Account.create()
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
    fff = Faker()
    fake_twitter_username = fff.user_name()
    log(f'twitter username : {fake_twitter_username}')
    register_url = "https://campapi.diamante.io/api/v1/auth/register"
    register_data = {
        "userId": user_id,
        "walletAddress": address,
        "socialHandle": fake_twitter_username,
        "referralCode": referral_code,
    }
    res = await http(ses=ses, url=register_url, data=json.dumps(register_data))
    if res is None:
        return "bad_proxy"
    success = res.json().get("success")
    if not success:
        log("failed to register, check http.log for more info!")
        return False
    log("success register account !")
    fund_url = f"https://campapi.diamante.io/api/v1/transaction/fund-wallet/{user_id}"
    log("try to request fund !")
    res = await http(ses=ses, url=fund_url)
    if res is None:
        return "bad_proxy"
    success = res.json().get("success")
    if not success:
        log("failed request fund !")
    else:
        final_balance = res.json().get("data", {}).get("finalBalance")
        log(f"success request fund, balance : {final_balance} !")
    referral_url = f"https://campapi.diamante.io/api/v1/referral/details/{user_id}"
    res = await http(ses=ses, url=referral_url)
    if res is None:
        return "bad_proxy"
    user_referral_code = res.json().get("data", {}).get("referralCode")
    log(f"user referral code : {user_referral_code}")
    log("save wallet to privatekeys.txt")
    with open("privatekeys.txt", "a") as w:
        w.write(f"{privatekey}\n")
    log("save detail account to accounts.json")
    with open("accounts.json") as r:
        accounts = json.loads(r.read())
    accounts.append(
        {
            "privatekey": privatekey,
            "address": address,
            "referral_code": user_referral_code,
            "fake_twitter_username": fake_twitter_username,
        }
    )
    with open("accounts.json", "w") as w:
        w.write(json.dumps(accounts, indent=4))
    return True


async def main():
    os.system("cls" if os.name == "nt" else "clear")
    print("""

script for register diamante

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
    print(f"total proxy : {len(proxies)}")
    print(f"referral code : {referral_code}")
    print()
    total_register = input("how many account to create ? ")
    p = 0
    for i in range(int(total_register)):
        while True:
            print("~" * 50)
            proxy = None if len(proxies) == 0 else proxies[p % len(proxies)]
            result = await register(referral_code=referral_code, proxy=proxy)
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
