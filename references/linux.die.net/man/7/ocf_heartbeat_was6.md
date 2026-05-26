---
title: ocf_heartbeat_was6(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_was6"
---

# ocf_heartbeat_was6(7) - Linux man page

## Name

ocf_heartbeat_WAS6 - Manages a WebSphere Application Server 6 instance

## Synopsis

**WAS6** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for WAS6. It manages a Websphere Application Server (WAS6) as an HA resource.

## Supported Parameters

**profile**

: The WAS profile name. (optional, string, default default)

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

The following is an example configuration for a WAS6 resource using the **crm** (8) shell:

: 
  ```
  primitive p_WAS6 ocf:heartbeat:WAS6 \
    op monitor depth="0" timeout="30" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/WAS6](http://www.linux-ha.org/wiki/WAS6)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**