---
title: "packit(8): Packet analysis/injection tool - Linux man page"
source: "https://linux.die.net/man/8/packit"
---

# packit(8) - Linux man page

## Name

Packit - Packet analysis and injection tool

## Synopsis

Packet capture: **  
packit -m** capture [ **-cGHnvsX** ] [ **-i** *interface* ] [ **-r** | **-w** *file* ] expression

Packet injection: **  
packit -m** inject [ **-t** *protocol* ] [ **-aAbcCdDeFgGhHjJkKlLmMnNoOpPqQrRsSTuUvwWxXyYzZ** ] [ **-i** *interface* ]

## Description

# 无法访问此网站

网址为 **https://googleads.g.doubleclick.net/pagead/ads?client=ca-pub-5823754184406795&output=html&h=280&slotname=1862779642&adk=624377385&adf=928812129&pi=t.ma~as.1862779642&w=336&fwrn=1&fwrnh=100&lmt=1776880986&rafmt=1&format=336x280&url=https%3A%2F%2Flinux.die.net%2Fman%2F8%2Fpackit&fwr=0&fwrattr=false&rpe=1&resp_fmts=3&asro=0&aiactd=0&aicctd=0&ailctd=0&aimartd=4&aieuf=1&aicrs=1&uach=WyIiLCIxMC4wLjAiLCJ4ODYiLCIiLCIxNDUuMC43NjMyLjEwOSIsbnVsbCwwLG51bGwsIjY0IixbWyJOb3Q6QS1CcmFuZCIsIjk5LjAuMC4wIl0sWyJHb29nbGUgQ2hyb21lIiwiMTQ1LjAuNzYzMi4xMDkiXSxbIkNocm9taXVtIiwiMTQ1LjAuNzYzMi4xMDkiXV0sMF0.&abgtt=6&dt=1778664925728&bpp=1&bdt=350&idt=28&shv=r20260511&mjsv=m202605080101&ptt=9&saldr=aa&abxe=1&cookie=ID%3D6d80bb9977607f02%3AT%3D1778664587%3ART%3D1778664892%3AS%3DALNI_MbAvN9i0NaG35zpd9v-gvHwUn-U5Q&gpic=UID%3D00001383a99721c0%3AT%3D1778664587%3ART%3D1778664892%3AS%3DALNI_MZ5WNhe44SjhTO4z0W__CNxyA4xDA&eo_id_str=ID%3D2dde30782390ddb1%3AT%3D1778664587%3ART%3D1778664892%3AS%3DAA-Afjb7ow8jo9qDkvw4n3mXEZ3i&prev_fmts=0x0&nras=1&correlator=1013815352631&frm=20&pv=1&u_tz=480&u_his=4&u_h=1080&u_w=1920&u_ah=1040&u_aw=1920&u_cd=32&u_sd=1&dmc=8&adx=670&ady=355&biw=1920&bih=1080&scr_x=0&scr_y=0&eid=31098358%2C42532523%2C95386813%2C31098433&oid=2&pvsid=1177278846430736&tmod=1170069833&uas=0&nvt=1&fc=1920&brdim=10%2C10%2C10%2C10%2C1920%2C0%2C1920%2C1040%2C1920%2C1080&vis=1&rsz=%7C%7ClpE%7C&abl=CS&pfx=0&fu=128&bc=31&bz=1&ifi=2&uci=a!2&fsb=1&dtd=37** 的网页可能暂时无法连接，或者它已永久性地移动到了新网址。

