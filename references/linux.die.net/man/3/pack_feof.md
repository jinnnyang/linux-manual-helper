---
title: pack_feof(3) - Linux man page
source: "https://linux.die.net/man/3/pack_feof"
---

# pack_feof(3) - Linux man page

## Name

pack_feof - Returns nonzero as soon as you reach the end of the file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_feof(PACKFILE *f);**

## Description

Finds out if you have reached the end of the file. It does not wait for you to attempt to read beyond the end of the file, contrary to the ISO C feof() function. The only way to know whether you have read beyond the end of the file is to check the return value of the read operation you use (and be wary of pack_*getl() as EOF is also a valid return value with these functions).

## Return Value

Returns non-zero if you are at the end of the file, zero otherwise.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)* , ***[pack_ferror](https://linux.die.net/man/3/pack_ferror)** (3)*

## Referenced By

**[pack_fread](https://linux.die.net/man/3/pack_fread)** (3), **[pack_fwrite](https://linux.die.net/man/3/pack_fwrite)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVjpPDOavyQ30R2aVyZL3uYvk9EbD2XAmjqdHt_JuiT2-V9TQfcf0YeHhAkFGb32lYfcVeAZUFChmY81ZcRqfsLbs1oKGmbolF_hW5-lPthPVuZbm-sTVYEkX7-4jNa-CkNGEgSTThqmBC0J2y07xF0Xjfh5GkWSs0VLUJ9jsS3UPKIaRKU9MVQqj0yEzFwcCzuZmQDtxk9NMTHJA4foDO7XxqGt0qp_a7jmnK8x-o-k7KkIHJ0jLni4uSdN7TTABRgqTH9gmGTdmMfwzWh7jM8Y8V9_krJdBenpjU2zDvD3TPLTl17ws5IQ_XQMkTZxSWnM_zdDmJEV3ccQCRLaBJf9jFHkmFQeAZgBK4OeX828eUPeqDjP2YaLiku7vJ8rlhQnlhYlbfwsEwsuJs2vA47a-ib3bICQ2B5TC17Fks-NyZIF1cbL9Uy8nxFcI8RSZ1hu2PqgNyPycIEC9ef3M4NQxt7ShWtmuHO8I_Ym0dzKd55SMiyLcCHmFXgX6-RtVbA6k9WJvIRdJs_TTb1Vx00PIMeGTFHnaV2xgjsHlc1ZFLVPZ9HoLcGXZuPMDpte_jjGqpTVXrB5Mjk_iQtrFjMxRntpT5C2XKNoSrP-KCyVd-kaH-shQEvvfISsm1FaGNpAhLwV7VgSjqgW2FiwMojzhCiYUJqBPWcy5KIG_qx05GNfz-SM3AM14JdlDhWlJWqwLxf7GtsOF-0o7ru0o4yj__UU0GAECvvaRS2vHGBRv7D3-aX6qb60E7EnDKq_6XOCGCRrBhktdvEgo2o_tb2-HRXfd6_tf2vbgMAXpr0dXGrsHGKQUqrGIvYysdVpqSVY_MtkUwT9k3O8h2RfnwOYK6DUJVtkTZdRIDlUkEzLJHzrmLX900zTCT34hsv2ItZx7ywDT-ur6gaPh90TE3vAHx8ZF6GW78-aCo4YzuEsZ_khykhjPBBqT9S-xLb3q3WTql6qC-F8AxvSzUg6t6CcQ4XH3kiKeBzK_eQZ3y0kgIFzjbYm9RJB5JWVQmhseKUszygwnLigW5lem-s4WMvpG9F3dyualOYRcLw_D6YUYv93VUd945MrJ8ucRIp5eVDkXquIxBVX3iay5ni0uWMFz2tO22S1652HgCLJ35HlQOhdqeQjPUfrVoEpaHBK59TQAo9hYB2ZPRW-VmSUBoGYT9A53BJ3ltPv-HylcEZS5jUblwgk_nljz5Bn5XTcTXkIDMUMx-VWdpDGL80Ktdu0SDkSJCyX86R4aMvHiKiirFojMEZp-wNLwoQDzHzHaf1xjUE5XlVvn43EV4QuiqWe6hMM2brKEzWoPa6fVamcAAW0mWy6CJ9Xgf_6CyzE91QV8RMPJDlSFUa8xmnLlphb9FenO5vAJ8r4B1XuFXsAUEeaMJPnLv_P3lpv4rTYp6u1cNkhzjk3ByBPuPKyhPwYe7ROOh-QAD1taQSHuM7jZB5GdPHMZEdmRelQjK8StOxzrIbh4P7CT9BF_xqxDubewfsoXXieaf52ynPOKmSzb68zIff4Vf8pmbvt2fsSIChSGkyyBov3CpN4NCD_AXKTsWTKexrta9XGY6_31k8XMiTG0e3I3DrfKHc7Q7-KZ89Bw3Q1BGukSvVQcxGkb8acEQi263DDJ7vOKcXrdaRrQfmzlAzAPgiSwWThJGOziAAM-_7udtXjinIEY30z5XvVHWG7e-TfZfkk8T6BebgXWn6On9mJnMowTI5PMwTSzP0WvAcyiSomJjLN6FHeER_RCUlHZaK0qzmmxXZ0Qzeu_7U-IKUS0wBqnEfhEPy0YWW4eDOOmbQTJPHyJ5fzXnQ18wW_4aIixWiahiBKgOI0GTbSaTQ5pimh2n91ldnib1I5kRmW57x0AI-Q8xmUAm28-y-dFp-cDw6snsiioylT9N1wjp3GPcqvZue_Ju06zZRwtHmL_6t55JObeEMcOlSuNqFaraBuOiF_SikND0VKJR1S6kfj6dZtji45o7KC6W_W4SyqJiqa0Rm62NNZtbznPZnwWUupZI9JAErS1XpcM3XaIPXLfAjOtsED8bwGfn8y1pGFX-h3m0yV2qVSKYrsg2Au3b_jj7gpdL7c4zGjkYsY6AydxMAzZsJMIYHlzP8iZHjOUVQ_tf2Tlv6jjbVNTnkTcge6noYHyVENmYrCtYoxD-STxyhdFvRN-lqOwNc5bBsWIYw4gWiXgcSdHNRy3jraYIHUdGh9l-5cHAgKF6FK12Z9XBbPi9ZD1ZHpYssRlZXjXIKLs9r_0Z5aOOUQwzxO1-u2xYcLCk_MBzw8ZFQdaaSVHgzJqL7OpBYvWX7Lx9oWlEzILFHr3FTAmt6q4bcVUG_BrZTdRtPP270JGQr1QYmJ9FLtzEGcJcZz4tV3Z23nHc_Dln9-DIC5EmXdS0JX2TUz8m9oroQjzEw-UUIDRaNDr8UttIUG0XtuVt40u6Jy20Fj1W_uiC87LhfesaY5kNei-I3SkssKB01G5lvaN1qPz-ap61dSKEK01wTi_U8ICIEGUR1f20XYd8dTVI&opi=122715837)Learn moreReplayLearn more