---
title: ocf_heartbeat_oralsnr(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_oralsnr"
---

# ocf_heartbeat_oralsnr(7) - Linux man page

## Name

ocf_heartbeat_oralsnr - Manages an Oracle TNS listener

## Synopsis

**oralsnr** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for Oracle Listener. It manages an Oracle Listener instance as an HA resource.

## Supported Parameters

**sid**

: The Oracle SID (aka ORACLE_SID). Necessary for the monitor op, i.e. to do tnsping SID. (unique, required, string, no default)

**home**
: The Oracle home directory (aka ORACLE_HOME). If not specified, then the SID should be listed in /etc/oratab. (optional, string, no default)

**user**
: Run the listener as this user. (optional, string, no default)

**listener**
: Listener instance to be started (as defined in listener.ora). Defaults to LISTENER. (unique, optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 120.

**stop**
: Stops the resource. Suggested minimum timeout: 120.

**status**
: Performs a status check. Suggested minimum timeout: 60.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 30. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**methods**
: Suggested minimum timeout: 5.

## Example

The following is an example configuration for a oralsnr resource using the **crm** (8) shell:

: 
  ```
  primitive p_oralsnr ocf:heartbeat:oralsnr \
    params \
      sid= string  \
    op monitor depth="0" timeout="30" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/oralsnr](http://www.linux-ha.org/wiki/oralsnr)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**