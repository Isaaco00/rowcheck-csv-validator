import csv
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    for name, mapped, expected, rows in [
        ('good',False,0,[]), ('broken',False,1,[4,4,5,6]),
        ('alternate',False,1,[1]), ('alternate',True,0,[])]:
        src=Path('samples',name+'.csv')
        original=src.read_bytes()
        report=Path(tmp,name+str(mapped)+'.csv')
        cmd=[sys.executable,'rowcheck.py',str(src),'--report',str(report)]
        if mapped:
            cmd+=['--mapping','samples/map.json']
        result=subprocess.run(cmd,capture_output=True,text=True)
        print(result.stdout.strip(),'| exit',result.returncode)
        assert result.returncode==expected, result.stderr
        with report.open() as f:
            assert [int(r['row']) for r in csv.DictReader(f)]==rows
        assert src.read_bytes()==original
        Path('evidence',report.name).write_bytes(report.read_bytes())
    result=subprocess.run([sys.executable,'rowcheck.py',str(src),'--report',str(src)],capture_output=True)
    assert result.returncode==2 and src.read_bytes()==original
    print('PASS byte comparisons and blocked source overwrite')
