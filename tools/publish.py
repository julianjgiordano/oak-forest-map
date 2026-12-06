"""Copy chosen files from the drafts branch into a main checkout, then check it (added 6 Dec 2026).

    python3 tools/publish.py --drafts <drafts checkout> --main <main checkout> FILE_OR_FOLDER ...

Publishing is selective: drafts can hold work that is not ready (e.g. the vanished
buildings in Through Time), so only the named files go to main. Pages that mix ready
and unready parts (about/index.html, through-time/index.html) must be edited by hand
in the main checkout instead; this script refuses to copy them unless --allow-mixed.
Steps: copy each named path; rebuild story/index.html from beneath/ and the story
parts if either changed; run tools/tests/sitecheck.py on the main checkout; print
`git status`. It never commits or pushes: review the diff, add the CHANGELOG entry,
then commit and push main by hand (git -c push.negotiate=true push).
"""
import argparse, os, shutil, subprocess, sys, filecmp

MIXED = {'about/index.html', 'through-time/index.html'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--drafts', required=True); ap.add_argument('--main', required=True)
    ap.add_argument('--allow-mixed', action='store_true'); ap.add_argument('--no-check', action='store_true')
    ap.add_argument('paths', nargs='+')
    a = ap.parse_args(); d, m = os.path.abspath(a.drafts), os.path.abspath(a.main)
    changed = []
    for p in a.paths:
        p = p.strip('/')
        if p in MIXED and not a.allow_mixed:
            sys.exit(f'{p} mixes published and unpublished parts on drafts: edit it in the main checkout by hand, or pass --allow-mixed')
        src, dst = os.path.join(d, p), os.path.join(m, p)
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)
        else:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst) and filecmp.cmp(src, dst, shallow=False):
                continue
            shutil.copy2(src, dst)
        changed.append(p); print('copied', p)
    if any(p.startswith(('beneath/', 'tools/story_parts', 'tools/make_story.py')) for p in changed):
        subprocess.run([sys.executable, 'tools/make_story.py', '.'], cwd=m, check=True)
        print('rebuilt story/index.html')
    if not a.no_check:
        r = subprocess.run([sys.executable, os.path.join(m, 'tools/tests/sitecheck.py'), m])
        if r.returncode:
            sys.exit('page check failed: fix before committing')
    subprocess.run(['git', 'status', '--short'], cwd=m)
    print('Next: add the CHANGELOG entry, review `git diff`, commit, push main, then check the live site.')


if __name__ == '__main__':
    main()
