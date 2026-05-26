---
title: pcap_set_rfmon(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_set_rfmon"
---

# pcap_set_rfmon(3) - Linux man page

## Name

pcap_set_rfmon - set monitor mode for a not-yet-activated capture handle

## Synopsis

```
#include <pcap/pcap.h>
int pcap_set_rfmon(pcap_t *p, int rfmon);
```

## Description

**pcap_set_rfmon()** sets whether monitor mode should be set on a capture handle when the handle is activated. If *rfmon* is non-zero, monitor mode will be set, otherwise it will not be set.

## Return Value

**pcap_set_rfmon()** returns 0 on success or **PCAP_ERROR_ACTIVATED** if called on a capture handle that has been activated.

## See Also

***pcap** (3PCAP)* , ***pcap_create** (3PCAP)* , ***pcap_activate** (3PCAP)* , ***pcap_can_set_rfmon** (3PCAP)*