---
title: ether_ntohost(3) - Linux man page
source: "https://linux.die.net/man/3/ether_ntohost"
---

# ether_ntohost(3) - Linux man page

## Name

ether_aton, ether_ntoa, ether_ntohost, ether_hostton, ether_line, ether_ntoa_r, ether_aton_r - Ethernet address manipulation routines

## Synopsis

```
#include <netinet/ether.h>

char *ether_ntoa(const struct ether_addr *  addr  );

struct ether_addr *ether_aton(const char *  asc  );

int ether_ntohost(char *  hostname  , const struct ether_addr *  addr  );

int ether_hostton(const char *  hostname  , struct ether_addr *  addr  );

int ether_line(const char *  line  , struct ether_addr *  addr  ,
               char *  hostname  );

 /* GNU extensions */
 char *ether_ntoa_r(const struct ether_addr *  addr  , char *  buf  );

struct ether_addr *ether_aton_r(const char *  asc  ,
                                struct ether_addr *  addr  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://res.oa.opera.com/i/2026/4/24/15022475308864.png) ![](https://t-odx.op-mobile.opera.com/billing?a=a13457996252416&adomain=amazon.co.jp&b=linux.die.net&bf=1&bl=1&cc=JP&ch=GOOGLE&cid=a13457996252416&clket=L3&cm=2&crid=m15022477320704&crm=dff71c0cb61b&ct=&dbbf=0.900&dbid=000e0dc0447c7476a382&dbt=1&dic=1&dm=GOOGLE&dpcid=axmjp-22&dpl=1&drid=000e0dc0447c7476a382&dvt=DESKTOP&ep=ep8314440202304&ext=sCb7zPfYhzumkO7N_Kj6_lKeobRcqrZ2ekPK2vxQZg6Kcteqv1Hxlh-XRN1u3lY1QHPPuGzhqLRVfzJB4gKCtEXBY5gCdsUY6g_HyWDlZYc8_ut-89ZMQjDQZJtpzEXeIMm1IGYdGCzsOrPkfVSXVRYOTZ0n2ZkYroOpcejOvhCKp_5Skpy4GX4ijWP_IIqvr8ayHVPsPALgoQq82XLddOOMHmuI8RhE8Vi1cgyW9zvFvYwHhycbOBDK5fkW0b07_cw_uOJXoe8yIJgPXCyc60hVrHBV0bjRfqc8gI3EKUo%3D&extchk=2707fe9c&iabCat=IAB22&impr_dl=1778542354755&iv=1&lang=en&m=m15022477320704&mbi=m20_f125&msz=336x280&od=1&ot=WINDOWS&ov=10&pic=1&pt=1&pubId=pub8314431288000&rb=Chrome&rbv=133.0.0.0&rf=1&rip=158.51.110.0&s=s9907021516928&sap=1&sc=3&schp=1-3&se=000e0dc0447c7476a382&siid=1&spid=166ebbe8b26bc4&srid=6162e3e1-ee1b-4b09-af67-f8577fce8136&ss=2&stid=624377385&tscid=c87cd0fa720c9cfe&u=a6a50027265026aa&urf=1&va=a13257978211968&vm=m13257978212160&ac=USD&ap=0.010214805)![](https://tk.mosspf.net/adx/tracking?d=eyJkYXRlX3RpbWUiOiIyMDI2LTA1LTEyIDA2OjMyOjM0IiwidGltZSI6MTc3ODUzODc1NCwicHVibGlzaGVyX2lkIjoyMDQyMiwiZm9ybWF0IjoyLCJwbF9pZF9pbnQiOjU1Mzg5NiwiYXBwX2lkX2ludCI6MTAzMzEyLCJwbF9pZCI6ImI2NmViYmZmNzY3ZjhiIiwiYXBwX2lkIjoiYTY2ZWJiZmQyN2IxYTYiLCJwbGF0Zm9ybSI6MSwicmVxdWVzdF9pZCI6IlBGUkl4Q3FWOVBBLUFwclltejAwY2ciLCJvZmZlcl9maXJtX2lkIjo2NiwiYWR4X2FwaSI6MSwiYWR4X2FwaV9iaWRfZmxvb3IiOjAuMDA3NjQ5LCJ0cmFmZmljX3R5cGUiOjIsImNsaWVudF9pcCI6IjE1OC41MS4xMTAuMCIsImdlb19zaG9ydCI6IkpQIiwidWEiOiJNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBBcHBsZVdlYktpdC81MzcuMzYgKEtIVE1MLCBsaWtlIEdlY2tvKSBDaHJvbWUvMTMzLjAuMC4wIFNhZmFyaS81MzcuMzYiLCJydGJfYWRfdHlwZSI6IjIiLCJydGJfcG9zIjoxLCJydGJfYWRfdHlwZV9zIjoiMiIsInJ0Yl9pbXBfc2l6ZSI6MSwiaXNfY3R2IjoyLCJkZXZpY2V0eXBlIjoyLCJsYW5ndWFnZSI6ImVuIiwiaXNwIjo3LCJjdXN0b21fcmVxdWVzdF9pZCI6IjYxNjJlM2UxLWVlMWItNGIwOS1hZjY3LWY4NTc3ZmNlODEzNiIsInJ0Yl9yZXF1ZXN0X2lkIjoiUEZSSXhDcVY5UEEtQXByWW16MDBjZyIsIm1hc3Rlcl90eXBlIjoyLCJzY2hhaW5fY29tcGxldGUiOjEsInNjaGFpbl9hY3R1YWxfY291bnQiOjEsInNjaGFpbl9ub2RlMV9hc2kiOiJnb29nbGUuY29tIiwiZGlzcGxheW1hbmFnZXIiOiJHT09HTEUiLCJ0Y3IiOnsiZGVtYW5kX3BsX3J1bGVfaWQiOjYxOTd9LCJ2aWRlb190eXBlIjo5OSwiYmlkX3RzIjoxNzc4NTM4NzU0LCJzZXJ2ZXJfY2xvdWQiOiJsaW5vZGUiLCJzZXJ2ZXJfcmVnaW9uIjoic2ciLCJ0cmFmZmljX3R5cGVfc2l0ZSI6MiwiY29uc2VudF90eXBlIjoiMiIsImRzcF9pZCI6NTIsImJpZF9pZCI6IjAwMGUwZGMwNDQ3Yzc0NzZhMzgyIiwib2lkIjoiNTJfMl9jcl9tMTUwMjI0NzczMjA3MDQiLCJjX2lkIjoibTE1MDIyNDc3MzIwNzA0IiwidmVyIjoib3V0U2VhQXBpIiwiZHNwX2N1cnJlbmN5IjoiVVNEIiwiY3VycmVuY3lfcmF0ZSI6MSwicmV2ZW51ZV9jdXRfcmF0ZSI6MC4xNSwicGtnIjoiYW1hem9uLmNvLmpwIiwiYWRvbWFpbiI6ImFtYXpvbi5jby5qcCIsIm9yaWdpbmFsX3ByaWNlX3N0ciI6InQyWHRxZzlMOWktQ1dzNUEzT0JqZlZLNHUyS0NjU0hBeXNfZlVqaUtYdFE9IiwiZGlzY291bnRfdXNkX3ByaWNlX3N0ciI6IllXcUIwY1JSQWJCTll5UEVRWHlJU2xKSVFBV2MxenUwa25tVV82NkNDYUU9IiwiZHNwX3BsYWNlbWVudCI6IjYyNDM3NzM4NSIsInF1ZXJ5X3RpbWUiOjI2NCwidG1heCI6MzIwLCJibGFja19hZF90eXBlIjoiOSIsIlR5cGUiOiJhZHhJbXAiLCJleHBpcmUiOjE4MCwiY2FtcGFpZ25faWQiOiJhMTM0NTc5OTYyNTI0MTYiLCJiaWRmbG9vciI6MC4wMDg5OTg4MjM1Mjk0MTE3NjYsImRzcF9yZXFfd19oIjoiMzM2KjI4MCIsImRzcF9yZXNfd19oIjoiMzM2KjI4MCIsImZsb3dfd19oIjoiMzM2KjI4MCIsImh0dHBfc3RhdHVzX2NvZGUiOjIwMCwiZmxvd192YXJfd19oIjoiMCowIiwidXNkX2NueSI6Ni43OTQ4fQ==&auction_price=agJZAgAGdJ4CTPnYADmt11Tkra6nWCMmdehvuw&pixalate_mark=0&doubleverify_mark=0)

**ether_aton** () converts the 48-bit Ethernet host address *asc* from the standard hex-digits-and-colons notation into binary data in network byte order and returns a pointer to it in a statically allocated buffer, which subsequent calls will overwrite. **ether_aton** () returns NULL if the address is invalid.

The **ether_ntoa** () function converts the Ethernet host address *addr* given in network byte order to a string in standard hex-digits-and-colons notation, omitting leading zeros. The string is returned in a statically allocated buffer, which subsequent calls will overwrite.

The **ether_ntohost** () function maps an Ethernet address to the corresponding hostname in */etc/ethers* and returns nonzero if it cannot be found.

The **ether_hostton** () function maps a hostname to the corresponding Ethernet address in */etc/ethers* and returns nonzero if it cannot be found.

The **ether_line** () function parses a line in */etc/ethers* format (ethernet address followed by whitespace followed by hostname; '#' introduces a comment) and returns an address and hostname pair, or nonzero if it cannot be parsed. The buffer pointed to by *hostname* must be sufficiently long, for example, have the same length as *line* .

The functions **ether_ntoa_r** () and **ether_aton_r** () are reentrant thread-safe versions of **ether_ntoa** () and **ether_aton** () respectively, and do not use static buffers.

The structure *ether_addr* is defined in *<[net/ethernet.h](https://linux.die.net/include/net/ethernet.h)>* as:

: 
  ```
  struct ether_addr {
      uint8_t ether_addr_octet[6];
  }
  ```

## Conforming To

4.3BSD, SunOS.

## Bugs

The glibc 2.2.5 implementation of **ether_line** () is broken.

## See Also

**[ethers](https://linux.die.net/man/5/ethers)** (5)