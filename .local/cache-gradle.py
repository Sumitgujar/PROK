from pathlib import Path
import hashlib, shutil
name='gradle-9.5.0-bin'
url='https://services.gradle.org/distributions/'+name+'.zip'
n=int.from_bytes(hashlib.md5(url.encode()).digest(),'big')
code=''
while n:
 n,d=divmod(n,36)
 code="0123456789abcdefghijklmnopqrstuvwxyz"[d]+code
folder=Path('.local/gradle/wrapper/dists')/name/code
src=Path('.local/tools')/(name+'.zip')
if hashlib.file_digest(src.open('rb'),'sha256').hexdigest()!=Path('.local/tools/gradle.sha').read_text().strip():
 raise SystemExit('Incomplete')
folder.mkdir(parents=True,exist_ok=True)
shutil.copy(src,folder/src.name)
