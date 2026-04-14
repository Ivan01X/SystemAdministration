import pexpect

def test_export_server():
    cmd = pexpect.spawn("cat /etc/exports | grep /home1")
    assert cmd.expect(["10.0.0.3", pexpect.EOF]) == 0

    cmd = pexpect.spawn("cat /etc/exports | grep /home1")
    assert cmd.expect(["10.0.0.4", pexpect.EOF]) == 0

    cmd = pexpect.spawn("cat /etc/exports | grep /home2")
    assert cmd.expect(["10.0.0.3", pexpect.EOF]) == 0

    cmd = pexpect.spawn("cat /etc/exports | grep /home2")
    assert cmd.expect(["10.0.0.4", pexpect.EOF]) == 0


def test_exportrights_server():

    cmd = pexpect.spawn("cat /etc/exports | grep /home1")
    assert cmd.expect(["rw,no_root_squash,subtree_check", pexpect.EOF]) == 0


    cmd = pexpect.spawn("cat /etc/exports | grep /home2")
    assert cmd.expect(["rw,no_root_squash,subtree_check", pexpect.EOF]) == 0

    
