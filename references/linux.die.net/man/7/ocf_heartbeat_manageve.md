---
title: ocf_heartbeat_manageve(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_manageve"
---

# ocf_heartbeat_manageve(7) - Linux man page

## Name

ocf_heartbeat_ManageVE - Manages an OpenVZ Virtual Environment (VE)

## Synopsis

**ManageVE** [start | stop | status | monitor | migrate_to | migrate_from | meta-data | validate-all]

## Description

This OCF compliant resource agent manages OpenVZ VEs and thus requires a proper OpenVZ installation including a recent vzctl util.

## Supported Parameters

**veid**

: OpenVZ ID of virtual environment (see output of vzlist -a for all assigned IDs) (required, integer, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 75.

**stop**
: Stops the resource. Suggested minimum timeout: 75.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**migrate_to**
: Executes steps necessary for migrating the resource *to* the node. Suggested minimum timeout: 75.

**migrate_from**
: Executes steps necessary for migrating the resource *away from* the node. Suggested minimum timeout: 75.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a ManageVE resource using the **crm** (8) shell:

: 
  ```
  primitive p_ManageVE ocf:heartbeat:ManageVE \
    params \
      veid= integer  \
    meta allow-migrate="true" \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/ManageVE](http://www.linux-ha.org/wiki/ManageVE)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**