ERR_SOCKET_NOT_CONNECTED      网址为 **https://googleads.g.doubleclick.net/pagead/ads?client=ca-pub-5823754184406795&output=html&h=280&slotname=1862779642&adk=624377385&adf=928812129&pi=t.ma~as.1862779642&w=336&fwrn=1&fwrnh=100&lmt=1776880986&rafmt=1&format=336x280&url=https%3A%2F%2Flinux.die.net%2Fman%2F8%2Fpackit&fwr=0&fwrattr=false&rpe=1&resp_fmts=3&asro=0&aiactd=0&aicctd=0&ailctd=0&aimartd=4&aieuf=1&aicrs=1&uach=WyIiLCIxMC4wLjAiLCJ4ODYiLCIiLCIxNDUuMC43NjMyLjEwOSIsbnVsbCwwLG51bGwsIjY0IixbWyJOb3Q6QS1CcmFuZCIsIjk5LjAuMC4wIl0sWyJHb29nbGUgQ2hyb21lIiwiMTQ1LjAuNzYzMi4xMDkiXSxbIkNocm9taXVtIiwiMTQ1LjAuNzYzMi4xMDkiXV0sMF0.&abgtt=6&dt=1778664925728&bpp=1&bdt=350&idt=28&shv=r20260511&mjsv=m202605080101&ptt=9&saldr=aa&abxe=1&cookie=ID%3D6d80bb9977607f02%3AT%3D1778664587%3ART%3D1778664892%3AS%3DALNI_MbAvN9i0NaG35zpd9v-gvHwUn-U5Q&gpic=UID%3D00001383a99721c0%3AT%3D1778664587%3ART%3D1778664892%3AS%3DALNI_MZ5WNhe44SjhTO4z0W__CNxyA4xDA&eo_id_str=ID%3D2dde30782390ddb1%3AT%3D1778664587%3ART%3D1778664892%3AS%3DAA-Afjb7ow8jo9qDkvw4n3mXEZ3i&prev_fmts=0x0&nras=1&correlator=1013815352631&frm=20&pv=1&u_tz=480&u_his=4&u_h=1080&u_w=1920&u_ah=1040&u_aw=1920&u_cd=32&u_sd=1&dmc=8&adx=670&ady=355&biw=1920&bih=1080&scr_x=0&scr_y=0&eid=31098358%2C42532523%2C95386813%2C31098433&oid=2&pvsid=1177278846430736&tmod=1170069833&uas=0&nvt=1&fc=1920&brdim=10%2C10%2C10%2C10%2C1920%2C0%2C1920%2C1040%2C1920%2C1080&vis=1&rsz=%7C%7ClpE%7C&abl=CS&pfx=0&fu=128&bc=31&bz=1&ifi=2&uci=a!2&fsb=1&dtd=37** 的网页可能暂时无法连接，或者它已永久性地移动到了新网址。 ![](data:image/png;base64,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) ![](data:image/png;base64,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)

**Packit** is a network auditing tool. It's value is derived from its ability to customize, inject, monitor, and manipulate IP traffic. By allowing you to define (spoof) all TCP, UDP, ICMP, IP, ARP, RARP and Ethernet header options, Packit can be useful in testing firewalls, intrusion detection systems, port scanning, simulating network traffic and general TCP/IP auditing. Packit is also an excellent tool for learning TCP/IP.

## Packit Base Options

**-m** *mode*

: Select a runtime mode. Currently supported modes
: are **capture** , **inject** and **trace** . The default is **inject** .

## Packet Capture Options

**Packet capture** options are as follows:

**-c** *count*

: Specify the number of packets to capture

**-e** Display link-layer header data.

**-G** Display the timestamp in GMT rather than localtime.

**-i** *interface*
: Listen on *interface* . If unspecified, packit will use the lowest
: numbered device in the 'up' state (excluding loopback).

**-n** Don't resolve host addresses to names but resolve ports numbers.
: Disables DNS lookups.

**-nn** Don't resolve ports numbers to their protocol names but resolve
: host addresses.

**-nnn** Don't resolve host addresses or port numbers.

**-r** *file*
: Read packet data from tcpdump formated binary log *file* . (example:
: a file created with -w)

**-s** *snaplen*
: Read snaplen bytes of data from each packet rather than the
: default of 68.

**-v** Enables verbose packet capture.

**-w** *file*
: Write the raw packets to *file* rather than displaying time to
: stderr.

**-X** Display hexadecimal & ascii dump of each packet up to snap
: length bytes.

*expression*
: selects which packets should be displayed. If no *expression* is
: given, all packets are displayed. See the **tcpdump** (1) man page for
: more detailed information.

## PACKET INJECTION / TRACE

Packet injection is used to define and inject IP based network traffic onto your network. You have the ability to define essentially any ARP, IP, TCP, UDP, ICMP and Ethernet header value. This can be valuable in a number of ways, including testing firewalls, intrusion detection systems, simulating traffic flow and general TCP/IP auditing.

## Choose Your Protocol

**-t** *protocol*

