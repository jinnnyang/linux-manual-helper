---
title: sge_qmaster(8) - Linux man page
source: "https://linux.die.net/man/8/sge_qmaster"
---

# sge_qmaster(8) - Linux man page

## Name

sge_qmaster - Sun Grid Engine master control daemon

## Synopsis

**sge_qmaster** [ **-help** ]

## Description

*sge_qmaster* controls the overall Sun Grid Engine behavior in a cluster.

## Options

**-help**

Prints a listing of all options.

## Environmental Variables

**SGE_ROOT**

Specifies the location of the Sun Grid Engine standard configuration files.

**SGE_CELL**

If set, specifies the default Sun Grid Engine cell. To address a Sun Grid Engine cell *sge_qmaster* uses (in the order of precedence):

The name of the cell specified in the environment variable SGE_CELL, if it is set.

The name of the default cell, i.e. **default** .

**SGE_DEBUG_LEVEL**

If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.

**SGE_QMASTER_PORT**

If set, specifies the tcp port on which **sge_qmaster** (8) is expected to listen for communication requests. Most installations will use a services map entry for the service "sge_qmaster" instead to define that port.

**SGE_EXECD_PORT**

If set, specifies the tcp port on which **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8) is expected to listen for communication requests. Most installations will use a services map entry for the service "sge_execd" instead to define that port.

## Restrictions

*sge_qmaster* is usually started from root on the master or shadow master machines of the cluster (refer to the *Sun Grid Engine Installation and Administration Guide* for more information about the configuration of shadow master hosts). If started by a normal user, a master spool directory must be used to which the user has read/write access. In this case only jobs being submitted by that same user are handled correctly by the system.

## Files

```
<sge_root>/<cell>/common/configuration
```

: Sun Grid Engine global configuration

*<sge_root>/<cell>/common/local_conf/<host>*
: Sun Grid Engine host specific configuration

*<sge_root>/<cell>/common/qmaster_args*
: *sge_qmaster* argument file

*<sge_root>/<cell>/spool*
: Default master spool directory

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8), **[sge_shadowd](https://linux.die.net/man/8/sge_shadowd)** (8), *Sun Grid Engine Installation and Administration Guide*

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.

## Referenced By

**[drmaa_attributes](https://linux.die.net/man/3/drmaa_attributes)** (3), **[drmaa_jobcontrol](https://linux.die.net/man/3/drmaa_jobcontrol)** (3), **[drmaa_jobtemplate](https://linux.die.net/man/3/drmaa_jobtemplate)** (3), **[drmaa_misc](https://linux.die.net/man/3/drmaa_misc)** (3), **[drmaa_submit](https://linux.die.net/man/3/drmaa_submit)** (3), **[drmaa_wait](https://linux.die.net/man/3/drmaa_wait)** (3), **[qacct](https://linux.die.net/man/1/qacct)** (1), **[qconf](https://linux.die.net/man/1/qconf)** (1), **[qdel-ge](https://linux.die.net/man/1/qdel-ge)** (1), **[qhold-ge](https://linux.die.net/man/1/qhold-ge)** (1), **[qhost](https://linux.die.net/man/1/qhost)** (1), **[qmod](https://linux.die.net/man/1/qmod)** (1), **[qmon](https://linux.die.net/man/1/qmon)** (1), **[qping](https://linux.die.net/man/1/qping)** (1), **[qquota](https://linux.die.net/man/1/qquota)** (1), **[qrdel](https://linux.die.net/man/1/qrdel)** (1), **[qrls-ge](https://linux.die.net/man/1/qrls-ge)** (1), **[qrstat](https://linux.die.net/man/1/qrstat)** (1), **[qrsub](https://linux.die.net/man/1/qrsub)** (1), **[qselect-ge](https://linux.die.net/man/1/qselect-ge)** (1), **[qstat-ge](https://linux.die.net/man/1/qstat-ge)** (1), **[qtcsh](https://linux.die.net/man/1/qtcsh)** (1), **[sge_bootstrap](https://linux.die.net/man/5/sge_bootstrap)** (5), **[sge_ca](https://linux.die.net/man/8/sge_ca)** (8), **[sge_complex](https://linux.die.net/man/5/sge_complex)** (5), **[sge_host_conf](https://linux.die.net/man/5/sge_host_conf)** (5), **[sge_pe](https://linux.die.net/man/5/sge_pe)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[sge_sched_conf](https://linux.die.net/man/5/sge_sched_conf)** (5), **[sge_st](https://linux.die.net/man/8/sge_st)** (8), **[sge_types](https://linux.die.net/man/1/sge_types)** (1), **[submit](https://linux.die.net/man/1/submit)** (1)