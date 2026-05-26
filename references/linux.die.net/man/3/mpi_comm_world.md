---
title: mpi_comm_world(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_comm_world"
---

# mpi_comm_world(3) - Linux man page

## Name

Constants - Meaning of MPI *s defined constants*

## Data Types

Note that the Fortran types should only be used in Fortran programs, and the C types should only be used in C programs. For example, it is in error to use MPI_INT *for a Fortran INTEGER.* Datatypes are of type MPI_Datatype *in C and of tyep* INTEGER *in Fortran.*

## C Datatypes

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C_iQLmbYCasDTIPuj6tkPl-fI4Qqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoEggJP0IsbGBDsv_ZhitBRiEczD9s8Lu_I-RCRZHU_wjxFVXGM-5oU8WqtnAIv9ngIccYF5l8auMj3wpyYLHKKljjEdL-rvCYOKQBgfSYZy_4EqC6oslkclNL2p9lvvJLXDCHqIBdEr5NdEhql7of7gCCFkdCAhbNZEW11PhOKjZJQucPnVIUJsRzAl_pSJZ5JT60PHl9OgdrPFJp8MlK2IR8TxHvIzT6UcmW9tUYL3c06UbddtOVQCPl-13iL09L82bPCroUjoqhlh8gPuiMjoCYLvaupTo1nMCGUeeFVhUGBuPT9gv70vai-R5G7_10Iak_5lwFwWD7HFo4qm8SEnOToQKjABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlix6oC2_rKUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwiJioG2_rKUAxX7kToFHZczMqzwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE&num=1&cid=CAQS9AEABaugfWV7qtwwl2lEKh2q7WYikhuz87-TWh-snDCJDTSR9-oK6EBupVy4KduPx5TTM_evcdsfd1C3ZFSsVaiSP4XdUTScTupCIeYmepUB5h9wjhR3pfx6YZ-ynoUZRULIBdxZQ6cCZYPjpYQ25_H5kju54vHfZjsXbpTzoLEGyQweAaTrpcsyGR1UykXfC_fmq3lWgMXmNAD6VyCaahQlxkHXS-jeebF7qDbi8AaDVFwz9Ty6jBqaJ_lDzpCaZwWKeOQqq3diXhxRgSj7uG32YZQGfmKQ27nGjaKCTeCS0UlES4Qs8-hLnOkr0rcthB6LsV02GAE&sig=AOD64_0Z5CoKJRQMY9-2odh3LcfVleBs3A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C_iQLmbYCasDTIPuj6tkPl-fI4Qqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoEggJP0IsbGBDsv_ZhitBRiEczD9s8Lu_I-RCRZHU_wjxFVXGM-5oU8WqtnAIv9ngIccYF5l8auMj3wpyYLHKKljjEdL-rvCYOKQBgfSYZy_4EqC6oslkclNL2p9lvvJLXDCHqIBdEr5NdEhql7of7gCCFkdCAhbNZEW11PhOKjZJQucPnVIUJsRzAl_pSJZ5JT60PHl9OgdrPFJp8MlK2IR8TxHvIzT6UcmW9tUYL3c06UbddtOVQCPl-13iL09L82bPCroUjoqhlh8gPuiMjoCYLvaupTo1nMCGUeeFVhUGBuPT9gv70vai-R5G7_10Iak_5lwFwWD7HFo4qm8SEnOToQKjABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlix6oC2_rKUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwiJioG2_rKUAxX7kToFHZczMqzwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE&num=1&cid=CAQS9AEABaugfWV7qtwwl2lEKh2q7WYikhuz87-TWh-snDCJDTSR9-oK6EBupVy4KduPx5TTM_evcdsfd1C3ZFSsVaiSP4XdUTScTupCIeYmepUB5h9wjhR3pfx6YZ-ynoUZRULIBdxZQ6cCZYPjpYQ25_H5kju54vHfZjsXbpTzoLEGyQweAaTrpcsyGR1UykXfC_fmq3lWgMXmNAD6VyCaahQlxkHXS-jeebF7qDbi8AaDVFwz9Ty6jBqaJ_lDzpCaZwWKeOQqq3diXhxRgSj7uG32YZQGfmKQ27nGjaKCTeCS0UlES4Qs8-hLnOkr0rcthB6LsV02GAE&sig=AOD64_0Z5CoKJRQMY9-2odh3LcfVleBs3A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C_iQLmbYCasDTIPuj6tkPl-fI4Qqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoEggJP0IsbGBDsv_ZhitBRiEczD9s8Lu_I-RCRZHU_wjxFVXGM-5oU8WqtnAIv9ngIccYF5l8auMj3wpyYLHKKljjEdL-rvCYOKQBgfSYZy_4EqC6oslkclNL2p9lvvJLXDCHqIBdEr5NdEhql7of7gCCFkdCAhbNZEW11PhOKjZJQucPnVIUJsRzAl_pSJZ5JT60PHl9OgdrPFJp8MlK2IR8TxHvIzT6UcmW9tUYL3c06UbddtOVQCPl-13iL09L82bPCroUjoqhlh8gPuiMjoCYLvaupTo1nMCGUeeFVhUGBuPT9gv70vai-R5G7_10Iak_5lwFwWD7HFo4qm8SEnOToQKjABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlix6oC2_rKUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwiJioG2_rKUAxX7kToFHZczMqzwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE&num=1&cid=CAQS9AEABaugfWV7qtwwl2lEKh2q7WYikhuz87-TWh-snDCJDTSR9-oK6EBupVy4KduPx5TTM_evcdsfd1C3ZFSsVaiSP4XdUTScTupCIeYmepUB5h9wjhR3pfx6YZ-ynoUZRULIBdxZQ6cCZYPjpYQ25_H5kju54vHfZjsXbpTzoLEGyQweAaTrpcsyGR1UykXfC_fmq3lWgMXmNAD6VyCaahQlxkHXS-jeebF7qDbi8AaDVFwz9Ty6jBqaJ_lDzpCaZwWKeOQqq3diXhxRgSj7uG32YZQGfmKQ27nGjaKCTeCS0UlES4Qs8-hLnOkr0rcthB6LsV02GAE&sig=AOD64_0Z5CoKJRQMY9-2odh3LcfVleBs3A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C_iQLmbYCasDTIPuj6tkPl-fI4Qqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoEggJP0IsbGBDsv_ZhitBRiEczD9s8Lu_I-RCRZHU_wjxFVXGM-5oU8WqtnAIv9ngIccYF5l8auMj3wpyYLHKKljjEdL-rvCYOKQBgfSYZy_4EqC6oslkclNL2p9lvvJLXDCHqIBdEr5NdEhql7of7gCCFkdCAhbNZEW11PhOKjZJQucPnVIUJsRzAl_pSJZ5JT60PHl9OgdrPFJp8MlK2IR8TxHvIzT6UcmW9tUYL3c06UbddtOVQCPl-13iL09L82bPCroUjoqhlh8gPuiMjoCYLvaupTo1nMCGUeeFVhUGBuPT9gv70vai-R5G7_10Iak_5lwFwWD7HFo4qm8SEnOToQKjABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlix6oC2_rKUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwiJioG2_rKUAxX7kToFHZczMqzwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE&num=1&cid=CAQS9AEABaugfWV7qtwwl2lEKh2q7WYikhuz87-TWh-snDCJDTSR9-oK6EBupVy4KduPx5TTM_evcdsfd1C3ZFSsVaiSP4XdUTScTupCIeYmepUB5h9wjhR3pfx6YZ-ynoUZRULIBdxZQ6cCZYPjpYQ25_H5kju54vHfZjsXbpTzoLEGyQweAaTrpcsyGR1UykXfC_fmq3lWgMXmNAD6VyCaahQlxkHXS-jeebF7qDbi8AaDVFwz9Ty6jBqaJ_lDzpCaZwWKeOQqq3diXhxRgSj7uG32YZQGfmKQ27nGjaKCTeCS0UlES4Qs8-hLnOkr0rcthB6LsV02GAE&sig=AOD64_0Z5CoKJRQMY9-2odh3LcfVleBs3A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C_iQLmbYCasDTIPuj6tkPl-fI4Qqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoEggJP0IsbGBDsv_ZhitBRiEczD9s8Lu_I-RCRZHU_wjxFVXGM-5oU8WqtnAIv9ngIccYF5l8auMj3wpyYLHKKljjEdL-rvCYOKQBgfSYZy_4EqC6oslkclNL2p9lvvJLXDCHqIBdEr5NdEhql7of7gCCFkdCAhbNZEW11PhOKjZJQucPnVIUJsRzAl_pSJZ5JT60PHl9OgdrPFJp8MlK2IR8TxHvIzT6UcmW9tUYL3c06UbddtOVQCPl-13iL09L82bPCroUjoqhlh8gPuiMjoCYLvaupTo1nMCGUeeFVhUGBuPT9gv70vai-R5G7_10Iak_5lwFwWD7HFo4qm8SEnOToQKjABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlix6oC2_rKUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwiJioG2_rKUAxX7kToFHZczMqzwDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE&num=1&cid=CAQS9AEABaugfWV7qtwwl2lEKh2q7WYikhuz87-TWh-snDCJDTSR9-oK6EBupVy4KduPx5TTM_evcdsfd1C3ZFSsVaiSP4XdUTScTupCIeYmepUB5h9wjhR3pfx6YZ-ynoUZRULIBdxZQ6cCZYPjpYQ25_H5kju54vHfZjsXbpTzoLEGyQweAaTrpcsyGR1UykXfC_fmq3lWgMXmNAD6VyCaahQlxkHXS-jeebF7qDbi8AaDVFwz9Ty6jBqaJ_lDzpCaZwWKeOQqq3diXhxRgSj7uG32YZQGfmKQ27nGjaKCTeCS0UlES4Qs8-hLnOkr0rcthB6LsV02GAE&sig=AOD64_0Z5CoKJRQMY9-2odh3LcfVleBs3A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIgISBtv6ylAMV-5E6BR2XMzKsEAEYASAAEgJL_vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjv33YMaYK9iIUFsndA8mrYz_9ibksCc2cV_Vqsju8XV6UT4lU9jZuoLPSgaXLNyYpSjWL9SpDyfxLLaoTHbPAtTyH6Q3TadlR8YxycG4WEkwTED9Tg2nthbE7mYHIm1c2xy4XoWgJxtWu3GWSW40t_9caWfwG2G-EjYSi7iW_5j5wvr2RYaMmqcEZWKlYFK9PHFdKk0LlLBcf1a3Yn86NxzxdNvB9xHJ87_Pzvx5CnVWnYRVk8ZMa634WlkJzWYwGeW0VR69T3g3tLWjnruRfe_-tuy_EWuuw-co7XzrqJZex3iot6H46guJ90eTNLKRzTqyWWJk_kGyGPWGaeZr2fgyCMcOeDYw55HTfhB8MUfEiOe6xkKU7RJYymPLlI5VyM9kC6jNSYthIJiTDnn89Hoh9qNmZlPSqD40xF3ffRZmpMrlDl9gxEj1uXHBhFMKw4tvpGwqEGQrlp0xkUhVeypyhX0OsHz4Tm9tujbtJVgz2SHUilAmhRF0TSU5Ga8wXUa1Wbv-95lSOJAMKOsn6IpN7WMjv86bSQ-PdBUYXtWRAPUoH_g38BfblstJHkIPQd0yybcSWnjgI0KZwGBALShOVIEbgEiflljtfFuSg19hl6_iCtHMFp8r9Qq6uG6afz1xe43eKcsQZ8LD0Wbm0FU0OODCPc-begTuIWXduqqfGFFz5fxQWeaY6RevTkBAQUlMgqZyi_uHvIJO0t8j2h1-5dXR4CFfqLRokVCXQeOacyP8SJLRmmTf1nJvH__tSU35HyAA2TN_yuljI6PN345Mg44ORnAufcEuRy7RmjFgcgaPOu0XINWOlWE08OK6rojtFPuiI3sgKqXcbXZiD1I7s-eEI_NHFdHM0JeqCIgefnt0dfIudkOD0KnBUZuNWh6So-BXabuA8khCRlZo0-Jh9iYlBV1ou8OXfKf4HwAdCF58BTmBReyr0Od07onSOEKKjllvaioTJWgeptp4PJ6a6G8omtG-N0j1rATgDScX14oqzwDeWKWqBWvBw_AoAEv0f49q6ChixP9NOsCJe-NmO89oTqGFPXiElyrcT5T11dLpYamxgaILrLNj8kTGpBJlJnOyFng_k0ZDHdLIBTao915E3czZUT5SxmCUDdIceIjhEd12F2BJHvJ38svM75MBqxFzaKFUdPL3BNZkJTwJqkx5sLPIvEx0oZqIFPgWhnch_HEFqjppXf5-fltppgW3YhLY2o7PnNb4LkcmReu3_RSWkTt2IVNRIMM4FfouNaTlcmK6ZGU3MFULBbSR1vOHgMGQFxPP4Hs33zpaZulCx2bVrIsjye_aylmo6q08WZGetkpkewjlJPVok3H-HrFz82S1SrGV8goVauLSbE6mpn-3ddORI2womuf-CjxOzOgN1MpUuli2R_et67DdympKNY-2rk5YeGkgOfcwi2jDdqj-bG-Cgn8bpKSrtYJqNLjdnvDfirJk9kmU90TA_AsTIg5JTSuzN1Wrz2KZudAAzb_D041F51qQgkrtj6m7FqFRsCrMLPin8bbH7ErIc-KjbuXj6eC1N1D7Tc9-es2lsesi-WebZ-nUmfZpJ14ebmOebGUknpJ436pGOnP-hvwBTnw_cWORF58tfTpmGJMnl6uSGDKVlyG4Be4hrqB-9GRgJfn5fyn7qcQFeeRuzrS7VKG1QnTHleAj934x-8zQsfJENlekujlbHgNNdD_KVjl3YSFG3_LRItZDOb_Z-nn4LrCaYMeublQhTqJ5GZ0uVeS0U-d3aawlkzHb5mnZ7UznEeBrORW41SkaOUMzWmcoDdzAO8CIHYctLV_k1kxIgt-Qh6oFIxJFUvdnoKJ-RmkfsyY0Cs1LeTTUyPk4LGSo-C4TUJgpOsRRA_d3c7p4kjkRo_jPriA1ZPCTEWg1rlQqWo5YEYmhfj00k7s14rKPIiHmZdzTc0Hl1t7gT5xXC4VpvDrzlXKUqyLNOilI0RLdkTByAtAh4-mqgI1Uonee_6wemHf1zpga2tyq-b2keM-hmEflL5ApTgvoj_VDff1SCvBpnyW5IoYzrn7sbb8Sw6gFx-6EiyxNfoPydoZhoa1ZAXuL-Vygbh4ImwvMmtKxgBfV9TFy725OVutbMf_CpQsMSbmVHa-gN2a00nktppEwuNJWmtJstlgOyi5hurpPKKbO4Zh7FtY3nqbIyhQvnkF-qaOk1-MN2Ih5kZQNw34YVeh5wMphKc2RHgCpVdJc3uMPU5iF4fi3wmYqOA-Krq8GCltVmGjNK8Kzq9OLlO_AIKEheyi0lrlllqwaDvbT6aIorhfakyU7LZZusM7WZx-hJjtsRwL59aZJeyoWHSMboXRBxLkjxN5hYyDu-dbJcVerHONrhF9AhvqIz-wslc1NyQQ3nPy9q8TmZpDns3jdLX38iVT1T_Lj1uZxqfi17MIuSxk-W56B64ELrUo52LasLorbnoxZCSEKyLYnPKWRZdb4krqd42oblz-1p9yeb7HhQ82UFcXk9-AHa-hHY0nm4jaOLv28XIk6xDdVn8D6k94-o&opi=122715837)

