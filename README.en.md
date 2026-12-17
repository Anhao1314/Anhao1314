<img src="assets/observatory.svg" width="100%" alt="Eason · Models &amp; Agents, a radio telescope in the mountains at dawn">

**Hi, I’m Eason.** I study how language models use tools and memory, and how we can tell when an agent has actually finished a job. [中文](README.md)

In a [smolagents experiment](https://github.com/huggingface/smolagents/issues/3014#issuecomment-7707833048), I deliberately typed `revenu`. The executor silently picked `revenues` and the program ran to completion. I expected total revenue of **79.96**. I got **`[1.0, 2.0, 3.0]`**.

The fallback helped in four of my five test cases. The fifth got me thinking. **Who catches an error that looks like success?**

## 🔭 Experiments

### [FCode](https://github.com/Anhao1314/FCode) · Checking a coding agent’s work

I set up two file writes that both reported `succeeded`. One deliberately wrote the wrong value. A separate verifier opened the file, compared its contents with the task requirements and caught `release=wrong`. [Inspect the checks](https://github.com/Anhao1314/FCode/blob/main/flowcredit/artifacts/runtime-benchmark/latest/tasks/model-success-verifier-reject/verifier.json)

### [ClaimLedger](https://github.com/Anhao1314/ClaimLedger) · How much memory should a model read?

On a fixed set of 40 tasks, the model passed 37 with full memory and 35 with a short brief. The average prompt shrank from **764 to 237 tokens**. Which tasks would justify bringing the original records back? [Compare the runs](https://github.com/Anhao1314/ClaimLedger/blob/main/experiments/e2e_002/results.md)

### [FlowCredit](https://github.com/Anhao1314/flowcredit) · Following compute revenue to cash

In a synthetic case, billable revenue rose from US$10 to US$18. A US$4 payment came in, but the records didn’t tie it to that revenue. The agent separates price and usage effects, then lists the missing records needed to trace the cash. [Read the sample answer](https://github.com/Anhao1314/flowcredit/blob/main/agent/contracts/finch-research-test-output.example.json)

## 🧵 Open source

**Pydantic AI** · I traced a flaky test to a possible race. An AnyIO worker could post its result while still holding a reference to the session. I reproduced that timing and suggested reusing the worker before garbage collection. The maintainers cited [my analysis](https://github.com/pydantic/pydantic-ai/issues/18340#issuecomment-7777040181) and adopted the test change in [PR #18478](https://github.com/pydantic/pydantic-ai/pull/18478).

## 💭 Open questions

With the model fixed, how many more tasks can an agent solve if I change only the error feedback from its tools? Does that gain carry over to unseen tasks?

I ask a similar question in [Go2 quadruped simulations](https://github.com/Anhao1314/go2w-locomotion/blob/main/docs/RESULTS.md). When the robot makes a clean turn, how much credit goes to the learned policy and how much to the hand-written controller?

---

🌱 *Life finds a way.*
