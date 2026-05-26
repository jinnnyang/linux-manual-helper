---
title: "mindi(8): tool for creating boot/root disks - Linux man page"
source: "https://linux.die.net/man/8/mindi"
---

# mindi(8) - Linux man page

## Name

mindi - a tool for creating boot/root disks

## Synopsis

**mindi**  
**mindi -v** | **--version** | **-V** | **-version**  
**mindi --findkernel**  
**mindi --makemountlist** *file*  
**mindi --usb** *device*  
**mindi [--max-compressed-size** *max* **] --custom** *parameters*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNNWGJudXZyc3BRREZmNkxmd1FkLUtzSXlnGAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiu1ZPi-_____8BMK7Vk-IDOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1Tngwc0RUZElRei1jVHJGZnZGVkJSN0ozTGtBb1pCaVBnRzlYM2hzNGtYRXE0ek5kVmJUQmR2eXdiaUMxVFRuTDlwT2dJeTJ1LWx4UDMxQm8yRm9hLUJQOEVTcHdOazczcWNXSTdwcGwyLUNlRlRRUnBHZHJEQ3FYLWxEU0dIcGF6aHYwOEVZc1dLaEFsMzNzdWQ5b3RlTmppRnhlWDh0eG0zNmx4TENBYnQ5S0RwYjBoc1Uxd3pHeUpab0R6RTBmZkRiNGJEdGdHam82THktTXQ5eUkmc2FpPUFNZmwtWVNNLVAybUZsVEF5UkUxTGVaekswWUdxSkI2Y3l0bFdpMmlqd01oU0FRZWxnTGx2Q0RwLThuZ1JGR1NhdUN3VGNCanlEZ3AtZ0ZIbzlIaVRFd04xRDQ1NG11NzNjZllVa3daX2o4RDNMRk1xdmwyd1hTQ1Fqa2hNSl9hRmoxbk4zTDNyc2RzOHFlRm5vUFR1VkZHTll1WkRCYy0wZEtMbXI3Q1RBUUY3eldkUGtxTHFNYlJrMGpxOWlkeHJMTFY1TTllaTNDMXFZcGZtWEY0alh3YjkteUtESmY4RkVzNU4tSW5qd3B6OWFEU1VmZlJ4c1dHREliTVp0NDBEZ0pyOERaYVFtcVE0R3c0aTdXbXcxNjFzSHJyemhZaUU3R2Y5OGNHTzI3QUh1c0EwQkg2VFc3Q0pTMTZFbmgtQVhZVkxDd1JlU0tfJnNpZz1DZzBBcktKU3pNbllmb0FWSk5aVEVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmF2ZjJHS3NrVHdwU0xDV2d4aUZGZFE0eFNCSXc2clV1MGpjQ0FLZWhXd0ZzWC1JRXBLSmlIQzJES3VxcjNaUXdNZFN1UWhpZXdaMVRNcjhkODFMMFBtRWpUYlhxcmNFdkl2WVB5Y3FYaUlnWkVncDBtT3hvZjFZMXk1b2dQT0thU21tNUVmVUpjYTJpNHdGZGVEbkhaNlk1SUdpeFQ5QUQ5M0hlaTFtcmtqdGFfckdYQlZTYmhrOGZNTWV5VktKOExsRUYwc0tjckJ4UE95UnY0cVJhVmR2Q0xReV95QmtNTkV3Qmw1UFV1a1gycWR4amFpR05ZT0NpcVZlUC0yaVNSNXZyMFN1cU0taHRqNlk1eGdCEgAaACABKAAwBDgAGh4KGkNNWGJudXZyc3BRREZmNkxmd1FkLUtzSXlnEAU" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7Xm-HKMCasXdNv6X_tMP-Nei0Ayi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBNcBT9DX14FB9yl7_w5FBlv7_MQRF62sAK5e6flbbNMeZJTqayp3l3BtUtVmSf2Mxma7SMFvUBbMz7QWg4Kl1jVR9dT6hERjNI44827HvGiAf6UkSSlK0jVtlRHDRiGZ5BKM6FmBITdZ0OwfKVNNlYQeBwS3BFdi5mY7nCYgMEdUYGxmVcjo66bq8j7YyRj5tB3P5yKQyIjADziB1RRHTmTQN3j7M-O9ulfNrqmAu9rzv0qqXjCXQPx5mLq3OFUzJtlgwFtFNlNKk4xyKCyyRWgU3_QXZSobE8HABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljX6Zrr67KUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwLKgYKBJbisQKQAQGqDQJKUMgNAeoNEwif4J7r67KUAxX-i38EHfirCMrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIv4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE&num=1&cid=CAQS0QEABaugfavf2GKskTwpSLCWgxiFFdQ4xSBIw6rUu0jcCAKehWwFsX-IEpKJiHC2DKuqr3ZQwMdSuQhiewZ1TMr8d81L0PmEjTbXqrcEvIvYPycqXiIgZEgp0mOxof1Y1y5ogPOKaSmm5EfUJca2i4wFdeDnHZ6Y5IGixT9AD93Hei1mrkjta_rGXBVSbhk8fMMeyVKJ8LlEF0sKcrBxPOyRv4qRaVdvCLQy_yBkMNEwBl5PUukX2qdxjaiGNYOCiqVeP-2iSR5vr0SuqM-htj6Y5xgB&sig=AOD64_26TxZvpwEu9x6acGKqSjOt8rL9yA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE)[aaPanel - Linux Control Panel](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7Xm-HKMCasXdNv6X_tMP-Nei0Ayi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBNcBT9DX14FB9yl7_w5FBlv7_MQRF62sAK5e6flbbNMeZJTqayp3l3BtUtVmSf2Mxma7SMFvUBbMz7QWg4Kl1jVR9dT6hERjNI44827HvGiAf6UkSSlK0jVtlRHDRiGZ5BKM6FmBITdZ0OwfKVNNlYQeBwS3BFdi5mY7nCYgMEdUYGxmVcjo66bq8j7YyRj5tB3P5yKQyIjADziB1RRHTmTQN3j7M-O9ulfNrqmAu9rzv0qqXjCXQPx5mLq3OFUzJtlgwFtFNlNKk4xyKCyyRWgU3_QXZSobE8HABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljX6Zrr67KUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwLKgYKBJbisQKQAQGqDQJKUMgNAeoNEwif4J7r67KUAxX-i38EHfirCMrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIv4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE&num=1&cid=CAQS0QEABaugfavf2GKskTwpSLCWgxiFFdQ4xSBIw6rUu0jcCAKehWwFsX-IEpKJiHC2DKuqr3ZQwMdSuQhiewZ1TMr8d81L0PmEjTbXqrcEvIvYPycqXiIgZEgp0mOxof1Y1y5ogPOKaSmm5EfUJca2i4wFdeDnHZ6Y5IGixT9AD93Hei1mrkjta_rGXBVSbhk8fMMeyVKJ8LlEF0sKcrBxPOyRv4qRaVdvCLQy_yBkMNEwBl5PUukX2qdxjaiGNYOCiqVeP-2iSR5vr0SuqM-htj6Y5xgB&sig=AOD64_26TxZvpwEu9x6acGKqSjOt8rL9yA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE)[aaPanel](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7Xm-HKMCasXdNv6X_tMP-Nei0Ayi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBNcBT9DX14FB9yl7_w5FBlv7_MQRF62sAK5e6flbbNMeZJTqayp3l3BtUtVmSf2Mxma7SMFvUBbMz7QWg4Kl1jVR9dT6hERjNI44827HvGiAf6UkSSlK0jVtlRHDRiGZ5BKM6FmBITdZ0OwfKVNNlYQeBwS3BFdi5mY7nCYgMEdUYGxmVcjo66bq8j7YyRj5tB3P5yKQyIjADziB1RRHTmTQN3j7M-O9ulfNrqmAu9rzv0qqXjCXQPx5mLq3OFUzJtlgwFtFNlNKk4xyKCyyRWgU3_QXZSobE8HABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljX6Zrr67KUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwLKgYKBJbisQKQAQGqDQJKUMgNAeoNEwif4J7r67KUAxX-i38EHfirCMrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIv4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE&num=1&cid=CAQS0QEABaugfavf2GKskTwpSLCWgxiFFdQ4xSBIw6rUu0jcCAKehWwFsX-IEpKJiHC2DKuqr3ZQwMdSuQhiewZ1TMr8d81L0PmEjTbXqrcEvIvYPycqXiIgZEgp0mOxof1Y1y5ogPOKaSmm5EfUJca2i4wFdeDnHZ6Y5IGixT9AD93Hei1mrkjta_rGXBVSbhk8fMMeyVKJ8LlEF0sKcrBxPOyRv4qRaVdvCLQy_yBkMNEwBl5PUukX2qdxjaiGNYOCiqVeP-2iSR5vr0SuqM-htj6Y5xgB&sig=AOD64_26TxZvpwEu9x6acGKqSjOt8rL9yA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE)[Install](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7Xm-HKMCasXdNv6X_tMP-Nei0Ayi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBNcBT9DX14FB9yl7_w5FBlv7_MQRF62sAK5e6flbbNMeZJTqayp3l3BtUtVmSf2Mxma7SMFvUBbMz7QWg4Kl1jVR9dT6hERjNI44827HvGiAf6UkSSlK0jVtlRHDRiGZ5BKM6FmBITdZ0OwfKVNNlYQeBwS3BFdi5mY7nCYgMEdUYGxmVcjo66bq8j7YyRj5tB3P5yKQyIjADziB1RRHTmTQN3j7M-O9ulfNrqmAu9rzv0qqXjCXQPx5mLq3OFUzJtlgwFtFNlNKk4xyKCyyRWgU3_QXZSobE8HABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljX6Zrr67KUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwLKgYKBJbisQKQAQGqDQJKUMgNAeoNEwif4J7r67KUAxX-i38EHfirCMrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIv4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE&num=1&cid=CAQS0QEABaugfavf2GKskTwpSLCWgxiFFdQ4xSBIw6rUu0jcCAKehWwFsX-IEpKJiHC2DKuqr3ZQwMdSuQhiewZ1TMr8d81L0PmEjTbXqrcEvIvYPycqXiIgZEgp0mOxof1Y1y5ogPOKaSmm5EfUJca2i4wFdeDnHZ6Y5IGixT9AD93Hei1mrkjta_rGXBVSbhk8fMMeyVKJ8LlEF0sKcrBxPOyRv4qRaVdvCLQy_yBkMNEwBl5PUukX2qdxjaiGNYOCiqVeP-2iSR5vr0SuqM-htj6Y5xgB&sig=AOD64_26TxZvpwEu9x6acGKqSjOt8rL9yA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7Xm-HKMCasXdNv6X_tMP-Nei0Ayi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBNcBT9DX14FB9yl7_w5FBlv7_MQRF62sAK5e6flbbNMeZJTqayp3l3BtUtVmSf2Mxma7SMFvUBbMz7QWg4Kl1jVR9dT6hERjNI44827HvGiAf6UkSSlK0jVtlRHDRiGZ5BKM6FmBITdZ0OwfKVNNlYQeBwS3BFdi5mY7nCYgMEdUYGxmVcjo66bq8j7YyRj5tB3P5yKQyIjADziB1RRHTmTQN3j7M-O9ulfNrqmAu9rzv0qqXjCXQPx5mLq3OFUzJtlgwFtFNlNKk4xyKCyyRWgU3_QXZSobE8HABM74haX3AogFj_md6iagBi6AB5e_jc8BqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrECqAfCyLEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljX6Zrr67KUA7EJnbnOJrMYsciACgGKClhodHRwczovL3d3dy5hYXBhbmVsLmNvbS9pbmRleF90dWlndWFuZzJ2aWV3Lmh0bWw_Z2FkX3NvdXJjZT01JmdhZF9jYW1wYWlnbmlkPTEwNDIzMzM2MDc5mAsByAsB4AsBgAwBogwLKgYKBJbisQKQAQGqDQJKUMgNAeoNEwif4J7r67KUAxX-i38EHfirCMrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIv4QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE&num=1&cid=CAQS0QEABaugfavf2GKskTwpSLCWgxiFFdQ4xSBIw6rUu0jcCAKehWwFsX-IEpKJiHC2DKuqr3ZQwMdSuQhiewZ1TMr8d81L0PmEjTbXqrcEvIvYPycqXiIgZEgp0mOxof1Y1y5ogPOKaSmm5EfUJca2i4wFdeDnHZ6Y5IGixT9AD93Hei1mrkjta_rGXBVSbhk8fMMeyVKJ8LlEF0sKcrBxPOyRv4qRaVdvCLQy_yBkMNEwBl5PUukX2qdxjaiGNYOCiqVeP-2iSR5vr0SuqM-htj6Y5xgB&sig=AOD64_26TxZvpwEu9x6acGKqSjOt8rL9yA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIxdue6-uylAMV_ot_BB34qwjKEAEYASAAEgLQePD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVaHiNtrGnKihq5DiRhhUZywhV1L38C-Cy_VeV-3FpMX8yDnCSwqoGc24yUzttoAYb0_4Ni4lBrQE4DdXbIjb5X1ZicEtTjh0lnUQQSZKdM4_hpogRUx5BaEWx_tBZow0uqcutErz4zXzSaBVjB8B8JUZufCvVvXgxCkXoVBPmcuXao5xHOWQfU0OZkAw0elEeDq75jhFITtdvNDRKouSx9BISOhmnayHOfP_ORiQmxnf7M4M35F_LlQrDXD5SdqAVlrFjo9yvyY0OZuOqii8PS2saNhpMIPLqYkZPqQk84Q4whjAWGnGCd1YrKEovRsj_MjCsR6FgyBSoatcaREzmxrfr8WgT30Zj3j58ApOTfGO4wFXLai89fcGtzXrxk7dcJDMi5fF08o_T5y3qr0v4gK_LthLg9fSGoHX08aS3in21XFLx1zlJgGW0Yb94dqmA70FAO4vUYOhrfnsXS-baYaNmZRfR3PQK1hnaqwiRK6B1Nqc7c0fD2gDr3DKVFulpxpovqm2pcHLH6FmoYt8jLGQjwacXhU_EHj8bb6e37wKJWQrWcarljfO3xKCIzAwSVQbpZPhHzS8nLObl_CsgTPNMHcm1aR4ozEZTwoHmS8fbZC9MVDeyimEiTSh9wLMD63ygeDZj-WiJGjggCqfX-OM7-vLP0CcSa4oSXR_Sq4n9x3vKnyd725zjYWNmDnaVzRGj6enwrRY37k04B2u2SgPfEurOuhefi8BD4aRoGupy6upgO2fxnIQN4V44cwLqA7dZmx9-28ohL87e9411OVfdiHJAKXS5dzTqnQdYPxdI4bScqUwgrrIjQvzck1mKj0Oo-nMGpKziJuol_hDbRy8BwF_t276YyOZCyHQ6yMPxByYlf0uGHscOwGdRfC5k6THUlZrm0cDkB6ZnZNZo6hfCLQ5M4EqNUEN1yWfzh7NmG0a1XhHm1_emEpK20r7oJR1Eg-wbSyQSx6eTblBVU8yx0wtx1g3-P7zu-7nTzf_9KmfJfZHW0p72NfzGngaPVx2W1Lay9bZsdUXwfUhYEPtrM3eI48peTAYvw9Uu-ZozKx7YOlUXH37_u1OfaKx_uPl1OSUf82YJwIKVir4fsoqH0cK6pwBKnEGWugr1F1-gc--ymOfpo-Wu9me5XJPsiuJSiN93mDOC_XAe5MmKRkBUUYPjWcJlCoWxKY3030ste3oywJdH4MN0BrNa--kCpg1iGkgVD0NvqJ8YokVN2Zljdn8vxMec07BojS6TxpO6GKzGAPq6xehnW-M3Uju5LlK9SKiByUHNXLqt1F6WqYBqnVDGfXb3FeL7diOAcALklkB0B7HKfGDDmtoGlq8TuSaHHAXShAucdV4TM7-rIH51wko4ZGr-cRxF91iv6NBZ-hx18u_FgcxTzXkf5pGlKX1xSD7josZ9UyW5JcKZdBo2C8Y6O0lwdZwZRMl_2Kkyk34K_-Mhu2cQKYwFTPtPlEwqwSBIYDODc_RXOpEyWOm6gulsxntOMJ3HBtIluGRbrclR1yNvF5UBt031ff8T-CXNwEEiWUiHzYtn5Oo60U70O5CRBGXkwcTwEBKukN1-X2ODa86knySksyS01Brw85kdduXBLlLLQsCU6_v6Tw3L9sNlgw6ZU4eukke-OXIxsZWU2I09Y9y7wH1SKO3WkaDOCM8PzLX_4KBFIgb1HjsTHJfOAMN3bHuM6NHrXoRxUs8d-Ceq_LgiWt-aadDGpWItgHO88Fw_TuefANSwtn3dz-c1CeB1Kt-mLcg60YWikK-RuO_1TdvXiFYdeBfJ4bOTB43wNISlQ9IwPgKFsNn7BtRdHLPTKfLl_hVajDZH_aYeFFcGWXT2aN230jjezStqx8JqBQ9KdyznrCi5XBUZEk9APgq8pF8-iB8pzVNE7VOcXBMUyqnwqUIjktcOX8Aa2GtnZ4-Yo7aMElmvjrEEjUF70z0lGuLQuA5PdbMe6BGO3yTVcVV_dLyuPnZxBLKZeuYxt92a_U0AYpxjtTDxGwrqLgbnaaZD0C3kYTQ6agxVScH2Y8fvSZiM58UnGQEuTUPtj0BtOaM4-KPPCpmg5FQdqlcGxNjWI1K1xlgh_YDmZvvgudZ4ymaIj2g1MERP8M2RHOUe1n7dybIwSk32mS8XAZTyYemTR6miuPhASKb3dZ94nlxKZNSek9HQtUbVwGlFQmcBHArhH6tJf-tBetHbKe-xYpaFeFmtB4--mM5lwUREdj94ow66p8-sRIWE5AHgj8qJDjrE-g_R7-aMEUbT_Lj6Mp_bQztGmJx-iPwqnDkHGkbJ4_EwybAy-OyQTIJlHSJyQzeg3_INBXpl272QRkOKpfBfDsnqOi9qiSrI2QydnDmuaz5db0uLDvHn_VzfNACkCYZDjbXPPrfANn0cmHRxeq0kVgIdUabLJ751P42AZ7x1EsherJ8M_0pLBBKfnuGZlh9caJ_v6atmPIRz3kMS6ilVMog5OpLrqBgXqUwZGcRogSm5EN4lZzZ2r0pZyRabF0Uwn_Tdwg39FgrnX4epftXrWsEiiskxSSxNhGKiurcizTVUgTI1Ysm-1FkDl7QeQa0k9Jybj9kJkc9RLVPZTfUJbiD8lt_7Ya_TeD8XOF6k-iZCVj-8CZLGCfymLVAgAYZNu&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR3_HKd_G-FDiUugKTwHEpEbtj_dUuuPDodL0QbNFfVM0513Es-rdh4sA91QY8U7acjRHF--28Ro3VvvH0N0wSmcbrTpg)

