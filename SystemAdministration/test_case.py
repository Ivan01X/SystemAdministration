import pwd
import pexpect

def test(): #körs med pytest
    cmd = pexpect.spawn("su games")
    assert cmd.expect(["This account is currently not available.", pexpect.EOF]) == 0
    
try: #Körs med standard kompilering
    pwd.getpwnam("root")
except KeyError:
    print("User root does not exist.")

try:
    pwd.getpwnam("games")
except KeyError:
    print("User games does not exist.")



