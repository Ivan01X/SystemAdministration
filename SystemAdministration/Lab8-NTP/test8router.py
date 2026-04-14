import pexpect

def test_NTP_router(): 
    cmd = pexpect.spawn("ntpq -p")
    assert cmd.expect(["se.pool.ntp.org", pexpect.EOF]) == 0

def test_clock():
    cmd = pexpect.spawn("cat /etc/ntp.conf")
    assert cmd.expect(["restrict -4 default kod notrap nomodify nopeer noquery limited", pexpect.EOF]) == 0
    cmd = pexpect.spawn("cat /etc/ntp.conf")
    assert cmd.expect(["restrict -6 default kod notrap nomodify nopeer noquery limited", pexpect.EOF]) == 0

    cmd = pexpect.spawn("cat /etc/ntp.conf | grep nopeer | grep " + '"' + "#" + '"')
    assert cmd.expect(["", pexpect.EOF]) == 0
