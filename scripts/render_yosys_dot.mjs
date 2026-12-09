// Render the exact DOT emitted by Yosys show; no hand-drawn connectivity.
import {readFile,writeFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
const {instance}=await import(pathToFileURL(process.argv[2]).href);
const viz=await instance();
const source=await readFile(process.argv[3],'utf8');
const result=viz.renderString(source,{format:'svg',engine:'dot'});
await writeFile(process.argv[4],result);
