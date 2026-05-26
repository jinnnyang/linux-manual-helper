---
title: ocf_heartbeat_icp(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_icp"
---

# ocf_heartbeat_icp(7) - Linux man page

## Name

ocf_heartbeat_ICP - Manages an ICP Vortex clustered host drive

## Synopsis

**ICP** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for ICP. It Manages an ICP Vortex clustered host drive as an HA resource.

## Supported Parameters

**driveid**

: The ICP cluster drive ID. (required, string, no default)

**device**
: The device name. (required, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20.

**stop**
: Stops the resource. Suggested minimum timeout: 20.

**status**
: Performs a status check. Suggested minimum timeout: 20. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a ICP resource using the **crm** (8) shell:

: 
  ```
  primitive p_ICP ocf:heartbeat:ICP \
    params \
      driveid= string  \
      device= string  \
    op monitor depth="0" timeout="20" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/ICP](http://www.linux-ha.org/wiki/ICP)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**