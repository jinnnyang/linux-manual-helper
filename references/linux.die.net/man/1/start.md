---
title: "start(1): OTP start script example for Unix - Linux man page"
source: "https://linux.die.net/man/1/start"
---

# start(1) - Linux man page

## Name

start - OTP start script example for Unix

## Description

This describes the *start* script that is an example script on how to startup the Erlang system in embedded mode on Unix.

You can read more about the use in the *Embedded System User's Guide* .

## Exports

start [ data_file ]

> In the example there is one argument
> 
> > data_file:
> > : Optional, specifies what *start_erl.data* file to use.
> 
> There is also an environment variable *RELDIR* that can be set prior to calling this example that set the directory where to find the release files.

## See Also

***[run_erl](https://linux.die.net/man/1/run_erl)** (1)* , ***[start_erl](https://linux.die.net/man/1/start_erl)** (1)*

## Referenced By

**[netcdf_f77](https://linux.die.net/man/3/netcdf_f77)** (3), **[rfc1213-mib](https://linux.die.net/man/7/rfc1213-mib)** (7)