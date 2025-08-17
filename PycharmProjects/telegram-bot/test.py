import sys


a = sys.stdin.read()
print(a + "\n")
sys.stderr.write("this is an error\n")
sys.stdout.write("this is not an error")