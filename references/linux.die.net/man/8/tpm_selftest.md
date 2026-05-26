---
title: tpm_selftest(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_selftest"
---

# tpm_selftest(8) - Linux man page

TPM Management - tpm_selftest

## Name

tpm_selftest - request TPM perform selftest and report

## Synopsis

**tpm_selftest** [ **OPTION** ]

## Description

**tpm_selftest** requests that the system's TPM perform a self test (via the TPM_SelfTestFull API) and report the results. The **--results** option reports the outcome of the last self test operation without requesting that another test be executed. If the TPM fails the self test, it enters failure mode where no commands are accepted. The results are reported in a manufacturer specific format. The TPM's self test is always executed automatically at every boot.

**-h** , **--help**
: Display command usage info.

**-v** , **--version**
: Display command version info.

**-l** , **--log** [none|error|info|debug]
: Set logging level.

**-r** , **--results**
: Report results only.

## See Also

**[tpm_version](https://linux.die.net/man/1/tpm_version)** (1), **[tpm_takeownership](https://linux.die.net/man/8/tpm_takeownership)** (8), **[tpm_setownable](https://linux.die.net/man/8/tpm_setownable)** (8), **[tcsd](https://linux.die.net/man/8/tcsd)** (8)

## Reporting Bugs

Report bugs to <[trousers-users@lists.sourceforge.net](mailto:trousers-users@lists.sourceforge.net)>