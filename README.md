# achievement_box

> 一个私人小仓库：两只 Windows 桌面桌宠、一个 FastAPI 天气服务、一个 uniCloud 单页，外加换机时要用的资料链接与截图。

**摘要**：能跑的东西有 4 个——PyQt5 写的桌宠（带工具箱）、纯标准库写的桌宠（点击复制）、高德天气查询服务、uni-app 的单页；`tools/` 下其余目录只存链接、截图和本地安装包，没有可运行代码。

| 类型 | 数量 | 说明 |
| --- | --- | --- |
| 可运行代码 | 4 项 | 两个桌宠、一个天气 API、一个 uniCloud 页面 |
| 资料留存 | 7 项 | 链接、截图、安装包，换机时可对照找回 |

---

## 目录

```text
achievement_box/
├─ project/
│  └─ weather_API_python/         FastAPI + 高德天气
│     ├─ Weather_API.py           服务本体
│     ├─ .env                     AMAP_KEY（仓库里是占位值）
│     ├─ requirements.txt
│     └─ 总流程.md                学习笔记
├─ tools/
│  ├─ 工具箱桌宠/                 自研 · bot0.5 / bot1.0 / bot1.1
│  ├─ 左键直接复制/DesktopPet/    自研 · 点一下复制预设文字
│  ├─ ladder/                     资料 · Clash Verge 安装包（44.8 MB）
│  ├─ 截图工具/                   资料 · Snipaste 地址
│  ├─ 自动化测试/                 资料 · Allure 2.46.1 截图与下载地址
│  ├─ 类似postman的发送请求工具/  资料 · Insomnia 13.2 界面截图
│  ├─ qq企鹅/                     参考 · QQ 宠物开源复刻视频截图
│  ├─ ai制作网页新思路/           参考 · Modern Web Guidance 视频截图
│  └─ 生图生视频idea/             参考 · ArtCraft 视频截图
├─ unicloud/                      uni-app 单页「春 · 树枝」
│  ├─ index.vue                   首页代码（整份替换 pages/index/index.vue）
│  ├─ pages.json                  页面与 tabBar 配置
│  └─ 1.png / 2.png               电脑端 / 手机端截图
└─ README.md
```

> 可运行代码只在 `project/`、`tools/工具箱桌宠/`、`tools/左键直接复制/`、`unicloud/` 里；`tools/` 下其余目录点进去是链接、图片或安装包。

---

## 一、桌宠 + 工具箱

桌面上站着一只桌宠，不挡事、会轻轻浮动。左键点开工具箱，右键调大小、退出。

- 无边框、全透明、始终置顶，可拖动；空闲时正弦浮动，点一下会弹一下并随机说句话
- 右键滑块缩放 50% – 250%，下次启动记住（`assets/scale.json` 里当前是 0.62）
- 工具箱左侧切换工具、右侧内容区，带淡入淡出

| 工具 | 做什么 |
| --- | --- |
| 📝 记事本 | 随手记一句，存成 `notes/年/月/日/时_分.txt`，上限 5000 字 |
| 📦 软件箱 | 桌面式启动面板，双击图标起 `.exe`，可换图标、改路径、删除 |

**数据文件**

| 文件 | 存什么 |
| --- | --- |
| `assets/software_list.json` | 软件箱条目：`name` / `exe_path` / `icon_path` / `id` |
| `assets/scale.json` | 缩放比例 |
| `notes/年/月/日/时_分.txt` | 记事正文，首行是创建时间 |
| `pet_error.log` | 启动异常堆栈，只有出错时才生成 |

改坏了删掉即恢复默认。

| 版本 | 变化 |
| --- | --- |
| v0.5 | 跑通透明窗口、置顶、缩放，只有记事本 |
| v1.0 | 抽出 `BaseTool` 与 `TOOL_REGISTRY`，工具箱可扩展，加软件箱 |
| v1.1 | 代码收进 `bot/`；工具箱改为「关闭即销毁」，反复开关不再叠窗口；异常写 `pet_error.log`；软件项改用 uuid，避免同名误删 |

**运行**

```text
pip install PyQt5
双击 tools\工具箱桌宠\bot1.1\bot\启动桌宠.bat      或   python main.py
```

启动脚本按四个位置找 `pythonw`：项目内 `runtime\python\pythonw.exe` → 豆包沙箱 `sandbox_runtime\bases\*` → 豆包沙箱 `sandbox_envs_dir\envs\*` → 系统 PATH。因为用 `pythonw` 静默启动，看不到报错，**出错请看同目录 `pet_error.log`**。

