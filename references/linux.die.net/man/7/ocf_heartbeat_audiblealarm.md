---
title: ocf_heartbeat_audiblealarm(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_audiblealarm"
---

# ocf_heartbeat_audiblealarm(7) - Linux man page

## Name

ocf_heartbeat_AudibleAlarm - Emits audible beeps at a configurable interval

## Synopsis

**AudibleAlarm** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for AudibleAlarm. It sets an audible alarm running by beeping at a set interval.

## Supported Parameters

**nodelist**

: The node list that should never sound the alarm. (optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 10.

**stop**
: Stops the resource. Suggested minimum timeout: 10.

**restart**
: Suggested minimum timeout: 10.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

## Example

The following is an example configuration for a AudibleAlarm resource using the **crm** (8) shell:

: 
  ```
  primitive p_AudibleAlarm ocf:heartbeat:AudibleAlarm \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/AudibleAlarm](http://www.linux-ha.org/wiki/AudibleAlarm)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**