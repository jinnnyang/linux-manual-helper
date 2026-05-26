---
title: "lzip(1): manual page for Lzip 1.7 - Linux man page"
source: "https://linux.die.net/man/1/lzip"
---

# lzip(1) - Linux man page

## Name

Lzip - manual page for Lzip 1.7

## Synopsis

**lzip** [ *options* ] [ *files* ]

## Description

Lzip - A data compressor based on the LZMA algorithm.

## Options

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

**-b** , **--member-size=** <n>
: set member size limit in bytes

**-c** , **--stdout**
: send output to standard output

**-d** , **--decompress**
: decompress

**-f** , **--force**
: overwrite existing output files

**-k** , **--keep**
: keep (don't delete) input files

**-m** , **--match-length=** <n>
: set match length limit in bytes [80]

**-o** , **--output=** <file>
: if reading stdin, place the output into <file>

**-q** , **--quiet**
: suppress all messages

**-s** , **--dictionary-size=** <n>
: set dictionary size limit in bytes [8MiB]

**-S** , **--volume-size=** <n>
: set volume size limit in bytes

**-t** , **--test**
: test compressed file integrity

**-v** , **--verbose**
: be verbose (a 2nd **-v** gives more)

**-1** .. **-9**
: set compression level [default 6]

**--fast**
: alias for **-1**

**--best**
: alias for **-9**

If no file names are given, lzip compresses or decompresses from standard input to standard output. Numbers may be followed by a multiplier: k = kB = 10^3 = 1000, Ki = KiB = 2^10 = 1024, M = 10^6, Mi = 2^20, G = 10^9, Gi = 2^30, etc...

## Reporting Bugs

Report bugs to [lzip-bug@nongnu.org](mailto:lzip-bug@nongnu.org) Lzip home page: [http://www.nongnu.org/lzip/lzip.html](http://www.nongnu.org/lzip/lzip.html)

## Copyright

Copyright © 2009 Antonio Diaz Diaz. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **Lzip** is maintained as a Texinfo manual. If the **info** and **Lzip** programs are properly installed at your site, the command

**info Lzip**

should give you access to the complete manual.

## Referenced By

**[pbzip2](https://linux.die.net/man/1/pbzip2)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Meshy: #1 AI 3D Modeling Tool](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C7vPcjMcBaumXJ-GatdEPusCTiQqdra39hgG5v9LcqRXKwYfcjg4QASCHifUBYImLxIT0E6ABiMvZninIAQGpAmAr9L-Kv4M-qAMByAPLBKoE3QFP0GKjigUVzZUdQSA8MiJxmZh4qFKIRcNPEPEeTLN2vX63e7_uYGMoAdUW1RXOQ62Mqqrkc1T6VXUwtlTd8NE4AuBfbbwOcVzDPQQTMu6GUXlaHx_CH_SdA1lqY3GIhpY06yJrlNHfMpMGrMlMOIwwIG7wDUmQPnMuKZN-FfZu27PB0O7HKaPj6HC1czCFWa5C8gxDLz5V92RQJfWoYPlzGKOITcq8YYHSeQP0AxDMSpIlecMaUj37WyNrElYUyJNnBqFf7NK7Q_AB3o16iDIyrOBa9V-iJRgbtZiC8cAE9ZyAtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNmTg7masZQDsQnJcWGTNdjnO4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJKUMgNAeoNEwiflIe5mrGUAxVhTS0EHTrgJKHwDQKIDgmwDo3t_vkY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAIAtwEASCjkyNDY0NDU2NDQYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE&num=1&cid=CAQS0gEABaugfTlwK7wLEZaHc-nJZyIpQN9vx-SiAyaorq9Q456HXpL1XQrdXAY4iUlpJcZgex0lP7ms_4YOyry9ZHR3VRXUK0ziDiHdGZRVUNNqDl-cOcD6GH89YbTZNzDVwOld9KNRL3uTjz1JXSmOMi-qGCaX9Nn_cIql7ctx0iHrgbtk9gi1HZRYZq6RyNbmTQ8i3bPS_4quiuJOngz9cZb1mG7JQ2TfqSo9Yh901Zdv91Uu4YisNeIpaVcNN6QElbTFuiWg4abkJCX7T1yHyoyv3IAYAQ&sig=AOD64_0Mb0sa5cx-C8iykq7sb1rM9kIfuw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE)[Meshy AI - The #1 AI 3D Model Generator for Creators](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C7vPcjMcBaumXJ-GatdEPusCTiQqdra39hgG5v9LcqRXKwYfcjg4QASCHifUBYImLxIT0E6ABiMvZninIAQGpAmAr9L-Kv4M-qAMByAPLBKoE3QFP0GKjigUVzZUdQSA8MiJxmZh4qFKIRcNPEPEeTLN2vX63e7_uYGMoAdUW1RXOQ62Mqqrkc1T6VXUwtlTd8NE4AuBfbbwOcVzDPQQTMu6GUXlaHx_CH_SdA1lqY3GIhpY06yJrlNHfMpMGrMlMOIwwIG7wDUmQPnMuKZN-FfZu27PB0O7HKaPj6HC1czCFWa5C8gxDLz5V92RQJfWoYPlzGKOITcq8YYHSeQP0AxDMSpIlecMaUj37WyNrElYUyJNnBqFf7NK7Q_AB3o16iDIyrOBa9V-iJRgbtZiC8cAE9ZyAtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNmTg7masZQDsQnJcWGTNdjnO4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJKUMgNAeoNEwiflIe5mrGUAxVhTS0EHTrgJKHwDQKIDgmwDo3t_vkY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAIAtwEASCjkyNDY0NDU2NDQYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE&num=1&cid=CAQS0gEABaugfTlwK7wLEZaHc-nJZyIpQN9vx-SiAyaorq9Q456HXpL1XQrdXAY4iUlpJcZgex0lP7ms_4YOyry9ZHR3VRXUK0ziDiHdGZRVUNNqDl-cOcD6GH89YbTZNzDVwOld9KNRL3uTjz1JXSmOMi-qGCaX9Nn_cIql7ctx0iHrgbtk9gi1HZRYZq6RyNbmTQ8i3bPS_4quiuJOngz9cZb1mG7JQ2TfqSo9Yh901Zdv91Uu4YisNeIpaVcNN6QElbTFuiWg4abkJCX7T1yHyoyv3IAYAQ&sig=AOD64_0Mb0sa5cx-C8iykq7sb1rM9kIfuw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C7vPcjMcBaumXJ-GatdEPusCTiQqdra39hgG5v9LcqRXKwYfcjg4QASCHifUBYImLxIT0E6ABiMvZninIAQGpAmAr9L-Kv4M-qAMByAPLBKoE3QFP0GKjigUVzZUdQSA8MiJxmZh4qFKIRcNPEPEeTLN2vX63e7_uYGMoAdUW1RXOQ62Mqqrkc1T6VXUwtlTd8NE4AuBfbbwOcVzDPQQTMu6GUXlaHx_CH_SdA1lqY3GIhpY06yJrlNHfMpMGrMlMOIwwIG7wDUmQPnMuKZN-FfZu27PB0O7HKaPj6HC1czCFWa5C8gxDLz5V92RQJfWoYPlzGKOITcq8YYHSeQP0AxDMSpIlecMaUj37WyNrElYUyJNnBqFf7NK7Q_AB3o16iDIyrOBa9V-iJRgbtZiC8cAE9ZyAtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNmTg7masZQDsQnJcWGTNdjnO4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJKUMgNAeoNEwiflIe5mrGUAxVhTS0EHTrgJKHwDQKIDgmwDo3t_vkY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAIAtwEASCjkyNDY0NDU2NDQYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE&num=1&cid=CAQS0gEABaugfTlwK7wLEZaHc-nJZyIpQN9vx-SiAyaorq9Q456HXpL1XQrdXAY4iUlpJcZgex0lP7ms_4YOyry9ZHR3VRXUK0ziDiHdGZRVUNNqDl-cOcD6GH89YbTZNzDVwOld9KNRL3uTjz1JXSmOMi-qGCaX9Nn_cIql7ctx0iHrgbtk9gi1HZRYZq6RyNbmTQ8i3bPS_4quiuJOngz9cZb1mG7JQ2TfqSo9Yh901Zdv91Uu4YisNeIpaVcNN6QElbTFuiWg4abkJCX7T1yHyoyv3IAYAQ&sig=AOD64_0Mb0sa5cx-C8iykq7sb1rM9kIfuw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE)[Meshy.AI](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C7vPcjMcBaumXJ-GatdEPusCTiQqdra39hgG5v9LcqRXKwYfcjg4QASCHifUBYImLxIT0E6ABiMvZninIAQGpAmAr9L-Kv4M-qAMByAPLBKoE3QFP0GKjigUVzZUdQSA8MiJxmZh4qFKIRcNPEPEeTLN2vX63e7_uYGMoAdUW1RXOQ62Mqqrkc1T6VXUwtlTd8NE4AuBfbbwOcVzDPQQTMu6GUXlaHx_CH_SdA1lqY3GIhpY06yJrlNHfMpMGrMlMOIwwIG7wDUmQPnMuKZN-FfZu27PB0O7HKaPj6HC1czCFWa5C8gxDLz5V92RQJfWoYPlzGKOITcq8YYHSeQP0AxDMSpIlecMaUj37WyNrElYUyJNnBqFf7NK7Q_AB3o16iDIyrOBa9V-iJRgbtZiC8cAE9ZyAtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNmTg7masZQDsQnJcWGTNdjnO4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJKUMgNAeoNEwiflIe5mrGUAxVhTS0EHTrgJKHwDQKIDgmwDo3t_vkY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAIAtwEASCjkyNDY0NDU2NDQYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE&num=1&cid=CAQS0gEABaugfTlwK7wLEZaHc-nJZyIpQN9vx-SiAyaorq9Q456HXpL1XQrdXAY4iUlpJcZgex0lP7ms_4YOyry9ZHR3VRXUK0ziDiHdGZRVUNNqDl-cOcD6GH89YbTZNzDVwOld9KNRL3uTjz1JXSmOMi-qGCaX9Nn_cIql7ctx0iHrgbtk9gi1HZRYZq6RyNbmTQ8i3bPS_4quiuJOngz9cZb1mG7JQ2TfqSo9Yh901Zdv91Uu4YisNeIpaVcNN6QElbTFuiWg4abkJCX7T1yHyoyv3IAYAQ&sig=AOD64_0Mb0sa5cx-C8iykq7sb1rM9kIfuw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI6Y2HuZqxlAMVYU0tBB064CShEAEYASAAEgK55_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXrqwcpzRBJpgipW8kE3WDvXe7e--N7yp-7me2QlMzb4RMULJn7Q6XTZ_wkJzHQardWOdxCP3LiIUWlbGCuCdvuIic8ZfgwMBIskP8p3D9CflDGYD58AsjsFQMunq73HASEZtibRDW53CzL__E4DrK_OuYdaDIaCnSMRRAHGDNxtiXTpfkafoDE2aMrGnGm18wGkjKb6R4HEMADdlFi9kXvs7tCDpaHWbZNqucvMg2p5EKmJ0WSGdE5aWiHsf_-FLgPeA5crMt77OpnlHvtPMLxBXwUq_Kx3P8Rslo14Eki2w8KnhLRz8tZ45afeA5H9HrR9IZBLK5mJMQO6MlbOu0yePeWZEI8cfUviLOulLroke7V9Za7zEqMQIfwAnWo8BF1QNMj5dbuhdcdvWkikNqPZ8dpok1ZR7xNm90mU7Rltmb7b45LUku1_MUu0QkOZoWyOct7sw5jZSPVzTJN_h95uIm99YoF23hvkLkIm_wuxHF6CqZuyzQd7p8W2wXPIVff9KGYQYbfthk73_Nu69Kte5mbbdyNZrN9dr0LLFqCbd63O49ZMZmwHWTU8a50j5N5WG8YlJUIRjAS25gHkYV5OlW7yGNW6znpGliXiJY4mhXnVnufxGnzTwvujhFbdoovuWkR1D9_FpdcgBAbeRLV3v62xLT_dFcSVK9f8g92d8z_VHh6PsFI1jKHyRvKeU_zcJ5PrxmwQuCet8lzArTHQwy-vrBaDxcg09DWBffKFWtnU-U--z-lEgzOJtEzd5iTBJ21YS8SgLsE3PO8T4yuNfCGRlkzNvUXbW-gfMK4orVV4Nywv_cHMjzgwr7j9NnStPC64bH3LTlkwNv6ZiWAmRfJpZDLnYTTZkflupfmn3z5JjjBxS0e8pMGxc0vJmoHgdihC_PQyD4nXKezipWnA9Vt9ocnz9THOuNmCc8Zze7puvatd2dJe2tFOWwq-7TK71wi3azMyeBUqUj7p__oyfKL4CdOvb2ajQDrZjCKJzmR3kqtWp4Kxg_LU7Pk0mBmhLVx4Tu8i5eduI8HfNq2SWrei-JxMJAkpH8ZerYsbb3tZFzZX3wCSpmpkkwEPv85DLbiUpj2w3n3QquvDz0e45TtIiNKa30nFzSRi4JTqHRw0dBxZpEbTUcdcSjoyLCEkVdS2LtfBrGeTtV30w-WNPcmqlwyQ0C-_whjmDjiiZVHma3ELPIg73ENsiKN_pqXZw8D8jaVfl0QoxlpYcYlvujCUvK1-ZTDz3WM1gf6CME3bjY7eSNXoFJtGxryemq0lqHcNNEtAJbqqdbrUh7WQ55XFQgBy4GeAJQXPUaOa46AXlRdq32ba61JYSpv6-8qUgJ_TSdBVjWYvLfPH5BLJHVXoAiMYNqleYLkWuTQuvepOAUjNgX8o4t5g_yplHE_qQfrtxUaebqefxl86YNw40_z3JOkpU2IPZlCP_NPd8MIetr2LNU3K07yJTwBVP20nFuWC6qfPPvjy5jl047ReAr6Glh5-0Cg6LdIjfVOqUolMOdKDJEwl8OlgIBl-FVh0N_9yDJn2KTma3fWM-evBYzc-E5hGer3Q7_c7Ym_B9iZz1e_vxmQ3GzgKTzu1vlAPBncIruPQ-TtgfqhGilnyJ_MCAwZUPQ1JVBX_E_TVgAF1aJclWmMFQMNTsLEKOY4J9rbvChJqADvdr1Dr3zJclQhNwmR09c9O_euk5xC6wGBixjhsIfapa4Hj4ol_LRn9BoVejHpWYR_sri2ckMIofHcIZr6S1qt4YRaupW2VZuA-BNDSnZ8EYGszx7F5ezV6SAsBf6l6jdxCAWfQZgEB7ad8FcFH1d68kzmgojtWj1MFCkki0Jk36SWmT8372ocpRtELvXy3iLhrsSStPRQTD0shrGWmerjISVfAFs0yRwXqOxxmg25jF_K6hM1DgWwvDgY0eOE2U9vGcIMZ5SVZAdSY7vrVoBge41h2Y4wwgFER4E3c25NaP3TRSXDg4D-ALw1wbr2kFxBd_vDxqJcClY8yRFbH0o7dYxgGLeEVb4L9tT4nT7V1tvrH4hPPP_iN3oHZJxCFsNMmH5Tw5IZppM_fa4H-0gZRMVcqzuE88LZoSeqe4BFdxqnAwdNppKAxcc344I98sZylZGtXvdCZ3MV-gMqXrxm5nf39LqFIu8AIVQQ4uzMkS6BWGyvQisC7giu8fn1jh-gIIosvf-fljBqHvwa1H_WmI4WUqOKoLZjzX1ORnVfpaSpp054J6U1khJpUm-59ecWEyWnGJtE5BsJSBzZ5taeTnwnCqqBxztA1DATF9_mghS8q8MlDcSbdp5TApqLOfUJG4TYJ_BQgvxHBpisYZrnAIKeFTIxMoWwtakfeYHLh1LQ3OKfzQcgrGnVXKxkBVV1IJsvShw-VUDMi9HvY7lwA3HFTBqyopY4AYcmi2phbC-BAFZuPat8hty4NoXNfO2u4OWgtFHgOHk0sIBLLFBksjJpag&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSPA1G5Bv6NQkITfz5FjixmzyNWJimXbZzummjXiItS7_rgXS3H-m3-34VuJdoszbPK6iEajmOZQbGGgZ7bvgwCVlzOqQ)