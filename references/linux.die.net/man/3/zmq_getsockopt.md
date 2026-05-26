---
title: "zmq_getsockopt(3): 0MQ socket options - Linux man page"
source: "https://linux.die.net/man/3/zmq_getsockopt"
---

# zmq_getsockopt(3) - Linux man page

## Name

zmq_getsockopt - get 0MQ socket options

## Synopsis

**int zmq_getsockopt (void** **socket* **, int** *option_name* **, void** **option_value* **, size_t** **option_len* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKaVBuWmVydHBRREZkNHhSQWdkdEQwY0V3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES9xEK6BFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0M1lac2o5elZGbEdSWTFYbmF1Znh3ZUV4bTNUSzg4YVJUNFpLb2k2c2dNTm9kai1tckFiMzBWdjVQZ1NJQXQ1N0p1X3JiZWxhRWRWNkVMSFJzclRYaWp6RXozWlBZNUVGSTVDQ3RveE43cHN5NUZwUWxiYTFMVElaQWlQQUlUM3gwS0wtT3VIbkNVdlBXR1JLdUF6WUc4djBrVDVoOUlZZ3p5YS0zNWhaOElwR2dwV2xXVlc4Ymk0UlNTSDhDNTRJV3JVbnE2UDlhQms4dnkzUDBhNVpNNGhzS1VPTUF0SnVzRndkeXN3RjdSMVU1Zk9UMEpIY1QtWWZnRGlDY1pIdFNKWl9sbEtUUTlLQzdGZzZFQXY4S1Rld3JkZVNGY295OXBWNVNfOHFEVlJfYTd6bFJvTl9YLXJCY0ZHQW1tVVBOSHcwYjlBdm1zcG1uVmU0MGE1T25LN0dsYTJtT1pDOFNDWWxBdi1NX2dEZ3pJZDB1SmpPZG93aHpwS2J2aHRBa0xPRUo3V2gzQndjVlZjOENpVUpWRExucWVoUHhLc1k2MUVVbDY4aHZJSkFZUnFCby1XNUd0WGhMbmpOaDNXbzlOdmN5OE5iako2TlotbTFzclQ0ck05OVh2bUlvS2trZ3pJa21CQVpKdmF4RXVtS29fN0xOcVV2V0hDR0JpMWJ1VURBQlJOM19OaV9wVjM3YmJPbmRDVk45NlJaYnZuWDUzbVlkZ3RqeXpaUUwxZ1M0Z2tIMU15bHpMMkVmXzdBZlRsWW1WcGk1Rk1pOHdsZ2pqd1pEYl9kbjEwRGhEejFvNEtlc0p4N2I3TTVGOThnUXZONjZyNmtLM2RfbGsxSllRU3dRcWFwR3N1U1o5M1VyVnk3b2ladVN5NGNjMG9pLUZ6bWFVZ2ZnRGduZjJ3eEJPYWJVcWJybXE2akhwQ2tXNkw5NE50b2tjVl9sSU1Cdy1fYVdzZm9iRW1MX0lWMl8wNXcyd1J1MlBOUU1mZlNKcDdQd3NTT1c5Mjd2UllkZWpacFRCc082czFLVXBDU3pZVW1HMkktaDRqZnVNSU9tczVPWUZuNDdOYXpPU3pzc1dYbEtNMHVJTnd2cUZFc1JVdmpMQ0w2cml5U2lITXNOME5CVl96dTRzZExvX0hVT3FrZWVYZmxsWlZqVnZwdGxvNkpYSnpLQ2NGeUNRM1hKSmZKcy1BSUlBTWhSaEpET3VvazlDWi1oWGE2NWlWeGxnb2Y1QzFYWDFOYWJaaHRZemFrSzVqbXVkS2RzXzV0U01MYkhEajQzMUt3czFfai15ZXJRTjNwTkFkdGZ2NFhqVnhsa0s3aFYtSUMtZDByLXY5bXB1YTg2VU9Od0oyOGVkcGpvQ1JIS1l6Q3g1bEhucS1hRmlpRTNwRW4xbXY1eDBiREthQTRrRmFVU0UyNGRqZkdIdGVLUzYxQTZCbnppZUU3QzVvUVE5Wlo5S1p4aGRSTENqdnljNUFWREZzMDlxN1d5R3EweGVqVk0wRm9wcGJPOWNwWGt5U1NCU0ZrbmxIWHlsMjFObHFTNmIxZzRnd3NfRktEWXYzZGM0NHh4dGM3N2NiRW1BR0RwRmVqcDhUTXJkZzNNM216VG11ZUNjYU02dGRsdVlmanQ3b08yZG5FaE5hUHpzb1VXeEREZzIyYnRuSDV2cEJ2TWttUmVSUWh1VVJPV2Z2aU8tblVFNVdqVm5YU1pKN3ZfZm55MEI5YV9pZU44c0gxVHpDQVdYdkxNQi1KYzZMVkdISWx5R1Y0bDdQNG42ZW1XUW9KaDRaMDlzRVp0b19LRTl4U01VUXpPcnFBTE5NS2g4OVpnLTVSb3pSSFJJYVRUd2R4Mk1JM3dhSlhrSU1KU0NfQW9OX1E2WFNIbjJXV29uVUg4dmNPX0MzS3d1UE04MGlULTc1ZlB6QSZzYWk9QU1mbC1ZU2dtTVJ3clJxWnFWSjlKT3Y3OVJUclZ3Z2FqQ08wc3hLZlZEc0t2Qk56VGJKaWVDcUllV1FCSHhiNEdTbWw4bnIwT3I4c0RfNnU2ZmRhc0M5bzhPZFhGaGplcDZwVHRPbzd0ak9FYjEwb3plV01PYTY4WUtsSVg5ckM0dFZOLVRsLU11Y251MUl2ckN5Y2xNbTlUNkwwR2JuSG5yWDg4VW0ydTFRdlhteUdHRFNOZGN6UzV6dVVQbVNqZ202c2szbkdZWktOcjdVMzVUVmRhbHctRVkxcjBPSjhfWkZCbkN3TzN0VHFVMDJRR1NkZU9JVHNVb3N1WmpTMHJLMEtvckZlcU50UEJJcDNHVVd2Q18tOElnd2FMYWFQRFZWY3NtWktVMERrRnRRNmFtWHZ2QzVrZURmZFV5WktJQVItNUwyZUlVVk9sRlkzMWpiQzBuaFNKNEtSaDVvaTFOUTFFX1g1aGthMXZBOUxrZ1lkNU5xYm9ia0xQS1hlVlhMYnRXSmZKcnI0JnNpZz1DZzBBcktKU3pIYV9neGNvQlVJaEVBRSZjaWQ9Q0FRUzlBRUFCYXVnZloyZW5fa3JwM250ZndhU0REWXI3S2FBaXVNYi1odXdOdDIyTm4tZ1pRSVdWU2c1eUozU1ZMSkR1RXR5LUxULWxubl9PWmwzdDB0VkZ2VWIyc19acXhBQVMzbzB0dzZIbkV5NDlhcE1RQThCelZzR0UybHg5dFB0UXdZTlE5aktRR1ZIT3ZkbUVHb0tHb09LQzlGb3NidjFjQkVOazQ1UXA2VmhGX2lFeWU5bmJ1RmZQbkl2b0Y2RVJsTDJsS0JNLXNYSXBpRHljamozODYtYTRLMXNoNDlrSkRDQ2tzcjdQSFpzLXNjbm5mVERWdEU5TmUtMmhfem5GRHp6QWxDOXM4SFNuMEhiY05xczFEeGcyMk1xRnp1dmNEWV83dHlnUllFaTAwLVQ2N0t1MXJCSHMxSFVTek1nNFNEZ0wtQnZHQUUSABoAIAEoADAEOAAaHgoaQ0ppUG5aZXJ0cFFERmQ0eFJBZ2R0RDBjRXcQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_bZZL3gEati7MN7jkPIPtPvwmAGe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgT-AU_QN8JE6SbhzQvGQgxdNyBvDG0bEoreaUGe0LjAQra58BAtpB4DMe5XASeXUWq80juSG5xxOgklaJiAHJWx0WKA0PIH2iE1Z8KIVvtnREBNsyOB_ZMXVt0yp3S_nE-EOL0y6R-bR-fPI72XGJFleZCZh-0oZQ0bzJOauzhEtyQozLFCp7BQn2fTp8_ZNROs4zpsPp2h0969RRYaHhtsymqSDdLpSDj62lAUknH6qXYbN24KdQZ2phE-AdVxtcvYRnMgyqZE3vgbpFkZudmIeKmHIHF4iW5thCHFDU8SbCUZwZ8hiPmdyHkKQ6JlddOA9n2xUA8fc0JQM37c4POAwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYnuqcl6u2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMInJSdl6u2lAMV3jFECB20PRwT8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE&num=1&cid=CAQS9AEABaugfZ2en_krp3ntfwaSDDYr7KaAiuMb-huwNt22Nn-gZQIWVSg5yJ3SVLJDuEty-LT-lnn_OZl3t0tVFvUb2s_ZqxAAS3o0tw6HnEy49apMQA8BzVsGE2lx9tPtQwYNQ9jKQGVHOvdmEGoKGoOKC9Fosbv1cBENk45Qp6VhF_iEye9nbuFfPnIvoF6ERlL2lKBM-sXIpiDycjj386-a4K1sh49kJDCCksr7PHZs-scnnfTDVtE9Ne-2h_znFDzzAlC9s8HSn0HbcNqs1Dxg22MqFzuvcDY_7tygRYEi00-T67Ku1rBHs1HUSzMg4SDgL-BvGAE&sig=AOD64_0QKDnoGrxUYnShJCJATalWW_AT4w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMImI-dl6u2lAMV3jFECB20PRwTEAEYASAAEgL0IfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV2TIQFwT4c9zs_p0t-_k9hWe3M0_FjndS_VUBjDb90iDIdQRLO8Bmyq_qnXYaXSdnwcsr596OZejkAqKFzUOS4mqB_Frc8omCDbe1RTseycUK2SsPG2YdKQgDygvmWk_tU2atTDUqgibJAfjHBYHCfM46xYImdRdGH5KwG-GYpjMY10_2dzXt-wZowsmANkxZaADDQ56fAoHOYivE5HCVand0Fu7ZHkxKjwBxYWQAcmxoZc2oHJvVXr76xmkCJjA32EDpgQuNlldm8lv1ysT7COxmVKr53Tr58kr64f2TtoIqCzCV7c9WSgSvhCj3AREysJe90RV_rcTZmhznVV_eCp_m6TUJhR2XrYPPR1hVfrnCCWR6awG2RdDNBFkKWYnH8kOyG5ANdBsztTSlYvVC3wYB1Celz4go360E9Rw-riNtcADGlq-UAOa_gOPOtahIbSxAnLLQktauzbiu0OFb-qNcFiMQdYs8NQaNxKThgexL1WRjYz0u6IxGhLT7AUYubvdhdNGzRQq6EXwIXNLWbfOzH6wc3H07QGkLSlYOk1knYvcX0BlCdBRtD0xVrIUY0dGZkkgNPklrtpfLbpQvlsuweXIo8Af7FytB2ersDFHgve3oU-H5l6hKLFCeRyHnqhsSrUpBVotTLHyDp03S8N7GjEw9ZNpFs26XX3wnekLghvezZxO3I8bes9mZAZmRdaW99njF8WhXQTQdpd_a1bsKyNYOaMiSuH18iSU-YGd5KrQiAVIO0Idt-nNCmcd7CbAY6J7HYghvUiLcRohxVXx2V3XrNzdYNtG0zJAbfMy2MZOPw-p4PX0-MlsK2LuFvHEZ58TJRGOxLWWURIiXizafdUAuc4KRj5mhgwvEZ-hMbxI-auTj-rQj02tReO5cdIh5W6-eOhe-EBRsPWMWXkS_72UomRh91gQfDycRDDrPkXeDbLd6Up4JuXTjPvMw5eg6UIdUoANyd_-U4iG81co9zNb9ctDzWBRQT5WfNSCOu6viwihu-_DPGpNUUrEoBmIdNFNabfFG2GIM-9rzZNIkpQBqpxSfiU4Wep1y7LbTsPLy2cXNXc-Dr45NbXRJP9WuZ6nTv9dkfz1WbuAUzpmR6lCPHT4kFSPpL71oBnEgaVTAgjcrNNnhPvF06Dy8nFhjaZRMhNZyAsyWCX2hVpbo5fBKjOCfFhLvJL_LcmHVlVkxFj-krXvfi_ZpazbkKpYTideKPym7rH9V4rG296nb8ygGdZQxYZfPN8AHujyG3syHh85_xMuPqcon8-k1ZYD42_JSHD6LCajEPzgBs0Fel8zCxLyDkoKychqzDxUL11hlTGAyiBFEh8ev4GhiuFZooYpzoE09j1sk0V20775WROA22Mb1mhbRgVm-TNgaqAUQ4X6kBKxaUxiQ_i8DjfBIA-fDw0gRNrBL1SOhkg2PZhnvK_h9zFvuYeZ1uCiV5i7vEIlf4M7yG7PvIInBqNcfk1iXxBSHmuOMX-vUb6u6oY6XhFg_-Ay4qjhnBlMPuWisGBPLysCZDKCfcO03_tZDcqofwHAlTYUJ1RQt2raHjn3ccFHhBelcvbWoYYFyUCsllRQk8oS0Mo3BVv3Asm2Rz6H4oBcunF0pB3GPsgga75JcEctEffJ4aaeqOs1xH0b7G9fYM8Dtfpe1aNTUQeo2jKQeUWbNqNTOQMQqUVl4xxbNxt7zcsYuovaoEqY6SLN59Zu-RkVuX4RBttz-8Mv_gRKuKIR_4o99-K5oCQBf7QKdQm2s_-I0dd9Eopap3Az8ok9HOGVSyQldE9cydua7hwMTbpY3y1m3HlJyFRJrJ2ZpHXJHSm2K_fugvpkSpwkbraXbD57SWiI0LiokRQ_9oOo5s-rzKTzQJd1y93zjG-MU3znsgMxsQZQ7LIFy3K5uJmgqSSqMhMGM3PUq9_vKgMP09mWmKwAgnMi5lwnph5KN6HPQVjC67jhzYJhhc37ECXGmdboWSfaYGSN8MbVCO1RyshwBQHo3hIY1Ywbuo9Yl7W44uKrBdDO1Phf5cJQ8YdLc4O3-AkUCY39UEbQ9E9YxUvXA1InL0OnSPrnbKNfW6lAdvK5pg3zsAITb1Ab7zW3jX6NpeQhk54eZyJrewbxDmfGQplcz2DNtX0R3wLYS06hWqw1BMcXHo4DHxG5-T9ng8yivDTFjoMUnpS2qlUZEPyOVTxyOKD4B-PHUPUbBW72g28Wp_89Coe-pcnrR7f-m5Bgyc70A_8mho_2fFjgcdSBNv11x4dTsbB7mckcMAtZdbAHsQAWhtVDkhGAn133dminSjWW0bcmnjnVYfz2WgxaRerZhZL4gBYVDSZLVyPrdFB_vtk1JOEZEbFVFr772SRi17U1hTyUnfLAdUP2Pfbe5aXKWWLtXFE7fzm5Qtn4ey7hoqPCxOnwhOcn4DpmcIaPy0o5L1TTJgkAeHDNoNrN0jfeB0637Onn-_AzBL5x-rGChgXVP3e1qoYOtR3kf5RyNMOeqPYXwPQMCM2eOuWvEmD7t04EAncPdkGq8RwUoANw&opi=122715837)

