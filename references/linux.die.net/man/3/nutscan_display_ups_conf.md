---
title: nutscan_display_ups_conf(3) - Linux man page
source: "https://linux.die.net/man/3/nutscan_display_ups_conf"
---

# nutscan_display_ups_conf(3) - Linux man page

## Name

nutscan_display_ups_conf - Display the specified 'nutscan_device_t' structure on stdout.

## Synopsis

```
#include <nut-scan.h>

void nutscan_display_ups_conf(nutscan_device_t * device);
```

## Description

The **nutscan_display_ups_conf()** function displays all NUT devices in *device* to stdout. It displays them in a way that it can be directly copied into the ups.conf file.

## See Also

**[nutscan_scan_usb](https://linux.die.net/man/3/nutscan_scan_usb)** (3), **[nutscan_scan_xml_http](https://linux.die.net/man/3/nutscan_scan_xml_http)** (3), **[nutscan_scan_nut](https://linux.die.net/man/3/nutscan_scan_nut)** (3), **[nutscan_scan_avahi](https://linux.die.net/man/3/nutscan_scan_avahi)** (3), **[nutscan_scan_ipmi](https://linux.die.net/man/3/nutscan_scan_ipmi)** (3), **[nutscan_scan_snmp](https://linux.die.net/man/3/nutscan_scan_snmp)** (3), **[nutscan_display_parsable](https://linux.die.net/man/3/nutscan_display_parsable)** (3), **[nutscan_new_device](https://linux.die.net/man/3/nutscan_new_device)** (3), **[nutscan_free_device](https://linux.die.net/man/3/nutscan_free_device)** (3), **[nutscan_add_option_to_device](https://linux.die.net/man/3/nutscan_add_option_to_device)** (3), **[nutscan_add_device_to_device](https://linux.die.net/man/3/nutscan_add_device_to_device)** (3), **[nutscan_cidr_to_ip](https://linux.die.net/man/3/nutscan_cidr_to_ip)** (3)

## Referenced By

**[nutscan](https://linux.die.net/man/3/nutscan)** (3), **[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3)