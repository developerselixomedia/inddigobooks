const fs = require('fs');
const path = require('path');
const { Liquid } = require('liquidjs');

const engine = new Liquid({
  strictVariables: false,
  strictFilters: false,
  relativeReference: false,
});

// Register shopify tags as no-op block/tag tags so parser parses their contents
const shopifyBlockTags = [
  'schema', 'style', 'stylesheet', 'javascript', 'form', 'paginate'
];
shopifyBlockTags.forEach(tag => {
  engine.registerTag(tag, {
    parse: function(tagToken, remainTokens) {
      this.tokens = [];
      while (remainTokens.length) {
        const token = remainTokens.shift();
        if (token.name === 'end' + tag) return;
        this.tokens.push(token);
      }
      throw new Error(`tag {% ${tag} %} not closed`);
    }
  });
});

const shopifyInlineTags = [
  'section', 'sections', 'content_for', 'layout'
];
shopifyInlineTags.forEach(tag => {
  engine.registerTag(tag, {
    parse: function() {}
  });
});

const rootDir = path.resolve(__dirname, '../clean_zip_check');

function walk(dir) {
  let results = [];
  const list = fs.readdirSync(dir);
  list.forEach(file => {
    file = path.join(dir, file);
    const stat = fs.statSync(file);
    if (stat && stat.isDirectory()) {
      results = results.concat(walk(file));
    } else if (file.endsWith('.liquid')) {
      results.push(file);
    }
  });
  return results;
}

const files = walk(rootDir);
console.log(`Checking ${files.length} liquid files...`);

let errors = 0;
files.forEach(file => {
  const rel = path.relative(rootDir, file);
  const content = fs.readFileSync(file, 'utf8');
  try {
    engine.parse(content);
  } catch (err) {
    console.error(`PARSE ERROR in ${rel}:`, err.message);
    errors++;
  }
});

console.log(`Finished. Total parse errors: ${errors}`);