> ⚠️ **立绘没有随仓库提交**。`config.PET_IMAGE` 指向 `bot/20191004171431_tloju.jpg`，仓库里没有这张图，`assets/` 下也没有生成好的 `asuka_pet.png`。不放图的话窗口会起来但画不出形象。放一张竖版图到 `bot/` 目录、命名对上即可，首次启动会自动裁切并缓存成 `assets/asuka_pet.png`。

**加一个工具**：在 `tools/` 下继承 `BaseTool`，写好 `name` / `icon` / `get_widget()`，再在工程内的 `tools/__init__.py` 里注册进 `TOOL_REGISTRY`；需要时重写 `on_show` / `on_hide` / `on_close` / `refresh`。

---

## 二、点击直接复制（DesktopPet）

另一只桌宠：不记事，只把一段固定内容随时递到剪贴板。屏幕上一个小球，左键一点内容立刻进剪贴板，不弹提示窗。

- **零依赖**：`tkinter` + `ctypes`，不用 `pip install`
- **透明穿透**：分层窗口色键，球以外区域能点穿，不挡桌面图标
- **可设置**：右键改内容（支持多行）、选 7 种形状（圆 / 圆角方 / 方 / 星 / 心 / 六边 / 菱形）、12 种颜色，实时预览
- **拖得动**：拖动超过 4 像素算移动，不会误触发复制；位置自动记住
- **关掉还在**：走 Win32 原生剪贴板，退出后内容仍保留
- **单实例**、**高 DPI** 缩放下大小一致不发虚

| 文件 | 作用 |
| --- | --- |
| `desktop_pet.pyw` | 主程序，单文件 1140 行 |
| `启动桌宠.bat` / `启动桌宠(无黑框).vbs` | 双击启动 / 静默启动 |
| `pet_config.json` | 自动生成，存内容、形状、颜色、位置、大小 |

操作：左键复制 · 拖动移动 · 右键开面板 · `Ctrl + Enter` 完成 · `Esc` 关闭不保存。

> 仓库里带的 `pet_config.json` 是作者本机的示例内容（一段本地命令），拿到后右键改掉即可。
> 更细的说明（开机自启、改大小、恢复默认、常见问题）在同目录那份 README 里。

---

## 三、天气查询服务

`project/weather_API_python/`，一个把高德天气接口包成 REST 的小服务，重点在处理**缓存**和**上游错误**。

```python
@app.get("/weather")
def get_weather(
    city: str = Query(..., description="行政区划编码 adcode，例如北京 110000"),
    extensions: str = Query("base", description="base=实况，all=预报"),
): ...
```

| 项 | 值 |
| --- | --- |
| 框架 | FastAPI + uvicorn |
| 上游 | 高德 `restapi.amap.com/v3/weather/weatherInfo` |
| 参数 | `city` 传 adcode；`extensions` 只接受 `base`（实况）/ `all`（预报） |
| 缓存 | 进程内 `dict`，有效期 600 秒，key 是 `city:extensions`（实况和预报分开存） |
| 成功 | `{"source": "api" \| "cache", "ttl_left": 剩余秒数, "data": 高德原始返回}` |
| 错误 | `extensions` 非法 → 400；请求失败或高德业务报错 → 502 |

两个细节值得留意：

1. **高德业务错误也是 HTTP 200**，所以代码除了 `raise_for_status()` 还要检查 `data["status"] == "1"`，否则会把「key 无效」当成查询成功。
2. **缓存 key 必须带 `extensions`**，否则同一城市的实况和预报会互相覆盖。

**运行**

```text
1. 去高德开放平台申请 Web 服务 key
2. 填进 project\weather_API_python\.env：AMAP_KEY=你的key
3. pip install -r requirements.txt
4. python Weather_API.py        # 起在 http://127.0.0.1:8000，接口文档 /docs
```

```text
GET http://127.0.0.1:8000/weather?city=110000&extensions=base
```

> 仓库里的 `.env` 只有占位值，没有真实 key。`requirements.txt` 只列了 fastapi / uvicorn / requests / python-dotenv 四项。
> `总流程.md` 是当时的学习笔记，个别片段（例如 `docs_url="docs"`、提到 `cachetools`）和最终代码对不上——缓存实际上是手写的 `dict`，一切以 `Weather_API.py` 为准。

---

## 四、uniCloud 单页「春 · 树枝」

`unicloud/` 是一份 uni-app 首页的代码与配置，主题是一根开满白花的枝条：

