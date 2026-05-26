---
title: ocf_heartbeat_viparip(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_viparip"
---

# ocf_heartbeat_viparip(7) - Linux man page

## Name

ocf_heartbeat_VIPArip - Manages a virtual IP address through RIP2

## Synopsis

**VIPArip** [start | stop | monitor | meta-data | validate-all]

## Description

Virtual IP Address by RIP2 protocol. This script manages IP alias in different subnet with quagga/ripd. It can add an IP alias, or remove one.

## Supported Parameters

**ip**

: The IPv4 address in different subnet, for example "192.168.1.1". (unique, required, string, no default)

**nic**
: The nic for broadcast the route information. The ripd uses this nic to broadcast the route informaton to others (optional, string, default eth0)

**zebra_binary**
: Absolute path to the zebra binary. (optional, string, default /usr/sbin/zebra)

**ripd_binary**
: Absolute path to the ripd binary. (optional, string, default /usr/sbin/ripd)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 5s.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 20s.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.

## Example

The following is an example configuration for a VIPArip resource using the **crm** (8) shell:

: 
  ```
  primitive p_VIPArip ocf:heartbeat:VIPArip \
    params \
      ip= string  \
    op monitor depth="0" timeout="20s" interval="5s"
  ```

## See Also

**[http://www.linux-ha.org/wiki/VIPArip](http://www.linux-ha.org/wiki/VIPArip)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**