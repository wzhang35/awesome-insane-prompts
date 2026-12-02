# Awesome Insane Prompts

[English](README.md) · [简体中文](README.zh-CN.md)

一张画能当游戏规则吗？把词云算法做成可以暂停的动画，会看见什么？这里收集人们在真实任务里换个问法的尝试。

每条都有原始出处、来源实际展示的结果，以及一段可以改用的问法。框内的提示词是本站改写；标明的原话节选保留原语言。

## 从这 16 个案例开始

- [换一个约束](#group-challenge) · [一次把三个指标都提到 100 倍](#case-hundredfold) / [让 16 个模型画同一只骑车的鹈鹕](#case-pelican) / [用一张食材照片出一道厨房盲盒题](#case-mystery-pantry) / [给角色设置终身词数余额，测试模型的写作](#case-forty-seven-words) / [让 AI 先猜创作意图，再揭晓作者自述](#case-cold-read)
- [多要一件成品](#group-make) · [让一幅画长出自己的游戏规则](#case-fog-game) / [给熟词写一条不正经的词典释义](#case-word-cards) / [让每份新资料都去改一遍旧笔记](#case-wiki-ingest) / [拿一份市场简报试着做完整套上线物料](#case-launch-kit)
- [和 AI 交换角色](#group-ask) · [让 AI 按依赖关系来盘问你](#case-design-tree) / [换个位子，由你给 AI 上课](#case-teach-the-ai) / [替顾客追问卖点到底有什么用](#case-so-what) / [在模拟现场练一次有后果的决策](#case-simulator)
- [看见中间过程](#group-explain) · [把算法失败的尝试也画出来](#case-word-cloud) / [重建一只机器鼠，看它怎么记住迷宫](#case-relay-mouse) / [让直译、意译、文学译法同台](#case-translation-triptych)

<a id="group-challenge"></a>

## 换一个约束

<a id="case-hundredfold"></a>

### 一次把三个指标都提到 100 倍

原话节选 · “还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法”

> 同样的功能，客户端启动快 100 倍、内存和安装包各缩到百分之一。哪个目标最先碰壁？给出一个测量方法，说明什么结果会让你改判。

原帖截图里，提问者同时追问速度、内存和包体积。模型谈到了运行时开销和删功能的代价；帖子展示到这里，没有性能测试数据。

公开对话 · [数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643)

<a id="case-pelican"></a>

### 让 16 个模型画同一只骑车的鹈鹕

原话节选 · “Generate an SVG of a pelican riding a bicycle”

> 用 SVG 画一只正在蹬自行车的鹈鹕。我会把同一句话给不同模型，然后对照脚、踏板、喙和车轮的位置。

Willison 用同一个简短要求试了 16 个模型，并发布了画作。看鸟脚和踏板就能比较各模型对空间关系的处理。

公开作品 · [Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/)

<a id="case-mystery-pantry"></a>

### 用一张食材照片出一道厨房盲盒题

> 这是今天的食材盲盒。先列出认出来的食材，把拿不准的单列。即使搭配很怪，也要设计一道用上每种已确认食材的菜，说清各自在什么时候加入。

作者用同一张含有凤尾鱼和罐头黄桃的照片测试了三个模型。其中一个在识别时多认出一种食材；文章比较了它们提交的菜谱。

作者实录 · [Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results)

<a id="case-forty-seven-words"></a>

### 给角色设置终身词数余额，测试模型的写作

> 主角这辈子只剩十二个词可以说。十年没联系的妹妹打来了电话。用一段话写出这场戏，我会数对白，也会看角色是否真的舍得这样用词。

原题是父母抱着新生儿时，还剩 47 个词能说。作者展示了四个模型的结果，并指出其中一个结果的计数错误。

公开作品 · [Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview)

<a id="case-cold-read"></a>

### 让 AI 先猜创作意图，再揭晓作者自述

> 先读这几页，暂时别看我的创作手记。你觉得作者怎样看待记忆？找三处细节，再给一种也说得通的读法。等你写完，我再把手记给你。

Stranger 从一本书的链接问起，对话中补充内页，后来才讨论自己的创作意图。他公开了完整对话，还请模型再读一遍，尝试搁置作者后来给的解释。

公开对话 · [Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/)

<a id="group-make"></a>

## 多要一件成品

<a id="case-fog-game"></a>

### 让一幅画长出自己的游戏规则

原话节选 · “use this picture as inspiration to create a working game for me.”

> 看这幅画，挑一个玩家能改变的东西，把它变成核心玩法。保留原有配色，给我一个能玩的第一关。

Mollick 分享了一个通过控制雾气探索城市的游戏。一位读者还贴出了自己加上降雨的改版。

公开作品 · [Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe)

<a id="case-word-cards"></a>

### 给熟词写一条不正经的词典释义

原话节选 · “你会用一个特殊视角来解释一个词汇”

> 给「战略对齐」写一条民间释义。用一个冷幽默的比喻，让人看见这个词通常在什么场合出现。把词、释义和一幅小画排成一张卡。

《汉语新解》的原提示词把讽刺、比喻和 SVG 排版写在一起，给「委婉」留了一条示例释义。

公开方法 · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org)

<a id="case-wiki-ingest"></a>

### 让每份新资料都去改一遍旧笔记

> 对照项目知识库读这份新访谈。把受它影响的页面改掉，每条改动链回访谈原文，与旧材料冲突的地方标出来，最后留一份改动记录。

Karpathy 在公开的工作说明里写了资料入库、后续查询，以及定期检查过时或矛盾结论的办法。

公开方法 · [Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

<a id="case-launch-kit"></a>

### 拿一份市场简报试着做完整套上线物料

> 根据这款教学游戏的市场资料，选定一类受众和一个核心卖点，沿用这两个决定写出落地页、发布邮件和视频分镜。每项产品主张都要能回到简报核对。

作者记录了一次 30 分钟的实验，用多个工具和多轮提示完成市场研究、文案、配图和视频。耗时是这次实验的记录。

作者实录 · [Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes)

<a id="group-ask"></a>

## 和 AI 交换角色

<a id="case-design-tree"></a>

### 让 AI 按依赖关系来盘问你

原话节选 · “Interview the user relentlessly until you reach a shared understanding.”

> 读完方案，先挑出凭现有信息就能决定的问题。这一轮一起问，每题给一个建议答案；依赖我回答的问题放到下一轮。

作者发布的 skill 会根据每轮答案重排问题。环境里能查到的事实交给 AI 自己去查。

公开方法 · [Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)

<a id="case-teach-the-ai"></a>

### 换个位子，由你给 AI 上课

> 你是刚学相关性的分析师。自己举例讲给我听，等我批改。挑一处修正追问我的依据，再用新例子重讲。

两位教育者给出了让 AI 当学生、让真人纠正解释的做法，也提醒 AI 有时会把师生两边的台词都说了。

公开方法 · [Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html)

<a id="case-so-what"></a>

### 替顾客追问卖点到底有什么用

原话节选 · “将产品卖点转换为用户买点”

> 我们的标题写着「支持离线同步」。你是一位坐在火车上的顾客，逐层追问这对你有什么用，直到说出一个具体时刻。用顾客自己的话写成一张卡。

原提示词先从功能转到顾客的使用场景，再提炼顾客得到的好处，最后排成 SVG 卡片。

公开方法 · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org)

<a id="case-simulator"></a>

### 在模拟现场练一次有后果的决策

> 你演一场满座活动的场地方，我当主办方。抛给我一个排期冲突，等我决定后再演下一步，让我的选择改变局面。谈完再复盘。

两位作者公开的模拟器提示词约定，四轮互动后安排一次会改变局面的选择，再对学习者的表现给反馈。

公开方法 · [Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD)

<a id="group-explain"></a>

## 看见中间过程

<a id="case-word-cloud"></a>

### 把算法失败的尝试也画出来

原话节选 · “Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”

> 把词云里一个词的摆放过程做成动画。碰撞而放弃的位置也要画出来，让我可以暂停、单步看它最后为什么落在那里。

作者给出了可操作的动画和演示动图。方框沿螺线试位置，直到新词与已有文字错开。

公开作品 · [Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/)

<a id="case-relay-mouse"></a>

### 重建一只机器鼠，看它怎么记住迷宫

> 做一个机器鼠迷宫模拟器。每到岔路就点亮记录这次选择的继电器，再跑一遍相同迷宫让我看它记住了什么。标出你推测的接线。

作者发布了可玩的模拟器、继电器视图和梯形逻辑图。作者没有找到原机的接线资料，模拟结果的历史准确性仍有疑问。

公开作品 · [rupello](https://github.com/rupello/theseus/)

<a id="case-translation-triptych"></a>

### 让直译、意译、文学译法同台

原话节选 · “将用户输入按信达雅三层标准翻译为中文”

> 把这句英文译三遍。先忠实保留字面意思，再让它在这段对话里说得通，最后压成一句有文学感的短句。把三个版本和原文并排。

原作者的提示词把「信、达、雅」三层处理放到同一张卡片上，并附有示例句。

公开方法 · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org)

## 提交案例

[提交原始链接](https://github.com/wzhang35/awesome-insane-prompts/issues/new)，附上具体问法和原帖展示的结果。复用过某条的话，也欢迎贴上你的改动和结果。

[JSON](data/cases.json)
