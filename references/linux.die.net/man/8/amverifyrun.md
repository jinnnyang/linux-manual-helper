---
title: amverifyrun(8) - Linux man page
source: "https://linux.die.net/man/8/amverifyrun"
---

# amverifyrun(8) - Linux man page

## Name

amverifyrun - check the tapes written by the last Amanda run

## Synopsis

**amverifyrun** *config*

## Description

**Amverifyrun** read the log from the last **Amanda** run to find the slot of the first tape used and the number of tapes used. It call **amverify** with these argument.

## See Also

**[amanda](https://linux.die.net/man/8/amanda)** (8), **[amverify](https://linux.die.net/man/8/amverify)** (8)