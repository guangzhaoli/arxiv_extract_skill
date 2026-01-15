# arXiv CS.CV 论文提取技能

一个用于提取和翻译 arXiv 计算机视觉论文的 Claude Code 技能。

[English Documentation](README.md)

## 概述

该技能可自动从 arXiv 计算机视觉（cs.CV）类别中提取指定日期的论文，使用 AI 将标题翻译成中文，并以结构化的 JSON 格式保存结果。

## 功能特点

- **自动论文提取**：从 arXiv cs.CV 类别获取论文
- **按日期筛选**：提取任意指定日期的论文
- **AI 驱动翻译**：使用 Claude 子代理将论文标题翻译成中文
- **结构化输出**：以清晰的 JSON 格式保存论文，包含中英文标题

## 安装

### 作为 Claude Code 技能安装

将此目录复制到 Claude Code 技能文件夹：

```bash
cp -r arxiv_extract_skill ~/.claude/skills/
```

### 独立脚本使用

提取脚本可以独立使用：

```bash
python scripts/extract_papers.py --day 25 --month Dec --year 2025
```

## 使用方法

### 通过 Claude Code 使用

直接让 Claude 提取 arXiv 论文：

```
提取2025年12月25日的arXiv cs.CV论文
```

或使用英文：

```
Extract arXiv CS.CV papers for December 25, 2025
```

### 命令行使用

```bash
# 基本用法
python scripts/extract_papers.py --day 25 --month Dec --year 2025

# 自定义输出路径
python scripts/extract_papers.py --day 25 --month Dec --year 2025 --output ~/my_papers/papers.json
```

### 参数说明

| 参数 | 描述 | 必填 | 默认值 |
|------|------|------|--------|
| `--day` | 日期（1-31） | 是 | - |
| `--month` | 月份（Jan, Feb, ..., Dec） | 是 | - |
| `--year` | 年份 | 否 | 2025 |
| `--output` | 自定义输出文件路径 | 否 | `~/paper_list/YYYY-MM-DD.json` |

## 输出格式

论文保存至 `~/paper_list/YYYY-MM-DD.json`：

```json
[
  {
    "id": "https://arxiv.org/abs/2512.21338",
    "title_en": "HiStream: Efficient High-Resolution Video Generation via Redundancy-Eliminated Streaming",
    "title_cn": "HiStream：通过消除冗余的流式传输实现高效高分辨率视频生成"
  }
]
```

## 工作流程

1. **下载**：获取 arXiv cs.CV 最近提交页面
2. **解析**：提取指定日期的论文 ID 和标题
3. **保存**：以 JSON 格式存储提取的论文
4. **翻译**：使用 Claude Task 子代理将标题翻译成中文

## 翻译规则

翻译时保留以下内容：

- **模型名称**：SAM, SAM2, NeRF, CLIP, Transformer, Mamba, Diffusion 等
- **缩写词**：VLM, LLM, 3D, 2D, 6DoF, MRI, CT, GAN, CNN, RNN 等
- **基准测试名称**：COCO, ImageNet, KITTI

## 文件结构

```
arxiv_extract_skill/
├── SKILL.md           # Claude Code 技能定义
├── examples.md        # 使用示例
├── scripts/
│   └── extract_papers.py  # 独立提取脚本
├── README.md          # 英文文档
└── readme_zh.md       # 本文件
```

## 系统要求

- Python 3.7+
- `curl`（用于下载 arXiv 页面）
- Claude Code（用于技能使用和翻译）

## 许可证

MIT 许可证
