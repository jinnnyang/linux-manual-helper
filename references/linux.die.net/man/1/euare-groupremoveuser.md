---
title: "euare-groupremoveuser(1): RemoveUserFromGroup - Linux man page"
source: "https://linux.die.net/man/1/euare-groupremoveuser"
---

# euare-groupremoveuser(1) - Linux man page

## Name

euca2ools - RemoveUserFromGroup

## Synopsis

**euare-groupremoveuser** [ *options* ]

## Description

RemoveUserFromGroup

## Options

**-h** , **--help**
: show this help message and exit

**-g** GROUP_NAME, **--group-name** = *GROUP_NAME*
: Name of the group to update.

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User to remove.

**--delegate** = *DELEGATE*
: [Eucalyptus extension] Process this command as if the administrator of the specified account had run it. This option is only usable by cloud administrators.

Standard Options:
**-D** , **--debug**
: Turn on all debugging output

**--debugger**
: Enable interactive debugger on error

**-U** URL, **--url** = *URL*
: Override service URL with value provided

**--region** = *REGION*
: Name of the region to connect to

**-I** ACCESS_KEY_ID, **--access-key-id** = *ACCESS_KEY_ID*
: Override access key value

**-S** SECRET_KEY, **--secret-key** = *SECRET_KEY*
: Override secret key value

**--version**
: Display version string