**mindi** creates a bootable ISO/USB image using files from the system it runs on. **mindi** will try hard to reproduce the environment of its host system including loaded modules to ensure that the system can be booted properly from the created rescue media. **mindi** is used by *****monodarchive** (8)*** to produce the required USB/ISO images but can also be used stand-alone.

For stand-alone usage, **mindi** is called without any parameters or switches. It will then interactively ask the user for all information required to create a set of boot/root media.

The probably more frequent way of calling **mindi** is non-interactively from *****[mondoarchive](https://linux.die.net/man/8/mondoarchive)** (8)*** using the **--custom** switch. All required information is then provided via command line parameters. The sequence of these parameters is listed below.

## Options

**-v** *|* **--version** *|* **-V** *|* **-version**
: Prints *the* version *of* mindi.

**--findkernel**
: Finds *the* image *of* the *running* kernel *in* the *file* system.

**--makemountlist** *file*
: Creates a mount list and writes it to file *file* .

**--usb** *device*
: Create *a* bootable *USB* device

**--max-compressed-size** *max*
: Maximum size for disk image in KB.

**--custom** *parameters*
: Provide all required parameters to **mindi** for non-interactive calling. This usually means a call from *****[mondoarchive](https://linux.die.net/man/8/mondoarchive)** (8)*** . The following parameters are used:  
  01) directory to use for temporary files  
  02) directory to put disk images in  
  03) path to kernel image  
  04) tape device  
  05) tape size [MB]  
  06) total number of files in file list  
  07) use LZO [yes|no]  
  08) CD recovery media [yes|no]  
  09) devices to include  
  10) conservative LiLo settings [yes|no]  
  11) number of last file list  
  12) estimated total number of slices  
  13) devices to exclude  
  14) compare mode [yes|no]  
  15) use lilo [yes|no]  
  16) use star (rather than tar) [yes|no]  
  17) internal tape block size [bytes]  
  18) number of differential backup  
  19) make non-bootable [yes|no]  
  20) use gzip [yes|no]  
  (Blank parameters must be specified as "" on the command line.)

