// v469 同じ名前の関数がグローバルで 2 回宣言されていないか(後のほうが前を上書きする)。使い方: npm i acorn; node tests/dupfn469.js sumo_manager_vNNN.html
const fs=require('fs'),acorn=require('acorn');
const s=fs.readFileSync(process.argv[2],'utf8');
const re=/<script>([\s\S]*?)<\/script>/g;let m,i=0;const D={};let bad=0;
while((m=re.exec(s))){i++;let ast;try{ast=acorn.parse(m[1],{ecmaVersion:'latest',allowReturnOutsideFunction:true});}catch(e){bad++;continue;}
 for(const n of ast.body){if(n.type==='FunctionDeclaration'){(D[n.id.name]=D[n.id.name]||[]).push(i);}
  if(n.type==='VariableDeclaration'&&n.kind!=='var'){for(const d of n.declarations)if(d.id.name)(D['let:'+d.id.name]=D['let:'+d.id.name]||[]).push(i);}}}
const dup=Object.entries(D).filter(([k,v])=>!k.startsWith('let:')&&v.length>1);
console.log('scripts',i,'parsefail',bad,'global funcs',Object.keys(D).filter(k=>!k.startsWith('let:')).length,'dups',dup.length);
dup.forEach(([k,v])=>console.log(k,v.join(',')));
