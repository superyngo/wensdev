# Generic VS Code Extension Debug Commands

The order that keeps a stale artifact from being debugged as a code fault. The `npm run` names are
placeholders: take the real ones from the project's `package.json`.

1. `npm ci`: dependencies from the lockfile, not from a drifted `node_modules`.
2. Type check: `npm run check`, or `npx tsc --noEmit`.
3. `npm run build`: refreshes the bundle and the staged assets the tests load.
4. Extension-host integration tests: `npm run integration-test`, or the project's
   `@vscode/test-electron` runner. Assert on `vscode.executeDocumentSymbolProvider`,
   `vscode.languages.getDiagnostics(uri)` and `vscode.executeHoverProvider`.
5. `npx @vscode/vsce package --allow-missing-repository`, only after the tests pass. Then check the
   packaged VSIX, not only the dev host.

If CI and local results differ, compare `node -v`, `npm -v` and `npx tsc -v` first.

To keep the output as evidence in PowerShell: `npm run build 2>&1 | Tee-Object build.log`.
