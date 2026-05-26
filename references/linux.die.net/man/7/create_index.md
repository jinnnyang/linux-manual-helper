---
title: "create_index(7): define new index - Linux man page"
source: "https://linux.die.net/man/7/create_index"
---

# create_index(7) - Linux man page

## Name

CREATE INDEX - define a new index

## Synopsis

```
CREATE [ UNIQUE ] INDEX [ CONCURRENTLY ]  name  ON  table  [ USING  method  ]
    ( {  column  | (  expression  ) } [  opclass  ] [ ASC | DESC ] [ NULLS { FIRST | LAST } ] [, ...] )
    [ WITH (  storage_parameter  =  value  [, ... ] ) ]
    [ TABLESPACE  tablespace  ]
    [ WHERE  predicate  ]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQWF94WkxOdFpRREZiQXFSQWdkZkd3aWt3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESzhEKvxFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1bHkyaWFpTWR3NWFFbC0zTkszcFd1ZHEzVzVLMFYzXzUycmJkVENLWmlhRXJ6QmVrMlRscW4yWmdtQlVvWE5HMVoyZ0dJaUxiRWR2ZGVPekJndkZEenBPd3c2VWhpVDNiei1IU01HMGNkYmRmQmJ3STRKcGxMMDlRLS11endLU01hTHh4V2lRRUt3QkNwXzZkN0R2UC01TTJJTUZpMG8tMEpyYUR1YkVlUFFBRzRsM2tGVndaZnFDTzhBZXdZUkRBdFdLMW94TjBtNDkwN0ZaeV9vS1RETE1tNi1yeDE0U2JaaEcxOThVMXVwcmRkUjk4WklSZ3VNVmxNU3RVQ0wxZTFQdVBhWkI3NDhDYm5jVnk2QUNxWFIzMHZELU5wU1FCRHJVTThKd2hHZGhrajhLZ3N4VjZBRWRkdWtiVkNvRUtWZTBXbDhyREZPdVRFYURlSTFUVTNxc2FGeE53LUNiU2JNMU82cE0yamtsamN0Zmxnek1GX09LcVQ3cEJjWHdoWnlZaDRka0E2ZkphSGtBcmU5c2tocUQyQllWU2VMbnBpSEtjNTJQUDc3dDdGZ3czT3pVOU5Qckhpd1prbEJMRXI2TkhLZ1o3ZXFIQUwtRW5UUFBrUUxpQzBRMVlnNExhSjJGaVNUVTBfSUhXTEhxWUh4Um9fWENSUUZ5TnlHdmJKUDZlTjNwaUZVd2NHVmhWTmZ2UGd0ejZJMGxsMWtwSmtYckxvVGttYzdPVnhubGU1RS1rSlZLLXdEaXV0cmFWSXl3T2hlMXZldFljQ3FDTGRoS0FPRzcyMlVVdDgxeGlZTGRyMlpkNEd5dmlmNTRYNVhaVk9XeDhNQktJRjlLR2ZmbUxhOEpuTGc3b3FDSUczRUhVaXM5bjRsV21BZno4UUZtZ1lHRkdONmg2N3JHd0c3WXdUYzJkazBQWTBPVzlFbl9LU3pxd3A0OXBpd25QTlh3TGR3V2VBT2FvQmxQcUhsVW5FdDBhVHRXMmZ2X19mbTVvN3hIOS1kTlNtcU50aDVhTU9RQ0tpbFJwQ3BNdjZnUGYwaXdqR3p6T0RBRXZaSHJsejJtWFlZYTdiQ1NtclpadlVWZFFSOC00MkdkOHRIUEI1b1VxZWQ5bjcweThIaWFGUE9Vb1EtdlJndVZqSkxBYmdrTUgzZXMzNnZtallBMkZsLW83VWZxNXdUMGZZTENaR2V5aGpKRnYyTTNNT0NIUS04M203OXNQcXhKSDlOZGpiYVJ5REs4RkVHa1dkZm83azRLY0U4MW5DeF91VjNfUTVBbG5JZjVPeXpyTENpWjU5SUxGVHdQUVVtQkJyekZfTlVKakF0OXBxZ25JX2lSa0tqTGxFcU80RkhEQ0VITnVtUEd1a2htSHhTdm1xaE5qeXRlVzYzdFk5UW50ZmdfRUwzaFZSOXg0cHA5M1VTV0RzSjV0VXNmemNVX0xsVkVQUFNjZndNZnUzYWxLRjFrajFLdnlVVGZNNHc0XzhUeFJnZEdNVGZmNkRydDZXeTZYS045VVZMVVZlZ1hjNTFkSkxzd25WaXFBZDJVcWxjQkFXR1hBOTJPdTlQLVJRMHl3MlhsMkNUOHAwRDdpOHZTUG9PQWY5SUZhODNSUU41dDRKX3daaW9zRlIzMVdBTW5wcjFxSGIzVlVEbWRkS18ydk4xNkdEUmpvekpvT2RnT3h0SUpxRW5HaWFwMHdBX2lkek9OaGM0SVgxM0Y5S0lVRngtZklUR2ZBNFU1UTRraUhKZkZHSEVWLW5tZzZZX2hwU0FrX3JCLVhFZlVQMjV2YkRNRG5GSzJ4eThJOXkzQTRWb1BNTkRiS0Zmbk5oT3BXRmF6R29mdEZCWlpfZXRCbllvSEw0eVBDdmt1OCZzYWk9QU1mbC1ZUXY3UmRYdy1QZXNzemZBY3M3N3BKVUNYOVd6UDRnMUdTX29fbUtmMTJJZnpXVHViLUxhVTVZOHFQQ1BoeEJMaS03a3hlR2NvME5UVHRIUEhicXRnMHJwVkVBYU1OV1hUbFZ6dFUxOGJsZGdDSTlaR2Y2NTRPYTZjOUJTNzNSMFowb183RXMwQXZvQjdfMElNVExmQU15MVpPMVhnRjVsc19oeF9ybld4dlBaMHg0cHFhS1k1bVA0bWNuRzEtcjNEVEotTi1zMy1jZU5nUlh4clR1VXliSmNmLVdBS1FMbEdLR0cwOVZIc3FIa1d4MmEtNUZ6TmR3Rm9wV3hBTWhQUUVYVFE4eW5MUDNRQXFZRzRST3ZHcG5ld041TzNoSEFhdy1QTHBxOWxOOGc1Y1prVS1VZ1YtclI2WjJ5c3FfVXhGUDcwckVnUW9oZ0ZydXo2ampWQnE5bldoV2ItVW95dHJfUEtNWFpIRVd3d2VrMzVqSEt1WkJxME9yVHJfXzBFU2ZDVnMmc2lnPUNnMEFyS0pTeklTRUdVWXVxWEJuRUFFJmNpZD1DQVFTOHdFQUJhdWdmYVR3dEFnbUpoN3pNMUp0d0ZYVTFzd2RaakdEcjJHZVIzWGUxellqV0VNWGxnMVRJckktVnJmOU9UVWd3VTV0M3p1bC1hZkJCZHpwUHk3ZkdyckRQVlcyUEZLQWtNaGpTVko1WVVMZVVDTm92cnRLWkt6d0NOT0FLOTBFaGRBOVFRZWRtUXh4cnRSMTNvb0dtVWlIaUY4bFZFWEFCUzF1UUxuQlZOWGJ4WmRqWmFJTmNhdXNLc2VLeHBSRDF1bHFnSERybWhVTXJxS3pMWEoyZWdTZU9kZ043aGZSbzBWOTI0Z0E2VWktVnVHVkNaaGhiT0tyTzFPX25Oc3ZoUUxTSlRwMDBubURtd2hqTllnajNOSVdwM2RRTnIyZGIwZ1N1RlhIRnNjNTZuSzB6NkY3UnhTQTVZT2F4U2JMR09ZWUFREgAaACABKAAwBDgAGh4KGkNQWF94WkxOdFpRREZiQXFSQWdkZkd3aWt3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CthPslRUEarXhArDVkPIP_NiJmQme4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgToAU_QxzH04D22aXBecpA_fn9O-Dew4MMIahxACj-Qko6--EklsjHlIjG3h5MXs-7Fi5GJLJ0eq_TXDwsBxklZBqARKthSS5s16YVEaXrTAKNytY7VunJYg8C-R4Z3udnsxyq-yy0cA_oYXH-_poUuUE07Qr5jjeph_n1SJmJhvkHADqSQU6OHsFb_e8RcPKE_xycxpCfNF5HdMaYpKj9G71E1rK8f1O8Tkwxo4_4dDDQF5geLtaTMTfEFA4QoSPb-5sBYH07RQKIvVRtmmRJ1xGuqZWX7X9df8z9hsIwgtfq6O-9c1TCdN2vABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljZ5MWSzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjwhMaSzbWUAxWwKkQIHXxsIpPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE&num=1&cid=CAQS8wEABaugfaTwtAgmJh7zM1JtwFXU1swdZjGDr2GeR3Xe1zYjWEMXlg1TIrI-Vrf9OTUgwU5t3zul-afBBdzpPy7fGrrDPVW2PFKAkMhjSVJ5YULeUCNovrtKZKzwCNOAK90EhdA9QQedmQxxrtR13ooGmUiHiF8lVEXABS1uQLnBVNXbxZdjZaINcausKseKxpRD1ulqgHDrmhUMrqKzLXJ2egSeOdgN7hfRo0V924gA6Ui-VuGVCZhhbOKrO1O_nNsvhQLSJTp00nmDmwhjNYgj3NIWp3dQNr2db0gSuFXHFsc56nK0z6F7RxSA5YOaxSbLGOYYAQ&sig=AOD64_32o9hiZfP9RznCuTtxlKKQ0KYjzQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9f_Fks21lAMVsCpECB18bCKTEAEYASAAEgIT-vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWcKdNL7J-wfS9VWGhhgPlUd5vTGCGrfJEZOzbJF0WTqsIVDpsNwYmMZ7GXO05Cu8TQfiK4XCPP5Wyc8r_hgpIQm9UzY_lhF3r4G94sT_bFw6Bp7EmF_2pJNPYYUlBThjfxN5U_pfs3hz4IDbA1jrf0dx1m89uQSz9Pm3BSHidvUlOF-qBLmjIgMvqXDeaJbro2D_noKPDaXR32_SLdJO6PqT18C3qpyArbKbU18rMn-adQyEgCA-xf352FBwuxOmjavsm36xwvRGq-Z8NcDc1nNwiSkTLAdynA1udMD3ekhsketP8WWphnXBBHhw682OnIfUq_527TkAz_Fy_zvVBW070YOHIFch_KF8_hcyaidvqEqaPHE3hs7fBG-6ZfdbX3WbGBjtti7J1ofvBfuVGOUAiptSO92Wb8Ib1HZyKvB8YADomT44KtXuCh55UGXv_z9yf4uD4rnXW8JJuBCPnUtSnqD4c7zs9j5ws8sFv_HZBKKUS9Wt76vqGSOJiTbIP0gn-ufcgOZjcwakKS6Ap5pFVzgQWDrOdsjajMsN5TqcTUZyBip2-r5mBU5ZgWz4990uFrx-ddLOw9hkNsfHA4DlvkVqGN8q-Yap4nUrOZqp_0ZEz-oJ7Gf1g9PY--ojPretHeRSyPjr8FNltIYAI96Sj4AYxCso_10K0nPh96byETOh1xjefQS3dDwRJSxPDlIU4Ngr-YNHn6r6LUVyT5-eRxP88XCGXtkyBFqTvUbJ04RbvZPpU01o52N092_YhF2bIdF9UdK5yqGqEwEudgpIgJxqr38-ze2EvxEX-YskaMNBk3Kgk0uN-e7buHQ5OEDZdvnZ40AzTlu4fnpB6tgTLHPLAV1dKGnSetiMaEWFXavkZD9V1pNuhpjlbmN88bMwzb8fMCbgnpQ9hPyySZqjCOlToE0Wy2o86eFro2iZxPGY3us60Rrgi2n4F1xPKMGwzPluLcCrpFmBQu8k3Q666GEps1LZedlTPe9uNYCI57kE8WMJKmPiMAuZOjFvYND3fpaLlsjQn_PDyUhd3E2TOtu1ybngNjgQ7ScyUA2s58yt0ISmf0sHCOcjGJKEsS0mIZaWj_YrPGAkD-FbMX-SxHA-5hnjGn2iPimnQPk_MBGoTMORsx5D1ScZJnkwgTy7JPJVdv4L17iaZ3wgT1S59F52j8sIbp_Zmv4v3J8YJvLRJB_KOyIM_zT_UXzjxw2xbVX0E7cZnqhG-9i3KniKRQqWjf2Wn1dpJ6UEIsIlEllFNrV0FJUnt3XbFx1UYqUZU9gs2l7MZ9davhpUIEWTdUyoK9_gfRqCHj16qN4CwUmjw94I5mRv2WcNqrQ3GEP-yLf3kgL8vYp7DczxUbdBMYbi-AfHLmG2J4h5E-mzuwaykm7zfysG5KTxFbIzJRaCbAbvF76IMt9G81MJpSgtdfnYC65n3hgoR2juAiquC4NmnuYY6PaW6UwknWu0cV6AzI8u2FdSt4BUDVDs36D8wNlKRQpS3XwXclXMtygP8IhZ4H6SbkWhWIMSHdJh-addmbWk7i425kEKf_mK5N75UFTja4Uy9xRisEmIDmqc3ijatj06xJXI1EgpTO5Vd3v4bAmoT6rnH1H7SldOA55ScPvffLss0bWxan7UZ4iXhEDElt9DdKjhaxVTc64QZHfx3xfj4wfci2GCYT-8d0ToHW25Ox5dLP7cuDtGdR0OdkNYxPYPlgmYaYWX0J0P7R7Wxz2GxsP4catDibSIR3KFooAxMgf_b09ANPGe2gXkqdS94BVbMm_3kLxXwyMCNydsYDpOlxeXac2zLi3kNeU2NvXKFXnkpEb_M9pWkkfk6MHdbWrRyIR4AKdmLIUteB2ewsUXFEBYOSiXTdbC_leQ9uACQp0iJDqWjmz5r_J0eoqGtlxYbmeyLo8k7N_I9_lzzjG0c9dMdlP0oc_df6yK4zC5w28VnGz97W9ULAqLvRpoHhRzdQVwWtWyIB_olOkT_k5JNH0vHfnoWS6Arg_Lxm9NSaK_LQTzeHLJl2Y2kW8TtDjiPZy2SVlc0Iy3q3RDKsRwN5cscViTVLyIVJ_2tViQGlwW6huU--o2aCT16bnsSqvIIYeM2lU6sTYGsgtRpCqdYA-tD51x-DCvBXegIfg4kUBHNQ7Ai4C8DQXgtKl4IMTTaK6_aJZzEthb5TAaNb72b6wkom4mHg7YjnQIeqVyAdxbfpGMUmDjmmDwOhP5Rvd0vbS0wgLTROqyTIRsacto9j4WFuL10-p0JgnvPNHUeh956HR7qc-Nukc6AIEt6DSeq4mOc1qMGFt75KtSNeX-lp7zPk_as2cD4wjj6RUxlbbuRlQ1diW0pz7WY3_DXOLFf9ZnOT0sF_UwZd36mQ2IxOZ0BadDk-G4VMF0YzmMtCQZw4YKBDNKfYfogs5aGbci11BdC4dP-WhZZ1YQapgX0Tnkn-ws74KhcpUT12yGZgnvlvlMpypS7w19H1y1IMKKkqGMXO_Q&opi=122715837)

**CREATE INDEX** constructs an index named *name* on the specified table. Indexes are primarily used to enhance database performance (though inappropriate use can result in slower performance).

The key **field** (s) for the index are specified as column names, or alternatively as expressions written in parentheses. Multiple fields can be specified if the index method supports multicolumn indexes.

An index field can be an expression computed from the values of one or more columns of the table row. This feature can be used to obtain fast access to data based on some transformation of the basic data. For example, an index computed on upper(col) would allow the clause WHERE upper(col) = 'JIM' to use an index.

PostgreSQL provides the index methods B-tree, hash, GiST, and GIN. Users can also define their own index methods, but that is fairly complicated.

When the WHERE clause is present, a *partial index* is created. A partial index is an index that contains entries for only a portion of a table, usually a portion that is more useful for indexing than the rest of the table. For example, if you have a table that contains both billed and unbilled orders where the unbilled orders take up a small fraction of the total table and yet that is an often used section, you can improve performance by creating an index on just that portion. Another possible application is to use WHERE with UNIQUE to enforce uniqueness over a subset of a table. See in the documentation for more discussion.

The expression used in the WHERE clause can refer only to columns of the underlying table, but it can use all columns, not just the ones being indexed. Presently, subqueries and aggregate expressions are also forbidden in WHERE. The same restrictions apply to index fields that are expressions.

All functions and operators used in an index definition must be ''immutable'', that is, their results must depend only on their arguments and never on any outside influence (such as the contents of another table or the current time). This restriction ensures that the behavior of the index is well-defined. To use a user-defined function in an index expression or WHERE clause, remember to mark the function immutable when you create it.

## Parameters

**UNIQUE**

Causes the system to check for duplicate values in the table when the index is created (if data already exist) and each time data is added. Attempts to insert or update data which would result in duplicate entries will generate an error.
**CONCURRENTLY**
: When this option is used, PostgreSQL will build the index without taking any locks that prevent concurrent inserts, updates, or deletes on the table; whereas a standard index build locks out writes (but not reads) on the table until it's done. There are several caveats to be aware of when using this option - see Building Indexes Concurrently [ **create_index** (7)].

*name*

The name of the index to be created. No schema name can be included here; the index is always created in the same schema as its parent table.

*table*

The name (possibly schema-qualified) of the table to be indexed.

*method*

The name of the index method to be used. Choices are btree, hash, gist, and gin. The default method is btree.

*column*

The name of a column of the table.
*expression*
: An expression based on one or more columns of the table. The expression usually must be written with surrounding parentheses, as shown in the syntax. However, the parentheses can be omitted if the expression has the form of a function call.

*opclass*
: The name of an operator class. See below for details.

**ASC**

Specifies ascending sort order (which is the default).

**DESC**

Specifies descending sort order.
**NULLS FIRST**
: Specifies that nulls sort before non-nulls. This is the default when DESC is specified.

**NULLS LAST**
: Specifies that nulls sort after non-nulls. This is the default when DESC is not specified.

*storage_parameter*
: The name of an index-method-specific storage parameter. See Index Storage Parameters [ **create_index** (7)] for details.

*tablespace*
: The tablespace in which to create the index. If not specified, default_tablespace is consulted, or temp_tablespaces for indexes on temporary tables.

*predicate*
: The constraint expression for a partial index.

**INDEX STORAGE PARAMETERS**

The optional WITH clause specifies *storage parameters* for the index. Each index method has its own set of allowed storage parameters. The B-tree, hash and GiST index methods all accept a single parameter:
**FILLFACTOR**
: The fillfactor for an index is a percentage that determines how full the index method will try to pack index pages. For B-trees, leaf pages are filled to this percentage during initial index build, and also when extending the index at the right (adding new largest key values). If pages subsequently become completely full, they will be split, leading to gradual degradation in the index's efficiency. B-trees use a default fillfactor of 90, but any integer value from 10 to 100 can be selected. If the table is static then fillfactor 100 is best to minimize the index's physical size, but for heavily updated tables a smaller fillfactor is better to minimize the need for page splits. The other index methods use fillfactor in different but roughly analogous ways; the default fillfactor varies between methods.

GIN indexes accept a different parameter:
**FASTUPDATE**
: This setting controls usage of the fast update technique described in in the documentation. It is a Boolean parameter: ON enables fast update, OFF disables it. (Alternative spellings of ON and OFF are allowed as described in in the documentation.) The default is ON.
: **Note:** Turning FASTUPDATE off via **ALTER INDEX** prevents future insertions from going into the list of pending index entries, but does not in itself flush previous entries. You might want to **VACUUM** the table afterward to ensure the pending list is emptied.

**BUILDING INDEXES CONCURRENTLY**

Creating an index can interfere with regular operation of a database. Normally PostgreSQL locks the table to be indexed against writes and performs the entire index build with a single scan of the table. Other transactions can still read the table, but if they try to insert, update, or delete rows in the table they will block until the index build is finished. This could have a severe effect if the system is a live production database. Very large tables can take many hours to be indexed, and even for smaller tables, an index build can lock out writers for periods that are unacceptably long for a production system.

PostgreSQL supports building indexes without locking out writes. This method is invoked by specifying the CONCURRENTLY option of **CREATE INDEX** . When this option is used, PostgreSQL must perform two scans of the table, and in addition it must wait for all existing transactions that could potentially use the index to terminate. Thus this method requires more total work than a standard index build and takes significantly longer to complete. However, since it allows normal operations to continue while the index is built, this method is useful for adding new indexes in a production environment. Of course, the extra CPU and I/O load imposed by the index creation might slow other operations.

In a concurrent index build, the index is actually entered into the system catalogs in one transaction, then the two table scans occur in a second and third transaction. If a problem arises while scanning the table, such as a uniqueness violation in a unique index, the **CREATE INDEX** command will fail but leave behind an ''invalid'' index. This index will be ignored for querying purposes because it might be incomplete; however it will still consume update overhead. The **psql \d** command will report such an index as INVALID:

```
postgres=# \d tab
       Table "public.tab"
 Column |  Type   | Modifiers
