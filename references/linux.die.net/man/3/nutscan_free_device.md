---
title: nutscan_free_device(3) - Linux man page
source: "https://linux.die.net/man/3/nutscan_free_device"
---

# nutscan_free_device(3) - Linux man page

## Name

nutscan_free_device - Free a nutscan_device_t structure created by nutscan_new_device.

## Synopsis

```
#include <nut-scan.h>

void nutscan_free_device(nutscan_device_t * device);
```

## Description

The **nutscan_free_device()** function free a nutscan_device_type_t structure. Doing so, it free the whole linked list, not only the given device.

## See Also

**[nutscan_scan_usb](https://linux.die.net/man/3/nutscan_scan_usb)** (3), **[nutscan_scan_xml_http](https://linux.die.net/man/3/nutscan_scan_xml_http)** (3), **[nutscan_scan_nut](https://linux.die.net/man/3/nutscan_scan_nut)** (3), **[nutscan_scan_avahi](https://linux.die.net/man/3/nutscan_scan_avahi)** (3), **[nutscan_scan_ipmi](https://linux.die.net/man/3/nutscan_scan_ipmi)** (3), **[nutscan_scan_snmp](https://linux.die.net/man/3/nutscan_scan_snmp)** (3), **[nutscan_display_ups_conf](https://linux.die.net/man/3/nutscan_display_ups_conf)** (3), **[nutscan_display_parsable](https://linux.die.net/man/3/nutscan_display_parsable)** (3), **[nutscan_new_device](https://linux.die.net/man/3/nutscan_new_device)** (3), **[nutscan_add_option_to_device](https://linux.die.net/man/3/nutscan_add_option_to_device)** (3), **[nutscan_add_device_to_device](https://linux.die.net/man/3/nutscan_add_device_to_device)** (3)

## Referenced By

**[nutscan](https://linux.die.net/man/3/nutscan)** (3), **[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3)