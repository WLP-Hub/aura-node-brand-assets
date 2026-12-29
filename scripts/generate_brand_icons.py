"""
AURA NODE 统一品牌图标与多端资产生成脚本
参考 Evil Martians 现代 Favicon / PWA 最佳实践生成全套 Web + PWA + Tauri v2 图标资产。
"""

from __future__ import annotations

import math
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
TAURI_ICONS = ROOT / "tauri-icons"

# ── AURA NODE 品牌色彩体系（精准还原原图紫蓝青渐变）──────────────────
COLOR_VIOLET = (129, 108, 248)   # #816CF8
COLOR_INDIGO = (118, 128, 249)   # #7680F9
COLOR_CYAN_BLUE = (72, 181, 249) # #48B5F9
COLOR_CORE_CYAN = (16, 214, 242) # #10D6F2
COLOR_NODE_DOT = (124, 106, 246) # #7C6AF6
COLOR_BG_DARK = (11, 16, 32)     # #0B1020
COLOR_BG_LIGHT = (248, 250, 252) # #F8FAFC


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (
        int(round(lerp(c1[0], c2[0], t))),
        int(round(lerp(c1[1], c2[1], t))),
        int(round(lerp(c1[2], c2[2], t))),
    )


def arc_gradient_color(t: float) -> tuple[int, int, int]:
    """从左侧紫色 (#816CF8) -> 底部蓝紫 (#7680F9) -> 右侧天青 (#48B5F9)"""
    t = max(0.0, min(1.0, t))
    if t < 0.5:
        return lerp_color(COLOR_VIOLET, COLOR_INDIGO, t * 2.0)
    return lerp_color(COLOR_INDIGO, COLOR_CYAN_BLUE, (t - 0.5) * 2.0)