--------+---------+-----------
 col    | integer |
Indexes:
    "idx" btree (col) INVALID
```

The recommended recovery method in such cases is to drop the index and try again to perform **CREATE INDEX CONCURRENTLY** . (Another possibility is to rebuild the index with **REINDEX** . However, since **REINDEX** does not support concurrent builds, this option is unlikely to seem attractive.)

Another caveat when building a unique index concurrently is that the uniqueness constraint is already being enforced against other transactions when the second table scan begins. This means that constraint violations could be reported in other queries prior to the index becoming available for use, or even in cases where the index build eventually fails. Also, if a failure does occur in the second scan, the ''invalid'' index continues to enforce its uniqueness constraint afterwards.

Concurrent builds of expression indexes and partial indexes are supported. Errors occurring in the evaluation of these expressions could cause behavior similar to that described above for unique constraint violations.

Regular index builds permit other regular index builds on the same table to occur in parallel, but only one concurrent index build can occur on a table at a time. In both cases, no other types of schema modification on the table are allowed meanwhile. Another difference is that a regular **CREATE INDEX** command can be performed within a transaction block, but **CREATE INDEX CONCURRENTLY** cannot.

## Notes

See in the documentation for information about when indexes can be used, when they are not used, and in which particular situations they can be useful.

Currently, only the B-tree, GiST and GIN index methods support multicolumn indexes. Up to 32 fields can be specified by default. (This limit can be altered when building PostgreSQL.) Only B-tree currently supports unique indexes.

An *operator class* can be specified for each column of an index. The operator class identifies the operators to be used by the index for that column. For example, a B-tree index on four-byte integers would use the int4_ops class; this operator class includes comparison functions for four-byte integers. In practice the default operator class for the column's data type is usually sufficient. The main point of having operator classes is that for some data types, there could be more than one meaningful ordering. For example, we might want to sort a complex-number data type either by absolute value or by real part. We could do this by defining two operator classes for the data type and then selecting the proper class when making an index. More information about operator classes is in in the documentation and in in the documentation.

For index methods that support ordered scans (currently, only B-tree), the optional clauses ASC, DESC, NULLS FIRST, and/or NULLS LAST can be specified to modify the sort ordering of the index. Since an ordered index can be scanned either forward or backward, it is not normally useful to create a single-column DESC index - that sort ordering is already available with a regular index. The value of these options is that multicolumn indexes can be created that match the sort ordering requested by a mixed-ordering query, such as SELECT ... ORDER BY x ASC, y DESC. The NULLS options are useful if you need to support ''nulls sort low'' behavior, rather than the default ''nulls sort high'', in queries that depend on indexes to avoid sorting steps.

For most index methods, the speed of creating an index is dependent on the setting of maintenance_work_mem. Larger values will reduce the time needed for index creation, so long as you don't make it larger than the amount of memory really available, which would drive the machine into swapping. For hash indexes, the value of effective_cache_size is also relevant to index creation time: PostgreSQL will use one of two different hash index creation methods depending on whether the estimated index size is more or less than effective_cache_size. For best results, make sure that this parameter is also set to something reflective of available memory, and be careful that the sum of maintenance_work_mem and effective_cache_size is less than the machine's RAM less whatever space is needed by other programs.

Use DROP INDEX [ **[drop_index](https://linux.die.net/man/7/drop_index)** (7)] to remove an index.

Prior releases of PostgreSQL also had an R-tree index method. This method has been removed because it had no significant advantages over the GiST method. If USING rtree is specified, **CREATE INDEX** will interpret it as USING gist, to simplify conversion of old databases to GiST.

## Examples

To create a B-tree index on the column title in the table films:

```
CREATE UNIQUE INDEX title_idx ON films (title);
```

To create an index on the expression lower(title), allowing efficient case-insensitive searches:

```
CREATE INDEX lower_title_idx ON films ((lower(title)));
```

To create an index with non-default sort ordering of nulls:

```
CREATE INDEX title_idx_nulls_low ON films (title NULLS FIRST);
```

To create an index with non-default fill factor:

```
CREATE UNIQUE INDEX title_idx ON films (title) WITH (fillfactor = 70);
```

To create a GIN index with fast updates disabled:

```
CREATE INDEX gin_idx ON documents_table USING gin (locations) WITH (fastupdate = off);
```

To create an index on the column code in the table films and have the index reside in the tablespace indexspace:

```
CREATE INDEX code_idx ON films(code) TABLESPACE indexspace;
```

To create a GiST index on a point attribute so that we can efficiently use box operators on the result of the conversion function:

```
CREATE INDEX pointloc
    ON points USING gist (box(location,location));
SELECT * FROM points
    WHERE box(location,location) && '(0,0),(1,1)'::box;
```

To create an index without locking out writes to the table:

```
CREATE INDEX CONCURRENTLY sales_quantity_index ON sales_table (quantity);
```

## Compatibility

**CREATE INDEX** is a PostgreSQL language extension. There are no provisions for indexes in the SQL standard.

## See Also

ALTER INDEX [ **[alter_index](https://linux.die.net/man/7/alter_index)** (7)], DROP INDEX [ **[drop_index](https://linux.die.net/man/7/drop_index)** (7)]

## Referenced By

**[create_table](https://linux.die.net/man/7/create_table)** (7), **[create_tablespace](https://linux.die.net/man/7/create_tablespace)** (7)