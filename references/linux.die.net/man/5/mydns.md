---
title: "mydns.conf(5): mydns config file - Linux man page"
source: "https://linux.die.net/man/5/mydns.conf"
---

# mydns.conf(5) - Linux man page

## Name

mydns.conf - **[mydns](https://linux.die.net/man/8/mydns)** (8) configuration file.

## Description

**mydns.conf** is read by **[mydns](https://linux.die.net/man/8/mydns)** (8) on startup. The default location of this file is */etc/mydns.conf* .

A **mydns.conf** might look something like this:

: 
  ```
  # /etc/mydns.conf
  # Configuration file for the MyDNS name daemon
  
  db-host = dbserver.example.com
  db-user = mydnsuser
  db-password = Gr8DNS!
  ```

Each line in the file may contain only one configuration variable. All allowable configuration variables are described in this man page. The syntax for a configuration line is ' *option* [ *= value* ]'. All configuration variables have default values, which are used if the variable is omitted from the **mydns.conf** . These defaults are listed in parentheses after the variable syntax.

All text following a hash mark (' **#** ') and empty lines are ignored. If you need to specify an actual hash mark in a option value, escape it by prefixing it with a backslash (' **\** ') character.

The **[mydns](https://linux.die.net/man/8/mydns)** (8) program has a convenient command-line option that will output all current configuration variables in **mydns.conf** format. If you are creating a **mydns.conf** file for the first time, this is a great way to create a template that you can customize. See **[mydns](https://linux.die.net/man/8/mydns)** (8) for details.

## Database Information

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNQVFR5UENndFpRREZULURKQVlkeVJJMHdBGAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiu1ZPi-_____8BMK7Vk-IDOAFAAUgAUAESkwgKhAhodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1OHVOMDB0NW9adEZZN2NQYi1ybm1OMEE2UGV0b3VKaG5ONXJQMWNqZjQweV9rY3BlWDd5RVRVcjR2azB0cmVMMHh6emJ4R0V2c2pxT0FDLVVPOWh4TTJkMDAxRzNJWk5UcXpIZl9nWk5fcWlQdi1OVGg0a01jdlRINllkeWJjM25FbDdGQk45NVVLLUk2X2lDZUNrd2VQbUxzU1RGTDBTR25xQ0hfU05DRUlWbDdSbmlyTHdiaGxXZnZySmpORGIxYVVZOHJfN0wtLTB4T2hGQXNKT2cmc2FpPUFNZmwtWVNsZHlNYjc3SFR2dVpMbjJKWjVVLTU5V0NuaEtmTnpUVFpXTzQ4MXJQWG1mblJvSVM1R3Jyc1E2Q3B2WjlOTThON2RrUjNLc3VPZmx6ZEF5a0R3SVBpOVhNSk5UUWNFYjhGWVlwblZaSklLUDFneTFEanNUN2NrYVVaOURWcTRjSDlQckhBNlJCQk8zdUtyZGkxZnZpdFJQaVFLODg5TlcwVGJjQ1JLemlYZklvdzBVZ0JyLXdxbktZSW5Eak5Va2tmZ0dVMjI0aXB1RGxUNFpoaS1rTHBxNnBnQ0d1VlVGOS1JMlVGWTlZZXBQTExuR2EzUjVGdjFqTHNGdW44Q1lld0xZUGktdFYtZFdxa202M3VNTUwzcDhvUUQyVlI1RF9qTUMtbkZPUUozSGRQeXg2T1gzN2dNdENZY01ONUU3dFdSTmt3Tm5naXFEcVZJNkhLd2NYSGxKWW5UaVRMYXo5TWlrMzlwZFVjbVI1MlNMd3ZHckUmc2lnPUNnMEFyS0pTek5TN3BQcmkzZmNNRUFFJmNpZD1DQVFTOUFFQUJhdWdmVloxMWt5SVdZNW8tOEdwU2g5dE9kMWZfRms3Z3RaTDd1N0phRVVhRmxfSVg2QWV5MmF0ZURCOUFDVkZwZjVYR1RFMnh6Qkc4bGdXMGp3bzVUbjVjSVRZWExlZl9MSmRpMWR2NjFTVUJUVzFYaWJvVEQzV21MTVM1cGdnMXdEZVhYUWk5ck5DY19jZVYtS1M4elJ2eWxtcC1PMVlpUmpnR3E0U1N6RzRDTFZCUl9fYzh6YVJZU3I5N2RKTUo2dHoxeUE3OE1mTU01TDBqdy1mdHVrSncxTlZHZ3E1R2JJcnJQeTFqdHFQSGVBY2R1cFBLM2U3SktJdkY4UF9OR085Vm9pRkV1Zk1XclNrTVJRdXZvaUlhcWxqUEhwR2VjcmdLVy0wdW1OWndDNUJFWkZRSDVpS1lxY0lSRVVOM2czMkdBRRIAGgAgASgAMAQ4ABoeChpDUFRUeVBDZ3RaUURGVC1ESkFZZHlSSTB3QRAF" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=ChKtYKucDavSWJr-GkuEPyaXQgQyi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQKXurAaSL-DPqgDAcgDywSqBOABT9CEOGGbPZBW4hn1_cPlo5WHLkdh9-JYoND4p9Z12jAYlAjDPBpREmF0pZHhJhv_gk2YXO_2J-FFdkz8bJNHz9o98nOYmHtXIQfGgiUOJGKlNAmuH17e0HuFTZSVY-reWux8_OZVDZ2UoDEE2BkcxyvbQEltZVhgma6SRlR7UUm9HDPNhdgKkLqhclXjsvUOHHuMCfauZ8C11s8WM2N-DbYpmGk78yRoPWCm3zc7vom9l3JI_wquYQzJce4Lxbp_kiyfjpcYmCcMzDm5SQZ0PLPyzcOstrIC-qu52ga2VV7ABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj-tcbwoLWUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwDkAEBqg0CSlDIDQHqDRMIlNvI8KC1lAMVP4MkBh3JEjTA8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMCJ80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE&num=1&cid=CAQS9AEABaugfVZ11kyIWY5o-8GpSh9tOd1f_Fk7gtZL7u7JaEUaFl_IX6Aey2ateDB9ACVFpf5XGTE2xzBG8lgW0jwo5Tn5cITYXLef_LJdi1dv61SUBTW1XiboTD3WmLMS5pgg1wDeXXQi9rNCc_ceV-KS8zRvylmp-O1YiRjgGq4SSzG4CLVBR__c8zaRYSr97dJMJ6tz1yA78MfMM5L0jw-ftukJw1NVGgq5GbIrrPy1jtqPHeAcdupPK3e7JKIvF8P_NGO9VoiFEufMWrSkMRQuvoiIaqljPHpGecrgKW-0umNZwC5BEZFQH5iKYqcIREUN3g32GAE&sig=AOD64_3lFH8i31DnvaVtVxn6-dHTXSq3KQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE)[Best hosting panel 2024](https://www.googleadservices.com/pagead/aclk?sa=L&ai=ChKtYKucDavSWJr-GkuEPyaXQgQyi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQKXurAaSL-DPqgDAcgDywSqBOABT9CEOGGbPZBW4hn1_cPlo5WHLkdh9-JYoND4p9Z12jAYlAjDPBpREmF0pZHhJhv_gk2YXO_2J-FFdkz8bJNHz9o98nOYmHtXIQfGgiUOJGKlNAmuH17e0HuFTZSVY-reWux8_OZVDZ2UoDEE2BkcxyvbQEltZVhgma6SRlR7UUm9HDPNhdgKkLqhclXjsvUOHHuMCfauZ8C11s8WM2N-DbYpmGk78yRoPWCm3zc7vom9l3JI_wquYQzJce4Lxbp_kiyfjpcYmCcMzDm5SQZ0PLPyzcOstrIC-qu52ga2VV7ABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj-tcbwoLWUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwDkAEBqg0CSlDIDQHqDRMIlNvI8KC1lAMVP4MkBh3JEjTA8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMCJ80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE&num=1&cid=CAQS9AEABaugfVZ11kyIWY5o-8GpSh9tOd1f_Fk7gtZL7u7JaEUaFl_IX6Aey2ateDB9ACVFpf5XGTE2xzBG8lgW0jwo5Tn5cITYXLef_LJdi1dv61SUBTW1XiboTD3WmLMS5pgg1wDeXXQi9rNCc_ceV-KS8zRvylmp-O1YiRjgGq4SSzG4CLVBR__c8zaRYSr97dJMJ6tz1yA78MfMM5L0jw-ftukJw1NVGgq5GbIrrPy1jtqPHeAcdupPK3e7JKIvF8P_NGO9VoiFEufMWrSkMRQuvoiIaqljPHpGecrgKW-0umNZwC5BEZFQH5iKYqcIREUN3g32GAE&sig=AOD64_3lFH8i31DnvaVtVxn6-dHTXSq3KQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE)[aaPanel](https://www.googleadservices.com/pagead/aclk?sa=L&ai=ChKtYKucDavSWJr-GkuEPyaXQgQyi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQKXurAaSL-DPqgDAcgDywSqBOABT9CEOGGbPZBW4hn1_cPlo5WHLkdh9-JYoND4p9Z12jAYlAjDPBpREmF0pZHhJhv_gk2YXO_2J-FFdkz8bJNHz9o98nOYmHtXIQfGgiUOJGKlNAmuH17e0HuFTZSVY-reWux8_OZVDZ2UoDEE2BkcxyvbQEltZVhgma6SRlR7UUm9HDPNhdgKkLqhclXjsvUOHHuMCfauZ8C11s8WM2N-DbYpmGk78yRoPWCm3zc7vom9l3JI_wquYQzJce4Lxbp_kiyfjpcYmCcMzDm5SQZ0PLPyzcOstrIC-qu52ga2VV7ABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj-tcbwoLWUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwDkAEBqg0CSlDIDQHqDRMIlNvI8KC1lAMVP4MkBh3JEjTA8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMCJ80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE&num=1&cid=CAQS9AEABaugfVZ11kyIWY5o-8GpSh9tOd1f_Fk7gtZL7u7JaEUaFl_IX6Aey2ateDB9ACVFpf5XGTE2xzBG8lgW0jwo5Tn5cITYXLef_LJdi1dv61SUBTW1XiboTD3WmLMS5pgg1wDeXXQi9rNCc_ceV-KS8zRvylmp-O1YiRjgGq4SSzG4CLVBR__c8zaRYSr97dJMJ6tz1yA78MfMM5L0jw-ftukJw1NVGgq5GbIrrPy1jtqPHeAcdupPK3e7JKIvF8P_NGO9VoiFEufMWrSkMRQuvoiIaqljPHpGecrgKW-0umNZwC5BEZFQH5iKYqcIREUN3g32GAE&sig=AOD64_3lFH8i31DnvaVtVxn6-dHTXSq3KQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE)[Install](https://www.googleadservices.com/pagead/aclk?sa=L&ai=ChKtYKucDavSWJr-GkuEPyaXQgQyi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQKXurAaSL-DPqgDAcgDywSqBOABT9CEOGGbPZBW4hn1_cPlo5WHLkdh9-JYoND4p9Z12jAYlAjDPBpREmF0pZHhJhv_gk2YXO_2J-FFdkz8bJNHz9o98nOYmHtXIQfGgiUOJGKlNAmuH17e0HuFTZSVY-reWux8_OZVDZ2UoDEE2BkcxyvbQEltZVhgma6SRlR7UUm9HDPNhdgKkLqhclXjsvUOHHuMCfauZ8C11s8WM2N-DbYpmGk78yRoPWCm3zc7vom9l3JI_wquYQzJce4Lxbp_kiyfjpcYmCcMzDm5SQZ0PLPyzcOstrIC-qu52ga2VV7ABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj-tcbwoLWUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwDkAEBqg0CSlDIDQHqDRMIlNvI8KC1lAMVP4MkBh3JEjTA8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMCJ80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE&num=1&cid=CAQS9AEABaugfVZ11kyIWY5o-8GpSh9tOd1f_Fk7gtZL7u7JaEUaFl_IX6Aey2ateDB9ACVFpf5XGTE2xzBG8lgW0jwo5Tn5cITYXLef_LJdi1dv61SUBTW1XiboTD3WmLMS5pgg1wDeXXQi9rNCc_ceV-KS8zRvylmp-O1YiRjgGq4SSzG4CLVBR__c8zaRYSr97dJMJ6tz1yA78MfMM5L0jw-ftukJw1NVGgq5GbIrrPy1jtqPHeAcdupPK3e7JKIvF8P_NGO9VoiFEufMWrSkMRQuvoiIaqljPHpGecrgKW-0umNZwC5BEZFQH5iKYqcIREUN3g32GAE&sig=AOD64_3lFH8i31DnvaVtVxn6-dHTXSq3KQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=ChKtYKucDavSWJr-GkuEPyaXQgQyi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQKXurAaSL-DPqgDAcgDywSqBOABT9CEOGGbPZBW4hn1_cPlo5WHLkdh9-JYoND4p9Z12jAYlAjDPBpREmF0pZHhJhv_gk2YXO_2J-FFdkz8bJNHz9o98nOYmHtXIQfGgiUOJGKlNAmuH17e0HuFTZSVY-reWux8_OZVDZ2UoDEE2BkcxyvbQEltZVhgma6SRlR7UUm9HDPNhdgKkLqhclXjsvUOHHuMCfauZ8C11s8WM2N-DbYpmGk78yRoPWCm3zc7vom9l3JI_wquYQzJce4Lxbp_kiyfjpcYmCcMzDm5SQZ0PLPyzcOstrIC-qu52ga2VV7ABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj-tcbwoLWUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwDkAEBqg0CSlDIDQHqDRMIlNvI8KC1lAMVP4MkBh3JEjTA8A0CiA4J2BMKiBQO0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMCJ80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE&num=1&cid=CAQS9AEABaugfVZ11kyIWY5o-8GpSh9tOd1f_Fk7gtZL7u7JaEUaFl_IX6Aey2ateDB9ACVFpf5XGTE2xzBG8lgW0jwo5Tn5cITYXLef_LJdi1dv61SUBTW1XiboTD3WmLMS5pgg1wDeXXQi9rNCc_ceV-KS8zRvylmp-O1YiRjgGq4SSzG4CLVBR__c8zaRYSr97dJMJ6tz1yA78MfMM5L0jw-ftukJw1NVGgq5GbIrrPy1jtqPHeAcdupPK3e7JKIvF8P_NGO9VoiFEufMWrSkMRQuvoiIaqljPHpGecrgKW-0umNZwC5BEZFQH5iKYqcIREUN3g32GAE&sig=AOD64_3lFH8i31DnvaVtVxn6-dHTXSq3KQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9NPI8KC1lAMVP4MkBh3JEjTAEAEYASAAEgKscvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWpbsmKTDXrKvQxsRH_pbQ-MzZOeU8wup32re3_wa1PDRLRCAC0vCbg9kwHET-Z5seANEBFb-3DMOTRETFw07n5gENoLvzvLA3fEF49tvr2QJwaj5XuZH2hmJI5rMOY-fglEo92RLzBRPkmeYEsyp5lnxXGgh-VNBCeLHGBLsgqbcgxnMcOWoBoLmJgQxg_IWMLX6q2FgLTsn3LKecPiqOfhPJsgGHchvou4MopcMFHKlaHWwJEFNcNyMnEbARo8SeGRvdzijPny5qhAJccYG98ZwNHrKm10SoyGdWYZEtfPBoJFqoxsmA440pQKq1eznaXrpMkJIWx_N-P9cBo3shEohrDAEwZlDB9KdtsKfc-Zcm_PZHP3jxae-THDwK06pTDBcNCbPhMfflXQ3ACp4BaadhUGKP5718E4InxTqTcUTCp9havxbwkaczmcKzivSKU7DNmYiJBdMebkBD7qgY91Ele7NgJgdqs5bItKMCyUR3twH1ZEZMXyPP38alJr8LAFiGmJSz3kC3CfuzShdHn4SPs0ax0HEqVTNAwCQl9uewIiHAxGOzllWS0znkWbyOknmHRptEzmtIMj-gwmJ2Z2wPkdBDatUKvCp2bj0Z69uHtWqXPm83AVJxhOIrW6Dfl-y66PQ0J-TVwQ3e06wdXm2iCn8FDfFvgqNlAf8sohklX5ILWCWeS60of9PbZ3hx-jhssChz5HCdDOC4K-mFBw5Ko9CpqvygZK17BUhGNO-Ft3snsERZHkrfRI80zkawNA15GpWHj_QdHdw6IeOumXP1KeGOc5HnOJtOLmezd_3imhqknW6UkKU6IfgxFhoi6wbE1mSRNZRcD_EsTiHJr6NjMcHvu1bq3A8cGVPw6sbef3P_5eDEeRKhb7VcPW85qvYCrMZkZpevr2RVj5c2RXnZrxKzadltb3IT13F0yhUDsSc3DyLS_pxAnFQpdpfnzipiLTeXd3LDqU7kaqgUAAEENSvEYJOXYm69gNLnRCP1_yppvY0odoFjUOPEw6yHGaRY_eIn_SVv_tKnCYmdho8ywqb-IG_jN-hFWOSTez9a745iJjQ2QKBPcNbJ2B929vSoSBXtoIcy59vzLOwkiGye23Hv6K9L34d7-YOFmvMrUnCrTJMxzwe1xxIyYuDPI4sL0_Mk0xi8IjQzCjU_V5CrPB22HDIkFigrVucqYZYlTxIKBB3dU1DuXc17EMcG-3eVTCsd3aeQio5FyXcWhr5569sloZW7AIc-G91y9pB6VmnRYB6o5vO9ZEXtrbYu--UjqUHRa21mgUq-LU345Y1i2tw_BljOd3aWl1cRqBCfxAhbnX8stIV_wAqF-46nZKrOfW3uMw5IhgZOT3EDJIHeLwbZtGMCqu1kwlRtDW2SxlZDTSWvn5W1mBjbLNawB0g5Fgx4VstUPpi_CX-aMwj2sgvdJRcqZgYNPRj3Fcagv9bqk80GNVj2zHcxaGzAa_oOBscvAYkC1SyrhGGDSpgta_82pj_09cmPwZmS4MY3x9mPhnQvUW9S7e_rNl7VICA7Yh3ai42kT6_TYziOO5u9ckdqpqZAptpZ0UbdTq1As0o-iWO6Jcb7hNPaZG5zMX84atlaN-s2F9BA6_Lp_X-RQmnZcsWGShcrpGN6J_eMCS0eS1rE1os7b0sBRKrWQwF6o_dgg6YIm3j_Ud_kpIlrfVZEu_zgZZ_flhhgCrcSKYescb6pAen0n6eYrY8YYo9HogiYESI-0alF2b9mzSHoV49s1kKWynGC__u2aNdtxSO7pE6RTbvnq49l0bbT0VFGMueollJ8BCHJpJ3u0G6qttXLVZlBwQWmhfy2LOdYkz6wDG4hn2cdfoNrIRbnMwZ60TpgvbUMIbEI2f1J8fVkBrjIpoS-kRo_a_ozbgIam6Eump9hZhtdBhIUWj3UVIvAeDl4Qb8YgXqXPpLy7v04cdsSAunAUTH3kJOPXMX2G8PNFdKdKFzYOoztpq3UsikI2N__gbQtSmMcGVAZX5FZYrNWPrX4FURwXc8poosaqcY-Z9nYtYGoh0DAFq-UFNsrJSDlUdpAq7g2V0I7baqqqpFsy_etl9vsItoDHwLf4yOtnxj6NTcsDDMCj5M7MfEgfA6cTE8aJM6xrRGOSBFaMjtoQg0e_yo3VH-egnk4OQjxB2F117fR2o99ztVr-G2NISZF61FfzatMJYiSQsB3QFlBDRmwP9qosQGtCbizI7QLyiPerv7ppnT7qSrV1vAcX0W9u4vg0ec2KhxYOQ6TsdL9EhG6loHXmtzfg2PIiCbxsIISFSry9u1JhtTjG3UbXzuvxzrQ74i6lwiPHtuB-m7ddXlzAV3xAYiAOXuaU1vxBj94H5ht-7xyEwhKQeCvvYNouA5ZjUtELZ8jhOtPN9S2XSuwULLRho1KvielxBIkNpgb0VV7v75uXAZ28r7cTksXrTmGsOPJVSpLAMSz3_l_4MNNXGumTjsptiPCGLZmkDYQ8l5PCMOU_8KokHMQZzfYJedA988cnVikVmFFLhQbkxTUObA02skCddAXfIQjREjM5l7o1yShykdKqS61woitd97ivubS_IEC89QeKWsQqbaSanJ9Gva-kZe4aYChKSb8FOqfGKrBpbYPpAOXcRS5Oticij-OWI5BmsO90ppXJZIiaNzgpuxGXlfNrBNks0_oaXENPYZ2RK5eW0B1iDSwnaxnow6I&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSRo7gizO_2ssisfEHpLbC02GkIwH-4PMP8rJz2dRETS6cs02OQlIZh84TfG2jAkrwB5chCNrYh8Fo5w-KbrpkImx_3Wg)

The following configuration variables tell MyDNS about your database server.

**db-host** = *hostname* (' *localhost* ')
: Connect to the database server located at *hostname* .

**db-user** = *username*
: Use *username* when authenticating with the database server.

**db-password** = *password*
: Use *password* when authenticating with the database server.

**database** = *name* (' *mydns* ')
: Read resource record information from the database called *name* . The specified **dbuser** must have **SELECT** privileges on the specified database.

## General Options

The following configuration variables control the general behavior of the name daemon.

**user** = *username* (' *nobody* ')
: Run the name daemon with the permissions of user *username* .

**group** = *groupname* (' *nogroup* ')
: Run the name daemon with the permissions of group *groupname* .

**listen** = *address* (' *** ')
: The name daemon should listen on *address* . If *address* is ***** , listen on all addresses. This must be an IP address in numbers-and-dots format, or ***** . Multiple addresses may be specified, either separated by commas, or listed on separate **listen** lines, or both. If a port number other than port 53 is desired, append ' **:** *port* ' to the address.

**no-listen** = *address* (' *** ')
: The name daemon should NOT listen on *address* , even if it was specified by **listen** . This must be an IP address in numbers-and-dots format, or ***** . Multiple addresses may be specified, either separated by commas, or listed on separate **listen** lines, or both. If a port number other than port 53 is desired, append ' **:** *port* ' to the address.

## Cache Options

The following configuration variables affect the cache used internally by the name daemon.

**zone-cache-size** = *number* (' *4096* ')
: The zone data cache will not contain more than *number* entries. The average entry in the cache is about 128 bytes. If *number* is **0** , the zone data cache will not be used.

**zone-cache-expire** = *seconds* (' *60* ')
: Entries expire from the zone data cache once they are *seconds* old. If *seconds* is **0** , the zone data cache will not be used. If the TTL for any RR in the zone is less than the cache expire time, the TTL will be honored.

**reply-cache-size** = *number* (' *1024* ')
: The reply cache will not contain more than *number* entries. The average entry in the cache is about 128 bytes. If *number* is **0** , the reply cache will not be used.

**reply-cache-expire** = *seconds* (' *30* ')
: Entries expire from the reply cache once they are *seconds* old. If *seconds* is **0** , the reply cache will not be used.

## Esoterica

The following configuration variables affect the name daemon also, but most users will not need to use them.

**log** = *facility* (' *LOG_DAEMON* ')
: The name daemon should log via syslog facility *facility* . *facility* may be **LOG_DAEMON** or **LOG_LOCAL0** through **LOG_LOCAL7** . If *facility* is **stderr** , program output will go to stderr only.

**pidfile** = *filename* (' */var/run/named.pid* ')
: Create a PID file for the name daemon called *filename* .

**timeout** = *seconds* (' *120* ')
: Incoming queries time out if a reply could not be sent after *seconds* have elapsed.

**multicpu** = *cpucount* (' *1* ')
: Run with multiple processes to support *cpucount* number of processors.- deprecated use servers instead

**servers** = *servercount* (' *1* ')
: Number of server processors to run. Set this to 0 to run just a single process, 1 will run a master and a server process. n runs *n* servers plus a master. It is recommended that this be set to the number of CPUS times 2 plus 1.

**recursive** = *address*
: If this option is specified, *address* is the address of a DNS server that accepts recursive queries. If MyDNS receives a query where recursion is desired, and the zone is not local, MyDNS will forward the query to the server at *address* and return the result to the client.

**recursive-timeout** = *seconds* (' *60* ')
: Number of seconds to wait before first retry

**recursive-retries** = *count* (' *5* ')
: Number of retries before abandoning recursion

**recursive-algorithm** = *algorithm* (' *linear* ')
: Algorithm to use when applying timeout. Linear - each timeout is equal to recursive-timeout, Exponential - double timeout on each retry, Progressive - increase timeout by number of retries.

**allow-axfr** = *bool* (' *no* ')
: Should DNS-based zone transfers be allowed?

**allow-tcp** = *bool* (' *no* ')
: Should TCP requests be allowed? *(not recommended)*

**allow-update** = *bool* (' *no* ')
: Should DNS-based zone updates (RFC 2136) be allowed?

**ignore-minimum** = *bool* (' *no* ')
: Should MyDNS ignore the minimum TTL for zones?

**soa-table** = *name* (' *soa* ')
: The name of the table containing SOA records.

**rr-table** = *name* (' *rr* ')
: The name of the table containing resource record data.

**use-soa-active** = *boolean* (' *yes* ')
: Where there is an soa-active column use this to determine which zones to serve.

**use-rr-active** = *boolean* (' *yes* ')
: Where there is a rr-active column use this to determine which records to serve.

**notify-enabled** = *boolean* (' *yes* ')
: Support DNS NOTIFY message generation if this is enabled.

**notify-source** = *IPv4 address* (' *0.0.0.0* ')
: IPv4 address from which NOTIFY messages will be sent - set to 0.0.0.0 or leave blank for the default of using the outgoing interface address.

**notify-source6** = *IPv6 address* (' *;;* ')
: IPv6 address from which NOTIFY messages will be sent - set to :: or leave blank for the default of using the outgoing interface address.

**notify-timeout** = *seconds* (' *60* ')
: Number of seconds before first retry of NOTIFY message

**notify-retries** = *count* (' *5* ')
: Number of times to retry the NOTIFY message before giving up.

**notify-algorithm** = *string* (' *linear* ')
: Select type of notify algorithm to use - select oneof Linear - each timeout is equal to notify-timeout, Exponential - double timeout on each retry, Progressive - increase timeout by number of retries.

**ixfr-enabled** = *boolean* (' *yes* ')
: Enable IXFR functionality - requires DB schema change as well.

**ixfr-gc-enabled** = *boolean* (' *yes* ')
: Enable real-time IXFR garbage collection facility. With this switched on the server will periodically scan the database for expired records that have been marked deleted and will remove them from the DB.

**ixfr-gc-interval** = *seconds* (' *86400* ')
: Number of seconds between each GC scan. - default 86400 seconds = 1 day.

**ixfr-gc-delay**
: Number of seconds before first GC scan. - default 600 seconds = 10 minutes.

**extended-data-support** = *boolean* (' *no* ')
: Switch on extended data support, this allow resource records to grow very big as needed for large TXT records.

**dbengine** = *string* (' *MyISAM* ')
: Select DBengine to use when running under MySQL. Has been tested with MyISAM, InnoDB, NDBCLUSTER.

**soa-where** = *string*
: An extra WHERE clause to append to queries selecting records from the 'soa' table.

**rr-where** = *string*
: An extra WHERE clause to append to queries selecting records from the 'rr' table.

**wildcard-recursion** = *number of ancestor levels*
: Allow the server to look in ancestor zones for wildcard matches. This specifies how many levels to scan up before giving up. Use '0' (the default) to switch this off, a positive number to specify how many levels and '-1' for infinite. [Caveat: Using this feature in the current release 1.2.8 will affect performance if you have deeply nested zones and search many levels. You have been warned, if you need to do this then increase the number of 'servers']

**debug-<module>** = *<debug level>*
: Switches on module based debug for the module in question. The debug level sets the volume and detail of messages produced. See output of --dump-config option for modules available.

## Security

The *mydns.conf* file should be readable only by the root user (uid=0) since it typically contains a username and password allowing access to your database.

## Files

*/etc/mydns.conf*

: The default location of the configuration file.

## See Also

**[mydns](https://linux.die.net/man/8/mydns)** (8)

## Referenced By

**[mydns-conf](https://linux.die.net/man/8/mydns-conf)** (8), **[mydnscheck](https://linux.die.net/man/8/mydnscheck)** (8), **[mydnsexport](https://linux.die.net/man/8/mydnsexport)** (8), **[mydnsimport](https://linux.die.net/man/8/mydnsimport)** (8)