---
title: nutscan_scan_avahi(3) - Linux man page
source: "https://linux.die.net/man/3/nutscan_scan_avahi"
---

# nutscan_scan_avahi(3) - Linux man page

## Name

nutscan_scan_avahi - Scan network for NUT services via mDNS

## Synopsis

```
#include <nut-scan.h>

nutscan_device_t * nutscan_scan_avahi(long usec_timeout);
```

## Description

The **nutscan_scan_avahi()** function tries to detect the NUT service via mDNS, and its associated devices. It uses the Avahi library to do so.

You MUST call **[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3) before using this function.

This function waits up to *usec_timeout* microseconds before considering an IP address to be unresponsive.

## Return Value

The **nutscan_scan_avahi()** function returns a pointer to a nutscan_device_t structure containing all found devices. It returns NULL if an error occurs, or if no device is found.

## See Also

**[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3), **[nutscan_scan_usb](https://linux.die.net/man/3/nutscan_scan_usb)** (3), **[nutscan_scan_xml_http](https://linux.die.net/man/3/nutscan_scan_xml_http)** (3), **[nutscan_scan_nut](https://linux.die.net/man/3/nutscan_scan_nut)** (3), **[nutscan_scan_snmp](https://linux.die.net/man/3/nutscan_scan_snmp)** (3), **[nutscan_scan_ipmi](https://linux.die.net/man/3/nutscan_scan_ipmi)** (3), **[nutscan_display_ups_conf](https://linux.die.net/man/3/nutscan_display_ups_conf)** (3), **[nutscan_display_parsable](https://linux.die.net/man/3/nutscan_display_parsable)** (3), **[nutscan_new_device](https://linux.die.net/man/3/nutscan_new_device)** (3), **[nutscan_free_device](https://linux.die.net/man/3/nutscan_free_device)** (3), **[nutscan_add_option_to_device](https://linux.die.net/man/3/nutscan_add_option_to_device)** (3), **[nutscan_add_device_to_device](https://linux.die.net/man/3/nutscan_add_device_to_device)** (3), **[nutscan_cidr_to_ip](https://linux.die.net/man/3/nutscan_cidr_to_ip)** (3), [http://avahi.org/](http://avahi.org/)

## Referenced By

**[nutscan](https://linux.die.net/man/3/nutscan)** (3)