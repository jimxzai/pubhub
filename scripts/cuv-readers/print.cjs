const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url')
const root=path.resolve(process.argv[2])
async function run(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'})
 try{
  const page=await browser.newPage()
  await page.route(/^https?:/,r=>r.abort())
  const report={}
  for(const key of [...Object.keys(JSON.parse(fs.readFileSync(path.join(root,'proof.json'))).books),'index']){
   const url=pathToFileURL(path.join(root,key==='index'?'index.html':'html/'+key+'.html')).href
   await page.goto(url)
   await page.evaluate(()=>document.fonts.ready)
   await page.emulateMedia({media:'screen'})
   for(const width of [320,390,1024]){
    await page.setViewportSize({width,height:850})
    const bad=await page.evaluate(()=>[...document.querySelectorAll('body,section,.toc a,.verses,article,nav,header,footer')].filter(el=>el.scrollWidth>el.clientWidth+1).map(el=>el.id||el.innerText.slice(0,20)))
    if(bad.length)throw Error([key,width,...bad])
   }
   if(key==='index')continue
   await page.emulateMedia({media:'print'})
   const sizes=await page.evaluate(()=>{
     const stats=[]
     for(const a of document.querySelectorAll('a[href^="#"]'))if(!document.getElementById(a.hash.slice(1)))throw Error(a.hash)
     for(const s of document.querySelectorAll('.sheet')){
       const footer=s.querySelector('footer')
       const excess=()=>footer?Math.round(footer.getBoundingClientRect().bottom-s.getBoundingClientRect().bottom+30):0
       const v=s.querySelector('.verses')
       if(s.querySelector(".compare"))stats.push(24)
       if(v){
         let size=22
         while(excess()>0 && size>17){size-=0.5;v.style.setProperty('--size',size+'px')}
         stats.push(size)
       }
       if(excess()>0||s.scrollHeight>840||s.scrollWidth>576)throw Error([s.id,excess(),s.scrollHeight,s.scrollWidth])
       for(const a of s.querySelectorAll('.toc a,h2,header,footer,.verses p'))if(a.scrollWidth>a.clientWidth+1)throw Error(a.innerText.slice(0,30))
     }
     return stats
   })
   report[key]=sizes
   await page.pdf({path:path.join(root,'pdf',key+'.pdf'),printBackground:true,preferCSSPageSize:true,tagged:true,outline:true})
   console.log(key,sizes.length,Math.min(...sizes))
  }
  fs.writeFileSync(path.join(root,'type.json'),JSON.stringify(report))
 } finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