: Specify the type of packet to inject. Supported values are: **ARP** ,
: **TCP** , **UDP** and **ICMP** . This option defaults to **TCP**
: in inject mode and ICMP in trace mode.

## PACKET INJECTION / TRACE GENERAL

This section documents the operational command-line options.

**-c** *count*

: The value of *count* is the total number of packets we would like
: to inject (a count value of 0 means forver).

**-w** *interval*
: The number of seconds to wait between sending each packet burst
: (default: 1).

**-b** *burst rate*
: Specifies the number of packets to inject every interval (defined
: by -w). (A burst rate of 0 will send packets as quickly as
: possible)

**-h**
: Host response mode. Enabling this option will print any packet
: you inject and then wait (see -H for timeout) to see if the remote
: host responds.

**-H** *timeout*
: Specify the timeout value (in seconds) to use with '-h'.
: This value defaults to '1' second.

**-i** *interface*
: Specify the interface to transmit from, if the machine has
: multiple interfaces.

**-v**
: Verbose injection mode. Displays each packet you inject. It
: also has the same effect as in capture mode while used with
: the '-h' option.

**-p** *payload*
: This option defines the payload portion of the header.
: Hex payload should be prefixed with '0x' with each value
: separated by a whitespace.
: ASCII Example: -p 'hello, this is my packet'
: Hex Example: -p '0x 70 61 63 6B 69 74'

**-w** *interval*
: Specify the number of seconds to wait between packet bursts.
: This value defaults to '1' second.

**-Z** *length*
: Specify the size of the **packet** (s) to inject. (Max: 65535)

## Ip Header Options

This section documents the IP header command-line options.

**-s** *src address*

: The IP address the packet will appear to come from. If
: unspecified, packit will default to the IP address of the
: lowest numbered device in the 'up' state (excluding loopback).

**-sR** Use a random source IP address.

**-d** *dst address*
: The IP address of the machine you would like to contact.

**-dR** Use a random destination IP address.

**-o** *type of service*
: TOS values are typically in hexidecimal format, however, packit
: only accepts TOS values as integers.
: Below are the 4 valid TOS bit values:
: - Minimize delay: 16 (0x10)
: - Maximize throughput: 8 (0x08)
: - Maximize reliability: 4 (0x04)
: - Minimize monetary cost: 2 (0x02)

**-n** *ID number*
: The ID number is used to identify each datagram sent by a host.
: It generally increments by one with each datagram sent. This
: value is random by default.

**-T** *TTL*
: The TTL value defines the upper limit on the number of devices
: through which the datagram may pass to reach it's destination.
: The default value is **128** .

**-V** *IP protocol number*
: Specify the IP protocol assocated with this packet (RAWIP only).
: The default value is **255** .

## Tcp Header Options

This section documents the TCP header command-line options.

**-S** *src port*

: The port from which our source address is communicating from. This
: value is random by default.

**-D** *dst port*
: The port on the destination we would like to communicate on. In
: inject mode this value is 0 by default while in trace mode this
: value is random by default. You may also specify a range of
: addresses in the format: **-D 1:1024** .

**-f** Do not fragment this packet.

**-F** *tcp flags*
: There are 6 TCP header flag bits. They can be used in combination
: with one another and are specified using the following
: identifiers:
: - S : SYN (Synchronization sequence number)
: - F : FIN (Sender is finished)
: - A : ACK (Acknowledgement number is valid)
: - P : PSH (Receiver should push this data to the remote host)
: - U : URG (The urgent pointer is valid)
: - R : RST (Reset this connection)
: As an example, to set the SYN and FIN bits use the
: following: -F SF

**-q** *sequence number*
: The sequence number is a 32-bit unsigned (positive) number used
: to identify the byte in a stream of data from the sending TCP
: to the receiving TCP that the first byte of data represents.

**-a** *ack number*
: The acknowledgement (ack) number defines the next sequence
: number that the sender of the ack expects to see. It is
: typically the sequence number + 1 during valid TCP
: communication. It is a 32-bit unsigned (positive) number.

**-W** *window size*
: The window size provides flow control. It is a 16-bit
: number that defines how many bytes the receiver is willing
: to accept. The default value is **1500** .

**-u** *urgent pointer*
: In valid TCP communication, the urgent pointer is
: only useful if the URG flag is set. Used with the
: sequence number, it points to the last byte of urgent
: data.

