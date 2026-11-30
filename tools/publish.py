#!/usr/bin/env python3
"""Replace the contents of your website folder with this codebase and push it to GitHub.

    python tools/publish.py "path/to/synexis website"

A full backup of the old folder is made first. Git history is kept. No force push.
"""
import datetime, pathlib, shutil, stat, subprocess, sys

SRC = pathlib.Path(__file__).resolve().parents[1]
SKIP = shutil.ignore_patterns('.git', 'dist', '__pycache__', '*.pyc', '.env', '.DS_Store')

def git(*args, check=True, quiet=False):
    r = subprocess.run(['git', *args], cwd=target, text=True, capture_output=quiet)
    if check and r.returncode:
        sys.exit(f'\nStopped: "git {" ".join(args)}" failed. {r.stderr or ""}\nYour backup is at {backup}')
    return r

def force_remove(func, path, _):          # Windows read-only files
    pathlib.Path(path).chmod(stat.S_IWRITE)
    func(path)

if len(sys.argv) != 2 or not sys.argv[1].strip():
    sys.exit(__doc__)
target = pathlib.Path(sys.argv[1]).expanduser().resolve()
if not target.is_dir():
    sys.exit(f'Folder not found: {target}')
home = pathlib.Path.home().resolve()
protected = [home, *home.parents, home/'Desktop', home/'Documents', home/'Downloads']
if target in protected or target == SRC or target in SRC.parents or SRC in target.parents:
    sys.exit('Choose your website folder itself. It must be separate from this codebase.')
if not shutil.which('git'):
    sys.exit('Git is not installed. Get it from https://git-scm.com and try again.')

stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
backup = target.with_name(f'{target.name}-backup-{stamp}')
print(f'\nFolder:  {target}\nBackup:  {backup}\n\nIt currently contains:')
for p in sorted(target.iterdir())[:30]:
    print('  ', p.name)
print('\nEverything except the Git history (.git) will be replaced.')
if input('Type REPLACE to continue: ').strip() != 'REPLACE':
    sys.exit('Cancelled. Nothing was changed.')

shutil.copytree(target, backup, symlinks=True)
print('Backup made.')
for p in target.iterdir():
    if p.name == '.git':
        continue
    if p.is_dir() and not p.is_symlink():
        shutil.rmtree(p, onerror=force_remove)
    else:
        p.unlink()
shutil.copytree(SRC, target, ignore=SKIP, dirs_exist_ok=True)
print('New website copied.')

# Save the original Synexis logo into the code, so it is committed with the site.
logo = target/'src/img/logo.webp'
# Reuse a copy already saved in the old folder.
if not logo.exists() and (backup/'src/img/logo.webp').exists():
    shutil.copy2(backup/'src/img/logo.webp', logo)
if not logo.exists():
    subprocess.run([sys.executable, str(target/'tools/fetch_logo.py')])
if not logo.exists():
    print('\nWARNING: the original logo is not saved yet.')
    if input('Type CONTINUE to push without it, or press Enter to stop: ').strip() != 'CONTINUE':
        sys.exit(f'Stopped before pushing. Put logo.webp in {SRC / "src/img"} and run this again. Backup: {backup}')
for cache in [*target.glob('__pycache__'), *target.glob('tools/__pycache__')]:
    shutil.rmtree(cache, ignore_errors=True)


if not (target/'.git').exists():
    git('init')
    git('symbolic-ref', 'HEAD', 'refs/heads/main')
if git('remote', 'get-url', 'origin', check=False, quiet=True).returncode:
    url = input('Paste your GitHub repository address (https://github.com/NAME/REPO.git): ').strip()
    if not url:
        sys.exit('No address given. Files are replaced but not pushed.')
    git('remote', 'add', 'origin', url)
print('Pushing to:', git('remote', 'get-url', 'origin', quiet=True).stdout.strip())

# A brand-new local repo builds on top of whatever GitHub already has.
if git('rev-parse', '--verify', 'HEAD', check=False, quiet=True).returncode:
    git('fetch', 'origin')
    for name in ('main', 'master'):
        if not git('rev-parse', '--verify', f'origin/{name}', check=False, quiet=True).returncode:
            git('symbolic-ref', 'HEAD', f'refs/heads/{name}')
            git('reset', f'origin/{name}')
            break

git('add', '-A')
if git('diff', '--cached', '--quiet', check=False).returncode:
    git('commit', '-m', 'New animated, mobile-ready Synexis website')
git('push', '-u', 'origin', 'HEAD')
print('\nDone. Your code is on GitHub. Now follow "Deploy on Render" in README.md.')
