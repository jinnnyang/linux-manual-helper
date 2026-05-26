---
title: "igncmp(2): info on LAM nodes - Linux man page"
source: "https://linux.die.net/man/2/igncmp"
---

# igncmp(2) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUrC0MVE5cSqEZfJrTFZFZgqoeAHOCD4VxtgOpG909rpexwaHOkrP-948pRHMbpsfoGL6k-kSvhRAjqAqTlvz1tHj9dL5p6Fur-0fljG6cIKEiAep6tPtTBq5DAJoWpE-TA0glaatDKWKWptDV_xElny6csQ_lbRpuNMng3lqPV7hAWeeZcF62XDp7vrl-zjnFVnKkqR5dAhRKc3ipxXpPjrRldgG7o7XtoM2dfpDW0Kfhib5YE61lh64Ej-PuJw6qm7OhYcW6vaDk9bH2OGheChqFESdvNeQACvospveQiGebjEPTvZ-ImBHuISmCIghD5vgivXcokI05vS8eXtuyOUyFPbHPIZN72GZ2VxK0ICjlOuoPxDbxYR2nlX9-D2dFdrK4IGtEZfrwG9b146T8yBYaV0MZrjXOTyAGeRKf14pbYWCrP-jvmiRwaTv6QC_cmDTxUKDvV3Eiva2nR9MtdmzKNT4WZEjCvUPj0MOx4nsT1YUthTShzEGW4yLxjUmEV-DD5c_wzP3M0HeOctybRwUQ7P15ViaBbuHTJabghYh3YUzqsC6ldAsb0qVV7KYqWrJw7vmH_b-SKPFypaj8eNBTdznaG_tydLgc1k1Ii-n_n0hwl_gT-qAG_52MB1UJ-gNKha0F0ehCJCVgG5wkt7gLEZ4xUUnx24vgIfOVc8ctBE1GQ1Wk5kAGldu1D12pynNj8G9frKMYTYE4BiPk-6MpZiaBwFaDVklllj7a4FEZgd6IS7JoWwScEjDQ_ILIzwsaxGntaVMC2dzr9PMGtiLnBJbjaCXnmcRz7bUnW7p3r57_HW0jZ-aaMFYrmTvXhdFgog_2LlIgYccFkIspLCo8SznJxOj4UpG0tjw2nacugt2QBxj6U0PfmmIAoIj7uPArgX4GxlR8bRkqlYHG401lZmS863Tozezr22RZzc5lh7aVWCH1s287WQmjX5lSuMgPVADzznLug7G_c-LbP7gkMEaAmA-6tbbZvtThgWjUUXB58NkblhbO3fdPJBvdp_d4258FktDmpEsGuL_Uv6KrJTCFSGbAGlkpBkFVoIBuZpYghBQeG6HEF0RbP3i_hPkqlQDIpn6jWEf4sayRV1WUnZpolK3fnj3jWRElAC6tcQ107VzRd3cUyrcErqpyp9E5v-WW1BCHOswDaHQQf2vVUDs0GuoViZ0dnZuRdKpXNesT0VceKnCB20CXqWymVFinP_ZOyaFC9jwzbZR-p94CNqHSpgWWiStJgwpOLnBLjP4u2j1AswHzVnt6b91dO2E4sNsPOcRQVoxRUjIFeKIWTQ-UGcJEn2IAAoFoLKlIk5RSHlnVCb7F5KzpXPsGSsTC2CE7FGfmlDmC1eU9GJI3XAaflqWvLuRv_IvvPMvAQ47uxYGHMVv2HRYPUZFmmjTALNkebot051m8jxOy2cV5i8f5_AF2MGfrz66Z8K9j-KlXSRXptM6WO5Wq3AOthSWYJHWuODXr57d7xe6Cqz195FX9_cX2ypM_BSvThKagVxzbf7qJE1pv1UsELRpd3wjy5KuXJclSWsXHznBzhKt58zQGFK6Q2kAw-YtsdZCZyK7ZuyYfjyqXiOhiFa5T8E9p_8l8n2_Z0j55PZTCeKs0c6eL3l7APGDUg3HQ4UMDV6Bl3jqCvsN7rxyoNvtAzW_hlL8OEcnmGedfVFk3yxg8LB67IJArmDmjHxqtShddKLRxeisa-eajYkkwW1FlbjAhlsBs5K9SqG_xOC8VOF-br3_Z-g8vMhdQErZyQcTn9yPFFBSoREmSNRZZv7DoJ7AYHpdH-hDu5ei_7yfvga0dep_XPywALS9j5QKPHtgdKTh96A27lPd_HzB9HlPu-76RC82BvFhFLi53KDYMCFR3ZNqXSFZOnrZpcSv4_8d-XIXEV1k-vLhbqB2QyXfez47nc1Dz77qI_g3sxo2ihPeBu2pfdStZCPK6x0YthnCxjAUprtAksKPnzO5pMJcUGiP3_E3TWYuZbJrypYOGYzNJzZnNs0i2FYFTRlQq5xwGCh6237DQwjJvHj-mkd-Bgorn_42dPGj5MXQ1bkBLhpa_pggtt1GsiJSSxrwq9W_ZBqqoqmKwnEJzzAyNK1C8VLC7fXbMYJz1cjOxUZXXh7XWVVzNGsQeR46aSYjzIgszEWC_MKQ_F0pI_h7X6w3NooYBBTGfy_h7XP_-_b9sxRyYOlZmYu1rg9e55Rt0FiCB19Mm5z0sgkOeWbP68W27BTrdmuZTscRFIlII70wX-3P2G1vyecmAAFYsFbyxI7TUZ5eh8bIgBCn-kMDk1v-wIelPhoJy8zHb_JqhqaLni-5aaeIb5YbGj0oQuOY6hoeLlROw_D2gLxsjsJWWD_VLJojbQoghIYZ2AlUfSjl2lMIGDWn2MaNa3wjQ194uDw6XWnzUcg6KyvKub2B2ufSuFXJlIJ_Zy34KvGxRxku4Nm9HIoyoDK3kf0kyS6es__4pBYYEf055A-ZmZaDOZwoHosl4CBN0bnFiWtcBW8euUC1-idw&opi=122715837)Learn moreReplayLearn more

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