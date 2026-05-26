---
title: "jbigtopnm(1): JBIG to PNM image file converter - Linux man page"
source: "https://linux.die.net/man/1/jbigtopnm"
---

# jbigtopnm(1) - Linux man page

## Name

jbigtopnm - JBIG to PNM image file converter

## Synopsis

**jbigtopnm** [ *options* ] [ *input-file* [ *output-file* ]]

## Description

This program is part of **Netpbm** (1).

**jbigtopnm** reads a JBIG bi-level image entity (BIE) from a file or standard input, decompresses it, and outputs a PBM or PGM file. If the input has one plane, or you choose just one plane of it, the output is PBM. Otherwise, the output is PGM.

JBIG is a highly effective lossless compression algorithm for bi-level images (one bit per pixel), which is particularly suitable for scanned document pages.

A JBIG encoded image can be stored in several resolutions in one or several BIEs. All resolution layers except the lowest one are stored efficiently as differences to the next lower resolution layer. You can use options **-x** and **-y** to stop the decompression at a specified maximal output image size. The input file can consist of several concatenated BIEs which contain different increasing resolution layers of the same image.

## Options

**-x** *number*

: Decode only up to the largest resolution layer which is still not more than *number* pixels wide. If no such resolution layer exists, then use the smallest one available.

**-y** *number*
: Decode only up to the largest resolution layer which is still not more than *number* pixels high. If no such resolution layer exists, then use the smallest one available. You can also use options **-x** and **-y** together which selects the largest layer that satisfies both limits.

**-b**

Use binary values instead of Gray code words in order to decode pixel values from multiple bitplanes. This option has effect only if the input has more than one bitplane and you don't select just one of those bitplanes. Note that the decoder has to be used in the same mode as the encoder and cannot determine from the BIE, whether Gray or binary code words were used by the encoder.

**-d**

Diagnose a BIE. With this option, **jbigtopnm** only prints a summary of the header information found in the input file and then exits.
**-p** *number*
: If the input contains multiple bitplanes, then extract only the specified single plane as a PBM file. The first plane has number 0.

## Standards

This program implements the JBIG image coding algorithm as specified in ISO/IEC 11544:1993 and ITU-T **T.82** (1993).

## Author

**jbigtopnm** is based on the JBIG library by Markus Kuhn, part of his **JBIG-KIT** package . The **jbgtopbm** program is part of the **JBIG-KIT** package.

**jbigtopnm** is part of the Netpbm package of graphics tools.

## See Also

