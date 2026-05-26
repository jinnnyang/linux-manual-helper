---
title: "ocf_heartbeat_xinetd(7): Manages Xinetd service - Linux man page"
source: "https://linux.die.net/man/7/ocf_heartbeat_xinetd"
---

# ocf_heartbeat_xinetd(7) - Linux man page

## Name

ocf_heartbeat_Xinetd - Manages an Xinetd service

## Synopsis

**Xinetd** [start | stop | status | monitor | meta-data | validate-all]

## Description

Resource script for Xinetd. It starts/stops services managed by xinetd.

Note that the xinetd daemon itself must be running: we are not going to start it or stop it ourselves.

Important: in case the services managed by the cluster are the only ones enabled, you should specify the -stayalive option for xinetd or it will exit on Heartbeat stop. Alternatively, you may enable some internal service such as echo.

## Supported Parameters

**service**

: The service name managed by xinetd. (required, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**restart**
: Suggested minimum timeout: 20s.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

## Example

The following is an example configuration for a Xinetd resource using the **crm** (8) shell:

: 
  ```
  primitive p_Xinetd ocf:heartbeat:Xinetd \
    params \
      service= string  \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/Xinetd](http://www.linux-ha.org/wiki/Xinetd)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**