---
title: "euare-userdel(1): DeleteUser - Linux man page"
source: "https://linux.die.net/man/1/euare-userdel"
---

# euare-userdel(1) - Linux man page

## Name

euca2ools - DeleteUser

## Synopsis

**euare-userdel** [ *options* ]

## Description

DeleteUser

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User to delete.

**--delegate** = *DELEGATE*
: [Eucalyptus extension] Process this command as if the administrator of the specified account had run it. This option is only usable by cloud administrators.

**-r** , **--recursive**
: Deletes the user from associated groups; deletes the user's credentials, policies, and login profiles; and finally deletes the user.

**-R** , **--recursive-euca**
: [Eucalyptus extension] Same as **-r** , but all operations are performed by the server instead of the client.

**-p** , **--pretend**
: List what would be deleted without actually recursively deleting the user. Use only with **-r** .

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