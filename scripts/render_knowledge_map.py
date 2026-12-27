"""Render a step-by-step technical roadmap as matching SVG and PNG.

Run from the repository root: python scripts/render_knowledge_map.py
Requires Pillow and a Chinese font. No network requests or browser automation.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
from html import escape
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1280, 1680
INK, MUTED, LINE = '#172d47', '#52637a', '#dbe4ee'


def find_font(explicit, bold=False):
    if explicit:
        path = Path(explicit)
        if not path.is_file():
            raise FileNotFoundError('The specified font does not exist')
        return path
    windows_fonts = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
    candidates = [
        windows_fonts / ('msyhbd.ttc' if bold else 'msyh.ttc'),
        Path('/usr/share/fonts/opentype/noto') /
        ('NotoSansCJK-Bold.ttc' if bold else 'NotoSansCJK-Regular.ttc'),
        Path('/System/Library/Fonts/PingFang.ttc'),
    ]
    for path in candidates:
        if path.is_file():
            return path
    raise FileNotFoundError('A Chinese font is required; use --font and --bold-font')


class Canvas:
    def __init__(self, scale, regular, bold):
        self.scale = scale
        self.regular, self.bold = regular, bold
        self.image = Image.new('RGB', (WIDTH * scale, HEIGHT * scale), '#ffffff')
        self.draw = ImageDraw.Draw(self.image)
        self.elements = []
        self.text_boxes_checked = 0

    def points(self, values):
        return tuple(round(value * self.scale) for value in values)

    @lru_cache(maxsize=None)
    def font(self, size, bold):
        return ImageFont.truetype(str(self.bold if bold else self.regular),
                                  round(size * self.scale))

    def rect(self, x, y, w, h, fill, stroke=None, radius=20, width=1.5):
        self.draw.rounded_rectangle(self.points((x, y, x+w, y+h)),
                                    radius=radius*self.scale, fill=fill,
                                    outline=stroke, width=max(1, round(width*self.scale)))
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke or "none"}" stroke-width="{width}"/>')

    def line(self, x1, y1, x2, y2, color=LINE, width=2):
        self.draw.line(self.points((x1, y1, x2, y2)), fill=color,
                       width=max(1, round(width*self.scale)))
        self.elements.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" '
                             f'stroke="{color}" stroke-width="{width}"/>')

    def text(self, x, y, label, size=26, color=INK, bold=False, bounds=None,
             align='left'):
        font = self.font(size, bold)
        anchor = {'right': 'rs', 'center': 'ms'}.get(align, 'ls')
        bbox = self.draw.textbbox(self.points((x, y)), label, font=font, anchor=anchor)
        logical_bbox = tuple(value/self.scale for value in bbox)
        if bounds:
            left, top, right, bottom = logical_bbox
            if not (left >= bounds[0]-.5 and top >= bounds[1]-.5 and
                    right <= bounds[2]+.5 and bottom <= bounds[3]+.5):
                raise ValueError(f'Text exceeds its container: {label}')
            self.text_boxes_checked += 1
        self.draw.text(self.points((x, y)), label, font=font, fill=color, anchor=anchor)
        text_anchor = {'right': 'end', 'center': 'middle'}.get(align, 'start')
        self.elements.append(
            f'<text x="{x}" y="{y}" font-size="{size}" '
            f'font-weight="{600 if bold else 400}" text-anchor="{text_anchor}" '
            f'fill="{color}">{escape(label)}</text>')

    def arrow(self, x, y1, y2, dashed=False, color='#52718d'):
        end = y2-12
        if dashed:
            cursor = y1
            while cursor < end:
                self.draw.line(self.points((x, cursor, x, min(cursor+7, end))),
                               fill=color, width=3*self.scale)
                cursor += 13
            dash_attribute = ' stroke-dasharray="7 6"'
        else:
            self.draw.line(self.points((x, y1, x, end)), fill=color, width=3*self.scale)
            dash_attribute = ''
        self.elements.append(f'<path d="M{x} {y1}V{end}" fill="none" stroke="{color}" '
                             f'stroke-width="3"{dash_attribute}/>')
        head = [(x-6, y2-12), (x+6, y2-12), (x, y2)]
        self.draw.polygon([self.points(point) for point in head], fill=color)
        self.elements.append('<polygon points="' + ' '.join(f'{a},{b}' for a,b in head)
                             + f'" fill="{color}"/>')

    def branch(self, x1, x2, y, dashed=False):
        color = '#9aaabc'
        if dashed:
            cursor = min(x1, x2)
            end = max(x1, x2)
            while cursor < end:
                self.draw.line(self.points((cursor, y, min(cursor+7, end), y)),
                               fill=color, width=2*self.scale)
                cursor += 13
            dash = ' stroke-dasharray="7 6"'
        else:
            self.draw.line(self.points((x1, y, x2, y)), fill=color,
                           width=2*self.scale)
            dash = ''
        self.elements.append(f'<path d="M{x1} {y}H{x2}" fill="none" '
                             f'stroke="{color}" stroke-width="2"{dash}/>')

    def save(self, directory):
        directory.mkdir(parents=True, exist_ok=True)
        png = directory / 'ai-knowledge-map.png'
        svg = directory / 'ai-knowledge-map.svg'
        self.image.save(png, optimize=True)
        description = (
            '建议学习主线从上到下依次是编程与工程基础、大语言模型、提示与模型调用、'
            'RAG、工具调用、Agent 与工作流、Harness 工程以及项目交付。'
            '左侧列出对应知识，右侧给出练习和选修；微调、MCP、多智能体等为虚线支线。'
            '已有基础可以跳过对应阶段，图中连接表示学习建议，不表示技术之间的因果或历史关系。')
        svg.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
            f'width="{WIDTH}" height="{HEIGHT}" role="img" aria-labelledby="title desc">\n'
            '<title id="title">AI 技术路线图</title>\n'
            f'<desc id="desc">{escape(description)}</desc>\n'
            '<style>text{font-family:"Microsoft YaHei","PingFang SC",'
            '"Noto Sans CJK SC",sans-serif}</style>\n'
            f'<rect width="{WIDTH}" height="{HEIGHT}" fill="#ffffff"/>\n'
            + '\n'.join(self.elements) + '\n</svg>\n', encoding='utf-8')
        return png, svg


def render(canvas):
    c = canvas
    c.text(64, 106, 'AI 技术路线图', 52, bold=True)
    c.text(64, 158, '先走主线，再按需要补充支线。', 28, MUTED)
    c.text(1216, 154, '项目驱动 · 原理穿插', 24, MUTED, align='right')
    c.line(64, 191, 1216, 191)
    c.text(214, 248, '知识补充', 26, MUTED, align='center')
    c.text(640, 248, '学习主线', 28, INK, True, align='center')
    c.text(1066, 248, '练习 / 拓展', 26, MUTED, align='center')

    stages = [
        ('编程与工程基础', 'Python / Git / HTTP', '环境与版本管理',
         '练习', '脚本小工具', False),
        ('理解大语言模型', 'LLM / Transformer', 'Token / 上下文',
         '选修', '微调 / LoRA', True),
        ('提示与模型调用', 'Prompt / Model API', '任务与输出约定',
         '练习', '资料整理助手', False),
        ('知识检索与问答', 'RAG', '分块 / 向量 / 检索',
         '练习', '带出处的文档问答', False),
        ('工具调用', 'Tool Calling', '参数 / 权限 / 结果',
         '选修', 'MCP 工具接入', True),
        ('智能体与工作流', 'Agent / Workflow', 'Context / Skills',
         '选修', 'Multi-Agent', True),
        ('工程化与可靠运行', 'Harness Engineering', '评测 / 状态 / 恢复',
         '源码阅读', 'OpenClaw / nanobot', True),
        ('完成项目并交付', 'Build / Evaluate / Share', '文档与可复现性',
         '产出', 'GitHub 项目', False),
    ]
    for index, (title, english, knowledge, kind, practice, optional) in enumerate(stages):
        top = 282+164*index
        cy = top+50
        if index < len(stages)-1:
            c.arrow(640, top+106, top+158, color='#527da8')
        c.branch(364, 440, cy)
        c.branch(840, 916, cy, dashed=optional)

        c.rect(64, cy-32, 300, 64, '#f7f9fb', '#dce4ec', radius=10)
        c.text(214, cy+10, knowledge, 26, MUTED,
               bounds=(80, cy-23, 348, cy+24), align='center')

        endpoint = index in (0, len(stages)-1)
        fill = '#17324f' if endpoint else '#eff5fc'
        stroke = '#17324f' if endpoint else '#a9c2dc'
        foreground = '#ffffff' if endpoint else INK
        secondary = '#d7e5f3' if endpoint else '#52637a'
        c.rect(440, top, 400, 100, fill, stroke, radius=12)
        c.text(458, cy+8, f'{index+1:02}', 23, secondary, True,
               bounds=(450, top+15, 488, top+85))
        c.line(493, top+24, 493, top+76,
               '#7590ac' if endpoint else '#cad9e7', width=1)
        c.text(510, cy-7, title, 31, foreground, True,
               bounds=(504, top+12, 826, top+55))
        c.text(510, cy+30, english, 24, secondary,
               bounds=(504, top+52, 826, top+88))

        c.rect(916, cy-42, 300, 84, '#ffffff', '#d3dde7', radius=10)
        c.text(1066, cy-10, kind, 21, MUTED,
               bounds=(932, cy-34, 1200, cy+4), align='center')
        c.text(1066, cy+24, practice, 24 if index==6 else 27, INK, True,
               bounds=(930, cy-2, 1202, cy+34), align='center')

    c.line(64, 1575, 1216, 1575)
    c.text(64, 1621, '实线：推荐主线与对应练习     虚线：选修拓展', 24, MUTED,
           bounds=(64, 1590, 1216, 1632))
    c.text(64, 1658, '已有基础可跳过对应阶段；不要求学完所有支线再开始做项目。',
           24, MUTED, bounds=(64, 1628, 1216, 1670))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', help='Path to a regular Chinese font')
    parser.add_argument('--bold-font', help='Path to a bold Chinese font')
    parser.add_argument('--scale', type=int, default=2, choices=(1, 2, 3))
    args = parser.parse_args()
    regular = find_font(args.font)
    bold = find_font(args.bold_font or args.font, bold=True)
    canvas = Canvas(args.scale, regular, bold)
    render(canvas)
    png, svg = canvas.save(ROOT / 'assets')
    print(f'Rendered PNG: {WIDTH*args.scale} x {HEIGHT*args.scale}; '
          f'text boxes checked: {canvas.text_boxes_checked}; PNG bytes: {png.stat().st_size}; '
          f'SVG bytes: {svg.stat().st_size}')


if __name__ == '__main__':
    main()
