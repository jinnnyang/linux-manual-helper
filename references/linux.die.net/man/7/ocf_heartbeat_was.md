---
title: ocf_heartbeat_was(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_was"
---

# ocf_heartbeat_was(7) - Linux man page

## Name

ocf_heartbeat_WAS - Manages a WebSphere Application Server instance

## Synopsis

**WAS** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for WAS. It manages a Websphere Application Server (WAS) as an HA resource.

## Supported Parameters

**config**

: The WAS-configuration file. (optional, string, default /usr/WebSphere/AppServer/config/server-cfg.xml)

**port**
: The WAS-(snoop)-port-number. (optional, integer, default 9080)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 300.

**stop**
: Stops the resource. Suggested minimum timeout: 300.

**status**
: Performs a status check. Suggested minimum timeout: 30. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 30. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**methods**
: Suggested minimum timeout: 5.

## Example

The following is an example configuration for a WAS resource using the **crm** (8) shell:

: 
  ```
  primitive p_WAS ocf:heartbeat:WAS \
    op monitor depth="0" timeout="30" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/WAS](http://www.linux-ha.org/wiki/WAS)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**