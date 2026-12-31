#!/usr/bin/env python3
"""Archive validation — run in CI on every push/PR.

Structural rules plus anti-abuse limits:
- every JSON file matches its schema
- a run folder may contain ONLY: run.json, the declared movie file, notes.md,
  and declared attachments under attachments/ (no stray files)
- movie <= 100 MB (what a git host will hold; intake stops at 32 MB) ·
  notes <= 1 MB (the archivist intake enforces a stricter 256 KB on native
  submissions; the wider CI bound leaves room for large imported-run notes)
- attachments: <= 8 files, each <= 128 KB, <= 512 KB total, allowlisted
  text extensions only, valid UTF-8, and never matching the declared ROM hash;
  or a save file / memory card (SAVE_ATTACH_EXT) <= 32 MiB; or a .zip holding
  allowlisted text attachments and/or save files (<= 64 entries, safe names,
  text entries valid UTF-8 <= 128 KB each and counted in the 512 KB text total,
  save entries <= 32 MiB each and counted in the 64 MiB save total)
- community rosters: reproduction screenshots are real images (magic bytes
  checked) under reproductions/, <= 512 KB each / <= 8 MB per run; no author
  may reproduce or verify their own run; one live act per user per roster;
  the stored status field must match what the rosters derive (status cannot
  lie)
- dispute cases: verifier snapshot is fixed at open time and every listed
  verifier must exist in the verifications roster; votes only from the
  snapshot, one per verifier; the stored case status must match what the
  votes derive (majority reaffirm -> closed; majority impossible or all
  voted without one -> upheld); an upheld case implies every snapshot
  verification is invalidated
"""
import hashlib
import json
import re
import os
import pathlib
import sys

if sys.platform == 'win32' and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

try:
    import jsonschema
except ImportError:
    jsonschema = None   # fatal below unless explicitly waived

ROOT = pathlib.Path(__file__).parent
# Every text attachment intake accepts: documentation, configuration,
# scripts, memory watches, cheats, subtitles, logs and diffs. Same peril as
# the movie list below, and the same cure: regenerated from
# archivist/settings.py ATTACH_EXTS in the website repository.
ALLOWED_ATTACH_EXT = {
    '.ahk', '.asm', '.ass', '.avs', '.bat', '.bpt', '.c', '.cfg',
    '.cht', '.clt', '.conf', '.cpp', '.cs', '.csv', '.dbg', '.diff',
    '.gdb', '.h', '.htm', '.html', '.ini', '.java', '.js', '.json',
    '.lay', '.log', '.lst', '.lua', '.map', '.md', '.nl', '.pat',
    '.patch', '.pl', '.properties', '.ps1', '.py', '.rb', '.sh',
    '.srt', '.ssa', '.sym', '.sync', '.tcl', '.toml', '.ts', '.txt',
    '.uae', '.vbs', '.watch', '.wch', '.xml', '.yaml', '.yml', '.ytt'}
# Every movie format the archivist knows, parsed or merely recognised: an
# author may attach a second movie of any of them, and intake accepts what
# this list refuses at its peril (a .chimeraProject attachment archived
# fine and then failed the archive here). Regenerated from
# movieparse.PARSERS | movieparse.KNOWN_UNPARSED.
MOVIE_ATTACH_EXT = {
    '.3ct', '.bk2', '.bkm', '.chimeraproject', '.ctas', '.ctm', '.dft',
    '.dof', '.dsm', '.dtm', '.fbm', '.fcm', '.fm2', '.fm3', '.fmv', '.gbmv',
    '.gmtas', '.gmv', '.gzm', '.hltas', '.htas', '.inputs', '.itf', '.jrsr',
    '.lmp', '.lsmv', '.ltm', '.m64', '.mar', '.mc2', '.mcm', '.mctas',
    '.mmv', '.nmv', '.omr', '.otts', '.p2m2', '.p2tas', '.pjm', '.pxm',
    '.qtas', '.rec', '.replay', '.ronr', '.smv', '.srctas', '.tas',
    '.tasproj', '.vbm', '.vmv', '.wtf', '.ymv', '.zmv'}
# Save files and memory cards: binary attachments a run may need to replay
# (a PS2 memory card for a PCSX2 run, a battery save for a cartridge game).
# Each type is what an emulator writes for a save a TAS starts from:
#   .ps2            PCSX2 memory card (8,650,752 bytes for a standard 8 MB card)
#   .mcd .mcr .mc   PS1 memory cards (DuckStation, Mednafen/Beetle, PCSX-style)
#   .sav            battery save (GBA/GB/GBC, Nintendo DS, Dolphin, many others)
#   .srm            RetroArch and bsnes/Snes9x SRAM
#   .eep .sra .fla  Nintendo 64 EEPROM, SRAM and Flash RAM (Mupen64, Project64)
#   .gci            GameCube single-save file (Dolphin)
#   .raw            GameCube memory card image (Dolphin; 16 MiB for the largest)
#   .dsv            DeSmuME save
# Left out on purpose: .bin, which is far too generic (a ROM, a BIOS or any
# blob would pass as a "save").
# Intake reads this list from here (archivist/settings.py).
SAVE_ATTACH_EXT = {
    '.dsv', '.eep', '.fla', '.gci', '.mc', '.mcd', '.mcr', '.ps2', '.raw',
    '.sav', '.sra', '.srm'}
# A container that may hold allowlisted text attachments (scripts, configs,
# etc.) and/or save files, and nothing else. A .zip is read from its listing
# and streamed through memory, never unpacked to disk. (.7z is not read: the
# Python standard library cannot, and the site depends on no package that can.)
SAVE_ARCHIVE_EXT = {'.zip'}
# One save file (or one save file inside a .zip): a GameCube memory card of the
# largest common size is exactly 16 MiB, a standard PS2 card is 8.25 MiB and
# the larger PCSX2 card is 17,301,504 bytes; 32 MiB leaves room for all of
# them. Each file stays under GitHub's 50 MB warning and 100 MB refusal.
SAVE_MAX_EACH = 32 * 1024 * 1024
# All the save files of one run, a .zip counted by what is inside it. The
# archive is plain Git (no LFS) and GitHub refuses a file over 100 MB and
# warns over 50 MB. No single file reaches either (32 MiB at most), and 64 MiB
# for a whole run allows two large cards. Cards are mostly empty space, so a
# clone pays far less than that.
SAVE_MAX_TOTAL = 64 * 1024 * 1024
# Files in one .zip: enough for a multi-file Lua/script bundle or saves, never
# a bomb of thousands.
SAVE_ZIP_MAX_ENTRIES = 64
# What a git host will actually hold, not what we invite: intake stops at
# 32 MB (archivist and selfimport), so anything larger is here because a person
# decided it should be. GitHub refuses a file over 100 MB outright.
MOVIE_MAX = 100 * 1024 * 1024
NOTES_MAX = 1024 * 1024
ATTACH_MAX_EACH = 128 * 1024
ATTACH_MAX_TOTAL = 512 * 1024
SHOT_MAX_EACH = 512 * 1024
SHOT_MAX_TOTAL = 8 * 1024 * 1024
THUMB_MAX = 256 * 1024
# alternate encodes beside a run's verification encode: few, with short plain-text labels
ENCODE_ALT_MAX = 5
ENCODE_TITLE_MAX = 60
ENCODE_DESC_MAX = 300
IMAGE_MAGIC = {'.png': [b'\x89PNG\r\n\x1a\n'], '.jpg': [b'\xff\xd8\xff'],
               '.jpeg': [b'\xff\xd8\xff'], '.webp': [b'RIFF']}