## Diagnostics

**mindi** writes some output to the console and extensive information to log file */var/log/mindi.log* . When seeking technical support for **mindi** , please attach this file to your email.

## Files

*/var/log/mindi.log*
: Log file of mindi run. Contains important information to analyze mindi problem reports.

*/etc/mindi/deplist.txt*
: List of files to be included on boot/root disks.

*/var/cache/mindi/N.tar.gz*
: Number N of multiple tar balls together containing root file system for rescue media.

*/var/cache/mindi/all.tar.gz*
: Single tar ball of root file system for rescue media.

*/var/cache/mindi/initrd.img*
: initrd image for bootable ISO image.

*/var/cache/mindi/mindi-boot.F.img*
: **mindi** boot media of size F [KB].

*/var/cache/mindi/mindi-root.F.img*
: **mindi** root media of size F [KB].

*/var/cache/mindi/mindi-data.N.img*
: **mindi** data media number N for boot/root media.

*/var/cache/mindi/mindi.iso*
: **mindi** bootable ISO image.

## See Also

***[mondoarchive](https://linux.die.net/man/8/mondoarchive)** (8)* , ***[mondorestore](https://linux.die.net/man/8/mondorestore)** (8)* .

See mailing list at [http://www.mondorescue.org](http://www.mondorescue.org/) for technical support.

## Authors

Bruno Cornec (lead-development) *bruno_at_mondorescue.org*  
Andree Leidenfrost (co-developer) *aleidenf_at_bigpond.net.au*

## Original Authors

Hugo Rabson (original author) *hugo.rabson_at_mondorescue.org*  
Jesse Keating (packaging) *hosting_at_j2solutions.net*  
Stan Benoit (testing) *troff_at_nakedsoul.org*  
Mikael Hultgren (docs) *mikael_hultgren_at_gmx.net*