**pnm** (1), **[pnmtojbig](https://linux.die.net/man/1/pnmtojbig)** (1)

## License

If you use **jbigtopnm** , you are using various patents, particularly on its arithmetic encoding method, and in all probability you do not have a license from the patent owners to do so.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXJw1vWK0iYOQcE61sUoBU2uMWSH6Nnk8KO3gOAnvIx_D5BF1RJ7IJC1zQsnbehAHvznKqkG80aJvRloaRf75QUWK6gQU_epY0SUc9bP3w0AFt4xMpI7vSaqwU26hJd5D733xjkkAWiXFPZz4nfPZnHLlI_cVxTVe_uWsPMpeNsGTL2AobOKtN7MrjsIpXXxcDRLn-Tmg4y_vJgP2fgTNcX0SzAxwOo7FODN0DjAqME7C28POTaNCRLw-JQLAKbTrxa0MuiaBR5u21lQvBzab3rphEuT0esmdo72cA9V3izXF-4PqV3-ulVwpn6MnlgED0_9EQhFqIsK4Jf9MRBEMW1n5UGFDi9AqtQ786_KRst901Yy36HoVtriRaMplrZqEt_hgTajVJ9aI5sM6k1OR0qoIdp7Bs8GhI0zUSzWktAaMrYJoWYk813cgMajK5hYxumTAz9bvccp18Zg0NTLtO--S2B2thOuUCGX1MkJMoPcQ2bAayrzPQGR0yJKLj1O628mdBwqsMjEra_KuFjmF8IgsGmZkUHlIfOf_9s2WV_KkeE_wlp5PeHxSZJga7bdz0X02SlNfIJPbDD2T6OdW54LtdfJEm0Wgn4wP9p2DZTgvKNbIz5TCyCVgjy6cPdt2yb3eGZPOc-uVSJ3STPM45aTJTeGmGCeKvKjZxa0ICk6aGb5rayVViCXDoEOrjv3a4pAmZR-h9iKlUJKMf1Eed7iZu2B_DumV3Ke3JIbwjqEtUV5EDzULx62U7Cn8CRcS9i5UHQ1x0Q77TOfHexCfyp5CFIQl_LM4sjB0-4u50p4pkMuaj6agoQlrFEpJioGUx4lsWoD0FnNOPx2OUjvwQxE2A7R3olLVma73SxugmLW_xwlVJIi4-sBtm7HUPhiA5PmxUZcU9vrgMOzJXYNn62JkvM5w6k-X7jgU6YGAj2wQb-GZzM-BZ6Tz5rGs8aTHJ9o5Fd2vtZEcHhxpu4T9CTsxkcz8ochHelxbBRnIVPFYXFUw2RHmIZZmqpiWbSX-7OSbKZKQyRFlCGSdcjZ1U4NjrncnZ_EVI4A9Yf5_1f45hZ85iapPyEpOYQ3Wl4FThT9YicPK00XO3GJFP1LMiX6c2pvj1vv2lrlsewURePwL8KptpYBk4BKOHtC9HFZj8h9g5WKJo2xD3tx-w4LfWHtnADOIj7bUj6vJ-vwhHe7zwd967DNqOrFV39JHcE4YrUq37P1QJkzQjCzfNuy5fRIWY-qrfTmycJ9MWIyjxlC-zCZOOyIBtC-Ds0rzFFubQyFFE3Z1E2ugiglajEZBLSqdZPE70tNDLDalJ2BLEQRiOTGH-P9rMzBCRS0p8EFzQdGkzd62j68oGWZnLxDda6Rbj03wBpF3MK7HO-MuJUM3MufJ-QZT2mT_YssdRxWlHb3IVIjvoz2Ri7LglhzUZNLZMLS5-Wlfrd7W9hGXyhbpBguSDvqNMUFyDKfiYO1D7J-hrarGw2CnublIT-f23n3rn5_Y6DVuqMoaTYKSwkOzlTqVtofaOC6lMvM8sEZYIGDSkjIifroaEM0i7KdrR8ymrq5EwL9qNi8KyV8AxXKl7DTquET5yBm_6RA8VK1DtWi8PPqllIAMytO0ngpBWqQDTcE47OKC-_K3f7-81-rZ4dy5rPABrf1lvto7ohgNHmfbgtPCxtDhM9EEk5MhQ5_Ik3tyjIl0DLMmEZGkRRhdTj1e9taGT4AKHL9ETgYrwc31ipPaGGj4x_3m2gyR8GV94woIrxi1VaSjwn2i-3GTDP2LuWd-jVPAG1YgG7PL1orxglUzaa_VNeMQu5bUcuuW-XoTyDFGYRCO7jmb9ZdrB_dVvsknFLBVjQOg_UTl5anul1kKQPAg9iL8FkDWHp3ONA33w6i1TZ4WdmWZRNp7Goazl5Lbo1UjAmeuzS7X0h_2SPTf-Q1MnQnSNMJ7bIYqhZZ0EV5DzPS44Yzre7SQ638SZkK-f_aUIEyt_mx-bb5xqu1_Iv7uhqJqstR1vSpzVF2XOWjE4aXCmg_2PrqENjhkWcN-hfOUYgdNAfZn1DoeGSI8YVvbS7EYY6pFTEVIHOXz6hE_k6G1HsGe7Df-X11ayA1wSwp-GXqJNqVAPDRfJ6GWYMvlYr7959NWGtQIofwdvH8DDBnB1vwEXR3wbn7lswn-0whDWxHjS5qRe_RsrBwFfWTVt0ha75rO2Lk-oluSFQKupoYK1NIVxjyRtX18TJJHJHj5OVPr7MhI61dN27ulJeokj18ozPtxDsUdmm_rXDeVICS6iPTakzBfuxb6wvCyQTDq8OZUtemUuRRsiOtlY83s5r581-j-G8si83hJTFnU9nr409cac6KY2paEnCe4MXDy-GNGmhqkFjo5Qdk1YP7nPmnkSvdvKLH1lr45-JSYyR-YsPdz3u2CwuMX8vQOULSAcJLlRjNsoRn54SovlzgQ4Okn2jHo3z8k03grajV52lv5xa9ClAGJ8_UwObvj9zSKHGA95AAmaXwNFE4jYBMLVZnsET1VoPt2X4jOPmW4vC23w11SQewd0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS0e65dzDNgXYbhp_lJb3ecLhK1wnQ2n0lrn8qRSxQleqt6DgRCe9nAR75cJMoMfMGdYTRIGCJQzuLB7dBvsJmq0W1o5A)