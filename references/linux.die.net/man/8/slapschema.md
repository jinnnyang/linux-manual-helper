---
title: slapschema(8) - Linux man pagetemutemu
source: "https://linux.die.net/man/8/slapschema"
---

# slapschema(8) - Linux man page

## Name

slapschema - SLAPD in-database schema checking utility

## Synopsis

**/usr/sbin/slapschema** [ **-a** *filter* ] [ **-b** *suffix* ] [ **-c** ] [ **-d** *debug-level* ] [ **-f** *slapd.conf* ] [ **-F** *confdir* ] [ **-g** ] [ **-H** *URI* ] [ **-l** *error-file* ] [ **-n** *dbnum* ] [ **-o** *option* [ **=** *value]]* [ **-s** *subtree-dn* ] [ **-v** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIz2cFrYU6Np50k8_IeJtVY&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**Slapschema** is used to check schema compliance of the contents of a **[slapd](https://linux.die.net/man/8/slapd)** (8) database. It opens the given database determined by the database number or suffix and checks the compliance of its contents with the corresponding schema. Errors are written to standard output or the specified file. Databases configured as **subordinate** of this one are also output, unless **-g** is specified.

Administrators may need to modify existing schema items, including adding new required attributes to objectClasses, removing existing required or allowed attributes from objectClasses, entirely removing objectClasses, or any other change that may result in making perfectly valid entries no longer compliant with the modified schema. The execution of the **slapschema tool after modifying the schema can point out** inconsistencies that would otherwise surface only when inconsistent entries need to be modified.

The entry records are checked in database order, not superior first order. The entry records will be checked considering all (user and operational) attributes stored in the database. Dynamically generated attributes (such as subschemaSubentry) will not be considered.

## Options

**-a** *filter*

: 
  Only check entries matching the asserted filter. For example
  
  slapschema -a \ "(!(entryDN:dnSubtreeMatch:=ou=People,dc=example,dc=com))"
  
  will check all but the "ou=People,dc=example,dc=com" subtree of the "dc=example,dc=com" database. Deprecated; use **-H** *ldap:///???(filter)* instead.

**-b** *suffix*
: Use the specified *suffix* to determine which database to check. The **-b** cannot be used in conjunction with the **-n** option.

**-c**

Enable continue (ignore errors) mode.
**-d** *debug-level*
: Enable debugging messages as defined by the specified *debug-level* ; see **[slapd](https://linux.die.net/man/8/slapd)** (8) for details.

**-f** *slapd.conf*
: Specify an alternative **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5) file.

**-F** *confdir*
: specify a config directory. If both **-f** and **-F** are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.

**-g**

disable subordinate gluing. Only the specified database will be processed, and not its glued subordinates (if any).
**-H URI**
: use dn, scope and filter from URI to only handle matching entries.

**-l** *error-file*
: Write errors to specified file instead of standard output.

**-n** *dbnum*
: 
  Check the *dbnum* -th database listed in the configuration file. The config database **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), is always the first database, so use **-n 0**
  
  The **-n** cannot be used in conjunction with the **-b** option.

**-o** *option* [ **=** *value* ]
: Specify an *option* with a(n optional) *value* . Possible generic options/values are:

```
syslog=<subsystems>  (see '-s' in  slapd (8))
syslog-level=<level> (see '-S' in  slapd (8))
syslog-user=<user>   (see '-l' in  slapd (8))
```
**-s** *subtree-dn*
: Only check entries in the subtree specified by this DN. Implies **-b** *subtree-dn* if no **-b** nor **-n** option is given. Deprecated; use **-H** *ldap:///subtree-dn* instead.

**-v**

Enable verbose mode.

## Limitations

For some backend types, your **[slapd](https://linux.die.net/man/8/slapd)** (8) should not be running (at least, not in read-write mode) when you do this to ensure consistency of the database. It is always safe to run **slapschema** with the **[slapd-bdb](https://linux.die.net/man/5/slapd-bdb)** (5), **[slapd-hdb](https://linux.die.net/man/5/slapd-hdb)** (5), and **[slapd-null](https://linux.die.net/man/5/slapd-null)** (5) backends.

## Examples

To check the schema compliance of your SLAPD database after modifications to the schema, and put any error in a file called **errors.ldif** , give the command:

```
/usr/sbin/slapcat -l errors.ldif
```

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldif](https://linux.die.net/man/5/ldif)** (5), **[slapd](https://linux.die.net/man/8/slapd)** (8)

"OpenLDAP Administrator's Guide" ([http://www.OpenLDAP.org/doc/admin/](http://www.openldap.org/doc/admin/))

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIz2cFrYU6Np50k8_IeJtVY&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQw0tnTQJbvhQra0uSJG44FBPaYlCThgqUeeiPJfbVpo1A90Bn2Zp8iM19LZuWCGM2JQcLD5cXHGca54f54KIU-hV0cSw)