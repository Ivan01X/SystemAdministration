import pexpect

def test_NIS_service(): 
    cmd = pexpect.spawn("systemctl status ypserv")
    assert cmd.expect(["active", pexpect.EOF]) == 0

    cmd1 = pexpect.spawn("systemctl status rpcbind")
    assert cmd1.expect(["active", pexpect.EOF]) == 0

def test_server_Maps():
    cmd5 = pexpect.spawn("ls -a /etc | grep defaultdomain")
    assert cmd5.expect(["defaultdomain", pexpect.EOF]) == 0

    cmd6 = pexpect.spawn("ls -a /var | grep yp")
    assert cmd6.expect(["yp", pexpect.EOF]) == 0