errors = []
def save_zip_check(data, rom_sha1=''):
    """Check a .zip attachment holding allowlisted text and/or save files
    without unpacking it to disk.

    Returns (problem, text_bytes, save_bytes): `problem` is why the zip may not
    be archived (None when it may), `text_bytes` what its text files add up to
    unpacked, and `save_bytes` what its save files add up to unpacked. Reads
    the listing, then streams each file through memory to verify UTF-8 text and
    count what really comes out, because a header can lie about its size.
    """
    import io
    import stat
    import zipfile
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except (zipfile.BadZipFile, ValueError, NotImplementedError):
        return 'is not a readable zip', 0, 0
    with zf:
        everything = zf.infolist()
        files = [i for i in everything if not i.is_dir()]
        if len(everything) > SAVE_ZIP_MAX_ENTRIES * 4 or len(files) > SAVE_ZIP_MAX_ENTRIES:
            return f'holds more than {SAVE_ZIP_MAX_ENTRIES} files', 0, 0
        if not files:
            return 'holds no files', 0, 0
        declared_text = 0
        declared_saves = 0
        has_saves = False
        for i in files:
            name = i.filename
            parts = re.split(r'[/\\]', name)
            if (name.startswith(('/', '\\')) or ':' in name or '\x00' in name
                    or any(p in ('', '.', '..') for p in parts)):
                return f'has the unsafe name {name[:40]!r}', 0, 0
            if stat.S_ISLNK(i.external_attr >> 16):
                return f'holds {name[:40]!r}, which is a symbolic link', 0, 0
            if i.flag_bits & 0x1:
                return f'holds {name[:40]!r}, which is encrypted', 0, 0
            ext = pathlib.PurePosixPath(parts[-1]).suffix.lower()
            if ext in ALLOWED_ATTACH_EXT:
                if i.file_size > ATTACH_MAX_EACH:
                    return f'holds {name[:40]!r}, over {ATTACH_MAX_EACH >> 10} KB', 0, 0
                declared_text += i.file_size
                if declared_text > ATTACH_MAX_TOTAL:
                    return f'holds more than {ATTACH_MAX_TOTAL >> 10} KB of text unpacked', 0, 0
            elif ext in SAVE_ATTACH_EXT:
                has_saves = True
                if i.file_size > SAVE_MAX_EACH:
                    return f'holds {name[:40]!r}, over {SAVE_MAX_EACH >> 20} MiB', 0, 0
                declared_saves += i.file_size
                if declared_saves > SAVE_MAX_TOTAL:
                    return f'holds more than {SAVE_MAX_TOTAL >> 20} MiB unpacked', 0, 0
            else:
                return f'holds {name[:40]!r}, which is not an allowed text or save file type', 0, 0
        if not has_saves and len(data) > max(ATTACH_MAX_TOTAL * 2, 1024 * 1024):
            return 'exceeds 1 MiB for a zip with no save files', 0, 0
        real_text = 0
        real_saves = 0
        try:
            for i in files:
                parts = re.split(r'[/\\]', i.filename)
                ext = pathlib.PurePosixPath(parts[-1]).suffix.lower()
                is_text = ext in ALLOWED_ATTACH_EXT
                seen = 0
                if is_text:
                    buf = bytearray()
                    with zf.open(i) as f:
                        while True:
                            chunk = f.read(65536)
                            if not chunk:
                                break
                            seen += len(chunk)
                            real_text += len(chunk)
                            if seen > ATTACH_MAX_EACH or real_text > ATTACH_MAX_TOTAL:
                                return 'holds more than it says: a zip bomb', 0, 0
                            buf.extend(chunk)
                    try:
                        buf.decode('utf-8')
                    except UnicodeDecodeError:
                        return f'holds {i.filename[:40]!r}, which is not valid UTF-8 text', 0, 0
                    if rom_sha1 and hashlib.sha1(buf).hexdigest() == rom_sha1:
                        return f'holds {i.filename[:40]!r}, which matches the declared ROM hash', 0, 0
                else:
                    h = hashlib.sha1() if rom_sha1 else None
                    with zf.open(i) as f:
                        while True:
                            chunk = f.read(1 << 20)
                            if not chunk:
                                break
                            seen += len(chunk)
                            real_saves += len(chunk)
                            if seen > SAVE_MAX_EACH or real_saves > SAVE_MAX_TOTAL:
                                return 'holds more than it says: a zip bomb', 0, 0
                            if h is not None:
                                h.update(chunk)
                    if h is not None and h.hexdigest() == rom_sha1:
                        return f'holds {i.filename[:40]!r}, which matches the declared ROM hash', 0, 0
        except (zipfile.BadZipFile, ValueError, NotImplementedError, EOFError, OSError):
            return 'is damaged or uses a method this archive does not read', 0, 0
    return None, real_text, real_saves


def err(msg): errors.append(msg)
report_ids = {}   # global registry: report id -> first run dir seen

def case_derived_status(case):
    """Deterministic case resolution from the verifier snapshot and votes."""
    n = len(case.get('verifiers', []))
    votes = {v['user'].lower(): v['reaffirm'] for v in case.get('reaffirmations', [])}
    yes = sum(1 for x in votes.values() if x)
    no = len(votes) - yes
    if yes * 2 > n:
        return 'closed'
    if len(votes) == n or no * 2 >= n:
        return 'upheld'
    return 'open'

schemas = {f.stem.split('.')[0]: json.loads(f.read_text())
           for f in (ROOT / 'schema').glob('*.schema.json')}

# A missing dependency must never turn every schema check into a silent pass:
# that would let malformed records through a green build.
if jsonschema is None and not os.environ.get('VALIDATE_WITHOUT_JSONSCHEMA'):
    sys.exit('validate.py: jsonschema is not installed, so schema checks would '
             'be skipped silently. Install it (pip install jsonschema), or set '
             'VALIDATE_WITHOUT_JSONSCHEMA=1 to accept structural checks only.')
if not schemas:
    sys.exit(f'validate.py: no schemas found in {ROOT / "schema"}')

# ---- an opt-in result cache (VALIDATE_CACHE=<file>) ----
# The archivist validates before every write, and a write touches one or two
# files: checking every unchanged run again cost seconds on each like. With
# VALIDATE_CACHE set, the schema verdicts and each run's findings are kept,
# keyed by everything they read, and replayed while those inputs are
# unchanged; the checks across runs always run in full. Any change to this
# script or to a schema starts the cache over. CI runs without it.
_CACHE_FILE = os.environ.get('VALIDATE_CACHE')
_cache_old, _cache_new = {}, {'schema': {}, 'runs': {}, 'games': {}}
_cache_dirty = False
_fingerprint = None
if _CACHE_FILE:
    _fp = hashlib.sha1(pathlib.Path(__file__).read_bytes())
    for _sf in sorted((ROOT / 'schema').glob('*.schema.json')):
        _fp.update(_sf.name.encode() + b'\0' + _sf.read_bytes())
    _fingerprint = _fp.hexdigest()
    try:
        _doc = json.loads(pathlib.Path(_CACHE_FILE).read_text())
        if _doc.get('fingerprint') == _fingerprint:
            _cache_old = _doc
    except (OSError, ValueError):
        pass

validators = {}
_edits_item_validator = None
if jsonschema:
    for kind, s in schemas.items():
        cls = jsonschema.validators.validator_for(s)
        if not _cache_old:   # a schema set the cache has seen already passed this
            cls.check_schema(s)
        validators[kind] = cls(s)
    if 'edits' in schemas:
        _es = schemas['edits']
        _item_s = (_es.get('properties') or {}).get('events', {}).get('items')
        if _item_s:
            _edits_item_validator = jsonschema.validators.validator_for(_es)(_item_s)

