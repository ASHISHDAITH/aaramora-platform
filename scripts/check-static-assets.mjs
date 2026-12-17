import { readdir, readFile, stat } from "node:fs/promises";
import { dirname, extname, isAbsolute, relative, resolve, sep } from "node:path";

const root = resolve(process.argv[2] || process.cwd());
const sourceExtensions = new Set([".html", ".css", ".js", ".json", ".webmanifest"]);
const assetReference = /(?<![A-Za-z0-9:/])((?:\/|\.\.\/)*assets\/[^"'\x60<>()[\]\\\s,;]+)/g;
const failures = [];
const checked = new Set();
let fileCount = 0;

async function walk(directory) {
  const entries = await readdir(directory, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = resolve(directory, entry.name);
    if (entry.isDirectory()) {
      await walk(fullPath);
    } else if (entry.isFile() && sourceExtensions.has(extname(entry.name).toLowerCase())) {
      fileCount++;
      const content = await readFile(fullPath, "utf8");
      for (const match of content.matchAll(assetReference)) {
        const raw = match[1].split(/[?#]/, 1)[0];
        let decoded;
        try { decoded = decodeURIComponent(raw); }
        catch { decoded = raw; }
        const target = decoded.startsWith("/")
          ? resolve(root, decoded.slice(1))
          : decoded.startsWith("assets/")
            ? resolve(root, decoded)
            : resolve(dirname(fullPath), decoded);
        const rel = relative(root, target);
        if (rel === ".." || rel.startsWith(".." + sep) || isAbsolute(rel)) {
          failures.push(fullPath + ": asset reference escapes the production directory: " + raw);
          continue;
        }
        if (checked.has(target)) continue;
        checked.add(target);
        try {
          const details = await stat(target);
          if (!details.isFile()) failures.push(fullPath + ": asset reference is not a file: " + raw);
        } catch {
          failures.push(fullPath + ": missing local asset: " + raw);
        }
      }
    }
  }
}

try {
  await walk(root);
} catch (error) {
  console.error("Could not scan production output: " + error.message);
  process.exit(1);
}

if (failures.length) {
  console.error("AARAMORA production asset check failed (" + failures.length + " issue(s)):");
  for (const failure of failures) console.error("- " + failure);
  process.exit(1);
}
console.log("AARAMORA production asset check passed: " + fileCount + " source files scanned, " + checked.size + " unique local asset references verified.");
