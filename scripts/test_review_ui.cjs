// SPDX-FileCopyrightText: 2026 GNU APMG contributors
// SPDX-License-Identifier: GPL-3.0-only
// Synthetic DOM test only. Arguments: external jsdom directory, synthetic page.
const fs=require('node:fs');const assert=require('node:assert/strict');
const {JSDOM}=require(require('node:path').resolve(process.argv[2]));
let exported;
const dom=new JSDOM(fs.readFileSync(process.argv[3],'utf8'),{runScripts:'dangerously',
 beforeParse(w){
  w.Blob=class{constructor(parts){this.content=parts.join('')}};
  w.URL.createObjectURL=b=>{exported=JSON.parse(b.content);return 'blob:synthetic'};
  w.URL.revokeObjectURL=()=>{};w.HTMLAnchorElement.prototype.click=function(){};
  Object.defineProperty(w.crypto,'randomUUID',{value:require('node:crypto').randomUUID});
 }});
try{
 const doc=dom.window.document;
 const button=text=>[...doc.querySelectorAll('button')].find(b=>b.textContent.startsWith(text));
 assert(doc.querySelector('#export').disabled);
 assert.match(button('Valider ces mots-clés').textContent,/Confirm these keywords/);
 doc.querySelector('.choice input').click();button('Valider ces mots-clés').click();
 assert(!doc.querySelector('#export').disabled);
 button('Retirer').click();assert(doc.querySelector('#export').disabled);
 doc.querySelector('.choice input').click();button('Valider ces mots-clés').click();doc.querySelector('#export').click();
 assert.equal(exported.decisions[0].action,'accept');
 button('Rejeter la proposition').click();doc.querySelector('#export').click();
 assert.equal(exported.decisions[0].action,'reject');
 const search=doc.querySelector('input[type=search]');search.value='automobile';
 search.dispatchEvent(new dom.window.Event('input'));
 const car=[...doc.querySelectorAll('.choice')].find(c=>c.textContent.includes('Automobiles'));
 assert(car);car.querySelector('input').click();button('Valider ces mots-clés').click();doc.querySelector('#export').click();
 assert.equal(exported.decisions[0].action,'correct');
 assert.equal(exported.decisions[0].concept_uris[0],'http://vocab.getty.edu/aat/300178739');
 console.log('Bilingual review DOM: select, invalidate, accept, reject, correct and export passed.');
}finally{dom.window.close();}
