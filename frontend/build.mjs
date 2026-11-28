import {copyFileSync, mkdirSync, readFileSync, writeFileSync} from 'node:fs';
import {buildSync} from 'esbuild';
import {compile} from 'tailwindcss';

mkdirSync('dist/assets', {recursive:true});
copyFileSync('index.html', 'dist/index.html');
buildSync({entryPoints:['src.jsx'],bundle:true,jsx:'automatic',minify:true,outfile:'dist/assets/app.js'});
const css=readFileSync('style.css','utf8');
const utilities=await compile('@tailwind utilities;');
writeFileSync('dist/assets/app.css',utilities.build(['flex','items-center','gap-2','shrink-0'])+'\n'+css);