## Udp Header Options

This section documents the UDP header command-line options. UDP is the default IP protocol for TRACE mode.

**-S** *src port*

: The port from which our source address is communicating from. This
: value is random by default.

**-D** *dst port*
: The port on the destination we would like to communicate on. In
: inject mode this value is 0 by default while in trace mode this
: value is random by default. You may also specify a range of
: addresses in the format: **-D 1:1024** .

## Icmp Header Options

This section documents the ICMP header command-line options.

**-K** *type*

: Specify the ICMP type. See docs/ICMP.txt for details on types.

**-C** *code*
: Specify the ICMP code. See docs/ICMP.txt for details on codes.

**ECHO REQUEST / ECHO REPLY OPTIONS**

**-N** *id number*
: Define the 16-bit ICMP identification number. This value is
: random by default.

**-Q** *sequence number*
: Define the 16-bit ICMP sequence number. This value is random
: by default.

**UNREACHABLE / REDIRECT / TIME EXCEEDED OPTIONS**

**-g** *gateway*
: Define the gateway in which to redirect traffic to. This option
: is only used for ICMP redirects (type 5).

**-j** *address*
: Define the source address of the original packet.

**-J** *src port*
: Define the source port of the original packet.

**-l** *address*
: Define the destination address of the original packet.

**-L** *dst port*
: Define the destination port of the original packet.

**-m** *time to live*
: Define the Time To Live of the original packet. This option
: defaults to **128** .

**-M** *id*
: Define the IP ID of the original packet. This option defaults
: to **random** .

**-O** *type of service*
: Define the Type of Service of the original packet. See the
: **-o** option for the possible values.

**-P** *protocol*
: Define the protocol of the original packet. This option
: defaults to **UDP** .

**MASK REQUEST / MASK REPLY OPTIONS**

**-N** *id number*
: Define the 16-bit ICMP identification number. This value is
: random by default.

**-Q** *sequence number*
: Define the 16-bit ICMP sequence number. This value is random
: by default.

**-G** *address mask*
: Define the address network mask. The default value for this
: option is: **255.255.255.0** .

**TIMESTAMP REQUEST / TIMESTAMP REPLY OPTIONS**

**-N** *id number*
: Define the 16-bit ICMP identification number. This value is
: random by default.

**-Q** *sequence number*
: Define the 16-bit ICMP sequence number. This value is random
: by default.

**-U** *original timestamp*
: Define the 32-bit original timestamp. This value is 0
: by default.

**-k** *recieved timestamp*
: Define the 32-bit recieved timestamp. This value is 0
: by default.

**-z** *transmit timestamp*
: Define the 32-bit transmit timestamp. This value is 0
: by default.

## Arp Header Options

This section documents the ARP header command-line options. In my opinion, these options have the ability to do the most damage with the least effort, especially on large cable and DSL networks. Use with caution.

Packit only supports ARP protocol addresses in IPv4 format

**-A** *operation type*

: Define the ARP / RARP / IRARP operation type. The valid options
: are as follows:
: - 1 : ARP Request
: - 2 : ARP Reply
: - 3 : Reverse ARP Request
: - 4 : Reverse ARP Reply
: - 5 : Inverse ARP Request
: - 6 : Inverse ARP Reply

**-y** *target IP address*
: The IP address of the target host.

**-yR** Use a random target host IP address.

**-Y** *target ethernet address*
: The ethernet (hardware) address of the target host.

**-YR** Usage a random target host ethernet address.

**-x** *sender IP address*
: The IP address of the sender host.

**-xR** Use a random sender host IP address.

**-X** *sender ethernet address*
: The ethernet (hardware) address of the sender host.

**-XR** Usage a random sender host ethernet address.

## Ethernet Header Options

This section documents the Ethernet header command-line options.

**-e** *src ethernet address*

: The ethernet (hardware) address the packet will appear to come
: from.

