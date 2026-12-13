// Verification script for Tasks 11, 12, 13
var fs = require('fs');
var pass = 0, fail = 0;

function ok(label) { console.log('  PASS', label); pass++; }
function ko(label, detail) { console.log('  FAIL', label, detail ? '('+detail+')' : ''); fail++; }
function check(label, cond, detail) { cond ? ok(label) : ko(label, detail); }

// All HTML pages in root
var allPages = fs.readdirSync('.').filter(function(f){ return f.endsWith('.html'); });

console.log('\n=== Task 11: Breadcrumbs on all non-index pages ===');
var nonIndex = allPages.filter(function(p){ return p !== 'index.html'; });
nonIndex.forEach(function(p){
  var h = fs.readFileSync(p, 'utf8');
  check(p+' breadcrumb nav', h.includes('aria-label="Breadcrumb"'));
  check(p+' breadcrumb ol', h.includes('<ol>'));
  check(p+' aria-current=page', h.includes('aria-current="page"'));
});
var indexHtml = fs.readFileSync('index.html', 'utf8');
check('index.html has NO breadcrumb', !indexHtml.includes('aria-label="Breadcrumb"'));

console.log('\n=== Task 13: Back to calm on deep pages ===');
var deepPages = ['yoga-and-breath.html','womens-health.html','research.html','community.html','gentle-activities.html'];
deepPages.forEach(function(p){
  var h = fs.readFileSync(p, 'utf8');
  check(p+' back-calm link', h.includes('class="back-calm"'));
  check(p+' back-calm text', h.includes('\u2190 Back to home'));
});

console.log('\n=== Task 12: access-map.js count fix ===');
var amjs = fs.readFileSync('access-map.js', 'utf8');
check('count not hardcoded as "25"', !amjs.includes('"of 25 source-listed"') && !amjs.includes('" of 25 '));
check('count uses total variable', amjs.includes('total'));
check('data.services.length used', amjs.includes('data.services.length'));
check('no mojibake', !amjs.includes('\u00c2\u00b7'));
check('textContent used (not innerHTML)', !amjs.includes('.innerHTML'));

console.log('\n=== site.css additions ===');
var css = fs.readFileSync('site.css', 'utf8');
check('breadcrumb styles', css.includes('.breadcrumb ol'));
check('back-calm styles', css.includes('.back-calm'));
check('tonight breadcrumb', css.includes('[data-theme="tonight"] .breadcrumb'));
check('tonight back-calm', css.includes('[data-theme="tonight"] .back-calm'));
check('reduced-motion back-calm', css.includes('prefers-reduced-motion'));

console.log('\n=== .gitignore ===');
var gi = fs.existsSync('.gitignore') ? fs.readFileSync('.gitignore', 'utf8') : '';
check('.gitignore exists', fs.existsSync('.gitignore'));
check('.env.local ignored', gi.includes('.env.local'));
check('.vercel/ ignored', gi.includes('.vercel/'));
check('design-system-original.patch ignored', gi.includes('design-system-original.patch'));

console.log('\n=== access-map.html unmodified (no cost/language filters) ===');
var amhtml = fs.readFileSync('access-map.html', 'utf8');
check('no cost-filter added', !amhtml.includes('cost-filter'));
check('no language-filter added', !amhtml.includes('language-filter'));
check('existing search filter preserved', amhtml.includes('service-search'));
check('existing area filter preserved', amhtml.includes('area-filter'));
check('existing type filter preserved', amhtml.includes('type-filter'));

console.log('\n=== get-help.html language selector preserved ===');
var ghelp = fs.readFileSync('get-help.html', 'utf8');
check('support-language selector preserved', ghelp.includes('id="support-language"'));
check('English reference preserved', ghelp.includes('English'));
check('Hindi draft label preserved', ghelp.includes('\u0939\u093f\u0928\u094d\u0926\u0940'));
check('Marathi draft label preserved', ghelp.includes('\u092e\u0930\u093e\u0920\u0940'));
check('draft disclosure preserved', ghelp.includes('draft') || ghelp.includes('not yet been reviewed'));

console.log('\n' + '='.repeat(50));
console.log('PASS: ' + pass + '  FAIL: ' + fail);
process.exit(fail > 0 ? 1 : 0);
