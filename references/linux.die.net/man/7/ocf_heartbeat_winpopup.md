---
title: ocf_heartbeat_winpopup(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_winpopup"
---

# ocf_heartbeat_winpopup(7) - Linux man page

## Name

ocf_heartbeat_WinPopup - Sends an SMB notification message to selected hosts

## Synopsis

**WinPopup** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for WinPopup. It sends WinPopups message to a sysadmin's workstation whenever a takeover occurs.

## Supported Parameters

**hostfile**

: The file containing the hosts to send WinPopup messages to. (required, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 30.

**stop**
: Stops the resource. Suggested minimum timeout: 30.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a WinPopup resource using the **crm** (8) shell:

: 
  ```
  primitive p_WinPopup ocf:heartbeat:WinPopup \
    params \
      hostfile= string  \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/WinPopup](http://www.linux-ha.org/wiki/WinPopup)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**