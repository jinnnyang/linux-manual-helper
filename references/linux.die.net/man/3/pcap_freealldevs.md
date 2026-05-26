---
title: pcap_freealldevs(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_freealldevs"
---

# pcap_freealldevs(3) - Linux man page

## Name

pcap_freealldevs - free a list of capture devices

## Synopsis

```
#include <pcap/pcap.h>
void pcap_freealldevs(pcap_if_t *alldevs);
```

## Description

**pcap_freealldevs()** is used to free a list allocated by **pcap_findalldevs()** .

## See Also

***pcap** (3PCAP)* , ***pcap_findalldevs** (3PCAP)*