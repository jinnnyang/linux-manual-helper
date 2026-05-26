---
title: ocf_heartbeat_sendarp(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_sendarp"
---

# ocf_heartbeat_sendarp(7) - Linux man page

## Name

ocf_heartbeat_SendArp - Broadcasts unsolicited ARP announcements

## Synopsis

**SendArp** [start | stop | monitor | meta-data | validate-all]

## Description

This RA can be used _instead_ of the IPaddr2 or IPaddr RA to send gratuitous ARP for an IP address on a given interface, without adding the address to that interface. For example, if for some resaon you wanted to send gratuitous ARP for addresses managed by IPaddr2 or IPaddr on an additional interface.

## Supported Parameters

**ip**

: The IP address for sending ARP packet. (required, string, no default)

**nic**
: The NIC for sending ARP packet. (required, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 20s.

## Example

The following is an example configuration for a SendArp resource using the **crm** (8) shell:

: 
  ```
  primitive p_SendArp ocf:heartbeat:SendArp \
    params \
      ip= string  \
      nic= string  \
    op monitor depth="0" timeout="20" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/SendArp](http://www.linux-ha.org/wiki/SendArp)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**