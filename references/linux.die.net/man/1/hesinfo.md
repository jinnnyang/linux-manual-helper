---
title: hesinfo(1) - Linux man page
source: "https://linux.die.net/man/1/hesinfo"
---

# hesinfo(1) - Linux man page

## Name

hesinfo - find out what is stored in the Hesiod database

## Synopsis

```
hesinfo  [-bl] HesiodName HesiodNameType
```

## Description

*hesinfo* takes two arguments, a name to be resolved and a string, known as a HesiodNameType. It then prints the information returned by the Hesiod nameserver.

The value returned by **hesinfo** is of the type *HesiodNameType.*

*hesinfo* understands the following options:

**-l**

Selects long format.

**-b**

Prints the fully-qualified string passed to the nameserver.

**VALID Hesiod_Names**

The following types of identifiers may be used in the *HesiodName* argument to **hesinfo.** These values will be resolved by accessing the **hesiod** database.
**<username>**
: the 8-character-or-less string used to identify users or classes (e.g. joeuser, root, 1.00, etc). Used with the *Hesiod_Name_Types* **passwd, pobox,** and **filsys.**

**<uid>**

the id number assigned to a user.
**<groupid>**
: the id number assigned to a group.

**<groupname>**
: a name identifying a unique group.

**<file-system-name>**
: the name of an athena file system.

**<rvd server>:<pack>**
: the name of an rvd's server and pack seperated by a colon.

**<nfs server>:<partition>**
: the name of an nfs server and its partition seperated by a colon.

**<workstation-name>**
: the machine name of an Athena workstation (e.g. E40-343-3).

**<service-name>**
: name of an Athena service (e.g. Zephyr).

**<service-type>**
: name of Unix service (valid entries are defined in /etc/services).

**<printer-name>**
: name of a printer.

**<printer-cluster-name>**
: name of an Athena print cluster.

**<foo>**

some **hesinfo** calls (e.g. **prclusterlist** ) do not require a specific *HesiodName* argument. However, you must include a dummy string (e.g. 'foo') for **hesinfo** to work properly.

**VALID Hesiod_Name_Types**

The following symbols are valid substitutions for the *HesiodNameType* argument to **hesinfo.**
**passwd**
: returns string suitable for inclusion in */etc/passwd,* searching with **<username>.**

**pobox**

returns information on the pobox assigned to the user specified by *HesiodName,* searching with **<username>.**

**uid**

returns string suitable for inclusion in */etc/passwd,* searching with **<uid>.**

**gid**

returns string suitable for inclusion in */etc/group,* searching with **<groupid>.**

**group**

returns string suitable for inclusion in */etc/group,* searching with **<groupname>.**
**grplist**
: returns subgroups included in superset defined by **<groupname>.**

**filsys**
: returns file system type, export point, server, mount mode, and import point for the following valid *HesiodNames* (see above) **- <file system name>, <username>, <rvd server>:<pack>, and <nfs server>:<partition>**

**cluster**
: returns information about the local cluster the workstation, specified by **<workstation name>.** Included is information about the local file and print servers. This information is accesses by **clusterinfo** at boot time.

**sloc**

returns network name of service host for **<service-name>.**
**service**
: returns Internet protocol type and protocol service port for **<service-type>.**
: 
  **pcap**
  
  returns a valid entry for /etc/printcap for **<printer-name>.**

**prcluserlist**
: returns a list of print clusters.

**prcluster**
: returns a list of printers in a cluster specified by **<printer-cluster-name>.**

## Files

/etc/athena/hesiod.conf

## See Also

