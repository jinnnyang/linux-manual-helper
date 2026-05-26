---
title: "euare-usermod(1): UpdateUser - Linux man page"
source: "https://linux.die.net/man/1/euare-usermod"
---

# euare-usermod(1) - Linux man page

## Name

euca2ools - UpdateUser

## Synopsis

**euare-usermod** [ *options* ]

## Description

UpdateUser

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User to update. If you're changing the

name of the User, this is the original User name.
**-p** NEW_PATH, **--new-path** = *NEW_PATH*
: New path for the User. Include this parameter only if

you're changing the User's path.
**-n** NEW_USER_NAME, **--new-user-name** = *NEW_USER_NAME*
: New name for the User. Include this parameter only if

you're changing the User's name.
**--enabled** = *ENABLED*
: [Eucalyptus extension] 'true' if to set user to be enabled. Otherwise 'false'.

**--reg-status** = *REG_STATUS*
: [Eucalyptus extension] New registration status for

user. Pick one from REGISTERED, APPROVED or CONFIRMED
: (use any case combination as you want). Only CONFIRMED user is valid to access the system.

**--pwd-expires** = *PWD_EXPIRES*
: [Eucalyptus extension] New password expiration date.

Use ISO8601 format.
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