The *zmq_getsockopt()* function shall retrieve the value for the option specified by the *option_name* argument for the 0MQ socket pointed to by the *socket* argument, and store it in the buffer pointed to by the *option_value* argument. The *option_len* argument is the size in bytes of the buffer pointed to by *option_value* ; upon successful completion *zmq_getsockopt()* shall modify the *option_len* argument to indicate the actual size of the option value stored in the buffer.

The following options can be retrieved with the *zmq_getsockopt()* function:

**ZMQ_TYPE: Retrieve socket type**

The *ZMQ_TYPE* option shall retrieve the socket type for the specified *socket* . The socket type is specified at socket creation time and cannot be modified afterwards.

**ZMQ_RCVMORE: More message data parts to follow**

The *ZMQ_RCVMORE* option shall return True (1) if the message part last received from the *socket* was a data part with more parts to follow. If there are no data parts to follow, this option shall return False (0).

Refer to **[zmq_send](https://linux.die.net/man/3/zmq_send)** (3) and **[zmq_recv](https://linux.die.net/man/3/zmq_recv)** (3) for a detailed description of multi-part messages.

**ZMQ_SNDHWM: Retrieves high water mark for outbound messages**

The *ZMQ_SNDHWM* option shall return the high water mark for outbound messages on the specified *socket* . The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified *socket* is communicating with.

If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) for details on the exact action taken for each socket type.

