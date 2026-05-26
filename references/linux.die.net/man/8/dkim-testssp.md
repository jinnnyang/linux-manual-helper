---
title: dkim-testssp(8) - Linux man page
source: "https://linux.die.net/man/8/dkim-testssp"
---

# dkim-testssp(8) - Linux man page

## Name

**dkim-testssp** - DKIM filter ADSP evaluation tool

## Synopsis

**dkim-testssp** domain [...]

## Description

**dkim-testssp** retrieves the author domain signing practises (ADSP) record for one or more domains from DNS and prints the result in a human-readable format.

## Notes

The original name for ADSP was "sender signing practises" (SSP), hence the disparity in names. This program will be appropriately renamed in the near future.

## Version

This man page covers the version of *dkim-testssp* that shipped with version 2.8.0 of *dkim-filter.*

## Copyright

Copyright © 2007, 2008, Sendmail, Inc. and its suppliers. All rights reserved.

## See Also

***[dkim-filter](https://linux.die.net/man/8/dkim-filter)** (8)*

RFC4871 - DomainKeys Identified Mail