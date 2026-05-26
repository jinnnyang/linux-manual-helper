---
title: "fread(3): binary stream input/output - Linux man page"
source: "https://linux.die.net/man/3/fread"
---

# fread(3) - Linux man page

## Name

fread, fwrite - binary stream input/output

## Synopsis

```
#include <stdio.h>
size_t fread(void *ptr, size_t size, size_t nmembFILE *" stream );

size_t fwrite(const void *ptr, size_t size, size_t nmemb,
FILE *stream);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/14013705109626139150)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CYdHbqnACatWZHYmn7OsPsf_WkAXXgfmDhwGYqNr_hxYKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE1wFP0Gb2vFs0ZIsz81piSzsszaULsdsuXY-0I_Ci3xZ-R0z8GXjF7e19GNSeOvzX1tohiCGdpuwP7TVLxiX_1Jz3-eYXvtLxAQRVGomKroHBAmoyvleInqKXDkQVG5J-bAO19NV0ZaCNgcIGO08oqe-EOAmY5HNbriAe7HvlKBY05iuUx3b2y8DIxON5eKZcYgO4cDv4rd2hASU5QRNOs6qto-gHxSS_wnZUYm9Ecs1ansxZX_kviciLVMhODabBy9pCTmCPjI9ZiP4qLCEoSfOuxOnrqaeKx8AEyM_L2NwFiAWpvcvbWKAGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOz-k927spQDsQne_R6ebLT6c4AKAZgLAcgLAaIMDyoKCgiO37ECleKxApABAaoNAkpQyA0B6g0TCIacld27spQDFYkTewcdsb8VUvANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA4etAEgoxODYyNzc5NjQyGAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI1ZaV3buylAMViRN7Bx2xvxVSEAEYASAAEgKlLPD_BwE&num=1&cid=CAQS0gEABaugfc87wfiwHxNI5e1hG6524O4ljX4EHdHSVej1X45v6hQyxTjQ1oAAiQGSJmcX1I1btmRmehnfKDy4FWgbpqd32iYuf0vCpkDNkQP-bgFMJT1EZOhW4iJBVYlZU0oSqrLY4PJK92ykiYs2mle243RZFCeGDvLOXO2A2pN-8HtN8SW6uqQGJwRV-FOVwyrVj43myWe98fGaW43nkRLiVp3VK5-tg_xJGDx0a98L6yw_Sbh9foK_DAwsjqHgzEY4F9k9FDmcGgR_DCY7r8vSpywYAQ&sig=AOD64_0H2fMXK3TrBTjF-7wkJmRizTaOoA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/military-dspl/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D196680542152%26utm_campaign%3D23814397609%26utm_content%3D807491412932%26utm_term%3D%26camp_name%3D%26asn%3D%26gad_source%3D5%26gad_campaignid%3D23814397609%26gclid%3DEAIaIQobChMI1ZaV3buylAMViRN7Bx2xvxVSEAEYASAAEgKlLPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVHdTQMCkICXEePaitpq2FBdijw49LqM7CBaglVK1v-EAg0VauiMkn0FuzBIExQd0kwJ6LJ5Nj-mZGR_9nS4zSIAn0SyZHi1FrOLZvIq2YBMto9MJoIv-xK4tCxYfJnyqesn9xKx1j9eAuZRoPz9FMUSuesydbTv9eexISDJBBZtetIgzNZfQ2Md9PFKrgl8Mzwj2Bh2eGaeHJ5DfWa2uUr5N9VjjcpBmBygDj_uPm6DCNKcpZF3CAUSZmuE1ZQFyQtcar5dok5bRoK8s5iHafnQRI7ve2mkisPxSkvzkl4XFf9XF8D9ESzIsv6Lgnto5W5ZBRqbejIST0pMQez8CRcf-DJWcleuR5hupETFywboaWaqiYrgPhxhI3uhargDjjVUlfepvwVLN9pqhmgzJJjUSUjWgoShnRPIfa6DUyOwnh_1Gxfmw3u-YFf38vsJ80Re3DN1bZnu_Td9QD0Xg13rIwafCuSlFOce6FAi7ZgpGanUU1OiE__sRuFB8krGT4rc0oxtjb6KJWNuIgue2cWA6-oNFf1vCGIEJbqNI5V4ibZ0EzvYfBL6-_KUF4QyaSJxq6Q8tyIwNL3JDLaWcsRoCWIatCKDE_cdJQxR8l9qRs1Ep4UmZCOP4O6igDYDb5JAAP6XdQ75dvOoJC1YRhP8xCMz5WDYXG00usxZiQM2Hjv-TExKzso5x19KOFvKhnNt5ZHDQmGk2AYDd4fnVszD67yTLRT5UcNveHOU4MsvWo2UOw8pE2f6_9V8AS0lMGW6jP-DSRknhQqSoroypNrsSknognk500NCFKfmaNpOjR7wh0RtFMjpd40wdYrYCccDsFnMKKqpdgC88s904uWZXajs1kt93ItFeVzTcrXz7TtEjYAkQLjZftcMBtnNvhx1Or2tY2-iS22mCx37YopnZ1YuYXyzivhImFbquk0MlZJv5JMcPCPIfR_K8708tyi2eLVcSHGujFL8mepMRA-ByDqDK6ATc3b4R1gmyMWh9X7hiTA88i3AiHHIQszLC58LOcSVJynAqqKLNNGXyUICSjB6zquAmSGkfkuYtjzu2NRFNRudesb_9QzpWhFtSKz7GsNvNCPF7V3EJHxbhpgVJETFaz6X3Jwj4Tb_WqOPTr9xl-_H99jHZ62rTVi9OZ8RM4IrKvVVl-d77kmYX-x_DKY2bmlFy1Xa13_pLqRwYlpyQVEuD93J7Sc9boEUMsbm-aTsKOVANy8Wtlp1MndtRNtR59BukWq7z6T6HkKocRZ9cohile7qAHLnjVEpcYPTo4L8wNJWonx2_BBcyIkqfzsTQPJh3ZPX7cDDHKXhP5SOh2Xu98OqKRWsIiJ4HpPReS9VHxXirgI6C9WRyBnvEUUIo85RQLjRCoRAFPgJOfOmimgXv-lyu2x923p1MVYDSug2FA_NPiuzlpGjALF9KkpiPQvIIKHw5E_m3Admea2BSWzYpWbIpwka6i3jFcY6dL2QDBCVjSpb2aBpHLnKko1THWH1avIRJLoXoitRffhSMYqYVS7JTA2zlLykW91HrtwbL_t_XnChuMKjASASIlrldH4DhIG9xZlHRJT9yTgGZnGIhv26AY2EHUu2OBdQ7FnYeb1kVw82h3g3OywPzgYUW9cEcXKae8o-hfj8FH9dUr9Ps-XeWSbUTp9g5NJEPlAeJ4AyE-J_jCOVjh-rzCiADDzZd-5_8nGibr9HjYo8E04yxKeB9wOROKwqJQjYXlHJCoPf1s1_iWjtBD5RL94app6oXz-2hUTxw6laKTcY3smwzdbto7BkojHqqGxcCrDLEZ6XJLdtMC0x1Vxq3hfJt8UUfHxBS-bkLoGbmrunugi336SlHbrShoePWZwcXOauLjxs03Jk2Nm7YsaUnD0OH2FEkfIaRRiaR2rJ7oYfcBkQt1X8QyH0bE6MmK-bXS61M0KZgAtfGOdl1u6xNXx9OIjFBa8fAIUYawWQvCQoE90M-WT19NSrrl2lsrmjKJ3L_YBbjb0tbK1dYna1WyTfQnrm2ou3wa2ZuP92CLoPqI82r5eV8-asnzHts75mlASsk_GvoXnB0W4nbZmZPnkuNNi02olljeVDtUy4-cFoJfGK-uIHtcOQJdBU4LLbEX2qhAOmWUZfbaZBXwG510n7fxu46P-d28MIN_y0vg4z3No4jTeKdy2e1OucR5YudXOrhSe1TFdRwhLtSkQBAqMzVoWZUPWcyJVkau7iz4vVuEKRq-MV3VJB1w7vxPkoluzejVBqEjECr8klK2Ox79VQp2nxs6bxRwogdqESMmCPAPIuHAH6ROKQdSVlwaYud9X0NW9nCaLX9pcML_YNt1UZKRSibV7psdt4syOnI3nG1Y8HE9Dfg__h7g0fliRm6PKspg2iUxHf0ITShXV4g&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT8VnX_5FbTiR4WqLBd2ohOEwuJ2u7Yj-segnC42Yi1UDV3jmQ5AkWTHqq5_m5WNF5kwYDb1XclWXc45eg_Tp888cmebQ) The function **fread** () reads *nmemb* elements of data, each *size* bytes long, from the stream pointed to by *stream* , storing them at the location given by *ptr* .

The function **fwrite** () writes *nmemb* elements of data, each *size* bytes long, to the stream pointed to by *stream* , obtaining them from the location given by *ptr* .

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

On success, **fread** () and **fwrite** () return the number of *items* read or written. This number equals the number of bytes transferred only when *size* is 1. If an error occurs, or the end of the file is reached, the return value is a short item count (or zero).

**fread** () does not distinguish between end-of-file and error, and callers must use ***[feof](https://linux.die.net/man/3/feof)** (3)* and ***[ferror](https://linux.die.net/man/3/ferror)** (3)* to determine which occurred.

## Conforming to

C89, POSIX.1-2001.

## See Also

***[read](https://linux.die.net/man/2/read)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[feof](https://linux.die.net/man/3/feof)** (3)* , ***[ferror](https://linux.die.net/man/3/ferror)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[cgi_register_parse_cb](https://linux.die.net/man/3/cgi_register_parse_cb)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fread](https://linux.die.net/man/3/explain_fread)** (3), **[explain_fread_or_die](https://linux.die.net/man/3/explain_fread_or_die)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[getline](https://linux.die.net/man/3/getline)** (3), **[putw](https://linux.die.net/man/3/putw)** (3), **[setbuf](https://linux.die.net/man/3/setbuf)** (3), **[stdin](https://linux.die.net/man/3/stdin)** (3)