---
title: "ocf_heartbeat_ipv6addr(7): Manages IPv6 aliases - Linux man page"
source: "https://linux.die.net/man/7/ocf_heartbeat_ipv6addr"
---

# ocf_heartbeat_ipv6addr(7) - Linux man page

## Name

ocf_heartbeat_IPv6addr - Manages IPv6 aliases

## Synopsis

**IPv6addr** [start | stop | status | monitor | meta-data | validate-all]

## Description

This script manages IPv6 alias IPv6 addresses,It can add an IP6 alias, or remove one.

## Supported Parameters

**ipv6addr**

: The IPv6 address this RA will manage (required, string, no default)

**cidr_netmask**
: The netmask for the interface in CIDR format. (ie, 24). The value of this parameter overwrites the value of _prefix_ of ipv6addr parameter. (optional, string, no default)

**nic**
: The base network interface on which the IPv6 address will be brought online. (optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 15.

**stop**
: Stops the resource. Suggested minimum timeout: 15.

**status**
: Performs a status check. Suggested minimum timeout: 15. Suggested interval: 15.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 15. Suggested interval: 15.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a IPv6addr resource using the **crm** (8) shell:

: 
  ```
  primitive p_IPv6addr ocf:heartbeat:IPv6addr \
    params \
      ipv6addr= string  \
    op monitor timeout="15" interval="15"
  ```

## See Also

**[http://www.linux-ha.org/wiki/IPv6addr](http://www.linux-ha.org/wiki/IPv6addr)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**