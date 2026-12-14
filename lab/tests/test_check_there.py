"""lab/tools/check_there.sh, which runs the lab's checks for one commit on a compute machine in a code folder of that
commit's own: run here against a local folder that stands for the machine, on a small repository whose `make check`
records what it was given."""
import json
import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

import pytest

from worldlab.spec import LAB

TOOLS = LAB / 'tools'
pytestmark = pytest.mark.skipif(any(shutil.which(tool) is None for tool in ('git', 'rsync', 'make', 'setsid')),
                                reason='the script takes git, rsync, make and setsid')
# The machine's own files in its main copy: what Git ignores and the checks read.
OWN = ('upstream/model.tar.gz', 'python/atmosphere/rain/inputs/table.dat', 'python/atmosphere/rain/cache/a/b.npy',
       'python/protection/sources/kernel.bsp', 'python/illumination/sky/data/x.bin')
# A `make check` that records its Python, its temporary folder, the machine's files it finds and whether it was
# started with SIGINT ignored, leaves a read-only folder and symlinks (one to a read-only file outside the temporary
# folder and one broken) in the temporary folder as the lab's store leaves its cases, and whose last recipe line ends
# with the status that the tracked file `status` holds.
MAKEFILE = ('check:\n'
            '\t@echo "python $(PYTHON)"\n'
            '\t@echo "tmpdir $$TMPDIR"\n'
            '\t@test -d "$$TMPDIR" && echo "tmpdir is a folder"\n'
            '\t@test -f upstream/model.tar.gz && echo "upstream found"\n'
            '\t@test -f lab/local.toml && echo "local.toml found"\n'
            '\t@mkdir -p "$$TMPDIR/case/windows" && touch "$$TMPDIR/case/windows/w.dat"'
            ' && ln -s "$$PWD/upstream/model.tar.gz" "$$TMPDIR/case/ext_link"'
            ' && ln -s "$$TMPDIR/missing_target" "$$TMPDIR/case/broken_link"'
            ' && chmod a-w "$$TMPDIR/case/windows" "$$TMPDIR/case"\n'
            '\t@"$(PYTHON)" -c "import signal; print(\'sigint\', \'ignored\' if signal.getsignal(signal.SIGINT)'
            ' is signal.SIG_IGN else \'default\')"\n'
            '\t@exit $$(cat status)\n')


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(['git', '-C', str(repo), '-c', 'user.name=test', '-c', 'user.email=test@example.org', *args],
                          check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def repo(tmp_path) -> Path:
    """A repository holding the two scripts at their place, a Makefile whose checks pass, and a second commit whose
    checks fail."""
    repo = tmp_path / 'repo'
    (repo / 'lab' / 'tools').mkdir(parents=True)
    for script in ('send_checkout.sh', 'check_there.sh'):
        shutil.copy2(TOOLS / script, repo / 'lab' / 'tools' / script)
    (repo / 'python' / 'protection' / 'sources').mkdir(parents=True)
    (repo / 'python' / 'protection' / 'sources' / 'kept.yml').write_text('tracked\n')
    (repo / 'Makefile').write_text(MAKEFILE)
    (repo / 'status').write_text('0\n')
    _git(repo, 'init', '-q')
    _git(repo, 'add', '-A')
    _git(repo, 'commit', '-q', '-m', 'the checks pass')
    (repo / 'status').write_text('3\n')
    _git(repo, 'add', '-A')
    _git(repo, 'commit', '-q', '-m', 'the checks fail')
    return repo


@pytest.fixture
def machine(tmp_path) -> Path:
    """The machine's folder: its main copy with the files of its own, and a Python environment's folder."""
    machine = tmp_path / 'machine'
    for name in OWN:
        (machine / 'checkout' / name).parent.mkdir(parents=True, exist_ok=True)
        (machine / 'checkout' / name).write_text(f'the machine\'s own {name}\n')
    os.chmod(machine / 'checkout' / 'upstream' / 'model.tar.gz', 0o444)
    (machine / 'checkout' / 'lab').mkdir()
    (machine / 'checkout' / 'lab' / 'local.toml').write_text('[roots]\n')
    (machine / 'checkout' / 'lab' / 'only_in_main.txt').write_text('a tracked file of the main copy\'s commit\n')
    (machine / 'venv' / 'bin').mkdir(parents=True)
    (machine / 'venv' / 'bin' / 'python').symlink_to(sys.executable)
    return machine


def _check(repo: Path, machine: Path, *args: str) -> subprocess.CompletedProcess:
    """The script's run, in an environment without what an outer `make check` hands down: the suite may itself be
    running under make and under this script."""
    outer = ('CHECK_PYTHON', 'MAKEFLAGS', 'MFLAGS', 'MAKELEVEL', 'MAKEOVERRIDES')
    env = {name: value for name, value in os.environ.items() if name not in outer}
    return subprocess.run([str(repo / 'lab' / 'tools' / 'check_there.sh'), str(machine), *args], capture_output=True,
                          text=True, env={**env, 'CHECK_POLL_S': '0.1'})


def test_the_checks_run_in_the_commits_own_folder_with_the_machines_files(repo, machine):
    """The first commit's checks run in branches/<name>/checkout, which holds the commit, the machine's own files as
    hard links to the main copy's and a copy of its local.toml, and nothing else of the main copy; they take the
    environment's Python and a temporary folder on the machine's drive, and start with SIGINT as the script's caller
    has it, at its default wherever the caller's is, which the suite's tests of stopping a run need. Once the checks
    pass, the detached runner removes that temporary folder (including its read-only test case and symlinks) without
    altering read-only symlink targets outside it, and the script returns the checks' status and the end of their log."""
    first = _git(repo, 'rev-parse', 'HEAD~1')
    done = _check(repo, machine, 'HEAD~1', 'work')
    assert done.returncode == 0, done.stderr
    folder = machine / 'branches' / 'work'
    copy = folder / 'checkout'
    assert json.loads((folder / 'checkout.json').read_text())['commit'] == first
    assert (copy / 'status').read_text() == '0\n' and (copy / 'python/protection/sources/kept.yml').is_file()
    for name in OWN:
        assert (copy / name).samefile(machine / 'checkout' / name), name
    assert (copy / 'lab' / 'local.toml').read_text() == '[roots]\n'
    assert not (copy / 'lab' / 'local.toml').samefile(machine / 'checkout' / 'lab' / 'local.toml')
    assert not (copy / 'lab' / 'only_in_main.txt').exists()
    log = (folder / 'check.log').read_text()
    assert f'python {machine}/venv/bin/python' in log
    assert f'tmpdir {machine}/tmp/check-work' in log and 'tmpdir is a folder' in log
    assert 'upstream found' in log and 'local.toml found' in log
    ours = 'ignored' if signal.getsignal(signal.SIGINT) is signal.SIG_IGN else 'default'
    assert f'sigint {ours}' in log
    assert (folder / 'check.exit').read_text().strip() == '0'
    assert not (machine / 'tmp' / 'check-work').exists()
    assert 'check_there.sh: warning:' not in log
    assert (machine / 'checkout' / 'upstream' / 'model.tar.gz').stat().st_mode & 0o777 == 0o444
    assert f'sigint {ours}' in done.stdout


def test_a_failing_commit_returns_the_checks_status_and_a_later_one_reuses_the_folder(repo, machine):
    """The second commit's checks fail, so the detached runner leaves the temporary folder and its read-only case in
    place for inspection, and the script returns the status make gives a failed recipe, 2, with the recipe's own status
    in the log; on a later run of the first commit in the same folder, the script clears that failed temporary folder
    beforehand, removes the new temporary folder once the run passes, and keeps the machine's files linked and the
    folder's own local.toml as it was changed."""
    failed = _check(repo, machine, 'HEAD', 'work')
    folder = machine / 'branches' / 'work'
    assert failed.returncode == 2 and (folder / 'check.exit').read_text().strip() == '2'
    assert 'Error 3' in (folder / 'check.log').read_text() and 'Error 3' in failed.stdout
    (folder / 'checkout' / 'lab' / 'local.toml').write_text('[roots]\n# changed in this folder\n')
    left = machine / 'tmp' / 'check-work' / 'case'
    assert left.is_dir() and not os.access(left, os.W_OK)
    again = _check(repo, machine, 'HEAD~1', 'work')
    assert again.returncode == 0, again.stderr
    assert (folder / 'check.exit').read_text().strip() == '0'
    assert not (machine / 'tmp' / 'check-work').exists()
    assert (folder / 'checkout' / 'upstream' / 'model.tar.gz').samefile(machine / 'checkout/upstream/model.tar.gz')
    assert '# changed in this folder' in (folder / 'checkout' / 'lab' / 'local.toml').read_text()


def test_the_folder_takes_the_commits_short_hash_and_refuses_a_name_that_leaves_it(repo, machine):
    """Without a name the folder is the commit's short hash; a name with a slash or a leading dot is refused before
    anything is sent."""
    short = _git(repo, 'rev-parse', '--short', 'HEAD~1')
    assert _check(repo, machine, 'HEAD~1').returncode == 0
    assert (machine / 'branches' / short / 'check.exit').is_file()
    assert not (machine / 'tmp' / f'check-{short}').exists()
    for name in ('../elsewhere', '.hidden', 'a/b'):
        refused = _check(repo, machine, 'HEAD~1', name)
        assert refused.returncode == 2 and 'takes letters' in refused.stderr
    assert sorted(p.name for p in (machine / 'branches').iterdir()) == [short]


@pytest.mark.skipif(getattr(os, 'geteuid', lambda: -1)() == 0, reason='root bypasses directory write permissions')
def test_a_cleanup_failure_after_passing_checks_warns_and_exits_zero(repo, machine):
    """When `make check` passes yet removing its temporary folder fails, the detached runner logs an explicit warning
    to `check.log` after the removal error and writes 0 to `check.exit`, and the script exits 0 with both the error
    and the final warning line in the log tail."""
    (repo / 'Makefile').write_text(MAKEFILE.replace('\t@exit $$(cat status)\n',
                                                    '\t@chmod a-w "$$(dirname "$$TMPDIR")"\n\t@exit 0\n'))
    _git(repo, 'add', 'Makefile')
    _git(repo, 'commit', '-q', '-m', 'make the temporary folder parent read-only during a passing run')
    tmp_parent = machine / 'tmp'
    try:
        done = _check(repo, machine, 'HEAD', 'cleanup-warn')
    finally:
        if tmp_parent.exists():
            os.chmod(tmp_parent, 0o755)
    folder = machine / 'branches' / 'cleanup-warn'
    log = (folder / 'check.log').read_text()
    expected_tmp = f'{tmp_parent}/check-cleanup-warn'
    warning = f'check_there.sh: warning: checks passed; failed to remove {expected_tmp}'
    assert done.returncode == 0, done.stderr
    assert (folder / 'check.exit').read_text().strip() == '0'
    assert (tmp_parent / 'check-cleanup-warn').is_dir()
    assert 'Permission denied' in log and 'Permission denied' in done.stdout
    assert log.splitlines()[-1] == warning and warning in done.stdout
