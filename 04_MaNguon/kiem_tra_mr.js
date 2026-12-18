const fs = require('node:fs'), assert = require('node:assert/strict');
const html = fs.readFileSync(__dirname+'/../06_Demo/Demo_Verra_B01.html','utf8');
assert(!html.includes('zerocarbon.one'));
const docs = JSON.parse(html.match(/window.carbonDocuments = (\[.*?\]);/)[1]);
const fn = html.match(/function evidenceTarget\(doc,page\) \{[^}]+\}/)[0];
const target = require('node:vm').runInNewContext('('+fn+')',{}, {timeout:1000});
assert.equal(docs.length,17);
for(const [code,start] of Object.entries({2548:'2023-07-01',2581:'2022-11-01',3244:'2023-07-01',3836:'2023-07-01'})){
 const d=docs.find(d=>d.code==code && d.start===start);
 assert(d);
 const url='https://registry.verra.org/verra/public/program/VCS/projects/'+code;
 assert.equal(target(d,1),url);assert.equal(target(d,null),url);
 console.log('PASS', d.key,d.start,d.end,url);
}
