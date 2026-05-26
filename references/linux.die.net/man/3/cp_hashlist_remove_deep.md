---
title: cp_hashlist_remove_deep(3) - Linux man page
source: "https://linux.die.net/man/3/cp_hashlist_remove_deep"
---

# cp_hashlist_remove_deep(3) - Linux man page

## Name

cp_hashlist_remove, cp_hashlist_remove_deep, cp_hashlist_remove_by_option, cp_hashlist_remove_head, cp_hashlist_remove_head_by_option, cp_hashlist_remove_tail, cp_hashlist_remove_tail_by_option - remove mappings from a hashlist

## Synopsis

**#include <cprops/hashlist.h>**

**void *cp_hashlist_remove(cp_hashlist *** *list* **, void *** *key* **);  
void *cp_hashlist_remove_deep(cp_hashlist *** *list* **, void *** *key* **);  
void *cp_hashlist_remove_by_option(cp_hashlist *** *list* **,**

**void *** *key* **, int** *mode* **);**

**void *cp_hashlist_remove_head(cp_hashlist *** *list* **);  
void *cp_hashlist_remove_head_by_option(cp_hashlist *** *list* **, int** *mode* **);  
void *cp_hashlist_remove_tail(cp_hashlist *** *list* **);  
void *cp_hashlist_remove_tail_by_option(cp_hashlist *** *list* **, int** *mode* **);**

## Description

**cp_hashlist_remove** attempts to remove the mapping for *key* from hashlist *list* . If **COLLECTION_MODE_MULTIPLE_VALUES** is set all mappings for this key are removed. If **COLLECTION_MODE_DEEP** is set the finalization functions set at table initialization are invoked upon the key and value being removed.

**cp_hashlist_remove_deep** is the same as **cp_hashlist_remove** with the **COLLECTION_MODE_DEEP** bit set.

**cp_hashlist_remove_head** and **cp_hashlist_remove_tail** remove the first and last mappings from the list respectively. **cp_hashlist_remove_head_by_option** and **cp_hashlist_remove_tail_by_option** allow specifying a *mode* other than the current list mode, with the reservation that synchronization behavior is determined by the list mode and is not affected by the *mode* parameter.

## Return Value

**cp_hashlist_remove** and **cp_hashlist_remove_deep** return a pointer to the last removed value - which may no longer be valid if the memory it points to is released by the finalization function, or **NULL** if no mapping was found for *key* .

## See Also

