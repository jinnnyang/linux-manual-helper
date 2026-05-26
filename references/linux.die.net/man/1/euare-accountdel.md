---
title: "euare-accountdel(1): Delete account - Linux man page"
source: "https://linux.die.net/man/1/euare-accountdel"
---

# euare-accountdel(1) - Linux man page

## Name

euca2ools - Delete an account

## Synopsis

**euare-accountdel** [ *options* ]

## Description

Delete an account

## Options

**-h** , **--help**
: show this help message and exit

**-a** ACCOUNT_NAME, **--account-name** = *ACCOUNT_NAME*
: The name of the account to delete.

**-r** , **--recursive**
: True if to delete the account recursively.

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