**MPI_CHAR**

: - char

**MPI_BYTE**
: - See standard; like unsigned char

**MPI_SHORT**
: - short

**MPI_INT**
: - int

**MPI_LONG**
: - long

**MPI_FLOAT**
: - float

**MPI_DOUBLE**
: - double

**MPI_UNSIGNED_CHAR**
: - unsigned char

**MPI_UNSIGNED_SHORT**
: - unsigned short

**MPI_UNSIGNED**
: - unsigned int

**MPI_UNSIGNED_LONG**
: - unsigned long

**MPI_LONG_DOUBLE**
: - long double (some systems may not implement)

**MPI_LONG_LONG_INT**
: 
  - long long (some systems may not implement)
  
  The following are datatypes for the MPI functions MPI_MAXLOC *and* MPI_MINLOC *.*

**MPI_FLOAT_INT**
: - struct { float, int }

**MPI_LONG_INT**
: - struct { long, int }

**MPI_DOUBLE_INT**
: - struct { double, int }

**MPI_SHORT_INT**
: - struct { short, int }

**MPI_2INT**
: - struct { int, int }

**MPI_LONG_DOUBLE_INT**
: 
  - struct { long double, int }; this is an OPTIONAL type, and may be set to NULL
  
  Note that there is no *MPI_LONG_LONG_INT* type corresponding to a *struct { long long, int }* .
  
  Special datatypes for C and Fortran

