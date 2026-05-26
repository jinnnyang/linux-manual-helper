---
title: ocf_heartbeat_serveraid(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_serveraid"
---

# ocf_heartbeat_serveraid(7) - Linux man page

## Name

ocf_heartbeat_ServeRAID - Enables and disables shared ServeRAID merge groups

## Synopsis

**ServeRAID** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for ServeRAID. It enables/disables shared ServeRAID merge groups.

## Supported Parameters

**serveraid**

: The adapter number of the ServeRAID adapter. (required, integer, no default)

**mergegroup**
: The logical drive under consideration. (required, integer, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 40.

**stop**
: Stops the resource. Suggested minimum timeout: 40.

**status**
: Performs a status check. Suggested minimum timeout: 20. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**methods**
: Suggested minimum timeout: 5.

## Example

The following is an example configuration for a ServeRAID resource using the **crm** (8) shell:

: 
  ```
  primitive p_ServeRAID ocf:heartbeat:ServeRAID \
    params \
      serveraid= integer  \
      mergegroup= integer  \
    op monitor depth="0" timeout="20" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/ServeRAID](http://www.linux-ha.org/wiki/ServeRAID)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**