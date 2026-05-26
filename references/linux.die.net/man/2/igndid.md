---
title: "igndid(2): info on LAM nodes - Linux man page"
source: "https://linux.die.net/man/2/igndid"
---

# igndid(2) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXFBLyVvmE0fp0LQYWK64ALWs4d8gCrgZ8f2DwTiYNwDiCQ4ptfEsLwV-jCHmJn30ZOzVsu6ZxXT8U8FTHfzsi05QE4CERRwXePmG21HAeCuOeiAnIbrn_YSz8SxeR9IvdwwLs_xxwNaQzxhQgMsFyJrsJPMmRedPyHBQIaAzNcR_R9rQ5ex9ripiZR0Lzi-bvLE2QpTLNIooxe0011pvpeWPe35u_ZHzlzQwEpb13LGqFEZXwq7FBlUCDagM5v_c8w1YGICxZsBxrs3zo9-wplW1yCO_WDvAzy5rpofxPwMeulih-m-aTb6o4WxM8gTJA7KuIzrtMofnGOhGIGHq6vDftbgpNY9SMhbDTBD2cdmMtBMD0Oeq8Wi2eJ4gcTLux971eVcBJwVKVeZA8_FG1DhwMuXKXCbgcGVvW1CAUgmtEabkytqEjnmtO5nJANzsZxldJLXnWP1Fmqv7z-xd1B-3Eqe5f145OXy5hPu3oFzAUVArfEC-NDMtw_8wzqA2yzN_CiQn0eml3Aoj0Vm-f7WVedd-QxeFmlgL06xMiJN1RvAsIBTjs6KSLSb072K-GiLmHTJTUnjs4RZGX10Rc73N5hwq3GJ-wDC22WApgDuxXVVvQdHTYN-4qCnyBtzH-mD2mKMgulH48JopNKoAmwr3hUU8teqZ7uER_sGLihO_g1NJ_f9-AiKdaoFWEC63tLJHtZV1GWquBKRenDUYcjydIETWoNcObUw4YsyntZ68MMBTkp-R1WSYHR_ymMyUzbiR1l6J8tqAjFRRtLt5bCFS4vrlJ8B21JYMPLwRP9Yne3feokmTbPnF3yfH5rOFk0lmKuVg_ePU0_vvE1nqka0Jl_U8XjJngsOt7nAST8s8CNDnpdyrJQ0llZ2NFep_OLNRlfJOf83OF9Jh3ilugZCzKCxTq1S9Gr_Z3Hn8-qw40NcY9THqRmRcn9mVzor8lbBd71LXabyJRpZGKX1LGUqKrO5T-KyUZaLuuKGi_7H54hTil-g1Ltuc1qnRxaPBcikL5EUYyDCWGEmDEvXsG7H2kzT6ZwCiGwO5f88atDG11iSdgO68qdc7W91ewXEQ5Ngh1xwvN36hOdVZZCgpHM04zvHYTVBjMOCB2QbZUJK0eiIxwV0w4OLLMEI7vLqEc9_sHcGsV-bsSa-1qL-4dZHuyyNdUrD5UfQSns3qo_Z7N4UB2wtA_8Mia6Ix6WtzW38qJGFuUDWst3LU8o3Ktv7jCGlMrnzY4ghwp2yd-n-54HGofz5pcqpa8ZM-7y9SH53Bt4kwTRh0ySwBWLEQzdKE6F8Lyv5NRyH2XpuscPGD_NoK4x66BZeS4Ko1UDyYO4320faB3Ch1YWOEQVRgvkGXb9WrkPlyHhKuyaIb4n4gNS0myFxZCTpSLJOmpx6gGRUsPUXAyjlJpOEr1f9Fu8cGvi_tQXaZ2F1gjV1R-90DVMAJl2ISijhxa4dcVCqx8_xCq0e5kyqWPHdIEPnNoEz_Wlb3pBIihN6NXjkb-FN-0lz7RAesYhj6oRhNFINKRV8229jMyufv00524L7UnpggD3zVkVsaabfb8erZFxHtQ7HPJhLdoArbtdHNBAMMxxMrU-YDgSetuVKE2wfgeLr5srLgK7YSKylJTCpuDnjcIiTrkOVBZ9FsMT-PW6xewi8841njfJ9XzRGIxI4lh4Bid8eUCpRdNvFd3RuBUE0uM8iMYE-fp4FycLoXbBujrFsy16W4Z7O1TzSaiJpyGn5we7x4AeUgQXovL8YGT46SlnbZWJ4afAN7Z15TmJ4UPFcBHBYrtFDZWePNwGbpVjH2tTFzDGXusfNwDORREqCIpollCKpoc6rKRPm2QQQ5lSl7RrzWsQm-OjA_O5obJir-vs13RRLUgR-SU0A5fycQ-fxzyVP3wM3pBhQu8obL6iIKrWzNP-2Ua9EKfjqK6XdMsosfiOwYcOFWxPcbrpQ7yRS1LghMw1C8UdwqcLYwLWcy5grJ7_T0CT12bvdNNzLnsMu50y_X4gbhO7rmMd3E_5gIeLw38szWxSaMplAkBchQIOV6MlUbnD6AhjjCmQhoD-OWLXWePOUX3SfXMdllMizOmk-hdT_dZWzNREPmYEtBixKDzQS4_9Z3DZta6QRsueHfcOgG9jC-2vNnIxy9tzYbgDLLVH5CDwyEAgwtfSKh7oWd1VJoKqVnSCUG_afynor4xJtYc9z0-eRsV_XZrzdjh3KoMPH95asmrOlCN903y5CpfjX7kNWAvMnuWYaLmVZPnitWQL-qOZ_J1ItdmzN4hGSwYlqPAkhNAS_ucf3PgSn8IQjlQvHtzZzOcBVWk5KamwyTJbvqAG1EJhT7A5k5nj_UypeqmLRik7tCufnyhrY9L2c8FRQhtHMYpP_xnmae4mL8uIyI3aNcMI3Yajep5aeTP5pi3N1QjNTCUCIDyLOTe-g4IdqzmLSdTDl6_J3CvwM1ofQ6OZ604nYwwJw88aebSU-CYcLM1pBdf4pVg8uHrDqsBOQanAzcdH7CPIX_dMw2SLFqCGbBopX-5QNdcAnqfzUulC7eWkznlUQzK1L_f6iXfNIcRZtu90qIQ&opi=122715837)Learn moreReplayLearn more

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