**-eR** Use a random source ethernet address.
: 
  If you define this, you will most likely need to define the destination ethernet header value as well. When using either -e or  
  -E, you enable link level packet injection and enable link level  
  packet injection and the destination cannot be auto-defined while  
  injecting in this manner.
  
  **-E** *dst ethernet address*  
  The ethernet (hardware) of the next routable interface the packet  
  will cross while making it's way to the destination.
  
  **-ER** Use a random destination ethernet address.
  
  The following two rules should be followed if you actually want the destination to receive to receive the packets you're sending:
  
  **1)** If the destination exists beyond your default route (gateway),  
  the destination ethernet address should be set to the default  
  routes address should be set to the default routes ethernet  
  address. This can typically be found by using the ****[arp](https://linux.die.net/man/8/arp)** (8)** command.
  
  **2)** If the destination exists on your subnet, the destination  
  ethernet address should be set to its ethernet address. This  
  can typically be found by using the **arp** command.

## Packet Capture Examples

To print all TCP communications that doesn't revolve around SSH (port 22).

: **packit** -m cap 'tcp and not port 22'

To print the start and end packets (the SYN and FIN pack- ets) of each TCP conversation that involves a non-local host, don't resolve addresses and display hex/ascii dump of the packet.
: **packit** -m cap -nX 'tcp[tcpflags] & (tcp-syn|tcp-fin) != 0
: and not src and dst net localnet'

To write the first 10 ICMP packets captured to a file.
: **packit** -m cap -c 10 -w /tmp/mylog 'icmp'

## Packet Injection Examples

**IMPORTANT** : The ethernet address 'f:00:d:f:00:d' in these examples is a mock representation of the ethernet address of my default route. In order for these examples to work properly, you would need to change it to your correct default route ethernet address.

Inject 10 ICMP type 8 (echo request) packets from host '3.1.33.7' to host '192.168.0.1' and watch for a response.

: **packit** -t icmp -s 3.1.33.7 -d 192.168.0.1 -c 10 -h

Inject an ICMP type 18 (mask reply) packet with an ICMP id of 211 and an address mask of 255.255.255.0.
: **packit** -t icmp -K 18 -d 127.0.0.1 -N 211 -G 255.255.255.0

Inject 5 TCP packets from random hosts to 'www.microsoft.com' with the SYN flag set, a window size of 666, a random source ethernet address, a destination ethernet address of f:00:d:f:00:d, with a payload of "HI BILL", displaying each packet injected.
: **packit** -sR -d www.microsoft.com -F S -c 5 -W 666
: -eR -E f:00:d:f:00:d -p 'HI BILL' -v

Inject a total of 1000 TCP packets in 20 packet per second bursts from 192.168.0.1 on port 403 to 192.168.0.20 on port 80 with the SYN and RST flags set, a sequence number of 12345678910 and a source ethernet address of 0:0:0:0:0:0.
: **packit** -s 192.168.0.1 -d 192.168.0.20 -S 403 -D 80
: -F SR -q 12345678910 -c 1000 -b 20 -e 0:0:0:0:0:0

Inject a TCP packets from 10.22.41.6 to 172.16.1.3 on ports ranging from 1-1024 with the SYN flag set and display each packet we send.
: **packit** -s 10.22.41.6 -d 172.16.1.3 -D 1-1024 -F S -v

Inject a broadcast ARP reply stating that 4.3.2.1 is at 5:4:3:2:1:0. Also, spoof the source ethernet adddress for a little more authenticity and supply the payload in hex.
: **packit** -t arp -A 2 -x 4.3.2.1 -X 5:4:3:2:1:0 -e 5:4:3:2:1:0
: -p '0x 70 61 63 6B 69 74'

## Trace Route Examples

Appear as a DNS response by using a UDP source port of 53 (DNS)

: **packit** -m trace -t UDP -d 192.168.2.35 -S 53

Appear as HTTP traffic by using TCP port 80
: **packit** -m trace -t TCP -d www.google.com -S 80 -FS

## See Also

**[pcap](https://linux.die.net/man/3/pcap)** (3), **bpf** (4), **libnet** (3), **tcpdump** (1)

## Bugs

Due to limitations in some versions of *BSD, specifying arbitrary ethernet and/or ARP header data may not be supported.

ARP capture data is incomplete.

Like this man page, packit is still very much a work in progress. Please send bug reports, questions or requests to [dbounds@intrusense.com](mailto:dbounds@intrusense.com).

## Author

Darren Bounds <[dbounds@intrusense.com](mailto:dbounds@intrusense.com)>

The latest version can be found at:

: [http://packit.sourceforge.net](http://packit.sourceforge.net/)