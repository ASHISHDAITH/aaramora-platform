// Node-based validation: JSON syntax, JS syntax check results, duplicate IDs, internal links
var fs = require('fs');
var pass = 0, fail = 0;

function ok(label) { console.log('  PASS', label); pass++; }
function ko(label, detail) { console.log('  FAIL', label, detail ? '(' + detail + ')' : ''); fail++; }
function check(label, cond, detail) { cond ? ok(label) : ko(label, detail); }

// 1. JSON validation
console.log('\n=== JSON validation ===');
var jsonFiles = ['data/pune-services.json','data/service-links.json'];
jsonFiles.forEach(function(f){
  try{
    var d = JSON.parse(fs.readFileSync(f,'utf8'));
    check(f+' valid JSON', true);
    if(f.includes('pune-services')){
      check('pune-services has 25 services', Array.isArray(d.services) && d.services.length === 25, 'got '+(d.services&&d.services.length));
      check('pune-services has 10 facilities', Array.isArray(d.facilities) && d.facilities.length === 10, 'got '+(d.facilities&&d.facilities.length));
      // All services have required fields
      var missing = d.services.filter(function(s){ return !s.id||!s.facilityId||!s.service||!s.type; });
      check('all 25 services have id/facilityId/service/type', missing.length===0, missing.length+' missing');
      // All officialSourceUrls are https
      var badUrls = d.services.filter(function(s){ return !s.officialSourceUrl||!s.officialSourceUrl.startsWith('https://'); });
      check('all services have https officialSourceUrl', badUrls.length===0, badUrls.length+' bad');
    }
  }catch(e){
    if(fs.existsSync(f)) ko(f+' valid JSON', e.message);
    else ok(f+' skip (not on this branch)');
  }
});

// 2. HTML: duplicate IDs
console.log('\n=== HTML duplicate ID check ===');
var pages = fs.readdirSync('.').filter(function(f){return f.endsWith('.html');});
pages.forEach(function(p){
  var h = fs.readFileSync(p,'utf8');
  var ids = [];
  var re = /\sid="([^"]+)"/g;
  var m;
  while((m=re.exec(h))!==null) ids.push(m[1]);
  var seen = {};
  var dupes = ids.filter(function(id){ return seen[id]++ > 0; });
  var uniq = [...new Set(dupes)];
  check(p+' no duplicate IDs', uniq.length===0, uniq.join(', '));
});

// 3. HTML: internal links resolve to real files or anchors
console.log('\n=== Internal link targets ===');
var validPages = new Set(pages);
validPages.add('index.html'); // always valid
var brokenLinks = [];
pages.forEach(function(p){
  var h = fs.readFileSync(p,'utf8');
  var re = /href="([^"#?]+\.html)(?:[#?][^"]*)?"/g;
  var m;
  while((m=re.exec(h))!==null){
    var target = m[1];
    // Skip absolute URLs and root-relative paths — those are fine
    if(target.startsWith('http')||target.startsWith('/')) continue;
    if(!validPages.has(target) && !fs.existsSync(target)){
      brokenLinks.push(p+' -> '+target);
    }
  }
});
check('no broken internal HTML links', brokenLinks.length===0, brokenLinks.slice(0,5).join('; '));

// 4. Crisis content preserved
console.log('\n=== Crisis content integrity ===');
var ghelp = fs.readFileSync('get-help.html','utf8');
check('14416 in get-help.html', ghelp.includes('14416'));
check('112 in get-help.html', ghelp.includes('112'));
check('postpartum-psychosis section preserved', ghelp.includes('postpartum'));
check('official DGHS source preserved', ghelp.includes('dghs.mohfw.gov.in'));
check('MHA source preserved', ghelp.includes('mha.gov.in'));

// 5. Breadcrumbs don't appear on index.html
var idx = fs.readFileSync('index.html','utf8');
check('index.html no breadcrumb', !idx.includes('aria-label="Breadcrumb"'));

// 6. Quick exit not removed from any page
pages.forEach(function(p){
  if(p==='offline.html') return; // offline has no nav
  var h = fs.readFileSync(p,'utf8');
  check(p+' quick-exit preserved', h.includes('quick-exit'));
});

// 7. Skip links preserved
pages.forEach(function(p){
  var h = fs.readFileSync(p,'utf8');
  check(p+' skip-link preserved', h.includes('skip-link'));
});

// 8. Footer disclaimer preserved on pages that have a footer
var pagesWithFooter = pages.filter(function(p){
  return fs.readFileSync(p,'utf8').includes('AARAMORA is not therapy');
});
check('footer disclaimer on some pages', pagesWithFooter.length > 0, 'found on: '+pagesWithFooter.join(','));

console.log('\n'+'='.repeat(50));
console.log('PASS: '+pass+'  FAIL: '+fail);
process.exit(fail > 0 ? 1 : 0);
