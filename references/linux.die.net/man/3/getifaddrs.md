---
title: "getifaddrs(3): interface addresses - Linux man page"
source: "https://linux.die.net/man/3/getifaddrs"
---

# getifaddrs(3) - Linux man page

## Name

getifaddrs, freeifaddrs - get interface addresses

## Synopsis

```
#include <sys/types.h>
#include <ifaddrs.h>

int getifaddrs(struct ifaddrs **  ifap  );

void freeifaddrs(struct ifaddrs *  ifa  );
```

## Description

The **getifaddrs** () function creates a linked list of structures describing the network interfaces of the local system, and stores the address of the first item of the list in **ifap* . The list consists of *ifaddrs* structures, defined as follows:

: 
  ```
  struct ifaddrs {
      struct ifaddrs  *ifa_next;    /* Next item in list */
      char            *ifa_name;    /* Name of interface */
      unsigned int     ifa_flags;   /* Flags from SIOCGIFFLAGS */
      struct sockaddr *ifa_addr;    /* Address of interface */
      struct sockaddr *ifa_netmask; /* Netmask of interface */
      union {
          struct sockaddr *ifu_broadaddr;
                           /* Broadcast address of interface */
          struct sockaddr *ifu_dstaddr;
                           /* Point-to-point destination address */
      } ifa_ifu;
  #define              ifa_broadaddr ifa_ifu.ifu_broadaddr
  #define              ifa_dstaddr   ifa_ifu.ifu_dstaddr
      void            *ifa_data;    /* Address-specific data */
  };
  ```

The *ifa_next* field contains a pointer to the next structure on the list, or NULL if this is the last item of the list.

The *ifa_name* points to the null-terminated interface name.