**MPI_PACKED**
: - For *MPI_Pack* and *MPI_Unpack*

**MPI_UB**

- For *MPI_Type_struct* ; an upper-bound indicator

**MPI_LB**

- For *MPI_Type_struct* ; a lower-bound indicator

## Fortran Datatypes

**MPI_REAL**

: - *REAL*

**MPI_INTEGER**
: - *INTEGER*

**MPI_LOGICAL**
: - *LOGICAL*

**MPI_DOUBLE_PRECISION**
: - *DOUBLE PRECISION*

**MPI_COMPLEX**
: - *COMPLEX*

**MPI_DOUBLE_COMPLEX**
: 
  - *complex*16* (or *complex*32* ) where supported.
  
  The following datatypes are optional

**MPI_INTEGER1**
: - *integer*1* if supported

**MPI_INTEGER2**
: - *integer*2* if supported

**MPI_INTEGER4**
: - *integer*4* if supported

**MPI_REAL4**
: - *real*4* if supported

**MPI_REAL8**
: 
  - *real*8* if supported
  
  The following are datatypes for the MPI functions *MPI_MAXLOC* and *MPI_MINLOC* . In Fortran, these datatype always consist of two elements of the same Fortran type.

**MPI_2INTEGER**
: - *INTEGER,INTEGER*

