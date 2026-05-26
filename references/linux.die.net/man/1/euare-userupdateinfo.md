---
title: "euare-userupdateinfo(1): UpdateUserInfo - Linux man page"
source: "https://linux.die.net/man/1/euare-userupdateinfo"
---

# euare-userupdateinfo(1) - Linux man page

## Name

euca2ools - UpdateUserInfo

## Synopsis

**euare-userupdateinfo** [ *options* ]

## Description

UpdateUserInfo

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User.

**-k** INFO_KEY, **--info-key** = *INFO_KEY*
: Specify the name of the user information to set.

**-i** INFO_VALUE, **--info-value** = *INFO_VALUE*
: Specify the value of the user information to set,

without setting this will effectively remove the
: specified information.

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