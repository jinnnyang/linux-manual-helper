---
title: sge_intro(1) - Linux man page
source: "https://linux.die.net/man/1/sge_intro"
---

# sge_intro(1) - Linux man page

## Name

Sun Grid Engine - a facility for executing UNIX jobs on remote machines

## Description

Sun Grid Engine is a facility for executing UNIX batch jobs (shell scripts) on a pool of cooperating workstations. Jobs are queued and executed remotely on workstations at times when those workstations would otherwise be idle or only lightly loaded. The work load is distributed among the workstations in the cluster corresponding to the load situation of each machine and the resource requirements of the jobs.

User level checkpointing programs are supported and a transparent checkpointing mechanism is provided (see **[sge_ckpt](https://linux.die.net/man/1/sge_ckpt)** (1)). Checkpointing jobs migrate from workstation to workstation without user intervention on load demand. In addition to batch jobs, interactive jobs and parallel jobs can also be submitted to Sun Grid Engine.

## User Interface

The Sun Grid Engine user interface consists of several programs which are described separately.

**[qacct](https://linux.die.net/man/1/qacct)** (1)
: *qacct* extracts arbitrary accounting information from the cluster logfile.

**[qalter](https://linux.die.net/man/1/qalter)** (1)
: *qalter* changes the characteristics of already submitted jobs.

**[qconf](https://linux.die.net/man/1/qconf)** (1)
: *qconf* provides the user interface for configuring, modifying, deleting and querying queues and the cluster configuration.

**[qdel](https://linux.die.net/man/1/qdel)** (1)
: *qdel* provides the means for a user/operator/manager to cancel jobs.

**[qhold](https://linux.die.net/man/1/qhold)** (1)
: *qhold* holds back submitted jobs from execution.

**[qhost](https://linux.die.net/man/1/qhost)** (1)
: *qhost* displays status information about Sun Grid Engine execution hosts.

**qlogin** (1)
: *qlogin* initiates a telnet or similar login session with automatic selection of a low loaded and suitable host.

**qmake** (1)
: *qmake* is a replacement for the standard Unix *make* facility. It extends make by its ability to distribute independent make steps across a cluster of suitable machines.

**[qmod](https://linux.die.net/man/1/qmod)** (1)
: *qmod* allows the **owner** (s) of a queue to suspend and enable all queues associated with his machine (all currently active processes in this queue are also signaled) or to suspend and enable jobs executing in the owned queues.

**[qmon](https://linux.die.net/man/1/qmon)** (1)
: *qmon* provides a Motif command interface to all Sun Grid Engine functions. The status of all or a private selection of the configured queues is displayed on-line by changing colors at corresponding queue icons.

**[qquota](https://linux.die.net/man/1/qquota)** (1)
: *qquota* provides a status listing of all currently used resource quotas (see **sge_resource_quota** (1).)

**qresub** (1)
: *qresub* creates new jobs by copying currently running or pending jobs.

**[qrls](https://linux.die.net/man/1/qrls)** (1)
: *qrls* releases holds from jobs previously assigned to them e.g. via **[qhold](https://linux.die.net/man/1/qhold)** (1) (see above).

**[qrdel](https://linux.die.net/man/1/qrdel)** (1)
: *qrdel* provides the means to cancel advance reservations.

**qrsh** (1)
: *qrsh* can be used for various purposes such as providing remote execution of interactive applications via Sun Grid Engine comparable to the standard Unix facility rsh, to allow for the submission of batch jobs which, upon execution, support terminal I/O (standard/error output and standard input) and terminal control, to provide a batch job submission client which remains active until the job has finished or to allow for the Sun Grid Engine-controlled remote execution of the tasks of parallel jobs.

**[qrstat](https://linux.die.net/man/1/qrstat)** (1)
: *qrstat* provides a status listing of all advance reservations in the cluster.

**[qrsub](https://linux.die.net/man/1/qrsub)** (1)
: *qrsub* is the user interface for submitting a advance reservation to Sun Grid Engine.

**[qselect](https://linux.die.net/man/1/qselect)** (1)
: *qselect* prints a list of queue names corresponding to specified selection criteria. The output of *qselect* is usually fed into other Sun Grid Engine commands to apply actions on a selected set of queues.

**qsh** (1)

*qsh* opens an interactive shell (in an **[xterm](https://linux.die.net/man/1/xterm)** (1)) on a low loaded host. Any kind of interactive jobs can be run in this shell.
**[qstat](https://linux.die.net/man/1/qstat)** (1)
: *qstat* provides a status listing of all jobs and queues associated with the cluster.

**[qtcsh](https://linux.die.net/man/1/qtcsh)** (1)
: *qtcsh* is a fully compatible replacement for the widely known and used Unix C-Shell ( *csh* ) derivative *tcsh* . It provides a command-shell with the extension of transparently distributing execution of designated applications to suitable and lightly loaded hosts via Sun Grid Engine.

**[qsub](https://linux.die.net/man/1/qsub)** (1)
: *qsub* is the user interface for submitting a job to Sun Grid Engine.

## See Also

**[sge_ckpt](https://linux.die.net/man/1/sge_ckpt)** (1), **[qacct](https://linux.die.net/man/1/qacct)** (1), **[qalter](https://linux.die.net/man/1/qalter)** (1), **[qconf](https://linux.die.net/man/1/qconf)** (1), **[qdel](https://linux.die.net/man/1/qdel)** (1), **[qhold](https://linux.die.net/man/1/qhold)** (1), **[qhost](https://linux.die.net/man/1/qhost)** (1), **qlogin** (1), **qmake** (1), **[qmod](https://linux.die.net/man/1/qmod)** (1), **[qmon](https://linux.die.net/man/1/qmon)** (1), **qresub** (1), **[qrls](https://linux.die.net/man/1/qrls)** (1), **qrsh** (1), **[qselect](https://linux.die.net/man/1/qselect)** (1), **qsh** (1), **[qstat](https://linux.die.net/man/1/qstat)** (1), **[qsub](https://linux.die.net/man/1/qsub)** (1), **[qtcsh](https://linux.die.net/man/1/qtcsh)** (1), *Sun Grid Engine Installation Guide, Sun Grid Engine Administration Guide, Sun Grid Engine User's Guide.*

## Copyright

Copyright: 2008 by Sun Microsystems, Inc.

## Referenced By

**[hostnameutils](https://linux.die.net/man/1/hostnameutils)** (1), **[jsv](https://linux.die.net/man/1/jsv)** (1), **[jsv_script_interface](https://linux.die.net/man/3/jsv_script_interface)** (3), **[qdel-ge](https://linux.die.net/man/1/qdel-ge)** (1), **[qhold-ge](https://linux.die.net/man/1/qhold-ge)** (1), **[qmake-ge](https://linux.die.net/man/1/qmake-ge)** (1), **[qping](https://linux.die.net/man/1/qping)** (1), **[qrls-ge](https://linux.die.net/man/1/qrls-ge)** (1), **[qselect-ge](https://linux.die.net/man/1/qselect-ge)** (1), **[qstat-ge](https://linux.die.net/man/1/qstat-ge)** (1), **[sge_access_list](https://linux.die.net/man/5/sge_access_list)** (5), **[sge_accounting](https://linux.die.net/man/5/sge_accounting)** (5), **[sge_aliases](https://linux.die.net/man/5/sge_aliases)** (5), **[sge_bootstrap](https://linux.die.net/man/5/sge_bootstrap)** (5), **[sge_ca](https://linux.die.net/man/8/sge_ca)** (8), **[sge_calendar_conf](https://linux.die.net/man/5/sge_calendar_conf)** (5), **[sge_checkpoint](https://linux.die.net/man/5/sge_checkpoint)** (5), **[sge_complex](https://linux.die.net/man/5/sge_complex)** (5), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8), **[sge_helper_service.exe](https://linux.die.net/man/8/sge_helper_service.exe)** (8), **[sge_host_aliases](https://linux.die.net/man/5/sge_host_aliases)** (5), **[sge_host_conf](https://linux.die.net/man/5/sge_host_conf)** (5), **[sge_hostgroup](https://linux.die.net/man/5/sge_hostgroup)** (5), **[sge_pe](https://linux.die.net/man/5/sge_pe)** (5), **[sge_priority](https://linux.die.net/man/5/sge_priority)** (5), **[sge_project](https://linux.die.net/man/5/sge_project)** (5), **[sge_qmaster](https://linux.die.net/man/8/sge_qmaster)** (8), **[sge_qstat](https://linux.die.net/man/5/sge_qstat)** (5), **[sge_qtask](https://linux.die.net/man/5/sge_qtask)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[sge_reporting](https://linux.die.net/man/5/sge_reporting)** (5), **[sge_request](https://linux.die.net/man/5/sge_request)** (5), **[sge_resource_quota](https://linux.die.net/man/5/sge_resource_quota)** (5), **[sge_sched_conf](https://linux.die.net/man/5/sge_sched_conf)** (5), **[sge_sgepasswd](https://linux.die.net/man/5/sge_sgepasswd)** (5), **[sge_shadowd](https://linux.die.net/man/8/sge_shadowd)** (8), **[sge_share_tree](https://linux.die.net/man/5/sge_share_tree)** (5), **[sge_shepherd](https://linux.die.net/man/8/sge_shepherd)** (8), **[sge_st](https://linux.die.net/man/8/sge_st)** (8), **[sge_user](https://linux.die.net/man/5/sge_user)** (5), **[sge_usermapping](https://linux.die.net/man/5/sge_usermapping)** (5), **[sgepasswd](https://linux.die.net/man/1/sgepasswd)** (1), **[submit](https://linux.die.net/man/1/submit)** (1)