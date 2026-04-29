from pathlib import Path
import subprocess

PROJECT_DIR = Path(__file__).resolve().parent
REPO_URL = 'https://github.com/xavierx88/github-python-ui-sample.git'
BRANCH = 'main'


def run(command, check=True):
    print('Running:', ' '.join(command))
    subprocess.run(command, cwd=PROJECT_DIR, check=check)


def main():
    run(['git', 'init'])
    run(['git', 'add', '-A'])
    run(['git', 'commit', '-m', 'Initial commit'], check=False)
    run(['git', 'branch', '-M', BRANCH])
    run(['git', 'remote', 'remove', 'origin'], check=False)
    run(['git', 'remote', 'add', 'origin', REPO_URL])
    run(['git', 'push', '-u', 'origin', BRANCH])


if __name__ == '__main__':
    main()
