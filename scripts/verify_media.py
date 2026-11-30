"""Verify downloaded/extracted media against the release checksums (standard library)."""
import argparse,csv,hashlib
from pathlib import Path
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--media-root',required=True,type=Path);ap.add_argument('--manifest',type=Path,default=Path(__file__).resolve().parents[1]/'manifest/MEDIA_MANIFEST.csv');args=ap.parse_args();root=args.media_root.resolve();ok=bad=missing=0
 with args.manifest.open(encoding='utf-8-sig',newline='') as f:
  for x in csv.DictReader(f):
   p=(root/x['path']).resolve()
   if not p.is_relative_to(root):raise ValueError('Manifest path outside media root')
   if not p.is_file():missing+=1;print('MISSING',x['path']);continue
   if p.stat().st_size!=int(x['bytes']) or digest(p)!=x['sha256']:bad+=1;print('MISMATCH',x['path'])
   else:ok+=1
 print(f'ok={ok} mismatch={bad} missing={missing}');return 1 if bad or missing else 0
if __name__=='__main__':raise SystemExit(main())
