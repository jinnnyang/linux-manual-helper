---
title: pcap_dump_ftell(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_dump_ftell"
---

# pcap_dump_ftell(3) - Linux man page

## Name

pcap_dump_ftell - get the current file offset for a savefile being written

## Synopsis

```
#include <pcap/pcap.h>
long pcap_dump_ftell(pcap_dumper_t *p);
```

## Description

**pcap_dump_ftell()** returns the current file position for the ''savefile'', representing the number of bytes written by **pcap_dump_open()** and **pcap_dump()** . -1 is returned on error.

## See Also

***pcap** (3PCAP)* , ***pcap_dump_open** (3PCAP)* , ***pcap_dump** (3PCAP)*