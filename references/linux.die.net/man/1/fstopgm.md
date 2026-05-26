---
title: fstopgm(1) - Linux man page
source: "https://linux.die.net/man/1/fstopgm"
---

# fstopgm(1) - Linux man page

## Name

fstopgm - convert a Usenix FaceSaver(tm) file into a PGM image

## Synopsis

**fstopgm** [ *fsfile* ]

## Description

This program is part of **Netpbm** (1).

**fstopgm** reads a Usenix FaceSaver(tm) file as input and produces a PGM image as output.

FaceSaver(tm) files sometimes have rectangular pixels. While **fstopgm** won't re-scale them into square pixels for you, it will give you the precise **pamscale** command that will do the job. Because of this, reading a FaceSaver(tm) image is a two-step process. First you do:

```
fstopgm > /dev/null
```

This will tell you whether you need to use **pamscale.**

Then use one of the following pipelines:

```
fstopgm | pgmnorm
fstopgm | pamscale -whatever | pgmnorm
```

To go to PBM, you want something more like one of these:

```
fstopgm | pamenlarge 3 | pgmnorm | pamditherbw
fstopgm | pamenlarge 3 | pamscale <whatever> | pgmnorm | pamditherbw
```

You want to enlarge when going to a bitmap because otherwise you lose information; but enlarging by more than 3 does not look good.

FaceSaver is a registered trademark of Metron Computerware Ltd. of Oakland, CA.

## See Also