def render_aura_node_symbol(
    size: int,
    scale: float = 0.84,
    bg_mode: str = "transparent",
    rounded_ratio: float = 0.0,
) -> Image.Image:
    """
    使用 4x 超采样渲染高精度抗锯齿 AURA NODE 图标。
    bg_mode: 'transparent' | 'dark' | 'light'
    """
    ss = 4
    W = size * ss
    cx = cy = W / 2.0

    # 底图
    if bg_mode == "dark":
        canvas = Image.new("RGBA", (W, W), (*COLOR_BG_DARK, 255))
        # 中心轻微径向光晕增强质感
        bg_glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        bg_draw = ImageDraw.Draw(bg_glow)
        for i in range(40, 0, -1):
            frac = i / 40.0
            r = W * 0.52 * frac
            alpha = int(28 * (1 - frac) ** 1.6)
            col = lerp_color(COLOR_CORE_CYAN, COLOR_VIOLET, frac)
            bg_draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*col, alpha))
        canvas = Image.alpha_composite(canvas, bg_glow)
    elif bg_mode == "light":
        canvas = Image.new("RGBA", (W, W), (255, 255, 255, 255))
        bg_glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        bg_draw = ImageDraw.Draw(bg_glow)
        for i in range(30, 0, -1):
            frac = i / 30.0
            r = W * 0.45 * frac
            alpha = int(16 * (1 - frac) ** 1.8)
            bg_draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*COLOR_CORE_CYAN, alpha))
        canvas = Image.alpha_composite(canvas, bg_glow)
    else:
        canvas = Image.new("RGBA", (W, W), (0, 0, 0, 0))

    # 图标几何比例（基于 100 单位坐标系，严格对齐上传原图）
    unit = (W * scale) / 100.0

    # 1. 最外层浅色虚线轨道圈 (r=44)
    dashed_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dashed_layer)
    outer_r = 44.0 * unit
    outer_w = max(1, int(round(1.9 * unit)))
    num_dashes = 20
    dash_span = 360.0 / num_dashes
    dash_fill = 0.52
    for i in range(num_dashes):
        a0 = i * dash_span - 90.0
        a1 = a0 + dash_span * dash_fill
        # 左紫右青渐变，略微柔和透明
        t = 0.5 + 0.5 * math.cos(math.radians(a0))
        col = lerp_color(COLOR_VIOLET, COLOR_CYAN_BLUE, t)
        alpha = 140 if bg_mode == "dark" else (115 if bg_mode == "light" else 120)
        steps = 10
        pts = []
        for s in range(steps + 1):
            ang = math.radians(lerp(a0, a1, s / steps))
            pts.append((cx + outer_r * math.cos(ang), cy + outer_r * math.sin(ang)))
        dd.line(pts, fill=(*col, alpha), width=outer_w, joint="curve")
    canvas = Image.alpha_composite(canvas, dashed_layer)

    # 2. 中心青色光晕 Aura Halo
    halo_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo_layer)
    halo_r = 25.0 * unit
    hd.ellipse(
        (cx - halo_r, cy - halo_r, cx + halo_r, cy + halo_r),
        fill=(*COLOR_CORE_CYAN, 115 if bg_mode == "dark" else 90),
    )
    halo_layer = halo_layer.filter(ImageFilter.GaussianBlur(radius=9.5 * unit))
    canvas = Image.alpha_composite(canvas, halo_layer)

    # 3. 开口渐变圆弧（从约 198° 左侧逆时针绕底部到 318° 右上方，开口在左上 12 点偏左）
    arc_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc_layer)
    arc_r = 32.5 * unit
    arc_w = 8.4 * unit
    cap_r = arc_w / 2.0

    # 在数学极坐标中：0° = 右，90° = 下，180° = 左，270° = 上
    # 开口位于 ~215° 到 ~295° 之间，所以圆弧顺时针从 -45° (315°, 右上) 走到 -188° (172°? 逆时针看原图)
    # 看原图：左上缺口大约在 10:30 到 12:30 (220° 到 292°) -> 实弧从 292° 顺时针走到 200° (共 268°? 实际约 280°)
    # 逆时针画：起点 198°(左侧偏下) -> 经过 90°(底部) -> 经过 0°(右侧) -> 终点 312°(右上)
    # 注意 Pillow 中 sin 为正向下，所以角度减小是逆时针，角度增大是顺时针
    # 从 198° 向下绕到 -48°(=312°)，共 246° 太短；从 192° -> 90° -> 0° -> -52° 是 244°。
    # 让我们对照原图：左侧弧端在大约 9:30 (196°)，右上弧端在大约 1:00 (302°)，中间缺口约 106°；
    # 所以实弧角度跨度为 360 - 106 = 254° (顺时针从 302° 走到 196° 即 302° -> 360° -> 556°)!
    start_deg = 196.0   # 左端 9:30
    end_deg = -58.0     # 右上端 1:00 (302° = -58°)
    segments = 240
    for i in range(segments + 1):
        t = i / segments
        ang = math.radians(lerp(start_deg, end_deg, t))
        px = cx + arc_r * math.cos(ang)
        py = cy + arc_r * math.sin(ang)
        col = arc_gradient_color(t)
        ad.ellipse((px - cap_r, py - cap_r, px + cap_r, py + cap_r), fill=(*col, 255))
    canvas = Image.alpha_composite(canvas, arc_layer)

    # 4. 右上弧线上的紫色轨道节点小圆点 (Node Dot，位于约 1:35 / -28°)
    node_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    nd = ImageDraw.Draw(node_layer)
    node_ang = math.radians(-28.0)
    nx = cx + arc_r * math.cos(node_ang)
    ny = cy + arc_r * math.sin(node_ang)
    node_r = 4.6 * unit
    # 节点外微光
    if bg_mode == "dark":
        nd.ellipse((nx - node_r * 1.45, ny - node_r * 1.45, nx + node_r * 1.45, ny + node_r * 1.45), fill=(*COLOR_NODE_DOT, 85))
    nd.ellipse((nx - node_r, ny - node_r, nx + node_r, ny + node_r), fill=(*COLOR_NODE_DOT, 255))
    canvas = Image.alpha_composite(canvas, node_layer)

    # 5. 中心高饱和青色核心节点 (Core Dot) + 柔和内高光（alpha_composite 避免挖洞）
    core_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    cd = ImageDraw.Draw(core_layer)
    core_r = 11.2 * unit
    cd.ellipse((cx - core_r, cy - core_r, cx + core_r, cy + core_r), fill=(*COLOR_CORE_CYAN, 255))
    canvas = Image.alpha_composite(canvas, core_layer)

    hl_layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hld = ImageDraw.Draw(hl_layer)
    hl_r = 5.4 * unit
    hld.ellipse(
        (cx - hl_r - 2.2 * unit, cy - hl_r - 2.2 * unit, cx + hl_r - 2.2 * unit, cy + hl_r - 2.2 * unit),
        fill=(210, 252, 255, 115),
    )
    hl_layer = hl_layer.filter(ImageFilter.GaussianBlur(radius=2.6 * unit))
    # 用核心圆形裁剪高光避免溢出
    hl_mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(hl_mask).ellipse((cx - core_r, cy - core_r, cx + core_r, cy + core_r), fill=255)
    hl_clipped = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hl_clipped.paste(hl_layer, mask=hl_mask)
    canvas = Image.alpha_composite(canvas, hl_clipped)

    # 圆角裁切（用于桌面端/应用图标）
    if rounded_ratio > 0:
        mask = Image.new("L", (W, W), 0)
        md = ImageDraw.Draw(mask)
        radius = int(round(W * rounded_ratio))
        md.rounded_rectangle((0, 0, W - 1, W - 1), radius=radius, fill=255)
        canvas.putalpha(mask)

    return canvas.resize((size, size), Image.Resampling.LANCZOS)


