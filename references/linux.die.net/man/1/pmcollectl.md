---
title: pmcollectl(1) - Linux man page
source: "https://linux.die.net/man/1/pmcollectl"
---

# pmcollectl(1) - Linux man page

## Name

**pmcollectl** - collect data that describes the current system status

## Synopsis

**pmcollectl** [ **-f** *file* | **-p** *file* ...] *[options* ...]

## Description

**pmcollectl** is a system-level performance monitoring utility that records or displays specific operating system data for one or more sets of subsystems. Any of the subsystems (such as CPU, Disks, Memory or Sockets) can be included or excluded from data collection. Data can either be displayed immediately to a terminal, or stored in files for retrospective analysis.

**pmcollectl** is a **[python](https://linux.die.net/man/1/python)** (1) script providing much of the functionality available from the **[collectl](https://linux.die.net/man/1/collectl)** (1) Linux utility (which happens to be written in **[perl](https://linux.die.net/man/1/perl)** (1)).

It makes use of the Performance Co-Pilot (PCP) toolkit to simplify its implementation, as well as provide more of the **collectl** functionality on platforms other than Linux.

**pmcollectl** has two primary modes of operation:

1.

Record Mode ( **-f** or **--filename** option) which reads data from a live system and writes output to a file or displays it on a terminal.

2.

Playback Mode ( **-p** or **--playback** option) which reads data from one or more PCP archive files and displays output on a terminal. Note that these files are *not* raw **collectl** format data, rather they are archives created by the **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) utility (possibly indirectly, through use of the **-f** option to **pmcollectl** ).

## Record Mode Options

In this mode data is taken from a **live** system and either displayed on the terminal or written to a PCP archive.

**-c, --count samples**

: The number of samples to record.

**-f, --filename filename**
: This is the name of a PCP archive to write the output to.

**-i, --interval interval**
: This is the sampling interval in seconds. The default is 1 second.

**-R, --runtime duration**
: Specify the duration of data collection where the duration is a number followed by one of **wdhms,** indicating how many weeks, days, hours, minutes or seconds the collection is to be taken for.

## Playback Mode Options

In this mode, data is read from one or more PCP data files that were generated with the recording option, or indirectly via the **pmlogger** utility.

**-f, --filename filename**

: If specified, this is the name of a PCP archive to write the output to (rather than the terminal).

**-p, --playback filename**
: Read data from the specified PCP archive **files** (s).

## Common Options

The following options are supported in both record and playback modes.

**-h, --help**

: Display standard help message.

**-s, --subsys subsystem**
: 
  This field controls which subsystem data is to be collected or played back for. The rules for displaying results vary depending on the type of data to be displayed. If you write data for CPUs and DISKs to a raw file and play it back with -sc, you will only see CPU data. If you play it back with **-scm** you will still only see CPU data since memory data was not collected. To see the current set of default subsystems, which are a subset of this full list, use **-h** .
  
  The default is "cdn", which stands for CPU, Disk and Network summary data.
: **SUMMARY SUBSYSTEMS**
: c - CPU  
  d - Disk  
  f - NFS V3 Data  
  j - Interrupts  
  m - Memory  
  n - Networks  
  y - Slabs (system object caches)
: **DETAIL SUBSYSTEMS**
: 
  This is the set of **detail** data from which in most cases the corresponding summary data is derived. So, if one has 3 disks and chooses **-sd,** one will only see a single total taken across all 3 disks. If one chooses **-sD,** individual disk totals will be reported but no totals.
  
  C - CPU  
  D - Disk  
  F - NFS Data  
  J - Interrupts  
  M - Memory node data, which is also known as NUMA data  
  N - Networks  
  Y - Slabs (system object caches)  
  Z - Processes

