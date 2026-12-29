// يجمع اللعبة في مجلد www مع المكتبة والخطوط محليًا، فيعمل التطبيق دون إنترنت
import {readFileSync,writeFileSync,mkdirSync,rmSync,copyFileSync} from 'node:fs';
import {build} from 'esbuild';
const at=p=>new URL(p,import.meta.url),GAME='../../desert-rally-واقعية/'; // النسخة الواقعية من اللعبة
rmSync(at('www'),{recursive:true,force:true});mkdirSync(at('www/fonts'),{recursive:true});
let html=readFileSync(at(GAME+'index.html'),'utf8');
const swap=(re,text)=>{if(!re.test(html))throw new Error(`لم يوجد في index.html: ${re}`);html=html.replace(re,()=>text)};
const RANGE={arabic:'U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FEFC',latin:'U+0000-00FF,U+2000-206F,U+2122'};
const face=(family,file,weight)=>Object.entries(RANGE).map(([set,range])=>{const n=`${file}-${set}-${weight}-normal.woff2`;copyFileSync(at(`node_modules/@fontsource/${file}/files/${n}`),at(`www/fonts/${n}`));
  return`@font-face{font-family:${family};font-weight:${weight};font-display:swap;src:url(fonts/${n}) format("woff2");unicode-range:${range}}`}).join('');
swap(/<link rel="stylesheet" href="https:\/\/fonts\.googleapis[^>]+>/,`<style>${face('Lalezar','lalezar',400)}${face('Cairo','cairo',600)}${face('Cairo','cairo',800)}</style>`);
swap(/<script src="https:\/\/cdn\.jsdelivr[^>]+><\/script>/,'<script src="native.js"></script>\n<script src="three.min.js"></script>');
html=html.replace(/<link[^>]+(preconnect|dns-prefetch)[^>]*>\n?/g,'');
if(/(src|href)="https?:/.test(html))throw new Error('بقي رابط خارجي في الصفحة');
writeFileSync(at('www/index.html'),html);copyFileSync(at('node_modules/three/build/three.min.js'),at('www/three.min.js'));
if(!html.includes('<script src="art.js"></script>'))throw new Error('لم يوجد art.js في الصفحة');copyFileSync(at(GAME+'art.js'),at('www/art.js')); // السماء والخامات
await build({entryPoints:[at('src/native.js').pathname],bundle:true,minify:true,format:'iife',outfile:at('www/native.js').pathname,logLevel:'error'});
console.log('www جاهز');
