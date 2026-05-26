---
title: "euare-userenablemfadevice(1): EnableMFADevice - Linux man page"
source: "https://linux.die.net/man/1/euare-userenablemfadevice"
---

# euare-userenablemfadevice(1) - Linux man page

## Name

euca2ools - EnableMFADevice

## Synopsis

**euare-userenablemfadevice** [ *options* ]

## Description

EnableMFADevice

## Options

**-h** , **--help**
: show this help message and exit

**-u** USER_NAME, **--user-name** = *USER_NAME*
: Name of the User for whom you want to enable the MFA

device.
**-s** SERIAL_NUMBER, **--serial-number** = *SERIAL_NUMBER*
: The serial number that uniquely identifies the MFA

device.
**-a** AUTHENTICATION_CODE1, **--authentication-code1** = *AUTHENTICATION_CODE1*
: An authentication code emitted by the device.

**--authentication-code2** = *AUTHENTICATION_CODE2*
: A subsequent authentication code emitted by the

device.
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