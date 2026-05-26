---
title: "euare-groupmod(1): UpdateGroup - Linux man page"
source: "https://linux.die.net/man/1/euare-groupmod"
---

# euare-groupmod(1) - Linux man page

## Name

euca2ools - UpdateGroup

## Synopsis

**euare-groupmod** [ *options* ]

## Description

UpdateGroup

## Options

**-h** , **--help**
: show this help message and exit

**-g** GROUP_NAME, **--group-name** = *GROUP_NAME*
: Name of the group to update. If you're changing the

name of the group, this is the original name.
**-p** NEW_PATH, **--new-path** = *NEW_PATH*
: New path for the group. Only include this if changing

the group's path.
**-n** NEW_GROUP_NAME, **--new-group-name** = *NEW_GROUP_NAME*
: New name for the group. Only include this if changing

the group's name.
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