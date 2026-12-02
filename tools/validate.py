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
    print(f'PASS {folder.name}: {len(raw.splitlines())} lines; description {len(meta["description"])} chars; links and applicable schema checked')

if __name__ == '__main__':
    folders = sorted(p.parent for p in (ROOT / 'skills').glob('*/SKILL.md'))
    assert folders, 'No skills found'
    for folder in folders:
        validate(folder)