**--verbose**
: Display output in verbose mode. This often displays more data than in the default mode. When displaying detail data, verbose mode is forced. Furthermore, if summary data for a single subsystem is to be displayed in verbose mode, the headers are only repeated occasionally whereas if multiple subsystems are involved each needs their own header.

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[collectl](https://linux.die.net/man/1/collectl)** (1), **[perl](https://linux.die.net/man/1/perl)** (1), **[python](https://linux.die.net/man/1/python)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmprobe](https://linux.die.net/man/1/pmprobe)** (1), **[pmval](https://linux.die.net/man/1/pmval)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), and **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWWFnJV2sHTO2dcEf2wjGDxXdcx3vTquorEUltk1yaN3CXnW73ao-VsArfSG79HZKufNNVVSzx52zOQ9HpF4so_g9pkGgtWnyBFAWygIgFTzjGXXU21vQd-73alJJdliMCcRB-CAu4q2YMHZ19rWzD35kGAt0faeaL8b2Ara7xa4Ij9snlGao8wjkB-nR3WZuSeQDNAGnVIzpNSKcTOOoLfNJjXWUr84XE5mkvNqAdCSaVUs4HZlC8vljBueD-S7G-amnWGceLdGaBfMnUDt5T29Y3l66MjZVWfzD7qsvfYP7-jgkw6rw20zvURg_9InDWJWnbFpf68Nqz43XgdzAVRuRI2vuBfe0kLZ0hmc_0uU7OLCFiuei2mGw02nDYdJutkR-Q5XOViARrxo9J4rSmvv0PDUEGZIEn_5JI4gAf-mKp-MvMmpEzuFD1uFSO2ZJXhkccfcCi9cAX0k9KuJuqQEVabKaXWhT23Gx-f8k2yjP26Lfw2_08tlZshERcNboVWMDChRSj3B4fIiAqCdc-ArA8VrzR5a1mOLDT1t0kMZrB7AlDBARsre2VWTXdySfAZNBPMqcQstm4kkKseWP7kZlfVMl8B2Lk6VovMozrlpdYb9J3m0xBQqGH6wzzZzkY-GYc7jEt6RtTjfCK-pYmKw7uEsvRMby97rgPHzJ-svkMGfKpVcD7ET_q9RGrO7wMB665WoLCSzulfWpvjzFgMWpMncGjGd4yYpuJK9h4q_zzHM1dIymyKmnaLHf1NU3P5fhsXO6EY0RupEW3mkH5FN8LVWW1Z9j1U7KlCglWc_csZrsk0SLpQ95wk9MsnFQYCwMZ8slpu0YF3zjFsB82v0hc-Yn_vPJ4Qgp5bMYrj2m0RIiaLXCWfiIkMevCr3fP12gAp5aC0VYz3lj-5TPoyjXfUETiD_Hx7_1Zz74eamNhfyYUSww0PGhrU0EsR05s1p_SbOnqTR-Ub-19Pxz1SJNeYXPNLpRj7VJ9wAebED4tkMJB3lBAnzJFpdT9XgjW9EEQpWjMh6vFThYhTG0t3qrH0Syc97azzTUuXLnVJHJvVYT1hXm4AHCX__feaV1FKrJQSl3KOQlIwjN41AR2ZnBVepIspTs8nOjRUtkfv3jCM-BwGuZS0Ax4pOYo0arXmD1OKSrWKqLD18i0rz728rvbEO46BRj9Xyf2IehWUULWSNZpY9PIQUPuEOn_IRdsnhOgJhidDF73OroV9XYXAx_hH8_r9kpsDT7wfVaPQQ9nA2wIcOTm2qDL24awbvFX6M8jXYzyNeHoeRe_8oWaGS0oIWdA8qBaogjzy5wgq4FtoXCkNxBz8REXMyy5ypzC8WFX-acvYMnHqyUfAoR0QX1wRp9PWGHyuoc2EH6RZRdLrJNN9yUk0CLQyBlTHiux7vhKyuTHqpaHHLKOeQpPDua5s_FyQ0RurraZFRhZXUKKXhanaNrnmy8d-f28YEiPSP1NqB6E9wPi2i-lekmn9vlKNVluL97N1OvT-qHXoW6bwjnTrzhIPWWo3o1bo26Jm1PXpbKHbgVGcXQ16r2Zg02xnzwpcIK-iN6c-iz1Htmrj47J22yVJlRpgcAsWOZdfnjOJ7sHPvvoP4BOY0K_D1saN46zqBBzqp62f_YbnEDjV-Oc17qZ8Iif_A96d2aPDBrLQer3Z20YSY40d397LFqCxdSZXLJwpHxUXTOnjKUPJPt6JplU8NQHftXdE8BYrPRjNzX1Ex-Xp0t1MLQqyXftaIEvxx07Xe3AfgKQWUcZf1Y-shDp1myI5ywoxDwBNq7-nUV2SJUuOAhHdq-ruHCK0xZqJvBcRg0RyWvrBpdGtlKIxtPGTBVa5bmXhIiURzBb511aY7ld15_33YbAGdDR1oyYvb14WTXIvZUpNieXVaaQK2GtqtAiNzbxz5PsLi_39FogN6c11wv1WMppLGWVoGwFVB3Dx06SKuMgN7-BxN2gnLn_Et1SoPgFtKny3BIAOespOchADN8W6lVpKQhNrjEi8JUiLJ3Pi1vtTpzy0vZp_hjdcIiQ6iT1pjjEkNCQbX_T-npLtIkaLP8BIPDhsH9UgDT-RncUYXb061nxDx0BTzkikdtGL7wzii2JJXtdQfFgk4uqQA8wMIIcN0pHFFpDjsZcZEyK_5in2FvJ9niiaIQYgJ3Ki7cb6vCfUew7rRI8miTKUhv-2BGyn7UyxbGbVL06ThYxRoNWvVrdF15gjt9UpmYiHSKIDj5EcBzJrMmZtz4-FsEknnCs5rwu2HOmiQvWrFhWDqs62jRiOhUBAdr4dAmRxmSkUsvRQMc3VNoSOB3PNhjZB_blHLMAAtoA9aHRAs_0m7Z4TLp5RhwnuiRmhhqktzBxurX_kjD41XVqI4Gz6I_P2nvB8M1b_aUF3Bgrwy3-5NQOq4nC7susjUVKY-svN647oEpVEsSEIlNajFfBFGxlKfMVMbVY8gaXJDhUQw9XZVX36LToFmRlVHgds4H6O4LkDGW8UgjytMjs_Yt-v&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaStlOmccwMx9iJtOBN4-bYDzTNQxDUoocHvEc0X-Ps2t2Z_cQxhPM2ptTLq24Gd7daaCPAUpRWZaEAYJhjw5pC2gWh9Wg)