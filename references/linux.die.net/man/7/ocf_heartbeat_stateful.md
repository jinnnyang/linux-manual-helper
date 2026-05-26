---
title: ocf_heartbeat_stateful(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_stateful"
---

# ocf_heartbeat_stateful(7) - Linux man page

## Name

ocf_heartbeat_Stateful - Example stateful resource agent

## Synopsis

**Stateful** [start | stop | monitor | meta-data | validate-all]

## Description

This is an example resource agent that impliments two states

## Supported Parameters

**state**

: Location to store the resource state in (unique, optional, string, default /var/run/heartbeat/rsctmp/Stateful-{OCF_RESOURCE_INSTANCE}.state)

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

The following is an example configuration for a Stateful resource using the **crm** (8) shell:

: 
  ```
  primitive p_Stateful ocf:heartbeat:Stateful \
    op monitor depth="0" timeout="20" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/Stateful](http://www.linux-ha.org/wiki/Stateful)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**