**MPI_2REAL**
: - *REAL, REAL*

**MPI_2DOUBLE_PRECISION**
: - *DOUBLE PRECISION, DOUBLE PRECISION*

**MPI_2COMPLEX**
: - *COMPLEX, COMPLEX*

**MPI_2DOUBLE_COMPLEX**
: - *complex*16, complex*16*

## Communicators

Communicators are of type *MPI_Comm* in C and *INTEGER* in Fortran

**MPI_COMM_WORLD**
: - Contains all of the processes

**MPI_COMM_SELF**
: - Contains only the calling process

## Groups

Groups are of type *MPI_Group* in C and *INTEGER* in Fortran

**MPI_GROUP_EMPTY**
: - A group containing no members.

## Results Of The Compare Operations

**MPI_IDENT**

: - Identical

**MPI_CONGRUENT**
: - (only for *MPI_COMM_COMPARE* ) The groups are identical

**MPI_SIMILAR**
: - Same members, but in a different order

**MPI_UNEQUAL**
: - Different

## Collective Operations

The collective combination operations ( *MPI_REDUCE* , *MPI_ALLREDUCE* , *MPI_REDUCE_SCATTER* , and *MPI_SCAN* ) take a combination operation. This operation is of type *MPI_Op* in C and of type *INTEGER* in Fortran. The predefined operations are

