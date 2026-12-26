// The single source of design values. build.ts emits each group into Tailwind's @theme,
// so `COLOR.panel` becomes `bg-panel`, `TEXT.caption` becomes `text-caption`, and so on.
// Name tokens by role, never by value.

export const COLOR = {
  // Sheet (the light page around mock-ups)
  sheet: "#f3f6f5",
  ink: "#16211f",
  rule: "#d3ddda",
  note: "#56655f",
  // App theme (inside mock-ups)
  panel: "#0e1516",
  surface: "#162022",
  hover: "#1f2b2e",
  border: "#2d3c3f",
  text: "#e8f1ef",
  muted: "#94a8a5",
  dim: "#5a6b6c", // disabled only
  // Text and fill are separate roles, even while they share a value: one colour rarely serves both in every theme.
  accent: "#5fd4c0", // accent text on panel or surface
  accentFill: "#5fd4c0", // accent background, under accentInk
  accentInk: "#06201c", // text on accentFill
  error: "#ff9a94", // error text; an error background needs its own errorFill
} as const;

export type ColorToken = keyof typeof COLOR;

/// Text sizes with their line heights: [size, line-height].
export const TEXT = {
  micro: ["10px", "1"],
  caption: ["11px", "1"],
  label: ["12px", "16px"],
  body: ["13px", "18px"],
  title: ["15px", "20px"],
  heading: ["24px", "28px"],
} as const;

export const RADIUS = {
  control: "6px",
  panel: "10px",
} as const;

export const SHADOW = {
  panel: "0 4px 16px rgb(4 18 18 / 28%)",
  menu: "0 10px 28px rgb(2 12 12 / 60%)",
} as const;

export const FONT = {
  sans: 'system-ui,"Segoe UI",Roboto,"Noto Sans",sans-serif',
  mono: 'ui-monospace,"Cascadia Mono","DejaVu Sans Mono",monospace',
} as const;
