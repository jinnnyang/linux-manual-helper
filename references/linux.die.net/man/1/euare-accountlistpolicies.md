---
title: euare-accountlistpolicies(1) - Linux man page
source: "https://linux.die.net/man/1/euare-accountlistpolicies"
---

# euare-accountlistpolicies(1) - Linux man page

## Name

euca2ools - ListAccountPolicies

## Synopsis

**euare-accountlistpolicies** [ *options* ]

## Description

ListAccountPolicies

## Options

**-h** , **--help**
: show this help message and exit

**-a** ACCOUNT_NAME, **--account-name** = *ACCOUNT_NAME*
: The name of the account to list policies for.

**-m** MARKER, **--marker** = *MARKER*
: Use this only when paginating results, and only in a

subsequent request after you've received a response
: where the results are truncated. Set it to the value of the Marker element in the response you just received.

**--max-items** = *MAX_ITEMS*
: Use this only when paginating results to indicate the

maximum number of policy names you want in the
: response. If there are additional policy names beyond the maximum you specify, the IsTruncated response element is true.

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