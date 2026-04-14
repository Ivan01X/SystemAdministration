import pexpect

def test_NTP_server():
    cmd = pexpect.spawn("ntpq -p")
    assert cmd.expect(["gw.gruppnamn.ex", pexpect.EOF]) == 0

    cmd4 = pexpect.spawn("ntpdate -q gw")
    assert cmd4.expect(["server 10.0.0.1, stratum 2", pexpect.EOF]) == 0

    cmd5 = pexpect.spawn("ntpstat")
    assert cmd5.expect(["polling server every", pexpect.EOF]) == 0
