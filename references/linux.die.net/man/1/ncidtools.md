---
title: "ncidtools(1): view Caller ID log file - Linux man page"
source: "https://linux.die.net/man/1/ncidtools"
---

# ncidtools(1) - Linux man page

## Name

**cidlog** - view Caller ID log file

**cidalias** - view Caller ID alias definitions

**cidupdate** - update Caller ID aliases in log file

## Synopsis

**cidcall** [-r | -m] [cidlog]

**cidalias** [-r] [aliasfile]

**cidupdate** [-a aliasfile] [-l cidlog] [newcidlog]

## Description

The script, **cidcall** , displays the current CID call file.

The script, **cidalias** , displays the aliases in the ncidd.alias file.

The Script, **cidupdate** , updates the CID log file using the aliases found in the ncidd.alias file.

## Options

**-r**

Display the raw log file or alias definition.

Default: format the log file or alias definition.

**-m**

Display messages sent.

**-a aliasfile**

Set the alias file to *aliasfile*

Default: /etc/ncid/ncidd.alias

**-c cidlog**

Set the CID call file to *cidlog*

Default: /var/log/cidcall.log

**Arguments**

**cidlog**

The CID call file.

Default: /var/log/cidcall.log

**configfile**

The ncidd configuration file.

Default: /etc/ncid/ncidd.conf

**newcidlog**

The updated CID log file.

Default: cidcall.log.new

## See Also

ncidd.conf.5, ncidd.alias.5