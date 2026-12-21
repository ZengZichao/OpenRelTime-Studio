# OpenRelTime Studio

**语言：简体中文** · [English](README.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23053174.svg)](https://doi.org/10.5281/zenodo.23053174)
[![CI](https://github.com/ZengZichao/OpenRelTime-Studio/actions/workflows/ci.yml/badge.svg)](https://github.com/ZengZichao/OpenRelTime-Studio/actions/workflows/ci.yml)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![ORCID](https://img.shields.io/badge/ORCID-0000--0001--6553--970X-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0000-0001-6553-970X)

**面向相对速率分子测年的原生桌面软件。**
OpenRelTime Studio 把 [OpenRelTime](https://github.com/ZengZichao/OpenRelTime)
引擎包装成 PySide6 图形界面，让不写代码的研究者也能完成 RRF 测年、在树上点选
节点设置校正，并导出可复现的结果。

界面上的每一个数值都来自已安装的 `openreltime` 发行版——通过它的公开 Python
API 计算，GUI 不重写任何算法，命令行走的也是同一份引擎代码。

| | |
| --- | --- |
| 界面语言 | 中文 / English，经「视图 ▸ 语言」即时切换 |
| 树的朝向 | 根在左 / 右 / 上 / 下，经「视图 ▸ 根节点方向」切换 |
| 界面主题 | 浅色 / 深色，经「视图 ▸ 主题」即时切换 |
| 应用图标 | 手绘矢量 SVG（完整图 + 小尺寸简化变体） |
| 内置示例 | **文件 ▸ 打开内置示例…**（`Ctrl+I`）——24 尖示例树 + 演示校正点，不必自备数据 |
| 平台 | macOS 11+（Apple silicon 应用包）· Windows x64（应用包）· Linux x86_64（应用包）· 或用 Python ≥ 3.10 wheel——见[用户手册](docs/usage-zh.md) §2.3 |
| 许可证 | GPL-3.0-or-later |
| Python | ≥ 3.10 |

## 界面预览

| 英文 · 浅色 | 英文 · 深色 |
| --- | --- |
| ![英文浅色](docs/screenshots/studio-en-light.png) | ![英文深色](docs/screenshots/studio-en-dark.png) |

| 简体中文 · 浅色 | 简体中文 · 深色 |
| --- | --- |
| ![中文浅色](docs/screenshots/studio-zh-light.png) | ![中文深色](docs/screenshots/studio-zh-dark.png) |

## 安装

引擎 `openreltime` 已发布到 PyPI；Studio 自身尚未上包索引，请从其 Release 附带的
文件安装。

**macOS，无需 Python。** 从 [Release](https://github.com/ZengZichao/OpenRelTime-Studio/releases/tag/v0.1.3)
下载并解压 `OpenRelTimeStudio-v0.1.3-macOS-arm64.zip`，把 `OpenRelTimeStudio.app`
拖进「应用程序」即可。该包只做了本机 ad-hoc 签名、未经 Apple 公证，所以首次启动
需要右键 →「打开」来绕过 Gatekeeper。

**Windows 与 Linux，无需 Python。** 同一个 Release 还附有
`OpenRelTimeStudio-v0.1.3-Windows-x64.zip`（解压后运行
`OpenRelTimeStudio\OpenRelTimeStudio.exe`）与
`OpenRelTimeStudio-v0.1.3-Linux-x86_64.tar.gz`（解压后在图形会话中运行
`OpenRelTimeStudio/OpenRelTimeStudio`）。

**任意平台，用 Python 安装。** 一条命令装好 Studio 的 wheel 与引擎；`[plot]`
extra 带来 matplotlib，PySide6 随 Studio 一起装：

```bash
pip install \
  "openreltime[plot]==0.1.2" \
  "OpenRelTime-Studio @ https://github.com/ZengZichao/OpenRelTime-Studio/releases/download/v0.1.3/openreltime_studio-0.1.3-py3-none-any.whl"
```

> **分发方式。** 引擎那一半也可以从固定的 Release wheel 安装：
> `openreltime[plot] @ https://github.com/ZengZichao/OpenRelTime/releases/download/v0.1.2/openreltime-0.1.2-py3-none-any.whl`
> ——两种写法等价，需要长期复现时请固定引擎版本。Studio 自己的 wheel 只从 GitHub
> Release 发布（目前尚无索引发布）；升级时请把这里与 `pyproject.toml` 的版本一起改，
> 因为分析行为属于引擎。在 conda / micromamba 环境里先激活目标环境，并优先使用
> `python -m pip`。需要离线安装时请从源码安装（见下文「开发」）。

## 启动

```bash
openreltime-studio          # 或：python -m openreltime_studio
```

**三十秒上手**：按 `Ctrl+I`（或「文件 ▸ 打开内置示例…」）。Studio 会载入一棵 24
尖的有袋类 + 单孔类树和三条演示校正点；再按 **▶ 运行 RRF 分析**，树、节点表与等效
命令行面板就都会填上内容。示例随包发行，因此冻结打包的 `.app` 里同样可用——示例里的
校正边界只是演示用的假想数值，不是已发表的定年结论。

![内置示例载入并跑完 RRF](docs/screenshots/example-loaded-zh.png)

## 能做什么

| 模块 | 用途 |
| --- | --- |
| **RRF** | 相对演化速率与相对分歧时间（几何/算术均值、可选归一化、速率比守卫） |
| **校正** | 在树上点击节点添加校正点，或从 TSV 文件载入；支持 `bounds` 与 `effective`（重复抽样）两种方法 |
| **CI** | 节点年龄的置信区间，可指定逐分支方差 |
| **CorrTest** | 树上速率自相关检验（ρ_s、ρ_ad 及其衰减） |
| **ddBD** | 密度依赖出生–死亡分化先验 |
| **导出** | CSV / NEXUS / JSON / PNG，外加可重放的等效 CLI 脚本 `run_reltime.sh` 与 `run_reltime.cmd` |

交互式校正正是图形界面的价值所在：点一个节点、填一个边界，标记立刻画在树上。
「等效命令行」面板会同步显示你刚才那步对应的命令，因此任何一次会话都能在命令行
或集群上原样重放。

## 语言与主题

* 「视图 ▸ 语言」提供 English / 简体中文；「视图 ▸ 主题」提供浅色 / 深色。
* 两者都**即时生效**于整个窗口，包括 matplotlib 树画布，无需重启。
* 选择会被记住（Qt `QSettings`，组织 `OpenRelTime`、应用 `Studio`）；首次启动为
  英文 + 浅色。
* 「视图 ▸ 根节点方向」可以把树掉个头——根在左（默认）、右、上、下。翻转的是坐标轴
  方向而刻度值仍然真实，尖标签始终贴着尖那一侧。
* 界面文案存放在 `openreltime_studio/locales/{en,zh}/` 下按命名空间划分的 JSON
  目录中，新增语言不必改动控件代码。
* 应用图标是手绘矢量图：年代树从一枚琥珀色校正环里向右舒展，两支按速率冷暖分色，
  尖后是等时线弧。包内带两个变体（≥ 65 px 用 `OpenRelTime-Studio.svg`，≤ 64 px 用
  `OpenRelTime-Studio-symbolic.svg`，因为主图在小尺度会糊）；`.png`、`.icns`
  与 `.ico` 由 `openreltime_studio/resources/make_icon.py` 从它们栅格化得到。

## 打包成独立应用

每个 Release 都已附有 macOS（Apple silicon）、Windows（x64）与 Linux（x86_64）的
预构建应用包（见上文「安装」）。要自己从这份检出里构建：

```bash
python -m pip install "openreltime[plot]"
python -m pip install -e .
python -m pip install pyinstaller
pyinstaller openreltime_studio/resources/OpenRelTimeStudio.spec
```

macOS 上产出 `dist/OpenRelTimeStudio.app`，Windows 与 Linux 上产出
`dist/OpenRelTimeStudio/`（可执行目录）——双击（或直接运行其中的可执行文件）即用，
终端用户无需安装 Python。`dist/` 是构建输出，不纳入版本管理；应用包以 Release
附件的形式发布。

## 文档

* [用户手册（简体中文）](docs/usage-zh.md) · [User guide (English)](docs/usage-en.md)
* [文档索引](docs/README.md)
* [测试套件说明（简体中文）](docs/testing-zh.md) · [Test-suite inventory (English)](docs/testing.md)
* [版本记录（简体中文）](CHANGELOG-zh.md) · [Changelog (English)](CHANGELOG.md)
* [贡献指南](CONTRIBUTING.md) · [安全策略](SECURITY.md)
* 引擎文档与方法说明：<https://github.com/ZengZichao/OpenRelTime/tree/main/docs>

## 开发

```bash
git clone https://github.com/ZengZichao/OpenRelTime-Studio.git
cd OpenRelTime-Studio
python -m pip install "openreltime[plot]"
python -m pip install -e ".[dev]"

QT_QPA_PLATFORM=offscreen python -m pytest      # 无头 GUI + 适配层测试
python tools/check_i18n.py                      # 双语目录 / 主题令牌门禁
```

测试套件共 **155 个用例、分布在 8 个文件**里，其中真正的适配层测试只有 19
个；其余检查打包与随包资源、文档卫生、双语目录、界面背后的逻辑、树形几何、
界面布局契约与实时界面本身。[docs/testing-zh.md](docs/testing-zh.md) 逐个文件
列出覆盖范围、用哪个标记门控 Qt 绑定与引擎，以及在有 / 无这两个依赖的机器上的
实测数字（[English](docs/testing.md)）。

这 155 个用例管的是**前端**：适配层接线、打包、翻译、文档卫生与树形几何。它们不重跑
任何对照引擎 golden 文件或验证门的比对（那些在引擎仓库里）。CI 从引擎的开发分支安装
引擎，所以弄坏适配层的引擎提交会在这里失败，而不是等到发版之后。

`tools/check_i18n.py` 强制几条保持双语能力的规则：控件代码里不留中文硬编码、
`themes.py` 之外不留硬编码颜色、被引用的键必须两种语言都在目录里、目录里不留
无人引用的键。也可以只针对单个文件运行它。

## 与 OpenRelTime 的关系

OpenRelTime Studio 是一个**依赖** OpenRelTime 引擎的独立项目，引擎作为安装依赖
声明，本仓库不携带引擎源码副本，也只调用引擎公开的 API。若引擎改动公开 API，需要
跟进的只有适配层这一处（`openreltime_studio/adapters/`）。

## 许可与引用

以 GPL-3.0-or-later 发布，与引擎一致。见
[`LICENSE`](LICENSE)、[`THIRD-PARTY-NOTICES-zh.md`](THIRD-PARTY-NOTICES-zh.md)
（[English](THIRD-PARTY-NOTICES.md)）与 [`CITATION.cff`](CITATION.cff)。每个打了
标签的发布都在 Zenodo 的 concept DOI
[10.5281/zenodo.23053174](https://doi.org/10.5281/zenodo.23053174) 下存档；
v0.1.2 的版本 DOI 是
[10.5281/zenodo.23644085](https://doi.org/10.5281/zenodo.23644085)。
`pyproject.toml` 与 `CITATION.cff` 的版本号是 **0.1.2**，`CITATION.cff` 写的
就是这次发布对应的 Zenodo 版本记录 DOI。

## 作者

曾子超 · [zengzichao@sjtu.edu.cn](mailto:zengzichao@sjtu.edu.cn) ·
[ORCID 0000-0001-6553-970X](https://orcid.org/0000-0001-6553-970X)
