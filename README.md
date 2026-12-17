<img src="assets/observatory.svg" width="100%" alt="Eason · Models &amp; Agents，晨光中的山间射电望远镜">

**你好，我是 Eason。** 我研究语言模型怎样使用工具、记住信息，以及人怎样判断 Agent 真的完成了任务。 [English](README.en.md)

在一次 [smolagents 实验](https://github.com/huggingface/smolagents/issues/3014#issuecomment-7707833048)里，我故意把变量名写成 `revenu`。执行器自动补成了 `revenues`，程序顺利跑完。我要的收入总额是 **79.96**，收到的却是 **`[1.0, 2.0, 3.0]`**。

五个测试里，自动纠错帮了四次忙。第五次让我更想知道，**谁能发现一个看似成功的错误？**

## 🔭 我在做的实验

### [FCode](https://github.com/Anhao1314/FCode) · 编程 Agent 的独立验收

我让两次文件写入都返回 `succeeded`，其中一次故意写错。验收器重新打开文件，把实际内容和任务要求逐字比较，拦下了 `release=wrong`。 [查看验收记录](https://github.com/Anhao1314/FCode/blob/main/flowcredit/artifacts/runtime-benchmark/latest/tasks/model-success-verifier-reject/verifier.json)

### [ClaimLedger](https://github.com/Anhao1314/ClaimLedger) · 模型该读多少记忆？

在同一组 40 个任务上，给模型全部记忆时通过了 37 个，换成摘要后通过了 35 个。平均输入从 **764 降到 237 tokens**。我更想弄清楚，哪些任务值得把原文放回来？ [对照实验](https://github.com/Anhao1314/ClaimLedger/blob/main/experiments/e2e_002/results.md)

### [FlowCredit](https://github.com/Anhao1314/flowcredit) · 算力收入能追到现金吗？

在我设计的合成案例里，可计费收入从 10 美元涨到 18 美元。账上有一笔 4 美元的回款，却没有对应的收入明细。研究助手算出涨价和用量各贡献了多少，也列出还缺哪些凭证。 [查看样例回答](https://github.com/Anhao1314/flowcredit/blob/main/agent/contracts/finch-research-test-output.example.json)

## 🧵 开源协作

**Pydantic AI** · 一个偶发失败的测试让我追到了 AnyIO 工作线程。结果已经返回，线程却可能仍持有会话引用。我用受控调度复现了这个时序，提出在垃圾回收前复用线程。维护者在[已合并的 PR](https://github.com/pydantic/pydantic-ai/pull/18478) 中引用了[我的分析](https://github.com/pydantic/pydantic-ai/issues/18340#issuecomment-7777040181)，并采用了这个测试改动。

## 💭 最近在想

固定模型，只换工具的错误反馈，Agent 能多修好多少任务？换一批没见过的任务，这个提升还在吗？

我也在 [Go2 四足机器人仿真](https://github.com/Anhao1314/go2w-locomotion/blob/main/docs/RESULTS.md)里追问类似的问题。机器人顺利拐过一个弯，究竟有多少功劳属于学到的策略，又有多少来自手写的控制规则？

---

🌱 *Life finds a way.*　生命会自己寻求出路。
