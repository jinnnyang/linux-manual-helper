---
title: nutscan_scan_nut(3) - Linux man page
source: "https://linux.die.net/man/3/nutscan_scan_nut"
---

# nutscan_scan_nut(3) - Linux man page

## Name

nutscan_scan_nut - Scan network for available NUT services.

## Synopsis

```
#include <nut-scan.h>

nutscan_device_t * nutscan_scan_nut(const char * startIP, const char * stopIP, const char * port, long usec_timeout);
```

## Description

The **nutscan_scan_nut()** function try to detect available NUT services and their associated devices. It issues a NUT request on every IP ranging from *startIP* to *stopIP* . *startIP* is mandatory, *stopIP* is optional. Those IP may be either IPv4 or IPv6 addresses or host names.

You MUST call **[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3) before using this function.

A specific *port* number may be passed, or NULL to use the default NUT port.

This function waits up to *usec_timeout* microseconds before considering an IP address does not respond to NUT queries.

## Return Value

The **nutscan_scan_nut()** function returns a pointer to a nutscan_device_t structure containing all found devices or NULL if an error occurs or no device is found.

## See Also

**[nutscan_init](https://linux.die.net/man/3/nutscan_init)** (3), **[nutscan_scan_usb](https://linux.die.net/man/3/nutscan_scan_usb)** (3), **[nutscan_scan_xml_http](https://linux.die.net/man/3/nutscan_scan_xml_http)** (3), **[nutscan_scan_snmp](https://linux.die.net/man/3/nutscan_scan_snmp)** (3), **[nutscan_scan_avahi](https://linux.die.net/man/3/nutscan_scan_avahi)** (3), **[nutscan_scan_ipmi](https://linux.die.net/man/3/nutscan_scan_ipmi)** (3), **[nutscan_display_ups_conf](https://linux.die.net/man/3/nutscan_display_ups_conf)** (3), **[nutscan_display_parsable](https://linux.die.net/man/3/nutscan_display_parsable)** (3), **[nutscan_new_device](https://linux.die.net/man/3/nutscan_new_device)** (3), **[nutscan_free_device](https://linux.die.net/man/3/nutscan_free_device)** (3), **[nutscan_add_option_to_device](https://linux.die.net/man/3/nutscan_add_option_to_device)** (3), **[nutscan_add_device_to_device](https://linux.die.net/man/3/nutscan_add_device_to_device)** (3), **[nutscan_cidr_to_ip](https://linux.die.net/man/3/nutscan_cidr_to_ip)** (3)

## Referenced By

**[nutscan](https://linux.die.net/man/3/nutscan)** (3)