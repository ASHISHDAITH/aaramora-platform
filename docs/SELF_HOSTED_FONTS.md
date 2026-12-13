# Self-hosted font plan

No self-hosted WOFF2 font files are currently present in the repository. Do not load third-party font services at runtime.

## Files to obtain

After checking current licences and language coverage, obtain these WOFF2 files from the official font distributions:
- Fraunces variable Latin WOFF2 for headings.
- Atkinson Hyperlegible Regular WOFF2 for body text.
- Atkinson Hyperlegible Bold WOFF2 for strong emphasis.
- A separately licensed Devanagari WOFF2 with Hindi and Marathi glyph coverage if those draft translations are approved for publication.

Suggested destination: assets/fonts/. Keep each font licence and attribution file with project documentation. Do not add font binaries until licence and subset coverage have been checked.

## @font-face template

Replace the example filenames only after matching WOFF2 files have been added:

```css
@font-face {
  font-family: "Fraunces";
  src: url("/assets/fonts/fraunces-variable-latin.woff2") format("woff2");
  font-style: normal;
  font-weight: 100 900;
  font-display: swap;
}
@font-face {
  font-family: "Atkinson Hyperlegible";
  src: url("/assets/fonts/atkinson-hyperlegible-regular.woff2") format("woff2");
  font-style: normal;
  font-weight: 400;
  font-display: swap;
}
@font-face {
  font-family: "Atkinson Hyperlegible";
  src: url("/assets/fonts/atkinson-hyperlegible-bold.woff2") format("woff2");
  font-style: normal;
  font-weight: 700;
  font-display: swap;
}
```

Until files are present and tested, retain local/system fallback stacks. Do not use Google Fonts or another third-party font origin at runtime.
