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
    print(f'PASS {folder.name}: {len(raw.splitlines())} lines; description {len(meta["description"])} chars; links and applicable schema checked')

if __name__ == '__main__':
    folders = sorted(p.parent for p in (ROOT / 'skills').glob('*/SKILL.md'))
    assert folders, 'No skills found'
    for folder in folders:
        validate(folder)