**MPI_MAX**
: - return the maximum

**MPI_MIN**
: - return the minumum

**MPI_SUM**
: - return the sum

**MPI_PROD**
: - return the product

**MPI_LAND**
: - return the logical and

**MPI_BAND**
: - return the bitwise and

**MPI_LOR**
: - return the logical or

**MPI_BOR**
: - return the bitwise of

**MPI_LXOR**
: - return the logical exclusive or

**MPI_BXOR**
: - return the bitwise exclusive or

**MPI_MINLOC**
: - return the minimum and the location (actually, the value of the second element of the structure where the minimum of the first is found)

**MPI_MAXLOC**
: - return the maximum and the location

## Notes On Collective Operations

The reduction functions ( *MPI_Op* ) do not return an error value. As a result, if the functions detect an error, all they can do is either call *MPI_Abort* or silently skip the problem. Thus, if you change the error handler from *MPI_ERRORS_ARE_FATAL* to something else, for example, *MPI_ERRORS_RETURN* , then no error may be indicated.

The reason for this is the performance problems in ensuring that all collective routines return the same error value.

Note that not all datatypes are valid for these functions. For example, *MPI_COMPLEX* is not valid for *MPI_MAX* and *MPI_MIN* . In addition, the MPI 1.1 standard did not include the C types *MPI_CHAR* and *MPI_UNSIGNED_CHAR* among the lists of arithmetic types for operations like *MPI_SUM* . However, since the C type *char* is an integer type (like *short* ), it should have been included. The MPI Forum will probably include *char* and *unsigned char* as a clarification to MPI 1.1; until then, users are advised that MPI implementations may not accept *MPI_CHAR* and *MPI_UNSIGNED_CHAR* as valid datatypes for *MPI_SUM* , *MPI_PROD* , etc. MPICH does allow these datatypes.

