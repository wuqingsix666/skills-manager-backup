"""Read/search the preserved upstream ZIP without installing or executing it."""
import argparse, fnmatch, json, sys, zipfile
from pathlib import Path, PurePosixPath

def main():
    root=Path(__file__).resolve().parents[1]
    def positive(value):
        number=int(value)
        if number<1:raise argparse.ArgumentTypeError('must be a positive integer')
        return number
    ap=argparse.ArgumentParser(description=__doc__);sp=ap.add_subparsers(dest='action',required=True)
    p=sp.add_parser('list');p.add_argument('--glob',default='*');p.add_argument('--limit',type=positive,default=100)
    p=sp.add_parser('read');p.add_argument('path');p.add_argument('--max-chars',type=positive,default=30000)
    p=sp.add_parser('search');p.add_argument('text');p.add_argument('--glob',default='*.md');p.add_argument('--limit',type=positive,default=30)
    p=sp.add_parser('extract');p.add_argument('path');p.add_argument('--out',required=True)
    args=ap.parse_args()
    try:meta=json.loads((root/'upstream'/'provenance.json').read_text(encoding='utf-8'))
    except (OSError,ValueError) as e:ap.error('Missing or unreadable upstream/provenance.json; keep the complete skill folder. '+str(e))
    if not meta.get('archive_file'):ap.error('The upstream snapshot is incomplete: archive_file is absent.')
    archive=root/meta['archive_file']
    if not archive.is_file():ap.error('Source archive is missing; keep upstream/ together with this skill.')
    if not zipfile.is_zipfile(archive):ap.error('Source archive is not a readable ZIP; verify the package checksum.')
    if hasattr(args,'path'):args.path=str(PurePosixPath(args.path.replace('\\','/')))
    if hasattr(args,'glob'):args.glob=args.glob.replace('\\','/')
    with zipfile.ZipFile(archive) as z:
        entries={'/'.join(PurePosixPath(i.filename).parts[1:]):i for i in z.infolist() if not i.is_dir()}
        if args.action=='list':
            count=0
            for rel,i in entries.items():
                if fnmatch.fnmatchcase(rel,args.glob):
                    print(f'{i.file_size:>10}  {rel}');count+=1
                    if count>=args.limit:break
        elif args.action in {'read','extract'}:
            if args.path not in entries: ap.error('Path absent from archive; run list first.')
            data=z.read(entries[args.path])
            if args.action=='read':
                if b'\x00' in data[:4096]:ap.error('Binary input; use extract to a chosen output file.')
                text=data.decode('utf-8',errors='replace')
                print(text[:args.max_chars])
                if len(text)>args.max_chars:print(f'[Output truncated to {args.max_chars} characters; extract retains complete bytes.]',file=sys.stderr)
            else:
                out=Path(args.out).resolve()
                if out.exists():ap.error('Output exists; choose a new output path.')
                if out==archive.resolve():ap.error('Cannot replace archive.')
                out.parent.mkdir(parents=True,exist_ok=True)
                try:
                    with out.open('xb') as stream:stream.write(data)
                except FileExistsError:ap.error('Output exists; choose a new output path.')
                print(out)
        else:
            count=0;skipped=0
            for rel,i in entries.items():
                if not fnmatch.fnmatchcase(rel,args.glob):continue
                if i.file_size>8_000_000:skipped+=1;continue
                data=z.read(i)
                if b'\x00' in data[:4096]:continue
                for no,line in enumerate(data.decode('utf-8',errors='replace').splitlines(),1):
                    if args.text.casefold() in line.casefold():
                        print(f'{rel}:{no}: {line[:500]}');count+=1
                        if count>=args.limit:
                            print(f'[Stopped after {args.limit} matching lines. Use read/extract for complete content.]',file=sys.stderr)
                            if skipped:print(f'[Skipped {skipped} matching files larger than 8 MB; list/extract can access them.]',file=sys.stderr)
                            return
            if skipped:print(f'[Skipped {skipped} matching files larger than 8 MB; list/extract can access them.]',file=sys.stderr)

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
