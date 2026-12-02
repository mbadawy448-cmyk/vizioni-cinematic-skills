"""Static checks only; does not call AI models or the network."""
from pathlib import Path
import json
import re
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

def validate(folder):
    raw = (folder / 'SKILL.md').read_text(encoding='utf-8')
    m = re.match(r'\A---\n(.*?)\n---\n', raw, re.S)
    assert m, 'Missing YAML frontmatter'
    meta = yaml.safe_load(m.group(1))
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', meta['name']) and len(meta['name']) <= 64
    assert meta['name'] == folder.name
    # Claude web's stricter documented description limit is 200 characters.
    assert isinstance(meta['description'], str) and 1 <= len(meta['description']) <= 200
    assert len(raw.splitlines()) < 500
    assert all(isinstance(k, str) and isinstance(v, str) for k, v in meta.get('metadata', {}).items())
    for target in re.findall(r'\]\(([^)]+)\)', raw):
        if '://' not in target and not target.startswith('#'):
            p = (folder / target.split('#')[0]).resolve()
            assert p.is_relative_to(folder.resolve()) and p.is_file(), f'Missing/unsafe link: {target}'
    if meta.get('license') == 'Apache-2.0':
        assert (folder / 'LICENSE').is_file()
    schema_path = folder / 'assets/story-package.schema.json'
    if schema_path.exists():
        schema = json.loads(schema_path.read_text())
        Draft202012Validator.check_schema(schema)
        example = json.loads((folder / 'assets/story-package.example.json').read_text())
        validator = Draft202012Validator(schema)
        validator.validate(example)
        # Negative structural check: approval must have an approval note.
        invalid = dict(example, status='approved', approval_note=None)
        assert not validator.is_valid(invalid)
        scenes = example['scenes']
        assert len({x['id'] for x in scenes}) == len(scenes)
        for scene in scenes:
            assert set(scene['character_ids']) <= set(example['character_ids'])
            assert all(d['speaker_id'] in scene['character_ids'] for d in scene['dialogue'])
    direction_schema = folder / 'assets/direction-package.schema.json'
    if direction_schema.exists():
        schema = json.loads(direction_schema.read_text())
        Draft202012Validator.check_schema(schema)
        example = json.loads((folder / 'assets/direction-package.example.json').read_text())
        validator = Draft202012Validator(schema)
        validator.validate(example)
        assert not validator.is_valid(dict(example, status='approved', approval_note=None))
        assert len({s['scene_id'] for s in example['scenes']}) == len(example['scenes'])
        beat_ids, coverage_ids = set(), set()
        for scene in example['scenes']:
            ids = {b['id'] for b in scene['beats']}
            cov = {c['id'] for c in scene['coverage']}
            assert len(ids) == len(scene['beats']) and len(cov) == len(scene['coverage'])
            assert not (ids & beat_ids or cov & coverage_ids)
            beat_ids.update(ids)
            coverage_ids.update(cov)
            assert all(set(b['character_ids']) <= set(scene['character_ids']) for b in scene['beats'])
            assert all(set(c['beat_ids']) <= ids for c in scene['coverage'])
    visual_schema = folder / 'assets/visual-package.schema.json'
    if visual_schema.exists():
        schema = json.loads(visual_schema.read_text())
        Draft202012Validator.check_schema(schema)
        example = json.loads((folder / 'assets/visual-package.example.json').read_text())
        validator = Draft202012Validator(schema)
        validator.validate(example)
        assert not validator.is_valid(dict(example, status='approved', approval_note=None))
        assets = {a['id']: a for a in example['assets']}
        assert len(assets) == len(example['assets'])
        assert len({s['scene_id'] for s in example['scenes']}) == len(example['scenes'])
        def check_dependencies(aid, active):
            assert aid not in active, f'Cyclic dependency: {aid}'
            asset = assets[aid]
            parent = asset['parent_id']
            assert parent is None or (parent in assets and parent != aid)
            assert len({r['id'] for r in asset['references']}) == len(asset['references'])
            for dep in asset['dependencies']:
                target = assets[dep['asset_id']]
                assert target['revision'] == dep['revision']
                if asset['status'] == 'approved':
                    assert target['status'] == 'approved'
                check_dependencies(dep['asset_id'], active | {aid})
        for aid in assets:
            check_dependencies(aid, set())
        for scene in example['scenes']:
            assert set(scene['asset_ids']) <= set(assets)
            if scene['status'] == 'approved':
                assert all(assets[aid]['status'] == 'approved' for aid in scene['asset_ids'])
        if example['status'] == 'approved':
            assert all(s['status'] == 'approved' for s in example['scenes'])
    shot_schema = folder / 'assets/shot-package.schema.json'
    if shot_schema.exists():
        schema = json.loads(shot_schema.read_text())
        Draft202012Validator.check_schema(schema)
        example = json.loads((folder / 'assets/shot-package.example.json').read_text())
        validator = Draft202012Validator(schema)
        validator.validate(example)
        assert not validator.is_valid(dict(example, status='approved', approval_note=None))
        shots = {shot['shot_id']: shot for shot in example['shots']}
        assert len(shots) == len(example['shots'])
        def check_shot(sid, active):
            assert sid not in active, f'Cyclic shot dependency: {sid}'
            shot = shots[sid]
            assert len({a['asset_id'] for a in shot['assets']}) == len(shot['assets'])
            assert not validator.is_valid(dict(example, shots=[dict(shot, status='approved', approval_note=None)]))
            for dep in shot['dependencies']:
                check_shot(dep, active | {sid})
        for sid in shots:
            check_shot(sid, set())
        if example['status'] == 'approved':
            assert all(s['status'] == 'approved' for s in example['shots'] if s['priority'] == 'essential')
        # Check the illustrative package against the existing fictional upstream examples.
        upstream = ROOT / 'skills'
        direction = json.loads((upstream / 'cinematic-directing/assets/direction-package.example.json').read_text())
        visual = json.loads((upstream / 'art-direction-visual-development/assets/visual-package.example.json').read_text())
        assert example['project_id'] == direction['project_id'] == visual['project_id']
        assert example['story_revision'] == direction['story_revision'] == visual['story_revision']
        assert example['direction_revision'] == direction['revision'] == visual['direction_revision']
        assert example['visual_revision'] == visual['revision']
        scenes = {s['scene_id']: s for s in direction['scenes']}
        assets = {a['id']: a for a in visual['assets']}
        for shot in shots.values():
            scene = scenes[shot['scene_id']]
            assert set(shot['beat_ids']) <= {b['id'] for b in scene['beats']}
            assert set(shot['coverage_ids']) <= {c['id'] for c in scene['coverage']}
            assert set(shot['character_ids']) <= set(scene['character_ids'])
            for a in shot['assets']:
                target = assets[a['asset_id']]
                assert a['revision'] == target['revision']
                assert set(a['reference_ids']) <= {r['id'] for r in target['references']}
    qc_schema = folder / 'assets/qc-report.schema.json'
    if qc_schema.exists():
        schema = json.loads(qc_schema.read_text())
        Draft202012Validator.check_schema(schema)
        example = json.loads((folder / 'assets/qc-report.example.json').read_text())
        validator = Draft202012Validator(schema)
        validator.validate(example)
        assert not validator.is_valid(dict(example, verdict='ready-for-owner-review'))
        assert not validator.is_valid(dict(example, status='approved', approval_note=None))
        assert not validator.is_valid(dict(example, findings=[dict(example['findings'][0], locator=None)]))
        for field in ('findings', 'checks'):
            assert len({x['id'] for x in example[field]}) == len(example[field])
    print(f'PASS {folder.name}: {len(raw.splitlines())} lines; description {len(meta["description"])} chars; links and applicable schema checked')

