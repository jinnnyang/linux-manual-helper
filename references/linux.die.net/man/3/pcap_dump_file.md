---
title: pcap_dump_file(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_dump_file"
---

# pcap_dump_file(3) - Linux man page

## Name

pcap_dump_file - get the standard I/O stream for a savefile being written

## Synopsis

```
#include <pcap/pcap.h>
FILE *pcap_dump_file(pcap_dumper_t *p);
```

## Description

**pcap_dump_file()** returns the standard I/O stream of the ''savefile'' opened by **pcap_dump_open()** .

## See Also

***pcap** (3PCAP)*