- 全屏照片做背景，`cover` 裁切 + 蒙版 + 颗粒 + 细边框；三组短句依次淡入
- 页脚两个入口：「UNI-APP · ALIPAY CLOUD」和「云函数 · 试一下」
- 点「云函数 · 试一下」调用云函数 `getinfo`，把返回的 `msg` 弹窗显示
- 全部动效是纯 CSS，没有 WebGL、没有额外依赖

| 文件 | 说明 |
| --- | --- |
| `index.vue` | 整份替换项目里的 `pages/index/index.vue` 即可 |
| `pages.json` | 当前项目配置；首页已设 `navigationStyle: custom`，其余是 uni-app 默认示例（178 个页面 + tabBar），实际只用到首页 |
| `1.png` / `2.png` | 电脑端与手机端效果截图 |

部署要点：

1. 项目里需要有 `static/shuzhi.jpg` 这张背景图，`index.vue` 直接引用了它，仓库没带。
2. 云函数目录名必须叫 `getinfo`，与 `uniCloud.callFunction({ name: 'getinfo' })` 对上。
3. 在线地址：<https://env-00jy73aay3sd-static.normal.cloudstatic.cn/>

---

## 资料留存

不是代码，是「换机还想装、以后还想再看一眼」的东西。

| 目录 | 内容 |
| --- | --- |
| `ladder/` | Clash Verge 2.5.2 x64 安装包，44.8 MB，占了仓库九成体积 |
| `截图工具/` | Snipaste，地址记在 `浏览器地址.txt`（原文少了冒号，应为 `https://zh.snipaste.com`） |
| `自动化测试/` | Allure 报告工具：`allure --version` 显示 2.46.1 的截图 + [GitHub releases](https://github.com/allure-framework/allure2/releases) |
| `类似postman的发送请求工具/` | Insomnia 13.2.0 界面截图 |
| `qq企鹅/` | B 站视频截图：GitHub 开源项目 `qqpet`（QQ 宠物复刻版，Electron + TypeScript） |
| `ai制作网页新思路/` | B 站视频截图：Chrome 团队的 Modern Web Guidance，给编程 Agent 的前端规范 |
| `生图生视频idea/` | 短视频截图：ArtCraft，号称 62 个模型的 AI 创作 IDE |

---

## 技术栈

- **Python 3 · PyQt5**：`QWidget` 自绘、`QPropertyAnimation`、`QStackedWidget`、信号槽
- **Python 3 · tkinter + ctypes**：零第三方依赖那版
- **Win32**：分层窗口色键、`SetWindowPos(HWND_TOPMOST)`、`OpenClipboard` / `SetClipboardData`、`SetProcessDpiAwareness`
- **Python 3 · FastAPI + uvicorn + requests + python-dotenv**：天气服务
- **uni-app（Vue 3）+ 支付宝云**：单页与云函数
- **数据**：本地 JSON、纯文本、进程内缓存

---

## 快速开始

```powershell
git clone https://gitee.com/qkf12/achievement_box.git
cd achievement_box
```

- 桌宠 + 工具箱 → `tools\工具箱桌宠\bot1.1\bot\`，`pip install PyQt5`，双击 `启动桌宠.bat`（记得先放立绘）
- 点击复制 → `tools\左键直接复制\DesktopPet\`，双击 `启动桌宠.bat`（无黑框用 `.vbs`）
- 天气服务 → `project\weather_API_python\`，填 `.env`，`pip install -r requirements.txt`，`python Weather_API.py`
- uniCloud → 把 `unicloud\index.vue` 覆盖到 uni-app 项目的 `pages\index\index.vue`

两只桌宠可以同时开着，互不干扰。

---

## 说明

- 个人自用项目，**未指定开源协议**；第三方软件与项目的版权归各自作者，这里只做资料留存和截图引用。
- `ladder/` 里的安装包是原厂二进制，公开仓库挂 44.8 MB 的安装包并不合适，介意就 clone 时跳过或直接删掉该目录。
- `.env` 里是占位 key，别把真实的 `AMAP_KEY` 提交上来（这个文件是被 git 跟踪的）。
- 桌宠立绘与 `unicloud` 的背景图都没有入库，按上文说明各放一张即可。
- `software_list.json`、`pet_config.json` 里是作者本机的路径与内容，换机后要重新指路。
- 参考资料里的图片均为视频/网页截图，仅作个人留存。

如果这些代码恰好帮到你，随便拿去改。

[GitHub](https://github.com/qkf12/achievement_box) · [Gitee](https://gitee.com/qkf12/achievement_box)
