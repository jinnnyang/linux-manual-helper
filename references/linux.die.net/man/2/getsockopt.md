---
title: "getsockopt(2): get/set options on sockets - Linux man page"
source: "https://linux.die.net/man/2/getsockopt"
---

# getsockopt(2) - Linux man page

## Name

getsockopt, setsockopt - get and set options on sockets

## Synopsis

```
#include <sys/types.h>          /* See NOTES */
#include <sys/socket.h>
int getsockopt(int sockfd, int level, int optname,               void *optval,
socklen_t *optlen);int setsockopt(int sockfd, int level, int optname,
             const void *optval, socklen_t optlen);
```

## Description

**getsockopt** () and **setsockopt** () manipulate options for the socket referred to by the file descriptor *sockfd* . Options may exist at multiple protocol levels; they are always present at the uppermost socket level.

When manipulating socket options, the level at which the option resides and the name of the option must be specified. To manipulate options at the sockets API level, *level* is specified as **SOL_SOCKET** . To manipulate options at any other level the protocol number of the appropriate protocol controlling the option is supplied. For example, to indicate that an option is to be interpreted by the **TCP** protocol, *level* should be set to the protocol number of **TCP** ; see ***[getprotoent](https://linux.die.net/man/3/getprotoent)** (3)* .

The arguments *optval* and *optlen* are used to access option values for **setsockopt** (). For **getsockopt** () they identify a buffer in which the value for the requested **option** (s) are to be returned. For **getsockopt** (), *optlen* is a value-result argument, initially containing the size of the buffer pointed to by *optval* , and modified on return to indicate the actual size of the value returned. If no option value is to be supplied or returned, *optval* may be NULL.

*Optname* and any specified options are passed uninterpreted to the appropriate protocol module for interpretation. The include file *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* contains definitions for socket level options, described below. Options at other protocol levels vary in format and name; consult the appropriate entries in section 4 of the manual.

Most socket-level options utilize an *int* argument for *optval* . For **setsockopt** (), the argument should be nonzero to enable a boolean option, or zero if the option is to be disabled.

For a description of the available socket options see ***[socket](https://linux.die.net/man/7/socket)** (7)* and the appropriate protocol man pages.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: The argument *sockfd* is not a valid descriptor.

**EFAULT**
: The address pointed to by *optval* is not in a valid part of the process address space. For **getsockopt** (), this error may also be returned if *optlen* is not in a valid part of the process address space.

**EINVAL**
: *optlen* invalid in **setsockopt** (). In some cases this error can also occur for an invalid value in *optval* (e.g., for the **IP_ADD_MEMBERSHIP** option described in ***[ip](https://linux.die.net/man/7/ip)** (7)* ).

**ENOPROTOOPT**
: The option is unknown at the level indicated.

**ENOTSOCK**
: The argument *sockfd* is a file, not a socket.

## Conforming to

SVr4, 4.4BSD (these system calls first appeared in 4.2BSD), POSIX.1-2001.

## Notes

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

The *optlen* argument of **getsockopt** () and **setsockopt** () is in reality an *int [*]* (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also ***[accept](https://linux.die.net/man/2/accept)** (2)* .

## Bugs

Several of the socket options should be handled at lower levels of the system.

## See Also

***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[getprotoent](https://linux.die.net/man/3/getprotoent)** (3)* , ***[protocols](https://linux.die.net/man/5/protocols)** (5)* , ***[socket](https://linux.die.net/man/7/socket)** (7)* , ***[tcp](https://linux.die.net/man/7/tcp)** (7)* , ***[unix](https://linux.die.net/man/7/unix)** (7)*

## Referenced By

**[connect](https://linux.die.net/man/2/connect)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_getsockopt](https://linux.die.net/man/3/explain_getsockopt)** (3), **[explain_getsockopt_or_die](https://linux.die.net/man/3/explain_getsockopt_or_die)** (3), **[getpeereid](https://linux.die.net/man/3/getpeereid)** (3), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[ipv6](https://linux.die.net/man/7/ipv6)** (7), **[irda](https://linux.die.net/man/7/irda)** (7), **[raw](https://linux.die.net/man/7/raw)** (7), **[rds](https://linux.die.net/man/7/rds)** (7), **[recv](https://linux.die.net/man/2/recv)** (2), **[sctp](https://linux.die.net/man/7/sctp)** (7), **[sctp_connectx](https://linux.die.net/man/3/sctp_connectx)** (3), **[send](https://linux.die.net/man/2/send)** (2), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[udp](https://linux.die.net/man/7/udp)** (7), **[udplite](https://linux.die.net/man/7/udplite)** (7), **[x25](https://linux.die.net/man/7/x25)** (7) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cq-IvXMQBas-jKJ3GgeAPt-G8WajK3YKHAcnJxoPeFaGm-PPQHRABIIeJ9QFgiYvEhPQToAHss_LAAcgBAqgDAcgDyQSqBNoBT9BBdlB8xgKVHXbNMIcXlmgQnfTRjt8xSA7iv9lNPppctIunAz8vm75WwiJFcdtC-kBZa4q5UwVAxc_PbvaAR5T_RXyzc3TDzWAVeLl1YPHbUm9vb_jU8sr-LZcDMcOS5d0Q_zMSfpAJ7R8OAIp3QqQ2I26EALilk7YlRvscXHjFlu5B8gHZmcGp6xrjICLdSLXe2hMEMp4tJM865yybx68auWdUQWV67jtdUHDJIHnH977OJoNCDc67swLO2PuzCtybK3vpcQI0y0ICbIJKP_H5LagyzCQOelHABITp5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljPp_qzl7GUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjGxfuzl7GUAxUdYwAGHbcwLwvwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAAUNX2QBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIz8H7s5exlAMVHWMABh23MC8LEAEYASAAEgJ8PPD_BwE&num=1&cid=CAQS9QEABaugfeKmA6MzfPhuNFRbZaUFL9kzbix5TNv9qjXCQ_nWoqs2IKLqzJkBTCyH1t9eR0vN_aLsrbc2jcyhk0ouLXrT-dxhCL2awg1qyF7wKTs3hgMrEoo-p2mBJ5ssasTNMbEjQ-0XBe1J8JB-qM_tjX5Td8DjJmu4RzlNsuVhkL_yQUof7w2AyvpiEJ8JAPf8se17i4ccd75wMBB3Gh4xP-vnZP5LDdoeJUlutHEt9X85uH2SRiSf3wRgiIMdoW6JHl0ag63sXasFEHDMZrCentxz1PpPJwARZIvs7dxUwkWLqH6uVYqYlotn0OC8QGofCV2_jhgB&sig=AOD64_23M3br3j7c-FP3JBL41J-v57snTQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269380%26utm_campaign%3D23535535876%26utm_content%3D803330623641%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIz8H7s5exlAMVHWMABh23MC8LEAEYASAAEgJ8PPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXs8U_cM3JJmOJlIXe00t_ExWcSph441AEuY4Axw-0MHEp0BJ1YYrWrNGYUBg6kvcj_sKltR3irA0QWEJHSsfUd_Y5_HAF_QrhWAjP-bMIQly2GubhyASOgYKx8JK6PXAOH6Xbslf6k8rBtKAtvwCmagP1w8ru13MLo8dJfJCIOx6lbc_4E2qaRm4hmN3v8_HXd2XGm5_Qh-0unUGE2TJei0vyctGNqi07M0_BKgYougFanbhm2VqpgJ1Tz-cxyThZZKTp99D-1tgM8mYqrAQf-ZWsyI8IyKgwSxE4SNJlRBt7io3UGyCU9ym6n1fA41Jd0VuXvf4GQltpK54GpEocwNgzzuExL-oX7-WvyPWO6j2RSz8DwMdwFdrCkZXidXyUcRKN9BjW7Gom9744fJFSM4U6DDksgABJnA7NR5IXt8osxAYpUEoph4yfQjXqDcK-cmZ3Poh2CP3EamMiVWX6of_CEOiUPseNhsjxOU1VbMlm-2m-hvuKvOtbpb8Vq9_DVnB_M4WQjK1BZMYHN2TszONgkbxManeriVaUSsCZW_YsqzZie1u9vrjtQd9_vCjZKS1kNxD2-bFmTA63gdpTarCkcnNR2x9BSJ2nkhTDY9lZFNR5pc6FiACdtOuUVvImZwSllHZpbCz0fG1_n-Iwk5EoWWo5GfyfXdhowEhPDrSbZYtb1M0_Ax2m-SYgm8pLILdvLoEWocbGsst_00PDaP-NBEPj6w9B2EzWqyJ2iHb5vHGP2yKzFGygFSlhr98f5kgR6noEHFPc14TXaMwMnHEsahVkszgU-GFWZZtJDkJzbzQqHhZgf3wUBCli-eOAwyrmlKGtjSSB18WWP3VUtSmKS6xwUsYVaFSMm-dukrCIvruotf-fspgYbRMbkka84WlCkpz27Cv4eIK5PSUgrlISkv-xzr_3btPCdT2YvTMqdCKT03YwnbFKZtt_d0edOPxpwoGKTVcn8a7dXIpLNgy3m8jyeVgC30ThisifYNXJ7N5RupMaGMWCa6bwp22n4NlKq1WPwAagVknV5967GI9tYLOJXnQBXbr0c9icM-R4dlwyVd6kIdCsAu8CzOt0R52Zjn7XiV1SSCLwlLFBGuXTRrq5YFdumiDnREaLdjulksR217t-aTgKYTQxnRGxgvFvek5kXXJKyCpKq_oug78k0F9JBhSny2wa5ycy6PjLUUOMaO8EkXyWBKBV8HjsYe1B3ylkZdw4xB6mw0EQgOFamgcA3XfBZLYHJRgubr8yW5zQ2rKTvHu4eo3zUYCFpXRulaQ6PwKXUkznDxDFZ1ZniY-GQG3Bxgb85STN8DpBxGsbZukM_i9j4-6W-2NTu03YgVfmhBKQ2C30pZiVgGADVnpcf0PI-GAAfv7RVQGFuM2r93YrJrA0c1IKIg0G-McLDCBkMjBXH0vtn3SBqlWAKkFZngIzrhVzXg6Tt2rKDkEdQ9rJsJm7PIwa06TjFMSrsOcsaRlW6eha4khAnxkfmDJGd0u-NvhDmRJVcApADtIwX9nv6vkQhyYHOjWzkiB6cHR5pO5ULzg9SU-4IwuUKBlamFaVqXA5RN4zHGmlupBpxOgCAU786m7auwWjtEBCAS-i970wXwFrZmWCOHp1e4sCmxVsYKi-qKRisEvFIVJvL1ii_KoKVSy9jf6hbWD32eXZtrRdOEuRblmXCs1SGxuOmkC_WADRzUhi9W_-zz9ZBDuOl1ew1WuYWQCNq_pDAIIuH0lAPOAMJ7_CSrZdr-Za4OG0YwaR4xasoYTnDtiDC0Xa-lheO6urVh1w5e2sPqPZgQbNFATOAToKlQlcp0i6DYzHgiobMKsYfmmG3HQUM6R0WkKbsq0tJpjfF1SlgqiXYKUo7g35WieoiThZbWjuBcnUApcfKOI-_eth3Ulwr6ZbQR_-e8MUjIFQpLVaZvz_w-vk_XY2NKunsYSwGci3QnNecunF8eGDUgOaiNtcu1qhBmHyC1HbkcDWC-lEZ9sJdm9n-v8AiGIqxQUKsN2QrOfRaaqsUhrvncFnIizfVZC5s10hqjPPrxVmm66ARLb1DJd6TlMLTBAobwdC0jHkMjYpdh-howdkfsytzrGyLRwKW32HaRDSOa5y1mB7ytCP-7d8wjLcJmDO939JtfMccxLc01GqKiQWfRs2eS1eZIKwCpdIiu8iv880C1mBA9-4A496533VAqRiEVK7MF0errYbadHGP2s6pUdNQE7xfimql7g70thYMeGq5c8yi9-Mnzg705PvdouPnXDq67tG28zu3xeha9m7NiInOL8tFAagn-cETfiTsZBVO1fhJZzshtris9tI7XPSL3xUY7kTyhkbJbKGAppHO3G0qyUe2vxX_08JhEAnViVGYcYnZsyoKzqwZOmqQKursWIBtbPD9zhD2jkQip_W97JUQLTF7msc9Pq-Jfdj6dgAUR6_TAYvj&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRNRWpcUiHOj-bPM5XbstG2U5K1yipW_lc1ZkHAy1CpnKAE8BMnMEqR2QAvgIeXRaKWTOE-9y7Y08BXcYy5byQEQsOLXw)