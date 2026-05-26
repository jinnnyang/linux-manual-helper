---
title: "lprm-cups(1): cancel print jobs - Linux man page"
source: "https://linux.die.net/man/1/lprm-cups"
---

# lprm-cups(1) - Linux man page

## Name

lprm - cancel print jobs

## Synopsis

**lprm** [ -E ] [ -U *username* ] [ -h *server[:port]* ] [ -P *destination[/instance]* ] [ - ] [ *job* **ID** (s) ]

## Description

*lprm* cancels print jobs that have been queued for printing. If no arguments are supplied, the current job on the default destination is cancelled. You can specify one or more job ID numbers to cancel those jobs or use the *-* option to cancel all jobs.

## Options

The *lprm* command supports the following options:

-E
: Forces encryption when connecting to the server.

-P destination[/instance]
: Specifies the destination printer or class.

-U username
: Specifies an alternate username.

-h server[:port]
: Specifies an alternate server.

## Compatibility

The CUPS version of *lprm* is compatible with the standard Berkeley *lprm* command.

## See Also

***cancel** (1)* , ***[lp](https://linux.die.net/man/1/lp)** (1)* , ***lpq** (1)* , ***lpr** (1)* , ***lpstat** (1)* ,  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc. [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUexu20KVZnwl2VdDzOU8DdMBg_sDNyEFzOaCRjTS6qHOJVSBP6kDRK2bx90TjO73zUrErX9b8TgVD-WilOLdMr0P-Q_sf1JktcfPkmBNFP8h2UF1VmpGkW1-ZQXhCEQykLlRQ-ET0gH-KtWWmPMUhS5VASmS03j7zcNObpv-1MFi6MWeL6YZVSkZxYWb2mlITWQ0heJ3y1diGzEk-rml66vcVb4ZykUCVa1b56fnPpshZupLgwm7M_G5iWTVQSL74CE1AMot_WMlOOlDdKYpI2hBAwqrQ0kirIoyJgPQ9E1nNzzqnM9y1mOtElwKHTOC6UzhALqE7u2_PmMt2ap6WG5_gMSHJ1rkx9zsHiyHMMn3Jq9BsG_6wJhJ2CjlS6OQIN44asqbyKKm4bay1bgQitHPNeBFVLrbW696wJYyKAoIt1fcgHYJxLdqlv9s8CImMsPGLKURJFpG5m3A84sc6VfyYC18MZpTNlXjEsZ3znmcwFiz_4Cfdv4sqjXmTLXPfAkRIBj3-2jD4GRkRYhy3cybtft0yvgnmBsQhcCAoY0hm17y0FmNtW4VhhcsDFjUgE0lwhl-9GzYEfLiPDrUNkLKbJNivUb4C6L0HtRNuAgS0_slLzgeGlTnPkyk4FlictkfubvGSgXH8CYQ8xxtAXJ90UYc0LOKTJ8D7VIvwhzpGioOTQ7oREwr2UsvP1AjOFzumd7RbCu_v8ymcRPxlddXsxOYIrRqeU1a977NVPMuooEwjV4I5au6jPe_C9P-Wg00WuUYh05arY5gIzb5s8RjyOEPzu4M94d9kI5U8cWu6bxmQrHgnso5voulfgudrllKdSHfoKnv2LFbRJmtXAO217vFtTlxv0kYG8EKLtuGcFQ5WpZagPe-3PEJ_JICzBawqziMcT90PbOe-n7MVNTf5fCpmMHfoWG3-btIrZY7PNzM34FsHmR6sIwZxIOVIxjsLNHWlPjTt4387uvrRZUxTU8FeZRYEo2N9r85uVTp01IdivjXCfVNWZiZNYGQlFaQ2pPELIZSK08PLHUpRLQUNdHUerTG7u_xRWjAdZO0LoKODJOU6UNgQkozqtcRtJrzxuxQlmuXFlBU9EETfpZowoWcR1NE33Fy2GnxkDdpmg1A9Aa1rDlswvmazYZesJN-MxhpPhSlAoC05K69rDdw0BIpO8eT-kKGGNtrNzzcGvqu2CkbJ2av_8xYvKZ9Nqm1GMFU2Mh0FKkzowoA2JwdS3QZDeE8Vn1S4I0KOym1mFAfmKagMtN33kz5wKLLfnQkSO-UbmwFqf39gTXf4FJ7oqdwQWsFcVonUYZmJvexmvXmqDdAE6xAAkFUenMY4uBJrEUh5razFvEepLhSZ8jYdCDqzL0Y_GSNfBmrYGZAy1C4nADWXwx6ikxQAcv1jhZOI8Ckt2fhR6uTFx_5YW_wa_Dw-rTJMIgPdCAouZhFVCK3wcUQz3ED1wyXedjsgltEY-hKEp9uyAImWhNoT4MJb0BrZkMT3Daykc5IcGXRh_l-iAUBQtJD2o3Y5i1T6ICJMpgzpa8TJvq0TbA5-iZtCwAmvinIEapd4IDE3LE8d6X2-o2vHb0Knew_JFkhOO7MT4N-0KzCew6D6SAuj1kxjveaLGYxlMj-7bu8FkU8NrjS53xo_n5MK28kAPD24Rp1xEiOnARZBgvp9HRxIINgdWPP1bqeM39l8gWs5jARNGpC0DGS1_L8vRSX5_R7Vx1CFIB1S-LlRHCASdMM9fElCMGkuphS-WopTt0-Aqp2hwR2VCQ6fn90IRJ6XP0X_58HekpkYY74whBVh-G0CsXHVryhNOlH3MSMHCfYRUePzb8x_mzkEBNDoE01dcmvlQ6bSDIQuW8hRDAicNL-_yE0raAFx5pd0kdOTI9hfj1QOmvVwKIASanMeSKtPOx-vU_5I5UiK1l2iP9Xp6ZLbUx9RwElEg9q289JA6FP59F8BPU7Ie5wi6biRSf6q16nmTSUxXDuKlwfQBkCZoYGQPCmY58P3-svf7Dgwe2c-oV3NkuuAQ-rsK74I7gcKkwrpqrF1Ld2vf--robyJSnXzhbUb3t1iUl_n9Of7hUEcUYjda8km84uw2GF9-O5TParnzyCx3PnMVVCNOKSOO-be54DQ-Se1-UzoKHQkrXPSzjbDrEceo8xGfTlV_-l_Nh-_Vc9779q61lwqiu3G3Akq1Kh5pjCMJXCsLUb-r_5g_p4rv7bu7kT2fGNBuawu8rPUQ9zQDr6EL2Sz4_53AxNM4Gp1M12xtn77Xsm7fnA4841wguPkIPC0Cr1E6QdfziuJMuVZjD8UDrXRVukMwcW8xjhAkvf5DtYk-_gAC-hvEbtcl2P2JGZauLgWIhnIf3StNeFha0Cqm8KHvUb3L9wgULskzKncp0EpxyDEljVWE4nFtZ9O4klb0zMYnB3KSsn-X-XUrTr2vZ5zp6kLhbw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS1RixyYxD2IwYab-buvmHc3X6YbJT7QJDa53UM6Dwn_EbYkkiaUn7r92KdhR1s_9oe7kw34WTN7K5vzB4XZYs-P-5RtQ)