---
title: ocf_heartbeat_evmsscc(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_evmsscc"
---

# ocf_heartbeat_evmsscc(7) - Linux man page

## Name

ocf_heartbeat_EvmsSCC - Manages EVMS Shared Cluster Containers (SCCs) (deprecated)

## Synopsis

**EvmsSCC** [start | stop | status | monitor | meta-data]

## Description

Deprecation warning: EVMS is no longer actively maintained and should not be used. This agent is deprecated and may be removed from a future release. -- Resource script for EVMS shared cluster container. It runs evms_activate on one node in the cluster.

## Supported Parameters

**ignore_deprecation**

: If set to true, suppresses the deprecation warning for this agent. (optional, boolean, default false)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 60.

**stop**
: Stops the resource. Suggested minimum timeout: 60.

**notify**
: Suggested minimum timeout: 60.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a EvmsSCC resource using the **crm** (8) shell:

: 
  ```
  primitive p_EvmsSCC ocf:heartbeat:EvmsSCC \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/EvmsSCC](http://www.linux-ha.org/wiki/EvmsSCC)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**