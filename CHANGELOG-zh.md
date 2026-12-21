# 版本记录

**语言：简体中文** · [English](CHANGELOG.md)

**OpenRelTime Studio** 的所有重要变更都记录在此。格式遵循
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)，版本号遵循
[语义化版本 Semantic Versioning](https://semver.org/spec/v2.0.0.html)。

## 0.1.4 — 2026-12-21

针对 0.1.3 发布的版本元数据与文档更正；无行为变更。

### 修复

- `openreltime_studio.__version__` 现在与 `pyproject.toml` 一致（0.1.4），
  关于对话框与导出信息报告实际安装的发布版本。
- 用户手册版本头、README 引用段、安全策略、引擎安装提示与测试文档中的版本
  引用现在与 Studio 0.1.4、引擎 0.1.2 一致。文档卫生测试会把 `__version__`
  与手册版本头同 `pyproject.toml` 和 `ENGINE_REF` 交叉核对；README 引用段
  不再写死某个版本记录 DOI。

## 0.1.3 — 2026-12-21

跨平台完善、PyPI 对齐与文档规范化；算法与数据格式均无改动。冻结应用包内嵌
引擎 `openreltime` v0.1.2。

### 新增

- 在 macOS（Apple silicon）`.app` 之外，新增 Windows（x64）与 Linux（x86_64）
  预构建独立应用包；PyInstaller spec 在非 macOS 平台改为产出可执行目录，
  Windows 可执行文件嵌入 `icon.ico`。CI 在三个平台上构建冻结应用包并跑
  `--self-check`。
- 导出步骤现在额外写出 `run_reltime.cmd`——与 `run_reltime.sh` 等价的
  `cmd.exe` 原生重放脚本（`chcp 65001`、`cd /d "%~dp0"`、逐条命令失败即停）。
- 新增 `Operating System :: POSIX :: Linux` classifier：macOS、Windows 与
  Linux 均为已声明的桌面目标平台。

### 变更

- 文档规范化：安装说明指向当前发布资产（Studio v0.1.3、引擎 v0.1.2），并
  说明 `openreltime` 已发布到 PyPI、Studio 仍只通过 GitHub Release 分发；
  平台说明、贡献指南、安全策略与用户手册的开发者须知同步为实测的 155 个用例
  与已跑通的 Windows CI 行；文档索引列出根目录全部文档；两份 README 的徽章
  行、平台行与文档链接保持一致；sdist 包含 `CONTRIBUTING.md` 与 `SECURITY.md`。

## 0.1.2 — 2026-10-25

第一轮真实使用反馈的七项界面修复；引擎、算法与数据格式均无改动。
macOS 包沿用 0.1.1 的引擎钉子（`ENGINE_REF = v0.1.1`）。

### 变更

- `docs/testing.md` / `docs/testing-zh.md`：测试套件清单加入第八个文件
  （`test_ui_layout_fixes.py`，11 个用例），并刷新五种环境的实测数字
  （收集 155；(a)/(a2)/(c)/(d) 四种环境分别通过 152/102/40/26）。

### 修复

- 左侧 RRF / 校正 / CI / CorrTest / ddBD 五个标签页在「××参数」组与
  「导出」组之间不再出现大片空白。`QTabWidget` 原本按最高的页（校正页）
  定高，且其 `heightForWidth` 会把该页的高度透传给外层布局，四个矮页被
  撑高——访问过一次校正页之后还缩不回来。新的 `CurrentHeightTabWidget`
  让所有竖向尺寸（`sizeHint` / `minimumSizeHint` / `heightForWidth`）都
  跟随**当前页**，并去掉 `Expanding` 竖向策略，「导出」组始终紧贴活动页
  底部。
- 右侧节点表的列宽恢复可拖拽：表头原来用 `ResizeToContents`，每次填充
  都会收回列宽控制权，分隔线拖不动。现在改为 `Interactive`——初始仍按
  内容适配，之后归用户管；只有列集真正变化（如切换结果类型）时才重新
  适配，切换速率着色这类同列集重填不再覆盖手动列宽。
- 在树画布上点击节点现在会留下可见标识：被点选节点画一个空心强调环，与
  校正点的实心标记相区分。环随主题/语言切换的整树重绘保留，校正列表变动
  后（新节点由实心标记接管）自动撤除。
- Dock 图标此前明显大于其他应用：打包位图（`icon.png` / `icon.icns`）是
  满幅渲染的，而 macOS 图标网格要求主体约占画布 80%。打包位图现在按
  `MACOS_ICON_FILL`（SVG 画布上的 0.88，叠加其自身边距后主体 ≈80%）
  渲染，矢量按最终尺寸绘制、无重采样模糊；窗口图标不受影响。
- 测试：解析随包图标 SVG 改用 `defusedxml`（新增 dev 依赖）——标准库
  `ElementTree` 接受内部 DTD 实体扩展，安全门对第一方文件同样拒绝这种
  写法。`test_docs_hygiene` 同时把检出目录内的虚拟环境（`.venv*`）加入
  来源标记扫描的豁免，与 `dist` / `build` 同类。

## 0.1.1 — 2026-10-08

### 新增

- 仓库维护配套：安全策略（`SECURITY.md`）、贡献指南
  （`CONTRIBUTING.md`）、`CODEOWNERS`、issue 与 PR 模板，以及由 tag 触发的
  发布工作流（`.github/workflows/release.yml`）——自动构建 sdist/wheel 与
  冻结的 macOS `.app` 包并挂到同名 Release。
- CI 新增 mypy 类型检查与测试覆盖率输出，开启 pip 下载缓存，并把引擎版本
  钉子收敛为各工作流里的单一 `ENGINE_REF` 变量（与 release 工作流联动，
  见 `CONTRIBUTING.md` 的发版清单）。

### 变更

- 仓库设置：`main` 仅允许 squash 合入、合并后自动删除分支，并以必需状态
  检查保护 `main`。
- 测试收集改为按**用例**门控，不再按目录整体丢弃。根级 `conftest.py` 过去
  只要导入不了 PySide6 就把 `openreltime_studio/tests` 整个跳过，因此没装
  可选 GUI 依赖的机器上报告是 `no tests collected`（退出码 5），144 个测试
  一起消失——其中包括 26 个既不依赖 Qt 也不依赖引擎的。现在真的构造 Qt
  对象的用例带 `requires_qt` 标记，会触到引擎的带 `requires_engine` 标记；
  本次改动的实测数字：两个依赖齐备时收集 144 个、运行 141 个，不装
  PySide6 仍运行 98 个，不装引擎运行 40 个，两者都不装运行 26 个。
  `pytest` 同时加上 `--strict-markers`。
- 引擎 `openreltime` 导不出来时，报的是点名失败的那条 import 与修复方式的
  **显式跳过**，不再是 4 个令人摸不着头脑的收集错误；凡因缺能力而跳过的
  运行，结尾都会补一行 `gating:` 说明。
- `openreltime_studio/tests/smoke_gui.py` 是手工离屏脚本，现在有两道防线把
  它挡在收集之外（`collect_ignore` 与文件自身的导入守卫），不会出现「收集到
  0 个用例却一片绿」。
- 文档：新增 `docs/testing-zh.md`（与 `docs/testing.md` 成对），逐个回答七个
  测试文件各覆盖什么、各有多少用例、哪些需要 Qt 绑定或引擎。

### 修复

- 测试套件不再自相矛盾：`test_i18n_catalogs.py` 开头写明「不依赖 Qt，没装
  PySide6 的机器上也能跑」，现在它（9 个）、`test_docs_hygiene.py`（6 个）
  以及 `test_bundled_example.py` 里的打包检查确实在没有 GUI 绑定时被收集
  并通过。

## 0.1.0 — 2026-09-29

OpenRelTime Studio 是一个用于相对速率分子测年的原生桌面应用程序（基于
PySide6，不依赖浏览器）。它不需要打开终端，自身也不携带任何算法：界面上的每
一个数字都由已安装的 `openreltime` 发行版通过其公共 Python API 产生，而这些
调用只发生在一个地方——适配层
`openreltime_studio/adapters/openreltime_adapter.py`——因此在图形界面里完成的
一次分析可以在命令行上精确复现。要求 Python ≥ 3.10；以 GPL-3.0-or-later 发布。

### 新增

- **树的读入。** 支持 Newick 与 NEXUS 年代树，在后台线程中读取，入口为
  **「文件 ▸ 打开树文件…」**（`Ctrl+O`）或 **「导入」** 分组的 **树文件**
  那一行。「导入」分组同时提供引擎会消费的读树设置：外类群（逗号分隔，可留
  空）、文件格式（`newick` / `nexus`）、多岔处理（`error` / `random`）与外群
  校验（`error` / `warn`）；格式按扩展名自动检测，也可以手动改正。

- **RRF 测年。** 在 **RRF** 标签页上计算相对进化速率与相对分歧时间，可选几何
  均值或算术均值、可选归一化，以及速率比守卫（阈值 20，可以关闭）。

- **交互式校正。** 在树上点击一个内部节点、填入以 Mya 为单位的下界和（或）上
  界即可添加校正点，还可指定密度类型（`uniform`、`exponential`、`normal`、
  `lognormal`）及其 `key=value;…` 参数；以 `taxon_set` 为目标的校正点会解析到
  该单系群的 MRCA，重复点击同一节点会替换它的校正点。校正点也可以从 TSV 文件
  载入。绝对时间由 **校正** 标签页给出，方法为 `bounds`，或重复抽样的
  `effective`（抽样次数 2–100 000，默认 10 000，可选固定随机种子）。

- **置信区间。** 在 **CI** 标签页上给出节点年龄的置信区间，以误差棒图呈现，置信
  水平可选 0.95（默认）、0.90 或 0.99，可指定逐分支方差（以 TSV 文件给出）与可选
  的位点数（默认 1 000）；未指定位点数时区间只包含速率异质性分量，CI 标签页上会
  明确写出这一点。

- **CorrTest。** 全树速率自相关检验——CorrScore、P 值区间、ρ_s 与 ρ_ad 及其衰
  减——支持姊妹群重抽样、可选固定随机种子，以及可选的锚定节点与锚定时间。

- **ddBD。** 密度依赖出生–死亡分化树先验，度量方式为 `SSE` 或 `KL`，可锚定，
  在画布上以节点时间直方图加拟合密度曲线呈现。

- **后台线程、进度与取消。** 上述每个阶段都运行在 `QThread` 中
  （`openreltime_studio/workers/analysis_workers.py`），因此界面不会卡死；校正
  阶段会回报进度、可以被取消，而**被取消的结果会被丢弃而不予应用**。引擎告警
  由 `openreltime` logger 收集，显示在窗口内的警告面板里，并带一个计数徽标。

- **可调整朝向的矩形树画布。** 一棵按时间刻度的矩形树，分支按速率着色，并画
  出校正标记与 CI 误差棒；在 **「视图 ▸ 根节点方向」** 下可把根放在左（默认）、
  右、上、下——翻转的是时间轴而刻度值仍然真实，尖标签始终贴着尖那一侧，且当前
  视图会直接重画，不需要重新分析。

- **结果视图。** 一份只读的**节点表**，逐节点列出结果并翻译表头；表格上方的
  摘要行承载最近一次完成的分析的关键数字（包括 CorrTest 与 ddBD 的结果）；
  状态栏则报告已经发生了什么、正在发生什么。

- **导出。** **「文件 ▸ 导出结果…」**（`Ctrl+E`）会把结果写进所选目录：以固定
  前缀 `openreltime_result` 写出的引擎结果集（CSV 表格、适用时的 NEXUS 树，
  以及 JSON 报告；对校正结果，JSON 报告还会记录树文件路径、校正文件、外类群
  与读树设置）、一张 200 dpi 的画布 PNG（按画布当前内容命名为 `timetree.png`、
  `ci.png`、`corrtest.png` 或 `ddbd.png`）、当被导出的流程含校正或 CI 步骤时
  的 `calibrations.tsv`，以及一个可执行的 `run_reltime.sh`。

- **等效命令行。** 一个面板，把你走过的每一步照原样写成对应的 `openreltime`
  命令，按流程顺序排列，并明确写出 `--fmt`、`--resolve`、`--outgroup-check` 与
  绝对的 `-i` 路径；一键即可复制，导出的脚本能在集群上重放整次会话。

- **内置示例。** **「文件 ▸ 打开内置示例…」**（`Ctrl+I`）从包内
  （`openreltime_studio/examples/`）载入一棵 24 尖的有袋类 + 单孔类年代树和三条
  演示校正点，因此不必自备数据就能把 RRF → 校正 → CI → CorrTest → ddBD → 导出
  的完整流程走一遍；示例中的校正边界只是演示用的假想数值，不是已发表的定年结论。

- **完整的英文 / 中文本地化。** 每一个菜单、标签、提示气泡、占位文本、表格
  标题、状态消息、进度对话框与消息框都由按命名空间划分的 JSON 目录
  （`locales/en`、`locales/zh`）解析，并可在 **「视图 ▸ 语言」** 下即时切换：动态
  文本会重新渲染，画布会重画——不必重启，也不必重新分析。

- **浅色与深色主题。** 所有颜色都是 `themes.py` 里的设计令牌（`LIGHT` /
  `DARK`），由一份共用的样式表模板与配套的 `QPalette` 消费；画布在绘制时重新
  读取自己的颜色，因此分支着色、校正标记、CI 误差棒与 ddBD 密度图在深色模式
  下依旧清晰。可在 **「视图 ▸ 主题」** 下即时切换。

- **记住的偏好。** 语言、主题与根节点方向，上次的树目录、校正目录与导出目录，
  以及窗口几何信息都存放在 `QSettings("OpenRelTime", "Studio")` 里，启动时恢复；
  首次启动为浅色 + 英文 + 根在左。

- **矢量应用图标。** `resources/icons/OpenRelTime-Studio.svg` 是唯一权威来源，
  由 `appicon.py` 经 `QtSvg` 栅格化为多尺寸 `QIcon`（16–512 px），并在
  `QtSvg` 不可用时回退到 `QPainter`；64 px 及以下会自动选用简化变体
  `OpenRelTime-Studio-symbolic.svg`，`icon.png` / `icon.icns` 由
  `resources/make_icon.py` 重新生成。

- **退出保护。** 仍有计算在跑时关闭窗口会先询问，默认答案是 **No**。

- **翻译门禁。** `tools/check_i18n.py` 与
  `openreltime_studio/tests/test_i18n_catalogs.py` 会在构建失败以下情况：控件代码
  里残留硬编码的中文字面量、`themes.py` 之外硬编码的颜色、任一语言里缺失的键、
  两种语言不匹配的 `{placeholders}`，以及目录里无人引用的键。

- **文档。** 成对发布、互为对照的英文 / 中文用户手册
  （[usage-en.md](docs/usage-en.md) ·
  [usage-zh.md](docs/usage-zh.md)）、本版本记录，以及
  [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)，各自都有对应的中文版。

- **打包。** `openreltime-studio --self-check`：一个不开窗口的检查，确认消息目录、
  内置示例文件与两个图标变体都能在**已安装的包内**解析到；以及 PyInstaller 脚本
  `openreltime_studio/resources/OpenRelTimeStudio.spec`，它把双语消息目录、图标与
  内置示例打进包内，强制 `console=False`，并设置包标识符 `org.openreltime.studio`，
  用于构建双击即用的 macOS 应用。

- **测试套件。** 适配层、消息目录、回归测试、本地化、树形朝向、内置示例与文档
  卫生测试，可用 `QT_QPA_PLATFORM=offscreen python -m pytest` 无头运行；另有
  `openreltime_studio/tests/smoke_gui.py`，它在离屏环境下驱动真正的主窗口走完每
  个阶段。
