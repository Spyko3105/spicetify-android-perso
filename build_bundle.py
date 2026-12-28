"""Build the playback variant of the Android Spicetify community port from source."""
import os, sys, pathlib, hashlib, subprocess, zipfile, tempfile, struct
from pathlib import Path
here = Path(__file__).resolve().parent
def check(ok, err):
    if not ok: raise ValueError(err)
def checked(path, expected):
    check(hashlib.sha256(path.read_bytes()).hexdigest()==expected, "Wrong file: "+str(path))
    return path
def classes(x):
    u=lambda n:struct.unpack_from('<I',x,n)[0]
    def string(i):
        o=u(u(60)+4*i)
        while x[o]>=128:o+=1
        return x[o+1:x.index(0,o+1)].decode(errors='ignore')
    return {string(u(u(68)+4*u(u(100)+32*i))) for i in range(u(96))}
def build(src, mpp, sdk, bin):
    checked(mpp,'3d7ea402c433fcd43418ed3e96a57901bbb9292fd3f39b392587f957afa0cb7d')
    rx=checked(here/'rxjava-3.1.10.jar','e9f256f9e805572dd5fd45b140db360d7dc444d0c383049b2d3d7ebf05d84aab')
    rs=checked(here/'reactive-streams-1.0.4.jar','f75ca597789b3dac58f61857b9ac2e1034a68fa672db35055a8fb4509e325f28')
    jar=sdk/'platforms/android-35/android.jar'
    d8=sdk/'build-tools/36.0.0/lib/d8.jar'
    java=src/'extensions/extension/src/main/java'
    def run(*cmd): subprocess.run(cmd,check=True)
    with tempfile.TemporaryDirectory(dir=here) as folder:
        work=Path(folder)
        obj=work/'obj'
        obj.mkdir()
        sources=work/'sources.txt'
        sources.write_text('\n'.join('"'+p.as_posix()+'"' for p in sorted(java.rglob('*.java'))),encoding='utf-8')
        run(bin/'javac','--release','17','-encoding','UTF-8','-classpath',os.pathsep.join(map(str,[jar,rx,rs])),'-d',obj,'@'+str(sources))
        with zipfile.ZipFile(work/'java.jar','w') as archive:
            for p in sorted(obj.rglob('*.class')): archive.write(p,p.relative_to(obj))
        run(bin/'java','-cp',d8,'com.android.tools.r8.D8','--min-api','24','--lib',jar,'--classpath',rx,'--classpath',rs,'--output',work,work/'java.jar')
        ext='extensions/spotify.mpe'
        dex=(work/'classes.dex').read_bytes()
        with zipfile.ZipFile(mpp) as original:
            prior=classes(original.read(ext))
            actual=classes(dex)
            # AGP generates an empty R class. This module has no resource references.
            missing=sorted(c for c in prior-actual if c.startswith('Lapp/') and '$' not in c and c!='Lapp/spicetify/extension/spotify/R;')
            print('Dex classes:',len(actual),'missing:',missing[:8])
            check(not missing, 'Missing extension classes')
            with zipfile.ZipFile(here/'playback.mpp','w',zipfile.ZIP_DEFLATED) as out:
                for name in original.namelist():
                    out.writestr(name,dex if name==ext else original.read(name))
if __name__=='__main__':
    build(*[Path(p).resolve() for p in sys.argv[1:]])
