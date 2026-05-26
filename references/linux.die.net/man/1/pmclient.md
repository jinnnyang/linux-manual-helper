---
title: "pmclient(1): simple performance metrics client - Linux man page"
source: "https://linux.die.net/man/1/pmclient"
---

# pmclient(1) - Linux man page

## Name

**pmclient** - a simple performance metrics client

## Synopsis

**pmclient** [ **-a** *archive* ] [ **-h** *host* ] [ **-n** *pmnsfile* ] [ **-p** ] [ **-S** *numsec* ] [ **-s** *samples* ] [ **-t** *interval* ] [ **-Z** *timezone* ] [ **-z** ]

## Description

**pmclient** is a simple client that uses the Performance Metrics Application Programming Interface (PMAPI) to report some high-level system performance metrics.

The real value of **pmclient** is as a sample client using the PMAPI, and to this end the source code is shipped on both Irix, where it is included in the *pcp.sw.demo* images of the Performance Co-Pilot (PCP) product (see **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1)), and on Linux, where it is included into the PCP Source RPM.

Normally **pmclient** operates on the distributed Performance Metrics Name Space (PMNS), however if the **-n** option is specified an alternative local PMNS is loaded from the file *pmnsfile* .

Unless directed to another host by the **-h** option, or to an archive by the **-a** option, **pmclient** will contact the Performance Metrics Collector Daemon (PMCD) on the local host to obtain the required information. The **-a** and **-h** options are mutually exclusive.

By default, **pmclient** reports the time of day according to the local timezone on the system where **pmclient** is run. The **-Z** option changes the timezone to *timezone* in the format of the environment variable **TZ** as described in **[environ](https://linux.die.net/man/5/environ)** (5). The **-z** option changes the timezone to the local timezone at the host that is the source of the performance metrics, as identified via either the **-h** or **-a** options.

Other options control the specific information to be reported.

**-p**

The default behavior for replaying an archive, is to replay at full speed. The **-p** option may be used in conjunction with an archive, to request that the prevailing real-time delay be applied between samples (see **-t** ) to effect a pause.
**-S** *numsec*
: The **-S** option may be used in conjunction with an archive to request that display start at the time *numsec* seconds from the start of the archive.

**-s** *samples*
: The argument *samples* defines the number of samples to be retrieved and reported. If samples is 0 or **-s** is not specified, **pmclient** will sample and report continuously (in real time mode) or until the end of the PCP archive (in archive mode).

**-t** *interval*
: The default update *interval* may be set to something other than the default 5 seconds. The *interval* argument follows the syntax described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds).

The output from **pmclient** is directed to standard output, and lists
+

Aggregate CPU utilization, in the range 0 to 1.

+

If the system has more than 1 CPU, the ordinal number of the busiest CPU, in the range 0 to ...

+

If the system has more than 1 CPU, the CPU utilization for the busiest CPU.

+

Real free memory in Mbytes.

+

Aggregate physical disk I/O operations per second (IOPS).

+

Load average over the last 1 minute and over the last 15 minutes.

## Files

