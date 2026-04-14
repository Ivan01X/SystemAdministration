import pexpect
import socket
import ipaddress
import pytest


def test_gw():

    print(" ")
    print("Entered test case for: gw")

    print("If following cases returns 0 = Passed!")

    print(" ")
    print("Testing IP address and Netmask")
    cmd_addr = pexpect.spawn("ip -o -f inet addr show")
    assert cmd_addr.expect(["10.0.0.1/24", pexpect.EOF]) == 0

    print("Testing if router can ping 10.0.2.2")
    cmd_ping = pexpect.spawn("ping -c 3 10.0.2.2")
    assert cmd_ping.expect(["64 bytes from", pexpect.EOF]) == 0

    print("Testing Ip-forwarding")
    cmd_forward = pexpect.spawn("cat /proc/sys/net/ipv4/ip_forward")
    assert cmd_forward.expect(["1", pexpect.EOF]) == 0

    print("Testing Masquerade")
    cmd_masq = pexpect.spawn('iptables -t nat -L')
    assert cmd_masq.expect(["MASQUERADE", pexpect.EOF]) == 0
  
def test_server():

    print(" ")
    print("Entered test case for: server")

    print("If following cases returns 0 = Passed!")

    print(" ")
    print("Testing IP address and Netmask")
    cmd_addr = pexpect.spawn("ip -o -f inet addr show")
    assert cmd_addr.expect(["10.0.0.2/24", pexpect.EOF]) == 0

    print("Testing Gateway")
    cmd_gateway = pexpect.spawn("ip route")
    assert cmd_gateway.expect(["10.0.0.1", pexpect.EOF]) == 0

    print("Testing if server can ping router")
    cmd_ping = pexpect.spawn("ping -c 3 10.0.0.1")
    assert cmd_ping.expect(["64 bytes from", pexpect.EOF]) == 0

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


def test_client2():

    print(" ")
    print("Entered test case for: client2")

    print("If following cases returns 0 = Passed!")

    print(" ")
    print("Testing IP address and Netmask")
    cmd_addr = pexpect.spawn("ip -o -f inet addr show")
    assert cmd_addr.expect(["10.0.0.4/24", pexpect.EOF]) == 0

    print("Testing Gateway")
    cmd_gateway = pexpect.spawn("ip route")
    assert cmd_gateway.expect(["10.0.0.1", pexpect.EOF]) == 0

    print("Testing if clien2 can ping router")
    cmd_ping = pexpect.spawn("ping -c 3 10.0.0.1")
    assert cmd_ping.expect(["64 bytes from", pexpect.EOF]) == 0

    

def main():    
    hostname = socket.gethostname()

    if hostname == "gw":
        test_gw()
    elif hostname == "server":
        test_server()
    elif hostname == "client-1":
        test_client1()
    elif hostname == "client-2":
        test_client2()


        

if __name__ == "__main__":
    main()
