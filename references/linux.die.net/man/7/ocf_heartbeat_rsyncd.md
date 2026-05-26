---
title: "ocf_heartbeat_rsyncd(7): Manages rsync daemon - Linux man page"
source: "https://linux.die.net/man/7/ocf_heartbeat_rsyncd"
---

# ocf_heartbeat_rsyncd(7) - Linux man page

## Name

ocf_heartbeat_rsyncd - Manages an rsync daemon

## Synopsis

**rsyncd** [start | stop | monitor | meta-data | validate-all]

## Description

This script manages rsync daemon

## Supported Parameters

**binpath**

: The rsync binary path. For example, "/usr/bin/rsync" (optional, string, default rsync)

**conffile**
: The rsync daemon configuration file name with full path. For example, "/etc/rsyncd.conf" (optional, string, default /etc/rsyncd.conf)

**bwlimit**
: This option allows you to specify a maximum transfer rate in kilobytes per second. This option is most effective when using rsync with large files (several megabytes and up). Due to the nature of rsync transfers, blocks of data are sent, then if rsync determines the transfer was too fast, it will wait before sending the next data block. The result is an average transfer rate equaling the specified limit. A value of zero specifies no limit. (optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 20s.

**stop**
: Stops the resource. Suggested minimum timeout: 20s.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 20s.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.

## Example

The following is an example configuration for a rsyncd resource using the **crm** (8) shell:

: 
  ```
  primitive p_rsyncd ocf:heartbeat:rsyncd \
    op monitor depth="0" timeout="20s" interval="60s"
  ```

## See Also

**[http://www.linux-ha.org/wiki/rsyncd](http://www.linux-ha.org/wiki/rsyncd)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**