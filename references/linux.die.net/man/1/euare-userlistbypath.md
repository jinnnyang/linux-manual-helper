---
title: "euare-userlistbypath(1): ListUsers - Linux man page"
source: "https://linux.die.net/man/1/euare-userlistbypath"
---

# euare-userlistbypath(1) - Linux man page

## Name

euca2ools - ListUsers

## Synopsis

**euare-userlistbypath** [ *options* ]

## Description

ListUsers

## Options

**-h** , **--help**
: show this help message and exit

**-p** PATH_PREFIX, **--path-prefix** = *PATH_PREFIX*
: The path prefix for filtering the results. For

example: /division_abc/subdivision_xyz/, which would
: get all User names whose path starts with /division_abc/subdivision_xyz/. This parameter is optional. If it is not included, it defaults to a slash (/), listing all User names.

**-m** MARKER, **--marker** = *MARKER*
: Use this parameter only when paginating results, and

only in a subsequent request after you've received a
: response where the results are truncated. Set it to the value of the Marker element in the response you just received.

**--max-items** = *MAX_ITEMS*
: Use this parameter only when paginating results to

indicate the maximum number of User names you want in
: the response. If there are additional User names beyond the maximum you specify, the IsTruncated response element is true.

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