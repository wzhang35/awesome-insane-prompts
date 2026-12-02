# Awesome Insane Prompts

[English](README.md) · [简体中文](README.zh-CN.md)

一张画能变成什么游戏？作者不解释自己的用意，AI 能从书页里读出多少？这里收集真实任务中的大胆问法，每条都可以追到原始出处。

16 个案例 · 最近收录 2026-12-02

## 先看结果

| 案例与提示词 | 作者展示的结果 |
| --- | --- |
| [把算法失败的尝试也画出来](#case-word-cloud)<br>Simon Willison | [<img src="https://static.simonwillison.net/static/2026/animated-word-cloud-demo.gif" alt="操作词云动画" width="175">](https://tools.simonwillison.net/animated-word-cloud)<br>[操作词云动画](https://tools.simonwillison.net/animated-word-cloud) |
| [给熟词写一条不正经的词典释义](#case-word-cards)<br>李继刚 | [<img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png" alt="看「OpenAI」词卡" width="175">](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)<br>[看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png) |
| [让 AI 先猜创作意图，再揭晓作者自述](#case-cold-read)<br>Yves-Marie Stranger | “What happens if you make the author disappear by multiplying him?”<br>[读作者与 AI 的对话](https://uthiopia.com/chatgpt-literary-critic/) |

## 按用途找案例

- **写作与创作** · [让一幅画长出自己的游戏规则](#case-fog-game) / [给熟词写一条不正经的词典释义](#case-word-cards) / [让直译、意译、文学译法同台](#case-translation-triptych) / [给角色设置终身词数余额，测试模型的写作](#case-forty-seven-words) / [让 AI 先猜创作意图，再揭晓作者自述](#case-cold-read)
- **学习与教学** · [把算法失败的尝试也画出来](#case-word-cloud) / [换个位子，由你给 AI 上课](#case-teach-the-ai) / [重建一只机器鼠，看它怎么记住迷宫](#case-relay-mouse) / [在模拟现场练一次有后果的决策](#case-simulator)
- **产品与知识工作** · [让 AI 按依赖关系来盘问你](#case-design-tree) / [让每份新资料都去改一遍旧笔记](#case-wiki-ingest) / [替顾客追问卖点到底有什么用](#case-so-what) / [拿一份市场简报试着做完整套上线物料](#case-launch-kit)
- **软件与模型评测** · [一次把三个指标都提到 100 倍](#case-hundredfold) / [让 16 个模型画同一只骑车的鹈鹕](#case-pelican)
- **日常生活** · [用一张食材照片出一道厨房盲盒题](#case-mystery-pantry)

[换一个约束](#group-challenge) · [多要一件成品](#group-make) · [和 AI 交换角色](#group-ask) · [看见中间过程](#group-explain)

<a id="group-challenge"></a>

## 换一个约束

<a id="case-hundredfold"></a>

### 一次把三个指标都提到 100 倍

原帖截图里，提问者同时追问速度、内存和包体积。模型谈到了运行时开销和删功能的代价；帖子展示到这里，没有性能测试数据。

[数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643) · 公开对话 · 原文 ZH · 2026-12-01

**原始问法**

```text
帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法
```

**准备材料** 你的应用、当前测量值，以及要保留的功能。

**可改用的问法**

```text
同样的功能，客户端启动快 100 倍、内存和安装包各缩到百分之一。
哪个目标最先碰壁？
给出一个测量方法，说明什么结果会让你改判。
```

<a id="case-pelican"></a>

### 让 16 个模型画同一只骑车的鹈鹕

Willison 用同一个简短要求试了 16 个模型，并发布了画作。看鸟脚和踏板就能比较各模型对空间关系的处理。

[Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/) · 公开作品 · 原文 EN · 2024-10-25 · [对照各模型的画作](https://github.com/simonw/pelican-bicycle/blob/main/README.md)

**原始问法**

```text
Generate an SVG of a pelican riding a bicycle
```

**准备材料** 把同一要求交给每个模型，再渲染它们返回的 SVG。

**可改用的问法**

```text
用 SVG 画一只正在蹬自行车的鹈鹕。
我会把同一句话给不同模型，然后对照脚、踏板、喙和车轮的位置。
```

<a id="case-mystery-pantry"></a>

### 用一张食材照片出一道厨房盲盒题

作者用同一张含有凤尾鱼和罐头黄桃的照片测试了三个模型。其中一个在识别时多认出一种食材；文章比较了它们提交的菜谱。

[Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results) · 作者实录 · 原文 EN · 2024-03-18

**准备材料** 拍一张能看清待用食材的照片。

**可改用的问法**

```text
这是今天的食材盲盒。
先列出认出来的食材，把拿不准的单列。
即使搭配很怪，也要设计一道用上每种已确认食材的菜，说清各自在什么时候加入。
```

<a id="case-forty-seven-words"></a>

### 给角色设置终身词数余额，测试模型的写作

原题是父母抱着新生儿时，还剩 47 个词能说。作者展示了四个模型的结果，并指出其中一个结果的计数错误。

[Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview) · 公开作品 · 原文 EN · 2025-11-12

**准备材料** 如果要比较模型，给每个模型相同的虚构情境。

**可改用的问法**

```text
主角这辈子只剩十二个词可以说。
十年没联系的妹妹打来了电话。
用一段话写出这场戏，我会数对白，也会看角色是否真的舍得这样用词。
```

<a id="case-cold-read"></a>

### 让 AI 先猜创作意图，再揭晓作者自述

Stranger 从一本书的链接问起，对话中补充内页，后来才讨论自己的创作意图。他公开了完整对话，还请模型再读一遍，尝试搁置作者后来给的解释。

[Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/) · 公开对话 · 原文 EN · 2026-09-12

**准备材料** 先给 AI 几页作品，作者笔记留到下一轮。

**可改用的问法**

```text
先读这几页，暂时别看我的创作手记。
你觉得作者怎样看待记忆？
找三处细节，再给一种也说得通的读法。
等你写完，我再把手记给你。
```

<a id="group-make"></a>

## 多要一件成品

<a id="case-fog-game"></a>

### 让一幅画长出自己的游戏规则

Mollick 分享了一个通过控制雾气探索城市的游戏。一位读者还贴出了自己加上降雨的改版。

[Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe) · 公开作品 · 原文 EN

**原始问法**

```text
use this picture as inspiration to create a working game for me.
```

**准备材料** 上传一张有场景、可供玩家探索的图。

**可改用的问法**

```text
看这幅画，挑一个玩家能改变的东西，把它变成核心玩法。
保留原有配色，给我一个能玩的第一关。
```

<a id="case-word-cards"></a>

### 给熟词写一条不正经的词典释义

李继刚发布的成品把「OpenAI」排成一张词卡，配上中文释义和拼音，用一句讽刺来点出词义与现实的距离。原提示词给出了这套写法。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org) · 公开作品 · 原文 ZH · [看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)

原话节选 · “你会用一个特殊视角来解释一个词汇”

**准备材料** 挑一个耳熟能详的词。下面用「战略对齐」举例。

**可改用的问法**

```text
给「战略对齐」写一条民间释义。
用一个冷幽默的比喻，让人看见这个词通常在什么场合出现。
把词、释义和一幅小画排成一张卡。
```

<a id="case-wiki-ingest"></a>

### 让每份新资料都去改一遍旧笔记

Karpathy 在公开的工作说明里写了资料入库、后续查询，以及定期检查过时或矛盾结论的办法。

[Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) · 公开方法 · 原文 EN · 2026-04-04

**准备材料** 一份新资料，以及 AI 可以读取和编辑的项目知识库。

**可改用的问法**

```text
对照项目知识库读这份新访谈。
把受它影响的页面改掉，每条改动链回访谈原文，与旧材料冲突的地方标出来，最后留一份改动记录。
```

<a id="case-launch-kit"></a>

### 拿一份市场简报试着做完整套上线物料

作者记录了一次 30 分钟的实验，用多个工具和多轮提示完成市场研究、文案、配图和视频。耗时是这次实验的记录。

[Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes) · 作者实录 · 原文 EN · 2023-03-25

**准备材料** 准备产品简报、受众资料和有依据的产品卖点。

**可改用的问法**

```text
根据这款教学游戏的市场资料，选定一类受众和一个核心卖点，沿用这两个决定写出落地页、发布邮件和视频分镜。
每项产品主张都要能回到简报核对。
```

<a id="group-ask"></a>

## 和 AI 交换角色

<a id="case-design-tree"></a>

### 让 AI 按依赖关系来盘问你

作者发布的 skill 会根据每轮答案重排问题。环境里能查到的事实交给 AI 自己去查。

[Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) · 公开方法 · 原文 EN

原话节选 · “Interview the user relentlessly until you reach a shared understanding.”

**准备材料** 贴出还有几个问题没决定的方案。

**可改用的问法**

```text
读完方案，先挑出凭现有信息就能决定的问题。
这一轮一起问，每题给一个建议答案；依赖我回答的问题放到下一轮。
```

<a id="case-teach-the-ai"></a>

### 换个位子，由你给 AI 上课

两位教育者给出了让 AI 当学生、让真人纠正解释的做法，也提醒 AI 有时会把师生两边的台词都说了。

[Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html) · 公开方法 · 原文 EN

**准备材料** 选一个你有把握纠错的概念。

**可改用的问法**

```text
你是刚学相关性的分析师。
自己举例讲给我听，等我批改。
挑一处修正追问我的依据，再用新例子重讲。
```

<a id="case-so-what"></a>

### 替顾客追问卖点到底有什么用

作者给出的成品把「核心卖点」和「用户买点」分开写在一张卡上。原提示词里可以看到从功能到使用场景、再到排版的过程。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org) · 公开作品 · 原文 ZH · [看卖点卡片](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png)

原话节选 · “将产品卖点转换为用户买点”

**准备材料** 一项产品功能，以及它可能帮到的一类人。

**可改用的问法**

```text
我们的标题写着「支持离线同步」。
你是一位坐在火车上的顾客，逐层追问这对你有什么用，直到说出一个具体时刻。
用顾客自己的话写成一张卡。
```

<a id="case-simulator"></a>

### 在模拟现场练一次有后果的决策

两位作者公开的模拟器提示词约定，四轮互动后安排一次会改变局面的选择，再对学习者的表现给反馈。

[Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD) · 公开方法 · 原文 EN

**准备材料** 选一个即将遇到的决定，分好你和 AI 的角色。

**可改用的问法**

```text
你演一场满座活动的场地方，我当主办方。
抛给我一个排期冲突，等我决定后再演下一步，让我的选择改变局面。
谈完再复盘。
```

<a id="group-explain"></a>

## 看见中间过程

<a id="case-word-cloud"></a>

### 把算法失败的尝试也画出来

作者给出了可操作的动画和演示动图。方框沿螺线试位置，直到新词与已有文字错开。

[Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/) · 公开作品 · 原文 EN · [操作词云动画](https://tools.simonwillison.net/animated-word-cloud)

原话节选 · “Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”

**准备材料** 提供词云排版算法或代码，再贴一段样本文字。

**可改用的问法**

```text
把词云里一个词的摆放过程做成动画。
碰撞而放弃的位置也要画出来，让我可以暂停、单步看它最后为什么落在那里。
```

<a id="case-relay-mouse"></a>

### 重建一只机器鼠，看它怎么记住迷宫

作者发布了可玩的模拟器、继电器视图和梯形逻辑图。作者没有找到原机的接线资料，模拟结果的历史准确性仍有疑问。

[rupello](https://github.com/rupello/theseus/) · 公开作品 · 原文 EN · [运行机器鼠模拟器](https://rupello.github.io/theseus/)

**准备材料** 提供机器鼠的工作描述和手头能找到的图纸。

**可改用的问法**

```text
做一个机器鼠迷宫模拟器。
每到岔路就点亮记录这次选择的继电器，再跑一遍相同迷宫让我看它记住了什么。
标出你推测的接线。
```

<a id="case-translation-triptych"></a>

### 让直译、意译、文学译法同台

原作者的提示词把「信、达、雅」三层处理放到同一张卡片上，并附有示例句。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org) · 公开方法 · 原文 ZH

原话节选 · “将用户输入按信达雅三层标准翻译为中文”

**准备材料** 一句待译原文，以及能看出谁在说话的上下文。

**可改用的问法**

```text
把这句英文译三遍。
先忠实保留字面意思，再让它在这段对话里说得通，最后压成一句有文学感的短句。
把三个版本和原文并排。
```

## 投稿与纠错

[提交案例或复用结果](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)，附上原作者、具体问法和能看到的结果。

[更正来源或申请移除](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [案例数据](data/cases.json)
