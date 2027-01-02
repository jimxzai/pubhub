const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
;(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'})
 try {
  const p=await browser.newPage({viewport:{width:375,height:744}})
  await p.route(/^https?:/,r=>r.abort())
  await p.goto(pathToFileURL(path.resolve(process.argv[2],'html/john.html')).href)
  await p.locator('#answer1').fill('腓力邀請拿但業來看。')
  await p.locator('#answer2').fill('讀經筆記'.repeat(16))
  await p.locator('#answer3').fill('第一行\n第二行\n第三行')
  await p.emulateMedia({media:'print'})
  await p.pdf({path:process.argv[3],preferCSSPageSize:true,printBackground:true})
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
