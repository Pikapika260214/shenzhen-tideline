# 回潮 · 深圳湾　TIDELINE

**1979 — 2026**　｜　[在线探索](https://Pikapika260214.github.io/shenzhen-tideline/)　·　[36 秒短片](https://Pikapika260214.github.io/shenzhen-tideline/Tideline.mp4?v=score1)　·　[Windows 下载](https://Pikapika260214.github.io/shenzhen-tideline/Tideline-Windows.zip)

[![从湖面望向中国华润大厦，深圳湾人才公园 3D 场景](bay.jpg)](https://Pikapika260214.github.io/shenzhen-tideline/)

沿深圳人才公园的内湖走一圈，很难想到这里曾是海面。把镜头停在同一个地方，拨动时间，看看围堤怎样出现，内湖怎样成为摩托艇赛场，春笋又是何时进入天际线。

A spatial history of Shenzhen Bay, told through eight years and twelve landmarks. Open the browser guide for curated views or run the offline Windows model to explore in real time.

## 从哪里开始

- [回到 1979 年](https://Pikapika260214.github.io/shenzhen-tideline/Tideline_Guide.html#1979)，再选 1998 和 2004，留意海面上的堤线。
- [看 2007 年的内湖](https://Pikapika260214.github.io/shenzhen-tideline/Tideline_Guide.html#2007)，点击赛场标注了解那年的摩托艇比赛。
- [走进文化广场](https://Pikapika260214.github.io/shenzhen-tideline/Tideline_Guide.html)，点北馆，再换个角度找倚虹石。

网页导览含 26 张固定视图，可以点选地标、切换年份。桌面版实时渲染，支持环绕、变焦、漫步和建筑高度来源查询。宣传片取自桌面版渲染器，配有原创器乐和中文字幕。

## 运行桌面版

解压 `Tideline-Windows.zip`，或直接下载仓库里的 `Tideline_CP5.pyw`。使用 64 位 Windows、带 Tcl/Tk 的 64 位 Python 3.11 或更高版本及支持 Direct3D 11 的显卡。程序内含数据，无需额外安装 Python 包。双击启动，也可在文件所在目录运行以下命令。

```powershell
python .\Tideline_CP5.pyw
```

使用集成显卡时可加 `--small`。启动时会先生成场景。应用不需要网络连接。

| 操作 | 作用 |
| --- | --- |
| 滚轮、空格 | 切换年份、自动穿越 |
| 右键拖动、Ctrl 加滚轮、R | 环绕、变焦、复位 |
| 1 到 4、6 | 湖面、鸟瞰、星光桥、岸线和文化广场 |
| V、T | 切换漫步视点、切换昼夜 |
| G、L | 12 站导览、显示或隐藏标注 |
| H、C | 了解湖的往事、同框比较四个年份 |
| B、M | 查看楼高依据、阅读资料说明 |

可用 `python .\Tideline_CP5.pyw --check-window --check-paint --small` 运行窗口与交互自检。

## 数据和局限

时间轴上的 1979、1998、2004、2007、2013、2017、2019 和 2026 是八个观察点。最早三期岸线由论文图像估读，局部误差可能达到数十至数百米。2007 和 2013 年的内湖借用现状轮廓。普通楼宇的出现年代、部分高度、树木与人物均为示意。地标卡片单独记录有资料支持的事件日期。请勿用于测绘或导航。

- [历史岸线研究及图表](https://www.rddl.com.cn/CN/abstract/article/1001-5221/54035) · [赛事记录](https://gdxk.southcn.com/sz/dsj/content/post_767011.html) · [人才公园](https://www.szns.gov.cn/mlns/stns/lc/csgy/content/post_12595660.html) · [中国华润大厦](https://www.kpf.com/project/china-resources-tower) · [文化广场](https://www.i-mad.com/zh/projects/shenzhen-bay-culture-park)
- 其他参考资料、坐标换算方法与字段定义见 [程序文件](Tideline_CP5.pyw) 开头。

**Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).** The derived map database embedded as `ATLAS` is available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The database includes 991 building footprints and 1,215 road and path segments. The license applies to the database. No separate license for the program or film is granted here.

可在 Windows 上从源文件直接导出衍生数据库。

```python
import json, runpy
from pathlib import Path

atlas = runpy.run_path("Tideline_CP5.pyw")["ATLAS"]
Path("atlas.json").write_text(json.dumps(atlas, ensure_ascii=False), encoding="utf-8")
```
