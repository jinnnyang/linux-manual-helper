---
title: pmdabash(1) - Linux man page
source: "https://linux.die.net/man/1/pmdabash"
---

# pmdabash(1) - Linux man page

## Name

**pmdabash** - Bourne-Again SHell trace performance metrics domain agent

## Synopsis

**$PCP_PMDAS_DIR/bash/pmdabash** [ **-C** ] [ **-d** *domain* ] [ **-l** *logfile* ] [ **-I** *interval* ] [ **-t** *timeout* ] *configfile*

## Description

**pmdabash** is an experimental Performance Metrics Domain Agent (PMDA) which exports "xtrace" events from a traced **[bash](https://linux.die.net/man/1/bash)** (1) process. This includes the command execution information that would usually be sent to standard error with the **set -x** option to the shell.

Event metrics are exported showing each command executed, the function name and line number in the script, and a timestamp. Additionally, the process identifier for the shell and its parent process are exported.

This requires **bash** version 4 or later.

A brief description of the **pmdabash** command line options follows:

**-d**

It is absolutely crucial that the performance metrics *domain* number specified here is unique and consistent. That is, *domain* should be different for every PMDA on the one host, and the same *domain* number should be used for the same PMDA on all hosts.

**-l**

Location of the log file. By default, a log file named *bash.log* is written in the current directory of **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when **pmdabash** is started, i.e. **$PCP_LOG_DIR/pmcd** . If the log file cannot be created or is not writable, output is written to the standard error instead.

**-s**

Amount of time (in seconds) between subsequent evaluations of the shell trace file **descriptor** (s). The default is 2 seconds.

**-m**

Maximum amount of memory to be allowed for each event queue (one per traced process). The default is 2 megabytes.

## Installation

In order for a host to export the names, help text and values for the bash performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/bash
# ./Install
```

As soon as an instrumented shell script (see INSTRUMENTATION selection below) is run, with tracing enabled, new metric values will appear - no further setup of the agent is required.

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/bash
# ./Remove
```

**pmdabash** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Instrumentation

In order to allow the flow of event data between a **[bash](https://linux.die.net/man/1/bash)** (1) script and **pmdabash** , the script should take the following actions:

```
#!/bin/sh
 source $PCP_DIR/etc/pcp.sh

pcp_trace on $@       # enable tracing
 echo "awoke, $count"

pcp_trace off         # disable tracing
```

The tracing can be enabled and disabled any number of times by the script. On successful installation of the agent, several metrics will be available:

```
$ pminfo bash
bash.xtrace.numclients
bash.xtrace.maxmem
bash.xtrace.queuemem
bash.xtrace.count
bash.xtrace.records
bash.xtrace.parameters.pid
bash.xtrace.parameters.parent
bash.xtrace.parameters.lineno
bash.xtrace.parameters.function
bash.xtrace.parameters.command
```

When an instrumented script is running, the generation of event records can be verified using the **[pmevent](https://linux.die.net/man/1/pmevent)** (1) command, as follows:

```
$ pmevent -t 1 -x '' bash.xtrace.records
host:      localhost
samples:   all
bash.xtrace.records["4538 ./test-trace.sh 1 2 3"]: 5 event records
  10:00:05.000 --- event record [0] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 43
    bash.xtrace.parameters.command "true"
  10:00:05.000 --- event record [1] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 45
    bash.xtrace.parameters.command "((  count++  ))"
  10:00:05.000 --- event record [2] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 46
    bash.xtrace.parameters.command "echo 'awoke, 3'"
  10:00:05.000 --- event record [3] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 47
    bash.xtrace.parameters.command "tired 2"
  10:00:05.000 --- event record [4] flags 0x19 (point,id,parent) ---
    bash.xtrace.parameters.pid 4538
    bash.xtrace.parameters.parent 4432
    bash.xtrace.parameters.lineno 38
    bash.xtrace.parameters.function "tired"
    bash.xtrace.parameters.command "sleep 2"
```

## Files

**$PCP_PMCDCONF_PATH**

: command line options used to launch **pmdabash**

**$PCP_PMDAS_DIR/bash/help**
: default help text file for the bash metrics

**$PCP_PMDAS_DIR/bash/Install**
: installation script for the **pmdabash** agent

**$PCP_PMDAS_DIR/bash/Remove**
: undo installation script for **pmdabash**

**$PCP_LOG_DIR/pmcd/bash.log**
: default log file for error messages and other information from **pmdabash**

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterise the file and directory names used by PCP. On each installation, the file **/etc/pcp.conf** contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[bash](https://linux.die.net/man/1/bash)** (1), **[pmevent](https://linux.die.net/man/1/pmevent)** (1) and **[pmcd](https://linux.die.net/man/1/pmcd)** (1).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXL-Vl4qJd1UyFg5FTKBffLEHR99gyzlMY5Q89ixmOx2OyoypAaXedhPW14mHXcmZcFhPBomS8VWDGn3SYo48H2ixBtlVjSj2PiNXDifUyjinHHSSh4gONllQMoys5ilUZf3TOSubKKhaXf7HrfwfOCDAX8NleWmc32Nu6R22vTv0fvbLOnH2LqMEWIoIhSJhD3C8BneIQ_bUOowQ6ZaWcc6w5qu2ZvnhADnpx17TyyOkrq8QzwNhvCakbPNy2Z_P6KKAd1D2i772ETajIEl6Uyi9peGmw4K_4aJ2B7Gv2HFBqgX3z4q0iIkGLHyfpSbuWxltAily2-tn7F9MJKgUatp0ULnVfpDJ0oOVpMtHO_3yivEXDxrRwwset-2UisHzP6UQEqAX8YF-cCkN2VgRwR4EhiutBL2h28YjcQe53oQ6sSNPnAWWSU-IBVOSBI7C5DJP-yWRaw3o0MXP-oTF4We8hd-iQLzlUsSL6oj51wZ03sAU0I6TSs5clFJvNGFMIDYrJm5Llo3l3A2UVE9FAOBt2ubtKXUlb7V9xEIEdYs2b5VKqSI6ri-t8hi3vrIpshebAzIEpE3fcxvByTOBqFoA7lbB2TzNucHlDBVvMQkyYIYJKpZI1BtoH_Cycza5SHsLvNSpLLZEQ8QFvacralrVQ_WrjVjKvpI9zs9af7xJcGEYnkLF80lww5aduu-Fl3lafD2GnVA8XovK1UwbCtguSg6Ti_2ukQ39W0EViTD979Sn6qoZtmEOJKT_-E5l8PatCyk5C89KaVDKQACb4CkV0-K6q_eSC6TmoIjL2U9rjHx-Gw1s8pG8KCyAWsYbqeyt_QQ6uu3verb-hCwgIsvtjp4lyz0yzFm9rTyfzWvUnEixDQ67R8OLwYO4xMAB3GQK_3IdRNZFi-5L_WE-DXj-Do-xo3BOd9I3F25bnBZnDk77ST_6rUynXVBfo64bpv-0szgbm1b8ZihHAj4bmM26psWOegvZRlhQG1YMpf8J00l45yjqzKSVkPwVe6iJ6ZUcgJRCF9blfa9BASWICbCCe-Geor4iNPVKGXcfU6m1653JfPU4pJLl4fO6rQdQq2VvIRIYIxDPToapHZVyZT7W4zr1ANNC0zPDLDYn1WNzfEO6FPJvIhM-8HBGV9AVhuJu3PHskXJEllM1bIr2fekmkFT7ARRJF3QRJBODJ3xL1umEq3ShpX1vGm2a3JxyDnY6G2N52H1b32qFwernK_BVknU8MiOGJVn9Mdk2JvrnD1o_8lb2BSMdYUtshW5UG3zK7VXrgoPM8zVAzEu_Vg_0RYQZVuj4QXZ0m4pScjj4SrqpYa8T8RGZ-Nj1BwVI2rgFnJZdywmKzSykOJHXaGW2iecQUJ1v_vsqnLZ21H-BHX5N1DdilrOLt-0W4rVAdF0CPmIKuXr6W6I9CHSCZio5vWobPwmZ7_7Z1FZltq1bCYQMMsfbJpTUow04PVuJAhB4yg68y5C9VPlFNm3NrZ91Hl3UxDZA3NCgUgGzin8qTD4zfmOW_BJ3FlGUWI4v70be1eiuxVB6gr5bF5Xr9mH80faxqUDmZHFBRe9YGkTop1ALH7DHfV4YdSkRqNnQo6Kzuc8u9Tg7HIGEzvgZmoX1s0oAw8gyfsTGQsOZ-fIzjMuor9Tvb0HPb_lH9vUBJq8qOm7XOuC9FUlbovDqImIwSAFKAZDMMNZIyJw3CkXZ5ZPJh-ZRUl90xfjGaSrW_ttw66zIKzmkmnUWFpQHMadYrDvZ5fia05V4zd7NaLm-61ID9dSECLxV5xptu3lv5anJ7any6EvDx-85ZY5DByRWDc69S2SUgD-TyiCDJ10uijoIc-_laNKTrbO7x-fq8dgOsZEWd64c3aF-38eIzGUhgbE2uyawirGcFD788Fm60rJxOV2vtINXNuxA33q-EPSfnSOIRVzt0YKm_rbGHA4CdSjO-9i_NyRmJHnvHRTlyRhDlYTAsOW_wm5CMq8ajCJzZ-ogmR6I_o_sPWQGAHnvFruv3CaLt5SwPDa2p1aU7NM-96vczNRKSroL5tJDkFigz7qSvraBjQ5623S3_ouZAf5ne5JIomRWYTaoTiOTUOh1dhLekxVU7CktRzC5vXlO8vb5MQkV2i4NPffH1vDJ989DiXb0JLEl66Rt8kk5DrY7X4MFz8x9gwwmBC1KArNOjRgY-nAB2_IZjxoqVQikeBA-p9MoivkXyEy7TNjD5hzBu6DpUNGxtXYPysvpMoyNioVdi-JlATp8aqLkjmA1jvqMIkz-r6zcRpA8vwTuYM0j3WzJEY_ocyCmsuLjygblCrdf-zsyndR7HgRUF1w1w89RUYrFoiTA2Ks341oRq786QHS3mmn16vm091rhOPbxjJtKSRmHhLaGbyyQMGUmeGae6-Grb94Kpg8jHnfQpnOO__Yo97vQVZwAyKjZF5hndYNy72TiPpSjg-NZeP-Do4isEG0BedUFOpWqdAJCKibQ5sHtq86SKpYQQYzDiodgjbd3QgpMv16ntcXn0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTJXGVerAnSP7EZqmHp1uFBhWEsYKOQAh0SclNbMofl-qPtkF4k5cLu-ea4G5PbmRISHCh4FA646lj6JlVSMgp3UD946A)