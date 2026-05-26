---
title: "euare-userdelkey(1): DeleteAccessKey - Linux man page"
source: "https://linux.die.net/man/1/euare-userdelkey"
---

# euare-userdelkey(1) - Linux man page

## Name

euca2ools - DeleteAccessKey

## Synopsis

**euare-userdelkey** [ *options* ]

## Description

DeleteAccessKey

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User whose key you want to delete.

**-k** USER_KEY_ID, **--user-key-id** = *USER_KEY_ID*
: The Access Key ID for the Access Key ID and Secret

Access Key you want to delete.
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