'Hesiod - Project Athena Technical Plan -- Name Service', **[named](https://linux.die.net/man/8/named)** (8), **[hesiod](https://linux.die.net/man/3/hesiod)** (3)

## Author

Steve Dyer, IBM/Project Athena  
Copyright 1987, 1988, 1996 by the Massachusetts Institute of Technology.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUj0JZtWEs4BQMkjhnjh39Dzr8lg7QoAAz4MU929Waxxe_bIL0-3vtBqpmhVHHwP4YVn6_cfjdMCezYCo6INebqbjlmpyDtFGGt-YrLifb3rjr8Rttke1VqLEQh4Yt9tjx9SNgyyqJlEOs5KD_3mfU2YAsy7bI06bFLF3zLtZHZgSmWInjNPsVCnqR3_uAHkqhEwJVHtze44YhMRiyUmZcMKD7kXY8--TxT3412BGf98aIDqq122qS6n2f2tyqlK43IPQy7HASrc_3ktlXx6lLJp9WYQEcty7H82LnMg7OXfXt9MRYpifSDQFU_JBc4i0F1mS8sOEeGmr6TwE7ezs8o23kwtNGm7_KbO5nbl9JxO9IoVmOkg8ON6Pvb5Ivy1hVDR596DnnlxnHPhkTFpLmnZRJM53UuZbRQVaenJwxbCZ9_Sw1ELSPg0jorRQ62YTvfVMxPm5oid75A1fBODGum9kqx8m5tsqTPUn_fq73PYRO_76kMFFtQUyZTFGWAFLLwdSB0rkxkUFs_RXvmEtE5L_TbOqHLNFSEsl6gvT2rxl1t2d1Dz6eIiMzjvgfPx9rVFkCduSl7a2apGodzwaHJdLWclNKkSN8ZNn2CaUQhfN6Y5xsN3d6Ns3v504ghRXBlCHX7GHYr9Z6ArOR8kwJUHyfdq_dzIuBxb1NenJVLNTjJKog_xlVY6A0VomtZQcjTe-nu2SOq20gUDXmhXc40Kw9VdJYfKRrxXeanB_SJEs3ocAQG0BWPmRl-VPHbdiEfrmhPv2UWpSKC43HVtcKoELJ_L1ErMM53D3Xco4rJpqNAGpMuSL1-IunJ4wUjEhAzetqGF96vWRE_rvbVasFlGeJZxUsxOWU8pYGgaxOfUDxYk7ZGqUrEQb0c1Y13cRMV43FE0A1h6aVfxE2FQSxmZ4h023WgED1IEMhQHeh-M9nlyPBeeHNyDxAjBsVAMXkSDKTYi4bvjuh4vCUoeLVm6xXyujqast4wqkGmLofqvlpT171Py2lNXygWYxbySyIuJrj3Uv6KPsGF8s0QZGQemX4IJYAmj69qSpU_C0F0wpBrYpuKVKOY_l-fzHrM4INlud8z0uWX7WC7jCfHyiqji1EFg0dPoc0GVj9FWmu8C20Do6Tzoy1p11r125PtsRc97om8jSev5WDUaJ7y-1yMaJgVdP-s6KVo-LtqS-MZ3o4wtECjBYzZdSUEtiFI9HMGN_tA8e-gNtdpSn1QsnsZR-FvfElvnficlV_7GDyebz3rkYtotZkrc-0RPsLyqSY2rzdlubdAr5HP48mfLfEmfbs4M3aZ7e3LXWprbKD9WlS5uzS392yAZUflPJk0MwmSCskOZlrl-8LmdIJCTMUdQHUSOV9_vfWX0MCaFpDoy2vZmcaMpXWTSwgHIU9weUTC7nl7xAe9PgVnfCief8TMnrQdrLb2CB0vEGFexvNfhamwhs4bdPZ9MOZRa1YnJPT_KGqMOZx1PjyCtHUZPY4AYCD2ZzfGXGikiMG9vqRsluPE7DvrbA0xM5gaW3qU8Hb0RMcy2ybJqBqa6uLT20qi5lsVdAJLAsBQ8AJRNRj0-D5dD6fbcxskAA2CbMVfOZrPaerCQoZwhEkLwIl250_ef8GpZIoGknNs0arBxc14mh3eVt3LZ3eC7aTLgDNcHZDJR1_ARWLgm2XNG3sKFlOZSB7zkbDjyUSD49OW9H_f8soLhFoPphFU3-uvSGfnSwUArylxXbX33QytDAQEXoh_0yLPfbyx27puSuGPwmuUmH9iEQTdnyUqDSOaj2R8irc4wYvuVPmXtfmHUwEBXr2XYjaOINmdQeKVLPPeFZCr1FVygygwzz1bd0xHbDWwL0esl--M0lr6qHSRilYsGRNmMWu7TcBEgaP2iJQPX4hWr79Xl9pzKzlAOQhekSf5da7a-SbMF01yvFfZDh9vAR4LeGlHKSiBY2j9pm6g8SEu418heTHzEpFmavLHGO30FaXJ5DAT5CWWGm0BYlJmnASSnhHg-4SJzYboZwHNvmsK0vca6o8OwFQ5BIVjiq8U_VZktU0Aq9yPSaLioUh_Ddj8I0R3B0_BAjqOh4I2FnCJaDDyJ_Jfz0t5orurjBaxt_X-IMxOXrV9xLNe5yimmBTWNZLH519GO1-eHbBaHR9DSWVDlRGaLDvAkEf1MpE5qXGBo3GcWRefv8_YvkSNwEACYinfEPM05G5kefcUVFrUdAnqH-YoYrDkGnIxhL_9B5Bt7k8AKaEqsQX61BjS-CkswjMSng95z9H42weuKR66k15QP5iVQWHsBSgUHv1Z9ypoggH-sIJjUcKgCBiO2sSs3UqxThZFlmM_SnlvyPva5GHpkugMDb4vtDJnrjovwdqWyyaxCLJnPC5AymTEONfAk51LGIiZ1CJDoc0OVeNJo-fOfgq7pD9FL_H6BaiP5nqHk82pDqbUS67MFhSULhbiDpyNc91PmUMqwpG5y04YrEaV8-PEYBYE8AJOpp_nZWyHsrR2SpJu0SXKIDpjJOCl9aMNTRhUB5O0fjkBoyGEKGOl&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQnnL5a-RQ6LgMrZWgd7Fi_ZY22cx2KRkUfYtOiswcVEkHS58Qs9NxAPKxMAkBdSqwCeKwb1-FqmZCrAEUFSYoSjX0qqQ)