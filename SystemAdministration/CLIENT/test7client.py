import pexpect

def test_Client_To_NIS(): 
    cmd = pexpect.spawn("ypwhich")
    assert cmd.expect(["server", pexpect.EOF]) == 0

def test_Client_Services(): 
    cmd1 = pexpect.spawn("systemctl status ypbind")
    assert cmd1.expect(["active", pexpect.EOF]) == 0
    
def test_Client_NSswitch(): 
    cmd2 = pexpect.spawn("ypcat passwd")
    assert cmd2.expect(["student", pexpect.EOF]) == 0

    cmd3 = pexpect.spawn("ypcat group")
    assert cmd3.expect(["student:!:1000:", pexpect.EOF]) == 0

    cmd4 = pexpect.spawn("ypcat hosts")
    assert cmd4.expect(["10.0.0.2", pexpect.EOF]) == 0 # hittar servers  IP adress

def test_Client_Maps():

    cmd5 = pexpect.spawn("ls -a /etc | grep defaultdomain")
    assert cmd5.expect(["defaultdomain", pexpect.EOF]) == 0

    cmd6 = pexpect.spawn("ls -a /etc | grep nsswitch.conf")
    assert cmd6.expect(["nsswitch.conf", pexpect.EOF]) == 0

    cmd7 = pexpect.spawn("ls -a /var | grep yp")
    assert cmd7.expect(["yp", pexpect.EOF]) == 0

    

    #cmd5 = pexpect.spawn("test -d /var/yp && echo exist") i detta fall vill inte pexpect ta emot&&