## Permanent Key Values

These are the same in C and Fortran

**MPI_TAG_UB**
: - Largest tag value

**MPI_HOST**
: - Rank of process that is host, if any

**MPI_IO**

- Rank of process that can do I/O
**MPI_WTIME_IS_GLOBAL**
: - Has value 1 if *MPI_WTIME* is globally synchronized.

## Null Objects

**MPI_COMM_NULL**

: - Null communicator

**MPI_OP_NULL**
: - Null operation

**MPI_GROUP_NULL**
: - Null group

**MPI_DATATYPE_NULL**
: - Null datatype

**MPI_REQUEST_NULL**
: - Null request

**MPI_ERRHANDLER_NULL**
: - Null error handler

## Predefined Constants

**MPI_MAX_PROCESSOR_NAME**

: - Maximum length of name returned by *MPI_GET_PROCESSOR_NAME*

**MPI_MAX_ERROR_STRING**
: - Maximum length of string return by *MPI_ERROR_STRING*

**MPI_UNDEFINED**
: - Used by many routines to indicated undefined or unknown integer value

**MPI_UNDEFINED_RANK**
: - Unknown rank

**MPI_KEYVAL_INVALID**
: - Special keyval that may be used to detect uninitialized keyvals.

**MPI_BSEND_OVERHEAD**
: - Add this to the size of a *MPI_BSEND* buffer for each outstanding message

**MPI_PROC_NULL**
: - This rank may be used to send or receive from no-one.

**MPI_ANY_SOURCE**
: - In a receive, accept a message from anyone.

**MPI_ANY_TAG**
: - In a receive, accept a message with any tag value.

**MPI_BOTTOM**
: - May be used to indicate the bottom of the address space

## Topology Types

**MPI_GRAPH**

: - General graph

**MPI_CART**
: - Cartesian grid

## Mpi Status

The *MPI_Status* datatype is a structure. The three elements for use by programmers are

**MPI_SOURCE**
: - Who sent the message

**MPI_TAG**
: - What tag the message was sent with

**MPI_ERROR**
: - Any error return

## Special Mpi Types And Functions

**MPI_Aint**

: - C type that holds any valid address.

**MPI_Handler_function**
: - C function for handling errors (see *MPI_Errhandler_create* ) .

**MPI_User_function**
: - C function to combine values (see collective operations and *MPI_Op_create* )

**MPI_Copy_function**
: - Function to copy attributes (see *MPI_Keyval_create* )

**MPI_NULL_COPY_FN**
: - Predefined copy function

**MPI_Delete_function**
: - Function to delete attributes (see *MPI_Keyval_create* )

**MPI_NULL_DELETE_FN**
: - Predefined delete function

**MPI_DUP_FN**
: - Predefined duplication function

**MPI_ERRORS_ARE_FATAL**
: - Error handler that forces exit on error

**MPI_ERRORS_RETURN**
: - Error handler that returns error codes (as value of MPI routine in C and through last argument in Fortran)

## Mpi Error Classes

**MPI_SUCCESS**

: - Successful return code

**MPI_ERR_BUFFER**
: - Invalid buffer pointer

**MPI_ERR_COUNT**
: - Invalid count argument

**MPI_ERR_TYPE**
: - Invalid datatype argument

**MPI_ERR_TAG**
: - Invalid tag argument

**MPI_ERR_COMM**
: - Invalid communicator

**MPI_ERR_RANK**
: - Invalid rank

**MPI_ERR_ROOT**
: - Invalid root

**MPI_ERR_GROUP**
: - Null group passed to function

**MPI_ERR_OP**
: - Invalid operation

**MPI_ERR_TOPOLOGY**
: - Invalid topology

**MPI_ERR_DIMS**
: - Illegal dimension argument

**MPI_ERR_ARG**
: - Invalid argument

**MPI_ERR_UNKNOWN**
: - Unknown error

**MPI_ERR_TRUNCATE**
: - message truncated on receive

**MPI_ERR_OTHER**
: - Other error; use Error_string

**MPI_ERR_INTERN**
: - internal error code

**MPI_ERR_IN_STATUS**
: - Look in status for error value

**MPI_ERR_PENDING**
: - Pending request

**MPI_ERR_REQUEST**
: - illegal mpi_request handle

**MPI_ERR_LASTCODE**
: - Last error code -- always at end

## Location

/home/MPI/mansrc/mpiconsts.txt