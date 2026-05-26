---
title: ipcluster(1) - Linux man page
source: "https://linux.die.net/man/1/ipcluster"
---

# ipcluster(1) - Linux man page

## Name

**ipcluster - IPython parallel computing cluster control tool**

## Synopsis

```
ipcluster  {piexec,local,mpirun,pbs,ssh} [ options ]
```

## Description

ipcluster is a control tool for IPython's parallel computing functions.

IPython cluster startup. This starts a controller and engines using various approaches. Use the IPYTHONDIR environment variable to change your IPython directory from the default of .ipython or _ipython. The log and security subdirectories of your IPython directory will be used by this script for log files and security files.

## Positional Arguments

The first positional argument should be one of: {mpiexec, local, mpirun, pbs, ssh}, which are the available cluster types.

For detailed help on each, type "ipcluster TYPE --help". Briefly:

local run a local cluster mpirun run a cluster using mpirun (mpiexec also works) mpiexec run a cluster using mpiexec (mpirun also works) pbs run a pbs cluster ssh run a cluster using ssh, should have ssh-keys setup

## Options

**-h, --help**

: show help message and exit

## Example

ipcluster local -n 4

This command will start 4 IPython engines on the local computer.

## See Also

****[ipython](https://linux.die.net/man/1/ipython)** (1),** **[ipcontroller](https://linux.die.net/man/1/ipcontroller)** (1), ****[ipengine](https://linux.die.net/man/1/ipengine)** (1)**

## Author

**ipcluster** is a tool that ships with IPython, created by the IPython Development Team.

This manual page was written by Stephan Peijnik <[debian@sp.or.at](mailto:debian@sp.or.at)>, for the Debian project (but may be used by others). Modified by Fernando Perez <[Fernando.Perez@berkeley.edu](mailto:Fernando.Perez@berkeley.edu)> for inclusion in IPython.