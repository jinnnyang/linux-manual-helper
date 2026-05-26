---
title: "ignall(2): info on LAM nodes - Linux man page"
source: "https://linux.die.net/man/2/ignall"
---

# ignall(2) - Linux man page

## Name

getnodeid, getnodetype, getorigin, getncomp, getnotb, getnall, getntype - Get information on LAM nodes.

## Synopsis

```
#include <net.h>

int getnodeid ();
int getnodetype ();
int getorigin ();

int getnall ();
int getncomp ();
int getnjones ();
int getnotb ();
int getntype (int nodetype, int typemask);
```

## Fortran Synopsis

```
integer function IGNDID ()
integer function IGNDTP ()
integer function IGORGN ()

integer function IGNALL ()
integer function IGNCMP ()
integer function IGNJON ()
integer function IGNOTB ()
integer function IGNTP (nodetype, typemask)

integer nodetype, typemask
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW9d2FZuWYZoAaa-MGnW_6iaxS9sY5V5u5N_mX8jZZb7z_2R6AAk9-IF_WHVLYeyFWvFwCNcVo85FpVbEq48mIRtuBxOLtGW7QqgiJl18W1DLFU0qFM8FeP2LnJAbLTmmRl_ql_krYYQIRhwSvNE_p6X_pexkA4O0k_eX-OqXVJIsN0b9rcVFOtHOnI9WfIfRF6DK1MC6Bnclfp3zitB1Vape5ljDMMRsWfLwUKHyb7VuIbLGX0gLuJfoSiZBqd8TDsHaKWdQj8-NZVBIAqqv_Rt-0QuTtz70-2vjVWVnAH1d_7Xv5izekdlQ9V9quDO2GNffD-ssuIv8N29av1hQ2cfz5T7anaL-gk5uF3e1D8e2D7ai2Uvcb2dnu8uuyq2p1j4EsyymS8YOUJL_3IfX6bf0JJjPotocI25aGNcm72-IGObhjs44cwKrRzWfwaensuIYKe_EZ_YZK9TZ_ppFdgj69ukJBBDI6OJG5oU1rg8wTpW5I2bkn1V6mUZ2thh271wWcOurRhPbIPO-dxJnLxOPXgjg-0f_tFtdi8nmcRg7QknNW-fLLwMuhQUGabaaQMY2PE-__JPUbn--4GGwxWF8-bLd-AyBkclzwxNNRASs5YWGGRX6sOdm3fT_seJPHzWi-XfNWJQtjx_JBg65DKt6gUok9yFkAO6pEOeGR08zisbuzO1a8IEIpTkNqKGTQasgTMroupxuNOOKme7p4jmYcxYPzZ15qYcQpeD6K0XODGKB4nDMe4oUCityUHq0Zj6oUWIX4HBuz3le9n468oUtQ76aSxQlU09v64jKKPR-2Qj9knyCaXiqqu6Cper4Mpdef2sNZp7mbTGZ1inA5NKjqWUpNF-6ihUXM2y3bB0HF1N1Vhh6SNfylAszMR9csDXgb-b05AOKy1l7MAuvjftRBxaUSJl2nrCbyFVWJXTKPUCXuMs8-TaUzR1_gKCmuQT0xm-kzdIngbALTiUZ72oMkeoTk5P9w547SsVr5JSPo-Sni1KFhklvn41Wuzv3UC79U4nd0CKd2K6l8BJvyvGuJrEZDELYhJzh6x1vRqSwkxtNmmUXtWJRhv6fDmWu_CxxGTPTIG8_auJNJjwOXBd0LdstVrujFH3B-6nr8ShOeKB6Q-xkBjRoKXeWtkISsQL84k-ZOUqaqrHtUnbH7nXiypUfxCZtHeLCp9z21pjSd7YEWJ59I8jWfZZ9T-bpPYg96D1nlzWBdbdIrmu82R2llDZiOEFMaJxSfOnFozTExu-RBqrfA22y3VCAKzVUycXBe6pvRkISLuWMT3Q2eGuvzdlP9JKjryYD3COT1G4Ep0aqs9oWZHg_EIqUzmSAKbXUsJ57gicLX5ahLLfIYJVtEMSMHXEWcZtSxjdBRQuxaLPiqF_iaUhpV897YtrnMqdGPaBpTAAdhqe3BH0ljEtHXIqy9sgNTHd2MT0fgpqGjKAjUsC4LnSkUIWQltZWA2nX2ox4gXqd62wvpA0kGjHyBOVFlYBZtc_DW5vvmLx5Hdl2qauQSZLxCwRygpH2-Iy2UwL3aPUUISA5rXsWy3lrN9PcDo2hD7WkJBGae_NCvSyo_F2rWH55xB2DCNZFPBptWtzF9AldgE3DeeiuqpF8wzUaMm_s6ZscvVIuDisB-WX4e1j_l2CrPon6rGhkb-_61z6Tmje0ZOKv3d3Jc7eiY49LU06gQoIZJzJY9P32BdzytG9S4UKYN85YHGlbOczomjUboCIxTIDI5hmfXosst4M6XqqPX0bWpvz4MBi8YLuTXgx-m3s0KCr-m_6cFx8oAj1dyGcn1S_SJcKfTwDCUd3UNTkGmjToN92obIuAqJmaF-4Su7eLHKD6x_5Rt-FlMsfALHK1ahEu9IMamyyNTxYNfXXcDa39Ys1xs4b64DZqAM7kR5t5H6WSgzZx1Ib3lkdwC-g4gyU-UCKCzgUZ_uAVtJvHbAjQZu1wtsm8hn3JTZG6dzCRDQYBMFw9rcsQfNHPSpj1-KO_EOG26_FroGyxldcHM3hLV0CT526OsidZ92GPkJiLdmrBdsK8cHRx1d1DflBgaUaZnSnwsSBgDZN4bR_1M4ngvbtNlJPD-GK9fA6GFHtuaZ2_iLhKg2M5agUo4nVlE2vBVHp5dI9PvQC81RV83PpNApLH-IH8Il5XfqcwJO7F7AfjfnfjCUrXdR9JcycIPCamYCsYpFQmev-L99rfiitaWLU_UMryqhH6ZjpAttVR_7_eolimc9CWiwznCsEKIgJYX0hnRCuU8mh3-Cvc6a4aV9TIL-1NKypK1dvkBSHcnsSAjW7jNUHU8eFA_IKNHEOS-OXdzJhyKQ9-kgge27_BHc3-Fdp5NTlbAiV8kw1cEL66-cP_D6l1D7pPLXlhtTe7efXZXBgNk1e4DiTN_ubso9ccsliIndghlml9aOvOloHBm9tUJaM5h6aUNq6Wiqa1w4PdOcxLKcXQ9RBbpm42Z6asOef0Qbdy0IURMxoN8mRN14kt2jMkploJm5ai9MTrNk_w0bJwLmbw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSoRSshjSp65OR7WrqoLY2hnrkXpShjEiqDlYgOa80V0aHw5jltWWCAazCWlHDh3MXC0l9NoYgXXmEAR7k99yAcA4zYkA)

These functions return node information obtained from the local route daemon, a modular component of the LAM daemon, regarding the currently running LAM network. A node is defined by its identifier, an arbitrary 32 bit value, and its type, a combination of flags describing the capabilities of the node. These flags (see **[constants](https://linux.die.net/man/5/constants)** (5) and/or <net.h>) are:

NT_ITB

node running LAM natively

NT_CAST

node multicast, a group of nodes

NT_WASTE

node not part of main computing group

NT_DISK

node has a disk

NT_TUBE

node has a video display unit

NT_JONES

node is a neighbour of the local node

NT_BOOT

node is booted by the local node
*getnodeid()* returns the local node identifier. *getnodetype()* returns the local node type. *getorigin()* returns the origin node identifier, from which LAM was booted.

*getncomp()* returns the number of nodes marked for the "main" computation. A typical application will use most (maybe all) of the nodes in a parallel machine to compute portions of decomposed data. Programmers frequently need to know the number of these "compute" nodes. Other nodes may be present in the multicomputer to handle peripherals or sequential portions of an application.

*getnotb()* returns the total number of OTB nodes. *getnall()* returns the total number of nodes in the system. *getnjones()* returns the caller's number of neighbour (directly connected) nodes.

*getntype()* is a general function that is used to determine the number of nodes whose node types have certain bits set to certain values. This is a flexible tool which allows the user to obtain very specific information about the capabilities of nodes in the system.

**Type Inquiries**

You may need more detailed information on the number and types of nodes in the system than provided by the convenience functions. You may, for example, want to know the number of computing nodes with attached video displays. The *getntype()* function is used for this purpose.

Node types are interpreted as bit fields, and each node type has a different bit set. A bitmask having all bits set, NT_ALL, is also available. Note that NT_ALL does not include NT_JONES nor NT_BOOT since these node characteristics are not inherent to the nodes, but depend on the node from which the query is made. The node types are thus:

Nodetype Value Bitmask

NT_ITB

1

...00000001

NT_CAST

2

...00000010

NT_WASTE

4

...00000100

NT_DISK

8

...00001000

NT_TUBE

16

...00010000

NT_ALL

31

...00011111

NT_JONES

32

...00100000

NT_BOOT

64

...01000000
The *typemask* argument to *getntype()* is used to specify which bits are of interest. These are set to 1, all others are set to 0. The *nodetype* argument is used to specify what values these bits should take. *getntype()* then compares the relevant bits (as specified by *typemask* ) in the node type of each node in the system, to see if they have the appropriate value (as specified by *nodetype* ).

To learn the number of nodes that have video capabilities, the bits of interest are NT_WASTE and NT_TUBE, thus *typemask* is 20. NT_WASTE must be 0 and NT_TUBE must be 1, which combined gives *nodetype* as 16. The complete call to *getntype()* is:

nnodes = getntype(NT_TUBE, NT_TUBE | NT_WASTE);

To learn the number of compute nodes that have an attached video display, but no other capabilities, all bits must be considered and all bits except NT_TUBE must be clear (0). The complete function call is:

nnodes = getntype(NT_TUBE, NT_ALL);

## C Return Value

*getnodeid()* and *getorigin()* both return node identifiers. NOTNODEID (defined in <net.h>) is returned if an error occurred. Likewise, *getnodetype()* returns a valid node type or NOTNODETYPE in the case of error. The return values upon successful completion for the remaining functions are described above; they return -1 if an error occurs. In all cases of error, the global error variable *errno* is set to indicate the error.

## Fortran Return Value

*IGNDID()* and *IGORGN()* both return node identifiers. NOTNODEID (see **[constants](https://linux.die.net/man/5/constants)** (5)) is returned if an error occurred. Likewise, *IGNDTP()* returns a valid node type or NOTNODETYPE in the case of error. The return values upon successful completion for the remaining functions are described above; they return -1 if an error occurs.

## See Also

**[getroute](https://linux.die.net/man/2/getroute)** (2), **[constants](https://linux.die.net/man/5/constants)** (5)