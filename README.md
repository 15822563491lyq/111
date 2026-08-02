# Travel Photo Abstraction Skill

A Codex skill that analyzes a travel or everyday photograph as a visual system, then turns its most distinctive shapes, counts, positions, proportions, colors, directions, depth, and spatial rhythm into a sparse editorial abstraction.

The repository intentionally contains no photographs or generated example images. Users provide their own source photographs when running the skill.

## What it does

- inventories observable visual evidence before generation;
- maps each retained source fact to a minimal abstract mark;
- preserves spatial relationships, asymmetry, occlusion, count groups, and negative space;
- produces a restrained photo-plus-abstraction editorial study;
- avoids generic filters, decorative filler, and invented visual content.

## Requirements

- Codex with skill support;
- access to the built-in image generation/editing tool;
- a photograph that you have the right to use.

## Install

Download or clone this repository, then copy the `travel-photo-abstraction` folder into your Codex skills directory.

```bash
git clone https://github.com/Evianis/travel-photo-abstraction.git
```

Windows PowerShell:

```powershell
Copy-Item -Recurse ".\travel-photo-abstraction" "$env:USERPROFILE\.codex\skills\travel-photo-abstraction"
```

macOS or Linux:

```bash
cp -R ./travel-photo-abstraction ~/.codex/skills/travel-photo-abstraction
```

Start a new Codex task after installation so the skill can be discovered.

## Example prompt

```text
Use $travel-photo-abstraction to analyze my uploaded photograph. Map its most distinctive observable facts to minimal abstract marks, then generate a faithful photo-plus-abstraction editorial study.
```

中文示例：

```text
使用 $travel-photo-abstraction 分析我上传的照片。先把最有辨识度的视觉事实映射为极简抽象符号，再生成照片与抽象图形组合图。
```

## Repository contents

```text
travel-photo-abstraction/
├── SKILL.md
├── agents/openai.yaml
└── references/
    ├── analysis-method.md
    └── style-guide.md
```

## License

This project is source-available, not open source under the OSI definition. You may install and use an unmodified copy. Modification, derivative works, redistribution, republication, sublicensing, and resale are prohibited. See [LICENSE](LICENSE).

The license does not claim ownership of photographs supplied by users or of generated outputs. Rights in those materials remain subject to their respective owners and applicable platform terms.
