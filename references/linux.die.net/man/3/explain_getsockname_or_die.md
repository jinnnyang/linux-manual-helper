---
title: explain_getsockname_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getsockname_or_die"
---

# explain_getsockname_or_die(3) - Linux man page

## Name

explain_getsockname_or_die - get socket name and report errors

## Synopsis

#include <libexplain/getsockname.h>  
void explain_getsockname_or_die(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size);

## Description

The **explain_getsockname_or_die** function is used to call the **[getsockname](https://linux.die.net/man/2/getsockname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_getsockname](https://linux.die.net/man/3/explain_getsockname)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  struct sockaddr sock_addr;
  socklen_t sock_addr_size = sizeof(sock_addr);
  explain_getsockname_or_die(fildes, &sock_addr, &sock_addr_size);
  ```

*fildes*

The fildes, exactly as to be passed to the **[getsockname](https://linux.die.net/man/2/getsockname)** (2) system call.
*sock_addr*
: The sock_addr, exactly as to be passed to the **[getsockname](https://linux.die.net/man/2/getsockname)** (2) system call.

*sock_addr_size*
: The sock_addr_size, exactly as to be passed to the **[getsockname](https://linux.die.net/man/2/getsockname)** (2) system call.

Returns:
: This function only returns on success, see **getsockaddr** (1) for more information. On failure, prints an explanation and exits.

## See Also

**[getsockname](https://linux.die.net/man/2/getsockname)** (2)

: get socket name

**[explain_getsockname](https://linux.die.net/man/3/explain_getsockname)** (3)
: explain **[getsockname](https://linux.die.net/man/2/getsockname)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWQrGMGqzrInM0wFIpl7mVQG-tE9_CNK4Fo1TWcM7wixBRIg0hQj62rSDxKCxT0dLgwNqM16P9M9bM6JCmwlAANNMm_spmoSuwIuvmusBOrQm50Vl3eksVPBTs2YyhAeB9QQ4OLgfsoR-fI5_4oulhkjQUk4p---5U0CuGJtqD4JJ1e6NsNk58ysiZ57cOqooJdi5rg05n-aMk0eztyHL1Se9KS-nB7xzcsLWLAnx6gAcPID7Kx4PZ3sp2oSzVeKKB49vYZFr7M2O2a9XtB1cBUncfg1eA9MlgCTFrWAx36H5UrkYq28b2jbtYiUIAAXQ8AJC08cudFGRgdoVqf6FWFSXEKMpTLDn1AdJtVm8HKdKrnwHgOjY4Gn-jTlQNXosXX5a9oxBHv6I87LiGSYea9O3n3FC7Oh2YGmY0tYMw9Se2XWJOlwkRWSypsH8MbbkRtMQ-94P6We2iZQDuOy55nJQlv4hA917FgFtP-iG8vffT5ixU6IpKbThn_blK3i2826fEl-TEpJksaq2Cpu30MbOD_LD4sMS-Ow2tLawF-pTUiW0eRbmILQnLilrSUMLzMCRWu40W3bNua4x7zT7wGCyDgnAi76BLV6bijHUz7BQglDsqy7lWiePMdBkixuW2xM6JELJ5K4iToJlbeYTMEH9bKwcGxa0Ph8m38CGTNDh2mru0BIpUTxyFbaBjqHOXSVq3lVBuF_Ca9mosyEMsJO0yoXQYKirLVvBAc0jEzBTl6JFqLjFSmMuLrHtunP0pyBeA70T2Kdt6TwxXkoMtVBOo_MXLVyrC2i0_ASbp0DZWN4zpZ_DDY5edbgSzjztZQ9ZaY7Dtr4KmHhKRXJlJHJynk1g1R5cURa2WsNrirRdzBFDtQmEf3ENjQoEWECBkKpWg78A9X1sUBb6Pzj5hguDMyrfAP6FuC3a6g6PRzI2gqfWwJNnWx9-AEwJPEssfWZX9LWL53wOVjpXI_-NuPp-AEahPeb_yj6YPfXSapWP7Adc90GSzmI3LMBhdZ-pTOuEO3Y9eP6lryShyROEF690GdoC2_vvzL8vI75auTg97dOfO-rBoetTpoP1LkMBKQHdDMDHvbo8PfJ8TfGA7S7abN_Cqo8L1AuGljAKqUpN52_FHDNKQDQwpqxEIeOW7EhBSsAp0P1ckCZtKYl8uNHwUYTfc1ILNY2wQ23yUV6DZsNOJlecuU_s4F5mqphAliusgbrtJyGdqRLOmtFq0YpkFviIXE6apGtGPvvb-sbEJZULkwNDwkMx1bR0cF5yc1UlG0Tudl2JRD_7A0tbuXY60gfHqWItnvAbxVQ-xtZ6fqlyjIdYtwJpM6FRlzCvcR2ww_iYi7w7b4CrC9dakXp0GIcakIoklbBY8toV2n3RPJOwnIkg4FOJ5H9OCBMCEBD1eXnEWXOZSfoNGRrx1sknZjnCZPztItio5anBOqV8Eeevv3iWdftcC3_HTrdHkLePDs4U6bQJj4wjAecUdY0XGLF44H1w1AyKOXN9PBHtbN0r_-ESrHEDKpdJgajp08q2LOTFWIKCvugnkDFhpHP8CEnzyp8TbgOkmRyyOQ6NRf-7AmqbPXBX6pvLXQu6Bsailm3-Mk8jNlM5WwaZSt-cV_zEgP23DO9AkORZ9O_vDEnRWOqlahFWhV2x0gS_40zHsceFDw6slpsLBOlMiAM9PXeTeXcdg9L1hLeRQ5bpfrZPP6t_c5hbv9GZZEaRJZt34NFJeqUjkgzai7ZBsBBHC11O5Rm4wtUYFf86cAMieCn3_cl07r4c4AEQsdSnPogZUgt1t7x1XHEoxSIspJmT3PMnHTWw6j_w1Uas9NmUdDo-73TS7E0i0RN30hHoTo4iszkXzCtBGIESKSNQPqYIEgEgjkaZZkWDmcMXlB9APttXKa2Bz2FmKdKC01UvUZvCOAiNOI9yiiwmklVD7bqEqtRB_AcgcQR4p9neoIaA9cCuYJdLazrSKTPHVifn6ChzUT44ODoK-oadl47jZYEKyMrHvVYbc-UFcqW18BC0WnMQRflxBz7BTJP2X5v_Z68ROMq2UlROopim_h3oiVeudkV6rHg9BxqDvy0enmJjxLTFomZ735Vkmshu23aoGmL1K6eOie4adT3OMMFgvMGYirvdVc6d7SMheA_EU1082SKqeNOhrMpiO6OWLaoh6MYQ7pBPF1lbmRBQkyfk4jaQZwUWPCS4bjXLmALErWw9gm6sqYqUuTNnBTYU_DKGXkFke8XH0Sk0Ct3ZndV7VkJuJL0L8lTyNf80ZkvNpTM7Z3juWt9IlhkasUffyLc2N6DE7sbGz_bkyhV8WqdUj8l5aJS8dK0FLvGiNFMroglxo39UNINWPP_BwY6b3Y1nkvpBnJQJ5LWP6dBveKxBSNFyRxfJQ9B5RRvVoucnRW-uWhwe_z2U9DFR7wXbAHMxCUb1CCE4hkCpopRI9yy7VC3OcYSAxt6Tzi3nAXPURcanwYXewaOOWSTEO9227xzMg4VfY2UpCDBTLcT-1l6cTAj3lV6l4QIekPalC1s8vVqa8_RhABNZ6n3gkOHdz0j1DN_WbZorY&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR-i5MS7wjpWW3RY03cayTnWC2d_aLTmERAuUr4FhiTz8re74Gpu6YjHWxV_EF51TCtmE1bhpjKzim05t34iZUnlJtXQg)