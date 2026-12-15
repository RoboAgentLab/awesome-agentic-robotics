# Agent as Infrastructure

[Home](../README.md) · [Policy](policy.md) · [Self-Evolver](self-evolver.md)

Agents build and coordinate robotics development workflows across **collection, training, and inference**. Collection includes environment generation and dataset construction; inference includes evaluation and diagnosis. Inclusion requires agent decisions about the workflow, not simply running a fixed script.

Evaluation resource: [LADDER](https://ladderrobotics.ai/) ([paper](https://arxiv.org/abs/2610.18053), [code](https://github.com/insait-institute/ladder)) benchmarks long-horizon robot manipulation. Its PSP-Agent configurations are listed under [Policy](policy.md).

Evaluation resource: [EmbodiedLab](https://hexafuture.ai/benchmarks/embodiedlab/) ([paper](https://arxiv.org/abs/2610.35385), [code](https://github.com/HexaFuture/EmbodiedLab)) benchmarks acting-to-know science experiments in a simulated robot laboratory. Its T0/T1 agent configurations are listed under [Policy](policy.md).

Evaluation resource: [HandsOn](https://llltttwww.github.io/HandsOn-website/) ([paper](https://arxiv.org/abs/2610.26765), [code](https://github.com/TsinghuaC3I/HandsOn)) benchmarks dexterous manipulation. Its GPT-6 baseline is listed under [Policy](policy.md); the public code covers the benchmark and evaluation stack, with the exact GPT runner unverified.

## Browse

- [Infrastructure / Environment Generation](#infrastructure-environment-generation)
- [Infrastructure / Dataset Construction](#infrastructure-dataset-construction)
- [Infrastructure / Training](#infrastructure-training)
- [Infrastructure / Evaluation](#infrastructure-evaluation)
- [Infrastructure / Diagnosis](#infrastructure-diagnosis)

<a id="infrastructure-environment-generation"></a>

## Infrastructure / Environment Generation

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [3DCodeVerse: Exploring 3D Worlds as Code](https://arxiv.org/abs/2610.22341) | 2026 | Paper | <a href="https://github.com/gaoypeng/3dcodeverse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872) | 2026 | Paper · [Project](https://acerobotics2025.github.io/ACE-CaP/) | — |
| [Real2Sim System-ID: Agentic real-to-sim reconstruction from robot demonstrations](https://x.com/Lingxiao234/status/2096992059731443923) | 2026 | Demonstration report | — |
| [Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents](https://arxiv.org/abs/2607.19190) | 2026 | Paper | <a href="https://github.com/agentic-real2sim/agentic_real2sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation](https://arxiv.org/abs/2609.24563) | 2026 | Paper | — |
| [Articraft: An Agentic System for Scalable Articulated 3D Asset Generation](https://arxiv.org/abs/2605.15187) | 2026 | Paper | <a href="https://github.com/articraftresearch/Articraft"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Sharpa Pen RL: Autonomous construction and training of a Sharpa pen-spinning task](https://x.com/walterzhu8/status/2100212420840989112) | 2026 | Demonstration report | — |
| [Awomo-SimDataEngine: Agentic Simulation-ReadyWorld Generation](https://arxiv.org/abs/2610.02274) | 2026 | Paper | — |
| [ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction](https://arxiv.org/abs/2605.14398) | 2026 | Paper | — |
| [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934v1) | 2026 | Paper · [Project](https://cleo.blog/) | — |
| [CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes](https://arxiv.org/abs/2609.36024) | 2026 | Paper | — |
| [D-World: An Explicit World-Language-Action Model with Recursive Self-Improvement under Dual Control](https://arxiv.org/abs/2610.17114) | 2026 | Paper | — |
| [Demo2Skill: Equipping Robot-Use Agents with Dexterous Skills through Demonstration and Simulation](https://orangerangeangenge.github.io/Demo2Skill/) | 2026 | Project · [Project](https://orangerangeangenge.github.io/Demo2Skill/) | — |
| [DexAgent: An Agentic Human2Sim2Robot Framework for Dexterous Manipulation with Self-Evolving Tool Library](https://arxiv.org/abs/2609.35318) | 2026 | Paper | <a href="https://github.com/dexagent1/DexAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Dexterous Astra](https://github.com/jianglongye/dexterous-astra) | 2026 | Software / demo | <a href="https://github.com/jianglongye/dexterous-astra"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation](https://arxiv.org/abs/2609.23103) | 2026 | Paper | <a href="https://github.com/diaggen/diaggen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied-BenchForge: A Closed-Loop Agentic Workflow for Embodied Benchmark Construction](https://arxiv.org/abs/2609.13082) | 2026 | Paper | — |
| [EmbodiedClaw: Conversational Workflow Execution for Embodied AI Development](https://arxiv.org/abs/2604.13800) | 2026 | Paper | — |
| [EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI](https://arxiv.org/abs/2607.07459) | 2026 | Paper | <a href="https://github.com/HorizonRobotics/EmbodiedGen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation](https://arxiv.org/abs/2610.07969) | 2026 | Paper | — |
| [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) | 2026 | Paper | <a href="https://github.com/EmbodiedSWE/EmbodiedSWE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement](https://arxiv.org/abs/2609.35575) | 2026 | Paper | — |
| [FATE: Closed-Loop Feasibility-Aware Task Generation with Active Repair for Physically Grounded Robotic Curricula](https://arxiv.org/abs/2603.01505) | 2026 | Paper | — |
| [GATOR: Generative and Agentic 3D Object Reconstruction From Casual Images](https://arxiv.org/abs/2610.11215) | 2026 | Paper · [Project](https://research.nvidia.com/labs/lpr/gator/) | — |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [Genie Sim: Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot](https://arxiv.org/abs/2601.02078) | 2026 | Paper | <a href="https://github.com/AgibotTech/genie_sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction](https://arxiv.org/abs/2604.08664) | 2026 | Paper | — |
| [GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning](https://arxiv.org/abs/2609.05927) | 2026 | Paper | — |
| [glm-skills-embodied: GLM-5.3-Flash Skills: Embodied Data Engine](https://github.com/hxwxss/glm-skills-embodied) | 2026 | Repository | <a href="https://github.com/hxwxss/glm-skills-embodied"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Robotics Antigravity Plugin: Google DeepMind Robotics Plugin for Antigravity](https://github.com/google-deepmind/robotics-antigravity-plugin) | 2026 | Repository · [Project](https://developers.googleblog.com/gemini-hydrogen-for-robotics/) | <a href="https://github.com/google-deepmind/robotics-antigravity-plugin"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own](https://tml.stanford.edu/homebody/) | 2026 | Project / report | <a href="https://github.com/Stanford-TML/homebody"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LiteReality-Agent: An Agentic System for Interactable 3D Indoor Scene Reconstruction](https://arxiv.org/abs/2610.01863) | 2026 | Paper · [Project](https://litereality.github.io/agent/) | <a href="https://github.com/LiteReality/LiteReality-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LLMPhy: Parameter-Identifiable Physical Reasoning Combining Large Language Models and Physics Engines](https://arxiv.org/abs/2411.08027) | 2026 | Paper · [Project](https://www.merl.com/research/highlights/LLMPhy) | <a href="https://github.com/merlresearch/llmphy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManipEvalAgent: Promptable and Efficient Evaluation Framework for Robotic Manipulation Policies](https://proceedings.iclr.cc/paper_files/paper/2026/file/8833c8aa10542d24d693bbaf6a4598f5-Paper-Conference.pdf) | 2026 | Paper | — |
| [PhyScensis: Physics-Augmented LLM Agents for Complex Physical Scene Arrangement](https://arxiv.org/abs/2602.14968) | 2026 | Paper | — |
| [RAPID: Robot Agentic Programming from Demonstrations](https://arxiv.org/abs/2609.30249) | 2026 | Paper | — |
| [Real2Gym: Building Gyms from Videos, Bringing Skills to Robots](https://arxiv.org/abs/2609.37089) | 2026 | Paper | <a href="https://github.com/real2gym/R2G_Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Real2Sim Active Perception: Real2Sim via Active Perception with Behavior Trees Automatically Generated by VLMs](https://arxiv.org/abs/2601.08454) | 2026 | Paper | — |
| [Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation](https://arxiv.org/abs/2611.31098) | 2026 | Paper · [Project](https://real2worlds2real.github.io/) | <a href="https://github.com/real2worlds2real/real2worlds2real"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RPG: Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.02204) | 2026 | Paper | — |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [StageCraft: Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | 2026 | Paper | <a href="https://github.com/yy-yi/StageCraft"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Push-Alphabet: Revisiting the “Push-T” Robot Manipulation Task with Agentic Robotics](https://arxiv.org/abs/2608.18227) | 2026 | Paper | — |
| [RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation](https://arxiv.org/abs/2612.10470) | 2026 | Paper · [Project](https://adonis-galaxy.github.io/RoboCodeVerse/) | — |
| [RoboCommons: Open, Evolving Evaluation for Generalist Robot Policies](https://robo-commons.github.io/) | 2026 | Paper | <a href="https://github.com/robo-commons/robocommons"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://doi.org/10.15607/rss.2026.xxii.096) | 2026 | Paper | — |
| [RoboPlayground: Democratizing Robotic Evaluation through Structured Physical Domains](https://arxiv.org/abs/2604.05226) | 2026 | Paper | — |
| [RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks](https://arxiv.org/abs/2610.18835) | 2026 | Paper | <a href="https://github.com/robosimstudio/robosimstudio"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSkills: A minimal set of agent workflows and tools for robotics](https://github.com/openrobokit/roboskills) | 2026 | Repository · [Project](https://openrobokit.com/roboskills/) | <a href="https://github.com/openrobokit/roboskills"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments](https://arxiv.org/abs/2611.31002) | 2026 | Paper · [Project](https://lab.einsia.ai/robo-universe/) | <a href="https://github.com/Einsia/RoboUniverse-10K"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboWits: Unexpected Challenges for Robotic Creative Problem Solving](https://arxiv.org/abs/2605.30326) | 2026 | Paper | <a href="https://github.com/UMass-Embodied-AGI/RoboWits"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoMA: VLM as Universal Robot Policy via Environment Scaling](https://arxiv.org/abs/2611.41797) | 2026 | Paper · [Project](https://vlm-as-policy.github.io/RoMA/) · [RoMA-27B weights](https://huggingface.co/h-siyuan/RoMA-27B) | <a href="https://github.com/vlm-as-policy/RoMA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SAGE: Scalable Agentic 3D Scene Generation for Embodied AI](https://arxiv.org/abs/2602.10116) | 2026 | Paper | — |
| [ScaleVLA-RL: Scaling Sim-to-Real VLA Reinforcement Learning with Generative 3D Worlds](https://arxiv.org/abs/2603.18532) | 2026 | Paper · [Project](https://horizonrobotics.github.io/gail/scale-vla-rl/) | — |
| [Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph](https://arxiv.org/abs/2602.12065) | 2026 | Paper | — |
| [SceneAgent: An Agentic Pipeline from 3D and 4D Captures to Simulation Environments](https://arxiv.org/abs/2610.34745) | 2026 | Paper · [Project](https://computationalrobotics.seas.harvard.edu/SceneAgent/) | — |
| [SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images](https://arxiv.org/abs/2610.28585) | 2026 | Paper · [Project](https://red-fairy.github.io/SceneRig/) | <a href="https://github.com/Red-Fairy/SceneRig"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes](https://proceedings.mlr.press/v306/pfaff26a.html) | 2026 | Paper | <a href="https://github.com/nepfaff/scenesmith"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation](https://arxiv.org/abs/2609.32698) | 2026 | Paper | — |
| [SimEX: Simulation-Integrated Robotics AutoResearch](https://arxiv.org/abs/2609.38982) | 2026 | Paper | — |
| [SimFoundry: Modular and Automated Scene Generation for Policy Learning and Evaluation](https://arxiv.org/abs/2606.28276) | 2026 | Paper | <a href="https://github.com/NVlabs/SimFoundry"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning](https://arxiv.org/abs/2611.41502) | 2026 | Paper · [Project](https://simscale-agentic.github.io/) · [Simulation infrastructure](https://github.com/ARISE-Initiative/simscale) | — |
| [SimSure: Towards Behavior Guarantees for Interactive 3D Assets](https://arxiv.org/abs/2612.04156) | 2026 | Paper · [Project](https://sjauhri.github.io/simsure/) · [Verification and refinement code](https://github.com/sjauhri/simsure) · [SimSure-100K](https://huggingface.co/collections/3dailab/simsure) | — |
| [SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning](https://arxiv.org/abs/2605.09423) | 2026 | Paper | — |
| [SMART: Zero-Shot Sim-to-Real Articulated Object Manipulation via Large-Scale Synthetic Pretraining](https://arxiv.org/abs/2610.07652) | 2026 | Paper | — |
| [SpatialHarness: Test-Time Spatial Scaffolding for Fine Robotic Manipulation](https://arxiv.org/abs/2610.12457v1) | 2026 | Paper · [Project](https://emilia113.github.io/SpatialHarness/) | — |
| [Swim2Real: Vision-Language Models for Simulator Calibration of a Soft Robotic Fish](https://arxiv.org/abs/2603.20827) | 2026 | Paper · [Project](https://swim2real.github.io/) | <a href="https://github.com/kevinxqiu/swim2real"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [TacHarness: Agentic Infrastructure for Continually Improving Visuotactile Robot Policies](https://openreview.net/forum?id=V8hQBmyydD) | 2026 | Paper | — |
| [TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments](https://arxiv.org/abs/2610.30043) | 2026 | Paper · [Project](https://xuyicheng-zju.github.io/TARSphere/) | <a href="https://github.com/xuyicheng-zju/TARSphere"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Text2MuJoCo](https://github.com/ShawnJoeng/Text2Mujoco) | 2026 | Repository | <a href="https://github.com/ShawnJoeng/Text2Mujoco"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Adaptive Environment Generation: Towards Adaptive Environment Generation for Training Embodied Agents](https://arxiv.org/abs/2602.06366) | 2026 | Paper | — |
| [Artisan: Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark](https://arxiv.org/abs/2610.13947) | 2026 | Paper · [Project](https://physicalvision.github.io/artisan/) | <a href="https://github.com/physicalvision/artisan"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [USDCraft: Geometrically Grounded Programmatic Modeling of Articulated 3D Assets for Simulation](https://arxiv.org/abs/2610.11322) | 2026 | Paper · [Project](https://xingyoujun.github.io/usdcraft/) | — |
| [V-CAGE: Vision-Closed-Loop Agentic Generation Engine for Robotic Manipulation](https://arxiv.org/abs/2604.09036) | 2026 | Paper | — |
| [V-Dreamer: Automating Robotic Simulation and Trajectory Synthesis via Video Generation Priors](https://arxiv.org/abs/2603.18811) | 2026 | Paper | — |
| [Vid2Sid: Videos Can Help Close the Sim2Real Gap](https://arxiv.org/abs/2602.19359) | 2026 | Paper | — |
| [Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos](https://arxiv.org/abs/2610.04432) | 2026 | Paper | <a href="https://github.com/AetherLabsAI/Video2World"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VisualPatchWorld: Code LLMs as Hypothesis Generators for Executable World Models](https://arxiv.org/abs/2607.25236) | 2026 | Paper | <a href="https://github.com/HKBU-KnowComp/VisualPatchWorld"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AnyTask: an Automated Task and Data Generation Framework for Advancing Sim-to-Real Policy Learning](https://arxiv.org/abs/2512.17853) | 2025 | Paper | — |
| [Articulate AnyMesh: Open-Vocabulary 3D Articulated Objects Modeling](https://arxiv.org/abs/2502.02590) | 2025 | Paper · [Project](https://articulateanymesh.github.io/) | <a href="https://github.com/UMass-Embodied-AGI/Articulate-Anymesh"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2c8047bf3ed8ef6905351608d641f02f-Abstract-Conference.html) | 2025 | Paper | <a href="https://github.com/vlongle/articulate-anything"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DriveGen: Towards Infinite Diverse Traffic Scenarios with Large Models](https://arxiv.org/abs/2503.05808) | 2025 | Paper | — |
| [GenDexHand: Generative Simulation for Dexterous Hands](https://arxiv.org/abs/2511.01791) | 2025 | Paper | — |
| [GenManip: LLM-driven Simulation for Generalizable Instruction-Following Manipulation](https://arxiv.org/abs/2506.10966) | 2025 | Paper · [Project](https://genmanip.com/) | <a href="https://github.com/InternRobotics/GenManip"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs](https://proceedings.mlr.press/v270/hua25a.html) | 2025 | Paper | <a href="https://github.com/GenSim2/GenSim2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSimGS: High-Fidelity Simulated Data Generation for Real-World Zero-Shot Robotic Manipulation Learning with Gaussian Splatting](https://arxiv.org/abs/2510.10637) | 2025 | Paper · [Project](https://robosimgs.github.io/) | <a href="https://github.com/Maxwell-Zhao/RoboSimGS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReGen: Generative Robot Simulation via Inverse Design](https://arxiv.org/abs/2511.04769) | 2025 | Paper · [Project](https://regen-sim.github.io/) | — |
| [RoboCerebra: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation](https://arxiv.org/abs/2506.06677) | 2025 | Paper | <a href="https://github.com/buaa-colalab/RoboCerebra"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboPearls: Editable Video Simulation for Robot Manipulation](https://arxiv.org/abs/2506.22756) | 2025 | Paper · [Project](https://tangtaogo.github.io/RoboPearls/) | — |
| [SceneWeaver: All-in-One 3D Scene Synthesis with an Extensible and Self-Reflective Agent](https://arxiv.org/abs/2509.20414) | 2025 | Paper · [Project](https://scene-weaver.github.io/) | <a href="https://github.com/Scene-Weaver/SceneWeaver"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos](https://arxiv.org/abs/2502.09886) | 2025 | Paper | — |
| [ChatSim: Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents](https://arxiv.org/abs/2402.05746) | 2024 | Paper | <a href="https://github.com/yifanlu0227/ChatSim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Eurekaverse: Environment Curriculum Generation via Large Language Models](https://arxiv.org/abs/2411.01775) | 2024 | Paper | <a href="https://github.com/eureka-research/eurekaverse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GIF-MCTS: Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | 2024 | Paper · [Project](https://sites.google.com/view/code-world-models) | <a href="https://github.com/nicoladainese96/code-world-models"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenSim: Generating Robotic Simulation Tasks via Large Language Models](https://arxiv.org/abs/2310.01361) | 2024 | Paper | <a href="https://github.com/liruiw/GenSim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GRS: Generating Robotic Simulation Tasks from Real-World Images](https://arxiv.org/abs/2410.15536) | 2024 | Paper | — |
| [OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code](https://arxiv.org/abs/2405.15568) | 2024 | Paper | <a href="https://github.com/maxencefaldor/omni-epic"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://proceedings.mlr.press/v235/wang24cc.html) | 2024 | Paper | <a href="https://github.com/Genesis-Embodied-AI/RoboGen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Text-to-Drive: Diverse Driving Behavior Synthesis via Large Language Models](https://arxiv.org/abs/2406.04300) | 2024 | Paper | — |
| [Dialogue-Based Scenarios: Dialogue-based generation of self-driving simulation scenarios using Large Language Models](https://arxiv.org/abs/2310.17372) | 2023 | Paper | — |
| [Gen2Sim: Scaling up Robot Learning in Simulation with Generative Models](https://arxiv.org/abs/2310.18308) | 2023 | Paper | <a href="https://github.com/pushkalkatara/Gen2Sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Holodeck: Language Guided Generation of 3D Embodied AI Environments](https://arxiv.org/abs/2312.09067) | 2023 | Paper · [Project](https://yueyang.ai/holodeck/) | <a href="https://github.com/allenai/Holodeck"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SurrealDriver: Designing LLM-powered Generative Driver Agent Framework based on Human Drivers' Driving-thinking Data](https://arxiv.org/abs/2309.13193) | 2023 | Paper | — |

<a id="infrastructure-dataset-construction"></a>

## Infrastructure / Dataset Construction

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [A2A-AffordGen: Affordance2Action: Task-Conditioned Scene-level Affordance Grounding for Real-Time Manipulation](https://arxiv.org/abs/2606.04172) | 2026 | Paper | <a href="https://github.com/arc-l/a2a"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Wuji Video Retargeting: Agentic physical retargeting of human videos to Wuji hands](https://x.com/Lingxiao234/status/2097717020540481630) | 2026 | Demonstration report | — |
| [AW-0: Agentic World Action Models](https://arxiv.org/abs/2610.30136) | 2026 | Paper | <a href="https://github.com/ZhuoyangLiu2005/agentic-wam"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics](https://arxiv.org/abs/2610.28589) | 2026 | Paper | <a href="https://github.com/xinxinliu-ai/AgenticRoboRL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AllDayNav: Lifelong Navigation via Real-World Reinforcement Learning](https://arxiv.org/abs/2606.10927) | 2026 | Paper | — |
| [ARS: Agentic Reward System for Robot Learning](https://arxiv.org/abs/2609.34484) | 2026 | Paper | <a href="https://github.com/midea-ai/ars"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation](https://arxiv.org/abs/2609.24563) | 2026 | Paper | — |
| [Atomic-WAM: Execution-Grounded Atomic-Motion Reasoning for World Action Models](https://arxiv.org/abs/2610.20157) | 2026 | Paper · [Project](https://ssj9596.github.io/Atomic-WAM-project/) | <a href="https://github.com/ssj9596/Atomic-WAM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Awomo-SimDataEngine: Agentic Simulation-ReadyWorld Generation](https://arxiv.org/abs/2610.02274) | 2026 | Paper | — |
| [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934v1) | 2026 | Paper · [Project](https://cleo.blog/) | — |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [CoachSI: Self-Improvement of Robot Policies with a Language Coach](https://arxiv.org/abs/2611.25529v1) | 2026 | Paper · [Project](https://tlxhlll.github.io/CoachSI/) | — |
| [DaP: Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378) | 2026 | Paper · [Project](https://jingliangli.com/DaP/) | — |
| [DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering](https://arxiv.org/abs/2611.34671) | 2026 | Paper · [Project](https://robbinw.github.io/DemoFoundry-Web/) | <a href="https://github.com/RobbinW/DemoFoundry"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexAgent: An Agentic Human2Sim2Robot Framework for Dexterous Manipulation with Self-Evolving Tool Library](https://arxiv.org/abs/2609.35318) | 2026 | Paper | <a href="https://github.com/dexagent1/DexAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiedClaw: Conversational Workflow Execution for Embodied AI Development](https://arxiv.org/abs/2604.13800) | 2026 | Paper | — |
| [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) | 2026 | Paper | <a href="https://github.com/EmbodiedSWE/EmbodiedSWE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [EndoRSI: Physical-Evidence-Driven Recursive Improvement of Endoscopic Robot Policies](https://arxiv.org/abs/2610.13376) | 2026 | Paper | — |
| [EVO-WAM: Evolving World Action Models through Video-Action Verification](https://arxiv.org/abs/2609.38057) | 2026 | Paper · [Project](https://evo-wam.github.io/) | — |
| [FIND: Find Something You Can't Do: Agentic Real-World Reinforcement Learning for Self-Improving VLA Models](https://arxiv.org/abs/2609.32069) | 2026 | Paper · [Project](https://find.github.io/) | — |
| [FLARE (2026): FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation](https://arxiv.org/abs/2608.26645v1) | 2026 | Paper | — |
| [AgentChord: From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation](https://arxiv.org/abs/2605.11951) | 2026 | Paper | <a href="https://github.com/EDEM-AI/AgentChord"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [Robo-MOPD: Generalizing Agentic Robotics via Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2611.30997v1) | 2026 | Paper | — |
| [Genie Sim: Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot](https://arxiv.org/abs/2601.02078) | 2026 | Paper | <a href="https://github.com/AgibotTech/genie_sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction](https://arxiv.org/abs/2604.08664) | 2026 | Paper | — |
| [GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning](https://arxiv.org/abs/2609.05927) | 2026 | Paper | — |
| [glm-skills-embodied: GLM-5.3-Flash Skills: Embodied Data Engine](https://github.com/hxwxss/glm-skills-embodied) | 2026 | Repository | <a href="https://github.com/hxwxss/glm-skills-embodied"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884) | 2026 | Paper | <a href="https://github.com/insight-vla/insight"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Waddle: Introducing Waddle: Agents that Control Robots](https://waddlelabs.ai/research/introducing-waddle) | 2026 | Project / report | — |
| [GLIDE: Learning Beyond What Humans Can Demonstrate](https://arxiv.org/abs/2609.24996) | 2026 | Paper | — |
| [MimicAgent: Quadruped Skills via Prompt-to-Trajectory Generation](https://arxiv.org/abs/2609.24145) | 2026 | Paper | <a href="https://github.com/Luckykantnayak/mimicagent-humnaoid"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2610.03476) | 2026 | Paper | <a href="https://github.com/kaiknower/MobiAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Multimodal BT: Multimodal Behavior Tree Generation: A Small Vision-Language Model for Robot Task Planning](https://arxiv.org/abs/2603.06084) | 2026 | Paper | — |
| [DRIVE-CHOREO: OmniDrive: An LLM-Choreographed Multi-Agent World Model with Unified Latent Co-Compression for Multi-View Driving Video Generation](https://arxiv.org/abs/2606.17536) | 2026 | Paper | — |
| [PlayWorld: Learning Robot World Models from Autonomous Play](https://arxiv.org/abs/2603.09030) | 2026 | Paper | <a href="https://github.com/irom-princeton/open-world"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PCAT: Policy-Conditioned Agentic Teaching: LLMs as Teachers that Improve VLA Performance at the Competence Frontier](https://arxiv.org/abs/2612.21809) | 2026 | Paper | — |
| [HERO: Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations](https://arxiv.org/abs/2607.26809) | 2026 | Paper | — |
| [PyRUA-DataFarm: LLM Agent as a Cost-Efficient Teleoperator for Real-Ready Robot Data](https://arxiv.org/abs/2611.05320) | 2026 | Paper · [Project](https://dagroup-pku.github.io/PyRUA-Lean/DataFarm/) | <a href="https://github.com/DAGroup-PKU/PyRUA-Lean/tree/DataFarm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RE-0: Verified Recursive Improvement of Embodied Code-as-Policy Agents through Local On-Policy Distillation](https://arxiv.org/abs/2609.32416) | 2026 | Paper | — |
| [Real2SimLab: A Unified Platform for Real-to-Simulation Transfer](https://arxiv.org/abs/2611.34849) | 2026 | Paper · [Project](https://real2simhub.github.io/Real2SimLab/) | <a href="https://github.com/Real2SimHub/Real2SimLab"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178) | 2026 | Paper | — |
| [Local Recovery: Recursive Self-Improvement of Visuomotor Policies through Local Recovery Supervision](https://arxiv.org/abs/2610.05151) | 2026 | Paper | — |
| [REVOLVE (2026): REVOLVE: An Automated Closed-Loop Framework for Evolving Robot Manipulation with Minimal Human Intervention](https://arxiv.org/abs/2609.14633) | 2026 | Paper | — |
| [RoboAtom: Large-scale Atomic-Action Supervision for Robot Learning](https://arxiv.org/abs/2610.40207) | 2026 | Paper · [Project](https://internrobotics.github.io/RoboAtom/) | <a href="https://github.com/InternRobotics/RoboAtom"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks](https://doi.org/10.1007/978-3-032-36987-1_17) | 2026 | Paper | <a href="https://github.com/RoboClaw-Robotics/RoboClaw"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboEvolve: Co-Evolving Planner-Simulator for Robotic Manipulation with Limited Data](https://arxiv.org/abs/2605.13775) | 2026 | Paper | — |
| [RoboGene: Diversity-Driven Agentic Task Generation Framework for VLA Pre-training](https://arxiv.org/abs/2602.16444) | 2026 | Paper | — |
| [RoboLineage: Agent-Native Data Lifecycle Governance Across Robot Policy Iterations](https://arxiv.org/abs/2606.22142) | 2026 | Paper | <a href="https://github.com/robolineage/robolineage"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboMemArena: A Comprehensive and Challenging Robotic Memory Benchmark](https://arxiv.org/abs/2605.10921) | 2026 | Paper | <a href="https://github.com/OpenHelix-Team/RoboMemArena"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DGAC Task Proposals: Robot Self-Improvement via Human-Video Dynamics Models](https://arxiv.org/abs/2606.21406) | 2026 | Paper | — |
| [RobotAgentBench: Towards Open-world Robot Autonomy](https://arxiv.org/abs/2610.34649) | 2026 | Paper · [Project](https://aetherlabsai.github.io/RobotAgentBench/) | <a href="https://github.com/AetherLabsAI/RobotAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://proceedings.mlr.press/v306/chen26j.html) | 2026 | Paper | <a href="https://github.com/RoboTwin-Platform/RoboTwin"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoMA: VLM as Universal Robot Policy via Environment Scaling](https://arxiv.org/abs/2611.41797) | 2026 | Paper · [Project](https://vlm-as-policy.github.io/RoMA/) · [RoMA-27B weights](https://huggingface.co/h-siyuan/RoMA-27B) | <a href="https://github.com/vlm-as-policy/RoMA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph](https://arxiv.org/abs/2602.12065) | 2026 | Paper | — |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [SeqWalker: Sequential-Horizon Vision-and-Language Navigation with Hierarchical Planning](https://arxiv.org/abs/2601.04699) | 2026 | Paper | <a href="https://github.com/SeqWalker/SeqWalker-code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning](https://arxiv.org/abs/2611.41502) | 2026 | Paper · [Project](https://simscale-agentic.github.io/) · [Simulation infrastructure](https://github.com/ARISE-Initiative/simscale) | — |
| [SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation](https://arxiv.org/abs/2609.36171) | 2026 | Paper | <a href="https://github.com/Ada4321/SkillWeaver-openpi"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SMART: Zero-Shot Sim-to-Real Articulated Object Manipulation via Large-Scale Synthetic Pretraining](https://arxiv.org/abs/2610.07652) | 2026 | Paper | — |
| [TacHarness: Agentic Infrastructure for Continually Improving Visuotactile Robot Policies](https://openreview.net/forum?id=V8hQBmyydD) | 2026 | Paper | — |
| [TREAD: Task Robustness via Re-Labelling Vision-Action Robot Data](https://arxiv.org/abs/2606.10918) | 2026 | Paper | — |
| [Tether: Autonomous Functional Play with Correspondence-Driven Trajectory Warping](https://arxiv.org/abs/2603.03278) | 2026 | Paper | <a href="https://github.com/tether-research/tether"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [A²-MEAS: Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124) | 2026 | Paper · [Project](https://a2-meas.github.io/) | <a href="https://github.com/AutoLab-SAI-SJTU/A2MEAS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Uni-Skill: Building Self-Evolving Skill Repository for Generalizable Robotic Manipulation](https://arxiv.org/abs/2603.02623) | 2026 | Paper | — |
| [V-CAGE: Vision-Closed-Loop Agentic Generation Engine for Robotic Manipulation](https://arxiv.org/abs/2604.09036) | 2026 | Paper | — |
| [V-Dreamer: Automating Robotic Simulation and Trajectory Synthesis via Video Generation Priors](https://arxiv.org/abs/2603.18811) | 2026 | Paper | — |
| [V2D Ingestion Agent: Video to Data: Video Ingestion Agent](https://nvidia-isaac.github.io/video_to_data/) | 2026 | Project | <a href="https://github.com/nvidia-isaac/video_to_data"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment](https://arxiv.org/abs/2607.14047) | 2026 | Paper | <a href="https://github.com/open-gigaai/Zero2Skill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AnyTask: an Automated Task and Data Generation Framework for Advancing Sim-to-Real Policy Learning](https://arxiv.org/abs/2512.17853) | 2025 | Paper | — |
| [SOAR: Autonomous Improvement of Instruction Following Skills via Foundation Models](https://proceedings.mlr.press/v270/zhou25b.html) | 2025 | Paper | <a href="https://github.com/rail-berkeley/soar"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DAAG: Diffusion Augmented Agents: A Framework for Efficient Exploration and Transfer Learning](https://proceedings.mlr.press/v274/palo25a.html) | 2025 | Paper | — |
| [ETP-R1: Evolving Topological Planning with Reinforcement Fine-tuning for Vision-Language Navigation in Continuous Environments](https://arxiv.org/abs/2512.20940) | 2025 | Paper | <a href="https://github.com/Cepillar/ETP-R1"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs](https://proceedings.mlr.press/v270/hua25a.html) | 2025 | Paper | <a href="https://github.com/GenSim2/GenSim2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HumanoidGen: Data Generation for Bimanual Dexterous Manipulation via LLM Reasoning](https://arxiv.org/abs/2507.00833) | 2025 | Paper | <a href="https://github.com/TeleHuman/HumanoidGen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [IVE: Imagine, Verify, Execute: Memory-guided Agentic Exploration with Vision-Language Models](https://arxiv.org/abs/2505.07815) | 2025 | Paper · [Project](https://ive-robot.github.io/) | — |
| [Manipulate-Anything: Automating Real-World Robots using Vision-Language Models](https://proceedings.mlr.press/v270/duan25a.html) | 2025 | Paper | <a href="https://github.com/Robot-MA/manipulate-anything"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OWMM-Agent: Open World Mobile Manipulation With Multi-modal Agentic Data Synthesis](https://arxiv.org/abs/2506.04217) | 2025 | Paper · [Project](https://hhyhrhy.github.io/owmm-agent-project/) | <a href="https://github.com/HHYHRHY/OWMM-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Phoenix: A Motion-based Self-Reflection Framework for Fine-grained Robotic Action Correction](https://arxiv.org/abs/2504.14588) | 2025 | Paper | <a href="https://github.com/GeWu-Lab/Motion-based-Self-Reflection-Framework"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboCerebra: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation](https://arxiv.org/abs/2506.06677) | 2025 | Paper | <a href="https://github.com/buaa-colalab/RoboCerebra"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboFactory: Exploring Embodied Agent Collaboration with Compositional Constraints](https://arxiv.org/abs/2503.16408v1) | 2025 | Paper · [Project](https://iranqin.github.io/robofactory/) | <a href="https://github.com/MARS-EAI/RoboFactory"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboPearls: Editable Video Simulation for Robot Manipulation](https://arxiv.org/abs/2506.22756) | 2025 | Paper · [Project](https://tangtaogo.github.io/RoboPearls/) | — |
| [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) | 2025 | Paper | <a href="https://github.com/RoboTwin-Platform/RoboTwin/tree/gpt"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos](https://arxiv.org/abs/2502.09886) | 2025 | Paper | — |
| [AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) | 2024 | Paper | — |
| [BBSEA: An Exploration of Brain-Body Synchronization for Embodied Agents](https://arxiv.org/html/2402.08212) | 2024 | Paper · [Project](https://bbsea-embodied-ai.github.io) | — |
| [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | 2024 | Paper | <a href="https://github.com/f1yfisher/DriveDreamer2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [GenSim: Generating Robotic Simulation Tasks via Large Language Models](https://arxiv.org/abs/2310.01361) | 2024 | Paper | <a href="https://github.com/liruiw/GenSim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [InfiniteWorld: A Unified Scalable Simulation Framework for General Visual-Language Robot Interaction](https://arxiv.org/abs/2412.05789) | 2024 | Paper | — |
| [MOKA: Open-World Robotic Manipulation through Mark-Based Visual Prompting](https://arxiv.org/abs/2403.03174) | 2024 | Paper | <a href="https://github.com/moka-manipulation/moka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://proceedings.mlr.press/v235/wang24cc.html) | 2024 | Paper | <a href="https://github.com/Genesis-Embodied-AI/RoboGen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RAPID (driving): Robust RL with LLM-Driven Data Synthesis and Policy Adaptation for Autonomous Driving](https://arxiv.org/abs/2410.12568) | 2024 | Paper | — |
| [NavGen: Towards Long-Horizon Vision-Language Navigation: Platform, Benchmark and Method](https://arxiv.org/abs/2412.09082) | 2024 | Paper | <a href="https://github.com/HCPLab-SYSU/LH-VLN"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [OLAF: Interactive Robot Learning from Verbal Correction](https://arxiv.org/abs/2310.17555) | 2023 | Paper · [Project](https://ut-austin-rpl.github.io/olaf/) | — |
| [Scaling Up: Scaling Up and Distilling Down: Language-Guided Robot Skill Acquisition](https://proceedings.mlr.press/v229/ha23a.html) | 2023 | Paper | <a href="https://github.com/real-stanford/scalingup"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="infrastructure-training"></a>

## Infrastructure / Training

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [AGPS: Accelerating Robotic Reinforcement Learning with Agent Guidance](https://arxiv.org/abs/2602.11978) | 2026 | Paper | — |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [APPL: Agent Priors-guided Policy Learning](https://arxiv.org/abs/2609.35690) | 2026 | Paper | — |
| [Agent-Driven RL: Agent-Driven Autonomous Reinforcement Learning Research: Iterative Policy Improvement for Quadruped Locomotion](https://arxiv.org/abs/2603.27416) | 2026 | Paper | — |
| [Agent-Guided RL: Agent-Guided Reinforcement Learning for Robot Policy Improvement](https://openreview.net/forum?id=Necql1OWWV) | 2026 | Paper | — |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AI Training Manager: Bounded Closed-Loop Control of Adaptive Training Recipes](https://arxiv.org/abs/2606.29871) | 2026 | Paper | — |
| [ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation](https://arxiv.org/abs/2609.24563) | 2026 | Paper | — |
| [Autoresearch Gym](https://github.com/gabec-slop/autoresearch-gym) | 2026 | Repository | <a href="https://github.com/gabec-slop/autoresearch-gym"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [autoresearch-robotics: Autonomous Robotics Research with Simulation Feedback](https://github.com/jellyheadandrew/autoresearch-robotics/tree/ff30cc481af9343b9c96f448b5ed72b75bfcd562) | 2026 | Repository | <a href="https://github.com/jellyheadandrew/autoresearch-robotics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Causal Reward Models: Causal Reward World Models: Zero-shot Reward Design for Automated Skill Generation](https://arxiv.org/abs/2606.23280) | 2026 | Paper | — |
| [Poker / Research Replication: Chapter 2: Towards an agent-native CERN of AI robotics](https://pokeandwiggle.com/blog/agent-native-cern-of-ai-robotics) | 2026 | Technical report · [Project](https://pokeandwiggle.com/) · [Replication results](https://pokeandwiggle.com/research-replication) | — |
| [Embody: Claude plays robotics](https://www.anthropic.com/research/claude-plays-robotics) | 2026 | Research blog | — |
| [Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934v1) | 2026 | Paper · [Project](https://cleo.blog/) | — |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [ComDex: A Compositional Framework for Dexterity Learning from Offline Human Manipulation Videos](https://openreview.net/forum?id=l0BBYNeW4A) | 2026 | Paper | — |
| [CoRe: Combined Rewards with Vision-Language Model Feedback for Preference-Aligned Reinforcement Learning](https://proceedings.mlr.press/v306/ni26d.html) | 2026 | Paper | <a href="https://github.com/nihx9919/CoRe"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DexSim2Real: Foundation Model-Guided Sim-to-Real Transfer for Generalizable Dexterous Manipulation](https://arxiv.org/abs/2605.05241) | 2026 | Paper | — |
| [ELEVATE: Agentic Controller Acquisition from Task Failure for Quadrupedal Manipulation](https://arxiv.org/abs/2610.38388) | 2026 | Paper | — |
| [EmbodiedClaw: Conversational Workflow Execution for Embodied AI Development](https://arxiv.org/abs/2604.13800) | 2026 | Paper | — |
| [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) | 2026 | Paper | <a href="https://github.com/EmbodiedSWE/EmbodiedSWE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [EndoRSI: Physical-Evidence-Driven Recursive Improvement of Endoscopic Robot Policies](https://arxiv.org/abs/2610.13376) | 2026 | Paper | — |
| [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | 2026 | Paper | <a href="https://github.com/NVlabs/ENPIRE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EvoNav: Evolutionary Reward Function Design for Robot Navigation with Large Language Models](https://arxiv.org/abs/2605.11859) | 2026 | Paper | — |
| [Demo2Reward: From Demonstrations to Rewards: Test-Time Prompt Optimization for VLM Reward Models](https://arxiv.org/abs/2606.00083) | 2026 | Paper | — |
| [RoboCoach: From Digital to Physical: Digital Agents as Autonomous Coaches for Physical Intelligence](https://arxiv.org/abs/2601.21570) | 2026 | Paper | — |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction](https://arxiv.org/abs/2604.08664) | 2026 | Paper | — |
| [GigaWorld AutoResearch: GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch](https://arxiv.org/abs/2607.13960) | 2026 | Paper | — |
| [GR00T 2 AutoRL: GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) | 2026 | Technical report · [Project](https://research.nvidia.com/labs/gear/gr00t-2/) | — |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hermes Embodied: Self-Improving Robotics via Hermes Agent](https://github.com/bryercowan/hermes-embodied) | 2026 | Repository | <a href="https://github.com/bryercowan/hermes-embodied"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | 2026 | Paper | <a href="https://github.com/facebookresearch/Hyperagents"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Waddle: Introducing Waddle: Agents that Control Robots](https://waddlelabs.ai/research/introducing-waddle) | 2026 | Project / report | — |
| [Nautilus: From One Prompt to Plug-and-Play Robot Learning](https://arxiv.org/abs/2605.11665) | 2026 | Paper | — |
| [Nebius Physical AI](https://github.com/nebius/nebius-physical-ai) | 2026 | Software | <a href="https://github.com/nebius/nebius-physical-ai"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [IDM: Predict Before You Modify: Learning Improvement Dynamics for Self-Evolving Agents](https://arxiv.org/abs/2610.13991) | 2026 | Paper | — |
| [Prompt2Policy: Prompt-to-Policy: Agentic Engineering for Reinforcement Learning](https://github.com/krafton-ai/Prompt2Policy) | 2026 | Repository | <a href="https://github.com/krafton-ai/Prompt2Policy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RDA: Reward Design Agent for Reinforcement Learning](https://arxiv.org/abs/2606.01672) | 2026 | Paper | — |
| [Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation](https://arxiv.org/abs/2611.31098) | 2026 | Paper · [Project](https://real2worlds2real.github.io/) | <a href="https://github.com/real2worlds2real/real2worlds2real"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies](https://arxiv.org/abs/2606.09630) | 2026 | Paper | — |
| [ResearchBoost: ResearchBoost-Agent: An autonomous agent that profiles, optimizes, and validates AI training code](https://github.com/DAGroup-PKU/ResearchBoost-Agent) | 2026 | Repository | <a href="https://github.com/DAGroup-PKU/ResearchBoost-Agent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RE-GoT: Reward Evolution with Graph-of-Thoughts: A Bi-Level Language Model Framework for Reinforcement Learning](https://doi.org/10.1109/icra57385.2026.11696350) | 2026 | Paper | — |
| [RLE-Bench: A Qualifying Exam for Coding Agents as Robot Learning Engineers](https://arxiv.org/abs/2609.34210) | 2026 | Paper | <a href="https://github.com/RLE-Bench/RLE-Bench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboLineage: Agent-Native Data Lifecycle Governance Across Robot Policy Iterations](https://arxiv.org/abs/2606.22142) | 2026 | Paper | <a href="https://github.com/robolineage/robolineage"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [robot-autoresearch](https://github.com/AlmondGod/robotics-autoresearch) | 2026 | Repository | <a href="https://github.com/AlmondGod/robotics-autoresearch"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Paper | [Code pending release](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation](https://arxiv.org/abs/2609.32698) | 2026 | Paper | — |
| [SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning](https://arxiv.org/abs/2605.09423) | 2026 | Paper | — |
| [SUN: Agentic Robot Policy Learning with Persistent Task Programs](https://arxiv.org/abs/2608.31167) | 2026 | Paper | — |
| [TacHarness: Agentic Infrastructure for Continually Improving Visuotactile Robot Policies](https://openreview.net/forum?id=V8hQBmyydD) | 2026 | Paper | — |
| [RQGM: The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) | 2026 | Paper | — |
| [VeriFine: Scaling Verification for Self-Improvement in Embodied Reasoning](https://arxiv.org/abs/2610.08761) | 2026 | Paper | — |
| [Robotics Weight Editing: We Asked Opus-5.5 to Edit π0.5’s Weights. AutoResearch Made It Happen.](https://cuzyoung.github.io/robotics-weight-editing/en/) | 2026 | Technical blog | — |
| [IKER: A Real-to-Sim-to-Real Approach to Robotic Manipulation with VLM-Generated Iterative Keypoint Rewards](https://arxiv.org/abs/2502.08643) | 2025 | Paper · [Project](https://iker-robot.github.io/) | <a href="https://github.com/shivanshpatel35/IKER"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Atomic Skill Library: An Atomic Skill Library Construction Method for Data-Efficient Embodied Manipulation](https://arxiv.org/abs/2501.15068) | 2025 | Paper | — |
| [AnyTask: an Automated Task and Data Generation Framework for Advancing Sim-to-Real Policy Learning](https://arxiv.org/abs/2512.17853) | 2025 | Paper | — |
| [AURA (Zhu): AURA: Autonomous Upskilling with Retrieval-Augmented Agents](https://arxiv.org/abs/2506.02507) | 2025 | Paper | — |
| [CRAFT: Coaching Reinforcement Learning Autonomously using Foundation Models for Multi-Robot Coordination Tasks](https://arxiv.org/abs/2509.14380) | 2025 | Paper | — |
| [DAAG: Diffusion Augmented Agents: A Framework for Efficient Exploration and Transfer Learning](https://proceedings.mlr.press/v274/palo25a.html) | 2025 | Paper | — |
| [ELEMENTAL: Interactive Learning from Demonstrations and Vision-Language Models for Reward Design in Robotics](https://proceedings.mlr.press/v267/chen25at.html) | 2025 | Paper | — |
| [GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs](https://proceedings.mlr.press/v270/hua25a.html) | 2025 | Paper | <a href="https://github.com/GenSim2/GenSim2"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AutoAsk: Grounding Multimodal LLMs to Embodied Agents that Ask for Help with Reinforcement Learning](https://arxiv.org/abs/2504.00907) | 2025 | Paper | — |
| [LAMARL: LLM-Aided Multi-Agent Reinforcement Learning for Cooperative Policy Generation](https://arxiv.org/html/2506.01538) | 2025 | Paper · [Project](https://windylab.github.io/LAMARL/) | — |
| [LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models](https://arxiv.org/abs/2501.05057) | 2025 | Paper | — |
| [Reflective Adaptation: Reflection-Based Task Adaptation for Self-Improving VLA](https://arxiv.org/abs/2510.12710) | 2025 | Paper | — |
| [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | 2025 | Paper | — |
| [Dexterity Scaffolding: Scaffolding Dexterous Manipulation with Vision-Language Models](https://arxiv.org/abs/2506.19212) | 2025 | Paper | — |
| [STRIDE: Automating Reward Design, Deep Reinforcement Learning Training and Feedback Optimization in Humanoid Robotics Locomotion](https://arxiv.org/abs/2502.04692) | 2025 | Paper | — |
| [ARCHIE: Towards Autonomous Reinforcement Learning for Real-World Robotic Manipulation with Large Language Models](https://arxiv.org/abs/2503.04280) | 2025 | Paper | <a href="https://github.com/turcato-niccolo/towardsARL"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [CARD: A Large Language Model-Driven Reward Design Framework via Dynamic Feedback for Reinforcement Learning](https://arxiv.org/abs/2410.14660) | 2024 | Paper | — |
| [Agentic Skill Discovery](https://arxiv.org/abs/2405.15019) | 2024 | Paper | <a href="https://github.com/xf-zhao/Agentic-Skill-Discovery"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Code as Reward: Empowering Reinforcement Learning with VLMs](https://proceedings.mlr.press/v235/venuto24a.html) | 2024 | Paper | — |
| [CurricuLLM: Automatic Task Curricula Design for Learning Complex Robot Skills using Large Language Models](https://arxiv.org/abs/2409.18382) | 2024 | Paper | <a href="https://github.com/labicon/CurricuLLM"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [DrEureka: Language Model Guided Sim-To-Real Transfer](https://doi.org/10.15607/rss.2024.xx.094) | 2024 | Paper | <a href="https://github.com/eureka-research/DrEureka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Eurekaverse: Environment Curriculum Generation via Large Language Models](https://arxiv.org/abs/2411.01775) | 2024 | Paper | <a href="https://github.com/eureka-research/eurekaverse"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Game On: Towards Language Models as RL Experimenters](https://arxiv.org/abs/2409.03402) | 2024 | Paper | — |
| [LGDRL: Large Language Model guided Deep Reinforcement Learning for Decision Making in Autonomous Driving](https://arxiv.org/abs/2412.18511) | 2024 | Paper | — |
| [Self-Alignment: Learning Reward for Robot Skills Using Large Language Models via Self-Alignment](https://proceedings.mlr.press/v235/zeng24d.html) | 2024 | Paper | — |
| [LLM Locomotion Design: Leveraging large language models for comprehensive locomotion control in humanoid robots design](https://doi.org/10.1016/j.birob.2024.100187) | 2024 | Paper | — |
| [Plan-Seq-Learn: Language Model Guided RL for Solving Long Horizon Robotics Tasks](https://arxiv.org/abs/2405.01534) | 2024 | Paper | <a href="https://github.com/mihdalal/planseqlearn"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [REvolve (2024): REvolve: Reward Evolution with Large Language Models using Human Feedback](https://arxiv.org/abs/2406.01309) | 2024 | Paper | <a href="https://github.com/RishiHazra/Revolve"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://proceedings.mlr.press/v235/wang24cc.html) | 2024 | Paper | <a href="https://github.com/Genesis-Embodied-AI/RoboGen"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SDS: SDS – See it, Do it, Sorted: Quadruped Skill Synthesis from Single Video Demonstration](https://arxiv.org/abs/2410.11571) | 2024 | Paper | <a href="https://github.com/RPL-CS-UCL/SDS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Video2Reward: Generating Reward Function from Videos for Legged Robot Behavior Learning](https://doi.org/10.3233/faia241014) | 2024 | Paper | — |
| [BOSS: Bootstrap Your Own Skills: Learning to Solve New Tasks with Large Language Model Guidance](https://proceedings.mlr.press/v229/zhang23a.html) | 2023 | Paper | — |
| [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) | 2023 | Paper | <a href="https://github.com/eureka-research/Eureka"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gen2Sim: Scaling up Robot Learning in Simulation with Generative Models](https://arxiv.org/abs/2310.18308) | 2023 | Paper | <a href="https://github.com/pushkalkatara/Gen2Sim"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LARG²: LARG, Language-based Automatic Reward and Goal Generation](https://arxiv.org/abs/2306.10985) | 2023 | Paper | — |
| [Self-Refined LLM: Self-Refined Large Language Model as Automated Reward Function Designer for Deep Reinforcement Learning in Robotics](https://arxiv.org/abs/2309.06687) | 2023 | Paper | — |
| [Text2Reward: Reward Shaping with Language Models for Reinforcement Learning](https://arxiv.org/abs/2309.11489) | 2023 | Paper | <a href="https://github.com/xlang-ai/text2reward"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="infrastructure-evaluation"></a>

## Infrastructure / Evaluation

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control](https://arxiv.org/abs/2611.26613) | 2026 | Paper · [Project](https://adu2021.github.io/blog/AgentRoboCritic/) | <a href="https://github.com/cxcscmu/AgentRoboCritic"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ARS: Agentic Reward System for Robot Learning](https://arxiv.org/abs/2609.34484) | 2026 | Paper | <a href="https://github.com/midea-ai/ars"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation](https://arxiv.org/abs/2609.24563) | 2026 | Paper | — |
| [Autoresearch Gym](https://github.com/gabec-slop/autoresearch-gym) | 2026 | Repository | <a href="https://github.com/gabec-slop/autoresearch-gym"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [autoresearch-robotics: Autonomous Robotics Research with Simulation Feedback](https://github.com/jellyheadandrew/autoresearch-robotics/tree/ff30cc481af9343b9c96f448b5ed72b75bfcd562) | 2026 | Repository | <a href="https://github.com/jellyheadandrew/autoresearch-robotics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BenchMend: Agent-Guided Instruction Repair for Robotics Benchmarks](https://tianqi-zh.github.io/BenchMend/) | 2026 | Project / report | — |
| [Poker / Research Replication: Chapter 2: Towards an agent-native CERN of AI robotics](https://pokeandwiggle.com/blog/agent-native-cern-of-ai-robotics) | 2026 | Technical report · [Project](https://pokeandwiggle.com/) · [Replication results](https://pokeandwiggle.com/research-replication) | — |
| [Robo-COP: Co-Evolving Robot Orchestrators and Policies through Deployment](https://arxiv.org/abs/2610.09228) | 2026 | Paper | — |
| [CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes](https://arxiv.org/abs/2609.36024) | 2026 | Paper | — |
| [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | 2026 | Paper · [Project](https://bbbbhua1.github.io/e2RUA-page/) | <a href="https://github.com/roboquiz/roboquiz"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Embodied-BenchForge: A Closed-Loop Agentic Workflow for Embodied Benchmark Construction](https://arxiv.org/abs/2609.13082) | 2026 | Paper | — |
| [EmbodiedClaw: Conversational Workflow Execution for Embodied AI Development](https://arxiv.org/abs/2604.13800) | 2026 | Paper | — |
| [EmbodiedExploreGym: Completing Embodied Tasks through Exploration, Interaction, and Memory](https://arxiv.org/abs/2611.36464) | 2026 | Paper | <a href="https://github.com/NJU-LINK/EmbodiedExploreGym"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation](https://arxiv.org/abs/2609.38905) | 2026 | Paper | — |
| [EmbodiSafety: Benchmarking Risk Understanding and Response in Embodied AI](https://arxiv.org/abs/2611.33054) | 2026 | Paper · [Project](https://embodisafety.github.io/) | <a href="https://github.com/embodisafety/embodiSafety"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | 2026 | Paper | <a href="https://github.com/NVlabs/ENPIRE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HALTER: From Rollout to Reset: A Graph-Based Harness for Autonomous Long-Horizon Manipulation Evaluation](https://arxiv.org/abs/2609.19413) | 2026 | Paper | — |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HHH Robots: Helpful, Honest, and Harmless Robots](https://alignment.anthropic.com/2026/hhh-robots/) | 2026 | Evaluation report | — |
| [Hermes Embodied: Self-Improving Robotics via Hermes Agent](https://github.com/bryercowan/hermes-embodied) | 2026 | Repository | <a href="https://github.com/bryercowan/hermes-embodied"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ManipEvalAgent: Promptable and Efficient Evaluation Framework for Robotic Manipulation Policies](https://proceedings.iclr.cc/paper_files/paper/2026/file/8833c8aa10542d24d693bbaf6a4598f5-Paper-Conference.pdf) | 2026 | Paper | — |
| [ManipScope: A Diagnostic Benchmark for Instruction Following and Generalization in Robotic Manipulation](https://embodied-ai-research.github.io/ManipScope_webpage/) | 2026 | Paper · [Project](https://embodied-ai-research.github.io/ManipScope_webpage/) | <a href="https://github.com/USTC-AIR-Lab/ManiScope"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MEMENTO: Memory-Guided Memetic Code-as-Policy Evolution](https://arxiv.org/abs/2607.22832) | 2026 | Paper | <a href="https://github.com/sygkounas/MEMENTO"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation](https://arxiv.org/abs/2611.26444) | 2026 | Paper · [Project](https://mind2act-world.com/) | <a href="https://github.com/Mind2Act/Mind2Act_World"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Nautilus: From One Prompt to Plug-and-Play Robot Learning](https://arxiv.org/abs/2605.11665) | 2026 | Paper | — |
| [PhysicalHarm: Safety Testing of Foundation Models for Robotics](https://arxiv.org/abs/2612.10080) | 2026 | Paper · [Project](https://physicalharm.pages.dev/) | — |
| [PRISM: Planning and Reasoning with Intent in Simulated Embodied Environments](https://arxiv.org/abs/2605.11534) | 2026 | Paper | — |
| [R2S-Eval: Robot Evaluation with Real-to-Sim Calibration via Vision-Language Models](https://arxiv.org/abs/2609.03276) | 2026 | Paper · [Project](https://r2s-eval.github.io/) | — |
| [RoboCommons: Open, Evolving Evaluation for Generalist Robot Policies](https://robo-commons.github.io/) | 2026 | Paper | <a href="https://github.com/robo-commons/robocommons"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboLineage: Agent-Native Data Lifecycle Governance Across Robot Policy Iterations](https://arxiv.org/abs/2606.22142) | 2026 | Paper | <a href="https://github.com/robolineage/robolineage"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [robot-autoresearch](https://github.com/AlmondGod/robotics-autoresearch) | 2026 | Repository | <a href="https://github.com/AlmondGod/robotics-autoresearch"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotArena Infinity: RobotArena ∞: Scalable Robot Benchmarking via Real-to-Sim Translation](https://arxiv.org/abs/2510.23571) | 2026 | Paper · [Project](https://robotarenainf.github.io/) | <a href="https://github.com/offjangir/RobotArena"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RobotArena∞ 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring](https://arxiv.org/abs/2612.15479) | 2026 | Paper · [Project](https://robotarena360.github.io/) | — |
| [RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments](https://arxiv.org/abs/2611.31002) | 2026 | Paper · [Project](https://lab.einsia.ai/robo-universe/) | <a href="https://github.com/Einsia/RoboUniverse-10K"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes](https://proceedings.mlr.press/v306/pfaff26a.html) | 2026 | Paper | <a href="https://github.com/nepfaff/scenesmith"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SET: Six Easy Tasks](https://robocurve.org/blog/six-easy-tasks/) | 2026 | Technical report · [Run records](https://robocurve.org/all-runs/) | — |
| [TacHarness: Agentic Infrastructure for Continually Improving Visuotactile Robot Policies](https://openreview.net/forum?id=V8hQBmyydD) | 2026 | Paper | — |
| [DESPITE: Using large language models for embodied planning introduces systematic safety risks](https://arxiv.org/abs/2604.18463) | 2026 | Paper · [Project](https://despite-safety.github.io/) | <a href="https://github.com/taozhang1004/DESPITE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [vla-eval: A Unified Evaluation Harness for Vision-Language-Action Models](https://arxiv.org/abs/2603.13966) | 2026 | Paper | <a href="https://github.com/allenai/vla-evaluation-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [MEMENTO-Personal: Embodied Agents Meet Personalization: Investigating Challenges and Solutions Through the Lens of Memory Utilization](https://arxiv.org/abs/2505.16348) | 2025 | Paper · [Project](https://connoriginal.github.io/MEMENTO) | <a href="https://github.com/Connoriginal/MEMENTO"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [ASIMOV: Generating Robot Constitutions & Benchmarks for Semantic Safety](https://proceedings.mlr.press/v305/sermanet25a.html) | 2025 | Paper · [Project](https://asimov-benchmark.github.io/v1/) | <a href="https://github.com/asimov-benchmark/code"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [HomeSafeBench: Benchmarking Embodied Vision-Language Models in Free-Exploration Home Safety Inspection](https://arxiv.org/abs/2509.23690) | 2025 | Paper | <a href="https://github.com/BITHLP/HomeSafeBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SafeMind: Benchmarking and Mitigating Safety Risks in Embodied LLM Agents](https://arxiv.org/abs/2509.25885) | 2025 | Paper | — |
| [SENTINEL-Formal: SENTINEL: A Multi-Level Formal Framework for Safety Evaluation of Foundation Model-based Embodied Agents](https://arxiv.org/abs/2510.12985) | 2025 | Paper | — |
| [EARBench: Towards Evaluating Physical Risk Awareness for Task Planning of Foundation Model-based Embodied AI Agents](https://arxiv.org/abs/2408.04449) | 2024 | Paper · [Project](https://github.com/zihao-ai/EARBench) | <a href="https://github.com/zihao-ai/EARBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Critical Scenario Testing: Exploring Critical Testing Scenarios for Decision-Making Policies: An LLM Approach](https://arxiv.org/abs/2412.06684) | 2024 | Paper | — |
| [RoboPAIR: Jailbreaking LLM-Controlled Robots](https://arxiv.org/abs/2410.13691) | 2024 | Paper · [Project](https://robopair.org/) | <a href="https://github.com/arobey1/robopair"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents](https://arxiv.org/abs/2412.13178) | 2024 | Paper · [Project](https://safeagentbench.github.io/) | <a href="https://github.com/shengyin1224/SafeAgentBench"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

<a id="infrastructure-diagnosis"></a>

## Infrastructure / Diagnosis

| Work | Year | Source | Code |
| --- | --- | --- | --- |
| [ATP-VPDSG: Adaptive Task Planning for Long-Horizon Robotic Manipulation Based on Video Priors and Dynamic Scene Graphs](https://doi.org/10.3390/s26175595) | 2026 | Paper | — |
| [AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents](https://arxiv.org/abs/2610.20474) | 2026 | Paper | — |
| [Agent-Driven RL: Agent-Driven Autonomous Reinforcement Learning Research: Iterative Policy Improvement for Quadruped Locomotion](https://arxiv.org/abs/2603.27416) | 2026 | Paper | — |
| [Agent-Guided RL: Agent-Guided Reinforcement Learning for Robot Policy Improvement](https://openreview.net/forum?id=Necql1OWWV) | 2026 | Paper | — |
| [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://xinyuezhu.com/agentic-data-curation/paper.pdf) | 2026 | Paper · [Project](https://xinyuezhu.com/agentic-data-curation/) · [Demonstrations](https://huggingface.co/datasets/xinyue-zhu/agentic-data-curation-demos) · [Policy checkpoints](https://huggingface.co/xinyue-zhu/agentic-data-curation) | <a href="https://github.com/XinyueZhuXY/agentic-data-curation"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies](https://arxiv.org/abs/2610.10479) | 2026 | Paper | — |
| [AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control](https://arxiv.org/abs/2611.26613) | 2026 | Paper · [Project](https://adu2021.github.io/blog/AgentRoboCritic/) | <a href="https://github.com/cxcscmu/AgentRoboCritic"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [autoresearch-robotics: Autonomous Robotics Research with Simulation Feedback](https://github.com/jellyheadandrew/autoresearch-robotics/tree/ff30cc481af9343b9c96f448b5ed72b75bfcd562) | 2026 | Repository | <a href="https://github.com/jellyheadandrew/autoresearch-robotics"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [BenchMend: Agent-Guided Instruction Repair for Robotics Benchmarks](https://tianqi-zh.github.io/BenchMend/) | 2026 | Project / report | — |
| [CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes](https://arxiv.org/abs/2609.36024) | 2026 | Paper | — |
| [D&A Feedback: D&A: Decoupling Description and Assessment Enables VLMs as Zero-Shot Robotic Reward Models](https://arxiv.org/abs/2611.03622) | 2026 | Paper · [Project](https://weirdlabuw.github.io/dna/) | <a href="https://github.com/memmelma/dna"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [D-World: An Explicit World-Language-Action Model with Recursive Self-Improvement under Dual Control](https://arxiv.org/abs/2610.17114) | 2026 | Paper | — |
| [EnactOpt: Diagnosis-Guided Harness Evolution for Embodied Agents](https://arxiv.org/abs/2610.14977) | 2026 | Paper | — |
| [EndoRSI: Physical-Evidence-Driven Recursive Improvement of Endoscopic Robot Policies](https://arxiv.org/abs/2610.13376) | 2026 | Paper | — |
| [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | 2026 | Paper | <a href="https://github.com/NVlabs/ENPIRE"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [FLARE (2026): FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation](https://arxiv.org/abs/2608.26645v1) | 2026 | Paper | — |
| [Fly-by-Code: Embodied Coding Agents for Aerial Manipulation with Active Visual and Physical Feedback](https://arxiv.org/abs/2610.12549) | 2026 | Paper · [Project](https://fly-by-code.github.io/) | — |
| [FRAMES: Failure Recovery And Monitoring of Embodied Skills for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.22538) | 2026 | Paper | — |
| [RoboCoach: From Digital to Physical: Digital Agents as Autonomous Coaches for Physical Intelligence](https://arxiv.org/abs/2601.21570) | 2026 | Paper | — |
| [SERA: From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation](https://arxiv.org/abs/2610.29560) | 2026 | Paper | <a href="https://github.com/StevenKKXS/SERA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Gemini 4 Argon: Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/) | 2026 | Project / report | — |
| [HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning](https://arxiv.org/abs/2606.08610) | 2026 | Paper | <a href="https://github.com/supersglzc/harbor-rl"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [Dream2Fix: Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | 2026 | Paper | — |
| [GLIDE: Learning Beyond What Humans Can Demonstrate](https://arxiv.org/abs/2609.24996) | 2026 | Paper | — |
| [Recursia: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | <a href="https://github.com/cocacola-lab/Recursia"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995) | 2026 | Paper | — |
| [RAPT: Model-Predictive Out-of-Distribution Detection and Failure Diagnosis for Sim-to-Real Humanoid Deployment](https://arxiv.org/html/2602.01515) | 2026 | Paper · [Project](https://humphreymunn.github.io/RAPT/) | <a href="https://github.com/humphreymunn/RAPT"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RE-0: Verified Recursive Improvement of Embodied Code-as-Policy Agents through Local On-Policy Distillation](https://arxiv.org/abs/2609.32416) | 2026 | Paper | — |
| [ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies](https://arxiv.org/abs/2606.09630) | 2026 | Paper | — |
| [Local Recovery: Recursive Self-Improvement of Visuomotor Policies through Local Recovery Supervision](https://arxiv.org/abs/2610.05151) | 2026 | Paper | — |
| [RoboDiag Harness](https://github.com/YueBit/robodiag-harness) | 2026 | Repository | <a href="https://github.com/YueBit/robodiag-harness"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboDoctor: Training-Free Recursive Self-Improvement for Robot Policies](https://arxiv.org/abs/2610.35604) | 2026 | Paper | <a href="https://github.com/THUSI-Lab/RoboDoctor"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboLineage: Agent-Native Data Lifecycle Governance Across Robot Policy Iterations](https://arxiv.org/abs/2606.22142) | 2026 | Paper | <a href="https://github.com/robolineage/robolineage"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks](https://arxiv.org/abs/2610.18835) | 2026 | Paper | <a href="https://github.com/robosimstudio/robosimstudio"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VAP-TAMP: Robot Planning and Situation Handling with Active Perception](https://arxiv.org/abs/2604.26988v1) | 2026 | Paper · [Project](https://vap-tamp.github.io/vap-tamp/) | — |
| [SPINE (2026): SPINE: Bridging the Cyber-Physical Gap with Agentic AI](https://arxiv.org/abs/2607.13049) | 2026 | Paper | — |
| [A²-MEAS: Toward the Era of Agentic Embodied Intelligence](https://arxiv.org/abs/2611.09124) | 2026 | Paper · [Project](https://a2-meas.github.io/) | <a href="https://github.com/AutoLab-SAI-SJTU/A2MEAS"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VLM-DEWM: Dynamic External World Model for Verifiable and Resilient Vision-Language Planning in Manufacturing](https://arxiv.org/abs/2602.15549) | 2026 | Paper | — |
| [AURA (Buchholz): A Collaborative Reasoning Framework for Anomaly Diagnostics in Underwater Robotics](https://arxiv.org/abs/2511.03075) | 2025 | Paper | — |
| [Unified Failure Handling: A Unified Framework for Real-Time Failure Handling in Robotics Using Vision-Language Models, Reactive Planner and Behavior Trees](https://arxiv.org/abs/2503.15202) | 2025 | Paper | — |
| [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://arxiv.org/abs/2412.04455) | 2025 | Paper · [Project](https://zhoues.github.io/Code-as-Monitor) | — |
| [ViFailback: Diagnose, Correct, and Learn from Manipulation Failures via Visual Symbols](https://arxiv.org/abs/2512.02787) | 2025 | Paper · [Project](https://x1nyuzhou.github.io/vifailback.github.io/) | <a href="https://github.com/x1nyuzhou/ViFailback"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [UROSA: Distributed AI Agents for Cognitive Underwater Robot Autonomy](https://arxiv.org/abs/2507.23735) | 2025 | Paper · [Project](https://markusbuchholz.github.io/urosa.html) | <a href="https://github.com/markusbuchholz/urosa_underwater_autonomy"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RAIDER: Tool-Equipped Large Language Model Agent for Robotic Action Issue Detection, Explanation and Recovery](https://arxiv.org/abs/2503.17703) | 2025 | Paper · [Project](https://eurecat.github.io/raider-llmagent/) | — |
| [Reflective Adaptation: Reflection-Based Task Adaptation for Self-Improving VLA](https://arxiv.org/abs/2510.12710) | 2025 | Paper | — |
| [RoboFAC: A Comprehensive Framework for Robotic Failure Analysis and Correction](https://arxiv.org/abs/2505.12224) | 2025 | Paper | <a href="https://github.com/MINT-SJTU/RoboFAC"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [RoboPearls: Editable Video Simulation for Robot Manipulation](https://arxiv.org/abs/2506.22756) | 2025 | Paper · [Project](https://tangtaogo.github.io/RoboPearls/) | — |
| [ROS Help Desk: GenAI Powered, User-Centric Framework for ROS Error Diagnosis and Debugging](https://arxiv.org/abs/2507.07846) | 2025 | Paper | — |
| [ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](https://arxiv.org/abs/2509.24219) | 2025 | Paper | <a href="https://github.com/PanasonicConnect/vireskill"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation](https://arxiv.org/abs/2410.00371) | 2024 | Paper | <a href="https://github.com/NVlabs/AHA"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [LASP: Language-Augmented Symbolic Planner for Open-World Task Planning](https://arxiv.org/abs/2407.09792) | 2024 | Paper | — |
| [LLM2Swarm: Robot Swarms that Responsively Reason, Plan, and Collaborate through LLMs](https://arxiv.org/html/2410.11387) | 2024 | Paper | <a href="https://github.com/Pold87/LLM2Swarm"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [VideoAgent: Self-Improving Video Generation](https://arxiv.org/abs/2410.10076) | 2024 | Paper | <a href="https://github.com/Video-as-Agent/VideoAgent"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |
| [REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction](https://proceedings.mlr.press/v229/liu23g.html) | 2023 | Paper | <a href="https://github.com/real-stanford/reflect"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a> |

## Supporting references

- [Agentic LongLive](https://arxiv.org/abs/2611.34907) — In robot video simulation, the memory agent selects reference images from earlier generated segments to preserve object appearance and location under scripted instructions. Evaluation measures visual consistency when an object returns to view.
- [AgentReconArena](https://arxiv.org/abs/2612.15179) — Supporting benchmark for VLM agents that reconstruct editable indoor scenes from real ScanNet++ captures. It evaluates geometry, object matching, layout, visual fidelity, and passive stability of matched objects. It does not evaluate robot interaction or downstream policy performance.
- [CheckVLA](https://arxiv.org/abs/2607.26789) — A supporting RoboCasa365 simulation comparator: a frozen action-conditioned predictor and a calibrated deterministic threshold trigger latency-aware suffix repair. The first false-intervention calibration applies to exchangeable nominal-success episodes, not repeated interventions or shifted hardware.
- [ClothDojo](https://arxiv.org/abs/2611.01190) · [Code](https://github.com/clothdojo/clothdojo.github.io) — A garment manipulation simulation and data-generation resource. A fine-tuned VLA uses NOCS observations to generate trajectories that are filtered by task-specific success criteria and re-rendered as RGB; these fixed policy and filtering stages do not establish agent-directed workflow decisions.
- [Embodied Analysis](https://embodiedanalysis.com/articles/action-model-eval-method) — Human judges compare paired execution videos by progress and efficiency. Published simulation results aggregate pairwise preferences into Elo scores.
- [FoosBench](https://arxiv.org/abs/2612.15836) — Supporting real-robot foosball benchmark with a responsive opponent and dynamic timing, not a new taxonomy configuration by itself.
- [GroundedPlanBench](https://icra2026-rigorous-perception.github.io/pdf/jung2026b.pdf) — Models produce spatially grounded action plans that are compared with annotated references. The benchmark supplies evidence about planning outputs.
- [hiBench](https://github.com/humanoidintelligence/hiBench) · [Code](https://github.com/humanoidintelligence/hiBench) — A supporting evaluation harness for episode-level agents and stepwise policies. It applies each suite’s existing protocol and verdict, keeps agent self-reports out of scoring, and stops commands after termination. Not a demonstrated agentic evaluator; the early release has no model baselines.
- [LIBERO-RECOVER](https://arxiv.org/abs/2609.05178) — Supporting recovery benchmark using supplied failure states from simulated rollouts. Evaluates whether the policy resumes and completes the task, not whether a deployed agent autonomously detects the failure.
- [MobileH2R](https://arxiv.org/abs/2501.04595) — GPT-4 selects activities and postures for synthesizing human motion in the handover dataset (Appendix A.1).
- [PhysLoop](https://arxiv.org/abs/2611.16748) — Related work on generating and repairing physically plausible videos, including manipulation scenes. The documented update target is video generation.
- [REPAIR-Bench](https://arxiv.org/abs/2606.29937) — Supporting HRI benchmark for identifying failures and predicting human preferences among recovery strategies from recorded trials. A preference prediction is not an executed recovery.
- [RoboFinals RL-Env](https://lightwheel.ai/robofinals-rl-env) — Lightwheel describes agents extracting task structure from human demonstrations and constructing, calibrating and assembling robot simulation environments, with expert review at each stage. The public description leaves the foundation-model configuration and agent implementation unspecified.
- [RoboPRO Benchmark](https://arxiv.org/abs/2611.26971) · [Code](https://github.com/robopro-bench/RoboPRO) — Evaluates bimanual policies on 80 tasks under visual, language and object perturbations. Contact-force and object-displacement metrics capture unsafe interactions beyond task completion.
- [RoboRecover](https://arxiv.org/abs/2609.28952) — Supporting benchmark across simulated RoboTwin and LIBERO. Replays prefixes to reproduce deviation states and evaluates recovery under the original task goal, separately from autonomous failure detection.
- [RoboRSIBench](https://scalelab-evolve.github.io/roborsibench.github.io/) — Supporting benchmark for measuring whether skills retained from simulated practice transfer to downstream tasks. It separates zero-shot, direct practice, and prerequisite-only practice; freezes experience for each isolated exam attempt and uses independent host scoring. Public downstream transfer results cover EmbodiedEvo and RPent. Direct-practice results are available for only five tasks; the benchmark runtime and formal citation are not yet released on the project site.
- [Robot Daily Exam](https://arxiv.org/abs/2612.15352) — Supporting benchmark for extended simulated robot work: persistent workplace state and interactive users across successive days. Host-side physical verification is distinct from simulator-user judgments, which can overcount subtasks.
- [ROS MCP Server](https://github.com/robotmcp/ros-mcp-server) · [Code](https://github.com/robotmcp/ros-mcp-server) — The server exposes ROS interfaces to agents. An industrial gripper demonstration illustrates how an agent can use these interfaces to diagnose an anomaly.
- [RUABench](https://ruabench.github.io/) · [Code](https://github.com/RLinf/RUABench) — Supporting simulation benchmark for the effect of decision latency on dynamic robot manipulation. It compares paused-world offline inference with three online physics clocks using matched layouts and simulation-time deadlines. The 73 task configurations span four embodiments; scoring distinguishes binary success, graded progress, and anytime progress. The source release is available and the technical report is still in preparation.
- [RUABoard](https://github.com/Agentic-Intelligence-Lab/ruaboard) · [Code](https://github.com/Agentic-Intelligence-Lab/ruaboard) — TensorBoard-based logging and visualization for Robot-Use Agents. Aligns visual observations, model responses, actions, execution feedback and model/execution timing in live and recorded episodes. The dashboard observes the loop; it does not direct motion or independently judge success.
- [SimuGuard](https://arxiv.org/abs/2610.41857) · [Code](https://github.com/simuguard/simuguard) — Diagnosis and evaluation context. Physics-step records, deterministic contact checks and replay help distinguish simulator artifacts from policy failures.
- [Skydive in Robotics](https://619lyz.github.io/skydive-in-robotics/) · [Code](https://github.com/619lyz/skydive-in-robotics) — Browser-based MuJoCo testbed for screen-only computer-use control of a simulated Franka Panda. Focus mode exposes two camera views and on-screen end-effector and gripper controls. The release provides the simulator and trial protocol, not published Skydive execution traces or systematic results. Custom scenes are not official LIBERO evaluations.
- [VABAR](https://arxiv.org/abs/2611.06881) · [Code](https://github.com/BerkeleyAutomation/VABAR) — An evaluation benchmark for agent-generated robot programs across six manipulation task classes with controlled variations. Shared skills, human-authored reference graphs and physical execution records support comparison and failure analysis.
- [XPolicyLab](https://arxiv.org/abs/2608.09892) · [Code](https://github.com/XPolicyLab/XPolicyLab) — XPolicyLab studies policy integration. A coding agent builds and audits adapters against an interface contract.

[Back to overview](../README.md)
