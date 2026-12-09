// Compatibility loader for the original web/index.html teaching page.
const teachingScript=document.createElement('script');
teachingScript.src=new URL('../dashboard/static/teaching.js',document.currentScript.src).href;
teachingScript.onload=()=>{if(document.readyState==='complete'&&typeof window.onload==='function')window.onload();};
document.head.appendChild(teachingScript);
