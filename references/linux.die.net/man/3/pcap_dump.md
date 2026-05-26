---
title: "pcap_dump(3): packet to capture file - Linux man page"
source: "https://linux.die.net/man/3/pcap_dump"
---

# pcap_dump(3) - Linux man page

## Name

pcap_dump - write a packet to a capture file

## Synopsis

```
#include <pcap/pcap.h>

void pcap_dump(u_char *user, struct pcap_pkthdr *h,
        u_char *sp);
```

## Description

**pcap_dump()** outputs a packet to the ''savefile'' opened with **pcap_dump_open()** . Note that its calling arguments are suitable for use with **pcap_dispatch()** or **pcap_loop()** . If called directly, the *user* parameter is of type **pcap_dumper_t** as returned by **pcap_dump_open()** .

## See Also

**pcap** (3PCAP), **pcap_dump_open** (3PCAP), **pcap_dispatch** (3PCAP), **pcap_loop** (3PCAP)