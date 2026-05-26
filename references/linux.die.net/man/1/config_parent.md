---
title: config_parent(1) - Linux man page
source: "https://linux.die.net/man/1/config_parent"
---

# config_parent(1) - Linux man page

## Name

config:parent - Configure parent proxy caching.

## Synopsis

config:parent [options]

## Description

You use the config:parent command to enable HTTP parent caching, specify a parent cache, and indicate where the proxy should locate the parent.config file, which contains specific parent cache configuration information.

## Options

The following options are supported for the config:parent command:

**status <on | off>**

Enables (on) or disables (off) the HTTP parent caching option. (The default value is off.)

**name <parent>**

Specifies the parent cache. (The default value is NULL.)

**rules <url>**

Specifies from which location (URL) the proxy should retrieve and install your parent.config file.

## Examples

**Example 1. Enabling HTTP parent caching**

```
traffic_shell> config:parent status on
traffic_shell>
```

**Example 2. Specifying the parent cache**

```
traffic_shell> config:parent name www.example.com
traffic_shell>
```

**Example 3. Locating the access file to specify administrators**

**with access to the Traffic Manager UI**

```
traffic_shell> config:parent rules http://somedomain.com/path/parent.config
traffic_shell>
```

## See Also

show:parent

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXTz51zguL7jBmmDlGOy1qLoLDslH3PSaf8wC17rRpKAr7WzSyqD2ThtAOmvljxo8R7wCMSjbTTJxA_WaFL0gRfTHS4Cs_obFJ5cHRG0fp0miT6xMvwjAr73xBK8KtMMHOWR7H3ALhqnK3CW2sq5v6XZmFvfXKVVyNAK69nHAWCwKoe8tpqoz7OsbgrxMwwBNEzSvLqU8s_wECb1LypCn9HY-Pcuej09QTABKNbg_qdHs8kMPKwpL7LqNLl_OaRg9IIfLjVlv8jinKqCedMKvN4kDtoEbLL_MN7WcuQUvD027ja8vyR7KlI57rzQfSIVyUgM0vvqj0mhmh7h1Qudu-K_apWD6GxGqbctgivWcBbeiweR9MHxjB2tOsO_RPCUDAefETVseyiwqtvA1BckaVW1Q9SDmqAW_IU-og1aO1DRnHkoqSNcg37e-5T63e6-Vc2watzVympCoGF8NqkNEN82MlFU7OqZ8hvcvJX-ojukcT31JBsm6bcH2ipoOylGzdfrSmKj_KNjOI6vikVodvW8eNJjDbsrsco5BLy_7qljocB1IFCph5hJ_f3lH12j31Rw7YwVYP0_SMP87Lxp7_aqqXsDfk526o-UHtuRYQQTCG8hZYRP4svgpFtvhFPovJrc86mS1bsxSCDZatUixFL0UWEwKpZ-Z68CDJfLfb1Z2HHMRJrN8ICByOAOI-tsv6DwBKTpib4i6JLnyrjon42JnXXItecvUa31MQcnpehetPZFY-3ZLiZ8xy1eQkG9NtNSUdy0J13ty4TkK_rMM7Alt6OusPh1tZ0RLCXtlZaJXlClhgrsEzOfplJITMyvhAscaEe0gNtzj8IOmgk6kwtN7Um_kKbawqVu9hpe8Sj_JI9cvrbDYhTcZNrZEu5GxppUZ2zKErJuFdsgCbkiujDxZaU0c5q7BQUNyHhTJc677_p4EVcHkn7-zzYbqvnZm_VZJUC010_7Y771kP1i_uw1Yh1eraUhyqUMGrnBnovCTwfLVPqcwkhoEulIX_M9gPItjsaTDeW9AVOOMuBKn15G-LPK8CSVqzdat9usLJ3er0IcwWpmBfosEwpqOxEsgUEOWPiDKznbAuPMVIAirrSEOO-kzAmZdOv1nP-3-StyyX0VaLTQJ3eDIltBPkUZWYR7IlzS1Qk__2gIL66bDPiVKuKGCwYJ-v-c4rjAopu5JpoMhoDS3C8J8OxuHzfAXeDRcA-JI-DktSg6lNMPY_x-sZZGR8j8YKVyl12-CUpfYwdIZvS53y--n-Uh48eBFXpT8LrWZGANaqCcVcsqNyECFszLCwwFEk96Y5_XKL5rO9RSZwwlimJxH5oAVu7IHg53b7p1ZxCnvkfmjJrDphQOFGHG6mrsJI14Jv_3SSjH4ufjC2LGVBbskAwePVY8vfsbXq0IlaGbY4LJCqTV5xiUIRQr0z76nDotN_RThFGNxMVCU-rfDrPO2p3AXFdKCtRdYNmETPL5h5rq0mnmJPQ6XjlrVFzivzB2EIfCWOvAVbHImgHQH-p_Ilc4MgVxqYwF9iSGvX18KBChyrXvf9Cw29nG3NXR4DQhuasnuBe3Yt2pMlXL325KpALKhKQZmeEBQm-MFePgBi6QCgbw8AJ5a8LpzFoyF11NVHLkd2HG5CNFmzEhnmhUcbcA1ID2mWSYhtYfAHFUR-_7srpCyN7JOrpqDrFUihkIiy5re2Hl0LOevFly4ZJ6zZwob45fRpo-bIzXlLEaD9apLhIES5jYtUiXnpxFWTu8ohdAc_3JQGVw2XYJyUuSfzaodpnxoMdpEHPDjpnZo0VROS_-jjQ08Ou4NDsx65yrXwt3qNT-IL1sWuNTv6bRlOg6WtC87DC9mzgfdrNWBXVjTbpfOOhKkSdgqVhZiOUvHT8cFvSKCTBJ38NSk5UZMerKNRslxEZIn5YENi6PIKra5wtlEIdZjwpNMskF4Qzm1GKjqyivQAA3WAzNg9ntmzFgqpj63C8LXRRKn72FhKcwXPZV2Koxfz1EWxbOMoeaRH9SIWGrFqq7-urZZiAKJnbX87NTJVHN2ugjNGOQDPIfoi290s9c7W9cGiVsgGncaG-U9QGpN8FlU_WmRMQWVWwvFYmACyCyLoJ0j4NYgY-62tWWilr3un93lMhk2yXz3HDWy-Facpl1iIOjz_fdaDjUeZYrn5gFJtj3vIhBmnD1TCtr4wQVdksGXoC2tyjHJdNVTniEPwDJE_9eFR4hF8ygx3fSsdhCdDnLpzA7KOibvdUBAtP4yGOJYQLcIgd3o0bG84yprOhF7speSnfF7KbBCP7ymoYOU-MIT96p7F21zVKAmb7zdCJVpalbZSmO_E16HeHhf3KlPjTImIrRI7CYIdo6UsLmv6rqryUQMJdQPrCtwCU4ZtHQh930XWX-6JWvPpfSnje6r_QAdUH8wunHBdaUkBjQA99jHbKJO-e04WW0rD03o8AgsUY77MiNGp51uM&opi=122715837)Learn moreReplayLearn more