**ZMQ_RCVHWM: Retrieve high water mark for inbound messages**

The *ZMQ_RCVHWM* option shall return the high water mark for inbound messages on the specified *socket* . The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified *socket* is communicating with.

If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) for details on the exact action taken for each socket type.

**ZMQ_AFFINITY: Retrieve I/O thread affinity**

The *ZMQ_AFFINITY* option shall retrieve the I/O thread affinity for newly created connections on the specified *socket* .

Affinity determines which threads from the 0MQ I/O thread pool associated with the socket's *context* shall handle newly created connections. A value of zero specifies no affinity, meaning that work shall be distributed fairly among all 0MQ I/O threads in the thread pool. For non-zero values, the lowest bit corresponds to thread 1, second lowest bit to thread 2 and so on. For example, a value of 3 specifies that subsequent connections on *socket* shall be handled exclusively by I/O threads 1 and 2.

See also **[zmq_init](https://linux.die.net/man/3/zmq_init)** (3) for details on allocating the number of I/O threads for a specific *context* .

**ZMQ_IDENTITY: Set socket identity**

The *ZMQ_IDENTITY* option shall retrieve the identity of the specified *socket* . Socket identity is used only by request/reply pattern. Namely, it can be used in tandem with ROUTER socket to route messages to the peer with specific identity.

Identity should be at least one byte and at most 255 bytes long. Identities starting with binary zero are reserved for use by 0MQ infrastructure.

**ZMQ_RATE: Retrieve multicast data rate**

The *ZMQ_RATE* option shall retrieve the maximum send or receive data rate for multicast transports using the specified *socket* .

**ZMQ_RECOVERY_IVL: Get multicast recovery interval**

The *ZMQ_RECOVERY_IVL* option shall retrieve the recovery interval for multicast transports using the specified *socket* . The recovery interval determines the maximum time in milliseconds that a receiver can be absent from a multicast group before unrecoverable data loss will occur.

**ZMQ_SNDBUF: Retrieve kernel transmit buffer size**

The *ZMQ_SNDBUF* option shall retrieve the underlying kernel transmit buffer size for the specified *socket* . A value of zero means that the OS default is in effect. For details refer to your operating system documentation for the *SO_SNDBUF* socket option.

**ZMQ_RCVBUF: Retrieve kernel receive buffer size**

The *ZMQ_RCVBUF* option shall retrieve the underlying kernel receive buffer size for the specified *socket* . A value of zero means that the OS default is in effect. For details refer to your operating system documentation for the *SO_RCVBUF* socket option.

**ZMQ_LINGER: Retrieve linger period for socket shutdown**

The *ZMQ_LINGER* option shall retrieve the linger period for the specified *socket* . The linger period determines how long pending messages which have yet to be sent to a peer shall linger in memory after a socket is closed with **[zmq_close](https://linux.die.net/man/3/zmq_close)** (3), and further affects the termination of the socket's context with **[zmq_term](https://linux.die.net/man/3/zmq_term)** (3). The following outlines the different behaviours:
: • The default value of *-1* specifies an infinite linger period. Pending messages shall not be discarded after a call to *zmq_close()* ; attempting to terminate the socket's context with *zmq_term()* shall block until all pending messages have been sent to a peer.
: • The value of *0* specifies no linger period. Pending messages shall be discarded immediately when the socket is closed with *zmq_close()* .
: • Positive values specify an upper bound for the linger period in milliseconds. Pending messages shall not be discarded after a call to *zmq_close()* ; attempting to terminate the socket's context with *zmq_term()* shall block until either all pending messages have been sent to a peer, or the linger period expires, after which any pending messages shall be discarded.

**ZMQ_RECONNECT_IVL: Retrieve reconnection interval**

The *ZMQ_RECONNECT_IVL* option shall retrieve the initial reconnection interval for the specified *socket* . The reconnection interval is the period 0MQ shall wait between attempts to reconnect disconnected peers when using connection-oriented transports. The value -1 means no reconnection.
: 
  **Note**
  
  The reconnection interval may be randomized by 0MQ to prevent reconnection storms in topologies with a large number of peers per socket.

**ZMQ_RECONNECT_IVL_MAX: Retrieve maximum reconnection interval**

The *ZMQ_RECONNECT_IVL_MAX* option shall retrieve the maximum reconnection interval for the specified *socket* . This is the maximum period 0MQ shall wait between attempts to reconnect. On each reconnect attempt, the previous interval shall be doubled untill ZMQ_RECONNECT_IVL_MAX is reached. This allows for exponential backoff strategy. Default value means no exponential backoff is performed and reconnect interval calculations are only based on ZMQ_RECONNECT_IVL.
: 
  **Note**
  
  Values less than ZMQ_RECONNECT_IVL will be ignored.

**ZMQ_BACKLOG: Retrieve maximum length of the queue of outstanding connections**

The *ZMQ_BACKLOG* option shall retrieve the maximum length of the queue of outstanding peer connections for the specified *socket* ; this only applies to connection-oriented transports. For details refer to your operating system documentation for the *listen* function.

**ZMQ_MAXMSGSIZE: Maximum acceptable inbound message size**

The option shall retrieve limit for the inbound messages. If a peer sends a message larger than ZMQ_MAXMSGSIZE it is disconnected. Value of -1 means *no limit* .

**ZMQ_MULTICAST_HOPS: Maximum network hops for multicast packets**

The option shall retrieve time-to-live used for outbound multicast packets. The default of 1 means that the multicast packets don't leave the local network.

**ZMQ_RCVTIMEO: Maximum time before a socket operation returns with EAGAIN**

Retrieve the timeout for recv operation on the socket. If the value is 0, ***[zmq_recv](https://linux.die.net/man/3/zmq_recv)** (3)* will return immediately, with a EAGAIN error if there is no message to receive. If the value is -1, it will block until a message is available. For all other values, it will wait for a message for that amount of time before returning with an EAGAIN error.

**ZMQ_SNDTIMEO: Maximum time before a socket operation returns with EAGAIN**

Retrieve the timeout for send operation on the socket. If the value is 0, ***[zmq_send](https://linux.die.net/man/3/zmq_send)** (3)* will return immediately, with a EAGAIN error if the message cannot be sent. If the value is -1, it will block until the message is sent. For all other values, it will try to send the message for that amount of time before returning with an EAGAIN error.

**ZMQ_IPV4ONLY: Retrieve IPv4-only socket override status**

Retrieve the underlying native socket type. A value of 1 will use IPv4 sockets, while the value of 0 will use IPv6 sockets. An IPv6 socket lets applications connect to and accept connections from both IPv4 and IPv6 hosts.

**ZMQ_DELAY_ATTACH_ON_CONNECT: Retrieve attach-on-connect value**

Retrieve the state of the attach on connect value. If set to 1, will delay the attachment of a pipe on connect until the underlying connection has completed. This will cause the socket to block if there are no other connections, but will prevent queues from filling on pipes awaiting connection.

**ZMQ_FD: Retrieve file descriptor associated with the socket**

The *ZMQ_FD* option shall retrieve the file descriptor associated with the specified *socket* . The returned file descriptor can be used to integrate the socket into an existing event loop; the 0MQ library shall signal any pending events on the socket in an *edge-triggered* fashion by making the file descriptor become ready for reading.
: 
  **Note**
  
  The ability to read from the returned file descriptor does not necessarily indicate that messages are available to be read from, or can be written to, the underlying socket; applications must retrieve the actual event state with a subsequent retrieval of the *ZMQ_EVENTS* option.
: 
  **Note**
  
  The returned file descriptor is also used internally by the *zmq_send* and *zmq_recv* functions. As the descriptor is edge triggered, applications must update the state of *ZMQ_EVENTS* after each invocation of *zmq_send* or *zmq_recv* .To be more explicit: after calling *zmq_send* the socket may become readable (and vice versa) without triggering a read event on the file descriptor.
: 
  **Caution**
  
  The returned file descriptor is intended for use with a *poll* or similar system call only. Applications must never attempt to read or write data to it directly, neither should they try to close it.

**ZMQ_EVENTS: Retrieve socket event state**

The *ZMQ_EVENTS* option shall retrieve the event state for the specified *socket* . The returned value is a bit mask constructed by OR'ing a combination of the following event flags:

**ZMQ_POLLIN**
: Indicates that at least one message may be received from the specified socket without blocking.

**ZMQ_POLLOUT**
: Indicates that at least one message may be sent to the specified socket without blocking.

The combination of a file descriptor returned by the *ZMQ_FD* option being ready for reading but no actual events returned by a subsequent retrieval of the *ZMQ_EVENTS* option is valid; applications should simply ignore this case and restart their polling operation/event loop.

**ZMQ_LAST_ENDPOINT: Retrieve the last endpoint set**

The *ZMQ_LAST_ENDPOINT* option shall retrieve the last endpoint bound for TCP and IPC transports. The returned value will be a string in the form of a ZMQ DSN. Note that if the TCP host is INADDR_ANY, indicated by a *, then the returned address will be 0.0.0.0 (for IPv4).

**ZMQ_TCP_KEEPALIVE: Override SO_KEEPALIVE socket option**

Override *SO_KEEPALIVE* socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.

**ZMQ_TCP_KEEPALIVE_IDLE: Override TCP_KEEPCNT(or TCP_KEEPALIVE on some OS)**

Override *TCP_KEEPCNT* (or *TCP_KEEPALIVE* on some OS) socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.

**ZMQ_TCP_KEEPALIVE_CNT: Override TCP_KEEPCNT socket option**

Override *TCP_KEEPCNT* socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.

**ZMQ_TCP_KEEPALIVE_INTVL: Override TCP_KEEPINTVL socket option**

Override *TCP_KEEPINTVL* socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.

## Return Value

The *zmq_getsockopt()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**EINVAL**

: The requested option *option_name* is unknown, or the requested *option_len* or *option_value* is invalid, or the size of the buffer pointed to by *option_value* , as specified by *option_len* , is insufficient for storing the option value.

**ETERM**
: The 0MQ *context* associated with the specified *socket* was terminated.

**ENOTSOCK**
: The provided *socket* was invalid.

**EINTR**
: The operation was interrupted by delivery of a signal.

## Example

**Retrieving the high water mark for outgoing messages** .

: 
  ```
  /* Retrieve high water mark into sndhwm */
  int sndhwm;
  size_t sndhwm_size = sizeof (sndhwm);
  rc = zmq_getsockopt (socket, ZMQ_SNDHWM, &sndhwm, &sndhwm_size);
  assert (rc == 0);
  ```

## See Also

**[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3) **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] > and Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] >.

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)

## Referenced By

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_ipc](https://linux.die.net/man/7/zmq_ipc)** (7), **[zmq_msg_recv](https://linux.die.net/man/3/zmq_msg_recv)** (3), **[zmq_recvmsg](https://linux.die.net/man/3/zmq_recvmsg)** (3), **[zmq_tcp](https://linux.die.net/man/7/zmq_tcp)** (7)