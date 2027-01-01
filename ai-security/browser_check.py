"""Verify real CSS viewport sizes using same-document frames in Chrome."""
import html
import shutil
import subprocess
import tempfile
from pathlib import Path

chrome = shutil.which('google-chrome') or shutil.which('chromium')
guide = Path(__file__).with_name('index.html').read_text()
checks = """
<script>
window.onload = () => {
 const frame = document.querySelector('iframe');
 const doc = frame.contentDocument;
 const by = id => doc.getElementById(id);
 const check = (ok, label) => {if (!ok) throw Error(label)};
 check(frame.contentWindow.innerWidth === frame.width * 1, 'viewport');
 doc.querySelectorAll('details').forEach(d=>d.open=true);
 ['patient','approval','timeout','injection','stale','budget','outage','generated'].forEach((word,index)=>{
   by('usecase').value=word;
   by('usecase').dispatchEvent(new Event('input'));
   by('show').click();
   check(by('tag').textContent==='PS-0'+(index+1),word);
   check(doc.activeElement===by('heading'),'focus');
   check(by('controls').children.length && by('sources').children.length,'content');
   check(by('validation').querySelectorAll('p').length===(index?2:10),'scenarios');
   check(doc.documentElement.scrollWidth<=frame.clientWidth,'overflow '+word);
 });
 by('usecase').value='patient approval';
 by('usecase').dispatchEvent(new Event('input'));
 check(by('hint').textContent.includes('PS-01, PS-02'),'ambiguous');
 by('risk').selectedIndex=1;
 by('show').click();
 check(by('tag').textContent==='PS-02','manual override');
 by('goal').value='buy a book';
 by('begin').click();
 by('generate').click();
 check(by('findings').children.length===7 && by('findings').textContent.includes('$100'),'book plan');
 check(doc.documentElement.scrollWidth<=frame.clientWidth,'assessment overflow');
 by('revise').click();
 by('q1').value='N';
 by('q1').dispatchEvent(new Event('input'));
 check(by('q2').parentElement.style.display==='none','adaptive retry');
 by('generate').click();
 check(!by('findings').textContent.includes('PS-03'),'hidden retry');
 by('restart').click();
 by('goal').value='Water the greenhouse';
 by('begin').click();
 by('generate').click();
 check(by('why').textContent.includes('8 capabilities to confirm'),'unknown task');
 const svg=doc.querySelector('svg').getBoundingClientRect();
 for(const t of doc.querySelectorAll('svg text')){
   const r=t.getBoundingClientRect();
   check(r.left>=svg.left && r.right<=svg.right && r.bottom<=svg.bottom,'diagram');
 }
 document.title='Passed eight selections';
};
</script>
"""
with tempfile.TemporaryDirectory() as directory:
    file = Path(directory)/'check.html'
    for width,height in [(320,640),(375,812),(768,1024),(844,390),(1440,900)]:
        file.write_text(f'<!doctype html><meta charset="utf-8"><iframe width="{width}" '
                        f'height="{height}" srcdoc="{html.escape(guide)}"></iframe>'+checks)
        out = subprocess.run([chrome,'--headless','--disable-gpu','--no-sandbox',
            '--user-data-dir='+directory+'/profile','--enable-logging=stderr',
            '--dump-dom',file.as_uri()],capture_output=True,text=True,timeout=30,check=True)
        if '<title>Passed eight selections</title>' not in out.stdout:
            raise RuntimeError(f'Browser check failed at {width}: {out.stderr[-1200:]}')
        print('Eight selections passed at',width,height)
