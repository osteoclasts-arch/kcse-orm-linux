from pathlib import Path
import os,sys,subprocess,time,re,json
m=os.environ['MODE'];n=int(os.environ['N'])
assert 1<=n<=24 and m in ('full','reduced','pilot')
lists={'full':'aggregation annotations composite_pk foreign_object queries update select_for_update prefetch_related'.split(),'reduced':Path('nested.txt').read_text().splitlines()}
assert len(set(lists['reduced']))==289
for i in range(n):
    for k in (['full','reduced'] if m=='pilot' else [m]):
        start=time.monotonic()
        r=subprocess.run([sys.executable,'tests/runtests.py','--parallel','1','-v1',*lists[k]],cwd='src',env=dict(os.environ,PYTHONPATH=str(Path('src').resolve())),capture_output=True,text=True)
        elapsed=time.monotonic()-start
        s=r.stdout+r.stderr
        print(s[-1000:])
        a=re.search(r'Ran (\d+) tests in ([.\d]+)s',s)
        assert r.returncode==0 and 'OK' in s and a and int(a[1])=={'full':1107,'reduced':289}[k]
        print('RESULT '+json.dumps([k,i,elapsed,float(a[2]),int(a[1])]),flush=True)
