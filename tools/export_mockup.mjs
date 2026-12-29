// Exports the jumphud-svelte mockup's HUD Settings layout (src/lib/mockups/settings.svelte.ts and fonts.ts) to
// tools/mockup_settings.json, which tools/build_settings_menu.py builds the menu from.
//
// Usage, from the HUD root: node tools/export_mockup.mjs [path to the mockup repo]
// (default D:/Files/_DEV/jumphud-svelte). Run it again whenever the mockup's layout changes, then rebuild.
//
// It loads the modules through the mockup's own Vite setup (SvelteKit's $lib alias, Svelte runes), so it needs the
// mockup's node_modules (npm install there).
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(process.argv[2] ?? "D:/Files/_DEV/jumphud-svelte");
const require = createRequire(join(repo, "package.json"));
const vite = await import(pathToFileURL(require.resolve("vite")).href);

process.chdir(repo); // SvelteKit sets Vite's root to the working folder
const server = await vite.createServer({
    root: repo,
    configFile: join(repo, "vite.config.ts"),
    logLevel: "error",
    server: { middlewareMode: true, hmr: false, ws: false },
    appType: "custom",
});
try {
    const settings = await server.ssrLoadModule("/src/lib/mockups/settings.svelte.ts");
    const fonts = await server.ssrLoadModule("/src/lib/mockups/fonts.ts");
    const colors = await server.ssrLoadModule("/src/lib/m0reColors.ts");
    let commit = "unknown";
    try {
        commit = execSync("git rev-parse --short HEAD", { cwd: repo }).toString().trim();
        if (execSync("git status --porcelain src", { cwd: repo }).toString().trim()) commit += " (with uncommitted changes)";
    } catch {}
    // Speedo static colours, and what a menu button's menu sets, aren't on a page; getSetting finds them
    const hidden = [];
    for (const page of settings.pages)
        for (const section of page.sections)
            for (const group of section.groups)
                for (const s of group.settings) {
                    if (s.type === "speedoColor") hidden.push(settings.getSetting(s.colorId));
                    if (s.type === "button") hidden.push(...s.sets.map(settings.getSetting));
                }
    const out = {
        source: `jumphud-svelte ${commit}`,
        repo: repo.replaceAll("\\", "/"),
        pages: settings.pages,
        hidden,
        mainFonts: fonts.mainFonts,
        monoFonts: fonts.monoFonts,
        monoFontGroups: fonts.monoFontGroups,
        colors: colors.m0reColors,
        // the Sprays page: the sm_spray names and each Weapon Sprays slot's own decal (its Default)
        tempusSprayNames: settings.tempusSprayNames,
        tempusSprayDefaults: settings.tempusSprayDefaults,
        // settings Reset All and section Resets leave alone (TF2's own cvars and crosshair)
        noReset: [...settings.noReset],
    };
    writeFileSync(join(here, "mockup_settings.json"), JSON.stringify(out, null, 2) + "\n");
    const count = settings.pages.flatMap((p) => p.sections.flatMap((s) => s.groups.flatMap((g) => g.settings))).length;
    console.log(`${out.source}: ${settings.pages.length} pages, ${count} settings -> tools/mockup_settings.json`);
} finally {
    await server.close();
}