def check_schema(kind, data, where):
    global _cache_dirty
    if kind not in validators:
        return
    key = None
    if _CACHE_FILE:
        key = hashlib.sha1((kind + '\0' + json.dumps(data, sort_keys=True)).encode()).hexdigest()
        said = _cache_old.get('schema', {}).get(key)
        if said is not None:
            _cache_new['schema'][key] = said
            for m in said:
                err(f'{where}: schema violation: {m}')
            return
    said = []
    try:
        validators[kind].validate(data)
    except jsonschema.ValidationError as e:
        said.append(e.message)
    if key:
        _cache_new['schema'][key] = said
        _cache_dirty = True
    for m in said:
        err(f'{where}: schema violation: {m}')


def check_edits_file(edits_path):
    """Validate edits.json, reusing the already-validated prefix when new
    events were merely appended and VALIDATE_CACHE is active."""
    global _cache_dirty
    raw = edits_path.read_bytes()
    if _CACHE_FILE and _edits_item_validator is not None:
        raw_sha = hashlib.sha1(raw).hexdigest()
        prev = _cache_old.get('edits_prefix')
        if isinstance(prev, dict) and prev.get('ok') and prev.get('raw_sha') == raw_sha:
            _cache_new['edits_prefix'] = prev
            return
    doc = json.loads(raw)
    if (_CACHE_FILE and _edits_item_validator is not None
            and isinstance(doc, dict) and isinstance(doc.get('events'), list)):
        events = doc['events']
        prev = _cache_old.get('edits_prefix')
        if isinstance(prev, dict) and prev.get('ok'):
            n = prev.get('n', 0)
            if 0 < n <= len(events):
                prefix_sha = hashlib.sha1(json.dumps(
                    events[:n], sort_keys=True, separators=(',', ':')).encode()).hexdigest()
                if prefix_sha == prev.get('sha'):
                    e0 = len(errors)
                    try:
                        validators['edits'].validate({**doc, 'events': []})
                    except jsonschema.ValidationError as e:
                        err(f'{edits_path}: schema violation: {e.message}')
                    for ev in events[n:]:
                        try:
                            _edits_item_validator.validate(ev)
                        except jsonschema.ValidationError as e:
                            err(f'{edits_path}: schema violation: {e.message}')
                            break
                    if len(errors) == e0:
                        full_sha = hashlib.sha1(json.dumps(
                            events, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
                        _cache_new['edits_prefix'] = {
                            'n': len(events), 'sha': full_sha,
                            'raw_sha': hashlib.sha1(raw).hexdigest(), 'ok': True}
                        _cache_dirty = True
                    return
        e0 = len(errors)
        check_schema('edits', doc, edits_path)
        if len(errors) == e0:
            full_sha = hashlib.sha1(json.dumps(
                events, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
            _cache_new['edits_prefix'] = {
                'n': len(events), 'sha': full_sha,
                'raw_sha': hashlib.sha1(raw).hexdigest(), 'ok': True}
            _cache_dirty = True
        return
    check_schema('edits', doc, edits_path)

# authors/ is the member list, not a directory of everyone the community has
# credited: a record means this person has an account here. People credited on
# a run without one stay text in that run's author list until they claim it.
# A claim supersedes the name the person registered under: the record that
# name wrote at first login is deleted when the claim is approved. Whatever
# was recorded under the old name (credits, acts) still belongs to the member
# it became, so every check resolves names through alias.
members = set()
alias = {}
_authors_dir = ROOT / 'authors'
if _authors_dir.is_dir():
    for _ent in sorted(os.scandir(_authors_dir), key=lambda e: e.name):
        if not _ent.name.endswith('.json') or not _ent.is_file():
            continue
        f = pathlib.Path(_ent.path)
        rec = json.loads(f.read_bytes())
        check_schema('author', rec, f)
        if not rec.get('claimed'):
            err(f'{f}: author records exist only for members (claimed identities); '
                f'a credited name with no account here is text in the run, not a record')
        # an attested identity is a judgement, so it must say whose and on what
        if rec.get('claimMethod') == 'attested':
            if not rec.get('attestedBy'):
                err(f'{f}: attested identity without the expert who attested it')
            if len((rec.get('attestation') or '').strip()) < 12:
                err(f'{f}: attested identity without a public method; the reason is what '
                    f'makes an attestation accountable')
        # Two routes end with somebody vouching by name: a site-wide expert
        # attesting directly, and the Steering Committee answering a filed claim.
        if rec.get('attestedBy') and rec.get('claimMethod') not in ('attested', 'committee'):
            err(f'{f}: attestedBy is set but claimMethod is neither "attested" nor '
                f'"committee"')
        if rec.get('claimMethod') == 'committee' and not rec.get('attestedBy'):
            err(f'{f}: a committee-approved claim names nobody who approved it')
        uname_l = rec.get('username', '').lower()
        members.add(uname_l)
        by = (rec.get('claimedBy') or '').lower()
        if by and by != uname_l:
            alias[by] = uname_l
for _old, _new in sorted(alias.items()):
    if _old in members:
        err(f'authors/: {_old!r} is both a member record and a name superseded by '
            f'{_new!r} — approving a claim deletes the record it replaces')

def canon(name):
    n = name.lower()
    return alias.get(n, n)

# claims.json: who asked for a held name and how it was answered. No email
# address may ever appear here; the archive is public and a request to be given
# your own name back is not a reason to publish where you can be reached.
if (ROOT / 'claims.json').exists():
    _c = json.loads((ROOT / 'claims.json').read_text())
    check_schema('claims', _c, ROOT / 'claims.json')
    _seen_open = set()
    for _r in _c.get('requests', []):
        if _r['status'] == 'open':
            if _r['identity'].lower() in _seen_open:
                err(f'claims.json: two open claims for {_r["identity"]!r}')
            _seen_open.add(_r['identity'].lower())
        elif not (_r.get('decidedBy') and _r.get('decidedAt')):
            err(f'claims.json: the {_r["status"]} claim for {_r["identity"]!r} names '
                f'nobody who answered it')
        if _r['status'] == 'denied' and not _r.get('note'):
            err(f'claims.json: the denied claim for {_r["identity"]!r} gives no reason')
        # an address, not merely an at sign: a Matrix id (@pas:example.org), a
        # handle (@someone) and a mention are none of anybody's business to
        # refuse, and the rule is about where a person can be WRITTEN to
        if re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}',
                     json.dumps(_r)):
            err(f'claims.json: the claim for {_r["identity"]!r} looks like it carries '
                f'an email address; addresses never go in the archive')

# edits.json: every expert modification of the record, field by field, with
# who and why. Git history carries the diffs; this log carries the account.
if (ROOT / 'edits.json').exists():
    check_edits_file(ROOT / 'edits.json')

# deletions.json: what was deleted outright, by whom, and why. The thing is
# gone, so this log is the only place the act remains readable; every entry
# says who and why, or the deletion happened to nobody's name.
if (ROOT / 'deletions.json').exists():
    _dl = json.loads((ROOT / 'deletions.json').read_text())
    check_schema('deletions', _dl, ROOT / 'deletions.json')
    # a game deletion deletes its runs with it (each run logged beside the
    # game); older entries carry movedTo from the retired holding-game era

# roles.json holds the events; who holds what is the fold, and nothing stores
# that separately, so the two can never disagree.
role_events = []
if (ROOT / 'roles.json').exists():
    _r = json.loads((ROOT / 'roles.json').read_text())
    check_schema('roles', _r, ROOT / 'roles.json')
    role_events = _r.get('events', [])

def check_removals(holder, where):
    """An expert asks for a removal and somebody wider answers. Only one
    question can be open at a time, and a removal exists only if a request was
    granted: otherwise something took a thing out of the index without anybody
    on the record having asked for it."""
    reqs = holder.get('removalRequests', [])
    if sum(1 for r in reqs if r['status'] == 'open') > 1:
        err(f'{where}: more than one removal request is open')
    for r in reqs:
        if r['status'] != 'open' and not (r.get('decidedBy') and r.get('decidedAt')):
            err(f'{where}: a {r["status"]} removal request names nobody who decided it')
        if r['status'] == 'declined' and not r.get('note'):
            err(f'{where}: a declined removal request gives no reason')
    if holder.get('removed') and not any(r['status'] == 'granted' for r in reqs):
        err(f'{where}: removed, but no removal request was ever granted')


def current_roles(events):
    held = {}
    for ev in events:
        key = (ev['user'].lower(), ev['role'], ev.get('scope', ''))
        if ev['action'] == 'granted':
            held[key] = ev
        else:
            held.pop(key, None)
    return held

held_roles = current_roles(role_events)
experts_reg = [{'user': ev['user'], 'scope': ev.get('scope', ''),
                'appointedBy': ev['by'], 'appointedAt': ev['date'],
                'reason': ev['reason']}
               for (u, role, scope), ev in held_roles.items() if role == 'expert']

systems = json.loads((ROOT / 'systems.json').read_text())
for _skey, _sdoc in systems.items():
    if bool(_sdoc.get('createdBy')) != bool(_sdoc.get('createdAt')):
        err(f'systems.json: system {_skey!r} has createdBy and createdAt out of step; '
            f'both or neither')
known_games = set()
act_actors = []        # (run dir, name, roster) for everyone who acted on a run

def check_run(rdir, gdir, cats, valid_opts):
    """Every check of one run folder. Findings go to err(), the people who
    acted on it to act_actors, its report ids to report_ids. It reads nothing
    outside its own folder but its game's categories (cats, valid_opts) and
    the name aliases (canon), which is what lets check_run_cached key it."""
    if not rdir.is_dir():
        err(f'{rdir}: stray file in runs/ (runs must be folders)')
        return
    rj = rdir / 'run.json'
    if not rj.exists():
        err(f'{rdir}: missing run.json'); return
    try:
        r = json.loads(rj.read_text())
    except json.JSONDecodeError as e:
        err(f'{rj}: not valid JSON ({e})'); return
    check_schema('run', r, rj)
    if not r.get('videoOnly') and (
            not isinstance(r.get('movie'), dict) or not r['movie'].get('file')):
        err(f'{rdir}: run.json has no movie.file'); return
    if r.get('videoOnly') and r.get('movie'):
        err(f'{rdir}: video-only and carrying a movie is a contradiction; '
            f'pick one')
    if r.get('id') != rdir.name:
        err(f'{rdir}: id {r.get("id")!r} != folder name')
    # 'unclassified' is a special category available on every game: no
    # defined goal (the run carries its own goalDescription), never
    # verifiable, ranked by likes alone
    is_uncl = (r.get('category') or {}).get('goal') == 'unclassified'
    for dk, ok_ in (r.get('category') or {}).items():
        if is_uncl and dk == 'goal':
            continue
        if dk == 'sub':
            continue          # checked against its option below
        if ok_ not in valid_opts.get(dk, set()):
            err(f'{rdir}: unknown category {dk}={ok_!r}')
    # a subcategory is required exactly when the option defines some,
    # and must be one of them
    if not is_uncl:
        goal_opt = next((o for d in cats.get('dimensions', []) for o in d['options']
                         if o['key'] == (r.get('category') or {}).get('goal')), None)
        subs = {s['key'] for s in (goal_opt or {}).get('subcategories', [])}
        sub = (r.get('category') or {}).get('sub')
        if subs and sub not in subs:
            err(f'{rdir}: category {goal_opt["key"]!r} has subcategories; '
                f'the run names {sub!r}, which is not one of them')
        if sub and not subs:
            err(f'{rdir}: names subcategory {sub!r} but its category has none')
    if is_uncl:
        if not (r.get('goalDescription') or '').strip():
            err(f'{rdir}: Unclassified runs must describe their goal '
                f'(goalDescription)')
        # a goal-less run cannot carry a LIVE verification: there is
        # nothing to verify. Invalidated ones are history (a game deletion
        # voids the goal its verifications were bound to) and stay.
        if any(not v.get('invalidated') for v in r.get('verifications', [])):
            err(f'{rdir}: Unclassified runs cannot hold a live verification '
                f'— no goal is defined')
    # A withdrawal whose reason IS the publication takes the files down
    # with it: the record stays so the id is never reused and the history
    # stays legible, but the movie, the notes and the thumbnail are gone.
    gone = bool((r.get('withdrawn') or {}).get('contentRemoved'))
    movie = rdir / r['movie']['file'] if r.get('movie') else None
    if gone:
        if movie and movie.exists():
            err(f'{rdir}: withdrawn with contentRemoved, but the movie '
                f'{r["movie"]["file"]!r} is still here')
        if (rdir / 'notes.md').exists():
            err(f'{rdir}: withdrawn with contentRemoved, but notes.md is still here')
    elif movie and not movie.exists():
        err(f'{rdir}: declared movie {r["movie"]["file"]!r} missing')
    elif movie and movie.stat().st_size > MOVIE_MAX:
        err(f'{rdir}: movie exceeds {MOVIE_MAX>>20} MB')
    notes = rdir / 'notes.md'
    if notes.exists() and notes.stat().st_size > NOTES_MAX:
        err(f'{rdir}: notes.md exceeds {NOTES_MAX>>10} KB')

    # mandatory thumbnail: author-provided, a real image, modest size
    thumb = r.get('thumbnail')
    if thumb and gone:
        if (rdir / thumb).exists():
            err(f'{rdir}: withdrawn with contentRemoved, but the thumbnail '
                f'{thumb!r} is still here')
    elif thumb:
        tp = rdir / thumb
        if not tp.exists():
            err(f'{rdir}: declared thumbnail {thumb!r} missing')
        else:
            if tp.stat().st_size > THUMB_MAX:
                err(f'{rdir}: thumbnail exceeds {THUMB_MAX>>10} KB')
            head = tp.read_bytes()[:12]
            magics = IMAGE_MAGIC.get(tp.suffix.lower(), [])
            if not any(head.startswith(m) for m in magics):
                err(f'{rdir}: thumbnail {thumb!r} is not a real '
                    f'{tp.suffix.lower()} image')

    # The first encode is the verification encode: its thumbnail is the
    # run's, above, and it is the one a verifier judges. Any after it is an
    # alternate, which may carry a title and a description for the run
    # page's selector and the thumbnail shown there: a file of this run's
    # own, a real image of modest size, like the run's. One alternate at
    # most may be marked main: the run page opens on it and its thumbnail
    # stands for the run, so it has one (until the run's content is
    # removed); with none marked, the verification encode is the main one.
    alt_thumbs = set()
    encodes = r.get('encodes') or []
    mains = 0
    for n, enc in enumerate(encodes if isinstance(encodes, list) else []):
        if not isinstance(enc, dict):
            continue
        for field, cap in (('title', ENCODE_TITLE_MAX), ('description', ENCODE_DESC_MAX)):
            if field in enc and (not isinstance(enc[field], str) or not enc[field].strip()
                                 or len(enc[field]) > cap):
                err(f'{rdir}: an encode\'s {field} is plain text of 1 to {cap} characters')
        if n == 0 and any(k in enc for k in ('title', 'description', 'thumbnail', 'main')):
            err(f'{rdir}: the first encode is the verification encode: it carries no '
                f'title, description, thumbnail or main mark of its own (the run\'s '
                f'thumbnail is its, and it is the main one unless an alternate is)')
            continue
        if 'main' in enc:
            if enc['main'] is not True:
                err(f'{rdir}: an alternate encode\'s main mark is true or absent, '
                    f'not {enc["main"]!r}')
            else:
                mains += 1
                if not gone and not enc.get('thumbnail'):
                    err(f'{rdir}: the alternate encode marked main has no thumbnail, '
                        f'and its thumbnail stands for the run')
        at = enc.get('thumbnail')
        if at is None:
            continue
        if not isinstance(at, str) or not re.fullmatch(r'alt-[0-9a-f]{12}\.(png|jpg|jpeg|webp)', at):
            err(f'{rdir}: an alternate encode\'s thumbnail is a file of this run named '
                f'alt-<12 hex>.<png|jpg|webp>, not {at!r}')
            continue
        ap = rdir / at
        if gone:
            if ap.exists():
                err(f'{rdir}: withdrawn with contentRemoved, but the alternate '
                    f'encode thumbnail {at!r} is still here')
            continue
        alt_thumbs.add(at)
        if not ap.exists():
            err(f'{rdir}: declared alternate encode thumbnail {at!r} missing')
            continue
        if ap.stat().st_size > THUMB_MAX:
            err(f'{rdir}: alternate encode thumbnail {at!r} exceeds {THUMB_MAX>>10} KB')
        if not any(ap.read_bytes()[:12].startswith(m)
                   for m in IMAGE_MAGIC.get(ap.suffix.lower(), [])):
            err(f'{rdir}: alternate encode thumbnail {at!r} is not a real '
                f'{ap.suffix.lower()} image')
    if len(encodes) - 1 > ENCODE_ALT_MAX and any(
            isinstance(e, dict) and e.get('title') for e in encodes[1:]):
        err(f'{rdir}: a run takes {ENCODE_ALT_MAX} alternate encodes at most')
    if mains > 1:
        err(f'{rdir}: one alternate encode at most is marked main, not {mains}')

    declared = {a['file'] for a in r.get('attachments', [])}
    rom_sha1 = ((r.get('contract') or {}).get('rom') or {}).get('sha1', '').lower()
    total = 0
    saves = 0
    for a in sorted(declared):
        ap = rdir / a
        if not ap.exists():
            err(f'{rdir}: declared attachment {a!r} missing'); continue
        suffix = ap.suffix.lower()
        size = ap.stat().st_size
        data = ap.read_bytes()
        if suffix in MOVIE_ATTACH_EXT:
            # additional movie files are welcome attachments (binary OK)
            if size > MOVIE_MAX:
                err(f'{rdir}: movie attachment {a!r} exceeds {MOVIE_MAX>>20} MB')
        elif suffix in SAVE_ATTACH_EXT:
            saves += size
            if size > SAVE_MAX_EACH:
                err(f'{rdir}: save file {a!r} exceeds {SAVE_MAX_EACH>>20} MiB')
        elif suffix in SAVE_ARCHIVE_EXT:
            problem, ztext, zsaves = save_zip_check(data, rom_sha1=rom_sha1)
            if problem:
                err(f'{rdir}: attachment {a!r} {problem}')
            total += ztext
            saves += zsaves
            if size > SAVE_MAX_EACH:
                err(f'{rdir}: zip attachment {a!r} exceeds {SAVE_MAX_EACH>>20} MiB')
        elif suffix in ALLOWED_ATTACH_EXT:
            total += size
            if size > ATTACH_MAX_EACH:
                err(f'{rdir}: attachment {a!r} exceeds {ATTACH_MAX_EACH>>10} KB')
            try:
                data.decode('utf-8')
            except UnicodeDecodeError:
                err(f'{rdir}: attachment {a!r} is not valid UTF-8 text')
        else:
            err(f'{rdir}: attachment {a!r} extension not allowed')
        if rom_sha1 and hashlib.sha1(data).hexdigest() == rom_sha1:
            err(f'{rdir}: attachment {a!r} matches the declared ROM hash')
    if total > ATTACH_MAX_TOTAL:
        err(f'{rdir}: text attachments exceed {ATTACH_MAX_TOTAL>>10} KB total')
    if saves > SAVE_MAX_TOTAL:
        err(f'{rdir}: save files exceed {SAVE_MAX_TOTAL>>20} MiB total')

    # community rosters: self-acts, duplicates, screenshots, status honesty
    author_names = {canon(a['user']) for a in r.get('authors', [])}
    shots = set()
    shot_total = 0
    for kind in ('reproductions', 'verifications'):
        seen_users = set()
        for act in r.get(kind, []):
            u = canon(act['user'])
            act_actors.append((rdir, act['user'], kind))
            if u in author_names and not act.get('invalidated'):
                err(f'{rdir}: {kind[:-1]} by {act["user"]!r} — authors cannot '
                    f'act on their own run')
            if not act.get('invalidated'):
                if u in seen_users:
                    err(f'{rdir}: duplicate {kind[:-1]} by {act["user"]!r} — one per user')
                seen_users.add(u)
            if kind == 'verifications' and act.get('failed'):
                if not act.get('expert'):
                    err(f'{rdir}: failed verification by {act["user"]!r} requires expert: true')
                if len((act.get('notes') or '').strip()) < 2:
                    err(f'{rdir}: failed verification by {act["user"]!r} must state a public reason in notes')
            shot = act.get('screenshot')
            if shot:
                want_dir = 'reproductions/'
                if not shot.startswith(want_dir):
                    err(f'{rdir}: {kind} screenshot {shot!r} must live under '
                        f'{want_dir}')
                shots.add(shot)
                sp = rdir / shot
                if not sp.exists():
                    err(f'{rdir}: declared screenshot {shot!r} missing'); continue
                size = sp.stat().st_size
                shot_total += size
                if size > SHOT_MAX_EACH:
                    err(f'{rdir}: screenshot {shot!r} exceeds {SHOT_MAX_EACH>>10} KB')
                head = sp.read_bytes()[:12]
                magics = IMAGE_MAGIC.get(sp.suffix.lower())
                if not magics:
                    err(f'{rdir}: screenshot {shot!r} extension not allowed')
                elif not any(head.startswith(m) for m in magics):
                    err(f'{rdir}: screenshot {shot!r} is not a real '
                        f'{sp.suffix.lower()} image')
                if rom_sha1 and hashlib.sha1(sp.read_bytes()).hexdigest() == rom_sha1:
                    err(f'{rdir}: screenshot {shot!r} matches the declared ROM hash')
    if shot_total > SHOT_MAX_TOTAL:
        err(f'{rdir}: screenshots exceed {SHOT_MAX_TOTAL>>20} MB total')

    # withdrawal: the run leaves the listings, the record stays. Nothing
    # is erased (Community Principles 1.2, 2.7.2), so the movie file and
    # the reason must both remain readable.
    w = r.get('withdrawn')
    if w is not None:
        if not (w.get('reason') or '').strip():
            err(f'{rdir}: withdrawn without a public reason')
        if not (w.get('by') or '').strip():
            err(f'{rdir}: withdrawn without naming who did it')

    # likes: one per member, never the run's own authors
    author_names_l = {canon(a['user']) for a in r.get('authors', [])}
    seen_likes = set()
    for like in r.get('likes', []):
        lu = like['user']
        ll = canon(lu)
        act_actors.append((rdir, lu, 'likes'))
        if ll in author_names_l:
            err(f'{rdir}: like by {lu!r} — authors cannot like their own run')
        if ll in seen_likes:
            err(f'{rdir}: duplicate like by {lu!r}')
        seen_likes.add(ll)

    # comments: who spoke in the run's forum topic, one pointer per
    # member (their first post there), never the run's own authors. The
    # archivist writes one from the forum's post event; the text stays on
    # the forum.
    seen_comments = set()
    for comment in r.get('comments', []):
        cu = comment['user']
        cl = canon(cu)
        act_actors.append((rdir, cu, 'comments'))
        if cl in author_names_l:
            err(f'{rdir}: comment by {cu!r} — authors are not listed as commenters on their own run')
        if cl in seen_comments:
            err(f'{rdir}: duplicate comment by {cu!r} — one pointer per member')
        seen_comments.add(cl)

    # reports: globally unique ids; resolution fields only when resolved
    for rep in r.get('reports', []):
        if rep['id'] in report_ids:
            err(f'{rdir}: report R{rep["id"]} id collides with one in '
                f'{report_ids[rep["id"]]}')
        report_ids[rep['id']] = rdir
        if rep['status'] != 'open' and not rep.get('resolvedBy'):
            err(f'{rdir}: report R{rep["id"]} is {rep["status"]} but has no '
                f'resolvedBy')

    # dispute cases
    ver_users = {a['user'].lower() for a in r.get('verifications', [])}
    inv_ver_users = {a['user'].lower() for a in r.get('verifications', [])
                     if a.get('invalidated')}
    case_ids = set()
    for case in r.get('cases', []):
        if case['id'] in case_ids:
            err(f'{rdir}: duplicate case id {case["id"]}')
        case_ids.add(case['id'])
        snapshot = {u.lower() for u in case.get('verifiers', [])}
        for u in snapshot:
            if u not in ver_users:
                err(f'{rdir}: case {case["id"]} verifier {u!r} not in the '
                    f'verifications roster')
        seen_votes = set()
        for v in case.get('reaffirmations', []):
            vu = v['user'].lower()
            if vu not in snapshot:
                err(f'{rdir}: case {case["id"]} vote by {v["user"]!r} — only '
                    f'the verifier snapshot may vote')
            if vu in seen_votes:
                err(f'{rdir}: case {case["id"]} duplicate vote by {v["user"]!r}')
            seen_votes.add(vu)
        want = case_derived_status(case)
        if case.get('status') != want:
            err(f'{rdir}: case {case["id"]} status is {case.get("status")!r} '
                f'but the votes derive {want!r}')
        if case.get('status') == 'upheld':
            for u in snapshot:
                if u not in inv_ver_users:
                    err(f'{rdir}: case {case["id"]} is upheld but verification '
                        f'by {u!r} is not invalidated')

    st = r.get('status', {})
    if r.get('videoOnly'):
        # the encode is the run: nothing exists to reproduce
        if r.get('reproductions'):
            err(f'{rdir}: a video-only run cannot carry reproductions; '
                f'there is no input movie to replay')
        if st.get('reproduced') != 'not-applicable':
            err(f'{rdir}: a video-only run marks reproduced as not-applicable')
        if not r.get('encodes'):
            err(f'{rdir}: a video-only run IS its encode; it must link one')
        # whether a stated duration exists depends on the category: it is
        # required iff the category's metrics include the derived time
        # (absent metrics = the classic time metric)
        goal_key = (r.get('category') or {}).get('goal')
        mdefs = None
        for d in cats.get('dimensions', []):
            for o in d['options']:
                if o['key'] == goal_key:
                    mdefs = o.get('metrics')
        wants_time = (mdefs is None
                      or any(m['key'] == 'time' for m in mdefs))
        if wants_time and goal_key != 'unclassified' and not r.get('duration'):
            err(f'{rdir}: video-only in a time-ranked category must state '
                f'its duration')
        if not wants_time and r.get('duration'):
            err(f'{rdir}: this category defines no time metric; a stated '
                f'duration would rank nothing and is not stored')
    elif not (r.get('movie') or {}).get('frames'):
        # a movie the parser could not read: no frames, so a time-ranked
        # category needs the stated duration, exactly like video-only
        goal_key = (r.get('category') or {}).get('goal')
        mdefs = None
        for d in cats.get('dimensions', []):
            for o in d['options']:
                if o['key'] == goal_key:
                    mdefs = o.get('metrics')
        wants_time = (mdefs is None or any(m['key'] == 'time' for m in mdefs))
        if wants_time and goal_key != 'unclassified' and not r.get('duration'):
            err(f'{rdir}: an unparsed movie in a time-ranked category must '
                f'state its duration')
    # stated metric values must be numbers for keys the category defines
    # or once defined (values persist after a metric is removed)
    if r.get('metrics') is not None and not isinstance(r.get('metrics'), dict):
        err(f'{rdir}: metrics must be an object of numeric values')
    if not r.get('videoOnly') and st.get('reproduced') == 'not-applicable':
        err(f'{rdir}: only a video-only run marks reproduced not-applicable')
    if st.get('reproduced') not in ('imported', 'not-applicable'):
        live_r = [a for a in r.get('reproductions', []) if not a.get('invalidated')]
        want_repro = 'community' if live_r else 'none'
        if st.get('reproduced') != want_repro:
            err(f'{rdir}: status.reproduced is {st.get("reproduced")!r} but the '
                f'roster derives {want_repro!r}')
    if st.get('verified') != 'imported':
        live_v = [a for a in r.get('verifications', []) if not a.get('invalidated')]
        live_fail = [a for a in live_v if a.get('failed')]
        live_pass = [a for a in live_v if not a.get('failed')]
        if live_fail and live_pass:
            err(f'{rdir}: live failed verification cannot coexist with live passing verifications')
        # verification gates ranking (2026-08-19): community = provisional
        # (ranked), a covering expert's = confirmed (permanent), a covering
        # expert's failed verification = unverified (unranked)
        want_ver = ('unverified' if live_fail else
                    'confirmed' if any(a.get('expert') for a in live_pass) else
                    'provisional' if live_pass else 'none')
        if st.get('verified') != want_ver:
            err(f'{rdir}: status.verified is {st.get("verified")!r} but the '
                f'roster derives {want_ver!r}')

    # no stray files: everything must be accounted for
    allowed = {'run.json', 'notes.md'} | declared | shots | alt_thumbs
    if r.get('movie'):
        allowed.add(r['movie']['file'])
    if r.get('thumbnail'):
        allowed.add(r['thumbnail'])
    for f in rdir.rglob('*'):
        if f.is_file():
            relp = f.relative_to(rdir).as_posix()
            if relp not in allowed:
                err(f'{rdir}: undeclared file {relp!r} — every file must be the '
                    f'movie, notes.md, run.json, a declared attachment, or an '
                    f'alternate encode\'s thumbnail')


# what every run's findings depend on beyond its own folder and its game's
# categories: the names claims merged (canon)
_alias_digest = hashlib.sha1(json.dumps(sorted(alias.items())).encode()).digest()


def _walk_into(h, path, rel):
    for e in sorted(os.scandir(path), key=lambda e: e.name):
        if e.is_dir(follow_symlinks=False):
            _walk_into(h, e.path, rel + e.name + '/')
        else:
            st = e.stat(follow_symlinks=False)
            h.update(f'{rel}{e.name}\0{st.st_size}\0{st.st_mtime_ns}\n'.encode())


def _run_key(rdir, cjson):
    """Every file check_run reads for this folder, by size and modification
    time (as make does), with its game's categories; None when there is
    nothing to key."""
    try:
        cst = os.stat(cjson)
        h = hashlib.sha1()
        h.update(f'{rdir}\0{cst.st_size}\0{cst.st_mtime_ns}\0'.encode() + _alias_digest)
        _walk_into(h, str(rdir), '')
    except OSError:
        return None
    return h.hexdigest()


def _keepable(rdir):
    """May this run's findings be replayed later? Not when they depend on
    other runs (report ids are unique across runs, checked in walk order) or
    on a file outside its folder (a movie named elsewhere)."""
    try:
        r = json.loads((rdir / 'run.json').read_bytes())
    except (OSError, ValueError):
        return False
    if not isinstance(r, dict) or r.get('reports'):
        return False
    mv = r.get('movie')
    mv = mv.get('file') if isinstance(mv, dict) else None
    return not (isinstance(mv, str) and ('/' in mv or chr(92) in mv or mv.startswith('.')))


def check_run_cached(rdir, gdir, cjson, cats, valid_opts):
    """check_run, replayed from VALIDATE_CACHE while nothing it reads changed."""
    global _cache_dirty
    key = _run_key(rdir, cjson) if _CACHE_FILE and rdir.is_dir() else None
    if key:
        _run_keys_used.append(key)
    if key:
        hit = _cache_old.get('runs', {}).get(key)
        if hit is not None:
            _cache_new['runs'][key] = hit
            errors.extend(hit['errors'])
            act_actors.extend((rdir, name, roster) for name, roster in hit['actors'])
            return
    e0, a0 = len(errors), len(act_actors)
    check_run(rdir, gdir, cats, valid_opts)
    if key and _keepable(rdir):
        _cache_new['runs'][key] = {'errors': errors[e0:],
                                   'actors': [[name, roster] for _, name, roster in act_actors[a0:]]}
        _cache_dirty = True


def check_game(gjson, gdir):
    """Every check of one game folder and its runs. It reads nothing outside
    its folder but the name aliases (canon), which is what lets
    check_game_cached replay it. Returns the game's formerKeys list."""
    gdoc = json.loads(gjson.read_bytes())
    check_schema('game', gdoc, gjson)
    former = list(gdoc.get('formerKeys') or [])
    # A ratification is an act by a person: it carries a name and a date or it
    # is not one. Games that arrived established from the seeding import were
    # never ratified here and carry neither, which is the honest record.
    if bool(gdoc.get('ratifiedBy')) != bool(gdoc.get('ratifiedAt')):
        err(f'{gjson}: ratifiedBy and ratifiedAt go together, or neither')
    # ratification is retired as a mechanism (2026-08-20): creations are
    # real on arrival, and ratified*/established survive only as history.
    check_removals(gdoc, str(gjson))
    if gdoc.get('thumbnail'):
        tp = gdir / gdoc['thumbnail']
        if not tp.is_file():
            err(f'{gjson}: declared thumbnail {gdoc["thumbnail"]!r} missing')
        else:
            if tp.stat().st_size > THUMB_MAX:
                err(f'{gjson}: thumbnail exceeds {THUMB_MAX>>10} KB')
            magics = IMAGE_MAGIC.get(tp.suffix.lower(), [])
            if not any(tp.read_bytes()[:12].startswith(m) for m in magics):
                err(f'{gjson}: thumbnail {gdoc["thumbnail"]!r} is not a real '
                    f'image of its declared kind')
    cjson = gdir / 'categories.json'
    if not cjson.exists():
        err(f'{gdir}: missing categories.json')
        return former
    try:
        cats = json.loads(cjson.read_bytes())
    except json.JSONDecodeError as e:
        err(f'{cjson}: not valid JSON ({e})')
        return former
    check_schema('categories', cats, cjson)
    valid_opts = {d['key']: {o['key'] for o in d['options']} for d in cats.get('dimensions', [])}

    runs_dir = gdir / 'runs'
    if runs_dir.is_dir():
        for rent in sorted(os.scandir(runs_dir), key=lambda e: e.name):
            check_run_cached(pathlib.Path(rent.path), gdir, cjson, cats, valid_opts)
    return former


def _game_index():
    """Each game folder's files and their git blob ids, as staged, and the
    games whose worktree differs from what is staged (those are always
    checked afresh). Empty when there is no cache or git cannot say."""
    if not _CACHE_FILE:
        return {}, set()
    import subprocess

    def git(*a):
        return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True,
                              check=True, timeout=60).stdout
    try:
        staged = git('ls-files', '-s', '-z', '--', 'games')
        if os.environ.get('VALIDATE_ALL_STAGED') == '1':
            changed = b''
            untracked = b''
        else:
            changed = git('diff-files', '--name-only', '-z', '--', 'games')
            untracked = git('ls-files', '-o', '-z', '--', 'games')
    except Exception:                                          # noqa: BLE001
        return {}, set()
    index = {}
    for ent in staged.split(b'\0'):
        if not ent:
            continue
        meta, p = ent.split(b'\t', 1)
        p = p.decode('utf-8', 'surrogateescape')
        parts = p.split('/')
        if len(parts) < 4:
            continue
        index.setdefault('/'.join(parts[:3]), []).append(
            ('/'.join(parts[3:]), meta.split()[1].decode()))
    dirty = set()
    for blob in (changed, untracked):
        for p in blob.split(b'\0'):
            parts = p.decode('utf-8', 'surrogateescape').split('/')
            if len(parts) >= 3:
                dirty.add('/'.join(parts[:3]))
    return index, dirty


_games_staged, _games_dirty = _game_index()
_run_keys_used = []
_game_former_keys = []


def check_game_cached(gjson, gdir, sys_name, game_name):
    """check_game, replayed from VALIDATE_CACHE while git says none of the
    game's files changed: a write re-checks its own game, not the archive."""
    global _cache_dirty
    rel = f'games/{sys_name}/{game_name}'
    key = None
    if _CACHE_FILE and rel in _games_staged and rel not in _games_dirty:
        h = hashlib.sha1(f'{gdir}\0'.encode() + _alias_digest)
        for name, blob in sorted(_games_staged[rel]):
            h.update(f'{name}\0{blob}\n'.encode('utf-8', 'surrogateescape'))
        key = h.hexdigest()
        hit = _cache_old.get('games', {}).get(key)
        if hit is not None and 'former' in hit and 'reports' in hit:
            _cache_new['games'][key] = hit
            errors.extend(hit['errors'])
            act_actors.extend((pathlib.Path(r), name, roster) for r, name, roster in hit['actors'])
            for rid, rdir_s in hit['reports']:
                if rid in report_ids:
                    err(f'{rdir_s}: report R{rid} id collides with one in {report_ids[rid]}')
                report_ids[rid] = pathlib.Path(rdir_s)
            if hit['former']:
                _game_former_keys.append((gjson, f'{sys_name}/{game_name}', hit['former']))
            for rk in hit['runs']:
                if rk in _cache_old.get('runs', {}):
                    _cache_new['runs'][rk] = _cache_old['runs'][rk]
            return
    e0, a0, k0 = len(errors), len(act_actors), len(_run_keys_used)
    rids_before = set(report_ids)
    former = check_game(gjson, gdir)
    if former:
        _game_former_keys.append((gjson, f'{sys_name}/{game_name}', former))
    had_rep_collision = any('id collides with one in' in m for m in errors[e0:])
    if key and not had_rep_collision:
        new_reports = [[rid, str(report_ids[rid])] for rid in report_ids if rid not in rids_before]
        _cache_new['games'][key] = {
            'errors': errors[e0:],
            'actors': [[str(r), name, roster] for r, name, roster in act_actors[a0:]],
            'runs': _run_keys_used[k0:],
            'former': former,
            'reports': new_reports}
        _cache_dirty = True


_games_root = ROOT / 'games'
if _games_root.is_dir():
    for _sent in sorted(os.scandir(_games_root), key=lambda e: e.name):
        if not _sent.is_dir(follow_symlinks=False):
            continue
        for _gent in sorted(os.scandir(_sent.path), key=lambda e: e.name):
            if not _gent.is_dir(follow_symlinks=False):
                continue
            gdir = pathlib.Path(_gent.path)
            gjson = gdir / 'game.json'
            if not gjson.is_file():
                continue
            known_games.add(f'{_sent.name}/{_gent.name}')
            check_game_cached(gjson, gdir, _sent.name, _gent.name)

# ---- games that moved ----
# A game that moved to another address names the ones it had (formerKeys).
# The site keeps a page at each that forwards to the game, and reads what the
# logs recorded under them as the game's own history; so an old address is
# nobody's address today, and two games cannot both have had it.
former_of = {}
for gjson, here, former_list in _game_former_keys:
    for old in former_list:
        if old in known_games:
            err(f'{gjson}: former address {old!r} is a game\'s address today')
        elif old in former_of:
            err(f'{gjson}: former address {old!r} is also claimed by {former_of[old]}')
        former_of.setdefault(old, here)

# ---- acts are performed by members ----
# Anyone who reproduces, verifies, stars or comments on a run did it
# through the archivist, which means they have an account here. A missing
# record would silently cost them their profile, their stats and their points.
for rdir, actor, roster in act_actors:
    if canon(actor) not in members:
        err(f'{rdir}: {roster} by {actor!r}, who has no member record in authors/ '
            f'(every act here is performed by a member)')

# ---- game groups (series) ----
# A group is pure taxonomy: it points at games, and an expert scope may point
# at it. Both directions have to resolve, or a scope silently covers nothing
# and a group page lists a game that is not there.
group_keys = set()
if (ROOT / 'groups.json').exists():
    doc = json.loads((ROOT / 'groups.json').read_text())
    check_schema('groups', doc, ROOT / 'groups.json')
    for grp in doc.get('groups', []):
        key = grp.get('key')
        if key in ('uncategorized', 'unclassified'):
            err(f"groups.json: {key!r} is reserved for the derived group "
                'that holds every game no group has claimed')
        if key in group_keys:
            err(f'groups.json: duplicate group key {key!r}')
        group_keys.add(key)
        for gk in grp.get('games', []):
            if gk not in known_games:
                err(f'groups.json: group {key!r} lists {gk!r}, which is not a game '
                    f'in this archive')
        # same rule as a game: a ratification is an act by a person, so it
        # carries a name and a date, and it cannot sit on a provisional series
        if bool(grp.get('ratifiedBy')) != bool(grp.get('ratifiedAt')):
            err(f'groups.json: group {key!r} has ratifiedBy and ratifiedAt out of step; '
                f'both or neither')
        check_removals(grp, f'groups.json: group {key!r}')
        if grp.get('removed') and grp.get('games'):
            err(f'groups.json: group {key!r} was removed but still holds games; a '
                f'removed series is dissolved and its games are ungrouped')
        if grp.get('rejected') and grp.get('games'):
            err(f'groups.json: group {key!r} was refused but still holds games; a '
                f'refused series is dissolved and its games are ungrouped')
        if bool(grp.get('createdBy')) != bool(grp.get('createdAt')):
            err(f'groups.json: group {key!r} has createdBy and createdAt out of step; '
                f'both or neither')
    # A game belongs to one series. The site is built on that: a game in two
    # would be drawn twice, and the Unclassified group means "in none of them".
    placed = {}
    for grp in doc.get('groups', []):
        for gk in grp.get('games', []):
            if gk in placed:
                err(f'groups.json: {gk!r} is in both {placed[gk]!r} and '
                    f'{grp.get("key")!r}; a game belongs to one series')
            placed[gk] = grp.get('key')

# an expert event carries a scope; a committee, moderator or editor event
# must not, since none of those are scoped. These shape rules hold for every event, past ones
# included.
for ev in role_events:
    if ev['role'] == 'founder' and ev['action'] == 'revoked':
        err(f"roles.json: a founder role cannot be revoked; the Founder's role is "
            f"permanent (Principles 2.2.2). Succession is 2.3.12 and it is a new "
            f"grant, never a revocation of the record.")
    scope = ev.get('scope', '')
    if ev['role'] != 'expert':
        if scope:
            err(f'roles.json: {ev["user"]!r} has a {ev["role"]} event with a scope; '
                f'only expert roles are scoped')
    elif not scope:
        err(f'roles.json: expert event for {ev["user"]!r} has no scope')

# the Editor role was retired on 2026-10-19: the events that granted and
# ended it stay on the record, nobody may hold it, and nothing grants it again
EDITOR_RETIRED = '2026-10-19'
for ev in role_events:
    if ev['role'] == 'editor' and ev['action'] == 'granted' and ev['date'] > EDITOR_RETIRED:
        err(f'roles.json: an editor grant for {ev["user"]!r} dated {ev["date"]}; the Editor '
            f'role was retired on {EDITOR_RETIRED} and is not granted any more')
for (u, role, scope), ev in current_roles(role_events).items():
    if role == 'editor':
        err(f'roles.json: {ev["user"]!r} holds the Editor role, which was retired on '
            f'{EDITOR_RETIRED}; a revocation event ends it')

# a scope has to point at something real only while it is HELD: history may
# name a game or group that was later deleted, because history records what
# was true then, but nobody may currently hold authority over a ghost
for (u, role, scope), ev in current_roles(role_events).items():
    if role != 'expert' or not scope:
        continue
    if scope.startswith('group:') and scope[6:] not in group_keys:
        err(f'roles.json: {ev["user"]!r} holds scope {scope!r}, but no such '
            f'group exists in groups.json')
    elif scope not in ('site',) and not scope.startswith('group:'):
        if '/' in scope and scope not in known_games:
            err(f'roles.json: {ev["user"]!r} holds scope {scope!r}, which is '
                f'not a game in this archive')
        elif '/' not in scope and scope not in systems:
            err(f'roles.json: {ev["user"]!r} has scope {scope!r}, which is '
                f'not a system in systems.json')

# keep what this run checked, and only that: entries for files that changed
# or went away drop out on their own; skip rewriting the cache when unchanged
if _CACHE_FILE and (
        _cache_dirty
        or not _cache_old
        or len(_cache_new['games']) != len(_cache_old.get('games', {}))
        or len(_cache_new['schema']) != len(_cache_old.get('schema', {}))
        or len(_cache_new['runs']) != len(_cache_old.get('runs', {}))):
    try:
        _tmp = _CACHE_FILE + '.tmp'
        pathlib.Path(_tmp).write_text(json.dumps(
            {'fingerprint': _fingerprint, **_cache_new}, separators=(',', ':')))
        os.replace(_tmp, _CACHE_FILE)
    except OSError:
        pass

if errors:
    print(f'INVALID — {len(errors)} problem(s):')
    for e in errors: print('  ✗', e)
    sys.exit(1)
print('archive valid ✓')