**[pgmtofs](https://linux.die.net/man/1/pgmtofs)** (1), **pgm** (1), **[pgmnorm](https://linux.die.net/man/1/pgmnorm)** (1), **[pamenlarge](https://linux.die.net/man/1/pamenlarge)** (1), **[pamscale](https://linux.die.net/man/1/pamscale)** (1), **[pamditherbw](https://linux.die.net/man/1/pamditherbw)** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUgnchSZ7Exw3eqj8OdpUkbKbr1snOrB_5ArBDbvCUPo8VRjD20vcakJpoZKTiGyTWO95rxM9wbGc01SKj5U_LaRCTJuer60pZ5G8zUTa1fOgXBvW-WNi7u17ekiD1EqmxsBHRpeRt9yFg8mKgrnAv2PX762ZtoJaBtS6S7I7GubRmQxE8bkyPC_WC1vXXOw0ucm_Ykfn6XD1EbDdG3k3MK4JyQFLat3FFumswhtSygiHvQOyA2f3B2nmuEdXpyWIQLCvgBBIDIeKSGhxdJRh8AtySOBRIfuxjQJcuSkgML8EjOfuFgPb57MD9-CCtmNAEMY2QB2KmshZLpRS0Hi5qFzPyYNcMP-Sqfj-GtchoWr29hKvOW9n7MZpDsn3WpMbFV5BbZjiNSNK-njMfTLiVwILYbrPWGCo8ldEQ8QPbqLDXMZ2AUdO-2O307jjFG-j-1KyyKvWEhjYHefNlkZWB255HuDMacWjAhPKsK48fzfRiabDQNBNrXWUihAq2tZUIHMaPZZKwapoo45D7QNMAi4amAL5QpdB4To_nW4Om8tqIFdIhbGGWMyHInAOVUZ3GACtQSLGdOIP7ypuj-p9YRHqByAtERcVHegomEa4qwLE57oWPjfmi0zF8foi7cQBSiQpZugGSTMANQ4OllZo2VYtGOy0LEvvDLeTms965G5hHEMhb-WZSVz6qNe5OB8_ojBTicchW1SXEZB9dXo9Fj9UZFAVA_v4A2NAL3Ij-ACD6j_Gkjrm_n9LAvnLvrrI8ZWSHP0Gv8j51ELBp18Vgvttrl1kUu6k0hCIqj5pz14HfCyBMGfaTiqfPQHUwgACBfORuIR7cYYgUgrSRW6CzQoz-t9_X9KuesZ4sQSohqHZrReppR9MsDJ50iWh-6TjEaOwKkUW5s7gj5YckDwP09rmPULHjtmEtIsG9AaPJEE1R-JeG22oX7qmPLoBYkEFQF2aWdzPFHPhpB4rrS2fD86JiveMkQyet5hXNobAknTAympb2oX7_r_eE4Q9SQjAGZIwHCLSA3kBK4oInx8paTS5uFNN8qb45mWfh4lecPHVMKPLQVaty9kdnucnrSWCs4do5hLbHliE3avn80Yjcek7cQQMjy_k2ZMEtyQRLeansg7zgDNaXAeSCTPyiomKvziaqwpkJlpTqfh9SKWKfK9wKTyV4XNDZqbw7Z48YjZOimIJOidqyhIW_EgHrjmIbhYYgH5iNyTrY9TgIXfKiuGdxDA_CYc1TVa7T1xnKfVr06n-hX8Xhpq240xFNTCggImGlC2THbXlwAYGcWtzgwFw3pDC-dEZN03iMR1zEesRUEmzh1YjifnOBR19a5_hPjkIfCHZny_y4nZzNDp9QZ_AqATxo2CzYlEPE-rGgznUIEm1F_6X3HC1GpmTK-hULC-5Uk-DOSJOjZHzFmTobhGo1G-hmBrh_XHLbpQIPij9MoX_zLAE1pPUhFIbzbaJcjXK1ghWMAAA8bJDfu4O34mzAQWy77XmIOB0b2TBw9kfRmWiPUVAKlEKWNx0Ktq5Ss957W2bdoIYa1LzGXA-7tN4s-oiAlvSEY4AcJHf9kivevW2kq0Hm2q_NpYq6S1mwrVcUDwT86XHHBTprRp26z1YsMnVOAo5i9oDgxnbCIlEm1HiXHYnf5d5Epc6r2deJUSUJY-JUalXIwiaTbG_xhlFt3JS4MH07Fygm2fUDV-lK1bOOJQfoHpzVf7XV6S0uGN9Wy9Z8Nqn_mgVYi9Depd8kin4tyNxm8tYVEgunBvwJ0oS2mSM91hq0vEmHRE7BqmIpSN1UW8KiGT9RFmOlnsSW1q7b2-H-oPxiDJm-nbtuKJuwkv0IO6uv0NmQkchKny-7crlW9cfj2ui5mDslXUgrgUHRcw30F4W5360nPMAjJF52XSouk9H0zURZKXg2XAPqLBTy4POnZmn6OhdcySTzuf1vwAUfx1dNNsUilEotLBBduw8dYONLCnMtI7VDihpRC-nr5QAT46UpCfxirKB9hn-A7MAPPPpVz3bzJuZLbjKXfvmvCN9T9Ksf2UsCy9DigBYpEccubhSuHb_xOiF3Zvr7tX3WGIEVcFrAYOOuUYoO1qp07syEQZHva6Hclgg6CIeNWfBZJ_shZUVUqFRYz6ZBK2ay-tq43tgwB6c5OYmXg9xlba5euoQUVPobWop_0lTvgDRx7Ovk_2nkkKwHvUIhtyLoSs7PM0AjvUsq3hl3VarscPtWJKLGuA_zbHlR79gmxMoA4fKYJYGxbb5cYx5FApIyQsr4Rps-0JEby6hcs4FC-FBZFgNY3vS8g_nfRsZ9nxU9gYac2pmPbAj_DZoDp7vxXxH9VFUXTmAaV_SzzASemrQspO7gtG-5ff-nTYnCNZsLEut-ENsFwKaSF_likKyyvxW-TwrHR5xuBYLyhRjkjo3gG5_V-IIc4FjnhqF_rIoIbJPFyx2A3fZFFUmPpvi6BSVTTyEmSDDpQcaOUtzMQ-j_nu1HNs15_hjMJxHBlrPuNlpLw9ofQ3TH7F9r_mPT-0u0PkyVI&opi=122715837)Learn moreReplayLearn more