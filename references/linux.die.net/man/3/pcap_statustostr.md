---
title: pcap_statustostr(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_statustostr"
---

# pcap_statustostr(3) - Linux man page

## Name

pcap_statustostr - convert a PCAP_ERROR_ or PCAP_WARNING_ value to a string

## Synopsis

```
#include <pcap/pcap.h>
const char *pcap_statustostr(int error);
```

## Description

**pcap_statustostr()** converts a **PCAP_ERROR_** or **PCAP_WARNING_** value returned by a libpcap routine to an error string.

## See Also

***pcap** (3PCAP)*