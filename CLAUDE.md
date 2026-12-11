# POE2 武圣攻略项目：交接说明

这个仓库是一份 Path of Exile 2 攻略的全部可再生材料：**武圣（Martial Artist，武僧 Monk 的升华）前期冰川之刺（Glacial Cascade），28 级转盾墙（Shield Wall）**。数据对应 **1.0.0**（2026-12-12 从 0.5.5 改过来）。
攻略不是手写的 HTML，而是由 `generator/` 里的 Python 脚本生成。**任何内容修改都改生成器再重建，不要手改 `index.html`。**

公开网页（GitHub Pages）：https://semkilljaeden.github.io/POE2/

## 仓库里有什么

| 路径 | 内容 |
|---|---|
| `index.html` | 生成出来的攻略网页，也是 Pages 的入口 |
| `build-planner/武圣_冰刺转盾墙_28级_全树.build` | 游戏内 Build Planner 文件，只保留全期版这一个（见下） |
| `treedata/1_0/` | **不进仓库**（`.gitignore`）。1.0 的数据：`data.json` 官方天赋树导出，`poe2_1.0.sqlite` poe2brain 的 1.0 数据库，`patch_1_0_deltas.json` 官方 1.0.0 补丁改动表。来源见“换电脑后的准备” |
| `generator/treelib.py` | 读官方天赋树导出并整理成生成器用的结构（名字去标记、邻接表、`stringId`） |
| `generator/g_build.py` | 入口；`g_plan.py` 天赋顺序；`g_sec1/2/3.py` 各章文字；`g_gems.py` 全期技能与辅助表（网页和全期版 `.build` 共用）；`g_sec4.py` “全期技能与辅助”一节和“提前转”；`g_tips.py` 悬停说明；`g_core.py` 名称与图标登记；`g_tree.py` 天赋树图；`g_zones.py` 地图 |
| `generator/ingame/make_build.py` | 生成并校验 `.build` 文件 |
| `generator/img_run.py` | 把网页转成长图（电脑版、手机版） |
| `generator/check_final.py` | 生成后的 HTML 自检 |

不在仓库里的东西：长图（约 53 MB，可重新生成）；原始资料（大K 的视频字幕和两份文档、阿良良木夕的文档，属于原作者，只在网页“校验与来源”一节给了链接）。

## 换电脑后的准备

