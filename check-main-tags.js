var fs = require('fs');
var cp = require('child_process');
var path = require('path');

var pages = cp.execFileSync('git', ['ls-files', '*.html'], {
  encoding: 'utf8'
}).trim().split(/\r?\n/).filter(Boolean);

var passed = 0;
var failed = 0;

pages.forEach(function (page) {
  var html = fs.readFileSync(page, 'utf8');
  var main = html.match(/<main\b[^>]*>/i);

  if (!main) {
    console.log('FAIL', page, 'missing main element');
    failed++;
    return;
  }

  if (!/\bid=["']main-content["']/i.test(main[0])) {
    console.log('FAIL', page, 'main missing id="main-content"');
    failed++;
    return;
  }

  console.log('PASS', page);
  passed++;
});

console.log('\nRESULT: ' + passed + ' PASS, ' + failed + ' FAIL');
process.exitCode = failed ? 1 : 0;
