const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:300},deviceScaleFactor:1});
for(const [f,o] of [["op1211c","/home/claude/blvlblog/wp-content/uploads/2026/12/blvl-tcg-daily-20261211-kumamoto.jpg"]]){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(500);const h=await p.evaluate(()=>Math.ceil(document.querySelector('.foot').getBoundingClientRect().bottom+56));await p.setViewportSize({width:1200,height:h});await p.screenshot({path:o,type:'jpeg',quality:86});}
await b.close()})()
