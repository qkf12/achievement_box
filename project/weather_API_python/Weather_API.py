import os
import time

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query

load_dotenv()

AMAP_KEY = os.getenv("AMAP_KEY")
AMAP_URL = "https://restapi.amap.com/v3/weather/weatherInfo"
CACHE_TTL = 600  # 缓存有效期：600 秒（10 分钟）

# 全局缓存结构：{"110000:base": {"data": 高德返回, "time": 写入时间戳}}
weather_cache: dict[str, dict] = {}

if not AMAP_KEY:
    raise RuntimeError("缺少 AMAP_KEY，请检查项目根目录下的 .env 文件")

app = FastAPI(title="天气查询服务")


def request_amap(city: str, extensions: str) -> dict:
    """真正去请求高德天气接口，任何失败都抛异常，由调用方统一处理。"""
    res = requests.get(
        AMAP_URL,
        params={"key": AMAP_KEY, "city": city, "extensions": extensions},
        timeout=5,
    )
    # 这一步是检查网络层面有没有出错（比如网页找不到了、
    # 服务器崩溃了）。如果出错了，这行代码会直接大喊报错（抛异常），
    # 程序直接停下。
    res.raise_for_status()

    data = res.json()
    # 高德的业务错误同样是 HTTP 200，所以必须看 status 字段（字符串 "1" 才算成功）
    if data.get("status") != "1":
        raise RuntimeError(f"高德报错:{data.get('info')}/{data.get('infocode')}")

    return data


@app.get("/weather")
def get_weather(
    city: str = Query(..., description="行政区划编码 adcode，例如北京 110000"),
    extensions: str = Query("base", description="base=实况，all=预报"),
):
    if extensions not in ("base", "all"):
        raise HTTPException(status_code=400, detail="extensions 只能是 base 或 all")

    # 缓存 key 必须带上 extensions，否则实况和预报会互相覆盖
    cache_key = f"{city}:{extensions}"
    now = time.time()

    # ① 缓存命中且没过期 → 直接返回
    item = weather_cache.get(cache_key)
    if item and now - item["time"] < CACHE_TTL:
        left = round(CACHE_TTL - (now - item["time"]))
        return {"source": "cache", "ttl_left": left, "data": item["data"]}

    # ② 没命中 / 已过期 → 请求高德
    try:
        data = request_amap(city, extensions)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"请求高德失败:{e}")
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    # ③ 写入缓存后再返回
    weather_cache[cache_key] = {"data": data, "time": now}
    return {"source": "api", "data": data}


if __name__ == "__main__":
    import uvicorn

    # 直接在 PyCharm 里点运行就能起服务，不用记命令行
    uvicorn.run(app, host="127.0.0.1", port=8000)