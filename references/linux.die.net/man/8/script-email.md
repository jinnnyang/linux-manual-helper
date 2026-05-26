---
title: "script-email(8): send email notifications - Linux man page"
source: "https://linux.die.net/man/8/script-email"
---

# script-email(8) - Linux man page

## Name

script-email - Amanda script to send email notifications

## Description

script-email is an *Amanda* script implementing the Script API. It should not be run by users directly. It sends a notification email to the addresses specified in the MAILTO property.

## Properties

This section lists the properties that control script-email's functionality. See **[amanda-scripts](https://linux.die.net/man/7/amanda-scripts)** (7) for information on the Script API, script configuration.

MAILTO

: 
  List of email addresses that will receive an email on command execution. It is a multi-valued property:
  
  ```
  property "MAILTO" "amanda@domain.com" "sysadmin@domain.com" "amandauser@domain.com"
  ```

## Example

In this example, script-email is scheduled to be run before the DLE, on the server. The unqualified email address *amanda* will be passed to the email system unchanged. The script is then attached to a dumptype, which can then be specified for any DLEs which require notification.

```
define script-tool pre-email {
   comment "email me before this DLE is backed up"
   plugin  "script-email"
   execute-on pre-dle-backup
   execute-where server
   property "mailto" "amanda"
 }

define dumptype user-tar-email {
   user-tar
   script "pre-email"
 }
```

## See Also

**[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5), **[amanda-client.conf](https://linux.die.net/man/5/amanda-client.conf)** (5), **[amanda-scripts](https://linux.die.net/man/7/amanda-scripts)** (7)

## Authors

**Jean-Louis Martineau** <[martineau@zmanda.com](mailto:martineau@zmanda.com)>

: Zmanda, Inc. ([http://www.zmanda.com](http://www.zmanda.com/))

**Dustin J. Mitchell** <[dustin@zmanda.com](mailto:dustin@zmanda.com)>
: Zmanda, Inc. ([http://www.zmanda.com](http://www.zmanda.com/))

## Referenced By

**[amanda](https://linux.die.net/man/8/amanda)** (8)