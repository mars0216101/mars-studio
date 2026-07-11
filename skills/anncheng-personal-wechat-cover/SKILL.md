---
name: anncheng-personal-wechat-cover
description: 将程安的个人文章、职场成长日志或长文内容生成 2.35:1 微信公众号横版封面，默认使用白底、黑色粗体、荧光绿/品红/电光蓝和当代科技新闻媒体风格。Use when the user says “公众号封面”、“个人内容封面”、“职场成长日志”、“2.35:1”、“荧光科技感”、“参考 TechCrunch/Wired”，或给出文章与参考图并要求生成公众号头图时。
---

# 程安个人公众号封面生成

把文章的核心矛盾转换为一张高识别度封面。默认交付无边框的 1880×800 PNG 和 JPG，精确为 2.35:1。

## 必读资源

- 首次生图前完整阅读 [references/art-direction.md](references/art-direction.md)。
- 默认版式参考图为 [assets/layout-reference.png](assets/layout-reference.png)。用它参考留白、层级和荧光配色，不复制原图人物、文字、标识或具体作品。
- 使用 [scripts/compose_cover.py](scripts/compose_cover.py) 渲染精确中文标题、日期和金句。

## 工作流

### 1. 读文章，不改写原意

提取：

1. 文章类型或栏目，默认为“职场成长日志”。
2. 一个核心矛盾或转变，例如“个人能力 ≠ 组织能力”。
3. 3–4 行封面标题，每行优先 2–6 个汉字。
4. 2–3 条直接来自文章的句子，作为底部辅助信息。
5. 文章日期。不猜测；原文有日期就沿用。

保留用户的经历、数字、业务语境和判断。不自行加入“涨粉”、“变现”、“IP 打造”或营销式标签。

### 2. 确定视觉隐喻

把核心矛盾转换为一个右侧主视觉：

- 个人与系统：一个发光人物/节点连接庞大组织网络。
- 前台与中后台：前方人物或单节点，背后是透明模块、通道和流程。
- 从经验到 AI：人类经验与数字层、数据通道和系统结构融合。

一张封面只使用一个主隐喻。不用办公室库图、城市天际线、大脑图标或泛滥电路板特写。

### 3. 生成无字底图

使用内置图像生成工具，将用户参考图标记为“style/layout reference only”。用户没有给图时，使用 `assets/layout-reference.png`。

必须在 prompt 中明确：

- exact 2.35:1 ultra-wide landscape
- left 52–56% clean white typography field
- subject and system on the right 44–48%
- white / acid green / electric cyan / hot magenta
- no text, no letters, no numbers, no logos, no watermark
- original technology-news editorial art direction; do not copy a publication logo or exact cover

不让生图模型绘制中文。

### 4. 精确排版

将生成的底图作为 `--background`，使用脚本排版。例如：

```bash
python scripts/compose_cover.py \
  --background /absolute/path/background.png \
  --out-dir /absolute/path/output \
  --basename 超级前台开始思考中后台 \
  --date 2026.07.09 \
  --title-line 当一个 \
  --title-line 超级前台 \
  --title-line 开始思考 \
  --title-line 中后台 \
  --highlight-index 3 \
  --bullet '个人的能力，不等于公司的战斗力' \
  --bullet '超级前台，需要超级中后台' \
  --bullet '一个人的速度，快不过一套系统'
```

默认将最后一行设为荧光绿强调。如果文章的核心转折在其他行，显式传入 `--highlight-index`。

### 5. 检查和迭代

必须检查：

- PNG 和 JPG 都是 1880×800。
- 标题无错字，无裁切，在缩略图中可读。
- 左侧文字不压人脸或主系统。
- 强调色只有一个主焦点。
- 无外边框、无角标框、无水印、无出版物 Logo。
- 参考图只影响版式和色彩逻辑，没有被直接复制。

优先用 JPG 做视觉检查；某些 PNG 预览器可能暂时显示黑块，应同时检查实际像素和 JPG，不要直接判定文件损坏。

每次只改一个变量，例如“收紧标题层级”或“右侧主体后移”。默认以 `_V2`、`_V3` 方式另存；只有用户明确要求替换时才覆盖。

### 6. 交付

展示 JPG 预览，同时提供 PNG 和 JPG 的绝对路径。简要说明标题层级与主视觉隐喻，不重复总结原文。