def save_ico(images: list[Image.Image], path: Path) -> None:
    """将多尺寸 RGBA 图像打包为标准 .ico"""
    base = max(images, key=lambda im: im.width)
    sizes = sorted([(im.width, im.height) for im in images])
    base.save(path, format="ICO", sizes=sizes, append_images=[im for im in images if im is not base])


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    TAURI_ICONS.mkdir(parents=True, exist_ok=True)

    print("Generating AURA NODE unified icon assets...")

    # ── Web & PWA Icons (assets/) ─────────────────────────────────────
    ico_frames = [
        render_aura_node_symbol(s, scale=0.92, bg_mode="transparent")
        for s in (16, 32, 48)
    ]
    save_ico(ico_frames, ASSETS_DIR / "favicon.ico")

    apple_icon = render_aura_node_symbol(180, scale=0.78, bg_mode="dark", rounded_ratio=0.0)
    apple_icon.convert("RGB").save(ASSETS_DIR / "apple-touch-icon.png", optimize=True)

    icon_192 = render_aura_node_symbol(192, scale=0.80, bg_mode="dark", rounded_ratio=0.22)
    icon_192.save(ASSETS_DIR / "icon-192.png", optimize=True)

    icon_512 = render_aura_node_symbol(512, scale=0.80, bg_mode="dark", rounded_ratio=0.22)
    icon_512.save(ASSETS_DIR / "icon-512.png", optimize=True)

    icon_maskable = render_aura_node_symbol(512, scale=0.64, bg_mode="dark", rounded_ratio=0.0)
    icon_maskable.convert("RGB").save(ASSETS_DIR / "icon-maskable-512.png", optimize=True)

    logo_512_transparent = render_aura_node_symbol(512, scale=0.88, bg_mode="transparent")
    logo_512_transparent.save(ASSETS_DIR / "aura-node-mark-512.png", optimize=True)

    logo_512_light = render_aura_node_symbol(512, scale=0.78, bg_mode="light", rounded_ratio=0.22)
    logo_512_light.save(ASSETS_DIR / "aura-node-light-512.png", optimize=True)

    # ── Tauri v2 Desktop Icons (tauri-icons/) ─────────────────────────
    tauri_32 = render_aura_node_symbol(32, scale=0.84, bg_mode="dark", rounded_ratio=0.22)
    tauri_128 = render_aura_node_symbol(128, scale=0.82, bg_mode="dark", rounded_ratio=0.22)
    tauri_256 = render_aura_node_symbol(256, scale=0.82, bg_mode="dark", rounded_ratio=0.22)
    tauri_512 = render_aura_node_symbol(512, scale=0.82, bg_mode="dark", rounded_ratio=0.22)

    tauri_32.save(TAURI_ICONS / "32x32.png", optimize=True)
    tauri_128.save(TAURI_ICONS / "128x128.png", optimize=True)
    tauri_256.save(TAURI_ICONS / "128x128@2x.png", optimize=True)
    tauri_512.save(TAURI_ICONS / "icon.png", optimize=True)

    tauri_ico_frames = [
        render_aura_node_symbol(s, scale=0.84, bg_mode="dark", rounded_ratio=0.22)
        for s in (16, 24, 32, 48, 64, 128, 256)
    ]
    save_ico(tauri_ico_frames, TAURI_ICONS / "icon.ico")

    print("Done! Generated assets in:")
    print(f"  - {ASSETS_DIR}")
    print(f"  - {TAURI_ICONS}")


if __name__ == "__main__":
    main()
