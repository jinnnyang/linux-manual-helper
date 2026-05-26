---
title: "regcomp(3): POSIX regex functions - Linux man page"
source: "https://linux.die.net/man/3/regcomp"
---

# regcomp(3) - Linux man page

## Name

regcomp, regexec, regerror, regfree - POSIX regex functions

## Synopsis

```
#include <sys/types.h>
#include <regex.h>

int regcomp(regex_t *  preg  , const char *  regex  , int   cflags  );

int regexec(const regex_t *  preg  , const char *  string  , size_t   nmatch  ,
            regmatch_t   pmatch[]  , int   eflags  );

size_t regerror(int   errcode  , const regex_t *  preg  , char *  errbuf  ,
                size_t   errbuf_size  );

void regfree(regex_t *  preg  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMM2xuZGFPczVRREZVTTdSQWdkS0hRYnBRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLeEArPEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3MtSTkwWVJObHQ0Q3l4UXRFTVhndHBVdk9NRV9LS0hNNXBSbVoxSTVCRTdXWlMtZFZlbUdSeVB5LXQxblFwTW1BUTdscDdSSUxjTWdsV29SQWowZUZrM1B1M1YzXzRWZTdEVmdPSjY0R2t4akZESFlDbEFJOS1oVDFycEZjT3dhN0ZuQjV2Y3NpdGdmSjNDTE5lNXhzbl93MVplNkIyc0laa1cwbzdCSHVTQlR1aUZmejRoNFVPREdLZFZVN1FjT1dOSHlBZHFySnJvZm1xUDhOQUI2ZU9IUV9GSVl5UmY3TVZMNFNqdDBUX2preFY4MERSR0wwZ3o0RW1LQVhuVDRnb1NQOXJWb0RpMDZIVVVhTS11dkJaNjktOVRZNktYZDlIVU41RG45ZFZWNEhyMXpFY2cxd29NdjdfdFV5U1VEQkE1czVXbEF2THlPcUotSEloYTM3T0NKT1dkWkh1RmJsXzlsczRiQXpwNDdIWTF2UExzaTZYdmozWFdheEdfUFFSYVpsdEJHQ0ZHSEVKcWJCNkliSmZVSmVOMHM1T1FDeW1oOFJka3ZxSU1penZQLUlhd0kyYUNjQzV6TVJuUnhOX01seExjX2JZUFJBZkJ0QW9halFGOXNKSWxEZFJTQ2wtXzVKN3N5blFvSnJuNlV4dHFHZXpKa1JtSXJrOFpsdFBKZm5Tc2xqZWtzTHpHSkV3dVQ2WnBad0NVUVQyTjN4WEF4WkZvelV1NzdwSFNCS3hMUjk1SURaa2lHWW0tVTVxTjZBOUktZkpzZjFGWHhaT2dZbzhNOEZQYnV0Z1l2SHZJeFNDNzhMcVByMFQzeTc5SE1wV2JQNmJzU1RLNExraEZIWHlGOEFOTTlKdWRqYjIyMkRQNElDNVN6SWRSSU83MXB2WE50UUFzekN6b0g2Z3hNYk1qODZXdEdaREZxMmtGSXdEV1BaNnJzZzZEN0RuVXRZSkd1M0Z0bjJrb1ZnUHVKVVlEZGY0ajlrTjgwWl9JMWw5SlRfS3BibWtLMjVEMl81S1laWkhZaTM2UmlOLTZNMy1iRENENkNRTEFnckJscG9SZlZxeTlHRERJU0p1UUJlcUMzZTZQVURxRnJETVFtaWlSN1NfejA5RXJoVUZpZk16Nm9PWWlLNmpyUDBVYWtna3gzYk9KWGlOeEZtaHJyaDdEaTNrSWhGTXczRFRNWGxLVXlfMVk1TlhvaHlOWHRPelBaUW5lLVNDN3o3eDZkZm16Z2RjUDd4RGdTSXBWeklNMmFqVEtIQW8yd0JMY3Nycy1rTDZUTkZ5RFRMdDNMOFh5Tm9SaHY3Yy0xdDVjcjdHOHgwdTFNREFtYVR3cy1WTmhvU3kyMEFnTjE0WFdxX0RFRUp5VFZaaW9zcU1abDNLN1BJVW4zeWp5OWFoSEpSVGVWbXU2LXVPeVkwUzZocE1tT1BVT2tuOGZ1MF9VVGpJTXE1b09GMDRTN0JyOElOYmZkdWpPWnJJR1NhTC15d191cnJURDA2Y2xzNlpNTVVLRWlLWmlPVjBYR2FRNmVQVjAxUm52dWFSMHNYQjhjZTRCeHBiLXVGaUNCRlFNNC05Si16RmdEMEFRYmtmSFZEX0RlcHRTeXlrME1BRGpCWkVidTBDdEpBbVdQWGVaX3dfVGljT3pMMFNLWjlHM3lmcmxRSkdpWWN4aVZKMGdaQy1PQWRISG91QXlYWHA4T1NRMHNLZ3p0bzVDaWY0WDVNajBYX0hpcE4zTDFwXzcxYk9VejFVUVlrOUNJYVViZ29MWG85SzJidWcwY0tldm5US1B3RV9kZy15VVNRVFhnVUFUYjczVUtKYktzVEk0YzMtQkhZWmVRJnNhaT1BTWZsLVlTMWRjWXJ1T3dEZWVJZW5nSGpJb3N5aVktN0hCWkFkcjFSaGpuRi1maml0Zy1PMElwWG1VQ0RfeGVnOGV4QmN1YkpOajFpNDAxbHRlQUdtRUNGcWhoVVprVTdiSzl1STNXcUVvMzFweWVDRDh6MmJ3YmZTOENXVmdVdndUcTlWVUNGU2g4ZVMxNk0tdnFvcGNsQ1laWjN2bEg5NV9tTUFOUGZZSGNITVozMUdNMWdmSEJHOUF3blBMTFVMcndIcEg5dVFSZ0hwUnJ4N05iX05aNHJLM1hCbVJpVHJmMHpYRDluOTFFdU5JS0NjaXBCdlMtcW54bjVtNE1kejFHa2taYURKZTgzdmZ6ZDdfY3lIbEpSTEh4Skk4U0IyY3ZoYlVybE90T0lsYjlSLUhOQl90MTByOERKeTVyOUJJcU9PbGZ6X2hYb1lBRjkyaEU4cnZGbWl6dk5FUSZzaWc9Q2cwQXJLSlN6R2oweFJ4dzRZTUFFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZleXlTa0RMQUtQMWFDdEVpeEhwZllYd0VUcU5sQ2ExU1E0aVhxUE9HZ0hna3d5azdkYWZYbmlnbVh5NTNmQzI1bWFOeHpPTlZXYUU4ZWE3T001cjh0Q3c4TWx0Y09DM0Z4Zk1qLWZ1WDdUUHdBdTRXdV9xQ2VzdUM5UzZDSUZDMDlOUjVRSFVwQU5XaEZuWWdiN2xUaWR3ZUhRenZ0MWNFTktKY3VIUzZ6RVp2bC1xbzZhT2M3bzh0Z2xQOXBTLWJRWDJWMGNEdU5teWJrdGFLZmNaLWVqN0dyWk8xM1MzS3ZIYkEzdHQ1cFVraWJkbmptV3pKNURxSzg5cXVHSUJyUnpwWTIzbVk2cWg3UG5lOXhnQhIAGgAgASgAMAQ4ABoeChpDTDNsbmRhT3M1UURGVU03UkFnZEtIUWJwURAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBj5PpMcCar2DBcP2kPIPqOjtqAqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBCakCc5I__WbBgz6oAwHIA8sEqgTZAU_QyfzKH7Ic-jyfLIErV3UdPDKx17NISAyYsiQ6MybzFxM4Dw1oWPqKk7J1XKSxU8_i83HKgfqqkJea3t2aHHyq5ibCb-pejWJlltn-YbK4-P7wZc7m1-9UBbCcThUrJkf9NAJgTsSq92fTwsTt_o32x8kKBtQdbEPzmlUtsm25qE8_MaSxRLGVtpvlCrDlXVcp9AsZV_lbo-O0j40HnLKtqsbgRjTJw-njwYyiv1Jzy972dVeDS3hIu4MC0XuZMTgEOTiU184zfGuzdTENt4eiCStyXSOxjuXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlifyZ3WjrOUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjg6Z3WjrOUAxVDO0QIHSh0G6XwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE&num=1&cid=CAQS0QEABaugfeyySkDLAKP1aCtEixHpfYXwETqNlCa1SQ4iXqPOGgHgkwyk7dafXnigmXy53fC25maNxzONVWaE8ea7OM5r8tCw8MltcOC3FxfMj-fuX7TPwAu4Wu_qCesuC9S6CIFC09NR5QHUpANWhFnYgb7lTidweHQzvt1cENKJcuHS6zEZvl-qo6aOc7o8tglP9pS-bQX2V0cDuNmybktaKfcZ-ej7GrZO13S3KvHbA3tt5pUkibdnjmWzJ5DqK89quGIBrRzpY23mY6qh7Pne9xgB&sig=AOD64_21KS22KToedZLhN-olOOzgIIlN6Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIveWd1o6zlAMVQztECB0odBulEAEYASAAEgLG__D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWW2-1wAFEDpqQ01epLyYXvGHzskUjNl35Z-_3in7LQD8qYw-SLTCpwioQwoS8IQSIGTFn7ZuESiEzL91plfFaGyr3d4Rdw2p2iyvZtEd__n4f4RC-lXo03BIVtf6aZ4GywFAzJfzwCYEClYQmpAkuA4vCCJbbCqFzBivdE2G4o4ieR5AG6PxpCM7bMnQsUn0jKI1_7JN8rKppJnFMMIacNC_-xaXUQAYfOKZwBWgxmyiF6wFqUIRQEASla3EoHJsen0kWxLPRmFlHyQ7UAqAOJQOdEFUR_GzGT-t3Qq4m2Yo2sfiO-0NOD_PZYudWii92br-ct7yqLmFoUSs17yKsMcMG9NcPy52b7h_w0asebymkaaja0mbgjP0xwpK8vzgA9GwlTVYVpky1m8IbdSmP4fgl499zdtochwyXpYnuQTFVXKRHlUnf_G3hw4JrDdglopzXlKyKHaC_lZZ7YbKrQvChjHonpO57c3EV0zm2rZ9U9KTmMiR7NAoH7RETeo9rkOA-wfQWALmana1BODAKyhwLAYmRWBToMc_WElgqA2woqkB6tStqHtcWbgrhkOehR7L-WoHRD3-MXXfGE9FU7WWDt4F8L174QQ6LXKu_tMWGgdLw8aw3dc_ROthYe7aGmEEecyGwsFutmDaBFgWygwXfIFCZkOCbPLpoRQ02gwvhsouFJNOEnKjetJlGWH8mPG2CdM9FKRu33ZfRQnn3eVWdJv0LSFNqBKqLBbNGmYx0xiPq711PJa3v5jC51P1wePqzQd_Sibg6cKgepVNrJoSbzcTaoQ9cBMcD1ZlSqZmp2e2IEcpi8KLBsKG45WhSUCIxpEwd6XLpMbVvon8GszuBr8i0gj_PgbNV0IzxAYB_kUk_qk_QTmFYIFdsb7eufrj1z6lXKEjF9JecJ3Qhxi_Js7-sE4xYdqT-wZl919X0kra7gZg3-sHN_cx6g9CbUhjMZq6xy_E0sI97uX3p0b0AABKjm5ravbLxjIT6lR4064mtVk9XsoiXgEdGZ3wdb7nc9HbPMMMJQI_QAHPqfUJrqRb4xXu9sqGwa9Xotwmx6wK3iEFhNvZbZD7nMQMvpun3Omuu1ElBRgMP6CVbqtGob5L_nlU3cBUj7steH-xN58MEKC8zfD9WGTtLgBM4A0h-iwZrOdQ7WqKtUM4oykSfMn8OWm8JPsu4KSVtkbpy42n40FT5S9J7mWT9Vs70WnRZBmuDGAO3fE9MV4Ec6jGhCoNbzffaUuTi2m9qK4xpGlXQm1KSTvs-lRd8EXUXY6CMTILdqdkFpteVyQ3DmuX0RRiX9FstyugPHLoiNZPaIwAd_rXwOKbI-kz5z960YJ9fLA39-BjYEekwCHUixoTB4p09PgrwpmB9qls3NJaFMf-c_qVMGWBfeWwsT6NJF31XuqVPPtW1WLW0F7cwHQgKvjBDUA_03SUK6fvMHx03ShbNfv0KxO2azrqVtoNsXn9cli0pMMKrwojT6LW_RaPyATXyMzUyQW5iVDQnopDF_m2KJflteilmV_JATilOLxlWnujix0E4aK9dRHifvHuq_lnIX7aQ0tsIvwIkknYoAREpnA-Be4KaVaC5vwRVzglJ6KUahsJm0NX8zb4y8mjyTTLkWpYifpAe1MuJ70jR8QDBWXVXuLsJQWjUsvUHfpiU6_nrNe0nwSiJpojprfKD3iZADOpbpgjrjCOBmF6cvLOqSrl1uE9AJdEhFz_DKaHKoN3cqjVRf4GzokSMZAftUQQfJQvb_bzUbEPpl7ysSiKbl9feCipm--5lWbAZDcg8_6Qcv033YvwsQrsz0dVL-h8vmB2pg70zUUOZugAj_vTv7Iat4R4NGz4YTpamO8uc-xO1a6hNOjmR1mNIRiSTZ9YV2x8VA9iqcsXxWwsud2OMtbybo6nEnfohS3_8752XwsogazLqVOSoHr2AK1KyWGwGpmN4FuH3XSYmkkxPxR5caEqT4Yo2doTeb1QR4Hl2SwnvVBckAzitVm1Pkw-5enmxDsUSC9l939LM2CZ11J5xtjkbzJrkIecv30Xwgma-qy24opFz89I7l9h5FCa6Wrg_Gk8w7P34XiFaZ2A7d1DprH4ygfVrfrbgQKy-dBrIB25l1Oy0WdlH0hxoq5FCEepR_LaIXF86FS5exZB86foeQ2dDnKsq7kijckBH7G2Ek7s-0_4BWXzxrtyRt1rLXkrw2hkvSJrEEr_odN9jlVFKDKcWci_rliOKTOmO9ZnSitmEq9Atz-jLruvHeul84wJkbMq-LIBOFid3mQ0i7FqqLYuvEF-SQVt_kL3vDLgEqBrv_dM5IopJtCMaooOU4fCJVhpCT1rafOENWivWQenRd6zv8I5walU2pyigX7x0VI2Eaa-rEAP1MnRap-ho4n383KAykpsbk0k9Lvrc6Fw&opi=122715837)

**POSIX regex compiling**

**regcomp** () is used to compile a regular expression into a form that is suitable for subsequent **regexec** () searches.

**regcomp** () is supplied with *preg* , a pointer to a pattern buffer storage area; *regex* , a pointer to the null-terminated string and *cflags* , flags used to determine the type of compilation.

All regular expression searching must be done via a compiled pattern buffer, thus **regexec** () must always be supplied with the address of a **regcomp** () initialized pattern buffer.

*cflags* may be the bitwise- **or** of one or more of the following:
**REG_EXTENDED**
: Use **POSIX** Extended Regular Expression syntax when interpreting *regex* . If not set, **POSIX** Basic Regular Expression syntax is used.

**REG_ICASE**
: Do not differentiate case. Subsequent **regexec** () searches using this pattern buffer will be case insensitive.

**REG_NOSUB**
: Do not report position of matches. The *nmatch* and *pmatch* arguments to **regexec** () are ignored if the pattern buffer supplied was compiled with this flag set.

**REG_NEWLINE**
: 
  Match-any-character operators don't match a newline.
  
  A nonmatching list ( **[^...]** ) not containing a newline does not match a newline.
  
  Match-beginning-of-line operator ( **^** ) matches the empty string immediately after a newline, regardless of whether *eflags* , the execution flags of **regexec** (), contains **REG_NOTBOL** .
  
  Match-end-of-line operator ( **$** ) matches the empty string immediately before a newline, regardless of whether *eflags* contains **REG_NOTEOL** .

**POSIX regex matching**

**regexec** () is used to match a null-terminated string against the precompiled pattern buffer, *preg* . *nmatch* and *pmatch* are used to provide information regarding the location of any matches. *eflags* may be the bitwise- **or** of one or both of **REG_NOTBOL** and **REG_NOTEOL** which cause changes in matching behavior described below.
**REG_NOTBOL**
: The match-beginning-of-line operator always fails to match (but see the compilation flag **REG_NEWLINE** above) This flag may be used when different portions of a string are passed to **regexec** () and the beginning of the string should not be interpreted as the beginning of the line.

**REG_NOTEOL**
: The match-end-of-line operator always fails to match (but see the compilation flag **REG_NEWLINE** above)

**Byte offsets**

Unless **REG_NOSUB** was set for the compilation of the pattern buffer, it is possible to obtain match addressing information. *pmatch* must be dimensioned to have at least *nmatch* elements. These are filled in by **regexec** () with substring match addresses. The offsets of the subexpression starting at the *i* th open parenthesis are stored in *pmatch[i]* . The entire regular expression's match addresses are stored in *pmatch[0]* . (Note that to return the offsets of *N* subexpression matches, *nmatch* must be at least *N+1* .) Any unused structure elements will contain the value -1.

The *regmatch_t* structure which is the type of *pmatch* is defined in *<[regex.h](https://linux.die.net/include/regex.h)>* .
: 
  ```
  typedef struct {
      regoff_t rm_so;
      regoff_t rm_eo;
  } regmatch_t;
  ```

Each *rm_so* element that is not -1 indicates the start offset of the next largest substring match within the string. The relative *rm_eo* element indicates the end offset of the match, which is the offset of the first character after the matching text.

**POSIX error reporting**

**regerror** () is used to turn the error codes that can be returned by both **regcomp** () and **regexec** () into error message strings.

**regerror** () is passed the error code, *errcode* , the pattern buffer, *preg* , a pointer to a character string buffer, *errbuf* , and the size of the string buffer, *errbuf_size* . It returns the size of the *errbuf* required to contain the null-terminated error message string. If both *errbuf* and *errbuf_size* are nonzero, *errbuf* is filled in with the first *errbuf_size - 1* characters of the error message and a terminating null byte ('\0').

**POSIX pattern buffer freeing**

Supplying **regfree** () with a precompiled pattern buffer, *preg* will free the memory allocated to the pattern buffer by the compiling process, **regcomp** ().

## Return Value

**regcomp** () returns zero for a successful compilation or an error code for failure.

**regexec** () returns zero for a successful match or **REG_NOMATCH** for failure.

## Errors

The following errors can be returned by **regcomp** ():

**REG_BADBR**
: Invalid use of back reference operator.

**REG_BADPAT**
: Invalid use of pattern operators such as group or list.

**REG_BADRPT**
: Invalid use of repetition operators such as using '*' as the first character.

**REG_EBRACE**
: Un-matched brace interval operators.

**REG_EBRACK**
: Un-matched bracket list operators.

**REG_ECOLLATE**
: Invalid collating element.

**REG_ECTYPE**
: Unknown character class name.

**REG_EEND**
: Nonspecific error. This is not defined by POSIX.2.

**REG_EESCAPE**
: Trailing backslash.

**REG_EPAREN**
: Un-matched parenthesis group operators.

**REG_ERANGE**
: Invalid use of the range operator, e.g., the ending point of the range occurs prior to the starting point.

**REG_ESIZE**
: Compiled regular expression requires a pattern buffer larger than 64Kb. This is not defined by POSIX.2.

**REG_ESPACE**
: The regex routines ran out of memory.

**REG_ESUBREG**
: Invalid back reference to a subexpression.

## Conforming To

POSIX.1-2001.

## See Also

**[grep](https://linux.die.net/man/1/grep)** (1), **[regex](https://linux.die.net/man/7/regex)** (7)  
The glibc manual section, *Regular Expression Matching*

## Referenced By

**[acpi_listen](https://linux.die.net/man/8/acpi_listen)** (8), **[acpid](https://linux.die.net/man/8/acpid)** (8), **[ausearch_add_regex](https://linux.die.net/man/3/ausearch_add_regex)** (3), **[fortune](https://linux.die.net/man/6/fortune)** (6), **[pmdaweblog](https://linux.die.net/man/1/pmdaweblog)** (1), **[powerman.dev](https://linux.die.net/man/5/powerman.dev)** (5), **[re_comp](https://linux.die.net/man/3/re_comp)** (3), **[rpmatch](https://linux.die.net/man/3/rpmatch)** (3), **[sysconf](https://linux.die.net/man/3/sysconf)** (3), **[trace-cmd-report](https://linux.die.net/man/1/trace-cmd-report)** (1), **[urlview.conf](https://linux.die.net/man/5/urlview.conf)** (5)