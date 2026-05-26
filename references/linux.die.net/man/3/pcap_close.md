---
title: "pcap_close(3): close capture device/savefile - Linux man page"
source: "https://linux.die.net/man/3/pcap_close"
---

# pcap_close(3) - Linux man page

## Name

pcap_close - close a capture device or savefile

## Synopsis

```
#include <pcap/pcap.h>
void pcap_close(pcap_t *p);
```

## Description

**pcap_close()** closes the files associated with *p* and deallocates resources.

## See Also

***pcap** (3PCAP)*