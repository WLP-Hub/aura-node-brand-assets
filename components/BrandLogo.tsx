import React, { useId } from 'react';

export interface BrandLogoProps {
  /** 仅图标 ('mark') 或 图文组合 ('lockup') */
  variant?: 'mark' | 'lockup';
  /** 图标尺寸（像素），默认 32 */
  size?: number;
  /** 是否启用轻微光晕呼吸动画 */
  animated?: boolean;
  /** 自定义类名 */
  className?: string;
}

/**
 * AURA NODE 统一品牌 Logo 组件
 * 自适应深色 / 浅色主题，使用 useId() 避免同页多实例渐变 ID 冲突。
 */
export const BrandLogo: React.FC<BrandLogoProps> = ({
  variant = 'mark',
  size = 32,
  animated = false,
  className = '',
}) => {
  const uid = useId().replace(/:/g, '');
  const arcId = `an-arc-${uid}`;
  const dashId = `an-dash-${uid}`;
  const haloId = `an-halo-${uid}`;
  const wordId = `an-word-${uid}`;

  const markSvg = (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 100 100"
      width={size}
      height={size}
      fill="none"
      aria-hidden="true"
      className={`shrink-0 ${animated ? 'drop-shadow-[0_0_12px_rgba(16,214,242,0.35)]' : ''}`}
    >
      <defs>
        <linearGradient id={arcId} x1="15" y1="60" x2="82" y2="25" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#816CF8" />
          <stop offset="52%" stopColor="#7680F9" />
          <stop offset="100%" stopColor="#48B5F9" />
        </linearGradient>
        <linearGradient id={dashId} x1="6" y1="50" x2="94" y2="50" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#816CF8" />
          <stop offset="100%" stopColor="#48B5F9" />
        </linearGradient>
        <radialGradient id={haloId} cx="50" cy="50" r="28" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#10D6F2" stopOpacity="0.86" />
          <stop offset="52%" stopColor="#10D6F2" stopOpacity="0.3" />
          <stop offset="100%" stopColor="#10D6F2" stopOpacity="0" />
        </radialGradient>
      </defs>
      <circle
        cx="50"
        cy="50"
        r="44"
        stroke={`url(#${dashId})`}
        strokeWidth="2.1"
        strokeDasharray="7.2 6.6"
        strokeLinecap="round"
        opacity="0.5"
      />
      <circle
        cx="50"
        cy="50"
        r="28"
        fill={`url(#${haloId})`}
        className={animated ? 'animate-pulse' : undefined}
        opacity="0.6"
      />
      <path
        d="M 18.76 41.04 A 32.5 32.5 0 1 0 67.22 22.44"
        stroke={`url(#${arcId})`}
        strokeWidth="8.5"
        strokeLinecap="round"
      />
      <circle cx="78.7" cy="34.74" r="4.7" fill="#7C6AF6" />
      <circle cx="50" cy="50" r="11.2" fill="#10D6F2" />
    </svg>
  );

  if (variant === 'mark') {
    return (
      <span className={`inline-flex items-center justify-center ${className}`} aria-label="AURA NODE">
        {markSvg}
      </span>
    );
  }

  return (
    <span className={`inline-flex items-center gap-2.5 select-none ${className}`} aria-label="AURA NODE">
      {markSvg}
      <svg
        xmlns="http://www.w3.org/2000/svg"
        viewBox="0 0 218 38"
        height={Math.round(size * 0.52)}
        fill="none"
        aria-hidden="true"
        className="shrink-0"
      >
        <defs>
          <linearGradient id={wordId} x1="106" y1="19" x2="216" y2="19" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stopColor="#816CF8" />
            <stop offset="50%" stopColor="#707BF8" />
            <stop offset="100%" stopColor="#38BDF8" />
          </linearGradient>
        </defs>
        <text
          x="0"
          y="29"
          fontFamily="Inter, 'Segoe UI', system-ui, -apple-system, sans-serif"
          fontSize="30"
          fontWeight="600"
          letterSpacing="3"
          fill="var(--text-primary, #f1f5f9)"
        >
          AURA
        </text>
        <text
          x="108"
          y="29"
          fontFamily="Inter, 'Segoe UI', system-ui, -apple-system, sans-serif"
          fontSize="30"
          fontWeight="600"
          letterSpacing="3"
          fill={`url(#${wordId})`}
        >
          NODE
        </text>
      </svg>
    </span>
  );
};

export default BrandLogo;
