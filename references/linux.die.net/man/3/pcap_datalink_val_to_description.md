---
title: pcap_datalink_val_to_description(3) - Linux man page
source: "https://linux.die.net/man/3/pcap_datalink_val_to_description"
---

# pcap_datalink_val_to_description(3) - Linux man page

## Name

pcap_datalink_val_to_name, pcap_datalink_val_to_description - get a name or description for a link-layer header type value

## Synopsis

```
#include <pcap.h>
const char *pcap_datalink_val_to_name(int dlt);
const char *pcap_datalink_val_to_description(int dlt);
```

## Description

**pcap_datalink_val_to_name()** translates a data link type value to the corresponding data link type name. NULL is returned on failure.

**pcap_datalink_val_to_description()** translates a data link type value to a short description of that data link type. NULL is returned on failure.