---
title: ocf_heartbeat_pingd(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_pingd"
---

# ocf_heartbeat_pingd(7) - Linux man page

## Name

ocf_heartbeat_pingd - Monitors connectivity to specific hosts or IP addresses ("ping nodes") (deprecated)

## Synopsis

**pingd** [start | stop | monitor | meta-data | validate-all]

## Description

Deprecation warning: This agent is deprecated and may be removed from a future release. See the ocf:pacemaker:pingd resource agent for a supported alternative. -- This is a pingd Resource Agent. It records (in the CIB) the current number of ping nodes a node can connect to.

## Supported Parameters

**pidfile**

: PID file (optional, string, default /var/run/heartbeat/rsctmp/pingd-default)

**user**
: The user we want to run pingd as (optional, string, default root)

**dampen**
: The time to wait (dampening) further changes occur (optional, integer, default 1s)

**set**
: The name of the instance_attributes set to place the value in. Rarely needs to be specified. (optional, integer, no default)

**name**
: The name of the attributes to set. This is the name to be used in the constraints. (optional, integer, default default)

**section**
: The section place the value in. Rarely needs to be specified. (optional, integer, no default)

**multiplier**
: The number by which to multiply the number of connected ping nodes by (optional, integer, no default)

**host_list**
: The list of ping nodes to count. Defaults to all configured ping nodes. Rarely needs to be specified. (optional, integer, no default)

**ignore_deprecation**
: If set to true, suppresses the deprecation warning for this agent. (optional, boolean, default false)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 20s.

## Example

The following is an example configuration for a pingd resource using the **crm** (8) shell:

: 
  ```
  primitive p_pingd ocf:heartbeat:pingd \
    op monitor depth="0" timeout="20s" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/pingd](http://www.linux-ha.org/wiki/pingd)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**