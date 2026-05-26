---
title: pkcsconf(1) - Linux man page
source: "https://linux.die.net/man/1/pkcsconf"
---

# pkcsconf(1) - Linux man page

## Name

pkcsconf

## Synopsis

**pkcsconf** [ **-itsmMIupPh** ] [ **-c** *slotnumber* **-U** *userPIN* **-S** *SOPin* **-n** *newpin* ]

## Description

The **pkcsconf** utility displays and configures the state of the pkcsslotd daemon and the tokens managed by the daemon.

## Command Summary

**-i**

display PKCS11 info

**-t**

display token info

**-s**

display slot info

**-m**

display mechanism list

**-I**

initialize token

**-u**

initialize user PIN

**-p**

set the user PIN

**-P**

set the SO PIN

**-c** *SLOT*

specify the token slot for the operation
**-U** *USERPIN*
: the current user pin (for use when changing the user pin; -u and -p options); if not specified, user will be prompted

**-S** *SOPIN*

the current Security Officer (SO) pin (for use when changing the SO pin; -P option); if not specified, user will be prompted

**-n** *NEWPIN*

the new pin (for use when changing either the user pin or the SO pin; -u, -p and -P options); if not specified, user will be prompted

**-h**

show usage information

## See Also

**[opencryptoki](https://linux.die.net/man/7/opencryptoki)** (7),

**[pkcsslotd](https://linux.die.net/man/8/pkcsslotd)** (8).