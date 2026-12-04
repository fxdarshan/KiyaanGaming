// Remove comments from one JavaScript file without changing the code (no compression, no renaming).
// Usage: node tools/strip_comments.mjs IN.js OUT.js   (needs: npm install terser)
import { readFileSync, writeFileSync } from 'node:fs';
import { minify } from 'terser';

const [input, output] = process.argv.slice(2);
const result = await minify(readFileSync(input, 'utf8'), {
  compress: false, mangle: false, module: false,
  format: { comments: false, beautify: false, ascii_only: false },
});
writeFileSync(output, result.code);
