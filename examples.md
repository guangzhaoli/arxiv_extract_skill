# arXiv Paper Extraction Examples

## Example 1: Extract papers for December 25, 2025

**User request:** "提取2025年12月25日的arXiv cs.CV论文"

**Steps:**
1. Download the page:
```bash
curl -s "https://arxiv.org/list/cs.CV/recent?skip=0&show=2000" -o /tmp/arxiv_cs_cv.html
```

2. Find the date section pattern: `<h3>Thu, 25 Dec 2025`

3. Extract papers and save to `~/paper_list/2025-12-25.json`

4. Use Task tool to translate:
```
Task(
  description="Translate arXiv paper titles to Chinese",
  subagent_type="general",
  prompt="Read ~/paper_list/2025-12-25.json and translate all title_en to title_cn..."
)
```

## Example 2: Using the helper script

```bash
python ~/.opencode/skill/arxiv_extract_skill/scripts/extract_papers.py --day 25 --month Dec --year 2025
# Output: ~/paper_list/2025-12-25.json
```

## Example 3: Custom output path

```bash
python ~/.opencode/skill/arxiv_extract_skill/scripts/extract_papers.py --day 24 --month Dec --year 2025 --output ~/my_papers/2025-12-24.json
```

## File Naming Convention

| Old Format | New Format |
|------------|------------|
| 25.json | 2025-12-25.json |
| 24.json | 2025-12-24.json |

Format: `YYYY-MM-DD.json` where:
- YYYY: 4-digit year (e.g., 2025)
- MM: 2-digit month with leading zero (01-12)
- DD: 2-digit day with leading zero (01-31)

## Translation via Task Subagent

**IMPORTANT:** Always use the Task tool with `subagent_type="general"` for translation.

Example Task invocation:
```python
# In your workflow, call the Task tool:
Task(
    description="Translate arXiv paper titles to Chinese",
    subagent_type="general",
    prompt="""
    Read the JSON file at ~/paper_list/2025-12-25.json containing arXiv paper metadata.
    
    For each paper, translate "title_en" to Chinese and update "title_cn".
    
    Translation rules:
    - Keep model names: SAM, SAM2, NeRF, CLIP, Transformer, Mamba, Diffusion
    - Keep acronyms: VLM, LLM, 3D, 2D, 6DoF, MRI, CT, GAN, CNN, RNN
    - Use Chinese colon：for titled papers
    
    Save updated JSON to the same file. Return count and 3-5 examples.
    """
)
```

## Translation Examples

| English | Chinese |
|---------|---------|
| HiStream: Efficient High-Resolution Video Generation via Redundancy-Eliminated Streaming | HiStream：通过消除冗余的流式传输实现高效高分辨率视频生成 |
| Fast SAM2 with Text-Driven Token Pruning | 基于文本驱动Token剪枝的快速SAM2 |
| 3D Visual Grounding | 3D视觉定位 |
| Vision-Language Models | 视觉语言模型 |
| Semantic Segmentation | 语义分割 |
| Object Detection | 目标检测 |
| Image Generation | 图像生成 |
| Video Editing | 视频编辑 |
| Neural Rendering | 神经渲染 |
| Point Cloud | 点云 |
| Depth Estimation | 深度估计 |
| Human Pose Estimation | 人体姿态估计 |
| Face Recognition | 人脸识别 |
| Medical Image | 医学图像 |

## Common Technical Terms (Keep in English/Original)

- Model names: SAM, SAM2, CLIP, DINO, NeRF, Mamba, Transformer, ResNet, ViT
- Acronyms: VLM, LLM, 3D, 2D, 6DoF, MRI, CT, RGB, LiDAR, GPR
- Benchmarks: COCO, ImageNet, KITTI
- Frameworks: PyTorch, TensorFlow
