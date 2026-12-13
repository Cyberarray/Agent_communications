# {"act":"FEAT","lang":"flux","mod":"parser|test","dep":[],"diff":"deterministic parser/evaluator assertions"}
import subprocess
import sys

def run(expr):
    res = subprocess.run([sys.executable, 'parser.py', expr], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    return int(res.stdout.strip())

def test_precedence():
    assert run('1 + 2 * 3') == 7

def test_parentheses():
    assert run('(1 + 2) * 3') == 9

def test_division():
    assert run('10 / 2') == 5

def test_nested():
    assert run('((1 + 2) * (3 + 4))') == 21

if __name__ == '__main__':
    test_precedence()
    test_parentheses()
    test_division()
    test_nested()
    print('PARSER_TESTS_OK')
