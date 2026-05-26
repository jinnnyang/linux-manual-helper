---
title: slapo-auditlog(5) - Linux man page
source: "https://linux.die.net/man/5/slapo-auditlog"
---

# slapo-auditlog(5) - Linux man page

## Name

slapo-auditlog - Audit Logging overlay to slapd

## Synopsis

/etc/openldap/slapd.conf

/etc/openldap/slapd.d

## Description

The Audit Logging overlay can be used to record all changes on a given backend database to a specified log file. Changes are logged as standard LDIF, with an additional comment header giving the timestamp of the change and the identity of the user making the change.

For Add and Modify operations the identity comes from the modifiersName associated with the operation. This is usually the same as the requestor's identity, but may be set by other overlays to reflect other values.

## Configuration

This **slapd.conf** option applies to the Audit Logging overlay. It should appear after the **overlay** directive.

**auditlog <filename>**
: Specify the fully qualified path for the log file.

**olcAuditlogFile <filename>**
: For use with **cn=config**

## Example

The following LDIF could be used to add this overlay to **cn=config** (adjust to suit)

: 
  ```
  dn: olcOverlay=auditlog,olcDatabase={1}hdb,cn=config
  changetype: add
  objectClass: olcOverlayConfig
  objectClass: olcAuditLogConfig
  olcOverlay: auditlog
  olcAuditlogFile: /tmp/auditlog.ldif
  ```

## Files

/etc/openldap/slapd.conf

: default slapd configuration file

/etc/openldap/slapd.d
: default slapd configuration directory

## See Also

**[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), ****[slapd-config](https://linux.die.net/man/5/slapd-config)** (5).**

## Referenced By

**[slapd.overlays](https://linux.die.net/man/5/slapd.overlays)** (5)