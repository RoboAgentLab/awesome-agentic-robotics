# Agent as Policy

[Home](../README.md) · [Infrastructure](infrastructure.md) · [Self-Evolver](self-evolver.md)

Agents direct robot task execution by selecting behaviors, orchestrating tools, or writing executable task logic. The observation interface and execution authority are separate axes.

| Axis | Category | Meaning |
| --- | --- | --- |
| Observation | O1 — Sensory input | Images, proprioception, touch, or other sensory inputs. Perception constructed by the agent remains O1. |
| Observation | O2 — Perception tools | Supplied perception outputs or callable perception services. |
| Observation | O3 — Privileged state | Simulator state unavailable through ordinary robot sensing. |
| Execution | A1 — Behavior Selection | Choose behaviors, continuous targets, or trajectories for a fixed code-based or learned executor. |
| Execution | A2 — Tool Orchestration | Select existing execution APIs and supply arguments. |
| Execution | A3 — Code Synthesis | Write execution logic, such as conditions, loops, or intermediate computations. |

**Code / Model in A1 describes the executor, not the deciding agent.** Calling a Python API does not by itself establish A3. A project can appear in multiple cells because its documented configurations differ.

Demonstration reports are identified by source type. Dexterous Astra, DexGPT, Sphere Retargeting, Wuji Video Retargeting and Real2Sim System-ID describe development-time constructions; they do not establish general reactive robot policies. DexGPT reports a failed penetration acceptance test, and the microphone example in Real2Sim System-ID is kinematic replay with failed dynamics. Innate ICL links to an unmerged implementation pull request.

Configuration notes: ASPIRE-CaP identifies the O2/A1 Code configuration of ASPIRE. NavGPT-3's sensory ablations are listed; its full observed-map A2 configuration is not assigned an observation category while map provenance remains unresolved.

