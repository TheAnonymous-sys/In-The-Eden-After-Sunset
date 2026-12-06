"""Build a compatibility test archive from the original, pinned release ZIP."""
import argparse
from copy import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

BASE_SHA256 = '91fc018b282df009f0a1d1c1a129566f17138d1db5d3ca854dd09bd9df49a354'

def build(source, dest):
    if source.resolve() == dest.resolve():
        raise ValueError('Input and output must be different')
    if hashlib.sha256(source.read_bytes()).hexdigest() != BASE_SHA256:
        raise ValueError('Not the pinned official 1.0.9 archive')
    with ZipFile(source) as src:
        if src.testzip() is not None:
            raise ValueError('Invalid input ZIP')
        names = src.namelist()
        if len(names) != len(set(names)):
            raise ValueError('Duplicate ZIP entries')
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or '\\' in name:
                raise ValueError('Unsafe ZIP path')
        manifest = json.loads(src.read('boot.json'))
        if manifest['version'] != '1.0.9':
            raise ValueError('Unexpected base version')
        deps = manifest['dependenceInfo']
        old_deps = [d for d in deps if d['modName'] == 'Simple Frameworks']
        if len(old_deps) != 1 or any(d['modName'] == 'maplebirch' for d in deps):
            raise ValueError('Unexpected framework declaration')
        old_deps[0].update(modName='maplebirch', version='5.6.2')
        manifest['version'] = '1.0.9+compat.1'
        rules = [a for a in manifest['addonPlugin'] if a['modName'] == 'TweeReplacer'][0]['params']
        if len(rules) != 22:
            raise ValueError('Unexpected patch count')
        # Migrate stale control-flow anchors; keep all other replacement text intact.
        old = '<<elseif ($edenfreedom is 2 and $edendays gte 8 and Time.hour gte 6)'
        new = '<<elseif edenFreedomStatus() gte 1 and Time.hour gte 6>>'
        a = rules[2]
        if a['passage'] != 'Eden Clearing' or not all(a[k].endswith(old) for k in ('findString', 'replace')):
            raise ValueError('Unexpected condition anchor')
        for key in ('findString', 'replace'):
            a[key] = a[key][:-len(old)] + new
        b = rules[17]
        if b['passage'] != 'Cabin Actions' or b['findString'] != '<</if>>\n</div>' or b['replace'] != '<</if>>\n<</if>></div>':
            raise ValueError('Unexpected closing anchor')
        end = '|Eden Cabin]]>><<endevent>><</link>>\n<</if>>'
        b['findString'] = end
        b['replace'] = end + '\n<</if>>'
        files = {x for k, v in manifest.items() if isinstance(v, list) and ('FileList' in k or k == 'additionFile') for x in v}
        if files - set(names):
            raise ValueError('Manifest contains missing files')
        dest.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(dest, 'w') as out:
            out.comment = src.comment
            for entry in src.infolist():
                data = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode() if entry.filename == 'boot.json' else src.read(entry)
                out.writestr(copy(entry), data)
        with ZipFile(dest) as out:
            if out.testzip() is not None or out.namelist() != names:
                raise ValueError('Output validation failed')
            changed = [n for n in names if src.read(n) != out.read(n)]
            if changed != ['boot.json']:
                raise ValueError(f'Unexpected changed entries: {changed}')
        print(f'Validated {len(names)} entries; only boot.json changed.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('dest', type=Path)
    args = parser.parse_args()
    build(args.source, args.dest)
