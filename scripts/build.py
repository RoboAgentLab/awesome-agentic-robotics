"""Render the reading lists from public bibliographic metadata (standard library only)."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PAPERS = json.loads((ROOT / "data/papers.json").read_text())
CATEGORIES = json.loads((ROOT / "data/categories.json").read_text())

INTRO = {
    "policy": """# Agent as Policy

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
""",
    "infrastructure": """# Agent as Infrastructure

[Home](../README.md) · [Policy](policy.md) · [Self-Evolver](self-evolver.md)

Agents build and coordinate robotics development workflows across **collection, training, and inference**. Collection includes environment generation and dataset construction; inference includes evaluation and diagnosis. Inclusion requires agent decisions about the workflow, not simply running a fixed script.

Evaluation resource: [LADDER](https://ladderrobotics.ai/) ([paper](https://arxiv.org/abs/2610.18053), [code](https://github.com/insait-institute/ladder)) benchmarks long-horizon robot manipulation. Its PSP-Agent configurations are listed under [Policy](policy.md).

Evaluation resource: [EmbodiedLab](https://hexafuture.ai/benchmarks/embodiedlab/) ([paper](https://arxiv.org/abs/2610.35385), [code](https://github.com/HexaFuture/EmbodiedLab)) benchmarks acting-to-know science experiments in a simulated robot laboratory. Its T0/T1 agent configurations are listed under [Policy](policy.md).

Evaluation resource: [WondayAI Embodied Intelligence Index (EII)](https://wondayai.com/blog/eii-preview/) aggregates RoboDojo and RoboTwin results from public leaderboards and author reports. It is not a uniform rerun; coverage and source confidence vary.

Evaluation resource: [HandsOn](https://llltttwww.github.io/HandsOn-website/) ([paper](https://arxiv.org/abs/2610.26765), [code](https://github.com/TsinghuaC3I/HandsOn)) benchmarks dexterous manipulation. Its GPT-6 baseline is listed under [Policy](policy.md); the public code covers the benchmark and evaluation stack, with the exact GPT runner unverified.
""",
    "self-evolver": """# Agent as Self-Evolver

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

"""
}

def section_file(category):
    if category == "Policy" or category.startswith("O"):
        return "policy"
    return "infrastructure" if category.startswith("Infrastructure") else "self-evolver"

def escape(text):
    return text.replace("|", r"\|").replace("\n", " ").replace("[", r"\[").replace("]", r"\]")

def render():
    files = {}
    ids = {p["id"] for p in PAPERS}
    assert len(ids) == len(PAPERS), "Duplicate bibliography identifiers"
    known = {g["name"] for g in CATEGORIES}
    for paper in PAPERS:
        assert paper["title"] and (bool(paper["categories"]) != bool(paper.get("supporting_list")))
        if paper.get("supporting_list"):
            assert paper["supporting_list"] in INTRO
        assert set(paper["categories"]) <= known
        assert set(paper.get("category_short_names", {})) <= set(paper["categories"])
        assert urlparse(paper["url"]).scheme == "https", paper["id"]
        if paper.get("code_url"):
            link = urlparse(paper["code_url"])
            assert link.scheme == "https" and link.netloc in {"github.com", "zenodo.org"}, paper["id"]
    for name, intro in INTRO.items():
        groups = [g for g in CATEGORIES if section_file(g["name"]) == name]
        text = intro
        text += "\n## Browse\n\n"
        text += "\n".join(f'- [{g["name"]}](#{g["id"]})' for g in groups) + "\n"
        for group in groups:
            entries = sorted(
                (p for p in PAPERS if group["name"] in p["categories"]),
                key=lambda p: (-(p["year"] or 0), p["title"].casefold())
            )
            text += f'\n<a id="{group["id"]}"></a>\n\n## {group["name"]}\n\n'
            if group["name"] == "Policy":
                text += "\nEntries with a documented execution category carry an A1, A2 or A3 label.\n\n"
            if group["name"].endswith("Successor AI R&D"):
                text += "These non-robotics works examine research-agent succession, automated research, and its evaluation. A key distinction is whether the updated model takes over later research decisions or remains the target of a fixed researcher.\n\n"
            text += "| Work | Year | Source | Code |\n| --- | --- | --- | --- |\n"
            for p in entries:
                code = f'<a href="{p["code_url"]}"><img src="../assets/github.svg" width="18" height="18" alt="GitHub" /></a>' if p.get("code_url") else "—"
                if p.get("code_url") and urlparse(p["code_url"]).netloc == "zenodo.org":
                    code = f'[Code archive]({p["code_url"]})'
                if p.get("code_status") == "pending_release" and p.get("repository_url"):
                    code = f'[Code pending release]({p["repository_url"]})'
                title = p["title"]
                short_name = p.get("category_short_names", {}).get(group["name"], p.get("short_name", ""))
                if short_name:
                    if title.casefold() == short_name.casefold():
                        title = short_name
                    elif title.casefold().startswith(short_name.casefold() + ":"):
                        title = short_name + title[len(short_name):]
                    else:
                        title = f"{short_name}: {title}"
                if group["name"] == "Policy" and p.get("execution_authority"):
                    title += f" [{p['execution_authority']}]"
                project = f' · [Project]({p["project_url"]})' if p.get("project_url") else ""
                for companion in p.get("companion_links", []):
                    project += f' · [{escape(companion["label"])}]({companion["url"]})'
                text += f'| [{escape(title)}]({p["url"]}) | {p["year"] or "—"} | {p["source_type"]}{project} | {code} |\n'
        supporting = sorted((p for p in PAPERS if p.get("supporting_list") == name),
                            key=lambda p: p["short_name"].casefold())
        if supporting:
            text += "\n## Supporting references\n\n"
            for p in supporting:
                text += f'- [{escape(p["short_name"])}]({p["url"]})'
                if p.get("code_url"):
                    text += f' · [Code]({p["code_url"]})'
                for companion in p.get("companion_links", []):
                    text += f' · [{escape(companion["label"])}]({companion["url"]})'
                if p.get("scope_note"):
                    text += f' — {p["scope_note"]}'
                text += "\n"
        files[f"docs/{name}.md"] = text + "\n[Back to overview](../README.md)\n"
    return files

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Check metadata and generated reading lists.")
    args = parser.parse_args()
    outputs = render()
    for relative, content in outputs.items():
        path = ROOT / relative
        if args.check:
            assert path.read_text() == content, f"Regenerate {relative}"
        else:
            path.write_text(content)
    print(f'{"Checked" if args.check else "Rendered"} {len(PAPERS)} sources, {len(CATEGORIES)} categories, {len(outputs)} reading lists.')