**$PCP_VAR_DIR/pmns/** ***

: default PMNS specification files

**$PCP_DEMOS_DIR/pmclient**
: source code and Makefiles when *pcp.sw.demo* is installed

**$PCP_VAR_DIR/config/pmlogger/config.pmclient**
: **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) configuration for creating an archive suitable for replay with **pmclient**

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmchart](https://linux.die.net/man/1/pmchart)** (1), **[pmgenmap](https://linux.die.net/man/1/pmgenmap)** (1), **[pmstat](https://linux.die.net/man/1/pmstat)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

All are generated on standard error, and are intended to be self-explanatory.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXxGRw_1o5N1NMwnBfaycqZTQD8zIbesjd4Izob-Kd0RIPo3ilJW0IzPoWzIyF-O7mYlbm7Ns6IUOfoUn5pO5I0whxNxMXPLI2xMe2uOuuOS1K7Kn-97eP3wAQUTA4RNKK4hXDUMmmxYLQaEGFSnWpeX7GwlO_pyO7JxjtFt57zcLi9FCqFs1lReKxLnFCdg-Ex1R5fILOn-TjEYuuhTyLLohTLBFQfZ8sc9otRleOk4__P1IDL0ZgBxhcfGiWbKQIrQlVrhKDmzSKjXIfsheRlU6zHR09AVUeu9S8lb4JPSke_VymcZwKqyrlWd6q1QaS2SuU9Yseqjtol9qsJv10iTUI_OG5TrKImHXThelN7uFsze4gf9oBKMtr_ul3pE-5jzPb-nTG5eas5caDEq4s9b8YLnAR8aM1zkbNEmDBVO2ph6OQNjIS0oaSvltsnliPByGAuGiW6VcVBM3zvI983bVUFFztFTPwrkPGDgr750q43s2EEbioKFPsM18CcqgDLLGxWdAslpgraKucZq8A53gbywaN2V86ge8-vEI5octGsysUc4hpnhjKRucA3J3PVnIh8nSRl0RYOvmA5B6Vo68s_QalDFuazR8vcVGpkN5eh22_mk5FrkUyqX6jb5k6v1dZpBzJ4SamnYuQJBCkaRIjVuErHd5KGePdaTzterJed7CM0sI2WklhZisUVKGXvx0AcjflCAnSlc_Qs1315UhELcfQD4824pNQA9rTy4I-Rshx4O1pk0tlyuOTspK7kcbXlC_lCRX58ujtHGeQ9MeaMTsMK0zJclJon43GWKprTKtOKV3JwAt7Mr0o1xRZcjBqzDsTbqucG1qPBuBrqKpFfU93B62e69P2LhF5XIRR0pyAl9SC6tVvy8Yk1EmzE4UE60Tl8SOTkQfKcofZCtse3sMI_uPC1okLvzPJO73a9Rgku512l8n37rHlekCrxYM4RDSubHruVH_kHgNenmFXVjbxvq12DeRKazTgRN-VIgr7gufHhqYgJKsp28StPUEhS_euOzwu6EA9ECN5Ia3zbZP3B-lzzb8MAgCwBlxaGmw9Z_YuR0v8AIbtGkncfALCROxA0XnJhh1FmoVEa9Ik_2MoCnAu5yaHpoI-K8y24xTEnC_In8KxPwsImqFdKvs8wfXGeQt1Zy2mugZY8obFiSfA4wnRaaOH77M33DbzYNY3t1WE4ak_46dwz91qDEPF1igRhSGC_uTB76erLaK1SSA4lbaKaTibbm4p62i1Qnmso8HwUapvqdAAoag-2RLWr57urdfp7IE9S1x6OedGC_uOJoFZ8wqj2bVaqMbnmQ-EKz_n-Ao4gqj1wtYc_xdArPmenfwNbbJoZjActMrBInMOxOR3b8inQ6XmHhgj3lby2RcjOAYk0qjzDDfrOwpFkv-HsWFvJF-0UGXs6nbVz5SwJJ53RmDr5U70BTbx0PlsIS6W_DGAOdvYZQfRlkXe0HVhYjXYnpLWqUCCkRS_-KoY5-9kCNxmAqTohM553jtNq_lgNOX6OR7g0w_a3yx9pFDtCIu-UuPY3NqsUY1sOt-jqdz6KqFYwDSzhXoyhhoD3o9c2se2yYf3aOGhn_MFjkULnpSizTfIa1un02myFVYDmUF467iCrOxoJJ-2kWQJ3tucxc_dQcQFqfN9x0s5EKdLFPeeyj3McJ6ynNgEpKPjPXWtrOAzD68TUZda6ci3G63K1UjTKRBx_Ct8c6zFCNie8G3Qqh76jlj6cR2tJvbidF-BVjtdxmyrQ0rUfn3VGXOo4Vl03fBKA8zxThVqTSHGcIXpJeMmxy6oVv_I8srNwPdFnQW7IKYLK7yQHfdMEaZRk7XQ2mACqkPMf0xO4UK5m1SAMRYT2acJqJ0DQ5X_S4Qd68sfAMVS6gZ6pPxqMX1KHUi4VCPaVhMNvBk07nVBFG2DoNbK4AU3ErG23OWRkyB2_doS_zn2nePQfv8XB5NSsFSENwap1gxOdZRbtzHAEjniSQ64-mnAOEUcbWnAQwWUc6Ps-bRfB541F7mlnQdEe-mKZ8sykumiqInq5mUQphJ4glbalkk2MpgtQwym38CvXyx7ZtxuOusSd9WDiKP8O3gomNkU1pbC_7IhE7j7JLhxuTd53RejH_xtz9A7hGFqG9SBjgYcX8IrBbRuX3uvif84Rv9Kn45KIUnSbUA5cuhsLhU97UgJPApgC9WEvv5V0HAaseWo-TUSLdOIf-Q47tbr087wNr3ZmT6YnOeZTlj4mVxcJmd1tcUPUR8lLlTuDWm71Pn0nC6ie5EPj9WJkSmPEqeUDKjpugF2pfsDfdDi3syLmtulJctTdGWPA4prDlhbw8dA7GYM5W798SMdobQJ4ZPKgUGwnujUGCvmqkAEk7oWJ_gXrRcCW3fhcPOhbRSf_7E4ttTPyqgeM8ZFetU-5gL-e3G-SzP3g9SU8ZgXXqLXw3M6mv1lUBVQmBAQwImrBxoQbtD5inGtM252_bvuymivsszZF_A1RhM5QK4ljx4_9k-U&opi=122715837)Learn moreReplayLearn more