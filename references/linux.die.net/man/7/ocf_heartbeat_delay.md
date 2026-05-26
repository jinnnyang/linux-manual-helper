---
title: ocf_heartbeat_delay(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_delay"
---

# ocf_heartbeat_delay(7) - Linux man page

## Name

ocf_heartbeat_Delay - Waits for a defined timespan

## Synopsis

**Delay** [start | stop | status | monitor | meta-data | validate-all]

## Description

This script is a test resource for introducing delay.

## Supported Parameters

**startdelay**

: How long in seconds to delay on start operation. (optional, integer, default 30)

**stopdelay**
: How long in seconds to delay on stop operation. Defaults to "startdelay" if unspecified. (optional, integer, default 30)

**mondelay**
: How long in seconds to delay on monitor operation. Defaults to "startdelay" if unspecified. (optional, integer, default 30)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 30.

**stop**
: Stops the resource. Suggested minimum timeout: 30.

**status**
: Performs a status check. Suggested minimum timeout: 30. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 30. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

## Example

The following is an example configuration for a Delay resource using the **crm** (8) shell:

: 
  ```
  primitive p_Delay ocf:heartbeat:Delay \
    op monitor depth="0" timeout="30" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/Delay](http://www.linux-ha.org/wiki/Delay)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**