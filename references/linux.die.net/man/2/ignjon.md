---
title: "ignjon(2): info on LAM nodes - Linux man page"
source: "https://linux.die.net/man/2/ignjon"
---

# ignjon(2) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWrZe7h0tOhLAtJIypKaeFPtaa-DSu9mf0sR4M015DxeSy-Lhu9lvuh_pAwpinko9u_SdiNubkcRA1n7oWHGACHXWUv1DiWSWBqt0rIYjPrYablOKYjq-HPu3eM2jZMAzYnj4wOd8LofnRU8aG7aiTKhlc7uK0WNpQtIHX1dZ9hStX8bNLz4Du1hDs-8NqlJOTtzqJRCjeiRpgAhrIH7aOALoM6IXnfItaogIjRp4o6jRi8w0ashYdM2JuC14twMb-wxAaULh7rorU2g4ZKJd5VNTKZilN76QpY4NubFRrpq9aY3rCuiOb9H9l3gzpt5LqtiTOeyjJrN5thPOCKiXgWOc_zniJB96xoonz-cq67_x7_pOMvEszYrF-wx2ucEPrLV0-OiA59zRdT3ZdiA7eKJx25u_4iHAfxMqtiG_1xpf9KgKX6VilCcnE4COS1zMEPG9WW2e8FstCL9OmSTm0Xg2gLrMyBm5mjFFWierQJMG5-O4OR0FakeUrrRvCskbIq7RFoeAqxuCKJs6BmwQGtkz1TeR0ZTmUyAjprik3iHtUMvNhJxuKFvQVuGffwr87jsW-rlsfvPjKU8k-jHaqvMYAvEBd9TsihLnMOV4Ff0Ced0ghWVMqKhGskDnqEjA9OVnskd1RA7BM1cH7Xt3HfKMGUXv6hGEjmr9RNEpMGxP0FEI5han3Ivyx3aA9nL7eGyGTJQN3YYhjT93IY6r6eonYqtJ_yQVptbdqDcRzGms_H-iigD_NRGthCEPpRnjahojeSDfG_Kf4tnKSD2aK3eaYiPyoshl6LpdjeVrcCs1_uPeIGHwg1hpycLu3Sjl6V6X-jN507YA_RIcQsLT6nSZUCkTHVSFMHtBKnMDpZkAVoDldwsVWUknkINM8fvnnN_KGNntZsPoRU17QcYI-w_KVXnB-fxmPjUMP8_yOyn8uabES5peCtNLxDLoL4ydZcrbnIaO9CtH2QA-RN0EItx20drN9szonAF1wMyEUPuAABIJTfG-JbXZ6_a6nN7jyRTssFJyHshHe6moEUH2JpU5OWod1lx2qjF7leBOuljeAMmoWrVZ9Uuba1QybQDaRwKPWI0Sk-oPtiWag8FFZvZu7ZT5jLaY5RWnPpMiIj42UKHTDwdx9h_7B_fl690U2jKmaz27DwfmtCg9odtm0mKKkOMJ0Yl3vc42H3CaXjlDjYVAk6AB3gdFyzSjznxFwJtteMe3qAE0FXANDKezFt20D12RshZZaN_K-4W2qqPQjQ17CDLd_7LI8pSqJnB8TGfFWticSidwGyudWWGo4sC57tJe-eGZ1NhPKJbktOrVsZd3KYShVkSMtsVhhhdHR9u6mlPRPxzsOTPEcDfe63DUDnOfZUu_o1aPO2NOIzs97Fep0Mz9OG5pEuWNceyqqeuqk3UqSi-bMGzWivZXPQIKDINSsi0Xp77rt5H-ht50D4342L4QvdIR-GSnbIfb45MFOATQZ-2P-Va24l0vNmPQ0cub_Yg_zihPxVjt6hVpC5sQhwx1zt3XDd0ZJtCY9wtFyfIiOHK7aTV31vyV4qmoAE-I8V05iFNvBSvTXz5C5o02ZAsiQbdEPDLIrJFg-7b0kEuAib4uL4JrbSDaIWmg6l9fp_6joG-CPryt11lFhYIoD_QWiQMnozT1lXkKaNklgWTAZdNGB4p38bQXIwS19HlZlVmHk1G3Rk4mbLNUieoRHD87pOF6TtPobeWTgOf0VOxeFEatdDjkm0oyHrlaH7mshiCl4vrUTVMSlLrTkvFk-Dv2dUDYFndPHjOMwLQ5hiYe12Gpzsr5ncEoUgywpVrvD-L_T592O1DQ0YJ59i9oR3XWi-TGpvEAStYq5y3SV1wWlL2IuF-IP7VkA7yfkupZZVcIIiyjNphht3EAlKYSXwOJywYJx8velH4ZM3FQzdFIc4s2EVaaaM2UwPVPIuR6sG1_kEpROBOZvLt9Wsys6o9W8mCQntYPpu77tlTHkxwQNSxwnPAhNrakdkKbQFRvagx3VjbjFKW0d5wZqWx2CDWPXrEqKtRJa_H4max3kaMHFfJ22SwDAQiIQuBM5UMbkQ9eM3klWVk7ULdT0A8RAGiAO-Yd197jT5MQKhZP5GLGDCOeUmeLL9YzvPITCO0N113jm9Kq1OTjYPtiMhU4eqndP5HNsTMRT7Ob7TxM9KgreAyTTPAxQOAmi9nm6N9GhcY3mELMaEdYniKlnGyEqPd0tzPwhoNJubwXTOs0LLe00Qr24V7dPPOR0xqo7LjLMsxGrQJ07wmB4nqbqxKmbxUXiItlEsrq8XBfob7NWDAohfuhEc2_vbACrTkPKZIiORVJw6a0xC0s-wtNl7ds59hQZZffhW-6ym4A0j_0kHadWqXm_B69G0gjRXuw5oDVEdV0mBbszDhZnCdsF2EXdag5y9HN6yA2VGx9Kct4U1JcFtYJ_ntZ6_ydZ8p7ZYnfpo4exMNnzXoscMAlgwk6VSbnA81oro4CQ-E9VrZn6piCIoXmdjuPLH9UTnd5d4Pw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSPJVnmor_7N9ut-RY5hHwDYclVRCMuXYQ4X6La31JAbk6TGnIrgxJIDweFBNJ-jSHj55Ye8Pl0Dk8qQB1f6d2jG7Izeg)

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