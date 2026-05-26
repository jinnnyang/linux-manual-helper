---
title: ocf_heartbeat_evmsd(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_evmsd"
---

# ocf_heartbeat_evmsd(7) - Linux man page

## Name

ocf_heartbeat_Evmsd - Controls clustered EVMS volume management (deprecated)

## Synopsis

**Evmsd** [start | stop | monitor | meta-data]

## Description

Deprecation warning: EVMS is no longer actively maintained and should not be used. This agent is deprecated and may be removed from a future release. -- This is a Evmsd Resource Agent.

## Supported Parameters

**ignore_deprecation**

: If set to true, suppresses the deprecation warning for this agent. (optional, boolean, default false)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20.

**stop**
: Stops the resource. Suggested minimum timeout: 20.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a Evmsd resource using the **crm** (8) shell:

: 
  ```
  primitive p_Evmsd ocf:heartbeat:Evmsd \
    op monitor timeout="20" interval="10" depth="0"
  ```

## See Also

**[http://www.linux-ha.org/wiki/Evmsd](http://www.linux-ha.org/wiki/Evmsd)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**