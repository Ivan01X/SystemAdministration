import pexpect

def test_client1():

    print(" ")
    print("Entered test case for: client1")

    print("If following cases returns 0 = Passed!")

    print(" ")
    print("Testing IP address and Netmask")
    cmd_addr = pexpect.spawn("ip -o -f inet addr show")
    assert cmd_addr.expect(["10.0.0.3/24", pexpect.EOF]) == 0

    print("Testing Gateway")
    cmd_gateway = pexpect.spawn("ip route")
    assert cmd_gateway.expect(["10.0.0.1", pexpect.EOF]) == 0

    print("Testing if client1 can ping router")
    cmd_ping = pexpect.spawn("ping -c 3 10.0.0.1")
    assert cmd_ping.expect(["64 bytes from", pexpect.EOF]) == 0

