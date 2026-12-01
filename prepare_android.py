from pathlib import Path
import shutil
p=Path('android/app/src/main')
for f in (p/'res').glob('mipmap*/ic_launcher*.png'):
    shutil.copyfile('www/icon-512.png',f)
m=p/'AndroidManifest.xml'; s=m.read_text().replace('android:launchMode="singleTask"','android:launchMode="singleTask" android:windowSoftInputMode="adjustResize"'); m.write_text(s)
