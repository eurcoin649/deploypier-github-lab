import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
import isNumber from 'is-number';
const revision=1;
const dependencyOK=isNumber('42')&&!isNumber('DeployPier');
let build={built:false};try{build=JSON.parse(readFileSync('build.json','utf8'));}catch{}
createServer((req,res)=>{const path=new URL(req.url,'http://localhost').pathname;let code=200,data;
 if(path==='/health'){data={ok:dependencyOK};code=dependencyOK?200:503;}
 else if(path==='/build'){data=build;code=build.built?200:503;}
 else if(path==='/'){data={ok:dependencyOK,runtime:'github-ci-node',revision,message:process.env.APP_MESSAGE||'CI LAB',dependency:'is-number',dependencyOK,built:build.built};}
 else{code=404;data={ok:false};}
 res.writeHead(code,{'content-type':'application/json'});res.end(JSON.stringify(data));
}).listen(Number(process.env.PORT||8080),'0.0.0.0');
