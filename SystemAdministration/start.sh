#!/bin/bash

function check_port(){
myport=$1
result=$(ss -ln src :$myport | grep -Ec -e "\<$myport\>")
if [ "$result" -ge 1 ]; then
  #echo "Port $myport is in use (result == $result) "
    echo -1
else
  #echo "Port $myport is NOT in use (result == $result) "
    echo 0
fi
}

DISK_LOCATION="$HOME/machine"
function check_create(){
    #check if disk exists if not create
    if [[ ! -f "$DISK_LOCATION/$1" ]]; then
	echo "Creating disk  $1 for machine"
	if [ $2 == "qcow2" ]
	then
	    qemu-img create -f $2 -F vmdk -o backing_file=$BACKING_FILE $DISK_LOCATION/$1
	else
	    qemu-img create -f $2  $DISK_LOCATION/$1 1G
	fi
    fi

}

PORT=2220
while [  "$(check_port $PORT)" -lt 0 ]; do

             let PORT=PORT+1

done

mac1=$(printf '00:60:2F:%02X:%02X:%02X\n' $[RANDOM%256] $[RANDOM%256] $[RANDOM%256])
mac2=$(printf '00:60:2F:%02X:%02X:%02X\n' $[RANDOM%256] $[RANDOM%256] $[RANDOM%256])
mac3=$(printf '00:60:2F:%02X:%02X:%02X\n' $[RANDOM%256] $[RANDOM%256] $[RANDOM%256])
mac4=$(printf '00:60:2F:%02X:%02X:%02X\n' $[RANDOM%256] $[RANDOM%256] $[RANDOM%256])

QEMU_BIN=/courses/TDDI41/qemu7/qemu-system-x86_64
BACKING_FILE=/courses/TDDI41/debian11.vmdk
INT_CTL="/tmp/$USER-uml/$$/int-vde-ctl"
mkdir -p $INT_CTL
#Start VDE switch
vde_switch -daemon -sock $INT_CTL

#Check and setup  disk
if [[ ! -f "$DISK_LOCATION" ]]; then
    mkdir -p "$DISK_LOCATION"
fi


check_create "router.11.img" "qcow2"
check_create "server.11.img" "qcow2"
check_create "client1.11.img" "qcow2"
check_create "client2.11.img" "qcow2"
check_create "disk1.img"  "raw"
check_create "disk2.img"  "raw"
check_create "disk3.img"  "raw"
check_create "disk4.img"  "raw"
check_create "disk5.img"  "raw"
check_create "disk6.img"  "raw"
check_create "disk7.img"  "raw"
check_create "disk8.img"  "raw"

#
#Start router
$QEMU_BIN  -m 1024 -hda $DISK_LOCATION/router.11.img   -netdev user,id=v1,hostfwd=tcp:127.0.0.1:$PORT-:22  -device e1000,netdev=v1   -netdev vde,id=v0,sock=$INT_CTL,mode=0770 -device rtl8139,netdev=v0  -name router -device qemu-xhci,id=xhci -device usb-tablet,bus=xhci.0 -enable-kvm &


#Start server
$QEMU_BIN  -m 1024 -hda $DISK_LOCATION/server.11.img  -netdev vde,id=v0,sock=$INT_CTL,mode=0770 -device rtl8139,netdev=v0,mac=$mac2  -name server  -device qemu-xhci,id=xhci -device usb-tablet,bus=xhci.0  \
-device virtio-blk-pci,drive=disk0 -drive if=none,id=disk0,cache=none,format=raw,file=$DISK_LOCATION/disk1.img \
-device virtio-blk-pci,drive=disk1 -drive if=none,id=disk1,cache=none,format=raw,file=$DISK_LOCATION/disk2.img \
-device virtio-blk-pci,drive=disk2 -drive if=none,id=disk2,cache=none,format=raw,file=$DISK_LOCATION/disk3.img \
-device virtio-blk-pci,drive=disk3 -drive if=none,id=disk3,cache=none,format=raw,file=$DISK_LOCATION/disk4.img \
-device virtio-blk-pci,drive=disk4 -drive if=none,id=disk4,cache=none,format=raw,file=$DISK_LOCATION/disk5.img \
-device virtio-blk-pci,drive=disk5 -drive if=none,id=disk5,cache=none,format=raw,file=$DISK_LOCATION/disk6.img \
-device virtio-blk-pci,drive=disk6 -drive if=none,id=disk6,cache=none,format=raw,file=$DISK_LOCATION/disk7.img \
-device virtio-blk-pci,drive=disk7 -drive if=none,id=disk7,cache=none,format=raw,file=$DISK_LOCATION/disk8.img -enable-kvm -smp 2 &
#Client 1
$QEMU_BIN  -m 1024 -hda $DISK_LOCATION/client1.11.img    -netdev vde,id=v0,sock=$INT_CTL,mode=0770 -device rtl8139,netdev=v0,mac=$mac3  -name client1 -device qemu-xhci,id=xhci -device usb-tablet,bus=xhci.0 -enable-kvm&

#Client 2
$QEMU_BIN  -m 1024 -hda $DISK_LOCATION/client2.11.img    -netdev vde,id=v0,sock=$INT_CTL,mode=0770 -device rtl8139,netdev=v0,mac=$mac4  -name client2 -device qemu-xhci,id=xhci -device usb-tablet,bus=xhci.0 -enable-kvm &
if [ -z "$1" ]
  then
    echo "No argument supplied no extra servers will be started "
  else
    if [ "$1" -eq "$1" ] 2>/dev/null
    then
  for i in $(seq 1 $1);do
      check_create "extra$i.11.img" "qcow2"
      mac_tmp=$(printf '00:60:2F:%02X:%02X:%02X\n' $[RANDOM%256] $[RANDOM%256] $[RANDOM%256])
      $QEMU_BIN  -m 1024 -hda $DISK_LOCATION/extra$i.11.img    -netdev vde,id=v0,sock=$INT_CTL,mode=0770 -device rtl8139,netdev=v0,mac=$mac_tmp  -name extra$i -device qemu-xhci,id=xhci -device usb-tablet,bus=xhci.0 -enable-kvm -smp  2 &

    done
  else
    echo "ERROR:  paramter must be an integer."
    exit 1
  fi




fi

echo "You can access your router using ssh root@127.0.0.1 -p $PORT (password as password)"
