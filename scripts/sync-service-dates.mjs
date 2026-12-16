#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";

const outputDir = process.argv[2];
if (!outputDir) {
  console.error("Usage: node scripts/sync-service-dates.mjs <static-output-directory>");
  process.exit(2);
}
const registerPath = path.join(outputDir, "data", "service-links.json");
if (!fs.existsSync(registerPath)) {
  console.error("Service-link register missing from static output.");
  process.exit(1);
}
const register = JSON.parse(fs.readFileSync(registerPath, "utf8"));
const records = new Map(register.records.map(record => [record.id, record]));
const tele = records.get("tele-manas");
const emergency = records.get("erss-112");
if (!tele?.lastVerified || !emergency?.lastVerified) {
  throw new Error("Both national service records need a lastVerified date.");
}
function displayDate(value) {
  const match = /^([0-9]{4})-([0-9]{2})-([0-9]{2})$/.exec(value);
  if (!match) throw new Error("Invalid service verification date: " + value);
  const date = new Date(Date.UTC(Number(match[1]), Number(match[2]) - 1, Number(match[3])));
  return new Intl.DateTimeFormat("en-GB", {
    day: "numeric", month: "long", year: "numeric", timeZone: "UTC"
  }).format(date);
}
function updateNear(html, labelPattern, date) {
  const expression = new RegExp(
    "(" + labelPattern + "[\\s\\S]{0,420}?Source checked\\s+)([0-9]{1,2} [A-Za-z]+ [0-9]{4})",
    "gi"
  );
  let replacements = 0;
  const updated = html.replace(expression, (_match, prefix) => {
    replacements += 1;
    return prefix + date;
  });
  return { updated, replacements };
}
const teleDate = displayDate(tele.lastVerified);
const emergencyDate = displayDate(emergency.lastVerified);
const files = fs.readdirSync(outputDir).filter(name => name.endsWith(".html"));
let teleReplacements = 0;
let emergencyReplacements = 0;
for (const name of files) {
  const filePath = path.join(outputDir, name);
  let html = fs.readFileSync(filePath, "utf8");
  let result = updateNear(html, "Tele[- ]MANAS", teleDate);
  html = result.updated;
  teleReplacements += result.replacements;
  result = updateNear(html, "Emergency\\s+112", emergencyDate);
  html = result.updated;
  emergencyReplacements += result.replacements;
  fs.writeFileSync(filePath, html, "utf8");
}
if (teleReplacements === 0 || emergencyReplacements === 0) {
  throw new Error("Service date sync found no visible support dates; refusing to publish stale information.");
}
console.log(
  "Service dates synced from data/service-links.json: Tele-MANAS " + teleDate +
  " (" + teleReplacements + "), Emergency 112 " + emergencyDate +
  " (" + emergencyReplacements + ")."
);
