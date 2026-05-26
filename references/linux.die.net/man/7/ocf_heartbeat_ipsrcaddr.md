---
title: ocf_heartbeat_ipsrcaddr(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_ipsrcaddr"
---

# ocf_heartbeat_ipsrcaddr(7) - Linux man page

## Name

ocf_heartbeat_IPsrcaddr - Manages the preferred source address for outgoing IP packets

## Synopsis

**IPsrcaddr** [start | stop | monitor | meta-data | validate-all]

## Description

Resource script for IPsrcaddr. It manages the preferred source address modification.

## Supported Parameters

**ipaddress**

: The IP address. (required, string, no default)

**cidr_netmask**
: The netmask for the interface in CIDR format. (ie, 24), or in dotted quad notation 255.255.255.0). (optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a IPsrcaddr resource using the **crm** (8) shell:

: 
  ```
  primitive p_IPsrcaddr ocf:heartbeat:IPsrcaddr \
    params \
      ipaddress= string  \
    op monitor depth="0" timeout="20s" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/IPsrcaddr](http://www.linux-ha.org/wiki/IPsrcaddr)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**