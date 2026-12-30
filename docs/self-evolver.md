# Agent as Self-Evolver

[Home](../README.md) · [Policy](policy.md) · [Infrastructure](infrastructure.md)

Agents use feedback to make changes retained for later tasks or development.

Related context: SceneEvolve studies reconstruction-harness evolution in a non-robotics setting; it has no robot-task evaluation. It is listed under Execution Workflows as a methodological example.

| Family | Retained update targets |
| --- | --- |
| Iterative Artifact Refinement | Programs and skills; knowledge and memory; rewards; environments and datasets; robot morphology |
| Component Optimization | Learned models; code inside reusable tools |
| Harness Improves Harness | Representation; state management; tool interfaces; execution workflows |
| Successor AI R&D | Updated researchers and subsequent research decisions |

An improvement to a tool's internal algorithm differs from a change to its calling interface. Retaining a lesson differs from changing how lessons are stored and retrieved. Membership concerns the documented update target, not every configuration of a project.


## Browse

- [Self-Evolver / Programs and Skills](#self-evolver-programs-and-skills)
- [Self-Evolver / Knowledge and Memory](#self-evolver-knowledge-and-memory)
- [Self-Evolver / Rewards](#self-evolver-rewards)
- [Self-Evolver / Environments and Datasets](#self-evolver-environments-and-datasets)
- [Self-Evolver / Robot morphology](#self-evolver-robot-morphology)
- [Self-Evolver / Model](#self-evolver-model)
- [Self-Evolver / Code](#self-evolver-code)
- [Self-Evolver / Representation](#self-evolver-representation)
- [Self-Evolver / State Management](#self-evolver-state-management)
- [Self-Evolver / Tool Interface](#self-evolver-tool-interface)
- [Self-Evolver / Execution Workflows](#self-evolver-execution-workflows)
- [Self-Evolver / Successor AI R&D](#self-evolver-successor-ai-r-d)

<a id="self-evolver-programs-and-skills"></a>

## Self-Evolver / Programs and Skills

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Controlled Study: A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics](https://arxiv.org/abs/2611.09030) | 2026 | Paper | — |
| [ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872) | 2026 | Paper · [Project](https://acerobotics2025.github.io/ACE-CaP/) | — |
| [AOE: Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation](https://arxiv.org/abs/2612.28265) | 2026 | Paper · [Project](https://tsingqingyun.github.io/AOE-Act-Observe-Evolve/) | — |
| [AOR: Act-Observe-Rewrite: Multimodal Coding Agents as In-Context Policy Learners for Robot Manipulation](https://arxiv.org/abs/2603.04466) | 2026 | Paper | — |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [AGenCode: Agents Synthesize Generalizable Low-Level Code Policies for Dexterous Manipulation and Humanoid Control](https://arxiv.org/abs/2612.20951) | 2026 | Paper | — |
| [AgenDexGrasp: Universal Cross-Embodiment Dexterous Grasping with Agent-Learned Skills](https://arxiv.org/abs/2612.37328) | 2026 | Paper · [Project](https://nus-lins-lab.github.io/AgenDexGraspWeb/) | — |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [ASENA: Self-evolving Agents for Embodied Navigation](https://arxiv.org/abs/2609.39207) | 2026 | Paper | — |
| [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | Paper | <a href="https://github.com/NVlabs/ASPIRE/tree/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BiGym 2.0: Benchmarking Learned and Agent-Developed Policies for Humanoid Household Manipulation](https://arxiv.org/abs/2610.07594) | 2026 | Paper · [BiGym 2.0 Teleop](https://github.com/swirl-uk/BiGym2#drive-a-humanoid-with-a-computer-use-agent) | <a href="https://github.com/swirl-uk/BiGym2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | 2026 | Paper | — |
| [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://proceedings.mlr.press/v306/fu26u.html) | 2026 | Paper | <a href="https://github.com/capgym/cap-x"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CarryOn: A Dual-Loop Harness for Personalized and Reliable Robot Assistance](https://arxiv.org/abs/2610.21453) | 2026 | Paper · [Project](https://vincent2311.github.io/Projects/CarryOn/) | <a href="https://github.com/JIA-Lab-research/CarryOn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PAW-GEN-10-Agentic: Chapter 3: An agentic robotics fable](https://pokeandwiggle.com/blog/agentic-robotics) | 2026 | Technical report · [Project](https://pokeandwiggle.com/) · [Leaderboard](https://pokeandwiggle.com/leaderboard) | — |
| [Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models](https://arxiv.org/abs/2611.40749) | 2026 | Paper · [Project](https://aigeeksgroup.github.io/Code2RSI/) | <a href="https://github.com/AIGeeksGroup/Code2RSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Coding Agents for TAMP: Coding Agents for Generalized Task and Motion Planning Problems](https://arxiv.org/abs/2609.30233v1) | 2026 | Paper · [Project](https://agenticgentamp.github.io) | <a href="https://github.com/tomsilver/robocode"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Skill-RSI: Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds](https://arxiv.org/abs/2610.25114) | 2026 | Paper | <a href="https://github.com/Orillusion/embodied-skill-rsi"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Contact Code: A Typed Program Interface for Measurable and Repairable Contact-Rich Manipulation](https://openreview.net/forum?id=78L8T5nsLM) | 2026 | Paper | — |
| [DaP: Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378) | 2026 | Paper · [Project](https://jingliangli.com/DaP/) | — |
| [Demo2Skill: Equipping Robot-Use Agents with Dexterous Skills through Demonstration and Simulation](https://orangerangeangenge.github.io/Demo2Skill/) | 2026 | Project · [Project](https://orangerangeangenge.github.io/Demo2Skill/) | — |
| [DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills](https://arxiv.org/abs/2612.19550) | 2026 | Paper | — |
| [Geometric Abstraction: Do Agentic Policies Need to Look at Every Step? Geometric Abstraction for Reasoning and Action](https://openreview.net/forum?id=CQFstcjx1Z) | 2026 | Paper | <a href="https://github.com/Spectraorder/geometric-abstraction"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SIMON: Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](https://arxiv.org/abs/2612.35514) | 2026 | Paper · [Project](https://simon-agentic-humanoid.github.io/) | — |
| [ELEVATE: Agentic Controller Acquisition from Task Failure for Quadrupedal Manipulation](https://arxiv.org/abs/2610.38388) | 2026 | Paper | — |
| [Embodied Olympics: Benchmarking Agentic Robots in Real-Time Competition](https://embodied-olympics.embodied-first-exam.ai/paper/) | 2026 | Paper · [Project](https://embodied-olympics.embodied-first-exam.ai/) | <a href="https://github.com/mll-lab-nu/embodied-olympics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ETM: Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement](https://arxiv.org/abs/2610.12369) | 2026 | Paper · [Project](https://ropedia.github.io/ropedia-a0/) | — |
| [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | 2026 | Paper | — |
| [EmbodiedRSI: Active Continual Robot Learning Through Hypothesis-Guided Co-Evolution](https://arxiv.org/abs/2610.10498) | 2026 | Paper | — |
| [EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation](https://arxiv.org/abs/2610.07969) | 2026 | Paper | — |
| [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) | 2026 | Paper | <a href="https://github.com/EmbodiedSWE/EmbodiedSWE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Encore: Few-Shot Agentic Discovery of Manipulation Strategies](https://arxiv.org/abs/2609.37359v1) | 2026 | Paper · [Project](https://yifank.github.io/encore/) | <a href="https://github.com/YIFANK/encore"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EnRealWorld: 4D World Creation as Agentic Engineering](https://arxiv.org/abs/2611.36327) | 2026 | Paper · [Project](https://zihanguo1024.github.io/EnRealWorld/) | <a href="https://github.com/ZihanGuo1024/EnRealWorld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkill: Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents](https://arxiv.org/abs/2609.37810) | 2026 | Paper | <a href="https://github.com/SII-dannyXSC/RoboSkill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FF OmniMind: FF EAI Robotics (FFR) Publishes Technical Paper on Its Competition-Winning OmniMind Brain, Advances Five-Layer Platform to Build the No. 1 Brain for Physical AI Education](https://investors.ff.com/news-releases/news-release-details/ff-eai-robotics-ffr-publishes-technical-paper-its-competition-winning-omnimind-brain-advances-five-layer-platform/) | 2026 | Technical disclosure | — |
| [Flip Anything: Flip Anything with Agentic Robotics Self-Learning](https://arxiv.org/abs/2611.11941) | 2026 | Paper · [Project](https://berkeleyautomation.github.io/flipanything/) | — |
| [Heuristic Grasping: From False Positives to Failure Topologies: Heuristic Learning for Auditable Dexterous Grasping Development](https://doi.org/10.5281/zenodo.20922238) | 2026 | Paper | — |
| [OpenSauce: From My Robot to Yours: Turning Local Experience into Transferable Robot Skills](https://arxiv.org/abs/2612.17072) | 2026 | Paper · [Project](https://robot-opensauce.github.io/) · [Skill Hub](https://robot-opensauce.com/) | — |
| [GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks](https://arxiv.org/abs/2607.05369) | 2026 | Paper | <a href="https://github.com/graph-robots/graph-as-policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [Local Coding Agent: Generalizing Manipulation Skills with a Local Coding Agent](https://arxiv.org/abs/2609.26499v1) | 2026 | Paper · [Project](https://rtalwar2.github.io/agentic-coding-for-robot-manipulation/) | — |
| [HarnessPAI: An Evolving Harness for Physical AI](https://arxiv.org/abs/2609.29166) | 2026 | Paper | — |
| [Impossible Twins: Judge-Free Measurement of Verifier False Positives in Agentic Robot Controller Search](https://openreview.net/forum?id=uMkXmX3mAy) | 2026 | Paper | — |
| [InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation](https://arxiv.org/abs/2612.21930) | 2026 | Technical report · [Project](https://r2s2r.inspatio.com/) · [Hugging Face assets](https://huggingface.co/datasets/inspatio/R2S2R) · [ModelScope asset mirror](https://www.modelscope.cn/datasets/InSpatio/R2S2R) | <a href="https://github.com/inspatio/InSpatio-R2S2R"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InstAgent: A Recursively Self-Improving Agent Operating System for Heterogeneous Robot Collaboration](https://arxiv.org/abs/2610.23098) | 2026 | Paper | — |
| [Waddle: Introducing Waddle: Agents that Control Robots](https://waddlelabs.ai/research/introducing-waddle) | 2026 | Project / report | — |
| [KARD (KnowinAgent): KARD: A Systematic Design of Robot-Use Agents for Complex Bimanual Manipulation Tasks](https://arxiv.org/abs/2612.01893) | 2026 | Paper · [Official RoboDojo leaderboard](https://robodojo-benchmark.com/leaderboard?bench=sim) | <a href="https://github.com/Robo-Harness/KnowinAgent-for-RoboDojo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | 2026 | Paper · [Project](https://kinex-agent.org/) | <a href="https://github.com/stacx-lab/kinex"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Leap OS: Leap OS Preview (WorldLeap)](https://worldleap-ai.github.io/Leap-OS-Preview/) | 2026 | Project / report · [Project](https://worldleap-ai.github.io/Leap-OS-Preview/) | <a href="https://github.com/WorldLeap-AI/Leap-OS-Preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Closed-Loop Robot Software: Learning and Transferring Closed-Loop Robot Software](https://arxiv.org/abs/2609.19906) | 2026 | Paper | — |
| [GLIDE: Learning Beyond What Humans Can Demonstrate](https://arxiv.org/abs/2609.24996) | 2026 | Paper | — |
| [RSIJudge: Learning the Task or Learning the Verifier? Rethinking Criteria Exposure in Embodied Self-Improvement](https://arxiv.org/abs/2611.08318) | 2026 | Paper · [Project](https://dagroup-pku.github.io/PyRUA-Lean/RSIJudge/) | <a href="https://github.com/DAGroup-PKU/PyRUA-Lean/tree/RSIJudge"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Recursia: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | <a href="https://github.com/cocacola-lab/Recursia"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManiSkillFormer: Demonstration-Free Compositional Manipulation via Geometric Contracts and Agentic Skill Graph](https://arxiv.org/abs/2609.16331) | 2026 | Paper | — |
| [ME-Brain-RSI: A Dual-Harness Framework for Self-Evolving Embodied Agents](https://machembodied.com/ME-Brain/ME-Brain-RSI/index.html) | 2026 | Blog | — |
| [MEMENTO: Memory-Guided Memetic Code-as-Policy Evolution](https://arxiv.org/abs/2607.22832) | 2026 | Paper | <a href="https://github.com/sygkounas/MEMENTO"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [META-Robot: Self-Cognition and Capability Scaling in Agentic Robots](https://arxiv.org/abs/2610.41868) | 2026 | Paper | — |
| [Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution](https://arxiv.org/abs/2612.26114) | 2026 | Paper · [Project](https://jin-cao-tma.github.io/narcissus/) | — |
| [Drill: Not Every Trial Deserves a Token: Accelerating Robot Agents with Local Drilling](https://yuankjing.github.io/Drill-project-page/) | 2026 | Project / report · [Project](https://yuankjing.github.io/Drill-project-page/) · [Real robot demonstrations](https://yuankjing.github.io/Drill-project-page/#demos) · [Simulation and benchmark results](https://yuankjing.github.io/Drill-project-page/#sim) | <a href="https://github.com/YuanKJing/Drill-code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [Black AI Physical RSI: Physical RSI: Self-Improving Robot Control Programs via Tree Search](https://www.blackai.co.jp/blog/physical-rsi-agent-as-a-policy) | 2026 | Technical report · [Cross-robot and cross-task transfer](https://www.blackai.co.jp/blog/physical-rsi-new-robot-new-tasks) | — |
| [PhysicalRSI: PhysicalRSI 1.0: Recursive Self-Harness for Scaling Embodied Skills](https://mmlab.hk/research/PhysicalRSI) | 2026 | Project / report | <a href="https://github.com/PhysicalRSI/PhysicalRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Pixel Code Policy: Discovering Simple Visuomotor Programs from Demonstrations](https://arxiv.org/abs/2611.40331) | 2026 | Paper · [Project](https://jianghanxiao.github.io/pixel-code-policy/) | <a href="https://github.com/Jianghanxiao/PixelCodePolicy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RATs: Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | 2026 | Paper | <a href="https://github.com/Playful-RATs/rats"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RePract: Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice](https://arxiv.org/abs/2612.18043) | 2026 | Paper · [Project](https://repract.github.io/) | — |
| [Adversarial Co-Adaptive Self-Play: Program-Level Adversarial Co-Adaptive Self-Play for Robotic Security](https://openreview.net/forum?id=LkW6BOlHMY) | 2026 | Paper | — |
| [PyRUA-REAL: Robot Exploration and Adaptive Learning through RSI in the Real World](https://arxiv.org/abs/2611.06768) | 2026 | Paper · [Project](https://dagroup-pku.github.io/PyRUA-Lean/real/) | — |
| [RAPID: Robot Agentic Programming from Demonstrations](https://arxiv.org/abs/2609.30249) | 2026 | Paper | — |
| [Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation](https://arxiv.org/abs/2611.31098) | 2026 | Paper · [Project](https://real2worlds2real.github.io/) | <a href="https://github.com/real2worlds2real/real2worlds2real"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RPG: Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.02204) | 2026 | Paper | — |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [GO-3 Nano Preview: Recursive Self-Improvement for Robotic Manipulation in RoboDojo](https://github.com/StevenWang30/XPolicyLab/blob/e4178ee754413cd792d3a37e0411ea45c58761c3/policy/GO_3_Nano_preview/go3_agent_preview/docs/Appendix_Recursive_Self-Improvement_for_Robotic_Manipulation_in_RoboDojo.pdf) | 2026 | Technical report | <a href="https://github.com/StevenWang30/XPolicyLab/tree/e4178ee754413cd792d3a37e0411ea45c58761c3/policy/GO_3_Nano_preview/go3_agent_preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReSkill: Selective Self-Improvement for Robot Manipulation](https://arxiv.org/abs/2611.10510) | 2026 | Paper · [Project](https://zainzh.github.io/ReSkill/) | — |
| [Push-Alphabet: Revisiting the “Push-T” Robot Manipulation Task with Agentic Robotics](https://arxiv.org/abs/2608.18227) | 2026 | Paper | — |
| [RHO: Your Coding Agent is Secretly a Roboticist](https://arxiv.org/abs/2606.16458) | 2026 | Paper | <a href="https://github.com/KE7/HELIX"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboUse: Robo Use: agent as a policy for embodied agents](https://robouse.ai/) | 2026 | Software | <a href="https://github.com/benchflow-ai/robouse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboEvo²: Recursive Robot Self-Improvement via Harness–Policy Co-Evolution](https://arxiv.org/abs/2611.34675) | 2026 | Paper | — |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [RoboRSI: Stable, efficient, and reusable robot self-evolution in complex real-world environments](https://arxiv.org/abs/2610.12424) | 2026 | Paper · [Project](https://robo-rsi.com/blog/2-roborsi/) | <a href="https://github.com/nssmd/RoboRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks](https://arxiv.org/abs/2610.18835) | 2026 | Paper | <a href="https://github.com/robosimstudio/robosimstudio"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkills: A minimal set of agent workflows and tools for robotics](https://github.com/openrobokit/roboskills) | 2026 | Repository · [Project](https://openrobokit.com/roboskills/) | <a href="https://github.com/openrobokit/roboskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | 2026 | Paper · [Project](https://robota-ai.github.io/robota-rsi/) | — |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [WorldScape-R²SI: R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | 2026 | Paper · [Project](https://r2si.worldscape.io/) | <a href="https://github.com/manifoldai-research/R2SI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HiPhys-RSI: Scaling by Structure: What Forms Can Scaling Take in Embodied AI?](https://behavior1k-champion.com/assets/HiPhys-RSI_tech_report.pdf) | 2026 | Technical report · [Project](https://behavior1k-champion.com/) | — |
| [RAX: Scaling Online Exploration for Robot Agents](https://arxiv.org/abs/2610.22496) | 2026 | Paper | <a href="https://github.com/robot-agent-exploration/rax/tree/real/franka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Synthoid Verifiable Experience: Scaling Physical Intelligence through Verifiable Experience](https://www.synthoid.cn/verifiable-experience-rsi/paper/Scaling_Physical_Intelligence_Technical_Report.pdf) | 2026 | Technical report · [Project](https://www.synthoid.cn/verifiable-experience-rsi/) | — |
| [COHERE: Scaling Unattended Evolution of Robot-Use Agents in the Real World](https://arxiv.org/abs/2612.27471) | 2026 | Paper · [Paper (v2)](https://arxiv.org/html/2612.27471v2) · [Project (linked by paper; access not verified)](https://hydrofoooil.github.io/COHERE/) | — |
| [Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph](https://arxiv.org/abs/2602.12065) | 2026 | Paper | — |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning](https://arxiv.org/abs/2611.41502) | 2026 | Paper · [Project](https://simscale-agentic.github.io/) · [Simulation infrastructure](https://github.com/ARISE-Initiative/simscale) | — |
| [Skill2Real: Agentic Skill Learning for Zero-Shot Sim-to-Real Robot Manipulation](https://arxiv.org/abs/2610.02788) | 2026 | Paper | — |
| [SkillClaw: Collectively Self-Improving Robot Agents](https://github.com/lilyzhng/SkillClaw) | 2026 | Repository | <a href="https://github.com/lilyzhng/SkillClaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SkillComposer: Learning Reusable Skills for Natural-Language Robot Programming](https://arxiv.org/abs/2608.14944) | 2026 | Paper | — |
| [SUN: Agentic Robot Policy Learning with Persistent Task Programs](https://arxiv.org/abs/2608.31167) | 2026 | Paper | — |
| [TensorOrbit: Bringing Physical Reality into the Tensor World](https://www.tensorworld.com/blog/orbit/v1.0/) | 2026 | Technical report | — |
| [The Trinity: Capability-Driven Recursive Self-Improvement for Multimodal Agents](https://arxiv.org/abs/2610.36077) | 2026 | Paper · [Project](https://trinity-rsi.github.io/) | <a href="https://github.com/InfRec-Cardinal/The-Trinity"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [X-Harness: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | 2026 | Paper | <a href="https://github.com/google-research/x-as-policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation](https://arxiv.org/abs/2608.16978) | 2026 | Paper | — |
| [WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception](https://arxiv.org/abs/2611.41697v1) | 2026 | Paper · [Project](https://ytydt-reuz.github.io/WB-RSI-Website/) | — |
| [WetRobo: A Reproducible Robot Kit for Coding Agents in Biological Laboratories](https://arxiv.org/abs/2609.18435) | 2026 | Paper | <a href="https://github.com/tsudalab/WetRobo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [123-round study: What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery](https://arxiv.org/abs/2609.31760) | 2026 | Paper | — |
| [PhysRSI-eval: Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy](https://arxiv.org/abs/2610.26848) | 2026 | Paper | <a href="https://github.com/PhysRSI-Eval/PhysRSI-Eval-code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Zetta: Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence](https://arxiv.org/abs/2608.16590) | 2026 | Paper | <a href="https://github.com/air-embodied-brain/Zetta-Embodiment"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AutoMisty: A Multi-Agent LLM Framework for Automated Code Generation in the Misty Social Robot](https://arxiv.org/abs/2503.06791) | 2025 | Paper | <a href="https://github.com/WangXiaoShawn/AutoMisty"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLM-Exoskeleton: LLM-Enabled Incremental Learning Framework for Hand Exoskeleton Control](https://doi.org/10.1109/TASE.2024.3382679) | 2025 | Paper | — |
| [MAESTRO: Orchestrating Robotics Modules with Coding Agents for Zero-Shot Generalist Robots](https://arxiv.org/abs/2511.00917) | 2025 | Paper | <a href="https://github.com/penn-pal-lab/maestro"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MTP: Memory Transfer Planning: LLM-driven Context-Aware Code Adaptation for Robot Manipulation](https://arxiv.org/abs/2509.24160) | 2025 | Paper | — |
| [LYRA: Robotic Ultra-Long-Horizon Manipulation Skills via Human-guided Lifelong Code Generation](https://arxiv.org/abs/2509.18597v3) | 2025 | Paper | <a href="https://github.com/Ghiara/LYRA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SAS-Prompt: Large Language Models as Numerical Optimizers for Robot Self-Improvement](https://arxiv.org/abs/2504.20459) | 2025 | Paper | — |
| [ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](https://arxiv.org/abs/2509.24219) | 2025 | Paper | <a href="https://github.com/PanasonicConnect/vireskill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic Skill Discovery](https://arxiv.org/abs/2405.15019) | 2024 | Paper | <a href="https://github.com/xf-zhao/Agentic-Skill-Discovery"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [COLADA: Continual Robot Skill and Task Learning via Dialogue](https://arxiv.org/abs/2409.03166) | 2024 | Paper | — |
| [LRLL: Lifelong Robot Library Learning: Bootstrapping Composable and Generalizable Skills for Embodied Control with Language Models](https://doi.org/10.1109/icra57147.2024.10611448) | 2024 | Paper | — |
| [RoboCoder: Robotic Learning from Basic Skills to General Tasks with Large Language Models](https://arxiv.org/abs/2406.03757) | 2024 | Paper | — |
| [OptoPrime: Trace is the Next AutoDiff: Generative Optimization with Rich Feedback, Execution Traces, and LLMs](https://arxiv.org/abs/2406.16218) | 2024 | Paper | <a href="https://github.com/microsoft/Trace"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HALP: Lifelong Robot Learning with Human Assisted Language Planners](https://arxiv.org/abs/2309.14321) | 2023 | Paper | — |

<a id="self-evolver-knowledge-and-memory"></a>

## Self-Evolver / Knowledge and Memory

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ARCHITECT: A Few Words Go a Long Way: Language Guided Robot Policy Synthesis](https://arxiv.org/abs/2607.23784) | 2026 | Paper | <a href="https://github.com/robo-architect/architect-franka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution](https://arxiv.org/abs/2609.29204) | 2026 | Paper | <a href="https://github.com/Haaareally/AdaHVLA-Adaptive_Harness_VLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [Analytic Concept-Centric Memory: Analytic Concept-Centric Memory for Agentic Embodied Manipulation](https://arxiv.org/abs/2606.29774) | 2026 | Paper | — |
| [ASENA: Self-evolving Agents for Embodied Navigation](https://arxiv.org/abs/2609.39207) | 2026 | Paper | — |
| [EvoLife: Ask to Evolve: A Unified Harness for Lifelong Embodied Navigation with Hybrid Action Space and Persistent Memory](https://arxiv.org/abs/2610.39446) | 2026 | Paper · [Project](https://kai-sheng-caesar.github.io/EvoLife-Web/) | — |
| [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | Paper | <a href="https://github.com/NVlabs/ASPIRE/tree/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BrainMem: Brain-Inspired Evolving Memory for Embodied Agent Task Planning](https://arxiv.org/abs/2604.16331) | 2026 | Paper | — |
| [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | 2026 | Paper | — |
| [CarryOn: A Dual-Loop Harness for Personalized and Reliable Robot Assistance](https://arxiv.org/abs/2610.21453) | 2026 | Paper · [Project](https://vincent2311.github.io/Projects/CarryOn/) | <a href="https://github.com/JIA-Lab-research/CarryOn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [CoRAL: Contact-Rich Adaptive LLM-based Control for Robotic Manipulation](https://arxiv.org/html/2605.02600) | 2026 | Paper · [Project](https://sites.google.com/view/lira-coral) | — |
| [SIMON: Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](https://arxiv.org/abs/2612.35514) | 2026 | Paper · [Project](https://simon-agentic-humanoid.github.io/) | — |
| [BATON: Don't Drop the BATON: Long-Horizon Robot Manipulation via Agentic Subtask Exploration and Transition-aware Memory](https://arxiv.org/abs/2608.16889) | 2026 | Paper | — |
| [Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation](https://embodied-harness.github.io/assets/embodied-harness.pdf) | 2026 | Paper · [Project](https://embodied-harness.github.io/) | — |
| [EmbodiedCLBench: Evaluating Continual Learning for Self-Evolving Embodied Agents](https://arxiv.org/abs/2610.13021) | 2026 | Paper · [Project](https://pku-value-lab.github.io/EmbodiedCLBench-homepage/) | <a href="https://github.com/PKU-VaLuE-Lab/EmbodiedCLBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | 2026 | Paper | — |
| [EmbodiedRSI: Active Continual Robot Learning Through Hypothesis-Guided Co-Evolution](https://arxiv.org/abs/2610.10498) | 2026 | Paper | — |
| [EmbodiSkill: Skill-Aware Reflection for Self-Evolving Embodied Agents](https://arxiv.org/abs/2605.10332) | 2026 | Paper | <a href="https://github.com/air-embodied-brain/EmbodiSkill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EnactOpt: Diagnosis-Guided Harness Evolution for Embodied Agents](https://arxiv.org/abs/2610.14977) | 2026 | Paper | — |
| [EnRealWorld: 4D World Creation as Agentic Engineering](https://arxiv.org/abs/2611.36327) | 2026 | Paper · [Project](https://zihanguo1024.github.io/EnRealWorld/) | <a href="https://github.com/ZihanGuo1024/EnRealWorld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EEAgent: Evolvable Embodied Agent for Robotic Manipulation via Long Short-Term Reflection and Optimization](https://arxiv.org/abs/2604.13533) | 2026 | Paper | — |
| [EvolveNav: Proactive Preflection and Self-Evolving Memory for Zero-Shot Object Goal Navigation](https://arxiv.org/abs/2606.18235) | 2026 | Paper | — |
| [EvoMemNav: Efficient Self-Evolving Fine-Grained Memory for Zero-Shot Embodied Navigation](https://arxiv.org/abs/2606.03509) | 2026 | Paper | — |
| [RoboSkill: Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents](https://arxiv.org/abs/2609.37810) | 2026 | Paper | <a href="https://github.com/SII-dannyXSC/RoboSkill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FastHarness: Experience-Driven Review Scheduling for Vision-Language-Action Policies](https://arxiv.org/abs/2610.31427) | 2026 | Paper | <a href="https://github.com/FastHarness/fast-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RPent: Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents](https://arxiv.org/abs/2607.08448) | 2026 | Paper | <a href="https://github.com/RLinf/RPent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HarnessPAI: An Evolving Harness for Physical AI](https://arxiv.org/abs/2609.29166) | 2026 | Paper | — |
| [HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World](https://arxiv.org/abs/2610.23479) | 2026 | Paper | <a href="https://github.com/HexaFuture/HexaShell"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Home Robot Memory Update: How Should a Home Robot Update Its Memories When Human Routines Change?](https://corl2026-memory.github.io/papers/046.pdf) | 2026 | Paper | <a href="https://github.com/nesl/memory-for-home-robots"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InstAgent: A Recursively Self-Improving Agent Operating System for Heterogeneous Robot Collaboration](https://arxiv.org/abs/2610.23098) | 2026 | Paper | — |
| [KnowBody: Know Your Body: A Harness for Direct and Self-Improving Robot Control with VLMs](https://arxiv.org/abs/2609.28530) | 2026 | Paper | — |
| [LEXP: Learning from Physical Experience: Context-Space Adaptation for Robotic Manipulation](https://arxiv.org/abs/2610.41320) | 2026 | Paper · [Project](https://hatty-z.github.io/LearnFromExperience/) | — |
| [LIFE: Learning to Live: A Step Toward Lifelong Embodied Intelligence](https://arxiv.org/abs/2611.00180) | 2026 | Paper · [Project](https://agibotgeneral.github.io/life-site/) | <a href="https://github.com/AgibotTech/LIFE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [M2HRI: An LLM-Driven Multimodal Multi-Agent Framework for Personalized Human-Robot Interaction](https://arxiv.org/abs/2604.11975) | 2026 | Paper | — |
| [ME-Brain: ME-Brain-1.0: Memory, Cognition and Action for Evolving Embodied Intelligence](https://arxiv.org/abs/2609.24271) | 2026 | Paper | — |
| [MEMORA: Embodied Action Memory from Egocentric Videos for Reasoning and Planning](https://arxiv.org/abs/2607.14252) | 2026 | Paper | <a href="https://github.com/yuzihaowashu/MEMORA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MessyMem: Learning-from-Doing Memory for Mobile Manipulation](https://arxiv.org/abs/2609.15976) | 2026 | Paper | — |
| [NavHarness: Towards Lifelong Embodied Navigation](https://arxiv.org/abs/2609.34276) | 2026 | Paper | — |
| [AMP1: On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892) | 2026 | Paper · [Project](https://apple-aiml-research.github.io/ml-amp/) | <a href="https://github.com/apple-aiml-research/ml-amp"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution](https://arxiv.org/abs/2607.16636) | 2026 | Paper | <a href="https://github.com/PhyAgentOS/PhyAgentOS-core/tree/74546aba45733cf102211e2f13dbf2c80ff6df8b"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysicalRSI: PhysicalRSI 1.0: Recursive Self-Harness for Scaling Embodied Skills](https://mmlab.hk/research/PhysicalRSI) | 2026 | Project / report | <a href="https://github.com/PhysicalRSI/PhysicalRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysMem: Scaling Test-Time Memory for Embodied Physical Reasoning](https://arxiv.org/abs/2602.20323) | 2026 | Paper | <a href="https://github.com/haoyangli16/PhysMem"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RATs: Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | 2026 | Paper | <a href="https://github.com/Playful-RATs/rats"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PRACTICE: From Experience to Expertise in Self-Evolving Embodied Agents](https://arxiv.org/abs/2608.30760) | 2026 | Paper | — |
| [PyRUA-REAL: Robot Exploration and Adaptive Learning through RSI in the Real World](https://arxiv.org/abs/2611.06768) | 2026 | Paper · [Project](https://dagroup-pku.github.io/PyRUA-Lean/real/) | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Real2Gym: Building Gyms from Videos, Bringing Skills to Robots](https://arxiv.org/abs/2609.37089) | 2026 | Paper | <a href="https://github.com/real2gym/R2G_Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RHD: Recursive Harness Distillation across Agents for Robot Manipulation](https://arxiv.org/abs/2609.33378) | 2026 | Paper | — |
| [ReTrace: Cross-Stage Failure Attribution for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2610.15814) | 2026 | Paper | — |
| [Robo-Cortex: A Self-Evolving Embodied Agent via Dual-Grain Cognitive Memory and Autonomous Knowledge Induction](https://arxiv.org/abs/2605.18729) | 2026 | Paper | — |
| [RoboARCade: Benchmarking Agentic Robot Control](https://arxiv.org/abs/2611.08209) | 2026 | Paper · [Project](https://roboarcade.org/) | <a href="https://github.com/Satvik1701/RoboARCade"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboBridge: A Self-Evolving Embodied Agent Framework for Sim-to-Real Transfer](https://arxiv.org/abs/2610.02717) | 2026 | Paper | — |
| [RoboDoctor: Training-Free Recursive Self-Improvement for Robot Policies](https://arxiv.org/abs/2610.35604) | 2026 | Paper | <a href="https://github.com/THUSI-Lab/RoboDoctor"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboEvo²: Recursive Robot Self-Improvement via Harness–Policy Co-Evolution](https://arxiv.org/abs/2611.34675) | 2026 | Paper | — |
| [RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2609.37583) | 2026 | Paper | <a href="https://github.com/RUCKBReasoning/RoboHarn-Evo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboRouter: Training-Free Policy Routing for Robotic Manipulation](https://arxiv.org/abs/2603.07892) | 2026 | Paper | — |
| [RobotUse: Allocating Computation, Context, and Decisions](https://arxiv.org/abs/2610.04929) | 2026 | Paper · [Project](https://robotuse-team.github.io/) | <a href="https://github.com/robotuse-team/RobotUse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RAX: Scaling Online Exploration for Robot Agents](https://arxiv.org/abs/2610.22496) | 2026 | Paper | <a href="https://github.com/robot-agent-exploration/rax/tree/real/franka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [COHERE: Scaling Unattended Evolution of Robot-Use Agents in the Real World](https://arxiv.org/abs/2612.27471) | 2026 | Paper · [Paper (v2)](https://arxiv.org/html/2612.27471v2) · [Project (linked by paper; access not verified)](https://hydrofoooil.github.io/COHERE/) | — |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | — |
| [Self-Shot: Self-Shot In-Context Learning for Robot-Use Agents](https://arxiv.org/abs/2612.20074) | 2026 | Paper · [Project](https://ai-nuts.github.io/self-shot/) | — |
| [SimEX: Simulation-Integrated Robotics AutoResearch](https://arxiv.org/abs/2609.38982) | 2026 | Paper | — |
| [SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning](https://arxiv.org/abs/2605.09423) | 2026 | Paper | — |
| [SkillClaw: Collectively Self-Improving Robot Agents](https://github.com/lilyzhng/SkillClaw) | 2026 | Repository | <a href="https://github.com/lilyzhng/SkillClaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SkillGEM: Agentic Skill Discovery through Action–Effect Mining – A Case Study on Real-World Robot Garment Manipulation](https://arxiv.org/abs/2612.25417) | 2026 | Paper · [Project](https://whiteeurya.github.io/SkillGEM/) | <a href="https://github.com/WhiteEurya/SkillGEM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulators](https://arxiv.org/abs/2611.34750) | 2026 | Paper · [Project](https://serenos.github.io/solve-website/) · [RoboDojo submission and rules disclosure](https://robodojo-benchmark.com/leaderboard/rollouts/nvidia?bench=sim) | — |
| [SpaceMind: A Modular and Self-Evolving Embodied Vision-Language Agent Framework for Autonomous On-orbit Servicing](https://arxiv.org/abs/2604.14399) | 2026 | Paper | <a href="https://github.com/wuaodi/SpaceMind"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Spotter: Let the Embodied Model Lead, and the VLM Reflect for It](https://arxiv.org/abs/2609.36808) | 2026 | Paper | <a href="https://github.com/zqc3117/Spotter"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [STARS: extending interactive task learning with large language models](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1848830/full) | 2026 | Project / report | — |
| [STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World](https://arxiv.org/abs/2611.39251) | 2026 | Paper | — |
| [TAMPAgent: Agentic Belief-Space Planning for Mobile Manipulation](https://arxiv.org/abs/2611.03584) | 2026 | Paper · [Project](https://umishra.me/TAMPAgent/) | — |
| [Teach-and-Grow: Teach and Grow: An Agent-Centered Architecture for General Robot Learning](https://arxiv.org/abs/2608.17209) | 2026 | Paper | <a href="https://github.com/IRMVLab/TGL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ToyBlocks: A Simulation Framework for Scalable, Controlled Experiments in Robot Manipulation](https://arxiv.org/abs/2612.27334) | 2026 | Paper · [Website](https://allenai.github.io/ToyBlocks/) | <a href="https://github.com/allenai/ToyBlocks"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Unitree RobotSkills](https://github.com/unitreerobotics/unitree_robotskills) | 2026 | Software | <a href="https://github.com/unitreerobotics/unitree_robotskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VASO: Formally Verifiable Self-Evolving Skills for Physical AI Agents](https://arxiv.org/abs/2606.05395) | 2026 | Paper | — |
| [WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception](https://arxiv.org/abs/2611.41697v1) | 2026 | Paper · [Project](https://ytydt-reuz.github.io/WB-RSI-Website/) | — |
| [HoloMind: When Robots Do the Chores: A Benchmark and Agent for Long-Horizon Household Task Execution](https://arxiv.org/abs/2605.14504) | 2026 | Paper | — |
| [Auto-Robotist: When Search Becomes Memory: Accelerating Robot Design Discovery with Self-Evolving Skills](https://arxiv.org/abs/2605.25832) | 2026 | Paper | <a href="https://github.com/wangyf9/Auto-Robotist"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysRSI-eval: Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy](https://arxiv.org/abs/2610.26848) | 2026 | Paper | <a href="https://github.com/PhysRSI-Eval/PhysRSI-Eval-code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [WAA: World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal](https://arxiv.org/abs/2609.29964) | 2026 | Paper | — |
| [WICL / RoboScript: World In-Context Learning for Agentic Robot Manipulation](https://arxiv.org/abs/2611.12885) | 2026 | Paper · [Project](https://archeone-ai.github.io/RoboScript/) | <a href="https://github.com/ArcheOne-AI/RoboScript"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Mibot-RUA: Xiaomi Mibot-RUA: A Harness for In-Loop Self-Improving Embodied Agents](https://github.com/ffanyt/Mibot-RUA-Preview) | 2026 | Repository · [RoboDojo Agent leaderboard](https://robodojo-benchmark.com/leaderboard?bench=sim) | <a href="https://github.com/ffanyt/Mibot-RUA-Preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic Robotics Loop: You Don't Need To Stay in The Loop: An Agentic Robotics Loop for Robot-Policy Improvement](https://arxiv.org/abs/2608.07555) | 2026 | Paper | — |
| [Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment](https://arxiv.org/abs/2607.14047) | 2026 | Paper | <a href="https://github.com/open-gigaai/Zero2Skill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PragmaBot: A Pragmatist Robot: Learning to Plan Tasks by Experiencing the Real World](https://arxiv.org/abs/2507.16713) | 2025 | Paper | <a href="https://github.com/leggedrobotics/pragmabot"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [REMAC: Self-Reflective and Self-Evolving Multi-Agent Collaboration for Long-Horizon Robot Manipulation](https://arxiv.org/html/2503.22122) | 2025 | Paper · [Project](https://reamac-repo.github.io/remac-project-page/) | <a href="https://github.com/reamac-repo/remac-repo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems](https://arxiv.org/abs/2508.01415) | 2025 | Paper | — |
| [RoboReflect: A Robotic Reflective Reasoning Framework for Grasping Ambiguous-Condition Objects](https://arxiv.org/abs/2501.09307) | 2025 | Paper | — |
| [RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic](https://arxiv.org/abs/2512.21220) | 2025 | Paper | — |
| [Incremental Humanoid Learning: Incremental learning of humanoid robot behavior from natural interaction and large language models](https://doi.org/10.3389/frobt.2024.1455375) | 2024 | Paper | — |
| [InterPreT: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning](https://arxiv.org/abs/2405.19758) | 2024 | Paper | <a href="https://github.com/hmz-15/interactive-predicate-learning"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DROC: Distilling and Retrieving Generalizable Knowledge for Robot Manipulation via Language Corrections](https://arxiv.org/abs/2311.10678) | 2023 | Paper | <a href="https://github.com/Stanford-ILIAD/droc"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HELPER: Open-Ended Instructable Embodied Agents with Memory-Augmented Large Language Models](https://arxiv.org/abs/2310.15127) | 2023 | Paper · [Project](https://helper-agent-llm.github.io/) | <a href="https://github.com/Gabesarch/HELPER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-rewards"></a>

## Self-Evolver / Rewards

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Agent-Driven RL: Agent-Driven Autonomous Reinforcement Learning Research: Iterative Policy Improvement for Quadruped Locomotion](https://arxiv.org/abs/2603.27416) | 2026 | Paper | — |
| [AgenticRL: Agentic Reinforcement Learning with Self-Refinement for Complex UAV Navigation](https://arxiv.org/abs/2606.03963) | 2026 | Paper | — |
| [AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments](https://arxiv.org/abs/2612.06980) | 2026 | Paper | <a href="https://github.com/papers0314/AutoStageRL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CoRe: Combined Rewards with Vision-Language Model Feedback for Preference-Aligned Reinforcement Learning](https://proceedings.mlr.press/v306/ni26d.html) | 2026 | Paper | <a href="https://github.com/nihx9919/CoRe"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Debate2Create: Robot Co-design via Multi-Agent LLM Debate](https://proceedings.mlr.press/v306/qiu26c.html) | 2026 | Paper | — |
| [DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/abs/2612.04162) | 2026 | Paper · [Project](https://dex-scale-framework.github.io/) | — |
| [EvoNav: Evolutionary Reward Function Design for Robot Navigation with Large Language Models](https://arxiv.org/abs/2605.11859) | 2026 | Paper | — |
| [FATE: Closed-Loop Feasibility-Aware Task Generation with Active Repair for Physically Grounded Robotic Curricula](https://arxiv.org/abs/2603.01505) | 2026 | Paper | — |
| [Demo2Reward: From Demonstrations to Rewards: Test-Time Prompt Optimization for VLM Reward Models](https://arxiv.org/abs/2606.00083) | 2026 | Paper | — |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | 2026 | Paper | <a href="https://github.com/facebookresearch/Hyperagents"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InterEvolve: Test-Time Evolution of Reward Programs for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.02196v1) | 2026 | Paper | — |
| [IDM: Predict Before You Modify: Learning Improvement Dynamics for Self-Evolving Agents](https://arxiv.org/abs/2610.13991) | 2026 | Paper | — |
| [RDA: Reward Design Agent for Reinforcement Learning](https://arxiv.org/abs/2606.01672) | 2026 | Paper | — |
| [RE-GoT: Reward Evolution with Graph-of-Thoughts: A Bi-Level Language Model Framework for Reinforcement Learning](https://doi.org/10.1109/icra57385.2026.11696350) | 2026 | Paper | — |
| [SUN: Agentic Robot Policy Learning with Persistent Task Programs](https://arxiv.org/abs/2608.31167) | 2026 | Paper | — |
| [AURA (Zhu): AURA: Autonomous Upskilling with Retrieval-Augmented Agents](https://arxiv.org/abs/2506.02507) | 2025 | Paper | — |
| [CRAFT: Coaching Reinforcement Learning Autonomously using Foundation Models for Multi-Robot Coordination Tasks](https://arxiv.org/abs/2509.14380) | 2025 | Paper | — |
| [ELEMENTAL: Interactive Learning from Demonstrations and Vision-Language Models for Reward Design in Robotics](https://proceedings.mlr.press/v267/chen25at.html) | 2025 | Paper | — |
| [Reflective Adaptation: Reflection-Based Task Adaptation for Self-Improving VLA](https://arxiv.org/abs/2510.12710) | 2025 | Paper | — |
| [RoboMoRe: LLM-based Robot Co-design via Joint Optimization of Morphology and Reward](https://arxiv.org/abs/2506.00276) | 2025 | Paper | — |
| [STRIDE: Automating Reward Design, Deep Reinforcement Learning Training and Feedback Optimization in Humanoid Robotics Locomotion](https://arxiv.org/abs/2502.04692) | 2025 | Paper | — |
| [Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos](https://arxiv.org/abs/2502.09886) | 2025 | Paper | — |
| [CARD: A Large Language Model-Driven Reward Design Framework via Dynamic Feedback for Reinforcement Learning](https://arxiv.org/abs/2410.14660) | 2024 | Paper | — |
| [Agentic Skill Discovery](https://arxiv.org/abs/2405.15019) | 2024 | Paper | <a href="https://github.com/xf-zhao/Agentic-Skill-Discovery"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Code as Reward: Empowering Reinforcement Learning with VLMs](https://proceedings.mlr.press/v235/venuto24a.html) | 2024 | Paper | — |
| [DrEureka: Language Model Guided Sim-To-Real Transfer](https://doi.org/10.15607/rss.2024.xx.094) | 2024 | Paper | <a href="https://github.com/eureka-research/DrEureka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ROSKA: Efficient Language-instructed Skill Acquisition via Reward-Policy Co-Evolution](https://arxiv.org/abs/2412.13492) | 2024 | Paper | <a href="https://github.com/Yanbin-Chang/ROSKA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Self-Alignment: Learning Reward for Robot Skills Using Large Language Models via Self-Alignment](https://proceedings.mlr.press/v235/zeng24d.html) | 2024 | Paper | — |
| [REvolve (2024): REvolve: Reward Evolution with Large Language Models using Human Feedback](https://arxiv.org/abs/2406.01309) | 2024 | Paper | <a href="https://github.com/RishiHazra/Revolve"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SDS: SDS – See it, Do it, Sorted: Quadruped Skill Synthesis from Single Video Demonstration](https://arxiv.org/abs/2410.11571) | 2024 | Paper | <a href="https://github.com/RPL-CS-UCL/SDS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Video2Reward: Generating Reward Function from Videos for Legged Robot Behavior Learning](https://doi.org/10.3233/faia241014) | 2024 | Paper | — |
| [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) | 2023 | Paper | <a href="https://github.com/eureka-research/Eureka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Self-Refined LLM: Self-Refined Large Language Model as Automated Reward Function Designer for Deep Reinforcement Learning in Robotics](https://arxiv.org/abs/2309.06687) | 2023 | Paper | — |
| [Text2Reward: Reward Shaping with Language Models for Reinforcement Learning](https://arxiv.org/abs/2309.11489) | 2023 | Paper | <a href="https://github.com/xlang-ai/text2reward"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-environments-and-datasets"></a>

## Self-Evolver / Environments and Datasets

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation](https://arxiv.org/abs/2609.24563) | 2026 | Paper | — |
| [BenchMend: Agent-Guided Instruction Repair for Robotics Benchmarks](https://tianqi-zh.github.io/BenchMend/) | 2026 | Project / report | — |
| [ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction](https://arxiv.org/abs/2605.14398) | 2026 | Paper | — |
| [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934v1) | 2026 | Paper · [Project](https://cleo.blog/) | — |
| [CoDA: Co-Evolution of Data Engines and Action Policies](https://arxiv.org/abs/2610.22362) | 2026 | Paper | — |
| [CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes](https://arxiv.org/abs/2609.36024) | 2026 | Paper | — |
| [Embodied-BenchForge: A Closed-Loop Agentic Workflow for Embodied Benchmark Construction](https://arxiv.org/abs/2609.13082) | 2026 | Paper | — |
| [EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation](https://arxiv.org/abs/2610.07969) | 2026 | Paper | — |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement](https://arxiv.org/abs/2609.35575) | 2026 | Paper | — |
| [FATE: Closed-Loop Feasibility-Aware Task Generation with Active Repair for Physically Grounded Robotic Curricula](https://arxiv.org/abs/2603.01505) | 2026 | Paper | — |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction](https://arxiv.org/abs/2604.08664) | 2026 | Paper | — |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks](https://arxiv.org/abs/2610.18835) | 2026 | Paper | <a href="https://github.com/robosimstudio/robosimstudio"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images](https://arxiv.org/abs/2610.28585) | 2026 | Paper · [Project](https://red-fairy.github.io/SceneRig/) | <a href="https://github.com/Red-Fairy/SceneRig"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation](https://arxiv.org/abs/2609.32698) | 2026 | Paper | — |
| [Self-CriTeach: LLM Self-Teaching and Self-Critiquing for Improving Robotic Planning via Automated Domain Generation](https://proceedings.mlr.press/v306/huang26v.html) | 2026 | Paper | <a href="https://github.com/markli1hoshipu/Plan_LLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SimEX: Simulation-Integrated Robotics AutoResearch](https://arxiv.org/abs/2609.38982) | 2026 | Paper | — |
| [SimSure: Towards Behavior Guarantees for Interactive 3D Assets](https://arxiv.org/abs/2612.04156) | 2026 | Paper · [Project](https://sjauhri.github.io/simsure/) · [Verification and refinement code](https://github.com/sjauhri/simsure) · [SimSure-100K](https://huggingface.co/collections/3dailab/simsure) | — |
| [SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning](https://arxiv.org/abs/2605.09423) | 2026 | Paper | — |
| [Skill-Space Shooting: Skill-Space Shooting for Autonomous Robot Policy Improvement](https://arxiv.org/abs/2609.38178) | 2026 | Paper | — |
| [Adaptive Environment Generation: Towards Adaptive Environment Generation for Training Embodied Agents](https://arxiv.org/abs/2602.06366) | 2026 | Paper | — |
| [Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos](https://arxiv.org/abs/2610.04432) | 2026 | Paper | <a href="https://github.com/AetherLabsAI/Video2World"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2c8047bf3ed8ef6905351608d641f02f-Abstract-Conference.html) | 2025 | Paper | <a href="https://github.com/vlongle/articulate-anything"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Eurekaverse: Environment Curriculum Generation via Large Language Models](https://arxiv.org/abs/2411.01775) | 2024 | Paper | <a href="https://github.com/eureka-research/eurekaverse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code](https://arxiv.org/abs/2405.15568) | 2024 | Paper | <a href="https://github.com/maxencefaldor/omni-epic"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-robot-morphology"></a>

## Self-Evolver / Robot morphology

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AID-SR: Bridging Language and Physics: Automated Design of Continuum Robots with Large Language Models](https://www.roboticsproceedings.org/rss22/p194.html) | 2026 | Paper | — |
| [Debate2Create: Robot Co-design via Multi-Agent LLM Debate](https://proceedings.mlr.press/v306/qiu26c.html) | 2026 | Paper | — |
| [Efficient Robot Design: Efficient Robot Design with Multi-Objective Black-Box Optimization and Large Language Models](https://haraduka.github.io/urdf-llm-opt/) | 2026 | Project / report | — |
| [L2D: Language to Design (L2D): Towards Self-Evolving Robots](https://openreview.net/forum?id=fi5UmvIKPo) | 2026 | Paper | — |
| [RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop](https://arxiv.org/abs/2611.23855) | 2026 | Paper · [Project](https://ghadinehme.com/robobuilder.github.io/) | — |
| [Auto-Robotist: When Search Becomes Memory: Accelerating Robot Design Discovery with Self-Evolving Skills](https://arxiv.org/abs/2605.25832) | 2026 | Paper | <a href="https://github.com/wangyf9/Auto-Robotist"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HardwareRSI: Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware](https://arxiv.org/abs/2611.39816v1) | 2026 | Paper | — |
| [RoboMoRe: LLM-based Robot Co-design via Joint Optimization of Morphology and Reward](https://arxiv.org/abs/2506.00276) | 2025 | Paper | — |
| [VLMgineer: Vision Language Models as Robotic Toolsmiths](https://arxiv.org/html/2507.12644) | 2025 | Paper · [Project](https://vlmgineer.github.io/) | <a href="https://github.com/vlmgineer/vlmgineer"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMorph: Evolving Robot Morphology using Large Language Models](https://arxiv.org/abs/2407.08626) | 2024 | Paper | <a href="https://github.com/kevinxqiu/robomorph"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ELM: Evolution through Large Models](https://arxiv.org/abs/2206.08896) | 2022 | Paper | — |

<a id="self-evolver-model"></a>

## Self-Evolver / Model

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing](https://arxiv.org/abs/2612.12289) | 2026 | Paper · [Project](https://agentmimic.github.io/) | <a href="https://github.com/jasoon-chen/AgentMimic"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AstraForge: Continual Learning Capability Evolution by Efficient Weight Space Programming](https://arxiv.org/abs/2612.21586) | 2026 | Paper | — |
| [Debug Robots by Weights: Can LLMs Debug Robots by Editing Their Weights?](https://arxiv.org/abs/2611.09376) | 2026 | Paper | — |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/abs/2612.04162) | 2026 | Paper · [Project](https://dex-scale-framework.github.io/) | — |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [EndoRSI: Physical-Evidence-Driven Recursive Improvement of Endoscopic Robot Policies](https://arxiv.org/abs/2610.13376) | 2026 | Paper | — |
| [ESI: An Embodied Self-Improvement Flywheel for LLM-VLA Agents](https://arxiv.org/abs/2611.18176) | 2026 | Technical report · [Project](https://zerith.com/blog/esi/) | <a href="https://github.com/ZERITH-ZLab/ESI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLA Weight Editing: How Far Can an LLM Go by Editing VLA Weights?](https://no-518.github.io/no-518-blog/blog/vla-weight-space-programming/) | 2026 | Technical blog | — |
| [InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884) | 2026 | Paper | <a href="https://github.com/insight-vla/insight"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EDIT: Large Language Models Can Edit Robot Policies in Weight Space](https://arxiv.org/abs/2612.14417) | 2026 | Paper · [Project](https://edit-policy.github.io/) | — |
| [ALTER: Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning](https://arxiv.org/abs/2612.16706) | 2026 | Paper | <a href="https://github.com/lzrbit/ALTER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManiCycle: Closing the Loop on Policy Self-Improvement with Weight Editing](https://arxiv.org/abs/2612.30834) | 2026 | Paper · [Project](https://manicycle.github.io/) | <a href="https://github.com/ManiCycle/manicycle"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2610.03476) | 2026 | Paper | <a href="https://github.com/kaiknower/MobiAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | 2026 | Paper · [Project](https://molinx.com/research/neso/) | <a href="https://github.com/molinx-ai/Neso"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?](https://arxiv.org/abs/2612.10458) | 2026 | Paper | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RE-0: Verified Recursive Improvement of Embodied Code-as-Policy Agents through Local On-Policy Distillation](https://arxiv.org/abs/2609.32416) | 2026 | Paper | — |
| [Local Recovery: Recursive Self-Improvement of Visuomotor Policies through Local Recovery Supervision](https://arxiv.org/abs/2610.05151) | 2026 | Paper | — |
| [RLE-Bench: A Qualifying Exam for Coding Agents as Robot Learning Engineers](https://arxiv.org/abs/2609.34210) | 2026 | Paper | <a href="https://github.com/RLE-Bench/RLE-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Synthoid Verifiable Experience: Scaling Physical Intelligence through Verifiable Experience](https://www.synthoid.cn/verifiable-experience-rsi/paper/Scaling_Physical_Intelligence_Technical_Report.pdf) | 2026 | Technical report · [Project](https://www.synthoid.cn/verifiable-experience-rsi/) | — |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [Sim-to-Real Policy Repair: Sim-to-Real Policy Repair using Weight-Space Programming](https://arxiv.org/abs/2612.17806) | 2026 | Paper | — |
| [TacEvo: Self-Evolving Architecture Discovery for Robotic Tactile Perception via LLM-Driven Quality-Diversity Search](https://arxiv.org/abs/2606.30109) | 2026 | Paper | <a href="https://github.com/LannWei/TacEvo"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robotics Weight Editing: We Asked Opus-5.5 to Edit π0.5’s Weights. AutoResearch Made It Happen.](https://cuzyoung.github.io/robotics-weight-editing/en/) | 2026 | Technical blog | — |
| [Targeted Repair of Robot Foundation Models: Weight-Space Programming for Targeted Repair of Robot Foundation Models](https://arxiv.org/abs/2611.31715) | 2026 | Paper | — |
| [Weight-Space Programming of JEPA World Models](https://www.alphaxiv.org/abs/2611.wsp-jepa) | 2026 | Paper | <a href="https://github.com/suayptalha/wsr"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming](https://arxiv.org/abs/2612.29333) | 2026 | Paper | — |
| [WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them](https://arxiv.org/abs/2612.21440) | 2026 | Paper | — |
| [Reflective Adaptation: Reflection-Based Task Adaptation for Self-Improving VLA](https://arxiv.org/abs/2510.12710) | 2025 | Paper | — |

<a id="self-evolver-code"></a>

## Self-Evolver / Code

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Skill-RSI: Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds](https://arxiv.org/abs/2610.25114) | 2026 | Paper | <a href="https://github.com/Orillusion/embodied-skill-rsi"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexAgent: An Agentic Human2Sim2Robot Framework for Dexterous Manipulation with Self-Evolving Tool Library](https://arxiv.org/abs/2609.35318) | 2026 | Paper | <a href="https://github.com/dexagent1/DexAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | 2026 | Paper · [Project](https://bbbbhua1.github.io/e2RUA-page/) | <a href="https://github.com/roboquiz/roboquiz"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ETM: Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement](https://arxiv.org/abs/2610.12369) | 2026 | Paper · [Project](https://ropedia.github.io/ropedia-a0/) | — |
| [RoboCoach: From Digital to Physical: Digital Agents as Autonomous Coaches for Physical Intelligence](https://arxiv.org/abs/2601.21570) | 2026 | Paper | — |
| [HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World](https://arxiv.org/abs/2610.23479) | 2026 | Paper | <a href="https://github.com/HexaFuture/HexaShell"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GLIDE: Learning Beyond What Humans Can Demonstrate](https://arxiv.org/abs/2609.24996) | 2026 | Paper | — |
| [Recursia: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | <a href="https://github.com/cocacola-lab/Recursia"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LITHE: Bridging Best-Effort Python and Real-Time C++ for Hot-Swapping Robotic Control Laws on Commodity Linux](https://arxiv.org/abs/2603.07442) | 2026 | Paper | — |
| [URAI: Make Code as Policy Great Again: Frontier Agents Write, Call, and Evolve Robot Tools](https://arxiv.org/abs/2609.39018) | 2026 | Paper | — |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ResearchBoost: ResearchBoost-Agent: An autonomous agent that profiles, optimizes, and validates AI training code](https://github.com/DAGroup-PKU/ResearchBoost-Agent) | 2026 | Repository | <a href="https://github.com/DAGroup-PKU/ResearchBoost-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RHO: Your Coding Agent is Secretly a Roboticist](https://arxiv.org/abs/2606.16458) | 2026 | Paper | <a href="https://github.com/KE7/HELIX"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | 2026 | Paper · [Project](https://robota-ai.github.io/robota-rsi/) | — |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Synthoid Verifiable Experience: Scaling Physical Intelligence through Verifiable Experience](https://www.synthoid.cn/verifiable-experience-rsi/paper/Scaling_Physical_Intelligence_Technical_Report.pdf) | 2026 | Technical report · [Project](https://www.synthoid.cn/verifiable-experience-rsi/) | — |
| [Physical Coding: Self-Evolving Coding Agents: From Digital Programs to Physical-World Intelligence](https://arxiv.org/abs/2609.35432) | 2026 | Paper | — |
| [SimEX: Simulation-Integrated Robotics AutoResearch](https://arxiv.org/abs/2609.38982) | 2026 | Paper | — |
| [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/abs/2610.41216) | 2026 | Paper · [Project](https://garfield-kh.github.io/TinyAstral/) | <a href="https://github.com/Garfield-kh/TinyAstral"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [X-Harness: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | 2026 | Paper | <a href="https://github.com/google-research/x-as-policies"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [123-round study: What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery](https://arxiv.org/abs/2609.31760) | 2026 | Paper | — |
| [Mibot-RUA: Xiaomi Mibot-RUA: A Harness for In-Loop Self-Improving Embodied Agents](https://github.com/ffanyt/Mibot-RUA-Preview) | 2026 | Repository · [RoboDojo Agent leaderboard](https://robodojo-benchmark.com/leaderboard?bench=sim) | <a href="https://github.com/ffanyt/Mibot-RUA-Preview"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Zetta: Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence](https://arxiv.org/abs/2608.16590) | 2026 | Paper | <a href="https://github.com/air-embodied-brain/Zetta-Embodiment"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InterPreT: Interactive Predicate Learning from Language Feedback for Generalizable Task Planning](https://arxiv.org/abs/2405.19758) | 2024 | Paper | <a href="https://github.com/hmz-15/interactive-predicate-learning"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-representation"></a>

## Self-Evolver / Representation

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution](https://arxiv.org/abs/2609.29204) | 2026 | Paper | <a href="https://github.com/Haaareally/AdaHVLA-Adaptive_Harness_VLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video](https://atlas-humanoid.github.io/blog/) | 2026 | Project report · [Project](https://atlas-humanoid.github.io/) | — |
| [AgentCanvas: Automating the Design of Embodied Agent Architectures](https://arxiv.org/abs/2606.30111) | 2026 | Paper | <a href="https://github.com/jianzhou0420/AgentCanvas"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EnactOpt: Diagnosis-Guided Harness Evolution for Embodied Agents](https://arxiv.org/abs/2610.14977) | 2026 | Paper | — |
| [NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime](https://arxiv.org/abs/2610.10787) | 2026 | Paper | <a href="https://github.com/metacognitionai/NavGPT-3"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysicalRSI: PhysicalRSI 1.0: Recursive Self-Harness for Scaling Embodied Skills](https://mmlab.hk/research/PhysicalRSI) | 2026 | Project / report | <a href="https://github.com/PhysicalRSI/PhysicalRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | — |

<a id="self-evolver-state-management"></a>

## Self-Evolver / State Management

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution](https://arxiv.org/abs/2609.29204) | 2026 | Paper | <a href="https://github.com/Haaareally/AdaHVLA-Adaptive_Harness_VLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AgentCanvas: Automating the Design of Embodied Agent Architectures](https://arxiv.org/abs/2606.30111) | 2026 | Paper | <a href="https://github.com/jianzhou0420/AgentCanvas"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EnactOpt: Diagnosis-Guided Harness Evolution for Embodied Agents](https://arxiv.org/abs/2610.14977) | 2026 | Paper | — |
| [PhysicalRSI: PhysicalRSI 1.0: Recursive Self-Harness for Scaling Embodied Skills](https://mmlab.hk/research/PhysicalRSI) | 2026 | Project / report | <a href="https://github.com/PhysicalRSI/PhysicalRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [HyMeS: Skills in Weights, Memory in Code: Hybrid Learning for Memory-Dependent Robot Manipulation](https://arxiv.org/abs/2608.09410) | 2026 | Paper | — |

<a id="self-evolver-tool-interface"></a>

## Self-Evolver / Tool Interface

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Recursia: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | <a href="https://github.com/cocacola-lab/Recursia"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime](https://arxiv.org/abs/2610.10787) | 2026 | Paper | <a href="https://github.com/metacognitionai/NavGPT-3"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboACE: Adversarial Co-Evolution for Robot Self-Improvement](https://arxiv.org/abs/2611.13034) | 2026 | Paper · [Project](https://arxiv.org/html/2611.13034v1) | — |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [Scale and Selection: What Makes Automatic Harness Evolution Work for Visual-Interface Robot Agents](https://arxiv.org/abs/2609.39304) | 2026 | Paper | — |
| [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/abs/2610.41216) | 2026 | Paper · [Project](https://garfield-kh.github.io/TinyAstral/) | <a href="https://github.com/Garfield-kh/TinyAstral"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-execution-workflows"></a>

## Self-Evolver / Execution Workflows

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution](https://arxiv.org/abs/2609.29204) | 2026 | Paper | <a href="https://github.com/Haaareally/AdaHVLA-Adaptive_Harness_VLA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video](https://atlas-humanoid.github.io/blog/) | 2026 | Project report · [Project](https://atlas-humanoid.github.io/) | — |
| [AgentCanvas: Automating the Design of Embodied Agent Architectures](https://arxiv.org/abs/2606.30111) | 2026 | Paper | <a href="https://github.com/jianzhou0420/AgentCanvas"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EMHO: EMbodied Agent Harness Optimization via Experience Traces](https://arxiv.org/abs/2610.08432) | 2026 | Paper · [Project](https://hyunjung00.github.io/emho/) | — |
| [SERA: From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation](https://arxiv.org/abs/2610.29560) | 2026 | Paper | <a href="https://github.com/StevenKKXS/SERA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Grounded RSI: Grounded Recursive Self-Improvement of Robot Agents](https://arxiv.org/abs/2611.39595) | 2026 | Paper | <a href="https://github.com/Fibonaccirabbit/GroundedRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hierarchical MAP: Hierarchical LLM-Based Multi-Agent Framework with Prompt Optimization for Multi-Robot Task Planning](https://arxiv.org/abs/2602.21670v1) | 2026 | Paper | — |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | 2026 | Paper | <a href="https://github.com/facebookresearch/Hyperagents"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SceneEvolve: Learning to Code the World: Harness Evolution for Compositional 3D Reconstruction](https://arxiv.org/abs/2610.37046) | 2026 | Paper | <a href="https://github.com/haoyu-agent/SceneEvolve_Code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Recursia: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | <a href="https://github.com/cocacola-lab/Recursia"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [IDM: Predict Before You Modify: Learning Improvement Dynamics for Self-Evolving Agents](https://arxiv.org/abs/2610.13991) | 2026 | Paper | — |
| [RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394) | 2026 | Paper | <a href="https://github.com/Robo-Harness/racap"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RPG: Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.02204) | 2026 | Paper | — |
| [RoboACE: Adversarial Co-Evolution for Robot Self-Improvement](https://arxiv.org/abs/2611.13034) | 2026 | Paper · [Project](https://arxiv.org/html/2611.13034v1) | — |
| [RoboEvo²: Recursive Robot Self-Improvement via Harness–Policy Co-Evolution](https://arxiv.org/abs/2611.34675) | 2026 | Paper | — |
| [RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://arxiv.org/abs/2609.32862) | 2026 | Paper | — |
| [Scale and Selection: What Makes Automatic Harness Evolution Work for Visual-Interface Robot Agents](https://arxiv.org/abs/2609.39304) | 2026 | Paper | — |
| [Synthoid Verifiable Experience: Scaling Physical Intelligence through Verifiable Experience](https://www.synthoid.cn/verifiable-experience-rsi/paper/Scaling_Physical_Intelligence_Technical_Report.pdf) | 2026 | Technical report · [Project](https://www.synthoid.cn/verifiable-experience-rsi/) | — |
| [HyMeS: Skills in Weights, Memory in Code: Hybrid Learning for Memory-Dependent Robot Manipulation](https://arxiv.org/abs/2608.09410) | 2026 | Paper | — |
| [RQGM: The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) | 2026 | Paper | — |
| [The Trinity: Capability-Driven Recursive Self-Improvement for Multimodal Agents](https://arxiv.org/abs/2610.36077) | 2026 | Paper · [Project](https://trinity-rsi.github.io/) | <a href="https://github.com/InfRec-Cardinal/The-Trinity"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents](https://arxiv.org/abs/2610.41216) | 2026 | Paper · [Project](https://garfield-kh.github.io/TinyAstral/) | <a href="https://github.com/Garfield-kh/TinyAstral"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Zetta: Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence](https://arxiv.org/abs/2608.16590) | 2026 | Paper | <a href="https://github.com/air-embodied-brain/Zetta-Embodiment"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="self-evolver-successor-ai-r-d"></a>

## Self-Evolver / Successor AI R&D

These non-robotics works examine research-agent succession, automated research, and its evaluation. A key distinction is whether the updated model takes over later research decisions or remains the target of a fixed researcher.

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Weak-to-Strong Researcher: Automated Weak-to-Strong Researcher](https://alignment.anthropic.com/2026/automated-w2s-researcher/) | 2026 | Project / report | — |
| [DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses](https://arxiv.org/abs/2610.23839) | 2026 | Paper | <a href="https://github.com/Gen-Verse/DiscoveryRSI"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Measuring AI R&D: Measuring AI R&D Automation](https://arxiv.org/abs/2603.03992) | 2026 | Paper | — |
| [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://proceedings.mlr.press/v306/rank26a.html) | 2026 | Paper | — |
| [AIDE²: Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) | 2026 | Paper | — |
| [MASS: Recursive Self-Improvement through Multi-Agent Self-Supervision](https://arxiv.org/abs/2610.12176) | 2026 | Paper | <a href="https://github.com/SakanaAI/mass"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Intelligence Explosions: The Dynamics of Intelligence Explosions](https://arxiv.org/abs/2608.14426) | 2026 | Paper | — |
| [Economics of RSI: The Economics of Recursive Self-Improvement](https://arxiv.org/abs/2609.15802) | 2026 | Paper | — |
| [AI Scientist: Towards end-to-end automation of AI research](https://www.nature.com/articles/s41586-026-10265-5) | 2026 | Project / report | — |
| [AI R&D Automation: What if automating AI R&D triggers an intelligence explosion?](https://arxiv.org/abs/2609.36054) | 2026 | Paper | — |
| [When AI Builds Itself: Our Progress toward Recursive Self-Improvement, and Its Implications](https://www.anthropic.com/institute/recursive-self-improvement) | 2026 | Project / report | — |
| [Self-Developing: Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://aclanthology.org/2025.naacl-long.519/) | 2025 | Project / report | — |
| [RE-Bench: Evaluating Frontier AI R&D Capabilities of Language Model Agents against Human Experts](https://proceedings.mlr.press/v267/wijk25a.html) | 2025 | Paper | — |

## Supporting references

- [BaseRSI](https://arxiv.org/abs/2611.24578) · [Code](https://github.com/beita6969/BaseRSI) — Cross-domain supporting work: a base VLM uses forward-pass feedback and regression to internalize benefits of a reasoning harness, with edits retained across benchmarks. Ten visual reasoning benchmarks; no robot-policy or physics-based interaction evaluation.
- [ContinualDrive](https://lzrbit.github.io/continualdrive/) — Evaluation context. The benchmark compares continually updated planners against their deployed checkpoints on nuPlan logs, including closed-loop release criteria.
- [DriveSurgeon](https://arxiv.org/abs/2612.16385) · [Code](https://github.com/lzrbit/DriveSurgeon) — Adjacent autonomous-driving reference: an LLM edits policy weights from logged features and tests budgeted closed-loop rollouts with retention checks. CARLA and MetaDrive simulation; scope is driving rather than general robot manipulation.
- [LoopedWSP](https://mbzuai-oryx.github.io/LoopedWSP/) — Method context. A coding agent writes a recurrent transformer’s weights from scratch for shortest-path reasoning on Maze-Hard.
- [MORSE](https://arxiv.org/abs/2611.30011) — An editor revises memory code and validates candidates on held-out video streams. The downstream evaluation measures video question answering, including driving footage.
- [NeuroCRISPR](https://arxiv.org/abs/2612.29914) — Supporting mathematical weight-editing primitive (earlier ASPIRE version of the same arXiv record). G-Schur removes functional redundancy and enables conditional behavior injection while compensating other neurons. Includes robot policy compression and humanoid behavior editing; no demonstrated autonomous agent-driven selection and verification loop as core contribution.
- [Robot Simulation RSI](https://wangjingbo1219.github.io/robot_simulation_rsi_lecture/) — Lecture and bibliography on the simulation-to-hardware improvement loop. Distinguishes gains in the artifact or policy from verified improvement in the process that improves it.
- [Self-Upgrading Embodied Agents](https://arxiv.org/abs/2611.31117) — Cross-domain supporting work. A 27B agent logs household text-simulator episodes, diagnoses unnecessary long generations, edits its own tensor and compares candidates against the current agent on practice tasks before retention. Held-out episode gains do not establish physical robotic control.
- [WALL-E 2.0](https://arxiv.org/abs/2504.15785) · [Code](https://github.com/elated-sawyer/WALL-E) · [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331240dcd99aa38b-Abstract-Conference.html) — Cross-domain precursor for learned environment rules and world-model planning, published as WALL-E at NeurIPS 2025. Compares exploration and LLM-predicted transitions, learns symbolic action rules and graphs, compiles/prunes executable rules, and retains them to regulate LLM-based MPC without weight training. ALFWorld text-simulator results reach 98% over 134 test tasks after four learning iterations; Mars is a Minecraft-like environment. Not physical robot or physics-based manipulation verification, and does not establish general improvement of the learning procedure.
- [Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/) — Method source. Experiment 4 edits a PPO car policy using a failed Kinetix rollout; all 1,024 reported tests succeed. The linked Qwen checkpoint belongs to a separate language-model experiment.
- [Weight-Space Programming for Autonomous Driving](https://arxiv.org/abs/2612.19363) — Adjacent autonomous driving study comparing open- and closed-loop edits with held-out scenarios. Open-loop planning improvements do not necessarily transfer to closed-loop and dissimilar traffic conditions. Includes a 1:6 physical model car, not a full-size road-deployment demonstration.
- [WeightSmith / Distilling Instructions into Weights](https://arxiv.org/abs/2611.11894) · [Code](https://github.com/adeeb10abbas/weightsmith) — Supporting method and controlled comparison. A deterministic closed-form edit internalizes a known-good instruction rewording in pi0.5 MLP weights; held-out RoboLab results 27/128 to 106/128 (81 fixes, 2 breaks). Only one of seven blind Claude editors, given the diagnosis, passed held-out scoring. Not a generally autonomous weight-editor; other failure types resisted repair.
- [Who Improves the Robot?](https://arxiv.org/abs/2610.18842) — Related survey on physical recursive self-improvement. Its L0–L5 framework separates task adaptation, retained capability, and independent evidence of improved improvement procedures.

[Back to overview](../README.md)
