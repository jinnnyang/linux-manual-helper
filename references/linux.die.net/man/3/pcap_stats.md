---
title: "pcap_stats(3): capture statistics - Linux man pagetemu"
source: "https://linux.die.net/man/3/pcap_stats"
---

# pcap_stats(3) - Linux man page

## Name

pcap_stats - get capture statistics

## Synopsis

```
#include <pcap/pcap.h>
int pcap_stats(pcap_t *p, struct pcap_stat *ps);
```

## Description

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/2f0d1359-8ffd-4c5a-8eb4-96a666f7e593.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/2f0d1359-8ffd-4c5a-8eb4-96a666f7e593.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) **pcap_stats()** fills in the **struct pcap_stat** pointed to by its second argument. The values represent packet statistics from the start of the run to the time of the call.

**pcap_stats()** is supported only on live captures, not on ''savefiles''; no statistics are stored in ''savefiles'', so no statistics are available when reading from a ''savefile''.

A **struct pcap_stat** has the following members:

> **ps_recv**
> : number of packets received;
> 
> **ps_drop**
> : number of packets dropped because there was no room in the operating system's buffer when they arrived, because packets weren't being read fast enough;
> 
> **ps_ifdrop**
> : number of packets dropped by the network interface or its driver.

The statistics do not behave the same way on all platforms. **ps_recv** might count packets whether they passed any filter set with ***pcap_setfilter** (3PCAP)* or not, or it might count only packets that pass the filter. It also might, or might not, count packets dropped because there was no room in the operating system's buffer when they arrived. **ps_drop** is not available on all platforms; it is zero on platforms where it's not available. If packet filtering is done in libpcap, rather than in the operating system, it would count packets that don't pass the filter. Both **ps_recv** and **ps_drop** might, or might not, count packets not yet read from the operating system and thus not yet seen by the application. **ps_ifdrop** might, or might not, be implemented; if it's zero, that might mean that no packets were dropped by the interface, or it might mean that the statistic is unavailable, so it should not be treated as an indication that the interface did not drop any packets.

## Return Value

**pcap_stats()** returns 0 on success and returns -1 if there is an error or if *p* doesn't support packet statistics. If -1 is returned, **pcap_geterr()** or **pcap_perror()** may be called with *p* as an argument to fetch or display the error text.

## See Also

***pcap** (3PCAP)* , ***pcap_geterr** (3PCAP)*