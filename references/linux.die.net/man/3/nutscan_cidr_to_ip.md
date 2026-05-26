---
title: nutscan_cidr_to_ip(3) - Linux man page
source: "https://linux.die.net/man/3/nutscan_cidr_to_ip"
---

# nutscan_cidr_to_ip(3) - Linux man page

## Name

nutscan_cidr_to_ip - Convert a CIDR IP to a range of IP address.

## Synopsis

```
#include <nut-scan.h>

int nutscan_cidr_to_ip(const char * cidr, char ** start_ip, char ** stop_ip);
```

## Description

The **nutscan_cidr_to_ip()** function converts a range of IP address in the CIDR format given as a string in *cidr* , to two IPs in strings pointed by *start_ip* and *stop_ip* which can be used as input paramters in the scanning functions of the libnutscan API. It is the caller's responsability to free *start_ip* and *stop_ip* strings.

## Return Value

The **nutscan_cidr_to_ip()** function returns 0 if an error occured (invalid *cidr* address) or 1 if successful.

## See Also

**[nutscan_scan_usb](https://linux.die.net/man/3/nutscan_scan_usb)** (3), **[nutscan_scan_xml_http](https://linux.die.net/man/3/nutscan_scan_xml_http)** (3), **[nutscan_scan_nut](https://linux.die.net/man/3/nutscan_scan_nut)** (3), **[nutscan_scan_avahi](https://linux.die.net/man/3/nutscan_scan_avahi)** (3), **[nutscan_scan_ipmi](https://linux.die.net/man/3/nutscan_scan_ipmi)** (3), **[nutscan_scan_snmp](https://linux.die.net/man/3/nutscan_scan_snmp)** (3), **[nutscan_display_parsable](https://linux.die.net/man/3/nutscan_display_parsable)** (3), **[nutscan_display_ups_conf](https://linux.die.net/man/3/nutscan_display_ups_conf)** (3)

## Referenced By

**[nutscan](https://linux.die.net/man/3/nutscan)** (3)