import pexpect
import socket
import ipaddress
import pytest

def test_client1DIG():
    cmd_dig = pexpect.spawn("dig liu.se")
    assert cmd_dig.expect(["10.0.0.2", pexpect.EOF]) == 0

    cmd_dig2 = pexpect.spawn("dig 130.236.18.52")
    assert cmd_dig2.expect(["10.0.0.2", pexpect.EOF]) == 0

    cmd_dig3 = pexpect.spawn("dig client-2.gruppnamn.exempel.com")
    assert cmd_dig3.expect(["10.0.0.4", pexpect.EOF]) == 0

    cmd_dig4 = pexpect.spawn("dig gw.gruppnamn.exempel.com")
    assert cmd_dig4.expect(["10.0.0.1", pexpect.EOF]) == 0

    cmd_dig5 = pexpect.spawn("dig gruppnamn.exempel.com")
    assert cmd_dig5.expect(["10.0.0.2", pexpect.EOF]) == 0
    
def test_client2DIG():
    cmd_dig = pexpect.spawn("dig liu.se")
    assert cmd_dig.expect(["10.0.0.2", pexpect.EOF]) == 0

    cmd_dig2 = pexpect.spawn("dig 130.236.18.52")
    assert cmd_dig2.expect(["10.0.0.2", pexpect.EOF]) == 0

    cmd_dig3 = pexpect.spawn("dig client-1.gruppnamn.exempel.com")
    assert cmd_dig3.expect(["10.0.0.3", pexpect.EOF]) == 0

    cmd_dig4 = pexpect.spawn("dig gw.gruppnamn.exempel.com")
    assert cmd_dig4.expect(["10.0.0.1", pexpect.EOF]) == 0

    cmd_dig5 = pexpect.spawn("dig gruppnamn.exempel.com")
    assert cmd_dig5.expect(["10.0.0.2", pexpect.EOF]) == 0
