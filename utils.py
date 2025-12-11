import os
import sys
import json
import httpx
import asyncio
from datetime import datetime
from base64 import urlsafe_b64decode


async def countdown(t):
    for i in range(t, 0, -1):
        minutes, seconds = divmod(i, 60)
        hours, minutes = divmod(minutes, 60)
        seconds = str(seconds).zfill(2)
        minutes = str(minutes).zfill(2)
        hours = str(hours).zfill(2)
        print(f"waiting until {hours}:{minutes}:{seconds}  ", flush=True, end="\r")
        await asyncio.sleep(1)


def is_jwt_token(token):
    try:
        split_token = token.split(".")
        if len(split_token) == 3:
            return True
        else:
            return False
    except:  # noqa: E722
        return False


def token_is_expired(token):
    header, body, sign = token.split(".")
    data = json.loads(urlsafe_b64decode(body + "=="))
    exp = data.get("exp")
    now = datetime.now().timestamp()
    if (now + 300) > exp:
        return True
    return False


def log(msg):
    now = datetime.now().isoformat(" ").split(".")[0]
    print(f"[{now}] {msg}")


async def http(ses: httpx.AsyncClient, url: str, data=None, method=None):
    attemp = 0
    while True:
        try:
            if attemp >= 5:
                return None
            if method == "patch":
                res = await ses.patch(url=url)
            if method is None:
                if data is None:
                    res = await ses.get(url=url)
                elif data == "":
                    res = await ses.post(url=url)
                else:
                    res = await ses.post(url=url, data=data)
            if (
                not os.path.exists("http.log")
                or os.path.getsize("http.log") / 1024 > 1024
            ):
                open("http.log", "w").write("")
            with open("http.log", "a", encoding="utf-8") as w:
                w.write(f"{res.status_code} {res.text}\n")
            if res.status_code == 429:
                await asyncio.sleep(5)
                attemp += 1
                continue
            return res
        except KeyboardInterrupt:
            sys.exit()
        except:  # noqa: E722
            attemp += 1


async def ipinfo(ses):
    url = "https://directory.cookieyes.com/api/v1/ip"
    res = await http(ses=ses, url=url)
    if res is None:
        return
    ip = res.json().get("ip")
    country = res.json().get("country")
    log(f"ip : {ip}, country : {country}")
    return ip

if __name__ == "__main__":
    asyncio.run(countdown(300))