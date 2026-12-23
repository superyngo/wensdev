---
name: vscode-dev-experience-pack
description: Use when doing VS Code extension development tasks, especially debugging runtime issues, setting up reproducible extension-host tests, collecting evidence programmatically, or preparing VSIX validation workflows. Covers failures in native providers (symbols, hover, diagnostics), webviews, and packaging.
allowed-tools: Bash, Read, Write
metadata:
  version: "1.0.1"
  capabilities: "debug"
---

# vscode-dev-experience-pack

Concise entrypoint for VS Code extension development and debugging.
Use this file to route the task to the right reference doc.

## Capabilities

| Capability | Entry | Where |
|---|---|---|
| `debug` | An extension misbehaves at runtime or only in the VSIX | §Dispatch Rules, §Reference Map |

## When to Use
- Extension runtime bugs in VS Code (native providers, webview bridge, wasm/module loading).
- Need reproducible extension-host validation (integration tests, artifact chain, VSIX checks).
- Need structured incident writeups with evidence.

## Dispatch Rules
1. Prefer API-level checks over manual UI clicking.
2. Keep build -> stage -> package chain explicit.

## Reference Map

1. `references/generic-vscode-extension-debug-commands.md`
- Universal command order for check/build/test/package/log capture.
- Use this first to bootstrap or normalize local/CI debug runs.

2. `references/debug-playbook.md`
- Step-by-step debug flow (surface definition, evidence collection, boundary isolation, verification checklist).
- Use when you need to execute a full investigation.

3. `references/agent-controlled-vscode-data-collection.md`
- How an agent can programmatically control VS Code runtime for data collection.
- Focus: extension-host tests (`@vscode/test-electron`), command-driven probes, deterministic evidence capture.

4. `references/vscode-extension-error-examples.md`
- Generalized failure signatures and fix patterns (artifact mismatch, CJS/ESM boundaries, swallowed async errors, VSIX-only failures).
- Use for troubleshooting and postmortem documentation.

## Companion Skills

- `rust-crossplatform-app` — if the extension is a host shell over a Rust/wasm core, that skill
  owns the architecture (Session/Intent/Snapshot, shared frontend bundle, ceding dirty/undo/save
  to `TextDocument`); this pack owns debugging whatever that architecture does wrong at runtime.
- `publishing-platform-stores` — VS Marketplace / Open VSX submission workflows.

## Output Contract
For any debug report generated under this pack:
1. Symptom
2. Reproduction command
3. Error signature
4. Root-cause layer
5. Fix applied
6. Verification evidence
7. Guard added (test/check/script)
