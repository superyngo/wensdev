// ui-design template build v2
// Renders every system/pages/*.tsx into a self-contained, script-free pages/<name>.html.
import { createRequire } from "node:module";
import { compile } from "tailwindcss";
import type { Markup } from "@design/jsx/jsx-runtime";
import { COLOR, FONT, RADIUS, SHADOW, TEXT } from "./theme.ts";

const sourceDirectory = new URL("./pages/", import.meta.url);
const outputDirectory = new URL("../pages/", import.meta.url);

/** The theme.ts groups as Tailwind `@theme` variables. */
function themeCss(): string {
  const kebab = (name: string) => name.replace(/[A-Z]/g, (letter) => `-${letter.toLowerCase()}`);
  const groups = { color: COLOR, radius: RADIUS, shadow: SHADOW, font: FONT };
  const variables = Object.entries(groups).flatMap(([prefix, group]) =>
    Object.entries(group).map(([name, value]) => `--${prefix}-${kebab(name)}: ${value};`)
  );
  for (const [name, [size, lineHeight]] of Object.entries(TEXT)) {
    variables.push(`--text-${kebab(name)}: ${size};`, `--text-${kebab(name)}--line-height: ${lineHeight};`);
  }
  return `@theme {\n${variables.join("\n")}\n}`;
}

// Utilities stay outside any cascade layer and come last, so plain rules in styles.css cannot override them.
const stylesheet = [
  '@import "tailwindcss/theme.css" layer(theme);',
  '@import "tailwindcss/preflight.css" layer(base);',
  themeCss(),
  await Deno.readTextFile(new URL("./styles.css", import.meta.url)),
  "@tailwind utilities;",
].join("\n");

/** Every start tag as its lower-cased name and [attribute, value] pairs. Text never holds a bare `<`. */
function startTags(html: string) {
  return [...html.matchAll(/<([a-z][^\s/>]*)((?:"[^"]*"|'[^']*'|[^'">])*)>/gi)].map(([, tag, rest]) => ({
    tag: tag.toLowerCase(),
    attributes: [...rest.matchAll(/([^\s"'=/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"']+)))?/g)]
      .map(([, name, double, single, bare]) => [name.toLowerCase(), double ?? single ?? bare ?? ""]),
  }));
}

async function buildPage(name: string): Promise<void> {
  const page: { default: () => Markup } = await import(new URL(`${name}.tsx`, sourceDirectory).href);
  const body = `<body class="bg-sheet">${page.default().html}</body>`;
  const classes = new Set<string>();
  for (const { tag, attributes } of startTags(body)) {
    const script = tag === "script" || attributes.some(([attribute, value]) =>
      attribute.startsWith("on") ||
      (/^(href|xlink:href|src|action|formaction|data)$/.test(attribute) && /^\s*javascript:/i.test(value))
    );
    if (script) throw new Error(`${name}: pages must not contain JavaScript, found it on <${tag}>`);
    for (const [attribute, value] of attributes) {
      if (attribute !== "class") continue;
      // Undo the four escapes of the JSX runtime.
      const text = value.replaceAll("&lt;", "<").replaceAll("&gt;", ">").replaceAll("&quot;", '"');
      text.replaceAll("&amp;", "&").split(/\s+/).forEach((word) => classes.add(word));
    }
  }
  const compiler = await compile(stylesheet, {
    loadStylesheet: async (id, base) => {
      const path = createRequire(import.meta.url).resolve(id);
      return { path, base, content: await Deno.readTextFile(path) };
    },
  });
  const document = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${name}</title>
<style>
${compiler.build([...classes])}</style>
</head>
${body}
</html>
`;
  await Deno.writeTextFile(new URL(`${name}.html`, outputDirectory), document);
  console.log(`pages/${name}.html`);
}

await Deno.mkdir(outputDirectory, { recursive: true });
const files = [...Deno.readDirSync(sourceDirectory)].map((entry) => entry.name).filter((file) => file.endsWith(".tsx"));
for (const file of files.sort()) await buildPage(file.slice(0, -".tsx".length));
