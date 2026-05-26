---
title: "igndtp(2): info on LAM nodes - Linux man page"
source: "https://linux.die.net/man/2/igndtp"
---

# igndtp(2) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUQE5-SJSSDrW0U2ygly9V2665bUJHEutucJNs4gJJLmxo4a9_3rPnJ_mDfod8WIY37oqOP7a2MjXMyts6ydoGI2RelsDpJUYdaS41YZT1K7SdIf0w-HjQVBEM4TJvlRx7cGsF_RUAFNQUZvAx_0mWj-ee1e9NEa8_qnnXNXXkEpbHAbgu4QVIFdm8PM8EGcEkcJJ-zBCQBBf2T3rCPRIO-tb_zyvQz1LPDjxEPD23DuQuOD-LuvmF6-kjvheo_YUn8UvN5dByDbe_vsNzVnEKrbqvllDwMZFa-2KfWg-krT1iel-c9EhOOx94riIdvBE9TiAAllxxQV76ktOpuq_R-eSE8NwJjmYbuoUbD74Z6xCYf_oYSpTcyY2Wg7plEURvqDkjvdnIKBd4gBzoyVq-VMMpTMuLWU7gSFdzXNOFpkW05qQvRHHFJXMDlaIeqOwnHHIRaGfj2lcB8aZXtriRlujlG-NxoSMaaSfz3YcXppUSJAin0SFS2AvCJi9wjgKoxkxpeI5jRzgR1ZrF1E6rLaKlpLQiHjZ_JH8oR-5v625D5mroY_06zH6slcOQHW8biEhgsuKI9AuucPYSLymDedTt2I8ynATJx_Sbei3HOmKl-9nsVS0fLCcnT3kveiH2RoFmoH0F9Z2bQfLc8J8ifLpkPglyIU9T8CVQY7Bpx-GsWCIHUdokfAIbd3RiGbUEA8wPMz2paIdgy2UpZ70Fr-0bVK9KEpW69rRxOdXWYVwL6MIxFIhmizliik-Jovgof-k7Letr66PNuxkocAzbtcP-QjNmrTlp8Jav2Mx1UvkhiG4lPOaqVl3IMxuFOLDzaxlD5_yT-swsAYvZwVbUmmO36iq0xeEp215pqDhFr_gnb_nP139cad-F7-p0upOLeNtp2q9TYU47_K8Euio83Vi8jBQhmyvOu6LNd3bYepChZJH2y6UQcyVCDmcSegJ-0H0AxG5zYxBlNHrozY6As6N_1pnyofJsZ-J3gpbwrHdXCaHjRH0MCYyUMMX371CDFoLfUhGLIeDvP-w0wYiuzGhfdiXvZ_SDq5XtKwUAl31umyZxXAWsiQi67WwQPwP4VCBewGUTDTTbOsx7w-xtw9jhw_ZIYOZALMK-YQDSMjOjee8NmxhKRWGASwm7vcZhDcxctpaCAUr1AlMwFfXXufNTfzSU4E2ZlJBnBW4u754qZOqE_PBhNpTjO8hGbQP0F622Xe8jJQScmZcn0BoFE6HAgpxbNfUozNLlULBiP9iHVXLtXF3wYnuc_Z_CHABms1zKp2vxc9P_Rzc0IGDKEncg2WkjMwES_C-xzQSev1fbZRjw18fnQSFDe4eNcPNVXPrYJAf4deT2fJT6CtHOyxK4cY8Y3rYAuQ0cCQ7kcS0A2hM2qVi3KjD-zSwtDlU1uOHlZrviEvcype4XKwdv1fhrZnmACND2HKfsw8iY99FmqwBPZqYPM8c5J8AdWhIETwKswmKQf4EKCH6ccr_730eX2ZEIElttWdIx-dmHiLMUPjBR2n0RSJHTATvPV6F2yZAQh7f_QjNTzbyZLuKibxJhR7NBvnvs-ZbTyAnCClxuSYdq2o4FglSCrmXfjfg4vIfSYEFsl3DzDZZMl7T5uv8K_hNVXsANM0fnW7GejFMFp3DXs64ArX1vo23ukQAz385bScEJxW09ufj_fynxQwlsJLPPFwhFvn5g_PJ_GEWIs6x9EOWSbbwqc1jpEWQNNx3jfuooDXIOvKWgGsRDd7zMhzKvGVWqcj4B9wQrTDCxJ3p66u3QcFR-H5TJyE0ArmrRGdkpeSHuXKz0_T32fvbY_4PlBVm0TQxRXUXzdSMbMZAD792FQS0AXhCr2pn6vg-7sPsiAu5qh6rzBXC578pE4uu6SY-A7CJhrd1BDxvL_gEXgBx1wZ1omE0cUKPKYLPnbyn1sOg3HzdZ8kqGjjTAqVjoYxxMMM1NmnXzFvFvEwZJWeK9R8XbgsWf1eUl6T2Mtn6wsrDLumvQRSLpfm1RwDxqDPpV44RLeyUmoezLuHSDP0lTu6jYobyJy0HT6PzqbfaNlg0LEt4FtD9JhcbQ31-6NJPYr18y8asJCDQZnha2m7gd2H33l6gNOJzIfEoSob_FNq_OMSug1cCF9alOq2YAdoU5d4sBlNCDDvEWdrxkza_2DOM2HFVbfD5MzVKGg6ig4722B681vZ5kGyTy8C0kHCPp9yRFcEtw3NJ1L0ABGv65dd7z2f8F4Q2rLBwtja4mjVnYRJzqbne11KBSDJKyC0eBL9dRu48anem4s_942KBrJlVCkDvpqP9QZ2iTQYkQXXNeVjkcvtaLoNZrhOiZXqz96vV0v5czJrzRnqeZesJBabEs7vp5p0_RWdlzm9O3ldl0pPvX4l0qpSVMKTrnPBSOBlVCCDcLYKGrdHEA160RkDErr5KSblOXmuz0TQkfwjgDuwra2-_5eW5566umTY8wZgT_b4QtNtlFiyrD6JbluCE4iWMADot3Co5O97gz56fw4aWUtGN-xkZQcQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQpKIVg6VetETXPL5UokVoDn4CXkGXcnfcoOMuVnpfNMcPnGQLOjg6crw2tk9qMQ1lIx1-6L096gx-AkgyAuI8F1mZCcw)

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