1. 安装 [uv](https://docs.astral.sh/uv/) 和 git。
2. 安装 poe2brain：克隆 https://github.com/lifan-builds/poe2brain 到 `~/src/poe2brain`，按它的 README 初始化（它会下载游戏数据库和 Path of Building 2 的数据）。它同时提供 `mcp__poe2brain__poe2_*` 这组 MCP 工具，用来核对数据（注意它装的是哪个版本的数据，见“还没解决的问题”）。
3. 克隆本仓库。
4. 生成器要三份数据，位置不同就设环境变量：
   - 天赋树：`POE2_TREE_JSON`，默认 `treedata/1_0/data.json`。这是 GGG 官方导出，取自 https://raw.githubusercontent.com/grindinggear/poe2-skilltree-export/1.0.0/data.json （sha256 `765bcfa6…0e5966`）。
   - 数据库：`POE2BRAIN_DB`；不设时先找 `~/src/poe2brain/data/poe2.sqlite`，再找 `treedata/1_0/poe2_1.0.sqlite`，并且要求库里 `meta.patch` 是 `1.0.0`，否则报错。poe2brain 更新到 0.4.2 以后它自带的 `data/poe2.sqlite` 就是 1.0 的；没更新时可以在 poe2brain 目录 `git fetch origin` 后用 `git show origin/main:data/poe2.sqlite > …/treedata/1_0/poe2_1.0.sqlite` 取出来（2026-12-12 就是这么做的，没有动用户装好的 poe2brain）。
   - `POB2_SRC`，默认 `~/.cache/poe2brain/pob2/PathOfBuilding-PoE2/src`。只用来取宝石 `gameId`、装备栏 id 和技能逐级数值（盾墙伤害、空掌表、Hollow Form 70%），这部分还是 0.5 版的 PoB2 数据。
5. 转长图需要 Microsoft Edge（`img_run.py` 里写的是 Windows 的默认安装路径）。

## 常用命令

都在 poe2brain 目录下用它的 Python 环境运行（`-I` 是必须的习惯；Windows 上加 `PYTHONUTF8=1`）。下面的 `REPO` 指本仓库的路径。

```bash
cd ~/src/poe2brain

# 重建网页
PYTHONUTF8=1 uv run python -I "REPO/generator/g_build.py" "REPO/generator" "REPO/index.html"
PYTHONUTF8=1 uv run python -I "REPO/generator/check_final.py" "REPO/index.html"

# 重建并校验 .build 文件（最后一行应为 RESULT: ALL CHECKS PASSED）。只写全期版一个；末尾加参数 all 才会连旧变体一起写
PYTHONUTF8=1 uv run python -I "REPO/generator/ingame/make_build.py" "REPO/generator" "REPO/build-planner"

# 转长图：先生成分章页面，起本地服务器，再截图
IMG_DIR="<页面目录>" PYTHONUTF8=1 uv run python -I "REPO/generator/g_build.py" "REPO/generator"
uv run python -I -m http.server 8766 --bind 127.0.0.1 --directory "<页面目录>"      # 另开一个终端
PYTHONUTF8=1 uv run python -I "REPO/generator/img_run.py" "<页面目录>" "<输出>/电脑版" "<临时目录>" "<Edge 配置目录>" 8766
PYTHONUTF8=1 uv run python -I "REPO/generator/img_run.py" "<页面目录>" "<输出>/手机版" "<临时目录>" "<Edge 配置目录>" 8766 w=540 maxh=4400
```

- `QA_DIR=<目录>` 代替输出路径时，每章写一个单独页面，供截图检查；页面支持 `#rows=A-B`（只显示表格的这些行）和 `#hover=<css 选择器>@<n>`（触发悬停说明）。
- 无头 Edge 滚动后截图是空白的，所以用“很高的窗口”一次截完，不要滚动。
- `img_run.py` 结尾打印 `PROBLEMS: none` 才算通过（尺寸、图标加载、有无超宽）。

发布：重建后提交并推送，Pages 从 `main` 分支根目录发布，一两分钟后生效。提交用 GitHub 的 noreply 邮箱，不要用真实邮箱。

## 已经定下来的事（都是用户的决定，改之前先问）

- **语言**：用中文回答。PoE2 名词必须中英文同时出现，尤其是技能名；国际服和国服译名不同，用户还没说玩哪个服，所以两种中文名都写。
- **数据核对**：名称和数值用 poe2brain 核对，不凭记忆；只来自视频或文档、数据里查不到的，要标明。
- **悬停说明**：网页里每个技能和辅助宝石的名字悬停时要有介绍。
- **28 级转盾墙**是主线，不是 22 级；提前转只作为旁注。
- **1.0 改版的三条要求**（2026-12-12，用户原话："load the 1.0 passive tree. update our bd and planner accordingly. do remember we need to utilise the new attack damage at the beginning and we need to hit the honed blade as early possible as it is a replacement of serrated edge. we still need to use the potential bug mentioned here https://www.pathofexile.com/forum/view-thread/4022589"）。落实成：
  - 头 4 点拿起点旁的攻击伤害小点（10364、42857、7576、33866，共 +36%），第 5 点 行云流水 / 势如流水（Flow Like Water）。
  - 空掌之术 / 空明之掌（Hollow Palm Technique）因此从“第 13 点、约 11 级”变成**第 15 点、约 12 级**；最短 13 点的走法在网页里列为备选。这是我为了满足“先用攻击伤害”做的取舍，用户没有单独确认过。
  - 砥砺之刃 / 锋芒之目（Honed Blade，53150）在空掌之后顺着属性点直接走到，**20 级点出**（第 23 点）。Serrated Edges 在 1.0 里没有了（原位置是毒系的 Infused Edge）。
  - 28 级只洗空掌这 1 点（以前洗 3 点）：通向它的属性点现在是去 Honed Blade 的路。
  - 论坛帖那段“盾墙约 4 倍伤害”写在“核心机制”里（`m-bug`），明确标了未证实：帖子是 0.5.5 时发的、没有官方回复；Honed Blade 不在帖子的名单里，是按“同类条件”推的；只对稀有和传奇怪生效。36 级的 风格转换 / 篡式者（Stylebender）在名单里。
  - 29 级以后的点是我按 1.0 的树重新排的，不是 大K 或阿良的顺序：去掉了 Stupefy、Disorientation、Blinding Strike、Imbibed Power、Step Like Mist（1.0 删了这条线上的目眩 / 致盲来源），加了 Staggering Palm、Forcewave、Reaching Strike、近战攻速。用户没有对这段表过态。
  - 1.0 把 Raging Cry 并进了 Enraged Warcry 系列，所以 Fortifying Cry 和 Ferocious Roar 上不再配 Enraged Warcry I；“同系列不能插在同一个技能上”是游戏的通用规则，不是这次从数据里读出来的。Urgent Totems III 在 1.0 不再能获得，从可选项里去掉了。
- **空掌之术越早越好**这条原来的决定（0.5.5 时排在第 13 点）被上面那条取代；大K 的顺序（先点伤害、13–14 级再空手）和现在的主线已经很接近。
- **盾墙通过升华技能空无型态 / 虚空魅影（Hollow Form）释放**，攻速与它挂钩。原始资料没有这个打法，网页里写明是用户的打法，并用 PoB2 数据说明（Hollow Form 的频率是武器攻速的 70%）。
- **不要暴击球（Power Charge）来源**：盾墙上限 2 面，有暴击球时 Hollow Form 会放 3 个幻影，互相顶掉。
- Hollow Form 的插槽数量（2 个，36 级第 3 个，间章第 4 个，90 级第 5 个）和“盾墙 + 震地（Earthquake），需要锤”的放法来自一篇社区攻略，不是数据；网页把它列为放法 A，和放法 B（盾墙 + 辅助，图腾和战吼震碎）并排。用户没说自己用哪种。
- **Build Planner 文件的天赋不要按等级显示**：用户要的是整棵树一次列出，或按“当前有几个天赋点”来点。所以有 `_全树` 变体，顺序写在每个点的悬停备注第一行（“第 N 点”）。网页里的逐级总表是用户最初要求的，保留。
- **技能和辅助宝石要“全期”，不跟等级走**（2026-12-08，用户原话：“我们的攻略加上所有的辅助宝石选择。然后我们的技能，辅助宝石都变成全期 而不是跟着等级走。这样我25级提前转盾墙也知道怎么办”）。做法：网页新增“全期技能与辅助”一节，每个技能按孔的顺序列出全部辅助，分冰刺期 / 全程 / 盾墙期，分界是“转没转盾墙”而不是等级；“28 级转型与技能搭配”最后加了“提前转（以 25 级为例）”。`_全树` 两个 `.build` 的技能、辅助、装备栏也去掉了等级区间。各章的逐级内容保留（宝石从哪张图来）。
  - 表里的辅助分两种来源，不要混：`doc` 是 大K / 阿良资料里的配法，主线和 `.build` 只用这些；`data` 是资料空着的孔、我从游戏数据（技能自带的推荐辅助）里补的可选项，没有实战验证，网页上标了“数据”。每张卡最下面一行是数据库 `gems.recommended_supports_json` 原样列出的游戏内推荐。用户没有对这些 `data` 选项表过态。
- **图标不下载进仓库**（2026-12-07）：网页里的 105 个图标继续直接引用 poe2db 的图片地址。代价是对方改路径时图标会消失，用户知道。
- **三个腾讯文档来源链接可以公开**（2026-12-07），保留在“校验与来源”一节。
- **网页上提供 `.build` 文件下载**（2026-12-07）：速览一节的“配套的游戏内文件”给出下载链接（现在只有全期版一个文件）。链接是指向 Pages 的完整地址（`generator/g_sec1.py` 里的 `SITE`），这样存到本地的网页副本也能下载；仓库改名或换地址时要改它。

## Build Planner 文件

格式说明：https://www.pathofexile.com/developer/docs/game#buildplanner （Version 1，实验性；不支持 Meta 宝石）。

- `.build` 是一个 JSON。`level_interval` 在天赋、技能、辅助、装备栏上都是可选的；格式里没有“顺序”或“第几点”字段，顺序只能写进 `additional_text`。
- ID 取自数据而不是名字：天赋用官方天赋树导出（`treedata/1_0/data.json`）里每个点的 `id`（0.5.5 时用的是 PoB2 `TreeData/<版本>/tree.json` 的 `stringId`，是同一个东西）；宝石用 `Data/Gems.lua` 的 `gameId`；升华用 `internalId`（武圣是 `Monk1`）；装备栏见 `Data/InventorySlots.lua`。
- 格式里没有基础职业字段，只有可选的 `ascendancy`。
- **只保留最新的全期版一个文件** `武圣_冰刺转盾墙_28级_全树.build`（2026-12-09，用户原话：“你删掉其他过期的bd planner 只留最新的”）。它带升华字段和 Meta 宝石；除了 28 级要洗掉的那 1 个点（空掌）带 `[1, 27]`，天赋、技能、辅助、装备栏都不带等级区间；同一个装备栏只写一条备注，每个技能最多 5 颗辅助（不清楚游戏对超过孔数的辅助怎么处理，所以没多写）。
- 已删掉的四个旧变体：按等级显示的基础版和 `_含Meta宝石`，以及两个 `_无升华字段` 测试版。生成器还能写它们（`make_build.py ... all`），旧文件也在 git 历史里（提交 `7a64a8d` 及之前）。不要自己再加回来。
- **重新生成后直接覆盖到游戏的 BuildPlanner 文件夹，不用再问**（2026-12-08，用户原话：“你直接粘贴到poe2目标文件夹 不要再问我，自动操作”）。只限这一个攻略文件，文件夹里别的东西不要动。
- 文件要直接放进“文档\My Games\Path of Exile 2\BuildPlanner\”（不能放子文件夹；Windows 的“文档”可能被 OneDrive 重定向到别处）。游戏会监视这个文件夹，不用重启。
- 判断是否导入成功：在游戏安装目录的 `logs\Client.txt` 里只搜 `[BuildPlanner]`，成功时有 `Successfully loaded build`。这个日志很大而且大部分是聊天，只过滤，不要通读，也不要引用别人的聊天内容。

## 还没解决的问题

- 用户在一个刚建的武僧上导入后说“升华前的武僧好像没有被正确识别”。原因没查明。带升华字段和不带的两个文件在日志里都显示加载成功，但用户没说现在用哪个、症状还在不在。
- 全期版 `.build` 在 2026-12-08 23:55 复制进游戏的 BuildPlanner 文件夹后，`Client.txt` 里出现了 `Successfully loaded build`，也就是能加载。但技能和辅助不带等级区间时游戏里具体怎么显示，还没有用户的反馈。
- 两套长图是 2026-12-06 出的，还是 0.5.5 的内容，和现在的网页差得很远。要用就重新出图。
- 国服还是国际服，用户没回答（不要擅自调用 poe2brain 的 `poe2_init`）。
- **1.0 版（2026-12-12）没核对到的部分**：
  - 1.0 的 `.build` 在 2026-12-12 01:54 复制进了游戏的 BuildPlanner 文件夹，但当时游戏没开，`Client.txt` 里还没有它的加载记录。天赋 id 全部取自官方 1.0 导出，宝石 id 都能在 1.0 数据库里找到（本名或别名），装备栏 id 没有 1.0 的数据可对。
  - 逐图流程、哪张图给什么宝石、Boss 打法仍然来自 0.5.5 时期的视频和文档，1.0 没有重新走过。
  - 盾墙逐级伤害、空掌基础伤害表、Hollow Form “攻速 70%”取自 0.5 版 PoB2 数据；1.0 补丁说明没提到它们有改动，但 PoB2 的 1.0 数据出来后要再对一遍。
  - poe2brain 的 1.0 数据库里有些说明文字没刷新（例如 Mark for Death 还是旧文字），这类以补丁改动表 `patch_1_0_deltas` 为准。
  - 用户装的 poe2brain 还是 0.3.3 / 0.5.5，`mcp__poe2brain__poe2_*` 工具答的是旧数据。更新命令是 `uv --directory ~/src/poe2brain run poe2 update`，之后要重启 MCP 服务；我没有替用户更新。
  - Honed Blade 的中文名（国际服 砥砺之刃，国服 锋芒之目）来自 poe2db，poe2brain 里没有。
  - 论坛帖说的 4 倍伤害在 1.0 里是否存在，没有人验证过。
