// SPDX-FileCopyrightText: 2026 GNU APMG contributors
// SPDX-License-Identifier: GPL-3.0-only
// node scripts/test_evaluation_ui.cjs <external-jsdom-directory> <synthetic-html>
// DOM simulation only; not a visual browser or HEIC decoder test.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {JSDOM,VirtualConsole}=require(require('node:path').resolve(process.argv[2]));
const errors=[];
const virtualConsole=new VirtualConsole();
virtualConsole.on('jsdomError',e=>errors.push(e.message));
const dom=new JSDOM(fs.readFileSync(process.argv[3],'utf8'),{
  runScripts:'dangerously',virtualConsole,
  beforeParse(w){w.TextDecoder=TextDecoder;w.URL.createObjectURL=()=> 'blob:synthetic';w.URL.revokeObjectURL=()=>{};w.HTMLAnchorElement.prototype.click=function(){};}
});
try {
 const w=dom.window;const doc=w.document;
 const initial=JSON.parse(JSON.stringify(w.prepareReferences()));
 assert.equal(initial.photos[0].objects,null);
 assert.equal(initial.photos[0].ocr_text,null);
 assert.equal(initial.photos[0].description_adequate,null);
 assert.equal(w.__injected,undefined);
 assert.equal(doc.querySelectorAll('script').length,1);
 doc.getElementById('objects-reviewed-0').checked=true;
 doc.getElementById('export').click();
 assert.match(doc.getElementById('message').textContent,/annotateur/);
 doc.getElementById('actor').value='synthetic reviewer';
 let data=JSON.parse(JSON.stringify(w.prepareReferences()));
 assert.deepEqual(data.photos[0].objects,[]);
 doc.getElementById('objects-0').value='planeur\narbre';
 doc.getElementById('ocr-reviewed-0').checked=true;
 doc.getElementById('ocr-0').value='C-FABC';
 doc.getElementById('description_adequate-0').value='true';
 data=JSON.parse(JSON.stringify(w.prepareReferences()));
 assert.deepEqual(data.photos[0].objects,['planeur','arbre']);
 assert.equal(data.photos[0].ocr_text,'C-FABC');
 assert.equal(data.photos[0].description_adequate,true);
 assert.equal(data.photos[0].description_hallucination,null);
 fs.writeFileSync(process.argv[3]+'.exported.json',JSON.stringify(data,null,2)+'\n');
 doc.getElementById('objects-reviewed-0').checked=false;
 assert.equal(w.prepareReferences().photos[0].objects,null);
 doc.getElementById('export').click();
 assert.match(doc.getElementById('message').textContent,/Download requested/);
 assert.deepEqual(errors,[]);
 console.log('Synthetic annotation DOM: unannotated/empty/edit/export/text-injection states passed.');
} finally {dom.window.close();}
