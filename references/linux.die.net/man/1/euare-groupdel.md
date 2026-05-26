---
title: "euare-groupdel(1): DeleteGroup - Linux man page"
source: "https://linux.die.net/man/1/euare-groupdel"
---

# euare-groupdel(1) - Linux man page

## Name

euca2ools - DeleteGroup

## Synopsis

**euare-groupdel** [ *options* ]

## Description

DeleteGroup

## Options

**-h** , **--help**
: show this help message and exit

**-g** GROUP_NAME, **--group-name** = *GROUP_NAME*
: Name of the group to delete.

**--delegate** = *DELEGATE*
: [Eucalyptus extension] Process this command as if the administrator of the specified account had run it. This option is only usable by cloud administrators.

**-r** , **--recursive**
: Removes all Users from the Group, deletes all Policies associated with the Group, then deletes the Group.

**-R** , **--recursive-euca**
: [Eucalyptus extension] Same as **-r** , but all operations are performed by the server instead of the client.

**-p** , **--pretend**
: Returns a list of Users and Policies that would be deleted if the **-r** or **-R** option were actually performed.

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