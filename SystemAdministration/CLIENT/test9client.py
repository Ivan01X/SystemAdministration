import pexpect

def test_mounted():

    cmd = pexpect.spawn("df -h")
    assert cmd.expect(["/usr/local", pexpect.EOF]) == 0

    cmd = pexpect.spawn("cat /etc/nsswitch.conf | grep automount:")
    assert cmd.expect(["nis", pexpect.EOF]) == 0
