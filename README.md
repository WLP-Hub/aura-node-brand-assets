<div align="center">
  <img src="assets/logo-lockup-dark.svg" alt="AURA NODE" width="320" />
  <p><strong>AURA NODE 统一品牌图标与多端资产包</strong></p>
  <p>遵循开源社区推崇的 Evil Martians 现代极简 Favicon / PWA 规范，一套资产无缝统一 Web、PWA、桌面端（Tauri / Electron）与 React UI。</p>
</div>

---

## 资产预览

| 深色应用图标 (512×512) | 浅色圆角图标 (512×512) | 透明底图形标 (512×512) | Maskable 安全区图标 |
| :---: | :---: | :---: | :---: |
| <img src="assets/icon-512.png" width="96" alt="dark" /> | <img src="assets/aura-node-light-512.png" width="96" alt="light" /> | <img src="assets/aura-node-mark-512.png" width="96" alt="mark" /> | <img src="assets/icon-maskable-512.png" width="96" alt="maskable" /> |

## 目录结构

```text
aura-node-brand-assets/
├── assets/                   # Web & PWA 全套图标与矢量 SVG
│   ├── favicon.svg           # 自适应深浅色标签页图标
│   ├── favicon.ico           # 16/32/48 多层 ICO 兜底
│   ├── apple-touch-icon.png  # 180×180 不透明底（iOS 主屏）
│   ├── icon-192.png          # PWA 标准图标
│   ├── icon-512.png          # PWA 启动屏图标
│   ├── icon-maskable-512.png # Android 自适应裁切安全区图标
│   ├── manifest.webmanifest  # Web App Manifest
│   ├── logo-mark.svg         # 纯图形透明底 Logo
│   ├── logo-lockup-light.svg # 浅色底横版组合 Logo
│   ├── logo-lockup-dark.svg  # 深色底横版组合 Logo
│   ├── logo-monochrome.svg   # 单色 currentColor 徽标
│   ├── aura-node-mark-512.png
│   └── aura-node-light-512.png
├── tauri-icons/              # Tauri v2 桌面端图标（32/128/256/512/ico）
├── components/
│   └── BrandLogo.tsx         # React / TypeScript 复用组件
├── scripts/
│   └── generate_brand_icons.py # 4x 超采样 PNG/ICO 一键生成脚本
├── LICENSE
└── README.md
```

## 品牌色板

| 名称 | HEX | 用途 |
| :--- | :--- | :--- |
| Aura Violet | `#816CF8` | 圆弧起点 / 文字渐变起点 |
| Orbital Indigo | `#7680F9` | 圆弧中段过渡 |
| Node Purple | `#7C6AF6` | 右上轨道节点圆点 |
| Horizon Blue | `#48B5F9` | 圆弧终点 / 天青蓝过渡 |
| Core Cyan | `#10D6F2` | 中心核心节点与径向光晕 |
| Deep Space Base | `#0B1020` | 深色应用图标底色 / Dark `theme-color` |

## 快速接入

### 1. HTML / 任意网站 `<head>`

将 `assets/` 下的 `favicon.ico`、`favicon.svg`、`apple-touch-icon.png`、`icon-192.png`、`icon-512.png`、`icon-maskable-512.png`、`manifest.webmanifest` 复制到目标项目的 `public/`（或 `static/`）目录：

```html
<link rel="icon" href="/favicon.ico" sizes="32x32" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/manifest.webmanifest" />
<meta name="theme-color" content="#0b1020" media="(prefers-color-scheme: dark)" />
<meta name="theme-color" content="#f4f6fb" media="(prefers-color-scheme: light)" />
```

### 2. React / TypeScript

复制 `components/BrandLogo.tsx` 到你的组件目录：

```tsx
import { BrandLogo } from './components/BrandLogo';

<BrandLogo variant="mark" size={32} />
<BrandLogo variant="lockup" size={36} animated />
```

### 3. Tauri v2 桌面端

将 `tauri-icons/` 内的文件复制到 `src-tauri/icons/`，并在 `src-tauri/tauri.conf.json` 中配置：

```json
{
  "bundle": {
    "icon": [
      "icons/32x32.png",
      "icons/128x128.png",
      "icons/128x128@2x.png",
      "icons/icon.ico"
    ]
  }
}
```

## 重新生成图标

依赖：`Pillow`（`pip install pillow`）

```bash
python scripts/generate_brand_icons.py
```

## License

[MIT](./LICENSE)
