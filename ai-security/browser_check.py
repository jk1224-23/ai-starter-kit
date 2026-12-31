"""Run with installed Chrome on a hosted Linux runner."""
import shutil
import subprocess
import tempfile
from pathlib import Path

chrome = shutil.which('google-chrome') or shutil.which('chromium')
html = Path(__file__).with_name('index.html').read_text()
checks = """
<script>
['patient','approval','timeout','injection','stale','budget','outage','generated'].forEach((word,index)=>{
  by('usecase').value=word;
  by('usecase').dispatchEvent(new Event('input'));
  by('show').click();
  if(by('tag').textContent!=='PS-0'+(index+1) || !by('controls').children.length ||
     !by('sources').children.length || document.documentElement.scrollWidth>innerWidth)
     throw Error(word);
});
document.title='Passed eight selections';
</script>
"""
with tempfile.TemporaryDirectory() as directory:
    file = Path(directory)/'check.html'
    file.write_text(html.replace('</html>',checks+'</html>'))
    for width in (375,844,1440):
        out = subprocess.run([chrome,'--headless','--disable-gpu','--no-sandbox',
            '--user-data-dir='+directory+'/profile',f'--window-size={width},800',
            '--dump-dom',file.as_uri()],capture_output=True,text=True,timeout=30,check=True)
        if '<title>Passed eight selections</title>' not in out.stdout:
            raise RuntimeError(f'Browser check failed at {width}: {out.stderr[-500:]}')
        print('Eight selections passed at requested width',width)
