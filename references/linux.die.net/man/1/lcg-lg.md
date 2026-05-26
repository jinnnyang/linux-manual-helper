---
title: "lcg-lg(1): GUID for given LFN/SURL - Linux man page"
source: "https://linux.die.net/man/1/lcg-lg"
---

# lcg-lg(1) - Linux man page

## Name

lcg-lg - get the GUID for a given LFN or SURL

## Synopsis

**lcg-lg** [ **--config** *config_file* ] [ **-h,--help** ] [ **-b,--nobdii** ] [ **-v,--verbose** ] [ **--connect-timeout "timeout"** ] [ **--sendreceive-timeout "timeout"** ] [ **--bdii-timeout "timeout"** ] [ **--vo** *virtual_organization* ] [ **-v,--version** ] *lfn_or_surl*

## Description

**lcg-lg** gets the GUID for a given LFN or SURL. The program prints the actual GUID on stdout. If you specify a given command line option multiple times, the command takes into account only the very last one so that in a script, you can override a particular option in a pre-set option set (like gcc does).

*lfn_or_surl*
: specifies the Logical File Name or the Site URL. An SURL scheme can be **sfn:** for a classical SE or **srm:** .

**--connect-timeout**
: Sets the connect timeout, used when connecting to a remote host. The connection will be aborted if the remote host doesn't reply after *value* seconds. Default: 60 seconds.

**--sendreceive-timeout**
: Sets the send/receive data timeout, used when transferring data to/from a remote host. The connection will be aborted if no data is transfered after *value* seconds. Default: 0 (blocking).

**--bdii-timeout**
: Sets the BDII timeout, used when searching information into BDII. The connection will be aborted if the search is longer than *value* seconds. Default: 60 seconds.

*vo*
: specifies the Virtual Organization the user belongs to. If it is not specified, the environment variable LCG_GFAL_VO will be used.

*conf_file*
: This argument is currently ignored.

**-b,--nobdii**
: If this flag is present, it means that you don't want to make BDII calls to get SE type. So, you must provide the type of the SE for srm: arguments, and full endpoint in SURLs. For SE type, *defaulttype* can be used (it will be used for both source and destination).

**-v,--verbose**
: Verbose mode. You can specify it twice for extra verbose mode.

## Note

The environment variable LCG_GFAL_INFOSYS must point to the BDII, unless *--nobdii* option is used. To use the RLS as catalog instead of the LFC, the environment variable LCG_CATALOG_TYPE must explicitely be set to "edg". By default, it is set to "lfc".

## Example

```
lcg-lg --vo dteam lfn:/grid/dteam/tests/testjpb_rf10
    guid:b0f64a56-0f1e-4ed2-993e-631de0bd06bb
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

***[lcg-aa](https://linux.die.net/man/1/lcg-aa)** (1)* , ***[lcg-cp](https://linux.die.net/man/1/lcg-cp)** (1)* , ***[lcg-cr](https://linux.die.net/man/1/lcg-cr)** (1)* , ***[lcg-del](https://linux.die.net/man/1/lcg-del)** (1)* , ***[lcg-getturls](https://linux.die.net/man/1/lcg-getturls)** (1)* , ***[lcg-gt](https://linux.die.net/man/1/lcg-gt)** (1)* , ***[lcg-la](https://linux.die.net/man/1/lcg-la)** (1)* , ***lcg-lg** (1)* , ***[lcg-lr](https://linux.die.net/man/1/lcg-lr)** (1)* , ***[lcg-ls](https://linux.die.net/man/1/lcg-ls)** (1)* , ***[lcg-ra](https://linux.die.net/man/1/lcg-ra)** (1)* , ***[lcg-rep](https://linux.die.net/man/1/lcg-rep)** (1)* , ***[lcg-rf](https://linux.die.net/man/1/lcg-rf)** (1)* , ***[lcg-sd](https://linux.die.net/man/1/lcg-sd)** (1)* , ***[lcg-stmd](https://linux.die.net/man/1/lcg-stmd)** (1)* , ***[lcg-uf](https://linux.die.net/man/1/lcg-uf)** (1)*

## Referenced By

**[lcg-bringonline](https://linux.die.net/man/1/lcg-bringonline)** (1), **[lcg-get-checksum](https://linux.die.net/man/1/lcg-get-checksum)** (1)