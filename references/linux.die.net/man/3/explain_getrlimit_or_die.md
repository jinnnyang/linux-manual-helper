---
title: explain_getrlimit_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getrlimit_or_die"
---

# explain_getrlimit_or_die(3) - Linux man page

## Name

explain_getrlimit_or_die - get resource limits and report errors

## Synopsis

#include <libexplain/getrlimit.h>  
void explain_getrlimit_or_die(int resource, struct rlimit *rlim);

## Description

The **explain_getrlimit_or_die** function is used to call the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_getrlimit](https://linux.die.net/man/3/explain_getrlimit)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_getrlimit_or_die(resource, rlim);
  ```

*resource*
: The resource, exactly as to be passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

*rlim*

The rlim, exactly as to be passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[getrlimit](https://linux.die.net/man/2/getrlimit)** (2)

: get resource limits

**[explain_getrlimit](https://linux.die.net/man/3/explain_getrlimit)** (3)
: explain **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVsNasXyapJVWkm4Gn-hpVYpEcanfUs3NHoaH1WVuEIsyWgoU3kpZ3U3KCIxyiRGSklRPF-CdrpvOHPh6JdUPVHpKQMm9cu0DQdOVqo7d97krf6GEhock5Zo02npKq4aKsXbApwe6BTtT4M0-EU-imADbPen9bNWiirU0er7BWlWDJ5NHX9azQRsGxrRJHt1a3FmSe_pW0TZPaGomb7TCI2w0lVYQxD4JHEAaz1MsTbpyFacJnngYYL7AJFrhgqKBK-9PFHXrMPN09qncudXRPLXz54qf81Vt_xiYYJ2H-L02yiKOYtx9udPLVlsPZN-UcUPaZYc6v4BM73xzouHv0zBIZ9Ez-odGKgl8n1Ee57nMksSC3t9rI0Twj4KUIcG-8C5iCTd9v6as0TiGXnXJjVhpTJPBEMhuy-pt7Bv-aIYS6-JzhtrY1JBsyDiGT5C_YaiTFOeSSyJV4qHbX3teiC6ui6TLf583H1SRyLIOWhouQs9Pd62bKD4CG9x1ZU_AsQlsQf1ZTXqbikXuo0L7xXUxUWzTVGaxrc1eHyACe6cekFdXvMr69KpRLH2kBY5zOGJy1PH3oDD4yizTYWSycu5yGcXLp-4VBeFd9-O3_ZU9vmjPVA8_T78skLBUCln4XftBEKhKfFGnZ0GmTkw3j41X6Dma6L6mpF3yxXi7aDh-F9UaOial0L_rSxr8IxEcT3qwIkP5sBICGLMfH1-T-NewP9M-E4iXnymgbLsT_W-Azmz6bvcmtXxCv2ntVzZrwq39PBdyq9q29jkUWSyJmzXn4BB0R8_yDmaR-9ircfySN70wsra_CKQOdz-IXAWqoGvw_ksErsfaEgj8v9yqyuNBjnyWeuY5hR3gpo4tGud-_Kjpsd3Z3LVMaHnbkfMyXh4W1s0wqu_-7P-12NH0py_wD4mEYik1KsKkTo8mHletYI1GXdqA59fbmGuGhhmOZBnOfn3X1ixJ3wpFSEvanKJzG3KE7a6pOLIg7-V-Zf9sHEGNkRcghpk4HhE_XWdblbzpZfOceIK5XlqpklNdU-mc2gRW1XngwV2CubCHjO6Jy1AG-sWUwH8RlE8LS2h-kavAyZ9QskfFEUrzn63LKEbw8wzBmIZ3BVwebCFMJQJ8KtEI4QWPUfNUR1ysQiNU1fybf9JsBG-URVc0zSw0wR2_cqOHk96RkrMKWMVAkYKnbPtk85OYDfUqx649Lx9H51WOoEXp5k_lYRVnSmO4olHDvkhsn-FRAABmQrxs8w2qG_0vFrq171NKaMG8UqHkLYQHVcqeRnylMDhSDTHSusv9W4mx42jSa2kOVGewO-Pq_FagjGrSs_AjchjjvItzUYoz1HkISwsoZRlu-CMdJQlIyxoBv2WE2hZ3fz2psr_9X-g1Xxsxsrq4fRhIMDQFTOnK_8sHi_neeylgkNAYLb3eSuDg0cp7SJtzBGJ-F4dMkd7UtPEvoxOnL1SDkiKc8vaZWR3QVPcT_bTDBMZbavaiZ2Zs1V7iMUqH0xKw3meuALMq0TFZ6uxm-Aqt9sV84cfwb1ORUFXaJxWNm5Kw7TXrc23ja2YEpgSU2e1HyNH6KcP_EfQXJY6TytLxjYv9EENGHkisX33wpkofJb0YA9QKIJQvXwn_NpzgxWStaKHCzH4vJDzDf-BWRK7DxlW8Y0RvGZ2Ib_WJlCu47GiIEOZAUf6cDK1jMeOo6LC9T6nlH8d7PIfwaryXnilRTY03Tpj6uNV6JKJTs0aiTibAH5WC5jrUEMUxXujILmBizTWcM3XFFW1Efw7MzBM0upJ429cyfBjAAR8gY9DQBuoly3T8y4Cq7FCFHvZF9F4-d9XeocXjlsWvUfwPYoKA_Xy6iiQz9gOyrPEjpLcqVz2yUPoOufnb7zj8DRnYJQ3nWZHtln_enfhKWamxOK7RWEnMcMCDnZYDAc0eF2bLBgwvcrAH-6el8eMVumJ52ti6Av-Eon8s808nwVcTlemLzu9sk8i7L0HEFrVIMiFpvgn6TotzmC0TPz3dWM51yf60lBR3KAbB2LPv2cjRRc3zCTNGaOQiuDCENzDRO2tXCb0oWmoS1DRC6n1xq2POU2exX9RVn2LGPJE37onnR7hQCxeplK64HUWHzYHRdchrpHpx6bEsipb2Q5-GGl3F4om27DfdXDdjPV3MpzB5kGgNccLwC1aDtp9E_vH3r1P4fkFiWY3ptuPwxA2MMWquRDtWdFYbVU0TcBOoX-v8mn87bLSumz9Qh02c-TZRG_c-jxxmezSqAEqcY3ivFwC38A4uT40tgzQ75pUL9daNWt2sza9F7ae3IvcjaB3amK0JOh3WfbiWcKCFJ1tObpFYl59-6YGblQhAt7VTnMSHxfCKba0Egw8UbwC1KKWHg5kP5Wl4Zp1YOVrovFJfWwwh2N5Cs9z4hGG6JzsNkwwMel_mA8JPBNbfbR2rHGWuY5RSxF0asI3wz3ksJI3AiJAy-TFUhwYR_F7ll8gFHJ2O2c3tvgXlonYCh4qciUnw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTvEAfPLk68fjvOKLmUI6uwjjUuBNHkSGzXJ1ywkwgxai7bkAao9S7UChfcIIFcONBH_J158ffmeCT8zZ3vLy9uD8VyWA)