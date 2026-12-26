// ui-design template jsx-runtime v2
// A JSX runtime that renders straight to an HTML string; there is no DOM and no client code.

/** Finished HTML. Anything that is not wrapped in this class gets escaped on the way out. */
export class Markup {
  constructor(readonly html: string) {}
}

export type Child = Markup | string | number | boolean | null | undefined | readonly Child[];

type Component = (props: never) => Markup;

const VOID_TAGS = new Set("area base br col embed hr img input link meta source track wbr".split(" "));

const ENTITIES: Record<string, string> = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" };

function escape(text: string): string {
  return text.replace(/[&<>"]/g, (char) => ENTITIES[char]);
}

function render(child: unknown): string {
  if (child instanceof Markup) return child.html;
  if (Array.isArray(child)) return child.map(render).join("");
  if (child === null || child === undefined || typeof child === "boolean") return "";
  return escape(String(child));
}

function attribute([name, value]: [string, unknown]): string {
  if (value === false || value === null || value === undefined) return "";
  return value === true ? ` ${name}` : ` ${name}="${escape(String(value))}"`;
}

export function jsx(type: string | Component, props: Record<string, unknown>): Markup {
  if (typeof type === "function") return type(props as never);
  const { children, ...attributes } = props;
  const open = `<${type}${Object.entries(attributes).map(attribute).join("")}>`;
  return new Markup(VOID_TAGS.has(type) ? open : `${open}${render(children)}</${type}>`);
}

export const jsxs = jsx;

export function Fragment(props: { children?: Child }): Markup {
  return new Markup(render(props.children));
}

/** Inserts trusted HTML without escaping it. */
export function raw(html: string): Markup {
  return new Markup(html);
}

// deno-lint-ignore no-namespace
export namespace JSX {
  export type Element = Markup;

  export interface ElementChildrenAttribute {
    children: unknown;
  }

  /** Any attribute is allowed, except event handlers and React's spelling of `class`. */
  export interface Attributes {
    children?: Child;
    className?: never;
    [handler: `on${string}`]: never;
    [name: string]: unknown;
  }

  export interface IntrinsicElements {
    [tag: string]: Attributes;
  }
}
