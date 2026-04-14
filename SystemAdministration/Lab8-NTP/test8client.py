import pexpect

def test_NTP_client():
    cmd = pexpect.spawn("ntpq -p")
    assert cmd.expect(["gw.gruppnamn.ex", pexpect.EOF]) == 0

    cmd3 = pexpect.spawn("ntpstat")
    assert cmd3.expect(["synchronised to NTP server", pexpect.EOF]) == 0
