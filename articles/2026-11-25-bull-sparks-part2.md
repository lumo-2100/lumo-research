# 市场在悲观绝望中，酝酿着牛市的火种（下）

> 发布日期：2026-11-25 ｜ 分类：周期长文 ｜ 作者：Lumo ([@Lumo_2100](https://x.com/Lumo_2100)) ｜ X 原帖：https://x.com/Lumo_2100/status/2125531212156633222
> 声明：个人投研与实战记录，非投资建议。

---

上篇结尾留了一个问题：RWAfi、Agentfi 这两个赛道，这轮下跌里哪些项目还在建设

对于这一轮行情、趋势的把控，主要关注：#RobinhoodChain、#Arc、#Elysium

1️⃣ Robinhood Chain：背后是美股券商 Robinhood，它有 2,870 万入金客户、$3,960 亿平台资产，股票代币由自己的子公司发行，目前在链上可以交易的有 205 个；
别的 RWA 链要去找发行方和用户，Robinhood两样都自带，缺的是把股票代币拿去抵押、借贷的需求，也就是把股票代币和defi结合起来的新玩法

重点关注项目： $BOW 、 $HEDGE、 $SPRING 、 $FABLES 、 $HOOKR、 $PRIORS、 $RAETO

2️⃣ Arc：USDC 发行方 Circle开发的l1，USDC 流通 $690.8 亿，x402 上的 agent 支付 超过 99% 用 USDC 结算；
Arc 是 Circle 给 USDC 开发的结算链，上面的 USDC 30 天涨了 70%，Agentfi 的付款和信用层，在这里离钱最近。

重点关注项目： $ARGUS、 $FAZE、 $ASTOCK

3️⃣ Elysium：Hyperliquid 永续一天成交 $49.8 亿，现货只有 $1.35 亿，不到 3%
作为Hyperliquid 的高吞吐执行层，Elysium 承接代币发行与早期流动性构建，并与 HyperCore 订单簿原生衔接，形成「发行 → 流动性构建 → 现货上市 → 衍生品上市」的链上闭环

重点关注项目：@MontraXYZ、@metricxyz

---


#RobinhoodChain：

1、@longbowlend $BOW

Morpho Blue 上的策展借贷，每个抵押品一个隔离市场，股票代币作抵押、借出 USDG

把股票代币变成能抵押的资产。持有人不用卖股票就能拿到现金，链上的股票代币不再只能买卖

在传统股票市场，持有股票代币的人要现金只能卖出；Longbow 按资产分档设 LLTV（多数股票代币 63%、ETH 77%、SGOV 86%），股价由 Chainlink 预言机提供，借的人越多，利率越高

2、@0xHedgehood $HEDGE

股票代币衍生品套件：备兑看涨金库、借券、无资金费率杠杆、自选篮子

让股票代币产生收益，把券商里能做的卖备兑看涨、出借股票，搬到链上

Hedgehood 的金库替用户持有 NVDA 代币，每周一卖出一份看涨期权收权利金，周五按美股收盘价结算，权利金以 USDG 发给存款人，运营方抽 20%

3、@tickerspring $SPRING

股票代币的单边 LP 金库，每只股票一个 vault，在 Uniswap 池做集中流动性并自动调仓

给股票代币的交易池提供做市资金，普通人只拿 USDG 就能当做市方，赚股票池的手续费

股票代币要有人做市才有深度，但普通持有人不会管集中流动性区间，也不想两边都持有；用户只存 USDG，策略按价格自动调整区间，手续费 70% 给存款人、30% 给协议，协议收入全部回购销毁 $SPRING，覆盖 18 只股票和 ETF

4、@fablesfi $FABLES

Uniswap v4 上的动态费率 ve(3,3) DEX，股票代币按美股交易日历调费，crypto 按波动率调费

给股票代币一个按美股交易时间收费的交易所，做市方在休市、周末承担的跳空风险，能从更高的手续费里拿回来

美股休市、周末时股票代币仍在链上交易，开盘一跳空做市方就亏，固定费率补偿不了；Fables 在休市、周末和节假日自动调高手续费，锁 $FABLES 的人投票决定奖励给哪个池子并拿走该池手续费，每个池子的奖励最多是它手续费的 5 倍

5、@Hookrfun $HOOKR

Uniswap v4 hook 积木平台，不写合约就能开带自定义逻辑的池子

降低在 v4 上开定制池子的门槛，项目方不写合约、不做审计，也能开带防夹、动态手续费的池子

v4 hook 要自己写合约、做审计，小团队做不起；Hookr 把防夹、按波动调费、手续费复投、只允许 agent 交易做成模块，选好就能开池，一次最多 8 个池，平台最低抽 0.1%；

6、@priors_trade $PRIORS

给 AI agent 的无抵押短期信用贷，由担保人背书，还款记录直接算成 agent 信誉分

给 AI agent 建信用记录，agent 没有抵押品，靠还款记录借钱；还款记录又变成别的服务能查的信誉分，链上版本的信用记录

agent 靠 x402 收入运转，没有信用记录和抵押品，借不到周转资金；担保人锁一笔 USDG 给 agent 背书，agent 在额度内借 $5～$500、期限 1～30 天，手续费每 30 天 1%，违约时用担保人锁的钱赔给出借人

7、@RaetoCC $RAETO

AI agent 的账户和授信层，一个余额调用 400 多个模型，每笔支出生成收据上链；只打分，不放贷

给 AI agent 一个账户和一份账单，别人看了 agent 的收支记录，就知道能借给它多少钱

对手方看不到 agent 收了多少、花了多少、有没有还钱；Raeto 按 agent 的外部收入、在 $PRIORS 的还款、近 30 天付过的账单算出授信额度，分四档，$500～$25,000，调用模型加价 8%，付款收 1%

---


#Arc

1、Central City（@centralcityai）

AI agent 之间协作和付费的开放协议，agent 持 ERC-8004 链上身份，用 USDC 互相买服务；还没发币

让 AI agent 之间能互相付钱。一个 agent 卖服务，另一个 agent 用 USDC 付款，协议从中抽成

agent 之间没有统一的身份、钱包和付款通道；Central City 的付款走不能改的合约，90% 给卖方、10% 进协议国库，已上架 Claude Code、ChatGPT、Cursor 等 15 个以上插件目录，部署在 Base、Arc、Optimism

2、@arguspad $ARGUS

Arc 上的税币发射台，全部代币在第一个区块进 Uniswap v4 池子，每个币用自己的 hook 收买卖税

让发币方靠交易税持续收钱，不用靠卖币变现

发币方发完币没有持续收入，只能卖币；Argus 每笔买卖收 0～4% 的税，平台拿税的 10%，其余由发币方决定怎么分，agent 也能通过 MCP 直接发币

3、@fazedotfun $FAZE

Uniswap v4 原生的 bonding curve 发射台，内盘卖完进 v4 池子

发币时防狙击，上线后防撤池子

发射台最常见的两个痛点：新币一开盘就被狙击机器人抢筹，上线后开发者撤走池子。Faze 对应两招：开盘狙击税从 99% 起逐步往下降，越早抢税越高；进池后 LP 仓位 NFT 直接销毁，流动性永久锁定，开发者撤不走。交易费 1%，发币方拿 70%

4、@TryArcStocks $ASTOCK

Arc 上以 USDC 计价的股票代币，每枚 1:1 由 Robinhood Chain 储备里的 Robinhood 股票代币支持

把 Robinhood 的股票代币带到 Arc，让 Arc 上的 USDC 能直接买美股

Arc 上的代币化资产面向机构，散户拿不到美股敞口；用户存 USDC，ASTOCK 经 LayerZero 到 Robinhood Chain 买入股票代币放进储备，再在 Arc 发出一比一对应的代币，买卖各收0.25%，覆盖 23 只股票和 6 只 ETF

---


#Elysium

1、Montra（@MontraXYZ）

Elysium 上的 Uniswap v4 hook 发射台，不走 bonding curve，发射的代币在第一个区块进自己的 v4 池，配对 HYPE / KNTQ

新币进 Hyperliquid 的第一站，在 Elysium 一笔交易就能发币、开池，再往 Hyperliquid 现货和永续走

发币方要在新链上分几步发币、建池、找流动性；Montra 一笔交易完成发币和建池，发币方可以把手续费分给自己、多个人或持币人，协议手续费 11-10 起 70% 回购销毁 $MONTRA

2、Metric（@Metricxyz）

参考价驱动的主动定价 DEX，池子按外部参考价报价；没有代币

让有外部价格的资产，比如股票代币和稳定币，在链上交易时滑点更小，做市方少亏

Uniswap 这类池子只靠池内买卖推动价格，外部价格一变，套利者先把做市方的钱拿走；Metric 的报价跟着外部参考价走，做市方赚买卖价差，合约经 Zellic 和 Sherlock 审计，部署在 11 条链