Engineering resource: [NVIDIA Agent Skills](https://github.com/NVIDIA/skills) includes a CAD-to-SimReady workflow for asset conversion, physics assignment and validation.

Implementation resource: [ManiMux](https://github.com/SII-LiuLab/manimux) deploys RPent with RGB and robot-state observations and fixed motion/VLA tools (O1/A2). It succeeds [ManiUniCon](https://github.com/Universal-Control/ManiUniCon) and provides robot interfaces, execution scheduling and experiment records.

GALATEA is included for deployment-time video motion planning through a fixed learned tracker. RoboHarness (BinceQu) retains V1 tool orchestration and adds V2 workspace code synthesis; the paper's reported results use V1.

## Browse

- [O1 / A1 Code](#o1-a1-code)
- [O1 / A1 Model](#o1-a1-model)
- [O1 / A2](#o1-a2)
- [O1 / A3](#o1-a3)
- [O2 / A1 Code](#o2-a1-code)
- [O2 / A1 Model](#o2-a1-model)
- [O2 / A2](#o2-a2)
- [O2 / A3](#o2-a3)
- [O3 / A1 Code](#o3-a1-code)
- [O3 / A1 Model](#o3-a1-model)
- [O3 / A2](#o3-a2)
- [O3 / A3](#o3-a3)
- [Policy](#policy-role)

<a id="o1-a1-code"></a>

## O1 / A1 Code

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Franka-LLM: A Conversational Framework for Human-Robot Collaborative Manipulation with Distributed Generative AI models](https://arxiv.org/abs/2606.06061) | 2026 | Paper | <a href="https://github.com/cogrob-tuni/franka-llm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [nanoAstra: A Glimpse of Training VLMs as Foundation Models for Robotic Manipulation](https://arxiv.org/abs/2611.29338) | 2026 | Paper · [Project](https://nanoastra.github.io/) | — |
| [ACDC: Agentic Aerial Cinematography: From Dialogue Cues to Cinematic Trajectories](https://openreview.net/forum?id=AVqVpgtKYF) | 2026 | Paper | — |
| [AgentRob: From Virtual Forum Agents to Hijacked Physical Robots](https://arxiv.org/abs/2602.13591v1) | 2026 | Paper | — |
| [RoboProbe: An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170) | 2026 | Paper | <a href="https://github.com/RoboProbe/RoboProbe"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Astranomy: An Empirical Study of GPT-6 Astra as a Native Robot Policy](https://research.nvidia.com/labs/srl/projects/astranomy/) | 2026 | Project / report | — |
| [AtlasVA: Self-Evolving Visual Skill Memory for Teacher-Free VLM Agents](https://arxiv.org/abs/2605.17933) | 2026 | Paper | <a href="https://github.com/wangpan-ustc/AtlasVA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BeyondCSe: Beyond the Current Scene: Event-Referential Grasping with Active View Selection](https://corl2026-memory.github.io/papers/022.pdf) | 2026 | Paper | — |
| [Astra-RoboMME: Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation?](https://arxiv.org/abs/2610.17350) | 2026 | Paper | <a href="https://github.com/jackbjed/embodied-astra-robomme"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embody: Claude plays robotics](https://www.anthropic.com/research/claude-plays-robotics) | 2026 | Research blog | — |
| [CMMR-VLN: Vision-and-Language Navigation via Continual Multimodal Memory Retrieval](https://arxiv.org/html/2603.07997) | 2026 | Paper | — |
| [CommCP: Efficient Multi-Agent Coordination via LLM-Based Communication with Conformal Prediction](https://arxiv.org/abs/2602.06038) | 2026 | Paper · [Project](https://comm-cp.github.io/) | <a href="https://github.com/tasl-lab/CommCP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Contact Code: A Typed Program Interface for Measurable and Repairable Contact-Rich Manipulation](https://openreview.net/forum?id=78L8T5nsLM) | 2026 | Paper | — |
| [Contextual Safety: Contextual Safety Reasoning and Grounding for Open-World Robots](https://arxiv.org/abs/2602.19983) | 2026 | Paper | — |
| [DrivingBench: Can Vision-Language Models Drive a Toyota Corolla?](https://arxiv.org/abs/2609.38948v1) | 2026 | Paper | <a href="https://github.com/aditya-ramabadran/drivingbench_harness_code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MIP: Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation](https://arxiv.org/abs/2607.26148) | 2026 | Paper | <a href="https://github.com/jianzhou0420/MIP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation](https://arxiv.org/abs/2608.17512) | 2026 | Paper | <a href="https://github.com/ZJU-OmniAI/Embodied-Navigator"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied-R1.5: Evolving Physical Intelligence via Embodied Foundation Models](https://arxiv.org/abs/2606.11324) | 2026 | Paper · [Project](https://embodied-r.github.io/) | <a href="https://github.com/pickxiguapi/Embodied-R1.5"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FastHarness: Experience-Driven Review Scheduling for Vision-Language-Action Policies](https://arxiv.org/abs/2610.31427) | 2026 | Paper | <a href="https://github.com/FastHarness/fast-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Sudo Foundation Skills: Foundation Skills: Infrastructure for General Physical Intelligence](https://www.sudo.ai/blog/sudo-skill-foundation-model) | 2026 | Project / report | — |
| [LLM-LIBERO: From Reasoning to Action: Benchmarking Frontier AI Models on LIBERO-10 Robot Manipulation Tasks](https://arxiv.org/abs/2610.30051) | 2026 | Paper | <a href="https://github.com/IRVLUTD/LLM_LIBERO"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agent2Act: Frontier LLMs Enter the World of Robotics: A Cross-Model Evaluation on RoboColiseum](https://robocoliseum.ai/techreport/agent2act) | 2026 | Project / report · [RoboColiseum Season II paper](https://arxiv.org/abs/2611.27042v2) | <a href="https://github.com/AgibotTech/genie_sim/tree/main/source/agent2act"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | 2026 | Paper · [Project](https://nus-lins-lab.github.io/goalvlaweb/) | <a href="https://github.com/chenhn02/Goal-VLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TacTalent: GPT-6 Astra Is a Native Visuo-Tactile Policy for Contact-Rich Manipulation](https://arxiv.org/abs/2610.26846) | 2026 | Paper | — |
| [GTA-2: A Multi-VLM Framework for Synthesizing Robot Manipulation Skills via Grounded Task Axes](https://arxiv.org/abs/2609.09808) | 2026 | Paper | <a href="https://github.com/gta2-project/GTA-2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HAM-VLN: Harnessing Hierarchical Agentic Memory for Zero-Shot Vision-and-Language Navigation](https://arxiv.org/html/2607.29600v1) | 2026 | Paper | — |
| [HandsOn GPT-6: HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation](https://arxiv.org/abs/2610.26765) | 2026 | Paper · [Project](https://llltttwww.github.io/HandsOn-website/) | <a href="https://github.com/TsinghuaC3I/HandsOn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SenseNova-RoboRSI: Has GPT-6-Astra Achieved Embodied Intelligence?](https://arxiv.org/abs/2610.22471) | 2026 | Paper · [Action-review experiments](https://huggingface.co/blog/sensenova/roborsi) | <a href="https://github.com/OpenSenseNova/SenseNova-RoboRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EBench-Astra: How Far Does a Frontier Agent Get as an Embodied Policy?](https://internrobotics.github.io/EBench-Astra-Tech-Report/) | 2026 | Paper | <a href="https://github.com/InternRobotics/EBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robot Memory Benchmarks: How Hard Are Current Robot Memory Benchmarks for Agentic Harnesses?](https://openreview.net/forum?id=z5FsJD37Dj) | 2026 | Paper | — |
| [ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds](https://arxiv.org/abs/2611.32649) | 2026 | Paper · [Project](https://iclworld.github.io/) | <a href="https://github.com/ICLWorld/ICLWorld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GPT-Policy: In-Context Robot Learning with VLM Agents](https://arxiv.org/abs/2609.19138) | 2026 | Paper | <a href="https://github.com/cheng-haha/GPT-Policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884) | 2026 | Paper | <a href="https://github.com/insight-vla/insight"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Inspect Robots: Evaluating the Capabilities and Safety of Embodied AI](https://arxiv.org/abs/2610.06306) | 2026 | Paper | <a href="https://github.com/robocurve/inspect-robots"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GPT-GEAR: Large Multimodal Models for Direct Robot Control: GPT-6 as a Beginning](https://arxiv.org/abs/2610.28259) | 2026 | Paper · [Project](https://6uooon9.github.io/GPT-GEAR) | <a href="https://github.com/6UOOON9/GPT-GEAR"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Dream2Fix: Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | 2026 | Paper | — |
| [LEXP: Learning from Physical Experience: Context-Space Adaptation for Robotic Manipulation](https://arxiv.org/abs/2610.41320) | 2026 | Paper · [Project](https://hatty-z.github.io/LearnFromExperience/) | — |
| [LIBERO-Agent: Evaluating General-Purpose Agents for Direct Embodied Manipulation](https://arxiv.org/abs/2609.39507v1) | 2026 | Paper | — |
| [PhysLadder: LLM4Robot-Bench: How Far Can GPT-6 Astra Go in Robotic Manipulation? A Hierarchical, Paired Sim-Real Benchmark](https://arxiv.org/abs/2610.34527) | 2026 | Paper · [Project](https://physladder-benchmark.com/) | <a href="https://github.com/PhysLadder-Benchmark/PhysLadder"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Pi0.5-CALL: Make π0.5 Learn to Call Astra for Reliable Robot Manipulation](https://arxiv.org/abs/2610.14117) | 2026 | Paper · [Project](https://kykgeek.github.io/Pi05_CALL_Astra/) | — |
| [ManiSkillFormer: Demonstration-Free Compositional Manipulation via Geometric Contracts and Agentic Skill Graph](https://arxiv.org/abs/2609.16331) | 2026 | Paper | — |
| [NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime](https://arxiv.org/abs/2610.10787) | 2026 | Paper | <a href="https://github.com/metacognitionai/NavGPT-3"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NavHarness: Adaptive Goals for Agentic Vision-Language Navigation](https://arxiv.org/abs/2609.39915v1) | 2026 | Paper · [Project](https://Navharness.github.io) | — |
| [Navi-Agent: Unlocalized Monocular Navigation Agent](https://arxiv.org/abs/2609.20388v1) | 2026 | Paper | — |
| [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | 2026 | Paper | <a href="https://github.com/jiahui-fu/NovaPlan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [One-Step Planner: Unified Observation and Decision-Making with Vision-Language Models](https://icra2026-rigorous-perception.github.io/pdf/yoo2026.pdf) | 2026 | Paper | — |
| [OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation toward Safety and Efficiency](https://arxiv.org/abs/2603.10682v1) | 2026 | Paper | — |
| [Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use](https://arxiv.org/abs/2612.15470) | 2026 | Paper · [Project](https://manifoldai-research.github.io/phycoder/) | — |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [ProAgent-Physical: Proactive Physical AI through Continuous Observation and Timely Intervention](https://arxiv.org/abs/2610.16967) | 2026 | Paper | — |
| [ReTrace: Cross-Stage Failure Attribution for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2610.15814) | 2026 | Paper | — |
| [RoboAgent: Chaining Basic Capabilities for Embodied Task Planning](https://arxiv.org/abs/2604.07774) | 2026 | Paper | <a href="https://github.com/woyut/RoboAgent_CVPR26"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboARCade: Benchmarking Agentic Robot Control](https://arxiv.org/abs/2611.08209) | 2026 | Paper · [Project](https://roboarcade.org/) | <a href="https://github.com/Satvik1701/RoboARCade"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboColosseum (Open Track): RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild](https://arxiv.org/abs/2611.02497) | 2026 | Paper · [Project](https://robocolosseum.ai/) | <a href="https://github.com/RoboColosseum/robocolosseum-policy-server"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboHarm](https://github.com/robocurve/roboharm) | 2026 | Software repository | <a href="https://github.com/robocurve/roboharm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboICL: Embodied In-Context Learning with GPT-6 Astra](https://arxiv.org/abs/2609.34261) | 2026 | Paper | <a href="https://github.com/Mosi-AI/RoboICL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboQuest: Generalist Physical Agents that Search, Inspect and Test](https://arxiv.org/html/2610.10388v1) | 2026 | Paper · [Project](https://declare-lab.github.io/RoboQuest/) | <a href="https://github.com/declare-lab/RoboQuest"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embed2Evolve: Robota-Embed: Unified VLA Embeddings for Robot In-Context Learning and Evolution](https://arxiv.org/abs/2610.19495) | 2026 | Paper | — |
| [RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409) | 2026 | Paper | <a href="https://github.com/robotworldai/robotworld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ROSWORLD: When Digital Task Competence Meets Physical Execution](https://arxiv.org/abs/2611.27467) | 2026 | Paper | — |
| [SPAR: Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment](https://arxiv.org/abs/2612.22941) | 2026 | Paper | <a href="https://github.com/manyuan97/spar"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SCIP: Self-Correcting Imaginative Planning for VLM Embodied Agents](https://openreview.net/forum?id=aPS3938Wc2) | 2026 | Paper | — |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | — |
| [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | 2026 | Paper | <a href="https://github.com/showlab/Show-Harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GPT-as-Policy: Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies](https://arxiv.org/abs/2609.38537) | 2026 | Paper · [Project](https://galaxygeneralrobotics.github.io/astra-policy/) | <a href="https://github.com/anonymous-report-421/GPT-as-Policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TacZero: Training-Free Peg Insertion Using a General-Purpose Vision-Language Model with Tactile Feedback](https://arxiv.org/abs/2610.07621) | 2026 | Paper | — |
| [Bitter Lesson: The Bitter Lesson Comes to Robotics](https://arxiv.org/abs/2610.25287) | 2026 | Paper | — |
| [SCOPER: Towards a Systematic Study of Embodied System 2 over Full Task Execution Cycles](https://arxiv.org/abs/2610.17657) | 2026 | Paper · [Project](https://vfishc.github.io/scoper/) | <a href="https://github.com/vfishc/scoper"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PEAR: Training Reasoning Models in Simulation to Natively Use Real Robots](https://mit-han-lab.github.io/pear-blog/paper.pdf) | 2026 | Paper · [Project](https://mit-han-lab.github.io/pear-blog/) | <a href="https://github.com/mit-han-lab/pear"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboDawn: Transferring the Intelligence of VLMs to Robotic Control](https://arxiv.org/abs/2609.22966v1) | 2026 | Paper · [Project](https://robodawn.top/) | <a href="https://github.com/Hugo-AGI/RoboDawn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control](https://arxiv.org/abs/2609.19554v1) | 2026 | Paper | <a href="https://github.com/zhangzhongbo2213/VABench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VIA: Visual Interface Agent for Robot Control](https://arxiv.org/abs/2607.11119) | 2026 | Paper | <a href="https://github.com/hengyuan-hu/via"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EASG: VLMs are Native Action Models: Unleashing the Manipulation Capabilities of VLMs with Explicit Action-Space Grounding](https://arxiv.org/abs/2610.12832) | 2026 | Paper · [Project](https://general-robo.github.io/EASG/) | <a href="https://github.com/General-Robo/EASG"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SE3 Labs: Where Should a Robot's Intelligence Live? Code-as-Policy versus Agentic Control](https://se3labs.ai/blog/agentic-vs-code-as-policy/) | 2026 | Blog | — |
| [MissionBench: Zero-Shot Mission-Level Evaluation for Aerial MLLM Agents](https://arxiv.org/abs/2607.22014v1) | 2026 | Paper · [Project](https://gomtae.github.io/publications/missionbench) | <a href="https://github.com/FraunhoferIVI/MissionBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Arcadia: Toward a Full-Lifecycle Framework for Embodied Lifelong Learning](https://arxiv.org/abs/2512.00076) | 2025 | Paper | <a href="https://github.com/Embodied-Arcadia/EmbodiedKit"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AIC MLLM: Autonomous Interactive Correction MLLM for Robust Robotic Manipulation](https://proceedings.mlr.press/v270/xiong25a.html) | 2025 | Paper | — |
| [DriveMLM: aligning multi-modal large language models with behavioral planning states for autonomous driving](https://doi.org/10.1007/s44267-025-00095-w) | 2025 | Paper | — |
| [EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents](https://proceedings.mlr.press/v267/yang25f.html) | 2025 | Paper | <a href="https://github.com/EmbodiedBench/EmbodiedBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FSD: From Seeing to Doing: Bridging Reasoning and Decision for Robotic Manipulation](https://arxiv.org/abs/2505.08548) | 2025 | Paper | <a href="https://github.com/pickxiguapi/Embodied-FSD"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gemini ER: Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020) | 2025 | Paper | — |
| [AutoAsk: Grounding Multimodal LLMs to Embodied Agents that Ask for Help with Reinforcement Learning](https://arxiv.org/abs/2504.00907) | 2025 | Paper | — |
| [LACY: A Vision-Language Model-based Language-Action Cycle for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2511.02239) | 2025 | Paper | — |
| [OmniVIC: A Self-Improving Variable Impedance Controller with Vision-Language In-Context Learning for Safe Robotic Manipulation](https://arxiv.org/abs/2510.17150) | 2025 | Paper | — |
| [OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning](https://arxiv.org/abs/2505.11917) | 2025 | Paper · [Project](https://one-two-vla.github.io/) | <a href="https://github.com/Fanqi-Lin/OneTwoVLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysicalAgent: Towards General Cognitive Robotics with Foundation World Models](https://arxiv.org/abs/2509.13903) | 2025 | Paper | — |
| [RoboPoint Goals: RoboPoint: A Vision-Language Model for Spatial Affordance Prediction in Robotics](https://proceedings.mlr.press/v270/yuan25c.html) | 2025 | Paper · [Project](https://robo-point.github.io/) | <a href="https://github.com/wentaoyuan/RoboPoint"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotxR1: Enabling Embodied Robotic Intelligence on Large Language Models through Closed-Loop Reinforcement Learning](https://arxiv.org/abs/2505.03238) | 2025 | Paper | — |
| [WMNav: Integrating Vision-Language Models into World Models for Object Goal Navigation](https://doi.org/10.1109/iros60139.2025.11246684) | 2025 | Paper | <a href="https://github.com/B0B8K1ng/WMNavigation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLM-FR: Automating Robot Failure Recovery Using Vision-Language Models With Optimized Prompts](https://arxiv.org/abs/2409.03966) | 2024 | Paper | <a href="https://github.com/hychen-naza/Robot_ErrorRecovery_VLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LimSim++: A Closed-Loop Platform for Deploying Multimodal LLMs in Autonomous Driving](https://arxiv.org/abs/2402.01246) | 2024 | Paper | <a href="https://github.com/PJLab-ADG/LimSim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManipLLM: Embodied Multimodal Large Language Model for Object-Centric Robotic Manipulation](https://openaccess.thecvf.com/content/CVPR2024/html/Li_ManipLLM_Embodied_Multimodal_Large_Language_Model_for_Object-Centric_Robotic_Manipulation_CVPR_2024_paper.html) | 2024 | Paper · [Project](https://sites.google.com/view/manipllm) | <a href="https://github.com/clorislili/ManipLLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PIVOT: Iterative Visual Prompting Elicits Actionable Knowledge for VLMs](https://proceedings.mlr.press/v235/nasiriany24a.html) | 2024 | Paper | — |
| [Polaris: Open-ended Interactive Robotic Manipulation via Syn2Real Visual Grounding and Large Language Models](https://arxiv.org/abs/2408.07975) | 2024 | Paper · [Project](https://star-uu-wang.github.io/Polaris/) | — |
| [Multimodal Driving Tokens: Prompting Multi-Modal Tokens to Enhance End-to-End Autonomous Driving Imitation Learning with LLMs](https://doi.org/10.1109/icra57147.2024.10611614) | 2024 | Paper | — |
| [RT-Grasp: Reasoning Tuning Robotic Grasping via Multi-modal Large Language Model](https://arxiv.org/abs/2411.05212) | 2024 | Paper | — |
| [Wonderful Team: Zero-Shot Physical Task Planning with Visual LLMs](https://arxiv.org/abs/2407.19094) | 2024 | Paper | <a href="https://github.com/wonderful-team-robotics/wonderful_team_robotics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ViLa: Look Before You Leap: Unveiling the Power of GPT-4V in Robotic Vision-Language Planning](https://arxiv.org/abs/2311.17842) | 2023 | Paper | — |
| [EmbodiedJev](https://github.com/FBddcz/embodied-jev) | — | Repository | <a href="https://github.com/FBddcz/embodied-jev"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [quackd](https://github.com/rokbenko/quackd) | — | Repository | <a href="https://github.com/rokbenko/quackd"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o1-a1-model"></a>

## O1 / A1 Model

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [2AM: Grounding Agent-Side Memory as Guidance for Steerable Action Models in Long-Horizon Manipulation](https://arxiv.org/abs/2609.11308) | 2026 | Paper | — |
| [ABot-N1: Toward a General Visual Language Navigation Foundation Model](https://arxiv.org/abs/2607.10383) | 2026 | Paper · [Project](https://amap-cvlab.github.io/ABot-Navigation/ABot-N1/) | <a href="https://github.com/amap-cvlab/ABot-Navigation/tree/ABotN-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ActiveArena-Plan: ActiveArena: Benchmarking and Understanding Active Perception in Robotic Manipulation](https://arxiv.org/abs/2609.24124) | 2026 | Paper · [Project](https://leeibo.github.io/ActiveArena) | <a href="https://github.com/leeibo/ActiveArena"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AllDayNav: Lifelong Navigation via Real-World Reinforcement Learning](https://arxiv.org/abs/2606.10927) | 2026 | Paper | — |
| [AR-WAM: A Visual-Conditioned Agent-Ready World Action Model for Robotic Manipulation](https://arxiv.org/abs/2609.23578v1) | 2026 | Paper | — |
| [Atomic-WAM: Execution-Grounded Atomic-Motion Reasoning for World Action Models](https://arxiv.org/abs/2610.20157) | 2026 | Paper · [Project](https://ssj9596.github.io/Atomic-WAM-project/) | <a href="https://github.com/ssj9596/Atomic-WAM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AtomicVLA: Unlocking the Potential of Atomic Skill Learning in Robots](https://arxiv.org/abs/2603.07648) | 2026 | Paper | <a href="https://github.com/zhanglk9/AtomicVLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Bridging Frontier Reasoning: Bridging Frontier Reasoning and Robot Execution: From Autonomous Demonstration Generation to Dense Language Supervision](https://arxiv.org/abs/2610.03615v1) | 2026 | Paper | — |
| [Astra on RoboMME: Can Astra Solve RoboMME without Breaking the Bank?](https://arxiv.org/abs/2611.06184) | 2026 | Paper | <a href="https://github.com/bingaochen/Astra-on-RoboMME"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embody: Claude plays robotics](https://www.anthropic.com/research/claude-plays-robotics) | 2026 | Research blog | — |
| [CoachSI: Self-Improvement of Robot Policies with a Language Coach](https://arxiv.org/abs/2611.25529v1) | 2026 | Paper · [Project](https://tlxhlll.github.io/CoachSI/) | — |
| [Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation](https://arxiv.org/abs/2607.05377) | 2026 | Paper | — |
| [Critic in the Loop: A Tri-System VLA Framework for Robust Long-Horizon Manipulation](https://arxiv.org/abs/2603.05185) | 2026 | Paper | — |
| [CycleVLA: Proactive Self-Correcting Vision-Language-Action Models via Subtask Backtracking and Minimum Bayes Risk Decoding](https://arxiv.org/abs/2601.02295) | 2026 | Paper | <a href="https://github.com/dannymcy/cyclevla_code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DeCo: Task Decomposition and Skill Composition for Zero-Shot Generalization in Long-Horizon 3D Manipulation](https://doi.org/10.1109/lra.2026.3666363) | 2026 | Paper | <a href="https://github.com/chenzixuan99/RoboHiMan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Semantic Handoff: Diagnosing Semantic Handoff Failures in Agent-Orchestrated Vision-Language-Action Skill Composition](https://arxiv.org/abs/2607.06256) | 2026 | Paper | — |
| [DIRECT: When and Where Should You Allocate Test-Time Compute in Embodied Planners?](https://arxiv.org/abs/2606.12402) | 2026 | Paper · [Project](https://jadee-dao.github.io/direct/) | — |
| [DuoMind: Enabling Distributed Multi-Robot Coordination with Semantic Communication](https://arxiv.org/abs/2610.02161v1) | 2026 | Paper · [Project](https://hanchuzhou.github.io/duomind_project_page/) | <a href="https://github.com/ucd-dare/DuoMind"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness](https://arxiv.org/abs/2611.31201) | 2026 | Paper · [Project](https://dravenalg.github.io/projects/Embo-Harness/) | <a href="https://github.com/DravenALG/Embo-Harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Fast Plans: Fast Plans, Faithful Actions: Closing the Planning-Execution Gap in Hierarchical Vision-Language-Action Models](https://arxiv.org/abs/2609.30833) | 2026 | Paper | — |
| [SERA: From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation](https://arxiv.org/abs/2610.29560) | 2026 | Paper | <a href="https://github.com/StevenKKXS/SERA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GEMA: Generative Memory for Robotic Manipulation](https://corl2026-memory.github.io/papers/030.pdf) | 2026 | Paper | — |
| [Gemini Robotics ER 2: Gemini Robotics 2: Safety Evaluations](https://research.google/pubs/gemini-robotics-2-safety-evaluations/) | 2026 | Technical report · [Project](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) | — |
| [GLOW Teacup: GLOW: A Generative Learning Framework for General-Purpose Embodied Intelligence](https://www.knowinai.com/en/tech.html) | 2026 | Project report | — |
| [Goal2Skill: Long-Horizon Manipulation with Adaptive Planning and Reflection](https://arxiv.org/abs/2604.13942) | 2026 | Paper | — |
| [GALATEA: Grounding Generated Video Plans in Simulation Towards Versatile Dexterous Controllers](https://arxiv.org/abs/2609.10050) | 2026 | Paper · [Project](https://boyuan-an.github.io/GALATEA/) | <a href="https://github.com/boyuan-an/GALATEA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/html/2608.09516) | 2026 | Paper | — |
| [SenseNova-RoboRSI: Has GPT-6-Astra Achieved Embodied Intelligence?](https://arxiv.org/abs/2610.22471) | 2026 | Paper · [Action-review experiments](https://huggingface.co/blog/sensenova/roborsi) | <a href="https://github.com/OpenSenseNova/SenseNova-RoboRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HiMe: Hierarchical Embodied Memory for Long-Horizon Vision-Language-Action Control](https://proceedings.mlr.press/v306/ji26k.html) | 2026 | Paper | <a href="https://github.com/HappyWaterXP/HiMe"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HINT: Human-Intent Inception for Long-Horizon Robot Manipulation](https://arxiv.org/abs/2609.02653) | 2026 | Paper | — |
| [HumanCLAW: Can Vision-Language Models Act Through a Body?](https://arxiv.org/abs/2607.27180) | 2026 | Paper | <a href="https://github.com/Human-CLAW/HumanCLAW"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884) | 2026 | Paper | <a href="https://github.com/insight-vla/insight"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://insync-robotics.github.io/static/paper/insync_paper.pdf) | 2026 | Paper · [Project](https://insync-robotics.github.io/) · [Models and data](https://huggingface.co/insync-robotics) | <a href="https://github.com/InSync-robotics/InSync"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLA Steering: Learning What to Say to Your VLA: Mostly Harmless Vision Language Action Model Steering](https://arxiv.org/abs/2606.12299) | 2026 | Paper | — |
| [MEM: Multi-Scale Embodied Memory for Vision Language Action Models](https://arxiv.org/abs/2603.03596) | 2026 | Paper · [Project](https://www.pi.website/research/memory) | — |
| [MemER: Scaling Up Memory for Robot Control via Experience Retrieval](https://arxiv.org/abs/2510.20328) | 2026 | Paper · [Project](https://jen-pan.github.io/memer/) | <a href="https://github.com/memer-policy/memer"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MaP-WAM: Memory as Plans: World-Action Modeling with Memory-Grounded Planning](https://arxiv.org/html/2609.11561) | 2026 | Paper · [Project](https://sizhezhao.github.io/projects/MaP-WAM/) | — |
| [MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2610.03476) | 2026 | Paper | <a href="https://github.com/kaiknower/MobiAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime](https://arxiv.org/abs/2610.10787) | 2026 | Paper | <a href="https://github.com/metacognitionai/NavGPT-3"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HALO: Perceptive Humanoid Motion from Simulation](https://arxiv.org/abs/2611.06908) | 2026 | Paper · [Project](https://apple-aiml-research.github.io/ml-halo/) | <a href="https://github.com/apple-aiml-research/ml-halo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PlayWorld: Learning Robot World Models from Autonomous Play](https://arxiv.org/abs/2603.09030) | 2026 | Paper | <a href="https://github.com/irom-princeton/open-world"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReactHuman: A Physics-Grounded Benchmark for Human-Like Reactive Decision-Making in Embodied Multimodal LLMs](https://arxiv.org/abs/2609.10895) | 2026 | Paper | — |
| [Mem-0: RMBench: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design](https://arxiv.org/abs/2603.01229) | 2026 | Paper · [Project](https://rmbench.github.io/) | <a href="https://github.com/RoboTwin-Platform/RMBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboAtom: Large-scale Atomic-Action Supervision for Robot Learning](https://arxiv.org/abs/2610.40207) | 2026 | Paper · [Project](https://internrobotics.github.io/RoboAtom/) | <a href="https://github.com/InternRobotics/RoboAtom"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMemArena: A Comprehensive and Challenging Robotic Memory Benchmark](https://arxiv.org/abs/2605.10921) | 2026 | Paper | <a href="https://github.com/OpenHelix-Team/RoboMemArena"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies](https://arxiv.org/abs/2611.37041) | 2026 | Paper | — |
| [RynnBrain 1.0: RynnBrain: Open Embodied Foundation Models](https://arxiv.org/abs/2602.14979) | 2026 | Paper · [Project](https://alibaba-damo-academy.github.io/RynnBrain.github.io/) · [Planner weights (1.0)](https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain-Plan-30B-A3B) | <a href="https://github.com/alibaba-damo-academy/RynnBrain/tree/rynnbrain1.0/planning"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | — |
| [Sentinel-VLA: A Metacognitive VLA Model with Active Status Monitoring for Dynamic Reasoning and Error Recovery](https://proceedings.mlr.press/v306/li26fm.html) | 2026 | Paper | — |
| [SimpleARM: Simple Agentic Memory for Generalist Robot Policies](https://corl2026-memory.github.io/papers/054.pdf) | 2026 | Paper | — |
| [SBFP: Slow Brain, Fast Planner: Latency-Resilient VLM-Augmented Urban Navigation](https://arxiv.org/abs/2606.20458) | 2026 | Paper | — |
| [Steerable Policies: Steerable Vision-Language-Action Policies for Embodied Reasoning and Hierarchical Control](https://arxiv.org/abs/2602.13193v1) | 2026 | Paper · [Project](https://steerable-policies.github.io) | <a href="https://github.com/steerable-policies/steerable-policies-bridge"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Topology-Informed Prompting: Topology-Informed Visual Prompting for Hierarchical Vision-Language-Action Control](https://openreview.net/forum?id=RkzWx9Sfcz) | 2026 | Paper | — |
| [VLAs-as-Tools: Towards Long-horizon Embodied Agents with Tool-Aligned Vision-Language-Action Models](https://arxiv.org/abs/2605.13119) | 2026 | Paper | — |
| [Vesta: A Generalist Embodied Reasoning Model](https://arxiv.org/abs/2606.20905) | 2026 | Paper · [Project](https://research.nvidia.com/labs/gear/vesta/) | — |
| [VFlash: Fast, Accurate Visual Planning via Flash Primitive Decoding](https://arxiv.org/abs/2611.08449) | 2026 | Paper | — |
| [VERITAS: Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement](https://arxiv.org/abs/2606.18247) | 2026 | Paper | <a href="https://github.com/princeton-prism/veritas"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hi-VLA study: What Matters in Orchestrating Robot Policies: A Systematic Study of Hierarchical VLA Agents](https://arxiv.org/abs/2606.10267v1) | 2026 | Paper · [Project](https://jiahenghu.github.io/hi-vla/) | — |
| [MIRA: When to Think, What to Remember: Mixed-Initiative Hierarchical Robot Control with Procedural Memory](https://corl2026-memory.github.io/papers/004.pdf) | 2026 | Paper | — |
| [World Action Planner: Generalizable Robot Decision-Making with Action-Conditioned World Models](https://arxiv.org/abs/2607.27599) | 2026 | Paper · [Project](https://worldactionplanner.github.io/) | <a href="https://github.com/XiangchengZhang/world-action-planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [τ0-VLA: τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | 2026 | Paper · [Project](https://tau0-vla.github.io/) | <a href="https://github.com/sii-research/tau-0-vla"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AdaDrive: Self-Adaptive Slow-Fast System for Language-Grounded Autonomous Driving](https://arxiv.org/abs/2511.06253) | 2025 | Paper | — |
| [Agentic Robot: A Brain-Inspired Framework for Vision-Language-Action Models in Embodied Agents](https://arxiv.org/abs/2505.23450) | 2025 | Paper | <a href="https://github.com/Agentic-Robot/agentic-robot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexGraspVLA: A Vision-Language-Action Framework Towards General Dexterous Grasping](https://arxiv.org/abs/2502.20900) | 2025 | Paper | <a href="https://github.com/Psi-Robot/DexGraspVLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Galaxea G0: Galaxea Open-World Dataset and G0 Dual-System VLA Model](https://arxiv.org/abs/2509.00576) | 2025 | Paper | — |
| [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | 2025 | Paper | — |
| [Zero-Shot Driving: Generalizing End-To-End Autonomous Driving In Real-World Environments Using Zero-Shot LLMs](https://proceedings.mlr.press/v270/dong25a.html) | 2025 | Paper | — |
| [GraspCorrect: Robotic Grasp Correction via Vision-Language Model-Guided Feedback](https://arxiv.org/abs/2503.15035) | 2025 | Paper | — |
| [DualVLN: Ground Slow, Move Fast: A Dual-System Foundation Model for Generalizable Vision-and-Language Navigation](https://arxiv.org/abs/2512.08186) | 2025 | Paper · [Project](https://dualvln.github.io/) | <a href="https://github.com/InternRobotics/InternNav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HAMSTER: Hierarchical Action Models For Open-World Robot Manipulation](https://arxiv.org/abs/2502.05485) | 2025 | Paper · [Project](https://hamster-robot.github.io/) | <a href="https://github.com/liyi14/HAMSTER_beta"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://proceedings.mlr.press/v267/shi25d.html) | 2025 | Paper | — |
| [H-VLP: Hierarchical Vision-Language Planning for Multi-Step Humanoid Manipulation](https://arxiv.org/abs/2506.22827) | 2025 | Paper | — |
| [LMM-3DP: Integrating LMM Planners and 3D Skill Policies for Generalizable Manipulation](https://arxiv.org/abs/2501.18733) | 2025 | Paper | — |
| [ODYSSEY: Open-World Quadrupeds Exploration and Manipulation for Long-Horizon Tasks](https://arxiv.org/abs/2508.08240) | 2025 | Paper | — |
| [Phoenix: A Motion-based Self-Reflection Framework for Fine-grained Robotic Action Correction](https://arxiv.org/abs/2504.14588) | 2025 | Paper | <a href="https://github.com/GeWu-Lab/Motion-based-Self-Reflection-Framework"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RationalVLA: A Rational Vision-Language-Action Model with Dual System](https://arxiv.org/abs/2506.10826) | 2025 | Paper | — |
| [Robix: A Unified Model for Robot Interaction, Reasoning and Planning](https://arxiv.org/abs/2509.01106) | 2025 | Paper | — |
| [RoboCerebra: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation](https://arxiv.org/abs/2506.06677) | 2025 | Paper | <a href="https://github.com/buaa-colalab/RoboCerebra"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboChemist: Long-Horizon and Safety-Compliant Robotic Chemical Experimentation](https://arxiv.org/abs/2509.08820) | 2025 | Paper | — |
| [RoboFAC: A Comprehensive Framework for Robotic Failure Analysis and Correction](https://arxiv.org/abs/2505.12224) | 2025 | Paper | <a href="https://github.com/MINT-SJTU/RoboFAC"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SILVR: Self-Improving Loops for Visual Robotic Planning](https://arxiv.org/abs/2506.06658) | 2025 | Paper | <a href="https://github.com/brown-palm/silvr"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ThinkAct: Vision-Language-Action Reasoning via Reinforced Visual Latent Planning](https://arxiv.org/abs/2507.16815) | 2025 | Paper · [Project](https://jasper0314-huang.github.io/thinkact-vla/) | — |
| [VLA-OS: Structuring and Dissecting Planning Representations and Paradigms in Vision-Language-Action Models](https://arxiv.org/abs/2506.17561) | 2025 | Paper | <a href="https://github.com/HeegerGao/VLA-OS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [From LLMs to Actions: Latent Codes as Bridges in Hierarchical Robot Control](https://arxiv.org/abs/2405.04798) | 2024 | Paper | — |
| [RFST: Language-Conditioned Robotic Manipulation with Fast and Slow Thinking](https://arxiv.org/abs/2401.04181) | 2024 | Paper | — |
| [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](https://arxiv.org/abs/2412.04453) | 2024 | Paper · [Project](https://navila-bot.github.io) | <a href="https://github.com/AnjieCheng/NaVILA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Senna: Bridging Large Vision-Language Models and End-to-End Autonomous Driving](https://arxiv.org/abs/2410.22313) | 2024 | Paper | <a href="https://github.com/hustvl/Senna"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SInViG: A Self-Evolving Interactive Visual Agent for Human-Robot Interaction](https://arxiv.org/abs/2402.11792) | 2024 | Paper | — |
| [SuSIE: Zero-Shot Robotic Manipulation with Pretrained Image-Editing Diffusion Models](https://openreview.net/forum?id=c0chJTSbci) | 2024 | Paper | <a href="https://github.com/kvablack/susie"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PaLM-E: An Embodied Multimodal Language Model](https://proceedings.mlr.press/v202/driess23a.html) | 2023 | Paper · [Project](https://palm-e.github.io) | — |

<a id="o1-a2"></a>

## O1 / A2

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ATP-VPDSG: Adaptive Task Planning for Long-Horizon Robotic Manipulation Based on Video Priors and Dynamic Scene Graphs](https://doi.org/10.3390/s26175595) | 2026 | Paper | — |
| [AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics](https://arxiv.org/abs/2610.28589) | 2026 | Paper | <a href="https://github.com/xinxinliu-ai/AgenticRoboRL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Astranomy: An Empirical Study of GPT-6 Astra as a Native Robot Policy](https://research.nvidia.com/labs/srl/projects/astranomy/) | 2026 | Project / report | — |
| [CarryOn: A Dual-Loop Harness for Personalized and Reliable Robot Assistance](https://arxiv.org/abs/2610.21453) | 2026 | Paper · [Project](https://vincent2311.github.io/Projects/CarryOn/) | <a href="https://github.com/JIA-Lab-research/CarryOn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation](https://ntumars.github.io/ContactHarness/paper.pdf) | 2026 | Paper · [Project](https://ntumars.github.io/ContactHarness/) | <a href="https://github.com/NTUMARS/Contact-Harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Ember-0: A benchmark for LLMs in the real world](https://www.xdof.ai/blog/evaluating-llms) | 2026 | Technical report | — |
| [Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation](https://embodied-harness.github.io/assets/embodied-harness.pdf) | 2026 | Paper · [Project](https://embodied-harness.github.io/) | — |
| [EmbodiedSkills: A Unified Framework for Orchestrating, Training, and Deploying VLA Agents](https://arxiv.org/abs/2609.01281v1) | 2026 | Paper | <a href="https://github.com/ZJU4EmbodiedAI/EmbodiedSkills/tree/296795f6b60bc599fa24d87ae1764acf1c82aa9b"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments](https://arxiv.org/abs/2612.04362) | 2026 | Benchmark paper · [Project](https://embodiverse.github.io/) | <a href="https://github.com/MirroS-Lab/EmbodiVerse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop](https://arxiv.org/html/2605.18746) | 2026 | Paper · [Project](https://esi-bench.github.io/) | <a href="https://github.com/ESI-Bench/ESI-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ESI: An Embodied Self-Improvement Flywheel for LLM-VLA Agents](https://arxiv.org/abs/2611.18176) | 2026 | Technical report · [Project](https://zerith.com/blog/esi/) | <a href="https://github.com/ZERITH-ZLab/ESI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL](https://arxiv.org/abs/2612.13580) | 2026 | Paper | — |
| [Sudo Foundation Skills: Foundation Skills: Infrastructure for General Physical Intelligence](https://www.sudo.ai/blog/sudo-skill-foundation-model) | 2026 | Project / report | — |
| [Gemini Robotics ER 2: Gemini Robotics 2: Safety Evaluations](https://research.google/pubs/gemini-robotics-2-safety-evaluations/) | 2026 | Technical report · [Project](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) | — |
| [RPent: Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents](https://arxiv.org/abs/2607.08448) | 2026 | Paper | <a href="https://github.com/RLinf/RPent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HHH Robots: Helpful, Honest, and Harmless Robots](https://alignment.anthropic.com/2026/hhh-robots/) | 2026 | Evaluation report | — |
| [Innate ICL: Imitating a recorded demonstration with GPT-6 Astra](https://github.com/innate-inc/innate-os/pull/817) | 2026 | Software / demo | <a href="https://github.com/innate-inc/innate-os/pull/817"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884) | 2026 | Paper | <a href="https://github.com/insight-vla/insight"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://insync-robotics.github.io/static/paper/insync_paper.pdf) | 2026 | Paper · [Project](https://insync-robotics.github.io/) · [Models and data](https://huggingface.co/insync-robotics) | <a href="https://github.com/InSync-robotics/InSync"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [JoyInside-VLM: JoyInside-VLM-Agent: Product-Conditioned Multimodal Policy Learning for Embodied Agents](https://arxiv.org/abs/2610.12957) | 2026 | Paper | — |
| [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | 2026 | Paper · [Project](https://zefanw.github.io/JustRUA/) | <a href="https://github.com/ZefanW/JustRUA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [lampOS: The open-source operating system for physical AI](https://github.com/autonomous-ai/lampOS) | 2026 | Repository | <a href="https://github.com/autonomous-ai/lampOS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Reflective Test-Time Planning: Learning from Trials and Errors: Reflective Test-Time Planning for Embodied LLMs](https://arxiv.org/html/2602.21198) | 2026 | Paper · [Project](https://reflective-test-time-planning.github.io) | — |
| [LEASH: Stay Safe in Agentic Robotics](https://arxiv.org/abs/2611.14115) | 2026 | Paper · [Project](https://zhuqinfeng1999.github.io/LEASH/) | <a href="https://github.com/zhuqinfeng1999/LEASH"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysLadder: LLM4Robot-Bench: How Far Can GPT-6 Astra Go in Robotic Manipulation? A Hierarchical, Paired Sim-Real Benchmark](https://arxiv.org/abs/2610.34527) | 2026 | Paper · [Project](https://physladder-benchmark.com/) | <a href="https://github.com/PhysLadder-Benchmark/PhysLadder"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Ludi 0.1: An Agentic System for Socially Intelligent Robots](https://arxiv.org/abs/2608.22035) | 2026 | Paper · [Project](https://www.ludorobotics.ai/research/ludi-0-1) | — |
| [ME-VLM Skills: ME-VLM: A Unified VLM for Embodied Cognition and Agent Coordination](https://arxiv.org/abs/2609.24526) | 2026 | Paper | — |
| [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | 2026 | Paper · [Project](https://molinx.com/research/neso/) | <a href="https://github.com/molinx-ai/Neso"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Planner OPD: On-Policy Distillation for Compact VLM Planners in Physical Harnesses](https://arxiv.org/abs/2612.03077) | 2026 | Paper | — |
| [Open Gemini Harness: Open Gemini 4 Argon Robot Harness — A Zero-Shot Bimanual Handover Case Study](https://ehehee.github.io/blog/open-gemini-harness/) | 2026 | Project / report | <a href="https://github.com/ehehee/open-gemini-robot-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MHS: Previewing the Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-research-preview) | 2026 | Project report | — |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [RoboUse: Robo Use: agent as a policy for embodied agents](https://robouse.ai/) | 2026 | Software | <a href="https://github.com/benchflow-ai/robouse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboChallenge Zero: A Continually Evolving Benchmark for Zero-Shot Evaluation on Real Robots](https://robochallenge.ai/docs/robochallenge_techreport_ZERO.pdf) | 2026 | Paper · [Project](https://robochallenge.ai/benchmark_detail/zero) | — |
| [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | 2026 | Paper | — |
| [RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.02012) | 2026 | Paper · [Project](https://fudancvl.github.io/robotics/roboescape/) | <a href="https://github.com/FudanCVL/RoboEscape"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboTeam: Benchmarking Vision-Based Multi-Agent Control of Many Robot Arms in Real Time](https://arxiv.org/abs/2611.22138) | 2026 | Paper · [Project](https://changxuanfan.github.io/RoboTeam/) | <a href="https://github.com/changxuanfan/RoboTeam"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/RoboWild.pdf) | 2026 | Paper · [Project](https://robowild.xlang.ai/) | <a href="https://github.com/xlang-ai/RoboWild"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoMA: VLM as Universal Robot Policy via Environment Scaling](https://arxiv.org/abs/2611.41797) | 2026 | Paper · [Project](https://vlm-as-policy.github.io/RoMA/) · [RoMA-27B weights](https://huggingface.co/h-siyuan/RoMA-27B) | <a href="https://github.com/vlm-as-policy/RoMA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ROSClaw: An OpenClaw ROS 2 Framework for Agentic Robot Control and Interaction](https://arxiv.org/abs/2603.26997) | 2026 | Paper | <a href="https://github.com/ROSClaw/rosclaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RUIBench: What Makes a Good Robot-Use Interface?](https://arxiv.org/abs/2611.31115) | 2026 | Paper · [Project](https://showlab.github.io/RUIBench/) | <a href="https://github.com/showlab/RUIBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Spotter: Let the Embodied Model Lead, and the VLM Reflect for It](https://arxiv.org/abs/2609.36808) | 2026 | Paper | <a href="https://github.com/zqc3117/Spotter"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation](https://arxiv.org/abs/2609.20791) | 2026 | Paper | — |
| [SuperNav: An Agentic Navigation System for Any Task in Any Scene](https://arxiv.org/html/2610.12126) | 2026 | Paper · [Project](https://zju3dv.github.io/SuperNav/) | <a href="https://github.com/zju3dv/SuperNav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GPT-as-Policy: Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies](https://arxiv.org/abs/2609.38537) | 2026 | Paper · [Project](https://galaxygeneralrobotics.github.io/astra-policy/) | <a href="https://github.com/anonymous-report-421/GPT-as-Policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Unitree RobotSkills](https://github.com/unitreerobotics/unitree_robotskills) | 2026 | Software | <a href="https://github.com/unitreerobotics/unitree_robotskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VoLo: A Physical Orchestrator for Open-Vocabulary Long-Horizon Manipulation](https://arxiv.org/abs/2606.07723) | 2026 | Paper | <a href="https://github.com/NVlabs/VoLoAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HardwareRSI: Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware](https://arxiv.org/abs/2611.39816v1) | 2026 | Paper | — |
| [XR Harness](https://github.com/X-Square-Robot/xr-harness) | 2026 | Repository · [Project](https://github.com/X-Square-Robot/xr-harness) | <a href="https://github.com/X-Square-Robot/xr-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Being-0: A Humanoid Robotic Agent with Vision-Language Models and Modular Skills](https://arxiv.org/abs/2503.12533v1) | 2025 | Paper · [Project](https://research.beingbeyond.com/being-0) | — |
| [EmbodiedEval: Evaluate Multimodal LLMs as Embodied Agents](https://arxiv.org/abs/2501.11858) | 2025 | Paper | <a href="https://github.com/thunlp/EmbodiedEval"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/html/2502.16707v1) | 2025 | Paper · [Project](https://reflect-vlm.github.io) | <a href="https://github.com/yunhaif/reflect-vlm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Socratic Planner: Self-QA-Based Zero-Shot Planning for Embodied Instruction Following](https://arxiv.org/abs/2404.15190) | 2024 | Paper | — |

<a id="o1-a3"></a>

## O1 / A3

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ACAP: Asynchronous Coding Agents for Efficient Robot Control](https://arxiv.org/abs/2611.31205) | 2026 | Paper · [Project](https://projects.zxhezexin.com/acap/) | — |
| [AOR: Act-Observe-Rewrite: Multimodal Coding Agents as In-Context Policy Learners for Robot Manipulation](https://arxiv.org/abs/2603.04466) | 2026 | Paper | — |
| [AGP: Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) | 2026 | Paper | <a href="https://github.com/agent-as-policy-2026/agent-as-policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BiGym 2.0: Benchmarking Learned and Agent-Developed Policies for Humanoid Household Manipulation](https://arxiv.org/abs/2610.07594) | 2026 | Paper | <a href="https://github.com/swirl-uk/BiGym2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embody Code: Claude plays robotics](https://www.anthropic.com/research/claude-plays-robotics) | 2026 | Research blog | — |
| [CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation](https://arxiv.org/abs/2609.33807) | 2026 | Paper · [Project](https://codeactionbench.org/) | <a href="https://github.com/lyhkk/CodeActionBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Skill-RSI: Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds](https://arxiv.org/abs/2610.25114) | 2026 | Paper | <a href="https://github.com/Orillusion/embodied-skill-rsi"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexGPT: GIF to Sharpa Wave](https://github.com/Hu-xiao-max/dexgpt) | 2026 | Software / demo | <a href="https://github.com/Hu-xiao-max/dexgpt"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied First Exam](https://arxiv.org/abs/2611.12177) | 2026 | Paper · [Project](https://www.embodied-first-exam.ai/blogs/failure-analysis/) | <a href="https://github.com/mll-lab-nu/embodied-first-exam"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied Olympics: Benchmarking Agentic Robots in Real-Time Competition](https://embodied-olympics.embodied-first-exam.ai/paper/) | 2026 | Paper · [Project](https://embodied-olympics.embodied-first-exam.ai/) | <a href="https://github.com/mll-lab-nu/embodied-olympics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ETM: Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement](https://arxiv.org/abs/2610.12369) | 2026 | Paper · [Project](https://ropedia.github.io/ropedia-a0/) | — |
| [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | 2026 | Paper | — |
| [EmbodiedLab: Benchmarking Embodied Agents That Act to Know](https://arxiv.org/abs/2610.35385) | 2026 | Paper · [Project](https://hexafuture.ai/benchmarks/embodiedlab/) | <a href="https://github.com/HexaFuture/EmbodiedLab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL](https://arxiv.org/abs/2611.26196) | 2026 | Paper | — |
| [Encore: Few-Shot Agentic Discovery of Manipulation Strategies](https://arxiv.org/abs/2609.37359v1) | 2026 | Paper · [Project](https://yifank.github.io/encore/) | <a href="https://github.com/YIFANK/encore"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkill: Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents](https://arxiv.org/abs/2609.37810) | 2026 | Paper | <a href="https://github.com/SII-dannyXSC/RoboSkill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL](https://arxiv.org/abs/2612.13580) | 2026 | Paper | — |
| [Fly-by-Code: Embodied Coding Agents for Aerial Manipulation with Active Visual and Physical Feedback](https://arxiv.org/abs/2610.12549) | 2026 | Paper · [Project](https://fly-by-code.github.io/) | — |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [Robotics Antigravity Plugin: Google DeepMind Robotics Plugin for Antigravity](https://github.com/google-deepmind/robotics-antigravity-plugin) | 2026 | Repository · [Project](https://developers.googleblog.com/gemini-hydrogen-for-robotics/) | <a href="https://github.com/google-deepmind/robotics-antigravity-plugin"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Sphere Retargeting: Human sphere-handling video to a Sharpa robot trajectory](https://x.com/memmelma/status/2113601346280804846) | 2026 | Demonstration report | — |
| [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | 2026 | Paper · [Project](https://kinex-agent.org/) | <a href="https://github.com/stacx-lab/kinex"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GLIDE: Learning Beyond What Humans Can Demonstrate](https://arxiv.org/abs/2609.24996) | 2026 | Paper | — |
| [LITHE: Bridging Best-Effort Python and Real-Time C++ for Hot-Swapping Robotic Control Laws on Commodity Linux](https://arxiv.org/abs/2603.07442) | 2026 | Paper | — |
| [Metatron: A Promptable Whole-Body Execution Layer for Humanoids](https://research.nvidia.com/labs/par/projects/metatron/assets/metatron-paper.pdf) | 2026 | Paper · [Project](https://research.nvidia.com/labs/par/projects/metatron/) | <a href="https://github.com/NVlabs/ProtoMotions"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Multimodal BT: Multimodal Behavior Tree Generation: A Small Vision-Language Model for Robot Task Planning](https://arxiv.org/abs/2603.06084) | 2026 | Paper | — |
| [AMP1: On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892) | 2026 | Paper · [Project](https://apple-aiml-research.github.io/ml-amp/) | <a href="https://github.com/apple-aiml-research/ml-amp"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459v1) | 2026 | Paper | <a href="https://github.com/terminalworld/OpenRUA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Local Recovery: Recursive Self-Improvement of Visuomotor Policies through Local Recovery Supervision](https://arxiv.org/abs/2610.05151) | 2026 | Paper | — |
| [RoboUse: Robo Use: agent as a policy for embodied agents](https://robouse.ai/) | 2026 | Software | <a href="https://github.com/benchflow-ai/robouse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [XLeRobot-Astra: Robot Manipulation with GPT-6-Astra: Body Knowledge, Experience Reuse, Emergent Skills, and Sim2Real Transfer](https://arxiv.org/html/2609.31770v1) | 2026 | Paper | <a href="https://github.com/hesd10/astra-robot-sim2real"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RUIBench: What Makes a Good Robot-Use Interface?](https://arxiv.org/abs/2611.31115) | 2026 | Paper · [Project](https://showlab.github.io/RUIBench/) | <a href="https://github.com/showlab/RUIBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RAX: Scaling Online Exploration for Robot Agents](https://arxiv.org/abs/2610.22496) | 2026 | Paper | <a href="https://github.com/robot-agent-exploration/rax/tree/real/franka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | — |
| [SET: Six Easy Tasks](https://robocurve.org/blog/six-easy-tasks/) | 2026 | Technical report · [Run records](https://robocurve.org/all-runs/) | — |
| [TensorOrbit: Bringing Physical Reality into the Tensor World](https://www.tensorworld.com/blog/orbit/v1.0/) | 2026 | Technical report | — |
| [AA-Robotics: Welcome to the Era of Embodied AI: Introducing AA-Robotics v0.1](https://artificialanalysis.ai/articles/aa-robotics) | 2026 | Project / report | — |
| [WetRobo: A Reproducible Robot Kit for Coding Agents in Biological Laboratories](https://arxiv.org/abs/2609.18435) | 2026 | Paper | <a href="https://github.com/tsudalab/WetRobo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SE3 Labs: Where Should a Robot's Intelligence Live? Code-as-Policy versus Agentic Control](https://se3labs.ai/blog/agentic-vs-code-as-policy/) | 2026 | Blog | — |
| [Mibot-RUA: Xiaomi Mibot-RUA: A Harness for In-Loop Self-Improving Embodied Agents](https://github.com/ffanyt/Mibot-RUA-Preview) | 2026 | Repository · [RoboDojo Agent leaderboard](https://robodojo-benchmark.com/leaderboard?bench=sim) | <a href="https://github.com/ffanyt/Mibot-RUA-Preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Manipulate-Anything: Automating Real-World Robots using Vision-Language Models](https://proceedings.mlr.press/v270/duan25a.html) | 2025 | Paper | <a href="https://github.com/Robot-MA/manipulate-anything"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic](https://arxiv.org/abs/2512.21220) | 2025 | Paper | — |
| [RoboPro: Robotic Programmer: Video Instructed Policy Code Generation for Robotic Manipulation](https://arxiv.org/abs/2501.04268) | 2025 | Paper | — |
| [Coscientist: Autonomous chemical research with large language models](https://doi.org/10.1038/s41586-023-06792-0) | 2023 | Paper | — |
| [robo-harness](https://github.com/grmkris/robo-harness) | — | Repository | <a href="https://github.com/grmkris/robo-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o2-a1-code"></a>

## O2 / A1 Code

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ROS-LLM: A robot operating system framework for using large language models in embodied AI](https://doi.org/10.1038/s42256-026-01186-z) | 2026 | Paper | <a href="https://github.com/huawei-noah/HEBO/tree/master/ROSLLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory](https://arxiv.org/abs/2607.10350) | 2026 | Paper | — |
| [ADAPT: Benchmarking Commonsense Planning under Unspecified Affordance Constraints](https://arxiv.org/abs/2604.14902) | 2026 | Paper · [Project](https://charlotteannchen.github.io/ADAPT/) | [Code pending release](https://github.com/charlotteannchen/ADAPT-Codebase) |
| [AgentVLN: Towards Agentic Vision-and-Language Navigation](https://doi.org/10.1007/978-3-032-37167-6_7) | 2026 | Paper | <a href="https://github.com/Allenxinn/AgentVLN"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ASPIRE-CaP: ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | Paper | <a href="https://github.com/NVlabs/ASPIRE/tree/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NiaRR: Assistance Without Interruption: A Benchmark and LLM-based Framework for Non-Intrusive Human-Robot Assistance](https://arxiv.org/abs/2605.01368) | 2026 | Paper | <a href="https://github.com/Cognition2Action-Lab/NIABench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Constrained LLMs: Bridging Semantics and Physics with Constrained LLMs for Safe and Trustworthy Robotic Manipulation](https://arxiv.org/abs/2608.29379) | 2026 | Paper | — |
| [CLOSER-VLN: Closed-Loop Self-Verified Retrieval-Augmented Reasoning for Aerial Vision-Language Navigation](https://arxiv.org/html/2606.28397) | 2026 | Paper | — |
| [Co-NavGPT: Multirobot Cooperative Visual Semantic Navigation Using Vision Language Models](https://doi.org/10.1109/lra.2025.3645650) | 2026 | Paper | <a href="https://github.com/ybgdgh/Co-NavGPT2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SafeHarness: Coding Agents with Harness for Safe Robot Control](https://arxiv.org/abs/2609.20822) | 2026 | Paper | — |
| [Geometric Abstraction: Do Agentic Policies Need to Look at Every Step? Geometric Abstraction for Reasoning and Action](https://openreview.net/forum?id=CQFstcjx1Z) | 2026 | Paper | <a href="https://github.com/Spectraorder/geometric-abstraction"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Tactile-ETA: Embodied Task Agents Can Perform Fine Manipulation through Tactile In-Context Learning](https://arxiv.org/abs/2610.27613) | 2026 | Paper | <a href="https://github.com/No-518/Tactile-ETA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OpenETA: ETA: A New Agentic Paradigm for Embodied Tasks](https://arxiv.org/abs/2608.03924) | 2026 | Paper | <a href="https://github.com/OpenMOSS/OpenETA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ART: Evolve Vision-Language-Action Model into an Agent with On-the-Fly Tool-Use](https://doi.org/10.1109/cvprf71909.2026.00134) | 2026 | Paper | — |
| [EvoMemNav: Efficient Self-Evolving Fine-Grained Memory for Zero-Shot Embodied Navigation](https://arxiv.org/abs/2606.03509) | 2026 | Paper | — |
| [REAL: Exploratory, Communicative, and Deployable: Vision-Driven Embodied Agents for Open-World Mobile Manipulation](https://doi.org/10.1007/978-3-032-37422-6_36) | 2026 | Paper | <a href="https://github.com/InternRobotics/REAL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GPT-Tactile: GPT-6-Astra Understands Touch and Outperform Vision--Tactile--Language--Action Models](https://arxiv.org/abs/2610.28457) | 2026 | Paper · [Project](https://gpt-as-tactile-policy.github.io/) | — |
| [Guava: Distilling Frontier VLMs into a Compact Agent through a Robotic Manipulation Harness](https://arxiv.org/abs/2606.18363v3) | 2026 | Paper | <a href="https://github.com/hdacnw/guava-release"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HATS: A Human-Agent Teleoperation System for Multi-Arm Data Collection](https://arxiv.org/abs/2606.16491) | 2026 | Paper | — |
| [HiMemVLN: Enhancing Reliability of Open-Source Zero-Shot Vision-and-Language Navigation with Hierarchical Memory System](https://arxiv.org/abs/2603.14807) | 2026 | Paper | <a href="https://github.com/lvkailin0118/HiMemVLN"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EvoNav (VLN): History to Future: Evolving Agent with Experience and Thought for Zero-shot Vision-and-Language Navigation](https://openaccess.thecvf.com/content/CVPR2026/html/Dai_History_to_Future_Evolving_Agent_with_Experience_and_Thought_for_CVPR_2026_paper.html) | 2026 | Paper | — |
| [HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own](https://tml.stanford.edu/homebody/) | 2026 | Project / report | <a href="https://github.com/Stanford-TML/homebody"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks](https://arxiv.org/abs/2612.11989) | 2026 | Benchmark paper | <a href="https://github.com/HumanoidDojo/HumanoidDojo-Benchmark"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HUME: Hypothesis-driven Model Expansion under Uncertainty for Open-World Robot Planning](https://arxiv.org/html/2607.06501v1) | 2026 | Paper · [Project](https://open-world-planning.github.io) | <a href="https://github.com/threefruits/HUME"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [JEV Smart Robot Control](https://github.com/mahajanparth/JEV_SMARTROBOTCONTROL) | 2026 | Repository | <a href="https://github.com/mahajanparth/JEV_SMARTROBOTCONTROL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [KnowBody: Know Your Body: A Harness for Direct and Self-Improving Robot Control with VLMs](https://arxiv.org/abs/2609.28530) | 2026 | Paper | — |
| [KPI: A Promptable Kernel for Physical Interaction on Humanoids](https://arxiv.org/abs/2609.36151) | 2026 | Paper | — |
| [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://lento-1.github.io/) | 2026 | Project / report | <a href="https://github.com/RLinf/RPent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [M2HRI: An LLM-Driven Multimodal Multi-Agent Framework for Personalized Human-Robot Interaction](https://arxiv.org/abs/2604.11975) | 2026 | Paper | — |
| [URAI: Make Code as Policy Great Again: Frontier Agents Write, Call, and Evolve Robot Tools](https://arxiv.org/abs/2609.39018) | 2026 | Paper | — |
| [MEMORA: Embodied Action Memory from Egocentric Videos for Reasoning and Planning](https://arxiv.org/abs/2607.14252) | 2026 | Paper | <a href="https://github.com/yuzihaowashu/MEMORA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Meta-Ctrl: Guaranteed Plan Generation by Decoupling Syntactic and Semantic Constraints](https://arxiv.org/abs/2608.22149) | 2026 | Paper | — |
| [MIRA-Companion: MIRA: Real-Time Full-Duplex Human-Robot Interaction for Embodied Companions](https://arxiv.org/abs/2609.24547) | 2026 | Paper · [Project](https://gagajian.github.io/MIRA/) | — |
| [MotorMind: Scaffolding General Vision Language Models for Zero-Shot Robot Manipulation](https://arxiv.org/abs/2609.38078) | 2026 | Paper | <a href="https://github.com/Motor-Mind/MotorMind-Code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NavProbe: Evidence-Grounded Reasoning with Active Memory Retrieval for Zero-Shot Navigation](https://arxiv.org/html/2609.27526v1) | 2026 | Paper | <a href="https://github.com/liujy25/NavProbe"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PiPER Astra/Jev](https://github.com/RobotKitAI/piper-astra-jev) | 2026 | Repository | <a href="https://github.com/RobotKitAI/piper-astra-jev"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PLAMI: Efficient Robot Agents for Long-Horizon Manipulation](https://arxiv.org/abs/2612.19034) | 2026 | Paper · [Project](https://www.di.ens.fr/willow/research/plami/) | — |
| [PLanAR: Planning-Language-Grounded Agentic Reasoning for Robot Manipulation](https://arxiv.org/abs/2602.01662) | 2026 | Paper | — |
| [PX4 Jev Room Search](https://github.com/raghavpillai/jev-drone) | 2026 | Repository | <a href="https://github.com/raghavpillai/jev-drone"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RACAS: Controlling Diverse Robots With a Single Agentic System](https://arxiv.org/abs/2603.05621) | 2026 | Paper | <a href="https://github.com/janprz11/robot-agnostic-control"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoC: Reasoning on Call: Efficient Agentic Robot Control for Long-Horizon Robot Manipulation](https://arxiv.org/abs/2611.26341) | 2026 | Paper | — |
| [Robodive: Real-Time Zero-Oracle Robot-Use Agent Harness](https://robodives.github.io/) | 2026 | Project · [Project](https://robodives.github.io/) | <a href="https://github.com/OpenDCAI/Robodive"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939) | 2026 | Paper | — |
| [Robots World](https://github.com/DanMcInerney/robots-world) | 2026 | Repository | <a href="https://github.com/DanMcInerney/robots-world"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RT-Safe: Benchmarking Agent Safety in Real-Time Embodied Environment](https://arxiv.org/abs/2610.09294) | 2026 | Paper · [Project](https://xtrose29.github.io/RT-SAFE/) | <a href="https://github.com/XTRose29/RT-SAFE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SAIL: Test-Time Scaling for In-Context Imitation Learning with VLM](https://arxiv.org/abs/2603.08269) | 2026 | Paper | — |
| [SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulators](https://arxiv.org/abs/2611.34750) | 2026 | Paper · [Project](https://serenos.github.io/solve-website/) · [RoboDojo submission and rules disclosure](https://robodojo-benchmark.com/leaderboard/rollouts/nvidia?bench=sim) | — |
| [SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning](https://arxiv.org/abs/2606.08992) | 2026 | Paper | — |
| [SpatialHarness: Test-Time Spatial Scaffolding for Fine Robotic Manipulation](https://arxiv.org/abs/2610.12457v1) | 2026 | Paper · [Project](https://emilia113.github.io/SpatialHarness/) | — |
| [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | 2026 | Paper | — |
| [STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models](https://arxiv.org/html/2607.18580) | 2026 | Paper | — |
| [MetaNav: Stop Wandering: Efficient Vision-Language Navigation via Metacognitive Reasoning](https://arxiv.org/html/2604.02318v1) | 2026 | Paper | — |
| [WORLDS: Structured World-State Reasoning for Agentic Robotic Search](https://arxiv.org/abs/2609.23841v1) | 2026 | Paper | — |
| [SysNav: Multi-Level Systematic Cooperation Enables Real-World, Cross-Embodiment Object Navigation](https://doi.org/10.1109/lra.2026.3713730) | 2026 | Paper | <a href="https://github.com/zwandering/SysNav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | 2026 | Paper | — |
| [Uni-Skill: Building Self-Evolving Skill Repository for Generalizable Robotic Manipulation](https://arxiv.org/abs/2603.02623) | 2026 | Paper | — |
| [PragmaBot: A Pragmatist Robot: Learning to Plan Tasks by Experiencing the Real World](https://arxiv.org/abs/2507.16713) | 2025 | Paper | <a href="https://github.com/leggedrobotics/pragmabot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AIC MLLM: Autonomous Interactive Correction MLLM for Robust Robotic Manipulation](https://proceedings.mlr.press/v270/xiong25a.html) | 2025 | Paper | — |
| [BUMBLE: Unifying Reasoning and Acting with Vision-Language Models for Building-wide Mobile Manipulation](https://doi.org/10.1109/icra55743.2025.11128444) | 2025 | Paper | <a href="https://github.com/UT-Austin-RobIn/BUMBLE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CLEA: Closed-Loop Embodied Agent for Enhancing Task Execution in Dynamic Environments](https://doi.org/10.1109/iros60139.2025.11246638) | 2025 | Paper | <a href="https://github.com/SP4595/CLEA-Closed-Loop-Embodied-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DriveVLM-Dual: DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models](https://proceedings.mlr.press/v270/tian25c.html) | 2025 | Paper | — |
| [FlowPlan: Zero-Shot Task Planning with LLM Flow Engineering for Robotic Instruction Following](https://arxiv.org/abs/2503.02698) | 2025 | Paper | — |
| [FOREWARN: From Foresight to Forethought: VLM-In-the-Loop Policy Steering via Latent Alignment](https://arxiv.org/abs/2502.01828) | 2025 | Paper · [Project](https://yilin-wu98.github.io/forewarn/) | <a href="https://github.com/CMU-IntentLab/Forewarn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LAMS: LLM-Driven Automatic Mode Switching for Assistive Teleoperation](https://arxiv.org/abs/2501.08558) | 2025 | Paper | <a href="https://github.com/yirantao1000/lams"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [IDRA-H: LLM-Empowered Embodied Agent for Memory-Augmented Task Planning in Household Robotics](https://arxiv.org/abs/2504.21716) | 2025 | Paper | <a href="https://github.com/marc1198/chat-hsr"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManiAgent: An Agentic Framework for General Robotic Manipulation](https://arxiv.org/html/2510.11660) | 2025 | Paper · [Project](https://yi-yang929.github.io/ManiAgent/) | — |
| [FLARE (2024): Multi-Modal Grounded Planning and Efficient Replanning for Learning Embodied Agents with a Few Examples](https://doi.org/10.1609/aaai.v39i4.32455) | 2025 | Paper | <a href="https://github.com/snumprlab/flare"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints](https://arxiv.org/abs/2501.03841) | 2025 | Paper · [Project](https://omnimanip.github.io/) | — |
| [RobiButler: Robi Butler: Multimodal Remote Interaction with a Household Robot Assistant](https://doi.org/10.1109/icra55743.2025.11128329) | 2025 | Paper | <a href="https://github.com/threefruits/zoom_robot_interface"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems](https://arxiv.org/abs/2508.01415) | 2025 | Paper | — |
| [RoboReflect: A Robotic Reflective Reasoning Framework for Grasping Ambiguous-Condition Objects](https://arxiv.org/abs/2501.09307) | 2025 | Paper | — |
| [RoboGuard: Safety Guardrails for LLM-Enabled Robots](https://arxiv.org/html/2503.07885) | 2025 | Paper · [Project](https://robo-guard.github.io/) | <a href="https://github.com/KumarRobotics/RoboGuard"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SoFar: Language-Grounded Orientation Bridges Spatial Reasoning and Object Manipulation](https://arxiv.org/abs/2502.13143v1) | 2025 | Paper · [Project](https://qizekun.github.io/sofar/) | <a href="https://github.com/qizekun/SoFar"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SPINE (2024): SPINE: Online Semantic Planning for Missions with Incomplete Natural Language Specifications in Unstructured Environments](https://doi.org/10.1109/icra55743.2025.11128238) | 2025 | Paper | <a href="https://github.com/KumarRobotics/spine"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Proprio-MLLM: Towards Proprioception-Aware Embodied Planning for Dual-Arm Humanoid Robots](https://arxiv.org/abs/2510.07882) | 2025 | Paper | <a href="https://github.com/ds199895/DualTHOR"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [3D-Mem: 3D Scene Memory for Embodied Exploration and Reasoning](https://arxiv.org/abs/2411.17735) | 2024 | Paper · [Project](https://umass-embodied-agi.github.io/3D-Mem/) | <a href="https://github.com/UMass-Foundation-Model/3D-Mem"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LGX: Can an Embodied Agent Find Your “Cat-shaped Mug”? LLM-Based Zero-Shot Object Navigation](https://doi.org/10.1109/lra.2023.3346800) | 2024 | Paper · [Project](https://gamma.umd.edu/LGX/) | — |
| [COHERENT: Collaboration of Heterogeneous Multi-Robot System with Large Language Models](https://arxiv.org/abs/2409.15146) | 2024 | Paper | <a href="https://github.com/MrKeee/COHERENT"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CoPAL: Corrective Planning of Robot Actions with Large Language Models](https://doi.org/10.1109/icra57147.2024.10610434) | 2024 | Paper | — |
| [DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment](https://doi.org/10.1109/iros58592.2024.10802284) | 2024 | Paper | — |
| [VLMnav: End-to-End Navigation with Vision Language Models: Transforming Spatial Reasoning into Question-Answering](https://arxiv.org/html/2411.05755) | 2024 | Paper · [Project](https://jirl-upenn.github.io/VLMnav/) | <a href="https://github.com/Jirl-upenn/VLMnav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InCoRo: In-Context Learning for Robotics Control with Feedback Loops](https://arxiv.org/abs/2402.05188v1) | 2024 | Paper | — |
| [LLM Odor Search: Integrating Vision and Olfaction via Multi-Modal LLM for Robotic Odor Source Localization](https://doi.org/10.3390/s24247875) | 2024 | Paper | <a href="https://github.com/SunzidHassan/24_LLM-OSL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InterPreT: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning](https://arxiv.org/abs/2405.19758) | 2024 | Paper | <a href="https://github.com/hmz-15/interactive-predicate-learning"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MoMa-LLM: Language-Grounded Dynamic Scene Graphs for Interactive Object Search With Mobile Manipulation](https://doi.org/10.1109/lra.2024.3441495) | 2024 | Paper | <a href="https://github.com/robot-learning-freiburg/MoMa-LLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM3: LLM³: Large Language Model-based Task and Motion Planning with Motion Failure Reasoning](https://doi.org/10.1109/iros58592.2024.10801328) | 2024 | Paper | <a href="https://github.com/AssassinWS/LLM-TAMP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MOKA: Open-World Robotic Manipulation through Mark-Based Visual Prompting](https://arxiv.org/abs/2403.03174) | 2024 | Paper | <a href="https://github.com/moka-manipulation/moka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Open-Nav: Exploring Zero-Shot Vision-and-Language Navigation in Continuous Environment with Open-Source LLMs](https://arxiv.org/abs/2409.18794) | 2024 | Paper | <a href="https://github.com/YanyuanQiao/Open-Nav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ORGANA: A Robotic Assistant for Automated Chemistry Experimentation and Characterization](https://arxiv.org/html/2401.06949) | 2024 | Paper · [Project](https://ac-rad.github.io/organa/) | <a href="https://github.com/ac-rad/organa"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReMEmbR Nav: ReMEmbR: Building and Reasoning Over Long-Horizon Spatio-Temporal Memory for Robot Navigation](https://arxiv.org/abs/2409.13682) | 2024 | Paper | <a href="https://github.com/NVIDIA-AI-IOT/remembr"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoCo: Dialectic Multi-Robot Collaboration with Large Language Models](https://doi.org/10.1109/icra57147.2024.10610855) | 2024 | Paper | <a href="https://github.com/MandiZhao/robot-collab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SG-Nav: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation](https://arxiv.org/abs/2410.08189) | 2024 | Paper · [Project](https://bagh2178.github.io/SG-Nav/) | <a href="https://github.com/bagh2178/SG-Nav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLM-MPC: Vision Language Foundation Model (VLM)-Guided Model Predictive Controller (MPC) for Autonomous Driving](https://arxiv.org/abs/2408.04821) | 2024 | Paper | — |
| [Agent-Driver: A Language Agent for Autonomous Driving](https://arxiv.org/abs/2311.10813) | 2023 | Paper | <a href="https://github.com/PointsCoder/Agent-Driver"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CoELA: Building Cooperative Embodied Agents Modularly with Large Language Models](https://arxiv.org/abs/2307.02485) | 2023 | Paper | <a href="https://github.com/UMass-Embodied-AGI/CoELA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ConceptGraphs Planner: ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning](https://arxiv.org/abs/2309.16650) | 2023 | Paper | <a href="https://github.com/concept-graphs/concept-graphs"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DiscussNav: Discuss Before Moving: Visual Language Navigation via Multi-expert Discussions](https://arxiv.org/html/2309.11382) | 2023 | Paper | — |
| [Tanahashi et al.: Evaluation of Large Language Models for Decision Making in Autonomous Driving](https://arxiv.org/abs/2312.06351) | 2023 | Paper | — |
| [Lang2LTL: Grounding Complex Natural Language Commands for Temporal Tasks in Unseen Environments](https://proceedings.mlr.press/v229/liu23d.html) | 2023 | Paper · [Project](https://lang2ltl.github.io/) | <a href="https://github.com/h2r/Lang2LTL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HiCRISP: An LLM-based Hierarchical Closed-Loop Robotic Intelligent Self-Correction Planner](https://arxiv.org/abs/2309.12089) | 2023 | Paper · [Project](https://ming-bot.github.io/HiCRISP.github.io/) | <a href="https://github.com/ming-bot/HiCRISP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Language to Rewards: Language to Rewards for Robotic Skill Synthesis](https://proceedings.mlr.press/v229/yu23a.html) | 2023 | Paper | <a href="https://github.com/google-deepmind/language_to_reward_2023"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models](https://doi.org/10.1109/iccv51070.2023.00280) | 2023 | Paper | <a href="https://github.com/OSU-NLP-Group/LLM-Planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning](https://proceedings.mlr.press/v229/rana23a.html) | 2023 | Paper | — |
| [TidyBot: personalized robot assistance with large language models](https://doi.org/10.1007/s10514-023-10139-z) | 2023 | Paper | <a href="https://github.com/jimmyyhwu/tidybot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ViLaIn: Vision-Language Interpreter for Robot Task Planning](https://arxiv.org/abs/2311.00967) | 2023 | Paper | <a href="https://github.com/omron-sinicx/ViLaIn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedJev](https://github.com/FBddcz/embodied-jev) | — | Repository | <a href="https://github.com/FBddcz/embodied-jev"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o2-a1-model"></a>

## O2 / A1 Model

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ROS-LLM: A robot operating system framework for using large language models in embodied AI](https://doi.org/10.1038/s42256-026-01186-z) | 2026 | Paper | <a href="https://github.com/huawei-noah/HEBO/tree/master/ROSLLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video](https://atlas-humanoid.github.io/blog/) | 2026 | Project report · [Project](https://atlas-humanoid.github.io/) | — |
| [REAL: Exploratory, Communicative, and Deployable: Vision-Driven Embodied Agents for Open-World Mobile Manipulation](https://doi.org/10.1007/978-3-032-37422-6_36) | 2026 | Paper | <a href="https://github.com/InternRobotics/REAL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FARE: Fast-Slow Agentic Robotic Exploration](https://arxiv.org/html/2601.14681v1) | 2026 | Paper | — |
| [HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness](https://arxiv.org/abs/2611.08039) | 2026 | Paper · [Project](https://hitch.axell.top/) · [Model weights](https://huggingface.co/Axellwppr/HITCH) | <a href="https://github.com/Axellwppr/Hitch"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [KINO: A Keyframe Interface for VLM Planning and Whole-Body Control in Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.18869) | 2026 | Paper | — |
| [KPI: A Promptable Kernel for Physical Interaction on Humanoids](https://arxiv.org/abs/2609.36151) | 2026 | Paper | — |
| [ME-Brain: ME-Brain-1.0: Memory, Cognition and Action for Evolving Embodied Intelligence](https://arxiv.org/abs/2609.24271) | 2026 | Paper | — |
| [MIRA-Companion: MIRA: Real-Time Full-Duplex Human-Robot Interaction for Embodied Companions](https://arxiv.org/abs/2609.24547) | 2026 | Paper · [Project](https://gagajian.github.io/MIRA/) | — |
| [OCC4M: Object-Centric 4D Memory as an Action Interface for Robot Foundation Models](https://corl2026-memory.github.io/papers/032.pdf) | 2026 | Paper | — |
| [REVEAL: Agentic In-Hand Manipulation for Visual Exploration](https://arxiv.org/abs/2612.16866) | 2026 | Paper · [Project](https://reveal-inhand.github.io/) | — |
| [RoboCoach (Liu): RoboCoach: World Models as Active Coaches for Compositional Robot Skills](https://arxiv.org/abs/2609.39685) | 2026 | Paper · [Project](https://robocoach-ai.github.io/) | <a href="https://github.com/RoboCoach-AI/CoachWorld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [A²-MEAS: Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124) | 2026 | Paper · [Project](https://a2-meas.github.io/) | <a href="https://github.com/AutoLab-SAI-SJTU/A2MEAS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CoLMDriver: LLM-based Negotiation Benefits Cooperative Autonomous Driving](https://arxiv.org/abs/2503.08683) | 2025 | Paper | <a href="https://github.com/cxliu0314/CoLMDriver"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ImagineNav++: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination](https://arxiv.org/abs/2512.17435) | 2025 | Paper | — |
| [RobiButler: Robi Butler: Multimodal Remote Interaction with a Household Robot Assistant](https://doi.org/10.1109/icra55743.2025.11128329) | 2025 | Paper | <a href="https://github.com/threefruits/zoom_robot_interface"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoBridge: A Hierarchical Architecture Bridging Cognition and Execution for General Robotic Manipulation](https://doi.org/10.1109/iccv51701.2025.01354) | 2025 | Paper | <a href="https://github.com/abliao/RoBridge"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TAIROS: An Embodied AI Platform for Robotics Applications](https://cdn.tairos.tencent-cloud.com/downloads/tools/pdf/tairos.pdf) | 2025 | Paper | — |
| [VLA²: Empowering Vision-Language-Action Models with an Agentic Framework for Unseen Concept Manipulation](https://arxiv.org/abs/2510.14902) | 2025 | Paper | — |
| [DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment](https://doi.org/10.1109/iros58592.2024.10802284) | 2024 | Paper | — |
| [Foundation Models to the Rescue: Deadlock Resolution in Connected Multi-Robot Systems](https://arxiv.org/html/2404.06413) | 2024 | Paper · [Project](https://mit-realm.github.io/LLM-gcbfplus-website/) | — |
| [RACER: Rich Language-Guided Failure Recovery Policies for Imitation Learning](https://arxiv.org/abs/2409.14674) | 2024 | Paper · [Project](https://rich-language-failure-recovery.github.io/) | <a href="https://github.com/sled-group/RACER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SayCan: Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://proceedings.mlr.press/v205/ichter23a.html) | 2023 | Paper | <a href="https://github.com/google-research/google-research/tree/master/saycan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Grounded Decoding: Guiding Text Generation with Grounded Models for Embodied Agents](https://arxiv.org/abs/2303.00855) | 2023 | Paper | — |
| [Inner Monologue: Embodied Reasoning through Planning with Language Models](https://proceedings.mlr.press/v205/huang23c.html) | 2023 | Paper | — |
| [LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models](https://doi.org/10.1109/iccv51070.2023.00280) | 2023 | Paper | <a href="https://github.com/OSU-NLP-Group/LLM-Planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM-State: Open World State Representation for Long-horizon Task Planning with Large Language Model](https://arxiv.org/abs/2311.17406) | 2023 | Paper | — |
| [LoHoRavens Caption: LoHoRavens: A Long-Horizon Language-Conditioned Benchmark for Robotic Tabletop Manipulation](https://arxiv.org/abs/2310.12020) | 2023 | Paper | — |
| [KnowNo: Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://proceedings.mlr.press/v229/ren23a.html) | 2023 | Paper | <a href="https://github.com/google-research/google-research/tree/master/language_model_uncertainty"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SayNav: Grounding Large Language Models for Dynamic Planning to Navigation in New Environments](https://arxiv.org/abs/2309.04077) | 2023 | Paper | <a href="https://github.com/arajv/SayNav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Text2Motion: from natural language instructions to feasible plans](https://doi.org/10.1007/s10514-023-10131-7) | 2023 | Paper | — |
| [NLMap–SayCan: Open-vocabulary Queryable Scene Representations for Real World Planning](https://arxiv.org/abs/2209.09874) | 2022 | Paper | — |
| [Socratic Models: Composing Zero-Shot Multimodal Reasoning with Language](https://arxiv.org/abs/2204.00598) | 2022 | Paper · [Project](https://socraticmodels.github.io/) | — |

<a id="o2-a2"></a>

## O2 / A2

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Action Reasoning 2.0: A Brain-inspired Hierarchical Framework for Zero-Shot Robot Task Reasoning and Execution](https://arxiv.org/abs/2609.05985v1) | 2026 | Paper | — |
| [Closed-Loop Multi-Agent: A Closed-Loop Multi-Agent Framework for Robust Multi-Robot Manipulation](https://arxiv.org/abs/2607.06990v1) | 2026 | Paper | — |
| [PHILIA: A Glimpse into Long-term Physical Coexistence with Intelligent Robots](https://arxiv.org/abs/2607.11377) | 2026 | Paper | — |
| [Situated Conversation: A Modern System Recipe for Situated Embodied Human-Robot Conversation with Real-Time Multimodal LLMs and Tool-Calling](https://arxiv.org/html/2602.04157v1) | 2026 | Paper | — |
| [ABot-Claw: A Foundation for Persistent, Cooperative, and Self-Evolving Robotic Agents](https://arxiv.org/html/2604.10096) | 2026 | Paper | <a href="https://github.com/amap-cvlab/ABot-Claw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ACE: Agentic Control for Embodied Manipulation via Zero-shot Workflow Reasoning](https://arxiv.org/abs/2607.04162v1) | 2026 | Paper | — |
| [CLUE: Actively Resolving Contextual Uncertainty for Underspecified Tasks in Natural Language](https://arxiv.org/html/2609.30428v1) | 2026 | Paper · [Project](https://zacravichandran.github.io/CLUE) | — |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Flexible but Fragile: Agentic AI for Robot Control: Flexible but Still Fragile](https://doi.org/10.1609/aaaiss.v8i1.42578) | 2026 | Paper | — |
| [Industrial SDI: Agentic Neuro-Symbolic Planning and Commissioning for Human-in-the-Loop Industrial Robotics with Digital Twins](https://arxiv.org/abs/2606.08214) | 2026 | Paper | — |
| [Agentic Policies Tutorial: Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301) | 2026 | Paper · [Project](https://agenticpolicies.org/) | <a href="https://github.com/VT-Collab/agentic-tutorial"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AgenticNav: Zero-Shot Vision-and-Language Navigation as a Tool-Calling Harness](https://arxiv.org/abs/2606.10577) | 2026 | Paper | — |
| [Analytic Concept-Centric Memory: Analytic Concept-Centric Memory for Agentic Embodied Manipulation](https://arxiv.org/abs/2606.29774) | 2026 | Paper | — |
| [AnchorVLN: Geometry-Anchored Vision-Language Grounding Reasoning for Open-Vocabulary Navigation](https://arxiv.org/abs/2609.12285v1) | 2026 | Paper | <a href="https://github.com/aryanmangal769/embodied-nav-mcp"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EvoLife: Ask to Evolve: A Unified Harness for Lifelong Embodied Navigation with Hybrid Action Space and Persistent Memory](https://arxiv.org/abs/2610.39446) | 2026 | Paper · [Project](https://kai-sheng-caesar.github.io/EvoLife-Web/) | — |
| [AtomHarness: Atomic-Level Harnessing for Efficient Agentic Robots](https://arxiv.org/abs/2612.22959) | 2026 | Paper | — |
| [Auriga: Auriga Technical Report: A Task-Agnostic Agent Harness for Zero-Shot Embodied Manipulation](https://arxiv.org/abs/2611.01112) | 2026 | Paper · [Project](https://auriga.stelledge.com/) | <a href="https://github.com/lose4578/Auriga"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MetaToolROS: Bridging Thought and Action: Taming Long-Horizon Instability in Open-Source LLM Agents with a MetaTool-Enhanced ROS Framework](https://arxiv.org/html/2609.13335v1) | 2026 | Paper | — |
| [ChunkAct: Action Chunking for Agentic Robotics](https://arxiv.org/abs/2610.18874) | 2026 | Paper | — |
| [CLASP: Language-Driven Robot Skill Selection and Composition using Task-Parameterized Learning](https://arxiv.org/abs/2606.08169) | 2026 | Paper | — |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [Cognitive Reality: CognitiveReality: Robot-Agnostic Semantic Gaussian Mapping with an LLM Agent for Immersive Collaborative VR Teleoperation](https://arxiv.org/abs/2609.31418v1) | 2026 | Paper | — |
| [uni-robot-agent: Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | 2026 | Paper · [Project](https://openrua.ai/) · [LIBERO distillation experiment](https://www.ishannagpal.com/robot) | <a href="https://github.com/Open-RUA/uni-robot-agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexHoldem: An Agentic Robotics Benchmark for Dexterous Manipulation in Texas Hold’em](https://arxiv.org/abs/2605.18727) | 2026 | Paper · [Project](https://dexholdem.github.io/Dexholdem/) | <a href="https://github.com/DexHoldem/DexHoldemSKills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DynaHarness: A Dynamic Physical Harness for Self-Evolving Robot Agents](https://arxiv.org/abs/2609.40306) | 2026 | Paper | — |
| [EmbodiedSkillBench: Embodied Skill Bench: Benchmarking How Well Agents with Embodied Skills Perform on Physical Tasks](https://arxiv.org/abs/2610.16238) | 2026 | Paper | <a href="https://github.com/HanZhi306/EmbodiedSkill-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EMERGE-Policy: A Robot Mind Emerges Beyond a Single Policy](https://arxiv.org/html/2608.29896v1) | 2026 | Paper · [Project](https://emerge-policy.github.io/EMERGE-Policy/) | <a href="https://github.com/EMERGE-Policy/EMERGE-Policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied Tools: Enabling Extensible Embodied Capabilities with Tools](https://arxiv.org/abs/2605.26637) | 2026 | Paper | — |
| [OpenETA: ETA: A New Agentic Paradigm for Embodied Tasks](https://arxiv.org/abs/2608.03924) | 2026 | Paper | <a href="https://github.com/OpenMOSS/OpenETA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021v1) | 2026 | Paper · [Project](https://roboterax.github.io/Fast-RUA/) | <a href="https://github.com/roboterax/Fast-RUA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FEIJOA: Task-Driven Grounding and Execution for Mobile Manipulation](https://openreview.net/forum?id=Eq3xq6KZDC) | 2026 | Paper | — |
| [SPROUT: Generalized Planning Interfaces for Agentic Robotics](https://openreview.net/forum?id=sU18hA2zbD) | 2026 | Paper | — |
| [Robo-MOPD: Generalizing Agentic Robotics via Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.30997v1) | 2026 | Paper | — |
| [GR00T 2 Assist: GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) | 2026 | Technical report · [Project](https://research.nvidia.com/labs/gear/gr00t-2/) | — |
| [HarnessVLN: Unifying Training-Free Embodied Navigation through an Agent Harness](https://arxiv.org/abs/2609.15195) | 2026 | Paper | — |
| [HFLEX-EQA: Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering](https://arxiv.org/abs/2609.26360v1) | 2026 | Paper | — |
| [HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory](https://arxiv.org/abs/2606.23565) | 2026 | Paper | <a href="https://github.com/HorizonRobotics/HoloAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [IROSA: Interactive Robot Skill Adaptation Using Natural Language](https://doi.org/10.1109/lra.2026.3671560) | 2026 | Paper | <a href="https://github.com/DLR-RM/IROSA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PSP-Agent: LADDER: A Long-Horizon Robot Manipulation Benchmark](https://arxiv.org/abs/2610.18053) | 2026 | Paper · [Project](https://ladderrobotics.ai/) | <a href="https://github.com/insait-institute/ladder"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [lampOS: The open-source operating system for physical AI](https://github.com/autonomous-ai/lampOS) | 2026 | Repository | <a href="https://github.com/autonomous-ai/lampOS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation](https://arxiv.org/html/2606.27871v1) | 2026 | Paper | — |
| [MaCoPlanner: LLM-Assisted Manual-Compiled Task Planning with Proactive Safety Verification for Robotic Industrial Panel Operation](https://arxiv.org/abs/2608.28300v1) | 2026 | Paper | <a href="https://github.com/XinGP/MaCoPlanner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Distributed UAV Context: Managing Context and Communication in Distributed Agentic UAV Swarms](https://arxiv.org/html/2610.01569v1) | 2026 | Paper | — |
| [PROBE: MG-VQA: Manipulation Grounded Visual Question Answering with VLMs](https://arxiv.org/abs/2608.17129) | 2026 | Paper | <a href="https://github.com/vineet2104/MG-VQA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | 2026 | Paper · [Project](https://molinx.com/research/neso/) | <a href="https://github.com/molinx-ai/Neso"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ORA: Open Robot-Use Agents](https://haoailab.com/blogs/ora/) | 2026 | Technical blog | <a href="https://github.com/hao-ai-lab/ORA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PEACE: A Planner-Executor Agent with Constraint Enforcement for UAVs](https://arxiv.org/abs/2606.00104v1) | 2026 | Paper | <a href="https://github.com/erdemuysalx/PEACE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Pigey: Physical Agency: Better Robot Performance Through Better Interfaces](https://openreview.net/forum?id=SlmaqmaqW0) | 2026 | Paper | <a href="https://github.com/lianegalanti/Pigey"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PLAMI: Efficient Robot Agents for Long-Horizon Manipulation](https://arxiv.org/abs/2612.19034) | 2026 | Paper · [Project](https://www.di.ens.fr/willow/research/plami/) | — |
| [ZAP: Pretraining Knows What, Simulation Teaches How: Compositional Generalization for Agentic Robotics](https://arxiv.org/abs/2610.35817) | 2026 | Paper | — |
| [Q0-Preview](https://robodojo-benchmark.com/leaderboard/rollouts/Q0_Preview?bench=sim) | 2026 | Benchmark submission | <a href="https://github.com/XPolicyLab/XPolicyLab/tree/main/policy/Q0_Preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Qwen-RobotNav: Qwen-RobotNav Technical Report: A Scalable Navigation Model Designed for an Agentic Navigation System](https://arxiv.org/abs/2606.18112) | 2026 | Paper | — |
| [RA-RT: Robot Agents in Real Time via Learned Asynchronous Skill Scheduling](https://arxiv.org/abs/2611.40946) | 2026 | Paper · [Project](https://research.beingbeyond.com/ra-rt) | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoC: Reasoning on Call: Efficient Agentic Robot Control for Long-Horizon Robot Manipulation](https://arxiv.org/abs/2611.26341) | 2026 | Paper | — |
| [RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement](https://arxiv.org/abs/2609.27612) | 2026 | Paper | — |
| [RHO: Your Coding Agent is Secretly a Roboticist](https://arxiv.org/abs/2606.16458) | 2026 | Paper | <a href="https://github.com/KE7/HELIX"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation](https://arxiv.org/abs/2609.29389) | 2026 | Paper | <a href="https://github.com/Robo-Harness/k1"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks](https://doi.org/10.1007/978-3-032-36987-1_17) | 2026 | Paper | <a href="https://github.com/RoboClaw-Robotics/RoboClaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboDoctor: Training-Free Recursive Self-Improvement for Robot Policies](https://arxiv.org/abs/2610.35604) | 2026 | Paper | <a href="https://github.com/THUSI-Lab/RoboDoctor"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2609.37583) | 2026 | Paper | <a href="https://github.com/RUCKBReasoning/RoboHarn-Evo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboHarness (BinceQu): RoboHarness: A Simple Harness Outperforms VLA and World Action Models](https://arxiv.org/abs/2610.14018) | 2026 | Paper · [Project](https://bincequ.github.io/RoboHarness/) | <a href="https://github.com/BinceQu/RoboHarness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboHarness (Huang): RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](https://arxiv.org/abs/2607.18060) | 2026 | Paper | — |
| [RobotUse: Allocating Computation, Context, and Decisions](https://arxiv.org/abs/2610.04929) | 2026 | Paper · [Project](https://robotuse-team.github.io/) | <a href="https://github.com/robotuse-team/RobotUse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboVerify: A Self-Verification Framework for Agentic Robotics](https://arxiv.org/abs/2611.40769) | 2026 | Paper · [Project](https://roboverify.github.io/) | <a href="https://github.com/yzliu84/RoboVerify"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ROSClaw: An OpenClaw ROS 2 Framework for Agentic Robot Control and Interaction](https://arxiv.org/abs/2603.26997) | 2026 | Paper | <a href="https://github.com/ROSClaw/rosclaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SafeMem: Safe Task Planning with Long-Term Graph Memory for Embodied Agents](https://arxiv.org/html/2609.08444v1) | 2026 | Paper · [Project](https://sites.google.com/view/safemem) | <a href="https://github.com/lty759/SafeMem"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NavMCP: Scaffolding Foundation Models into Physical-World Agents Pushes the Frontier of Long-Horizon Navigation](https://arxiv.org/html/2608.30396v1) | 2026 | Paper | — |
| [SCOPE: Real-Time Natural Language Camera Agent at the Edge: A Sim-to-Real Benchmark and Analysis of Open-Source Vision and Language Agents for PTZ Camera Tasks](https://doi.org/10.1145/3757279.3785641) | 2026 | Paper | <a href="https://github.com/HindsboNikolaj/SCOPE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [SERP: Self-Evolutionary Replanning for Failure-Aware Motion Planning](https://arxiv.org/abs/2603.02772) | 2026 | Paper | — |
| [Physical Coding: Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence](https://arxiv.org/abs/2609.35432) | 2026 | Paper | — |
| [TAMPAgent: Agentic Belief-Space Planning for Mobile Manipulation](https://arxiv.org/abs/2611.03584) | 2026 | Paper · [Project](https://umishra.me/TAMPAgent/) | — |
| [TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments](https://arxiv.org/abs/2610.30043) | 2026 | Paper · [Project](https://xuyicheng-zju.github.io/TARSphere/) | <a href="https://github.com/xuyicheng-zju/TARSphere"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/abs/2610.41216) | 2026 | Paper · [Project](https://garfield-kh.github.io/TinyAstral/) | <a href="https://github.com/Garfield-kh/TinyAstral"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [X-Harness: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | 2026 | Paper | <a href="https://github.com/google-research/x-as-policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [A²-MEAS: Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124) | 2026 | Paper · [Project](https://a2-meas.github.io/) | <a href="https://github.com/AutoLab-SAI-SJTU/A2MEAS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [THEA: Towards the Harness of Embodied Agents](https://arxiv.org/abs/2608.11246) | 2026 | Paper | <a href="https://github.com/EIT-HAI/Thea"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TypeGo: An OS Runtime for Embodied Agents](https://arxiv.org/abs/2607.05482) | 2026 | Paper | — |
| [Unitree RobotSkills](https://github.com/unitreerobotics/unitree_robotskills) | 2026 | Software | <a href="https://github.com/unitreerobotics/unitree_robotskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLM-DEWM: Dynamic External World Model for Verifiable and Resilient Vision-Language Planning in Manufacturing](https://arxiv.org/abs/2602.15549) | 2026 | Paper | — |
| [WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception](https://arxiv.org/abs/2611.41697v1) | 2026 | Paper · [Project](https://ytydt-reuz.github.io/WB-RSI-Website/) | — |
| [WCM: World-Cognition Model for Generalizable Human-Robot Interaction](https://arxiv.org/html/2607.22999v1) | 2026 | Paper | — |
| [WAA: World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal](https://arxiv.org/abs/2609.29964) | 2026 | Paper | — |
| [ROSA: Enabling Novel Mission Operations and Interactions with ROSA: The Robot Operating System Agent](https://doi.org/10.1109/aero63441.2025.11068426) | 2025 | Paper · [Project](https://github.com/nasa-jpl/rosa) | <a href="https://github.com/nasa-jpl/rosa"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ARNA: General-Purpose Robotic Navigation via LVLM-Orchestrated Perception, Reasoning, and Acting](https://arxiv.org/abs/2506.17462) | 2025 | Paper | — |
| [IVE: Imagine, Verify, Execute: Memory-guided Agentic Exploration with Vision-Language Models](https://arxiv.org/abs/2505.07815) | 2025 | Paper · [Project](https://ive-robot.github.io/) | — |
| [ITP: Interactive Task Planning with Language Models](https://openreview.net/forum?id=VmfWywWuYQ) | 2025 | Paper | <a href="https://github.com/Boyiliee/ITP-BobaRobot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OWMM-Agent: Open World Mobile Manipulation With Multi-modal Agentic Data Synthesis](https://arxiv.org/abs/2506.04217) | 2025 | Paper · [Project](https://hhyhrhy.github.io/owmm-agent-project/) | <a href="https://github.com/HHYHRHY/OWMM-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ProVox: Personalization and Proactive Planning for Situated Human-Robot Collaboration](https://arxiv.org/abs/2506.12248) | 2025 | Paper · [Project](https://provox-2025.github.io/) | — |
| [RAI: Flexible Agent Framework for Embodied AI](https://doi.org/10.1007/978-3-032-05925-3_16) | 2025 | Paper | <a href="https://github.com/RobotecAI/rai"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ResponsibleRobotBench: Benchmarking Risk-Aware Task-Level Decision Making for Robotic Manipulation with Large Multimodal Models](https://arxiv.org/abs/2512.04308) | 2025 | Paper | — |
| [RoboDexVLM: Visual Language Model-Enabled Task Planning and Motion Control for Dexterous Robot Manipulation](https://arxiv.org/abs/2503.01616) | 2025 | Paper | <a href="https://github.com/henryhcliu/robodex_vlm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboOS-NeXT: A Unified Memory-based Framework for Lifelong, Scalable, and Robust Multi-Robot Collaboration](https://arxiv.org/abs/2510.26536) | 2025 | Paper | — |
| [RoboOS: A Hierarchical Embodied Framework for Cross-Embodiment and Multi-Agent Collaboration](https://arxiv.org/abs/2505.03673) | 2025 | Paper | <a href="https://github.com/FlagOpen/RoboOS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SAFER: Safety Aware Task Planning via Large Language Models in Robotics](https://arxiv.org/abs/2503.15707) | 2025 | Paper | — |
| [Trinity Humanoid: Trinity: A Modular Humanoid Robot AI System](https://arxiv.org/abs/2503.08338) | 2025 | Paper | — |
| [Bi-VLA: Vision-Language-Action Model-Based System for Bimanual Robotic Dexterous Manipulations](https://arxiv.org/abs/2405.06039) | 2024 | Paper | — |
| [ConceptAgent: LLM-Driven Precondition Grounding and Tree Search for Robust Task Planning and Execution](https://arxiv.org/html/2410.06108) | 2024 | Paper | — |
| [DaDu-E: Rethinking the Role of Large Language Model in Robotic Computing Pipeline](https://arxiv.org/abs/2412.01663) | 2024 | Paper | <a href="https://github.com/RLC-Lab/DaDu_E"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedRAG: Dynamic 3D Scene Graph Retrieval for Efficient and Scalable Robot Task Planning](https://arxiv.org/abs/2410.23968) | 2024 | Paper | — |
| [MOSAIC: Modular Foundation Models for Assistive and Interactive Cooking](https://arxiv.org/abs/2402.18796) | 2024 | Paper · [Project](https://portal-cornell.github.io/MOSAIC/) | — |
| [MERLIN2: Integration of Large Language Models within Cognitive Architectures for Autonomous Robots](https://arxiv.org/abs/2309.14945) | 2023 | Paper | — |
| [Interactive Planning: Interactive Planning Using Large Language Models for Partially Observable Robotics Tasks](https://arxiv.org/abs/2312.06876) | 2023 | Paper | — |
| [PG-VLM: Physically Grounded Vision-Language Models for Robotic Manipulation](https://arxiv.org/abs/2309.02561) | 2023 | Paper | — |
| [RoboGPT: an intelligent agent of making embodied long-term decisions for daily instruction tasks](https://arxiv.org/abs/2311.15649) | 2023 | Paper | — |
| [Self-Recovery Prompting: Promptable General Purpose Service Robot System with Foundation Models and Self-Recovery](https://arxiv.org/abs/2309.14425) | 2023 | Paper · [Project](https://sites.google.com/view/srgpsr) | — |
| [AgenticROS](https://github.com/Corebrum/corebrum-synapse) | — | Software | — |
| [DimOS: Dimensional: Robotics Agent Framework](https://github.com/dimensionalOS/dimos/tree/0f65afc34c6012e2d7924e620fb24fcb9f171510) | — | Software | <a href="https://github.com/dimensionalOS/dimos"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied Agents](https://github.com/automatika-robotics/embodied-agents) | — | Software · [Project](https://automatika-robotics.github.io/embodied-agents/) | <a href="https://github.com/automatika-robotics/embodied-agents"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o2-a3"></a>

## O2 / A3

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ROS-LLM: A robot operating system framework for using large language models in embodied AI](https://doi.org/10.1038/s42256-026-01186-z) | 2026 | Paper | <a href="https://github.com/huawei-noah/HEBO/tree/master/ROSLLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AGP: Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) | 2026 | Paper | <a href="https://github.com/agent-as-policy-2026/agent-as-policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | Paper | <a href="https://github.com/NVlabs/ASPIRE/tree/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Auriga: Auriga Technical Report: A Task-Agnostic Agent Harness for Zero-Shot Embodied Manipulation](https://arxiv.org/abs/2611.01112) | 2026 | Paper · [Project](https://auriga.stelledge.com/) | <a href="https://github.com/lose4578/Auriga"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Auto-HSI: Personalized human control of a robot swarm on demand by using LLMs for online automatic code generation](https://arxiv.org/abs/2609.16346v1) | 2026 | Paper | [Code archive](https://zenodo.org/records/22758068) |
| [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | 2026 | Paper | — |
| [AA-Robotics-Sim v0.1: Can language models drive a humanoid robot? Introducing AA-Robotics-Sim v0.1](https://artificialanalysis.ai/articles/aa-robotics-sim) | 2026 | Project / report | — |
| [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://proceedings.mlr.press/v306/fu26u.html) | 2026 | Paper | <a href="https://github.com/capgym/cap-x"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents](https://arxiv.org/abs/2610.40799) | 2026 | Paper · [Project](https://waltstephen.github.io/captain/) | <a href="https://github.com/waltstephen/CaPtain"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [CaTS: Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision](https://arxiv.org/abs/2611.38632) | 2026 | Paper · [Project](https://iairplane.github.io/tactile_agent_page/) | — |
| [CoRAL: Contact-Rich Adaptive LLM-based Control for Robotic Manipulation](https://arxiv.org/html/2605.02600) | 2026 | Paper · [Project](https://sites.google.com/view/lira-coral) | — |
| [DaP: Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378) | 2026 | Paper · [Project](https://jingliangli.com/DaP/) | — |
| [uni-robot-agent: Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | 2026 | Paper · [Project](https://openrua.ai/) · [LIBERO distillation experiment](https://www.ishannagpal.com/robot) | <a href="https://github.com/Open-RUA/uni-robot-agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Geometric Abstraction: Do Agentic Policies Need to Look at Every Step? Geometric Abstraction for Reasoning and Action](https://openreview.net/forum?id=CQFstcjx1Z) | 2026 | Paper | <a href="https://github.com/Spectraorder/geometric-abstraction"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Drone-Bench: Tracking Simple Drone Surveillance Capabilities of Frontier Models](https://andonlabs.com/docs/Drone_Bench.pdf) | 2026 | Paper · [Project](https://andonlabs.com/evals/drone-bench) | — |
| [EmbodiedLab: Benchmarking Embodied Agents That Act to Know](https://arxiv.org/abs/2610.35385) | 2026 | Paper · [Project](https://hexafuture.ai/benchmarks/embodiedlab/) | <a href="https://github.com/HexaFuture/EmbodiedLab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PyRUA-Lean: Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success Rate but 65% Fewer Tokens](https://arxiv.org/abs/2610.01939) | 2026 | Paper | <a href="https://github.com/DAGroup-PKU/PyRUA-Lean"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Fly-by-Code: Embodied Coding Agents for Aerial Manipulation with Active Visual and Physical Feedback](https://arxiv.org/abs/2610.12549) | 2026 | Paper · [Project](https://fly-by-code.github.io/) | — |
| [FORCA: A Force-Aware Coding Agent for Contact-Rich Robot Manipulation](https://arxiv.org/abs/2610.31841) | 2026 | Paper · [Project](https://tanoom.github.io/forca/) | — |
| [AgentChord: From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation](https://arxiv.org/abs/2605.11951) | 2026 | Paper | <a href="https://github.com/EDEM-AI/AgentChord"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks](https://arxiv.org/abs/2607.05369) | 2026 | Paper | <a href="https://github.com/graph-robots/graph-as-policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Local Coding Agent: Generalizing Manipulation Skills with a Local Coding Agent](https://arxiv.org/abs/2609.26499v1) | 2026 | Paper · [Project](https://rtalwar2.github.io/agentic-coding-for-robot-manipulation/) | — |
| [Guava: Distilling Frontier VLMs into a Compact Agent through a Robotic Manipulation Harness](https://arxiv.org/abs/2606.18363v3) | 2026 | Paper | <a href="https://github.com/hdacnw/guava-release"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World](https://arxiv.org/abs/2610.23479) | 2026 | Paper | <a href="https://github.com/HexaFuture/HexaShell"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [IMR-LLM: Industrial Multi-Robot Task Planning and Program Generation using Large Language Models](https://arxiv.org/html/2603.02669v1) | 2026 | Paper | — |
| [Inspect Robots: Evaluating the Capabilities and Safety of Embodied AI](https://arxiv.org/abs/2610.06306) | 2026 | Paper | <a href="https://github.com/robocurve/inspect-robots"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InstAgent: A Recursively Self-Improving Agent Operating System for Heterogeneous Robot Collaboration](https://arxiv.org/abs/2610.23098) | 2026 | Paper | — |
| [Waddle: Introducing Waddle: Agents that Control Robots](https://waddlelabs.ai/research/introducing-waddle) | 2026 | Project / report | — |
| [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | 2026 | Paper · [Project](https://kinex-agent.org/) | <a href="https://github.com/stacx-lab/kinex"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PSP-Agent: LADDER: A Long-Horizon Robot Manipulation Benchmark](https://arxiv.org/abs/2610.18053) | 2026 | Paper · [Project](https://ladderrobotics.ai/) | <a href="https://github.com/insait-institute/ladder"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LEAP: Lean as Policy for Verifiable Robot Control](https://arxiv.org/abs/2611.36564) | 2026 | Paper · [Project](https://lean-as-policy.github.io/) · [Official repository (code pending)](https://github.com/WeichenFan/LEAP) | — |
| [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://lento-1.github.io/) | 2026 | Project / report | <a href="https://github.com/RLinf/RPent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManipISA: Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | 2026 | Paper | <a href="https://github.com/Harbara-Ai/ManipISA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [URAI: Make Code as Policy Great Again: Frontier Agents Write, Call, and Evolve Robot Tools](https://arxiv.org/abs/2609.39018) | 2026 | Paper | — |
| [META-Robot: Self-Cognition and Capability Scaling in Agentic Robots](https://arxiv.org/abs/2610.41868) | 2026 | Paper | — |
| [AMP1: On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892) | 2026 | Paper · [Project](https://apple-aiml-research.github.io/ml-amp/) | <a href="https://github.com/apple-aiml-research/ml-amp"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysCaP: Grounding Code-as-Policy Agent with Physics-Informed Exploration](https://arxiv.org/abs/2608.21031) | 2026 | Paper · [Project](https://physcap.github.io/) · [Workshop paper](https://openreview.net/forum?id=JprkI7JQDW) | <a href="https://github.com/physcap/physcap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RATs: Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | 2026 | Paper | <a href="https://github.com/Playful-RATs/rats"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents](https://arxiv.org/abs/2611.36808) | 2026 | Paper | — |
| [PyRUA-Coder: PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172) | 2026 | Paper | <a href="https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents](https://arxiv.org/abs/2611.33144) | 2026 | Paper · [Project](https://vme0522.github.io/PyRUA-Dex/) | <a href="https://github.com/DAGroup-PKU/PyRUA-Lean/tree/dex"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RAPID: Robot Agentic Programming from Demonstrations](https://arxiv.org/abs/2609.30249) | 2026 | Paper | — |
| [RE-0: Verified Recursive Improvement of Embodied Code-as-Policy Agents through Local On-Policy Distillation](https://arxiv.org/abs/2609.32416) | 2026 | Paper | — |
| [REA: A Routed Embodied Agent Runtime for Asynchronous Brain-Cerebellum Control](https://arxiv.org/abs/2610.42053) | 2026 | Paper · [Project](https://mikeeeeeeeeeeeeee.github.io/REA/) | <a href="https://github.com/InfRec-Cardinal/REA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Real2Gym: Building Gyms from Videos, Bringing Skills to Robots](https://arxiv.org/abs/2609.37089) | 2026 | Paper | <a href="https://github.com/real2gym/R2G_Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Real2Sim Active Perception: Real2Sim via Active Perception with Behavior Trees Automatically Generated by VLMs](https://arxiv.org/abs/2601.08454) | 2026 | Paper | — |
| [RPG: Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.02204) | 2026 | Paper | — |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [StageCraft: Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | 2026 | Paper | <a href="https://github.com/yy-yi/StageCraft"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Retriever: Composing the Perception-Reasoning-Action Loop for Long-Horizon Manipulation](https://arxiv.org/abs/2607.17213) | 2026 | Paper | <a href="https://github.com/openretriever/retriever"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RHO: Your Coding Agent is Secretly a Roboticist](https://arxiv.org/abs/2606.16458) | 2026 | Paper | <a href="https://github.com/KE7/HELIX"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboAware: Learning to Coordinate Embodied Skills from Counterfactual Outcomes](https://arxiv.org/abs/2610.11480) | 2026 | Paper | — |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [RoboHarness (BinceQu): RoboHarness: A Simple Harness Outperforms VLA and World Action Models](https://arxiv.org/abs/2610.14018) | 2026 | Paper · [Project](https://bincequ.github.io/RoboHarness/) | <a href="https://github.com/BinceQu/RoboHarness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkills: A minimal set of agent workflows and tools for robotics](https://github.com/openrobokit/roboskills) | 2026 | Repository · [Project](https://openrobokit.com/roboskills/) | <a href="https://github.com/openrobokit/roboskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [WorldScape-R²SI: R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | 2026 | Paper · [Project](https://r2si.worldscape.io/) | <a href="https://github.com/manifoldai-research/R2SI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HiPhys-RSI: Scaling by Structure: What Forms Can Scaling Take in Embodied AI?](https://behavior1k-champion.com/assets/HiPhys-RSI_tech_report.pdf) | 2026 | Technical report · [Project](https://behavior1k-champion.com/) | — |
| [RAX: Scaling Online Exploration for Robot Agents](https://arxiv.org/abs/2610.22496) | 2026 | Paper | <a href="https://github.com/robot-agent-exploration/rax/tree/real/franka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [Physical Coding: Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence](https://arxiv.org/abs/2609.35432) | 2026 | Paper | — |
| [STAGE: Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2611.35981) | 2026 | Paper | — |
| [SUTO: Failure-Localized Reasoning for Robot Task Planning and Execution](https://openreview.net/forum?id=BCdDYO0jo9) | 2026 | Paper | — |
| [The Harness: One Agent Harness for Anything that Acts](https://web.eecs.umich.edu/~stellayu/publication/doc/2026harnessCoRLL.pdf) | 2026 | Paper · [Project](https://harness.lmms-lab.com/) | <a href="https://github.com/EvolvingLMMs-Lab/the-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robot Whips: The need for speed](https://krishnasuresh.org/blog/2026/robot-whips/) | 2026 | Technical blog | — |
| [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | 2026 | Paper | — |
| [TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109) | 2026 | Paper | — |
| [X-Harness: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | 2026 | Paper | <a href="https://github.com/google-research/x-as-policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182) | 2026 | Paper · [Project](https://umass-embodied-agi.github.io/TripwireAgent/) | — |
| [Uni-StereoX: Metric Point Clouds as Shared State for Robot-Use Agents](https://arxiv.org/abs/2612.22483) | 2026 | Paper | — |
| [OpenCaP: What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment](https://arxiv.org/abs/2612.02930) | 2026 | Paper · [Project](https://forall-labs.github.io/OpenCaP/) | <a href="https://github.com/forall-labs/OpenCaP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Zetta: Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence](https://arxiv.org/abs/2608.16590) | 2026 | Paper | <a href="https://github.com/air-embodied-brain/Zetta-Embodiment"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Chain-of-Modality: Learning Manipulation Programs from Multimodal Human Videos with Vision-Language-Models](https://arxiv.org/abs/2504.13351) | 2025 | Paper · [Project](https://chain-of-modality.github.io/) | — |
| [CaSP: Code-as-Symbolic-Planner: Foundation Model-Based Robot Planning via Symbolic Code Generation](https://doi.org/10.1109/iros60139.2025.11247174) | 2025 | Paper | <a href="https://github.com/yongchao98/Code-as-Symbolic-Planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ELLMER: Embodied large language models enable robots to complete complex tasks in unpredictable environments](https://doi.org/10.1038/s42256-025-01005-x) | 2025 | Paper | <a href="https://github.com/ruaridhmon/ELLMER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenSwarm: Scalable Multi-Robot Code-Policy Generation and Deployment via Language Models](https://arxiv.org/abs/2503.23875v2) | 2025 | Paper | <a href="https://github.com/windylab/genswarm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MAESTRO: Orchestrating Robotics Modules with Coding Agents for Zero-Shot Generalist Robots](https://arxiv.org/abs/2511.00917) | 2025 | Paper | <a href="https://github.com/penn-pal-lab/maestro"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MTP: Memory Transfer Planning: LLM-driven Context-Aware Code Adaptation for Robot Manipulation](https://arxiv.org/abs/2509.24160) | 2025 | Paper | — |
| [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://proceedings.mlr.press/v270/huang25g.html) | 2025 | Paper · [Project](https://rekep-robot.github.io/) | <a href="https://github.com/huangwl18/ReKep"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DAHLIA: Robotic Long-Horizon Manipulation with Progressive In-Context Code Generation and Episodic Feedback](https://arxiv.org/abs/2503.21969) | 2025 | Paper | <a href="https://github.com/Ghiara/DAHLIA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NeSyRo: Towards Reliable Code-as-Policies: A Neuro-Symbolic Framework for Embodied Task Planning](https://arxiv.org/abs/2510.21302) | 2025 | Paper | — |
| [ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](https://arxiv.org/abs/2509.24219) | 2025 | Paper | <a href="https://github.com/PanasonicConnect/vireskill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ChatGPT for Robotics: Design Principles and Model Abilities](https://doi.org/10.1109/ACCESS.2024.3387941) | 2024 | Paper | — |
| [COME-robot: Closed-Loop Open-Vocabulary Mobile Manipulation with GPT-4V](https://arxiv.org/abs/2404.10220) | 2024 | Paper | — |
| [CodeBotler: Deploying and Evaluating LLMs to Program Service Mobile Robots](https://doi.org/10.1109/lra.2024.3360020) | 2024 | Paper | <a href="https://github.com/ut-amrl/codebotler"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Diffusion-ES Rewards: Diffusion-ES: Gradient-free Planning with Diffusion for Autonomous Driving and Zero-Shot Instruction Following](https://arxiv.org/abs/2402.06559) | 2024 | Paper | <a href="https://github.com/bhyang/diffusion-es"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenCHiP: Generating Robot Policy Code for High-Precision and Contact-Rich Manipulation Tasks](https://arxiv.org/abs/2404.06645) | 2024 | Paper | — |
| [GRAPPA: Generalizing and Adapting Robot Policies via Online Agentic Guidance](https://arxiv.org/abs/2410.06473) | 2024 | Paper · [Project](https://agenticrobots.github.io/) | — |
| [Zero-Shot Trajectories: Language Models as Zero-Shot Trajectory Generators](https://doi.org/10.1109/lra.2024.3410155) | 2024 | Paper · [Project](https://www.robot-learning.uk/language-models-trajectory-generators) | <a href="https://github.com/kwonathan/language-models-trajectory-generators"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LRLL: Lifelong Robot Library Learning: Bootstrapping Composable and Generalizable Skills for Embodied Control with Language Models](https://doi.org/10.1109/icra57147.2024.10611448) | 2024 | Paper | — |
| [LLM-BT-Planner: LLM-as-BT-Planner: Leveraging LLMs for Behavior Tree Generation in Robot Task Planning](https://arxiv.org/html/2409.10444) | 2024 | Paper | <a href="https://github.com/ProNeverFake/kios"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Ouyang et al.: Long-horizon Locomotion and Manipulation on a Quadrupedal Robot with Large Language Models](https://arxiv.org/abs/2404.05291) | 2024 | Paper | — |
| [MALMM: Multi-Agent Large Language Models for Zero-Shot Robotics Manipulation](https://arxiv.org/abs/2411.17636) | 2024 | Paper | — |
| [OWL-TAMP: Open-World Task and Motion Planning via Vision-Language Model Generated Constraints](https://arxiv.org/abs/2411.08253) | 2024 | Paper | — |
| [RePLan: Robotic Replanning with Perception and Language Models](https://arxiv.org/abs/2401.04157) | 2024 | Paper | — |
| [ReplanVLM: Replanning Robotic Tasks with Visual Language Models](https://arxiv.org/html/2407.21762) | 2024 | Paper | — |
| [RoboCodeX: Multimodal Code Generation for Robotic Behavior Synthesis](https://proceedings.mlr.press/v235/mu24a.html) | 2024 | Paper · [Project](https://sites.google.com/view/robocodexplus) | <a href="https://github.com/RoboCodeX-source/RoboCodeX_code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboScript: Code Generation for Free-Form Manipulation Tasks across Real and Simulation](https://arxiv.org/abs/2402.14623) | 2024 | Paper | <a href="https://github.com/SgtVincent/RoboScript"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Code as Policies: Language Model Programs for Embodied Control](https://doi.org/10.1109/icra48891.2023.10160591) | 2023 | Paper | <a href="https://github.com/google-research/google-research/tree/master/code_as_policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboTool: Creative Robot Tool Use with Large Language Models](https://arxiv.org/html/2310.13065v1) | 2023 | Paper · [Project](https://creative-robotool.github.io/) | — |
| [DROC: Distilling and Retrieving Generalizable Knowledge for Robot Manipulation via Language Corrections](https://arxiv.org/abs/2311.10678) | 2023 | Paper | <a href="https://github.com/Stanford-ILIAD/droc"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Instruct2Act: Mapping Multi-modality Instructions to Robotic Actions with Large Language Model](https://arxiv.org/abs/2305.11176) | 2023 | Paper | <a href="https://github.com/OpenGVLab/Instruct2Act"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HALP: Lifelong Robot Learning with Human Assisted Language Planners](https://arxiv.org/abs/2309.14321) | 2023 | Paper | — |
| [HELPER: Open-Ended Instructable Embodied Agents with Memory-Augmented Large Language Models](https://arxiv.org/abs/2310.15127) | 2023 | Paper · [Project](https://helper-agent-llm.github.io/) | <a href="https://github.com/Gabesarch/HELPER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ProgPrompt: Generating Situated Robot Task Plans using Large Language Models](https://doi.org/10.1109/icra48891.2023.10161317) | 2023 | Paper | — |
| [Statler: State-Maintaining Language Models for Embodied Reasoning](https://arxiv.org/abs/2306.17840) | 2023 | Paper | <a href="https://github.com/ripl/statler"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://proceedings.mlr.press/v229/huang23b.html) | 2023 | Paper · [Project](https://voxposer.github.io/) | <a href="https://github.com/huangwl18/VoxPoser"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLMaps: Visual Language Maps for Robot Navigation](https://arxiv.org/abs/2210.05714) | 2022 | Paper | <a href="https://github.com/vlmaps/vlmaps"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o3-a1-code"></a>

## O3 / A1 Code

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Can Jev Nav?](https://research.dimensional.org/system-one-navigation/) | 2026 | Technical Report | <a href="https://github.com/dimensionalOS/dimos"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CMMR-VLN: Vision-and-Language Navigation via Continual Multimodal Memory Retrieval](https://arxiv.org/html/2603.07997) | 2026 | Paper | — |
| [Jev Control: Code Owns the Simulation, Jev Owns the Evaluation](https://arxiv.org/abs/2610.01834) | 2026 | Paper | — |
| [Contact Code: A Typed Program Interface for Measurable and Repairable Contact-Rich Manipulation](https://openreview.net/forum?id=78L8T5nsLM) | 2026 | Paper | — |
| [DV-VLN: Dual Verification for Reliable LLM-Based Vision-and-Language Navigation](https://arxiv.org/abs/2601.18492) | 2026 | Paper | <a href="https://github.com/PlumJun/DV-VLN"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EFLUX: Elastic Multi-Robot Formation Navigation and Adaptation with Agentic LLMs](https://arxiv.org/abs/2607.12050) | 2026 | Paper | — |
| [GAVEL: Graph World Models for Verified and Efficient Long-Horizon LLM Task Planning](https://arxiv.org/abs/2609.19315) | 2026 | Paper | — |
| [Home Robot Memory Update: How Should a Home Robot Update Its Memories When Human Routines Change?](https://corl2026-memory.github.io/papers/046.pdf) | 2026 | Paper | <a href="https://github.com/nesl/memory-for-home-robots"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Jev Arm Demo: Jev vs LLM: Robot Arm Control](https://github.com/FazalAAli/jev-robotics-demo) | 2026 | Engineering demo | <a href="https://github.com/FazalAAli/jev-robotics-demo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Askable Arm: jev-askable-arm](https://github.com/TarunTomar122/jev-askable-arm) | 2026 | Engineering demo | <a href="https://github.com/TarunTomar122/jev-askable-arm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Jev Drone: jev-drone](https://github.com/RomanSlack/jev-drone) | 2026 | Repository | <a href="https://github.com/RomanSlack/jev-drone"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Jev LIBERO: jev-libero](https://github.com/Dimweaker/jev-libero) | 2026 | Repository | <a href="https://github.com/Dimweaker/jev-libero"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Jev Robot Control: jev-robot-control](https://github.com/openroboto-ai/jev-robot-control) | 2026 | Repository | <a href="https://github.com/openroboto-ai/jev-robot-control"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MeCo: Enhancing LLM-Empowered Multi-Robot Collaboration via Similar Task Memoization](https://arxiv.org/abs/2601.20577) | 2026 | Paper | <a href="https://github.com/TomWang-NPU/MeCo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Meta-Ctrl: Guaranteed Plan Generation by Decoupling Syntactic and Semantic Constraints](https://arxiv.org/abs/2608.22149) | 2026 | Paper | — |
| [MOSS × Jev](https://github.com/metrox-eth/moss-jev) | 2026 | Repository | <a href="https://github.com/metrox-eth/moss-jev"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboJEV](https://github.com/lykycy123/RoboJEV) | 2026 | Repository | <a href="https://github.com/lykycy123/RoboJEV"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409) | 2026 | Paper | <a href="https://github.com/robotworldai/robotworld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoverLab](https://github.com/juancamiloqhz/roverlab) | 2026 | Repository | <a href="https://github.com/juancamiloqhz/roverlab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SharedKV-BT: Node-Local Typed Decisions for Behavior-Tree Agents](https://arxiv.org/abs/2610.07327) | 2026 | Paper | — |
| [STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models](https://arxiv.org/html/2607.18580) | 2026 | Paper | — |
| [Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920) | 2026 | Paper · [Project](https://by-crux.github.io/thinking-faster/) | <a href="https://github.com/By-Crux/thinking-faster"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Verifier-Mediated Coordination: Verifier-Mediated Multi-LLM Coordination for Multi-Robot Path Planning](https://arxiv.org/abs/2610.12761) | 2026 | Paper | — |
| [MEMENTO-Personal: Embodied Agents Meet Personalization: Investigating Challenges and Solutions Through the Lens of Memory Utilization](https://arxiv.org/abs/2505.16348) | 2025 | Paper · [Project](https://connoriginal.github.io/MEMENTO) | <a href="https://github.com/Connoriginal/MEMENTO"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PIP-LLM: Integrating PDDL-Integer Programming with LLMs for Coordinating Multi-Robot Teams Using Natural Language](https://arxiv.org/abs/2510.22784) | 2025 | Paper | — |
| [SELP: Generating Safe and Efficient Task Plans for Robot Agents with Large Language Models](https://doi.org/10.1109/icra55743.2025.11128420) | 2025 | Paper | <a href="https://github.com/lt-asset/selp"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AgentsCoDriver: Large Language Model Empowered Collaborative Driving with Lifelong Learning](https://arxiv.org/abs/2404.06345) | 2024 | Paper | — |
| [AutoTAMP: Autoregressive Task and Motion Planning with LLMs as Translators and Checkers](https://doi.org/10.1109/icra57147.2024.10611163) | 2024 | Paper | <a href="https://github.com/yongchao98/AutoTAMP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Driving Style Alignment: Driving Style Alignment for LLM-powered Driver Agent](https://arxiv.org/abs/2403.11368) | 2024 | Paper | <a href="https://github.com/AIR-DISCOVER/Multi-alignment-Driving-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EMOS: Embodiment-aware Heterogeneous Multi-robot Operating System with LLM Agents](https://arxiv.org/abs/2410.22662) | 2024 | Paper | <a href="https://github.com/SgtVincent/EMOS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [KARMA: Augmenting Embodied AI Agents with Long-and-short Term Memory Systems](https://arxiv.org/abs/2409.14908) | 2024 | Paper | — |
| [KoMA: Knowledge-driven Multi-agent Framework for Autonomous Driving with Large Language Models](https://arxiv.org/abs/2407.14239) | 2024 | Paper | <a href="https://github.com/jkmhhh/KoMA_Code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MoMa-LLM: Language-Grounded Dynamic Scene Graphs for Interactive Object Search With Mobile Manipulation](https://doi.org/10.1109/lra.2024.3441495) | 2024 | Paper | <a href="https://github.com/robot-learning-freiburg/MoMa-LLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LABOR Agent: Large Language Models for Orchestrating Bimanual Robots](https://doi.org/10.1109/humanoids58906.2024.10769891) | 2024 | Paper | <a href="https://github.com/Kchu/LABOR-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLaMAR: Long-Horizon Planning for Multi-Agent Robots in Partially Observable Environments](https://arxiv.org/abs/2407.10031) | 2024 | Paper | <a href="https://github.com/nsidn98/LLaMAR"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM-Personalize: Aligning LLM Planners with Human Preferences via Reinforced Self-Training for Housekeeping Robots](https://arxiv.org/abs/2404.14285) | 2024 | Paper | <a href="https://github.com/gdg94/codellmpersonalize"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM3: LLM³: Large Language Model-based Task and Motion Planning with Motion Failure Reasoning](https://doi.org/10.1109/iros58592.2024.10801328) | 2024 | Paper | <a href="https://github.com/AssassinWS/LLM-TAMP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation](https://arxiv.org/abs/2401.07314) | 2024 | Paper | <a href="https://github.com/chen-judge/MapGPT"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MC-GPT: Empowering Vision-and-Language Navigation with Memory Map and Reasoning Chains](https://arxiv.org/html/2405.10620) | 2024 | Paper | — |
| [PARTNR: A Benchmark for Planning and Reasoning in Embodied Multi-agent Tasks](https://arxiv.org/abs/2411.00081) | 2024 | Paper | <a href="https://github.com/facebookresearch/partnr-planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoCo: Dialectic Multi-Robot Collaboration with Large Language Models](https://doi.org/10.1109/icra57147.2024.10610855) | 2024 | Paper | <a href="https://github.com/MandiZhao/robot-collab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HMAS: Scalable Multi-Robot Collaboration with Large Language Models: Centralized or Decentralized Systems?](https://doi.org/10.1109/icra57147.2024.10610676) | 2024 | Paper | <a href="https://github.com/yongchao98/multi-agent-framework"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TINA: Think, Interaction, and Action Framework for Zero-Shot Vision Language Navigation](https://arxiv.org/html/2403.08833) | 2024 | Paper | — |
| [CoELA: Building Cooperative Embodied Agents Modularly with Large Language Models](https://arxiv.org/abs/2307.02485) | 2023 | Paper | <a href="https://github.com/UMass-Embodied-AGI/CoELA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DiLu: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models](https://arxiv.org/abs/2309.16292) | 2023 | Paper | <a href="https://github.com/PJLab-ADG/DiLu"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Drive Like a Human: Rethinking Autonomous Driving with Large Language Models](https://arxiv.org/abs/2307.07162) | 2023 | Paper | <a href="https://github.com/PJLab-ADG/DriveLikeAHuman"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Safety-Aware Driving: Empowering Autonomous Driving with Large Language Models: A Safety Perspective](https://arxiv.org/abs/2312.00812) | 2023 | Paper | — |
| [Language to Rewards: Language to Rewards for Robotic Skill Synthesis](https://proceedings.mlr.press/v229/yu23a.html) | 2023 | Paper | <a href="https://github.com/google-deepmind/language_to_reward_2023"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LanguageMPC: Large Language Models as Decision Makers for Autonomous Driving](https://arxiv.org/abs/2310.03026) | 2023 | Paper | — |
| [LLM-State: Open World State Representation for Long-horizon Task Planning with Large Language Model](https://arxiv.org/abs/2311.17406) | 2023 | Paper | — |
| [NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models](https://arxiv.org/abs/2305.16986) | 2023 | Paper | <a href="https://github.com/GengzeZhou/NavGPT"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Prompt2Walk: Prompt a Robot to Walk with Large Language Models](https://arxiv.org/abs/2309.09969) | 2023 | Paper | — |
| [REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction](https://proceedings.mlr.press/v229/liu23g.html) | 2023 | Paper | <a href="https://github.com/real-stanford/reflect"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [KnowNo: Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://proceedings.mlr.press/v229/ren23a.html) | 2023 | Paper | <a href="https://github.com/google-research/google-research/tree/master/language_model_uncertainty"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Scaling Up: Scaling Up and Distilling Down: Language-Guided Robot Skill Acquisition](https://proceedings.mlr.press/v229/ha23a.html) | 2023 | Paper | <a href="https://github.com/real-stanford/scalingup"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedJev](https://github.com/FBddcz/embodied-jev) | — | Repository | <a href="https://github.com/FBddcz/embodied-jev"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o3-a1-model"></a>

## O3 / A1 Model

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [APPL: Agent Priors-guided Policy Learning](https://arxiv.org/abs/2609.35690) | 2026 | Paper | — |
| [Jevduck](https://github.com/amazedsaint/jevduck) | 2026 | Repository | <a href="https://github.com/amazedsaint/jevduck"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Kitchen-R: Mind and Motion Aligned: A Joint Evaluation IsaacSim Benchmark for Task Planning and Low-Level Policies in Mobile Manipulation](https://arxiv.org/abs/2508.15663) | 2025 | Paper | — |
| [PARTNR: A Benchmark for Planning and Reasoning in Embodied Multi-agent Tasks](https://arxiv.org/abs/2411.00081) | 2024 | Paper | <a href="https://github.com/facebookresearch/partnr-planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SayNav: Grounding Large Language Models for Dynamic Planning to Navigation in New Environments](https://arxiv.org/abs/2309.04077) | 2023 | Paper | <a href="https://github.com/arajv/SayNav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o3-a2"></a>

## O3 / A2

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AeroWeaver: An Embodied-Agent Harness for Weaving Aerial Skills into Distributed, Adaptive Swarm Execution](https://arxiv.org/abs/2609.18520v1) | 2026 | Paper | <a href="https://github.com/Admire-ljb/AeroWeaver"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ALRM: Agentic LLM for Robotic Manipulation](https://arxiv.org/abs/2601.19510) | 2026 | Paper | — |
| [DynaHarness: A Dynamic Physical Harness for Self-Evolving Robot Agents](https://arxiv.org/abs/2609.40306) | 2026 | Paper | — |
| [EmbodiedExploreGym: Completing Embodied Tasks through Exploration, Interaction, and Memory](https://arxiv.org/abs/2611.36464) | 2026 | Paper | <a href="https://github.com/NJU-LINK/EmbodiedExploreGym"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EMem: EmbodiedMemory-Bench: Benchmarking Embodied Memory for Long-Horizon Embodied Tasks](https://arxiv.org/abs/2609.28236) | 2026 | Paper · [Project](https://zju-omniai.github.io/EmbodiedMemoryBench/) | <a href="https://github.com/ZJU-OmniAI/Embodied-Omni/tree/main/embodied_memory"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [Language to Action: From Language to Action: Can LLM-Based Agents Be Used for Embodied Robot Cognition?](https://arxiv.org/html/2603.03148v1) | 2026 | Paper | <a href="https://github.com/ShinasShaji/llm-robot-cognition"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EPoG: Integrated Exploration and Sequential Manipulation on Scene Graph with LLM-based Situated Replanning](https://arxiv.org/abs/2602.04419) | 2026 | Paper | <a href="https://github.com/buaa-colalab/EPoG"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Jev Arm Demo: Jev vs LLM: Robot Arm Control](https://github.com/FazalAAli/jev-robotics-demo) | 2026 | Engineering demo | <a href="https://github.com/FazalAAli/jev-robotics-demo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [KinDER LM planners: KinDER: A Physical Reasoning Benchmark for Robot Learning and Planning](https://arxiv.org/abs/2604.25788) | 2026 | Paper | <a href="https://github.com/Princeton-Robot-Planning-and-Learning/kindergarden"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation](https://arxiv.org/html/2606.27871v1) | 2026 | Paper | — |
| [RAI Warehouse Demo: Multi-Agent Robotic Control with Onboard Vision-Language Models](https://arxiv.org/abs/2607.07403) | 2026 | Paper | <a href="https://github.com/RobotecAI/agentic-mobile-manipulator"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OntoPlan: An Ontology-Grounded Scene Representation and Agentic Framework for Scalable Robot Task Planning](https://arxiv.org/abs/2610.07649) | 2026 | Paper | <a href="https://github.com/namhyeongwoo/OntoPlan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Physical Agentic AI: An Architecture for Orchestrating a Robot Crew with LLMs](https://arxiv.org/abs/2608.22657v1) | 2026 | Paper | <a href="https://github.com/Liuuuxy/physical-agentic-ai"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OpenArm Handoffs: Representation Handoffs for OpenArm-Based Laboratory Mobile Manipulation](https://openreview.net/forum?id=aecUusZZ4H) | 2026 | Paper | <a href="https://github.com/yshenfab/xEI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboUse: Robo Use: agent as a policy for embodied agents](https://robouse.ai/) | 2026 | Software | <a href="https://github.com/benchflow-ai/robouse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboHarness (Huang): RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](https://arxiv.org/abs/2607.18060) | 2026 | Paper | — |
| [RoboTalk: Learning Multi-Robot Communication and Coordination from Multimodal Demonstrations](https://arxiv.org/html/2609.23997v1) | 2026 | Paper | — |
| [Scale-Plan: Scalable Language-Enabled Task Planning for Heterogeneous Multi-Robot Teams](https://arxiv.org/abs/2603.08814) | 2026 | Paper | <a href="https://github.com/honda-research-institute/Scale_Plan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SIMPACT: Simulation-Enabled Action Planning using Vision-Language Models](https://arxiv.org/abs/2512.05955) | 2026 | Paper · [Project](https://simpact-bot.github.io/) | <a href="https://github.com/ShaoxiongYao/simpact"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation](https://arxiv.org/abs/2609.36171) | 2026 | Paper | <a href="https://github.com/Ada4321/SkillWeaver-openpi"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World](https://arxiv.org/abs/2611.39251) | 2026 | Paper | — |
| [AGOS-Agent: Towards Embodied Air-Ground Cooperative Object Search: Benchmark, Dataset and Agentic Method](https://arxiv.org/abs/2609.08402) | 2026 | Paper | — |
| [BrainBody-LLM: Grounding Large Language Models for Robot Task Planning Using Closed‐Loop State Feedback](https://doi.org/10.1002/adrr.202500072) | 2025 | Paper | — |
| [IS-Bench: Evaluating Interactive Safety of VLM-Driven Embodied Agents in Daily Household Tasks](https://arxiv.org/abs/2506.16402) | 2025 | Paper | <a href="https://github.com/AI45Lab/IS-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CLiMRS: Leveraging Adaptive Group Negotiation for Heterogeneous Multi-Robot Collaboration with Large Language Models](https://arxiv.org/abs/2602.06967) | 2025 | Paper | [Code pending release](https://github.com/song-siqi/CLiMRS) |
| [RobotSmith: Generative Robotic Tool Design for Acquisition of Complex Manipulation Skills](https://arxiv.org/abs/2506.14763) | 2025 | Paper | <a href="https://github.com/UMass-Embodied-AGI/RobotSmith"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReAd: Towards Efficient LLM Grounding for Embodied Multi-Agent Collaboration](https://aclanthology.org/2025.findings-acl.84/) | 2025 | Paper · [Project](https://embodied-read.github.io/) | — |
| [EAI: Embodied Agent Interface: Benchmarking LLMs for Embodied Decision Making](https://arxiv.org/abs/2410.07166) | 2024 | Paper · [Project](https://embodied-agent-interface.github.io/) | <a href="https://github.com/embodied-agent-interface/embodied-agent-interface"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LaMMA-P: Generalizable Multi-Agent Long-Horizon Task Allocation and Planning with LM-Driven PDDL Planner](https://arxiv.org/abs/2409.20560) | 2024 | Paper · [Project](https://lamma-p.github.io/) | <a href="https://github.com/tasl-lab/LaMMA-P"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LoTa-Bench: Benchmarking Language-oriented Task Planners for Embodied Agents](https://arxiv.org/abs/2402.08178) | 2024 | Paper | <a href="https://github.com/lbaa2022/LLMTaskPlanning"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Safety Chip: Plug in the Safety Chip: Enforcing Constraints for LLM-driven Robot Agents](https://arxiv.org/html/2309.09919v1) | 2023 | Paper | — |
| [OmniSim](https://github.com/omnilink-tech/omnisim) | — | Software repository | <a href="https://github.com/omnilink-tech/omnisim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Strands Robots](https://github.com/strands-labs/robots) | — | Software repository | <a href="https://github.com/strands-labs/robots"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="o3-a3"></a>

## O3 / A3

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics](https://arxiv.org/abs/2610.28589) | 2026 | Paper | <a href="https://github.com/xinxinliu-ai/AgenticRoboRL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ALRM: Agentic LLM for Robotic Manipulation](https://arxiv.org/abs/2601.19510) | 2026 | Paper | — |
| [Embodied Agent Arena: Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena](https://arxiv.org/abs/2610.00854v3) | 2026 | Paper · [Project](https://embodied-agent-arena.github.io/embodied-agent-arena/) | <a href="https://github.com/embodied-agent-arena/embodied-agent-arena"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://proceedings.mlr.press/v306/fu26u.html) | 2026 | Paper | <a href="https://github.com/capgym/cap-x"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Coding Agents for TAMP: Coding Agents for Generalized Task and Motion Planning Problems](https://arxiv.org/abs/2609.30233v1) | 2026 | Paper · [Project](https://agenticgentamp.github.io) | <a href="https://github.com/tomsilver/robocode"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Contact Code: A Typed Program Interface for Measurable and Repairable Contact-Rich Manipulation](https://openreview.net/forum?id=78L8T5nsLM) | 2026 | Paper | — |
| [FAEA: Demonstration-Free Robotic Control via LLM Agents](https://arxiv.org/abs/2601.20334v1) | 2026 | Paper | <a href="https://github.com/robiemusketeer/faea-sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied First Exam](https://arxiv.org/abs/2611.12177) | 2026 | Paper · [Project](https://www.embodied-first-exam.ai/blogs/failure-analysis/) | <a href="https://github.com/mll-lab-nu/embodied-first-exam"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning](https://arxiv.org/abs/2610.27039) | 2026 | Paper · [Project](https://winniechen2002.github.io/Agent-bench-website/) | — |
| [ETM: Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement](https://arxiv.org/abs/2610.12369) | 2026 | Paper · [Project](https://ropedia.github.io/ropedia-a0/) | — |
| [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) | 2026 | Paper | <a href="https://github.com/EmbodiedSWE/EmbodiedSWE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Heuristic Grasping: From False Positives to Failure Topologies: Heuristic Learning for Auditable Dexterous Grasping Development](https://doi.org/10.5281/zenodo.20922238) | 2026 | Paper | — |
| [GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks](https://arxiv.org/abs/2607.05369) | 2026 | Paper | <a href="https://github.com/graph-robots/graph-as-policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [PhysicalHarm: Safety Testing of Foundation Models for Robotics](https://arxiv.org/abs/2612.10080) | 2026 | Paper · [Project](https://physicalharm.pages.dev/) | — |
| [RATs: Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | 2026 | Paper | <a href="https://github.com/Playful-RATs/rats"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RPG: Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.02204) | 2026 | Paper | — |
| [RoboUse: Robo Use: agent as a policy for embodied agents](https://robouse.ai/) | 2026 | Software | <a href="https://github.com/benchflow-ai/robouse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks](https://arxiv.org/abs/2610.18835) | 2026 | Paper | <a href="https://github.com/robosimstudio/robosimstudio"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkills: A minimal set of agent workflows and tools for robotics](https://github.com/openrobokit/roboskills) | 2026 | Repository · [Project](https://openrobokit.com/roboskills/) | <a href="https://github.com/openrobokit/roboskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Scale-Plan: Scalable Language-Enabled Task Planning for Heterogeneous Multi-Robot Teams](https://arxiv.org/abs/2603.08814) | 2026 | Paper | <a href="https://github.com/honda-research-institute/Scale_Plan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning](https://arxiv.org/abs/2611.41502) | 2026 | Paper · [Project](https://simscale-agentic.github.io/) · [Simulation infrastructure](https://github.com/ARISE-Initiative/simscale) | — |
| [SkillClaw: Collectively Self-Improving Robot Agents](https://github.com/lilyzhng/SkillClaw) | 2026 | Repository | <a href="https://github.com/lilyzhng/SkillClaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920) | 2026 | Paper · [Project](https://by-crux.github.io/thinking-faster/) | <a href="https://github.com/By-Crux/thinking-faster"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation](https://arxiv.org/abs/2608.16978) | 2026 | Paper | — |
| [OpenCaP: What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment](https://arxiv.org/abs/2612.02930) | 2026 | Paper · [Project](https://forall-labs.github.io/OpenCaP/) | <a href="https://github.com/forall-labs/OpenCaP"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://proceedings.mlr.press/v270/huang25g.html) | 2025 | Paper · [Project](https://rekep-robot.github.io/) | <a href="https://github.com/huangwl18/ReKep"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) | 2025 | Paper | <a href="https://github.com/RoboTwin-Platform/RoboTwin/tree/gpt"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PRoC3S: Trust the PRoC3S: Solving Long-Horizon Robotics Problems with LLMs and Constraint Satisfaction](https://proceedings.mlr.press/v270/curtis25a.html) | 2025 | Paper | — |
| [CaStL: Constraints as Specifications through LLM Translation for Long-Horizon Task and Motion Planning](https://arxiv.org/abs/2410.22225) | 2024 | Paper | — |
| [ChatGPT for Robotics: Design Principles and Model Abilities](https://doi.org/10.1109/ACCESS.2024.3387941) | 2024 | Paper | — |
| [LaMMA-P: Generalizable Multi-Agent Long-Horizon Task Allocation and Planning with LM-Driven PDDL Planner](https://arxiv.org/abs/2409.20560) | 2024 | Paper · [Project](https://lamma-p.github.io/) | <a href="https://github.com/tasl-lab/LaMMA-P"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LMPC: Learning to Learn Faster from Human Feedback with Language Model Predictive Control](https://arxiv.org/abs/2402.11450) | 2024 | Paper | — |
| [LRLL: Lifelong Robot Library Learning: Bootstrapping Composable and Generalizable Skills for Embodied Control with Language Models](https://doi.org/10.1109/icra57147.2024.10611448) | 2024 | Paper | — |
| [MALMM: Multi-Agent Large Language Models for Zero-Shot Robotics Manipulation](https://arxiv.org/abs/2411.17636) | 2024 | Paper | — |
| [RoboScript: Code Generation for Free-Form Manipulation Tasks across Real and Simulation](https://arxiv.org/abs/2402.14623) | 2024 | Paper | <a href="https://github.com/SgtVincent/RoboScript"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SMART-LLM: Smart Multi-Agent Robot Task Planning using Large Language Models](https://doi.org/10.1109/iros58592.2024.10802322) | 2024 | Paper | <a href="https://github.com/SMARTlab-IU/SMART-LLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Code as Policies: Language Model Programs for Embodied Control](https://doi.org/10.1109/icra48891.2023.10160591) | 2023 | Paper | <a href="https://github.com/google-research/google-research/tree/master/code_as_policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Demo2Code: From Summarizing Demonstrations to Synthesizing Code via Extended Chain-of-Thought](https://arxiv.org/abs/2305.16744) | 2023 | Paper · [Project](https://portal-cornell.github.io/demo2code/) | <a href="https://github.com/portal-cornell/demo2code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LaMPilot: An Open Benchmark Dataset for Autonomous Driving with Language Model Programs](https://arxiv.org/abs/2312.04372) | 2023 | Paper | <a href="https://github.com/PurdueDigitalTwin/LaMPilot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ProgPrompt: Generating Situated Robot Task Plans using Large Language Models](https://doi.org/10.1109/icra48891.2023.10161317) | 2023 | Paper | — |
| [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://proceedings.mlr.press/v229/huang23b.html) | 2023 | Paper · [Project](https://voxposer.github.io/) | <a href="https://github.com/huangwl18/VoxPoser"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="policy-role"></a>

## Policy


Entries with a documented execution category carry an A1, A2 or A3 label.

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [PAW-GEN-10-Agentic: Chapter 3: An agentic robotics fable \[A3\]](https://pokeandwiggle.com/blog/agentic-robotics) | 2026 | Technical report · [Project](https://pokeandwiggle.com/) · [Leaderboard](https://pokeandwiggle.com/leaderboard) | — |
| [FRoM-W1: Towards General Humanoid Whole-Body Control with Language Instructions \[A1\]](https://arxiv.org/abs/2601.12799) | 2026 | Paper · [Project](https://openmoss.ai/FRoM-W1/) | <a href="https://github.com/OpenMOSS/FRoM-W1"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Black AI Physical RSI: Physical RSI: Self-Improving Robot Control Programs via Tree Search \[A3\]](https://www.blackai.co.jp/blog/physical-rsi-agent-as-a-policy) | 2026 | Technical report · [Cross-robot and cross-task transfer](https://www.blackai.co.jp/blog/physical-rsi-new-robot-new-tasks) | — |
| [COLADA: Continual Robot Skill and Task Learning via Dialogue](https://arxiv.org/abs/2409.03166) | 2024 | Paper | — |
| [Plan-Seq-Learn: Language Model Guided RL for Solving Long Horizon Robotics Tasks \[A1\]](https://arxiv.org/abs/2405.01534) | 2024 | Paper | <a href="https://github.com/mihdalal/planseqlearn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CLAIRify: Large language models for chemistry robotics](https://doi.org/10.1007/s10514-023-10136-2) | 2023 | Paper | — |
| [LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action \[A1\]](https://proceedings.mlr.press/v205/shah23b.html) | 2023 | Paper | <a href="https://github.com/blazejosinski/lm_nav"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LM Zero-Shot Planner: Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents](https://arxiv.org/abs/2201.07207) | 2022 | Paper · [Project](https://huangwl18.github.io/language-planner) | <a href="https://github.com/huangwl18/language-planner"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

## Supporting references

- [Apex-35B](https://apexin.com/apex-35b/) — The Apex-35B report illustrates robot programming and reconstruction of simulation environments in two application demos.
- [BEHAVIOR-Spatial](https://arxiv.org/abs/2610.34051) · [Code](https://github.com/arielchen07/BEHAVIOR-Spatial-benchmark) — The benchmark studies spatial understanding and instruction following. Its Code as Policies baseline tests robot programs on held-out configurations. The repository contains the benchmark evaluation.
- [CollaBot](https://arxiv.org/abs/2508.03526) · [Code](https://github.com/song-kun/CollaBot) — A vision-language model selects a set of grasp points for cooperating robots from numbered candidates. A fixed two-stage planner computes the motions.
- [cuArms](https://arxiv.org/abs/2610.36250) — Supplementary Appendices D and E demonstrate coding agents generating multi-arm programs with the motion planner.
- [CurrentDojo](https://current-robotics.com/blog/currentdojo) — A real-robot benchmark of frontier models across 18 tasks on four embodiments: a Unitree G1, a Wuji hand, mobile bimanual YAM and fixed-base bimanual YAM. Models choose actions from camera observations and receive execution feedback under a shared harness. The public report does not establish the model-facing action interface at sufficient granularity to assign a specific taxonomy cell. Milestone progress and full-task success are separate metrics.
- [DreamCan](https://arxiv.org/abs/2610.24981) · [Code](https://github.com/HeegerGao/DreamCan) — In the language-guided experiment (§V-D), a VLM writes the task-progress function used by the visual planner.
- [DynaMem](https://arxiv.org/abs/2411.04999) · [Code](https://github.com/hello-robot/stretch_ai) — The paper evaluates continuous geometric memory updates and open-vocabulary queries on a physical Stretch. The optional Stretch AI language-selected skill mode is tracked separately from the paper’s reported experiments; the planner’s observation category is unassigned. No automatic Evolver tag for geometric map maintenance.
- [Embodied XAI](https://openreview.net/forum?id=9HKnVoy6O0) — Qwen directs a PPO executor in the configuration used to study visual attribution.
- [FluxVLA](https://arxiv.org/abs/2609.17210) · [Code](https://github.com/FluxVLA/FluxVLA) — The GPT-controlled robot adapter is one configuration of the broader platform.
- [Jev Pick-and-Place Study](https://github.com/tryaksh/jev-pick-and-place-study) · [Code](https://github.com/tryaksh/jev-pick-and-place-study) — Across 20 simulated episodes including mid-task target changes, Jev and a reactive rule controller selected identical action sequences given the same state and explicit task rules.
- [JoyAI-VL](https://robodojo-benchmark.com/leaderboard/rollouts/JoyAI-VL?bench=sim) — The benchmark review documents tools that prescribe task-specific action order and arm assignments.
- [MoMa-SG](https://arxiv.org/abs/2602.16356) · [Code](https://github.com/robot-learning-freiburg/MoMa-SG) — MoMa-SG builds articulated 3D scene graphs. Experiments on a quadruped and a mobile manipulator demonstrate how a planner can use the graph.
- [OmniH2O](https://proceedings.mlr.press/v270/he25b.html) · [Code](https://github.com/LeCAR-Lab/human2humanoid) — In the head-camera demonstration GPT-4o selects motion primitives for a learned humanoid controller.
- [RoboSpatial](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) · [Code](https://github.com/NVlabs/RoboSpatial) — The placement experiment illustrates downstream use of the spatially trained model.
- [RoboVista](https://arxiv.org/abs/2607.04610) · [Code](https://github.com/ehehee/robovista) — RoboVista evaluates visual question answering for robotics. Its bimanual alignment experiment tests how benchmark performance relates to physical execution. The released code covers the question-answering evaluation.
- [RT-Trajectory](https://arxiv.org/abs/2311.01977) — In the CaP experiment the prompt includes text descriptions of objects detected by a VLM. The LLM writes executable code that computes 3D poses for the trajectory sketch.
- [System1-Agents](https://github.com/ThinkFlowLab/system1-agents) · [Code](https://github.com/ThinkFlowLab/system1-agents) — In the ALFWorld text configuration, Jev selects an admissible command from a textual observation. AI2-THOR visualizes the recorded commands during replay.
- [UniSim](https://arxiv.org/abs/2310.06114) — UniSim learns an action-conditioned video simulator. Training a high-level robot policy and transferring it to hardware is one downstream application.
- [UPS](https://arxiv.org/abs/2602.22474) · [Code](https://github.com/CMU-IntentLab/uncertainty_aware_policy_steering) — FOREWARN directly selects among candidate behaviors as a comparison. In UPS, calibrated scores trigger clarification and the VLM formulates the question and updates the instruction.
- [VLABench](https://arxiv.org/abs/2412.18194) · [Code](https://github.com/OpenMOSS/VLABench) — A benchmark for language-conditioned manipulation, including evaluations of VoxPoser, CoPA, and VLM-generated skill sequences. It provides tasks, datasets, and interactive and non-interactive evaluation protocols.
- [YAY Robot](https://arxiv.org/abs/2403.12910) · [Code](https://github.com/yay-robot/yay_robot) — The GPT-4V high-level planner is an experimental comparison with the learned instructor.

[Back to overview](../README.md)
