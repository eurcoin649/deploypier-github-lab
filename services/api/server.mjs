import http from 'node:http';
const revision=2;
http.createServer((req,res)=>{
 res.setHeader('content-type','application/json; charset=utf-8');
 if(req.url==='/health'){res.end(JSON.stringify({ok:true}));return;}
 if(req.url!=='/'){res.statusCode=404;res.end(JSON.stringify({ok:false}));return;}
 res.end(JSON.stringify({ok:true,runtime:'github-lab-node',revision,message:process.env.APP_MESSAGE||'GitHub V1'}));
}).listen(Number(process.env.PORT||8080),'0.0.0.0');
