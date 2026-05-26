---
title: explain_unlink_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_unlink_or_die"
---

# explain_unlink_or_die(3) - Linux man page

## Name

explain_unlink_or_die - delete a file and report errors

## Synopsis

#include <libexplain/unlink.h>  
void explain_unlink_or_die(const char *pathname);

## Description

The **explain_unlink_or_die** function is used to call the **[unlink](https://linux.die.net/man/2/unlink)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_unlink](https://linux.die.net/man/3/explain_unlink)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_unlink_or_die(pathname);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[unlink](https://linux.die.net/man/2/unlink)** (2) system call.

Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[unlink](https://linux.die.net/man/2/unlink)** (2)

: delete a name and possibly the file it refers to

**[explain_unlink](https://linux.die.net/man/3/explain_unlink)** (3)
: explain **[unlink](https://linux.die.net/man/2/unlink)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXewVUaJLoG8-D1nhS84pu3T4yY1H3ekGNrLQnka4Q2kdf6oWhnciTb2QcjaU-c-9nlvZkrOsDjqTdu8GDbDaq4d15MllEmlH6wPndOvva8m9BNMXcknTksYCqaQdJWKfq550o9puKHmHLgikUNHUlZ3aaz02FTUYmfQmkm5akl3aKOPYD-rhXIIopksosaY-m0nSf7qEtqlLKS4kWut0-S63wXk8XqkMaGwU2qgi6pXKSA7CSt02_7gCcSWg143xuOTL0glTAt2BM6Dr0nAVNcQLOgM52LnSF5eBsrHwB8cdlpukeR7AhoAg04ih6QZ7eVoLBYKzMleioEZHB4E9KyvAdLMgNgJorZfe7N4pBiX5sUIHdwTvNHy-KcAJ9RJ8UMkT8V_5T71YmDSkyIfUjP7GKg9DH4yVcbpn3JmIoln8Tm2Kkiwj2I-E-FgsSaYpUpWbJEWwIFoYglScWx_alhZlHVJ4utPkW0JbQ5y9t9O0nKURXPzvSSZc88eiJCt4RcRNCVbho0B6uGt5U3XhV8I-SXi8SOBxw9dSki_iywyteuXser5hCd610NrvvPSRKd7RxMvg-i4hDqP2WAPKJEXWvZwfEkXOBuL7_zPCyqXeZdl_AOkEEggU4x20hqGrBfkPhozToFKapwFFeVGBzJIDiDsqwjsbbP304uq5nXrxXZWop1m7RkYPwkvkiR4iWDXBWcVe7rC8Mu17EJLDyPzUA3GazAR2oCl_f_luH0sYejZdRADyD8Z7KjtXgJ0Qcjo8VLKSDrUI1YppMoIRo5OvbBxmDZTBJSZZW0NqIIjvLV7Ylu4Y5UIim_5kTJY9w2OC7NzL0bun24zBvdQ5ssixHo77SsswFtriLyZKIkuDOG0vBZoIBsIluqOqiDfV7BN0C4aH_e08CmaEp3wybetF5uoE0UqE1_09YCboMS4WdPWouiOgLvDyTRe7KWdIAcG_joa1zZrTAh1ki15W2qY_XH-yj-UWMJAVmw9epm67nXmZkrts3neiKC8beWcWToi6vn0vuioo6E1bmvEkfRv0HJsTDNg8j7XWtu9SydC17iMMHDfo7H3_fFgeckk8KcLQu2ua0K_DBK8BDycqHh_rvjSoxqsJphvYwXgCvLIlZ712bL6WDhNVrhigr4ElZ_H2ueoQS0jrCOveGEPGhtEZnTfSFLhu-JGTZXcyRWc4sf18kevbu6BFu7ayfw_JfI6c__tD-8YW0ZJrQlY8OugYL0LgEaWJYU1To-tJH6sivYx2zB0tN_GucTbuxFuw6bnvv-KDZa1HyVCskbQwOip-UqP2Kz-zNmYUEFgr-uXhU_nLgxIGyd4r4qK7lvQyQWeXWv6bmj_J94R2xVgHwJ5mLUownlHrU0Pua6KnS0BxaqhBKsflC9EWRKBqnb1DuRrqWVq6TQHQbQqhTpvhrqiyASbDkvDnbJL-RFDKwtF_6w-OD0vXRdQqKJSgKJR8Vr9TvIUjeXfYIdA5CBPeYHNQ-q7LUtCS5RSf6UZfFZ80E1t9CBSVChUIxvXrFdjnRE8DtZzFiL414Yy2wTK8hnDdgGfcchH5VcpTM2C9GpptxO1vrOLSmL_G4X5y6wJmCYAk4nbYypdT8CSlTiDlfW0ZSBRcQtmjkXQPsmWrb4Okhe1VKqEJ2Pk0U5DaUCORSTG3IJm9SDtcEvpEDB8OYigHpU-xow-XBmFS-I0uTniMLuwpwsxPo6flfZxCqh2J6PkyuOKC8VAXFYZTMkP4BjZDlx6vKRyE9Tm-KZo4bhNBsRoWGgGsbPsV2M3wHIiCMfS4Hkwn3h-hTfF-U8WTcheKrA-7TymnQvKcN8YfDSvmDANI6x8AdktPFqTK7FIfsPhc9EHu_l4ZsVvfUPnkGNSEiH0iH12rfWzmxW4jMqabTbKFOBnf61-QZGvT-32L3kyGzwYO3FDVnPVdDdkiZ4ODN2Avez1yERggTrVOPFmKa-5AOCiQjYK3teEVfYGCfpP5HBTjhu9utWFTByBe9OWkx5hEOq9e0tibxJEtGW6AjJ2nCWQEjr_PCDSf-a85as3dfc8gKQQAReFr1sZbCCdBn3IFcPrRNb8Es6I8UlHPmkRZQ4CJjF8cKPshUZ4ff_iLbLVCyl7tqE7Z5RGlVbF90xV-cG-5Sr2r9SeOhbKCPXlNAgjiqID2E1N9xKSJqdGhV_NfppGlOs-XeB8XSka_lLM2CGcE0a6yHnrMHSTv7ijVnO8xIzztqJigbzSvbXz-7AlYJX7UxYO-rTshLB90c32mjkIcq5_i1HaPQ5q2xT3ZrsdAWZsGvEAxiY0pdknl9gqeOe5x8I3f97LV0YlGrMHwmGwvXUMZAzrf10sI6CyyCzidqArOtXxQ-jjqhs30UG2oulF3yDYi-XcKVtzD9uHPliwbO3Vs2RgGc7rwN0Jzx5ERYIQenqWwOv9kuPiLlJhiviqs9hzIe7_aPqUgosYxDk4MI7RF6Y8HrBhtdcES88sRYFkgyw1yUJaE_b1RIzF4M9OsLJIf6KynXeRLhucap3fA_X_gzYw_nvqoeLlUF8_brdF7ZaevGjleUHGlCOSiYl3CfFBZSaZ9IJsXxUsU2NReqbrgWQOli2RV5qsJI1xkmJ2Z8CYkvEysHQlJUmaKH0oeIKAGRgvnLBA_CV77qYui7fa8K4nppR6QZVQUnwK9DaFQ_uIcrcoJgf_AIFH6y-eoncim6qBHQ9d5oXMD_6P1SuNzaVVEuF-ROG3CazxhSRXkG58P00kYChtVu-3kGE2GK8JIXGt5ej0lo7SLAZomrzR6n8w5V6KlsVyZx0iezXx3NvjwabgNNFjJmsllLXhR5xOwqC4hBLeznBcecgAIQYwTWEaLczC5e-mOulavvKntKgfQQzcHoVsvXRkJrXNNHAgJ9W3CKg5KD6UdXvIMaVgJItY7mAJTxBKmi00wCNWqtSO15a-ohr2dUhPX0T4jHzly7ntSoEJMuhCfFoJYwnGaVGlukxoEN-OviPIlSy1BtOusXxrePD&opi=122715837)Learn moreReplayLearn more