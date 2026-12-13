"""lab/tools/send_checkout.sh, which sends the lab's code at one commit to a machine without version control: run
here against a local folder, on a small repository made for the test."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from worldlab.spec import LAB

SCRIPT = LAB / 'tools' / 'send_checkout.sh'
pytestmark = pytest.mark.skipif(shutil.which('git') is None or shutil.which('rsync') is None,
                                reason='the script takes git and rsync')
# What Git ignores in a checkout and a compute machine keeps: one path for each rule of the script.
KEPT = ('upstream/model.tar.gz', 'lab/local.toml', 'python/atmosphere/rain/inputs/table.dat',
        'python/atmosphere/rain/cache/a/b.npy', 'python/protection/sources/kernel.bsp',
        'python/illumination/sky/data/x.bin', 'python/climate/__pycache__/m.pyc', '.pytest_cache/v/cache')


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(['git', '-C', str(repo), '-c', 'user.name=test', '-c', 'user.email=test@example.org', *args],
                          check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def repo(tmp_path) -> Path:
    """A repository holding the script at its place, a tracked input beside ignored ones, and two commits."""
    repo = tmp_path / 'repo'
    (repo / 'lab' / 'tools').mkdir(parents=True)
    shutil.copy2(SCRIPT, repo / 'lab' / 'tools' / SCRIPT.name)
    (repo / 'python' / 'protection' / 'sources').mkdir(parents=True)
    (repo / 'python' / 'protection' / 'sources' / 'kept.yml').write_text('tracked\n')
    (repo / 'lab' / 'first.txt').write_text('one\n')
    (repo / 'lab' / 'dropped.txt').write_text('only in the first commit\n')
    _git(repo, 'init', '-q')
    _git(repo, 'add', '-A')
    _git(repo, 'commit', '-q', '-m', 'first')
    (repo / 'lab' / 'dropped.txt').unlink()
    (repo / 'lab' / 'first.txt').write_text('two\n')
    _git(repo, 'add', '-A')
    _git(repo, 'commit', '-q', '-m', 'second')
    return repo


def _send(repo: Path, destination: Path, *commit: str) -> str:
    return subprocess.run([str(repo / 'lab' / 'tools' / SCRIPT.name), str(destination), *commit], check=True,
                          capture_output=True, text=True).stdout


def _tree(folder: Path) -> dict:
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(folder.rglob('*')) if p.is_file()}


def test_the_copy_equals_the_commit_and_keeps_what_git_ignores(repo, tmp_path):
    """The first commit goes out, the machine adds its own ignored files, and the second commit follows: the copy
    then holds the second commit's tracked files and no others but the ignored ones, each as the machine left it, and
    checkout.json names the commit sent. An older commit named on the command line brings its own files back."""
    there = tmp_path / 'machine'
    first, second = _git(repo, 'rev-parse', 'HEAD~1'), _git(repo, 'rev-parse', 'HEAD')
    assert first in _send(repo, there, 'HEAD~1')
    copy = there / 'checkout'
    assert (copy / 'lab' / 'dropped.txt').is_file() and json.loads((there / 'checkout.json').read_text())['commit'] == first
    for name in KEPT:
        (copy / name).parent.mkdir(parents=True, exist_ok=True)
        (copy / name).write_text(f'the machine\'s own {name}\n')
    (copy / 'lab' / 'stray.txt').write_text('neither tracked nor ignored\n')
    _send(repo, there)
    tracked = {name: (repo / name).read_bytes() for name in _git(repo, 'ls-files').splitlines()}
    kept = {name: f'the machine\'s own {name}\n'.encode() for name in KEPT}
    assert _tree(copy) == {**tracked, **kept}
    assert (copy / 'lab' / 'first.txt').read_text() == 'two\n'
    assert (copy / 'python' / 'protection' / 'sources' / 'kept.yml').read_text() == 'tracked\n'
    record = json.loads((there / 'checkout.json').read_text())
    assert record['commit'] == second and record['sent'].endswith('Z')
    _send(repo, there, first)
    assert (copy / 'lab' / 'dropped.txt').is_file() and (copy / 'lab' / 'first.txt').read_text() == 'one\n'
    assert all((copy / name).is_file() for name in KEPT)


def test_the_script_refuses_a_commit_it_cannot_name_and_a_wrong_count_of_arguments(repo, tmp_path):
    there = tmp_path / 'machine'
    script = str(repo / 'lab' / 'tools' / SCRIPT.name)
    assert subprocess.run([script, str(there), 'no-such-commit'], capture_output=True).returncode != 0
    assert not there.exists()
    assert subprocess.run([script], capture_output=True).returncode == 2