def validate_integrated_fixture():
    """Validate the bundled fictional cross-skill fixture; not media or model quality."""
    fixture = ROOT / 'examples/integrated-preflight'
    contracts = {'story': ('screenwriting-story-architecture', 'story-package'),
                 'direction': ('cinematic-directing', 'direction-package'),
                 'visual': ('art-direction-visual-development', 'visual-package'),
                 'shot': ('cinematography', 'shot-package'),
                 'qc': ('continuity-quality-control', 'qc-report')}
    data = {}
    for role, (folder, base) in contracts.items():
        schema = json.loads((ROOT / 'skills' / folder / 'assets' / (base + '.schema.json')).read_text())
        data[role] = json.loads((fixture / (base + '.json')).read_text())
        Draft202012Validator(schema).validate(data[role])
    story, direction, visual, shot, qc = (data[x] for x in ('story','direction','visual','shot','qc'))
    for field in ('project_id','episode_id','canon_revision'):
        assert len({x[field] for x in data.values()}) == 1, field
    for downstream, upstream in [('direction','story'),('visual','story'),('visual','direction'),('shot','story'),('shot','direction'),('shot','visual')]:
        assert data[downstream][upstream + '_revision'] == data[upstream]['revision'], (downstream, upstream)
    def index(rows, key):
        result = {r[key]:r for r in rows}
        assert len(result) == len(rows), key
        return result
    ss = index(story['scenes'],'id'); ds = index(direction['scenes'],'scene_id'); vs = index(visual['scenes'],'scene_id')
    assets = index(visual['assets'],'id'); shots = index(shot['shots'],'shot_id')
    assert set(ss) == set(ds) == set(vs)
    for sid, s in ss.items():
        d, v = ds[sid], vs[sid]
        assert set(d['character_ids']) == set(s['character_ids']) <= set(story['character_ids'])
        assert d['location_id'] == s['location_id']
        assert set(d['asset_ids']) == set(s['asset_ids'])
        needed = set(s['asset_ids']) | set(s['character_ids']) | ({s['location_id']} if s['location_id'] else set())
        assert needed <= set(v['asset_ids']) <= set(assets)
        coverage = index(d['coverage'],'id'); beats = index(d['beats'],'id')
        covered = set()
        for sh in shots.values():
            assert sh['scene_id'] in ds
            if sh['scene_id'] != sid: continue
            assert set(sh['character_ids']) <= set(d['character_ids'])
            assert set(sh['beat_ids']) <= set(beats)
            assert set(sh['coverage_ids']) <= set(coverage)
            assert set(a['asset_id'] for a in sh['assets']) <= set(v['asset_ids'])
            for a in sh['assets']:
                target = assets[a['asset_id']]
                assert a['revision'] == target['revision']
                assert set(a['reference_ids']) <= {r['id'] for r in target['references']}
            covered.update(sh['coverage_ids'])
        assert {k for k,c in coverage.items() if c['priority']=='essential'} <= covered
    for source in qc['sources']:
        target = data[source['role']]
        assert source['revision'] == target['revision'] and source['status'] == target['status']
    for f in qc['findings']:
        assert set(f['scene_ids']) <= set(ss)
        assert set(f['shot_ids']) <= set(shots)
        assert set(f['asset_ids']) <= set(assets)
        assert f['source_revision'] in {p['revision'] for p in data.values()}
    assert qc['verdict'] == 'blocked' and any(a['status'] != 'approved' for a in assets.values())
    print('PASS integrated preflight: five schemas, shared revisions, scene/asset/beat/coverage IDs and QC gate checked')


