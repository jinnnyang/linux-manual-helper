---
title: ares_timeout(3) - Linux man page
source: "https://linux.die.net/man/3/ares_timeout"
---

# ares_timeout(3) - Linux man page

## Name

ares_fds - Get file descriptors to select on for name service

## Synopsis

```
#include <ares.h>struct timeval *ares_timeout(ares_channel channel,struct
timeval *maxtv, struct timeval *tv)
```

## Description

The **ares_timeout** function determines the maximum time for which the caller should wait before invoking ***[ares_process](https://linux.die.net/man/3/ares_process)** (3)* to process timeouts. The parameter *maxtv* specifies a existing maximum timeout, or **NULL** if the caller does not wish to apply a maximum timeout. The parameter *tv* must point to a writable buffer of type **struct timeval** . It is valid for *maxtv* and *tv* to have the same value.

If no queries have timeouts pending sooner than the given maximum timeout, **ares_timeout** returns the value of *maxtv;* otherwise **ares_timeout** stores the appropriate timeout value into the buffer pointed to by *tv* and returns the value of *tv* .

## See Also

***[ares_fds](https://linux.die.net/man/3/ares_fds)** (3)* , ***[ares_process](https://linux.die.net/man/3/ares_process)** (3)*

## Author

Greg Hudson, MIT Information Systems  
Copyright 1998 by the Massachusetts Institute of Technology.

## Referenced By

**[ares_getsock](https://linux.die.net/man/3/ares_getsock)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4iUJKnIfDm0lMUgYQcdJ7IBp5UFcpJdxjKp0OKrRAyPAZChdU5ynuw5bgIPMbzWRSRg95RmAEX2TblvZaE37DmLWeMlPLXJ-g0KSQtqztqHWVMsMxODF1jHiQYl_y2B2ZSH-6LSWlQyW3ZQEm6fLjH21edDPHNlzPmKIdItMtjFcAn0-1G_8Z0rIa2YlTLqeArKeQm6migY4R9zpWNNIobmo-Bi850FYI8SQ7_36L1vgNnnt5hq6hTK9dU-H8N5lVwBezJMoolBQvrKVSkimFjLBdtbEwhd_6eeKlkcSv-JyQtLKagTiLH0lNgxxanfJ9jPC_FXtMPCaz7me_YfAH3Pv1B32SLR50BmFjhLN_NEdcfCpCQqbUhs785r3SP870cv4wWn_c_gkVjVXRpko-SFGhuI4ReHV_5IPrIQsiM9R0weJFIbte4UyP4pAehj-f_QkBbUqDXe0gZvUmw0_vyrglcPRoPpE9gzgHrmt0nv901thuFjhI9dwSlWqxJ92s9EaiccJtNTLIfQGPUtGw4GvmLkg945LqnPVaxcclkLF6O_1q5JVP8ohXiry1G0-YZiX2pHGS4SWGntG5klMyXSp-EEbtpPsPL9mMDYSQo2l6NbcVL9E02gb5qz0jV585Eh73aHDpTWUU-PYOjbpz03hlkkYl4LzawUFUSpdQOok6c5FxQzuKYiFvFp7tgu6Rl4Fls1KHlVw9CA-gQb6-qY_9mxovcEi9taXeU5xwoz42xwZaRUdaQ5YRF_5u5EmU5h8noqBl9fZl8IqM3wcNJpaXTuG5brUe_QmT8YCmTTZjpmEcjpZbtebbh9Q-ZjLdytHrtyTNKO_rzbT49pqyQjgZTNqAjuyubHk2a-LB8aRViXzcBIxMdp1DvSdxsEJD43CK5QUSFdbtgs8L4p-gNhZXdQ1uzvV-vcK92sL1LU1Oo93Z2TWZes1VNNB0VvPkXiWbQ_h2di8Tm0YIDDeRI7q48JevF9eD_Q16xG_JDZiJFV906UvUCdN6OaMekBQrxZL-zmO5ObSxAq6IAGcYPtmSrLXjkb1vj9JtcfN_zE__gkxQ8bm3LZQ9yyDg8MtTFwz-NUfxLKsxyvQBnMDNCi6iej5tpRlFDPqESkrWmeBpV5rv9TdYsYryO3SzACbCfda8z8pmY3B8J4iA8XWFmI1lF-nUQQsngSoJTY-BFikxVNx5K_KxgE9u6H0FjJaYG48_xWW93nhXb1KluFJVyfsEbOt1Dka_YdeGRgbjViC2LR7roVkrL6T6BkKLweeYHgxUX01bWoBIOhSpx29eHAfi80xxsJmigDHzIdpB3-FUshUEoI6utT7bwqugqEZjVqBdqe7vJjfOZs2sL98C1ldCnQFGu7VfKNr-8OXMZQw60ZiU3_thr2V2Ft8JdkBmUh5IxxsMbKFpZmEjBD2wQeSR8Ug4NJWdL6M0gWWOSAUrJRTLOddMFgqOdQ1ZoyfwikL1lespjO9Wu8PlovPs6RAuTzSVJHB0nmObLUxlBS3juft9yY75gaM2Q5xc00c_SQYTMWpFE3g8d-JM2X9Wdvxcae6cEBA7TKko0iWWJq21EsDcgrdQqHZAeS-rPruoIaBXcHHW-cZ9zd9maV5noLMV8xgn2ecNo2HN-6ACv8dnY6y6_Ll9ynoWUIqjTkhMWWNTBh96ugWCzhP42Dme9AO7O3ZqkL9JJNmz9IkFPQDev-PgO68UiykekmnzH8GQdH4glB6_jVYtiMyy1y5QK9VvWu1eu7WkPy68Y5rq5zAOBrn4fyHsyMnkg9tBqpTBwSK1sb0a0CmV0mxgJJ2O20387x8WcXdKqCtC2zqDlNskpcLWPWNKVcL4zFjUn827y0chFOmxn9nhNToUyt-32huA7_43xYx82Af1nSblEuR6s-IV5OLfS5_U6TMoF86Fyuttn7v0FaJcC8UhKnVFw9GHVk56Lv98EAZg6uUaOTn2HIjiTfHLCZ7AWvWBjCFoEsUP9VkNxr55eX4lB5L7vnCNFmkSrYyatmJtvwhLCZxXwfEhye79K_pzuzQiOMKVEdMs4B6eemChkaiFhvu4nF1U4o1zJlxNgxGT4VJxS12MEp6Taynr-Sz8GdrqrfH0wxvwEDpVkScMOP9qiP2uuvchQxM7FevtPZROKu1mmcA7q89hwT1OQ8R0R2VpsVbgQA8QGYi05bshhzCPx5FXnTPZiltfFbhZds1i-Cd_n0niFsam8twSOMbYgYJHzTFa1gMokLa9wzvXamIeqEuv9C60XViFC58Hxwlb4tQTKmIi1Tc8SBQWXUc6Zpxr4eNp9Khb5Sq3GHtr3646xKO2-HIe7Dw6UHOn4b5joilOtCvuX8qmQVb3PxXvU9jWQSWu-99q3dkzobfq2MP-Gulz15ZtIaP8kw374FecDUjTYEC1UOoyxPwNbA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRFBHMZpMI3hpzA-8uz5Kr71F4y5Z2J-5x2REqVkWK8Ujere7ARFhxuVwWtSt5xLQgQeDoLc-xl1NR5llptEL_G6Ua5QQ)