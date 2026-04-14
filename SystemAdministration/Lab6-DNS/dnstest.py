import pexpect
import pytest
import socket


def test_syntax():
    cmd_conf = pexpect.spawn("named-checkconf /etc/bind/named.conf.local")
    assert cmd_conf.expect(["", pexpect.EOF]) == 0
def test_zones():
    cmd_czone = pexpect.spawn("named-checkzone gruppnamn.exempel.com  /etc/bind/zones/gruppnamn.exempel.com")
    assert cmd_czone.expect(["OK", pexpect.EOF]) == 0

    cmd_czonr = pexpect.spawn("named-checkzone 0.0.10.in-addr.arpa /etc/bind/zones/reverse/rec.10.0.0")
    assert cmd_czonr.expect(["OK", pexpect.EOF]) == 0
def test_bind9():
    cmd_reload = pexpect.spawn("systemctl reload bind9.service")
    assert cmd_reload.expect(["", pexpect.EOF]) == 0
    
    cmd_running = pexpect.spawn("systemctl status bind9.service")
    assert cmd_running.expect(["running", pexpect.EOF]) == 0
def test_dig():
    cmd_dig = pexpect.spawn("dig gruppnamn.exempel.com")
    assert cmd_dig.expect(["10.0.0.2", pexpect.EOF]) == 0

    cmd_rdig = pexpect.spawn("dig -x 10.0.0.2")
    assert cmd_rdig.expect(["ns1.gruppnamn.exempel.com", pexpect.EOF]) == 0