def validate_orchestration():
    folder = ROOT / 'skills/production-orchestrator/assets'
    schema = json.loads((folder / 'production-manifest.schema.json').read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    example = json.loads((folder / 'production-manifest.example.json').read_text())
    validator.validate(example)
    assert not validator.is_valid(dict(example, publication='automatic'))
    fixture = ROOT / 'examples/integrated-preflight'
    for p in example['packages']:
        base = 'qc-report' if p['role'] == 'qc' else p['role'] + '-package'
        data = json.loads((fixture / (base + '.json')).read_text())
        for key in ('project_id','episode_id','canon_revision'):
            assert example[key] == data[key]
        assert p['revision'] == data['revision'] and p['status'] == data['status']
    assert len({p['role'] for p in example['packages']}) == len(example['packages']) == 5
    stages = {s['id']: s for s in example['stages']}
    assert len(stages) == len(example['stages'])
    def visit(sid, active):
        assert sid in stages and sid not in active
        for dep in stages[sid]['dependencies']:
            visit(dep, active | {sid})
    for sid in stages:
        visit(sid, set())
    assert stages['preflight']['status'] == stages['generate']['status'] == 'blocked'
    assert example['blockers'] and not example['jobs'] and not example['approvals']
    invalid = dict(example, approvals=[dict(id='A',scope_ids=['generate'],input_revisions=['C01'],status='granted',evidence=None,provider=None,account=None,unit=None,ceiling=None,expires_at=None)])
    assert not validator.is_valid(invalid)
    print('PASS orchestration: schema, fixture revisions, dependencies and manual publication gate checked')

if __name__ == '__main__':
    folders = sorted(p.parent for p in (ROOT / 'skills').glob('*/SKILL.md'))
    assert folders, 'No skills found'
    for folder in folders:
        validate(folder)

    validate_integrated_fixture()
    validate_orchestration()
