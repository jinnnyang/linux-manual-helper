---
title: "clustat(8): Cluster Status Utility - Linux man page"
source: "https://linux.die.net/man/8/clustat"
---

# clustat(8) - Linux man page

## Name

clustat - Cluster Status Utility

## Synopsis

**clustat [-i** *delay* **] [-I] [-m** *member* **] [-Q] [-s** *service* **] [-v] [-x]**

## Description

The **clustat** command displays the status of the cluster. It shows membership information, quorum view, and the state of all configured user services. The **clustat** command displays cluster status only from the viewpoint of the cluster system on which it is running.

## Options

-I
: Display the member ID of the current member.

-i <delay>
: Display cluster status and refresh the status every *delay* seconds. Mutually exclusive with the **-x** option. **-m <member>** Display the status of the specified member.

-Q
: Return cluster quorum status to calling shell. (No output)

-s <service>
: Displays the status of the specified service.

-x
: Display cluster configuration combined with status in XML format. Mutually exclusive with **-i** option.

-v
: Display version information and exit.

## See Also

***[clusvcadm](https://linux.die.net/man/8/clusvcadm)** (8)*