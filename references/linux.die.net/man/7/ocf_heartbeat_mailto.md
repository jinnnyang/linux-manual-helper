---
title: ocf_heartbeat_mailto(7) - Linux man page
source: "https://linux.die.net/man/7/ocf_heartbeat_mailto"
---

# ocf_heartbeat_mailto(7) - Linux man page

## Name

ocf_heartbeat_MailTo - Notifies recipients by email in the event of resource takeover

## Synopsis

**MailTo** [start | stop | status | monitor | meta-data | validate-all]

## Description

This is a resource agent for MailTo. It sends email to a sysadmin whenever a takeover occurs.

## Supported Parameters

**email**

: The email address of sysadmin. (required, string, no default)

**subject**
: The subject of the email. (optional, string, no default)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 10.

**stop**
: Stops the resource. Suggested minimum timeout: 10.

**status**
: Performs a status check. Suggested minimum timeout: 10. Suggested interval: 10.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 10. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 5.

## Example

The following is an example configuration for a MailTo resource using the **crm** (8) shell:

: 
  ```
  primitive p_MailTo ocf:heartbeat:MailTo \
    params \
      email= string  \
    op monitor depth="0" timeout="10" interval="10"
  ```

## See Also

**[http://www.linux-ha.org/wiki/MailTo](http://www.linux-ha.org/wiki/MailTo)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**