The *ifa_flags* field contains the interface flags, as returned by the **SIOCGIFFLAGS ioctl** (2) operation (see **[netdevice](https://linux.die.net/man/7/netdevice)** (7) for a list of these flags).

The *ifa_addr* field points to a structure containing the interface address. (The *sa_family* subfield should be consulted to determine the format of the address structure.) This field may contain a NULL pointer.

The *ifa_netmask* field points to a structure containing the netmask associated with *ifa_addr* , if applicable for the address family. This field may contain a NULL pointer.

Depending on whether the bit **IFF_BROADCAST** or **IFF_POINTOPOINT** is set in *ifa_flags* (only one can be set at a time), either *ifa_broadaddr* will contain the broadcast address associated with *ifa_addr* (if applicable for the address family) or *ifa_dstaddr* will contain the destination address of the point-to-point interface.

The *ifa_data* field points to a buffer containing address-family-specific data; this field may be NULL if there is no such data for this interface.

The data returned by **getifaddrs** () is dynamically allocated and should be freed using **freeifaddrs** () when no longer needed.

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=1d98d55fe090a4efe62b2724d12c4e76&acid=30919&data=BNji_01zes_o8G0a1RDtrNwaClh0LJaLemTQU1mdIobyWxjG_PcNM868gKUs6SX4aujbxP7w6rPSEt0yXIdDIABdt_kzJTF24MAtLt05qhkCXomedZERn1I9UDPN4-c0nn13QR7m1FMDq7VBm_OoDZbsgmRvSb54RmdUw55tKbG1u06LDvoAzdDacRemOO04RTsSCgQgkOyhFnRblBpAMGrL55g2NAx40advYeEtYX1PAfvjR43MZuI5fFTKbBLCObGCk6bMfvbQYGMjDSNeguZ6zHs9oQwOeP2AXqGNRegQ_Yk75EMNvHTvaNNfiOajy0K9P-Oa88nfqwmlVVVtwUg-OTPDJYFjx1z8xbycw9Gw8E-sRPsLAT3etRJ8kH_0J_hDtLTYlBVBW37NwiROefTwPspyu7OfgpqMQrzqTvQuWAvt2xtRWT7uBEM_nTQJt1Vq6G_3lUAN820zFTRbCTyWkkXb8de_fowcE2JVk0v9wMv-MNdwfMQxvA1LgpEEhHLIS-D7-cLl9KPbDtdU3fSJen6xX5m8nA5oOQB69b8KYjSTeMymfBk1OMwtPtGnPnFXnk5jGuW8QZnKXRyUTL9uw2KYRgB0JXRxEM3wvr4zsC1YR-kL8b_6swRxYmBSuX5fftDS200OBZm-3bvglMZ2UKdueU23zGTXIUQfzgzU-xgWpUtalC_dVVby35MWZ-_eQGIj42U-t1-I7ddJSU952E60dL0nY4eNl65XJoWFeVYvsTPeL4o7jBMSsCT04901XK88mKnrY5Un8viSSi34N3YOS3P7aOqXlFGiPE1t-PAZ18D30csEiUEu0VwAnDnf5yXsIwjQXbeQqpLTXI4Uq9q8yFLi9UIdE1NBqjOD08wgjtrKeHw8uJsGy46Qa6fl67Ev_dtSwM-wQUGq0yBAluaQVgb0IEw2lwj4hnxBbLgwCCoFdSfODM7XvKQVvEAGH-xspXWIWwZMOLXilU3HGD4lIIyMU5n72Ynlk3HhPmxmUru6iCwUK3ogKCGE3cnRSJDl4fx3m89cclywI9SXS3WFAtAXJQcFJLYU_WsCdN6x__jA95utBIdqphKN_J2ba9A_sBU3U4qQ-h_251lpmoRrlxNwI0IMnxepWfXDPZxgvKSshfTIfz_FKAjtF1s8RoRXXkXWVJBWMiJOvwFxzF7OqfOI30qx49ZxvjrCohy2BE1xOdrZ88LYUKnbSNhOIAUlWZd101KNa3iUiQOWnj3-gTlqMVXTlX46Kdxxg7oPz2n4MkGATQk3vxRWQ5F5tSKR10g-P1q1lzg1YzIDoEO0sNQWjmDMVQZxTZ0FXgC5wGzIbW3uPaxyEarHNk7vniT-foxybGjKLuRAelXmfeqL-ye7dtSUOHEFyRzn9co1tlVsiATy9cOBATkGGQmIa624RnbA7oMnlWkabD6xysq-GuLSBii8R00lPeknC5MUOOBXjIPn_S1YVuN2MKC3Qgj0miirZwdBpyZkd9Reldtdr9YwhKvKRF3mE3f4Nl3GEzBSBkpHwMowii04soLTcfblsTP6H4TIS9BaYLEHlMGzmc6CihPwGBAvCIfgv4lS5KY4AlDxHi44T51PC-mE37j5lBl25YnH1DWWqy3-vuP1u_eHR3tJppbXBMjD8ibX_UZKJdx3FXO5rtdZXuSvA_F-EqkRsMg6X1bKSqqDCWUOyZqbQdngAYUOEiJ47f1OldVuyBWrQNJOh7VWuoc3ZzXFuSokg_gI5RF-6YtFCy7k98V8Ib4srGLi-8hCzei0KgDdC2EGmp0UuW7kluZ4VM0wZbcsoFinshgdUs3aSC4ojyJqdH3zILh1-hbUp-khBvEMwbT9Rknn0VdC5ixOBPJSqPkzZJpfym_9QmPV-CQZFVa_wPKfkTxRx6kiylTwN2Z9Uc0YaP8OkRk6vk_h-MByFBrAoY65YlBfFZwbDvh6Ttozw5sgNcJvMLt8qnsmXN7kKgsx1aqdhOnWNyCv2LOTyWIsATrpn9kn0ahE3GvdzFJQQhD_gU3hyGWQZ3F9fElXsVWoLGxEiSNiLMxryBKSxtyJJ0LwtnIAxq29oslEUatpcW5VuUExFOhiIf3fKA0vJDB-9ouuGXoaPILzs8opbOYnoRR61jdaEu-rpoBXDyucUsIrgykB7Il9obU_X2gI6UDcN1A2X6VNpQ7zOgksPj3adcNEXlsMrc26wmmgPmxRa6o4O1C-RB1OyB_cZsF8deMer-2v4WqR&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019873&tid=82&gprice=lh00sxrC6lx5lAarH81pNxaKYcuIBIC1c-VcbOO5bBQ&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCDvgIT3wCaoaYF_GfkPIPzIya2AKltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTOAU_QFzfzzyOBwuHYo6ppZ_e0vYpLYuGumo_3eq2qnxWSK8M-TNtGN9gnAlT5wVHrTqEBeogrNyXfaf5-83YvSA3xUAVZ0p_QxgC8qSUDinheUiIn7KqZ748T5enEWweAOVcfwEDjIhwXKRakmiVii663--_2xXu6GOsL69h8RuRdfVKssUnWfNZB7oSXaEMjXqwjJVQvFJOjCSs6MtISW71QjA3XmBMfAlc8wxhI30IR_9nSHbmO3Mc0czsh4QyPdrjIo6S2otgzgk1xufwTgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljV3MjqxrKUA_oLAggBgAwBqg0CVVPqDRMIlYPJ6saylAMV8Q9ECB1MhgYriA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwnvp8ZLB7DNQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_3UerQgRzmU-4whVzAiIqDjcd6lhw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=1d98d55fe090a4efe62b2724d12c4e76&acid=30919&data=NZyj8pq5raojQzI3i0JA4ynZlcFCeqTGDd0KOI2Tp14TJhgpMcICKh_qm_IO5GvMFArQeAvvpKvDfVlnnLr4ziyvqgQY-gULo8gPRcWdqMXiPcmzPXU-ntcIWBzEPhhLbEnUc_WI8HQamnkhPhq0V3v2D9eOmXxQxBT6zA47Y9OyT2rDiabLx8Lc82pC86uPuLoiPJ_DBFEjjcfOP7J82Rrrj7ZSQAjKsBgbivcjH4_TdhouGl-cqcf9r3ZdHB6kfv9fmzakw-TDpIb7N4GVlC0XKFfsM4vyqWPOH3jQMa8kbdxawNtVyoAFkVdSJPRBfttt99HNM7JS4upSmPfqQojU3cPAzKycclH0tKEwtPwWtSN2mKgcZO7IYcbmR8O0t-0Lvmff0-tr9xLQddqkMviIw_rps1Js80ix5vuDxznt5736csjjsrCQbpJWDiibu85GMQx5Wjx48evm_OaETSbx8cQ1CHV1XYNTi7qcc_0VIf62UMy1QskEZGKKF3PjDOqc_uvljQurHiinivivP0RSoVRWzzpZymEZSgOnUnKdlLy0-y1vYwsQHF7qrFrgAFJAP5DmKop8fly5x7t6tyZd-dg0IisiNz3yevb-j1Ofgplr_2mdcmLvt1P9Ok4nWkgr1_3GV4VH0gWuKvmqMs2n2mBqJcIGfAv48WgHbQdwnQq8YgCFkIsC2ril1mp362pnHZAUZOSnC3I8VkOG38YbCRB5D9dOCHNlYRwy49JltDvSKorM6QMLTppOVPktP8iUriODZomFbDB8ALYHQNGzgMgYOOGWlXfhx0VYCADJkdMxVl9ZPVt8AUdZ9a3BiPkWHz6-Br7GM37LdqBD8_ZgBawbrq_67hz_NKAI_FJ2kySY5LhiANW1xXKRjBPLEZubqlldktWESH24QoU_ScH1-9UB7inmbuNOZmyl4LOLO8A_Hmp-hhJmYlFc63nG7puF4N4FmuW5NaVRuFKkcBTxWjHwPZFKu2WSRXyxsO3cwKmyWygHflCjfk0FhCHnJ1WI8eGLwdQNNON6IT5RzWPtFQZ4lBJwMcoYwd-D7qWUIlQD7-GJObLkYcnjrYpaCYs0RXbPhl2FhcCtUeb0U9PMVfccx-iuGx7KnLciYAmZzFLJxqPEWQk8-QO9zFPnz8ln8-3nUabU04ZWFuHlucxmCNxNXfkEg_LzNmdTSowU0fa5I_ZBW9Msrw7u7NNWQBsYQf4La42Vxz765I21nC7rjuHRQSDRLdEHPVAvIqTk3xz3QvoQSBOa-zHXBSkVucVA4sJAyk9iMbJ9cP7mz9IxPi0u-O47pYcAKmMQSKJyhW1Jivv4QxZDOGKaxjB1ti_Ndr_3vvFiEESei3ycboawzF6GXZfADAcGYeljk40iBwsX0Rwrv8SOcHUwtTYdx7NYEnQCfJkdrXJxHlUdNjmTSHeE4MbFIw8-y9rvcPgDSyv85s5V4z91cO1rCzPZAoB1UTcSNK6oITA-Ava00QwCdlgP8aXN_36QVrYf4ib6xVEp31zADMkW4USMcKikqs-0i1jbivUbXURf1RVDKoEFEWnh-zsBhirwb43JUclMoBIwcRjh5IHxWMN2lUGnwk-PHWPW_7dpRZOpqprYUVaj8q4Yasy5tQq6CPLcSX5lDfXmNqJohKsieAWv4X93u2IC45OrV7i8whD8hflw9Z81m4YlWN-yTF7hAueR_ObkZmQC3VKeaN2-kw57nMllcjLQvqRi5MfoVBrV8WHdTg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019873&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQbmlUHrYJ4z767tGN45TCQy-7x-HsPAgRCAV5Ysgi0FjPdQ0yMMeOVLYwnp3EfRjFLbon3LYhEvTKiC3w_gJtGbLva_g)

On success, **getifaddrs** () returns zero; on error, -1 is returned, and *errno* is set appropriately.

## Errors

**getifaddrs** () may fail and set *errno* for any of the errors specified for **[socket](https://linux.die.net/man/2/socket)** (2), **[bind](https://linux.die.net/man/2/bind)** (2), **[getsockname](https://linux.die.net/man/2/getsockname)** (2), **[recvmsg](https://linux.die.net/man/2/recvmsg)** (2), **[sendto](https://linux.die.net/man/2/sendto)** (2), **[malloc](https://linux.die.net/man/3/malloc)** (3), or **[realloc](https://linux.die.net/man/3/realloc)** (3).

## Versions

The **getifaddrs** () function first appeared in glibc 2.3, but before glibc 2.3.3, the implementation only supported IPv4 addresses; IPv6 support was added in glibc 2.3.3. Support of address families other than IPv4 is only available on kernels that support netlink.

## Conforming To

Not in POSIX.1-2001. This function first appeared in BSDi and is present on the BSD systems, but with slightly different semantics documented-returning one entry per interface, not per address. This means *ifa_addr* and other fields can actually be NULL if the interface has no address, and no link-level address is returned if the interface has an IP address assigned. Also, the way of choosing either *ifa_broadaddr* or *ifa_dstaddr* differs on various systems.

## Notes

The addresses returned on Linux will usually be the IPv4 and IPv6 addresses assigned to the interface, but also one **AF_PACKET** address per interface containing lower-level details about the interface and its physical layer. In this case, the *ifa_data* field may contain a pointer to a *struct rtnl_link_stats* , defined in *<[linux/if_link.h](https://linux.die.net/include/linux/if_link.h)>* (in Linux 2.4 and earlier, *struct net_device_stats* , defined in *<[linux/netdevice.h](https://linux.die.net/include/linux/netdevice.h)>* ), which contains various interface attributes and statistics.

## Example

The program below demonstrates the use of **getifaddrs** (), **freeifaddrs** (), and **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3). Here is what we see when running this program on one system:

: 
  ```
  $  ./a.out
   lo      address family: 17 (AF_PACKET)
  eth0    address family: 17 (AF_PACKET)
  lo      address family: 2 (AF_INET)
          address: <127.0.0.1>
  eth0    address family: 2 (AF_INET)
          address: <10.1.1.4>
  lo      address family: 10 (AF_INET6)
          address: <::1>
  eth0    address family: 10 (AF_INET6)
          address: <fe80::2d0:59ff:feda:eb51%eth0>
  ```

**Program source**

```
#include <arpa/inet.h>
#include <sys/socket.h>
#include <netdb.h>
#include <ifaddrs.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int
main(int argc, char *argv[])
{
    struct ifaddrs *ifaddr, *ifa;
    int family, s;
    char host[NI_MAXHOST];

   if (getifaddrs(&ifaddr) == -1) {
        perror("getifaddrs");
        exit(EXIT_FAILURE);
    }

   /* Walk through linked list, maintaining head pointer so we
       can free list later */

   for (ifa = ifaddr; ifa != NULL; ifa = ifa->ifa_next) {
        if (ifa->ifa_addr == NULL)
            continue;

       family = ifa->ifa_addr->sa_family;

       /* Display interface name and family (including symbolic
           form of the latter for the common families) */

       printf("%s  address family: %d%s\n",
                ifa->ifa_name, family,
                (family == AF_PACKET) ? " (AF_PACKET)" :
                (family == AF_INET) ?   " (AF_INET)" :
                (family == AF_INET6) ?  " (AF_INET6)" : "");

       /* For an AF_INET* interface address, display the address */

       if (family == AF_INET || family == AF_INET6) {
            s = getnameinfo(ifa->ifa_addr,
                    (family == AF_INET) ? sizeof(struct sockaddr_in) :
                                          sizeof(struct sockaddr_in6),
                    host, NI_MAXHOST, NULL, 0, NI_NUMERICHOST);
            if (s != 0) {
                printf("getnameinfo() failed: %s\n",  gai_strerror (s));
                exit(EXIT_FAILURE);
            }
            printf("\taddress: <%s>\n", host);
        }
    }

   freeifaddrs(ifaddr);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[bind](https://linux.die.net/man/2/bind)** (2), **[getsockname](https://linux.die.net/man/2/getsockname)** (2), **[socket](https://linux.die.net/man/2/socket)** (2), **[packet](https://linux.die.net/man/7/packet)** (7), **[ifconfig](https://linux.die.net/man/8/ifconfig)** (8)

## Referenced By

**[aria2c](https://linux.die.net/man/1/aria2c)** (1), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[if_nametoindex](https://linux.die.net/man/3/if_nametoindex)** (3)