**[cp_hashlist_create](https://linux.die.net/man/3/cp_hashlist_create)** (3), **[cp_hashlist_set_mode](https://linux.die.net/man/3/cp_hashlist_set_mode)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWN3V7bYFf0JpZ_49cY0VYEV1smdZQ1s--TdUX8ZYkGBtBHZvSU4F7x4XNbJQpoj6wWbt3ubeZITNn1r4yVRV8Hp2crkuD8MdfDjQzwlngBk76cBOJdlE1EZ1cb23t177gQM8mYUIZ8CgGI_pvlOcr4j4EYsxMyO2N0x86saG99KLjLt60dTJizM2P9dtrw1n_-a0Lp1SKdJwidkvRl-yikMUS3mdAcDKWvZlCIQu4FL8mPOC9QuDyXA8cyVgj2jddl0hYap3Tzdp5ppsUecKujWZih-Rtp8PufX60u95p6qVXIzZCGGh4cDzu2-09bhvcgGuA-42yNZFx1YJa-DgAV_iMjQ2Gake6sCQ5xps3N2CKh_MKtUEL7FClMcXb_hEokwM5xwUNXogZj-6u1uPnM6kCpVtHvN-LOiGvSKyxXH9CH0JxOD-IUQ1wXb2DfasO_eeaY1__4lTbbNUTZpGS0zDgJ6Uq0T-RgX9UyhuIHz2fmbNdaj_hy7wxizlK5RWNqxlGeTVJLESHe9jw9VLCTCaphyzNIPDfH1D8nqoXqwSqK-Z4QUUKlHaEqSYfWX0t5GSqPb1GDni-lKsrxYUwNjjZ8I_NiHWlHMJnt_3226_z3sDdEVv_Qp29McjU2wqy1zxuR3ufFx5ZreJIrPwqkzuI7wJJxeckkqORhStj7jTPFX4fxThiAJjxnEPYzBVMCI7TSlbZquOsu92MuEb0lWVh7l2OlxlvIllXbr_lxhBNUfzpHLdO-vqGJWRDq5oQMRbVKuV3UneTwouy-WsH-2s76C1YotwlfaGRzBYWC4SfYWYRarz6ZIWCAHgbbI_7bitAVF1-SbfhvEOgkX8xxvbTDGFe1ua--Je-GZnKh7ejnbM6H_adICv6iMwjOeWHY8BdSMZkLzI84KzoLfOb9Xjj3j2cDiMyYhS79RE1Hgt9bYIPyiEmZy2TXJ7d4aDPn-W0iit7qsl1HAGfmGGj3m8F50u5QcUVhBGvVb1Asjlczex5bLnyitVo8Q39pzKoxANYu-p70WtWPaWe9wmnOsOQgEzUzJFkjmUOiuDSkivFlcnl359fXjUzF-6qghpIbwGg12n-DEH6nLpYQ-c4J2f9Q1X4fHEfjnJ5uQYIpTjQ5QugVCuKSFNOxADsrXbvYqt-3oK_hhu66xIHoExrYbySyjObFgKAjg0cV23k9tHbKLFSTuJnT9n6mYsH4KbqQM4kZiTvtJbZSNbH8d8HXZRVWWrqEDGM5SYGBN9RrRTlBac4Uv47nqSYuNq5ufACXWFO9gClN3VS8XaZzsADXYu2PrHTRhVqfx0xLPMbe366fd3Cjv7TrcaASz2SOPg5ZWEvgcA8dZs96ZlziEtqL8JjtHFIhGLSOmk7JV19wmlWMp92CPt12n8EpWU-gL6sylcFMTPmvV43skJ_vSk7xSq-q1ZL2ZIaEl-lj4uPhCcBzf7Ey01mVEf1jjBoRz3z655n9C37LAWOV1r4W7I0XvJTtgsJzn8nVuQ6awb-GuqchVJMelPHW3v1NhnybmOa0n43shaIn1jU0OYWZptCUMWsV1Q5fbuH_kfy7Q3L0pNNg-VpJ7ygLXleacmahxW_r0a9FlszET7LRW6IX32NP10emjWCCc5BeCsMYiViYplU82UHUrws1IAt2qpCw494K4JoWDXmuxYyorntlosVSck8xJkrpEdNM7HD9RTn-mHeP_noc4kXl96ZgOeYzsWIyZ0OpS-TOFG6YMR0doyoGoSq-KcWzrTtjLLdXYZdsVLAYO8aRoo6NOx9tW_1q-B_ny9I-Rs3uagB8mUbfpMn5Oj1dmEATxpgZvryDBK-Tbk4Qe8Pm0BrgRuXpr90Y6qfwm-YbfZZy8jmlHUBWuPhDEz745IilBejtCQYtiTKmyJHAHM66hV3w0sUMUs_8BlEFjiviyHNrVOBpQJLGLycWgm0UrJzk7QmbvA1yH0DGB8NuOWB-BgjtdESUfheDPsDv1ClqE63qx7n8RVHI1jdQdUGU_0RURPvdD-1WYoK9p4nuuNu-bk6r9tvrmgJIRZ9tBejU8tfgVMTykqR7soGqSM6FBLqhbNr6EzJ_aNgrkYLzSvHdHOAmrunMKjEn_ooWxvXyeIgYsLPOr3n8EyPzEjnoUXhJaOl7Gdc52g-OzKJTaj0rAnR2r6-vQgMvOXp9boDGYHEk-4AArgyrXZXq1o22_6XiJW8vZosdkQszihKho9-GlcaY6zB5Yyk89bB9ZhHFznrovPNlxDDJk1UAhotD7MyhFX_z1EFq-RNSYbvf0oUjja2Hv8NrByqQe3ptOYakmeRl-lrcpVsLqhNNSGFUirUTAjFtplo5yKB86cA1RM_DyEQMMt9jVYkpyh6iAkDvumH0dhX3kw5rYgxdNqB0xl3yXk0qKI-la9_jG1AZ6p63oiO9LxN29T597IiwnpeEj_T8P-7tmnl-_YE2qnq2_DKzVyWshhjuqhZm5YQ7fGZpbtW_dFxuKncVuVpUjhauXj-ZuWX4jPbOvEgZpWyqDrrnve_FcOb9U23sLlvXzNOEz-mwsW7H5kmS7Q51oXqDR517kzdg24gyom6MyTo&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQhLzqJoq09wkt4v3JAOzUV_QnEzAvPGnyVWKRPY9cPWf2NVh3wjMYpa5D2jJTB39_1XbGyj2wXRZJj48KKv1sZMy7B6A)