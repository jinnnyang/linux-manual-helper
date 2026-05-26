---
title: tune2fs(8) - Linux man page
source: "https://linux.die.net/man/8/tune2fs"
---

# tune2fs(8) - Linux man page

## Name

tune2fs - adjust tunable filesystem parameters on ext2/ext3/ext4 filesystems

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLUDEtZld4dHBRREZja09SQWdkUEQ4NktBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES6hAK2xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0Tk9yWjBmUTBWeU81S244REpkeUpYN25TeWk5dGdTdWVLME4xVlVzOW42NzR4OGUwU21MdGE1VzNCaGs5YjI5RkpZcS1WRzF0VGFJMmNKcERnVHNrekZPZlJ0WG95aV9kZV9KX0JpU05vaGZNVlJqRzEtanhYTFNrcmo4X2lWT0dQNzlkV0JqZmdrLU1Rd0RkYzdSdmtBMVQwSU9TVEdaVTBQZm4yekc1dzQyWTBtTTRfN3JIRnNyUE1ZNE8zWjBhSERBZmtJNkhTTHZpcU9KX2E4Ti03eWh5NHlta3liTHlienZZUUVEMTVsOVcxV1M5b01mQlhsLUlDY3JfS0JqUU5lRjMxWnlGZjZBNEt4Mkg2d0J4WGtYbGxxcWhib0xrcE0zam5EejNHVU5UYWZsTnNUNVZudmdOUVJCNmJ1azY4anhiTGxfYUU3ZXk5dnliYk9mdWU5RG9NVkJqN2E4YXRhb3k3RUJvTkd4cFRrLU1OUE1tNy11bHZDM0g1Nkc1XzA3c1c2bk1KVTdBRjNqcUtLVFNzT29Oa2pTWVVMbGhNTnFUQ0hERjN5YmM5al9KRUlkbnJWZkdRVlZVWHdsNy1RRlF0MFN2NExVVlVDV0pUQ251eGsyMkFZWmp3XzJMS1EwSXZFXzZEYmVvZ0djOFNYN0diMnVyNDYtS3l5aWRzVXY1RXpZYld4bjYyTVREUDR3MmUzdEdVNVg5UzJYYTBSVVhmMUlzbnVjbzBGcjB0bGZyYVFpbzhCNkk2RFRSRFhRMnM4cmRoSjNTUUlyMkNkT0NiUFhWOTFyazVXSFlmNlBTMHFDM3BVRkRHYjJ3aEJhNVRwYldrSTdaMHp2N0hGYUlPVldvM0ZJZlZvcHlMY2ctVzZzc2JWa2tQMUtWd2NHM3JTc2xDVkxMcjVjaUdUUTRzbEpRVXpEcTZ0aWlkVG1SWlNPV0JSMDZVeU1sY0lyT3NKTmxvNjBiYnpKQVRNSHVUM0NwRW80LWwwSE83ME9rbjhsUnNuWDVIOTJ2aVJzYkJrTTgtNEdQcUlDZFhTeUcxT1ZLU0hZczhwZ2prOVB6dEN5TWN6Sm1JSUpKdmFkYW9rUG1TcDNmRWMtbFBMT2RESlQ3LU96UEdRWmphZzBvRUVMb1JYa01yS1I0MGI3dC1PN0NmcHpaVEFaUmFreDR6SnhRVFp2ZENOeDBZYXROeVNEMFRJN1JGel9iTUx2RXZ3dS16TmNUMkppdmZ3dDlxUll2LUc3ZEdFV1lJaXd6SHJ6Z25Cc2ZCWnU4VXlSVDdqS3hNZHo2M0xHV3M1MVUycFpFYk40c1laUlNXS25MLVVPOHl2ZXhtUFNMZjNfYm9zM1N6OUM3RFlJRlZnU2IxTFpzVHV6MEpyX3hLTVU1XzZQX3hBaGF3clUwYXFoakdUV1Iwbk5KYW1pSENzcV9pSXNBY0ViR2FVSFN2THNDczEtcHltdWNQX0xCMExxYkpYUnRJNjNLNnNaWnQ4TldjTC04SFdFdVF3MHNGWWZmbnBZRG1XdENTXzNiUVdLYkY1RjZNNmE3U1BYek1XdER3WXFnWW5rY0ZvQnBFQ2tfRmxrN3kwZkd5c1ZtaXFYb29ObWg0RVJUYVk1OWFWSnNNQ25LcFRxd3NOTnJ0ZWxqNmJqa3g0OVdnWGRoYVpadjlJOWhKNjJBeGh0WE5hS1FmQ1VzUG40bERacDlxelN5SEwxaHVKVVcyR3FfNlJkU2RETTQ4aTZBZGxBYUxrM0JvX0dKTl9ibVZZRGt5T29GVHhlNEx0ZVZaaUl2WEJScFJ2NW1UZGtYcl9raW9Ub09MTldBV1pvdHB0enRILUljWHJWU0F2SC15SjU5Q0JsbkEwUSZzYWk9QU1mbC1ZVElOMEs4Ujhob054R19sV2ZlMUhGc3FwZDRtY1JablZmVTcwbWR6N1o3eU1pSHFvMXlXZmJSREVBdjMzQXBBYWJ0YlZLMlh6VUE3OGhjSEpiYkJKX3EzR0gwUE9DSHU3UlBaNTQ2eWk3aGxQcDYyRDF5LU9xa3RscHNxcWNXZGhOZE4zd3dyQmxxQUhnTWVNNGJqQk1kYkRrdXlGQlEyYmhiU3JsMzBvV1pJc1JQSlpaekNtUGJlZHlVd2hxTzdPamt6em0tWmxpWXZwYng2Y2IxV2Q3a3owTnM0TW1OR24yb3B4N3A0M2l5YW83eXc0bGdyZWtwdmZyMERrY3hLV3ZNNUg2aEhiZV9WZFFBZWExUDJYSlU4MmQ0UzgtN1ZFd1N5M2JzZzVXOE5ndVBoekZEZS1TTE8ta0czR2cwSDExYTV6b3owU2o1NzdzQUU3WlFWTDJEZGcmc2lnPUNnMEFyS0pTekhYd0Z0NDdHUGI4RUFFJmNpZD1DQVFTMFFFQUJhdWdmVDJ0QlVsSDl0aUZVTzdhZWtVdHV4bHJ4eG5pa2VRdnI2bnRYUW9aOURYX2k4bHB5ME1JbzVZVkdUaGpWY3JDWVJpbm9JNkZSMXhPaWdLM1RUT24tajVwSlozTVdwdnd1N3N5THcyMjBhVmRNRUFwdFVPeE1vX2ZqN1hYTXUxaV9ieDVjNlNSSGUxT25WTmpGcGpjY3N0eFNBbjhadkN2VWNFQk9zRUFPTXN5cnlIN0R1TDhpdWR0MVlnYXpsbWRHUFlaTGJOM0dCVHFmV1JIeWR4VEZ0ajV3aDVrNEZFMFp5SlNxWS1qSnMwQUZJTURrZlVBaWFGbWd5bm1keTFUcnpobHBZZHFuRlBIWk9TbElSZ0ISABoAIAEoADAEOAAaHgoaQ0tQMS1mV3h0cFFERmNrT1JBZ2RQRDg2S0EQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COBvSQX8EauPQA8mdkPIPvP7owQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCRrNMlEPDgz6oAwHIA8sEqgTgAU_Q1NWLsEFHu0bxtt2SQilfdRz3W2TSP8ILlXRbbULbgHLLYqAHhHHsSzfP9Ybt40pUHK9TtNftwkqS-MrOLnLV7lX53kn15PVLadgIAMzaNHlUw_u6PWiSj0sw3j3Qy8PconhcYTuBruvgvkPubAHjbrFUs1oJZ4VCJnzQSn97ZHn1pPF5wp_UPkdKdfQu0UgOFLNUFYnOeQtZd5vNXjTH2FxwZfZcdkU5BDLQH0VWJ9GC3k8u2s_KK48B5G6TC8nBv_BqB16DvDZ7VK-lMwDJfMTMQl3txGiPIpCPGVTxwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4q759bG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIs4r69bG2lAMVyQ5ECB08Pzoo8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE&num=1&cid=CAQS0QEABaugfT2tBUlH9tiFUO7aekUtuxlrxxnikeQvr6ntXQoZ9DX_i8lpy0MIo5YVGThjVcrCYRinoI6FR1xOigK3TTOn-j5pJZ3MWpvwu7syLw220aVdMEAptUOxMo_fj7XXMu1i_bx5c6SRHe1OnVNjFpjccstxSAn8ZvCvUcEBOsEAOMsyryH7DuL8iudt1YgazlmdGPYZLbN3GBTqfWRHydxTFtj5wh5k4FE0ZyJSqY-jJs0AFIMDkfUAiaFmgynmdy1TrzhlpYdqnFPHZOSlIRgB&sig=AOD64_36eGmqTGTHpujJG5PYh5o3V8pA9Q&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo_X59bG2lAMVyQ5ECB08PzooEAEYASAAEgLr8_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4lUePJOX9ow2-wv-a6rJdARh0artYOqQR3ObqrCbkeCgORZtv5R_2gbFcw0_56-EhMxL7arnroaI74mIHBs02Gatsnqj351CisAT8fee2z0uBz8PmN1TU7I3ZUzEOyT7qkaqWfKNk7CCCDmjDjOGlGW7NdRvmyRCsZcsV_rs26CofuTfuGim7DpEDq7MZi2Jz633e7R-RL5B8WBBaplKmcSITIKh9iQMTFkpAdSPsWbHvg6413MrOTvrc8bZXGR33Veqrfu0-SFeztcmRFYOmg8DkyB7yrc_61kWEIBei-3u_N59GyAZA0MG246OzK8zVH-myFDM8_Pd0so01tQi-i5L503b1dk47kd73TG4uTqRF1LFrdzroqas-ylvZWTd2ekEi72l-uitQ2q9heKweBJ_6Sw6nBcO2LvI0hkNFKURBC-eNPNZCEgGlAcNbVIUhkwjUm9seSMS4FmTQ_DeI4g6Kv-v98gRqCHtGcBWZY5J-ikNd2Ui9n7P52zKW8EB_xM05sHTqtXTxsfrfHTsZAzOZnoBCpZYMMPFhyRYXvONOmHQw0vfyc7VLopb8ZCUbsPCpGEQMWLcIVCK0cJ4qMjZJFkHcS1Ad0tygtZqB8AlP7CDfbsgAiQ42GnZbkbMP5Iiprjm8FjmV0k_6juEmH6Ifcn5MD9TylnKaEqb-GSVUBPnWGwXpQ7O4mwWVY8QSsUHII8k0lpBOLME3ZKCaXERitRbMglS0DqXTbciZo0-WrSDFW20JovAyf1BXyonDEs9UZLN_5lqbc0O9pp-5i4aJKdTlx5k929wCB0ANZlUF3VvFeMxNXP_ZBg6Ngm1fSwLVyQvgYss7j36gKJBtexFYeljipCHg7Y4JfzaNYnCOqRYyO__6yHoEjZKs5ns_x7FObOhqo-qLhcZYBKMM0UaQrL_iD5UGv8CZfv92nnVIryAB3OGN-gsiru-PdZ_xJbhRL1hOFi2NTm8YQWZ7M_86zq8eBr3aH3zwhfMs3V0F7rSYQn8sGYoNZE8xOCOSqO8L7VBmdSBKG6oD_d13byICwX0hvkOwI3JF4GysoNL98zx3oUfD6juTM3wMq3UGSMVH_BTbEv21z0vlPPmJnNHRpe1gtOXlfC94YizB9Qflx830RgZ0qzIZ11GNxcRg_079BsWvCGBPaqbMk7jQ0suVl6SbJB9ibw_723pqbZCCk0sPTSOJPEqxUkh3zZkCYn2yIPmYuU_C5ni2WOOz6XqUlCWoiDp81FjkE3ma3qzpJKxi7EKOzZTFzsPs8sraSCPTvnTaK94TVpGXpoDPupLQROWb6HLtaOUQ1O8CDgearz-aKQAmCmRduFQPcU59lz0GYurjpHglmhUTDD_hsC2LJjli18YUG7KOhQ9zqiNIL2VmEzvmRvxMF-8Ej9n4gn75tAbITUj0FAgkUEbssSOjICfc5GOk5TmVfx2UInwLdG2CVLt1CV6tnSQAsUelf3aBfWoQN1pu8MqJiFRAq6Di7MRE8Lv7eaVjLQr7V5BJHuisObXNPZTXLKMppFwKI4awi5HiOFqv31itrCGRzgbCPklDerhOcieH1GLH-7ZC-bRZSZqhwSPZLbpYX3GYAqilnB1T63nNwIXfLGPF9yqaRWu9oolQ610YZGyrZt4qSl-3yM6NBI4qdR7mE0tOeqt6-xpzy6gprNO_uiLsU6lAlVKzcQeILDT8HuP2M6YlvmQ9VROX80_56A1IKDuIvXI1HZA90u91LEjglN6f5HvkuLQb0JU7kKOUCQVQK3IfkPbamxF9XUe2-hjjpVBZtS2CGw_nxJ4lDwsQL3Nr7PWSL_E2OKExfqnd0Zor4k0FTyLgclJwyeplkN1ydOafqjAWvZxzeYAVxbZnyJxjdbqJ2ubwXDU6v-9xHK_vi1NUNp-Gkl3mNPjZ_W8TEpTjwKqOzwdMVLEVdWm-HXrgjcKvK2_Zt5ryMDSZ9FImwvMIJQyV6soOt4FXzS2U9kVE29VuU_6GwZBlvJst6NKGBygS8a64up-gHmkrzde8MRityuGLY8Ox1BvJhxQCHgyJW8ll0KZrTrzPF33_ELu3nd-AUkyt7fLy3_OsS4lBxEVlvivJq-XlKnpqqv1FasG3TqZPhlAJcOFppHyrOpNpqzvXxdjALxzFGXO2hd4IV_vMHONQDXtJV6leg7a27YSZZ3jFkOxxOXo75-2-qQtmrhOUZaq0GvYzZ_zcRU1bxeuLeT1I6UYYwa436STaBu1AhGHbHc44FTY209Dlc5KoXfqoYNVH8jaME_tL1PPhst7l-NLtPLVXMXwf-i9zTzM_P0uaoBx6rj3LFI0XObGqbCIG4pFIMUBPDEUSOJy7fN7Emm8rhjXV7uIqg_U923A_zTFqOto7gk6mJHAQuiLg5wunqy9TaEk1lULZLSygucnbDPujOUFdvD6Alg&opi=122715837) **tune2fs** [ **-l** ] [ **-c** *max-mount-counts* ] [ **-e** *errors-behavior* ] [ **-f** ] [ **-i** *interval-between-checks* ] [ **-j** ] [ **-J** *journal-options* ] [ **-m** *reserved-blocks-percentage* ] [ **-o** [^]mount-options *[,...]* ] [ **-r** *reserved-blocks-count* ] [ **-s** *sparse-super-flag* ] [ **-u** *user* ] [ **-g** *group* ] [ **-C** *mount-count* ] [ **-E** *extended-options* ] [ **-L** *volume-name* ] [ **-M** *last-mounted-directory* ] [ **-O** [^] *feature* [,...] ] [ **-T** *time-last-checked* ] [ **-U** *UUID* ] device

## Description

**tune2fs** allows the system administrator to adjust various tunable filesystem parameters on Linux ext2, ext3, or ext4 filesystems. The current values of these options can be displayed by using the **-l** option to ***tune2fs** (8)* program, or by using the ***[dumpe2fs](https://linux.die.net/man/8/dumpe2fs)** (8)* program.

## Options

**-c** *max-mount-counts*
: 
  Adjust the number of mounts after which the filesystem will be checked by ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* . If *max-mount-counts* is 0 or -1, the number of times the filesystem is mounted will be disregarded by ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* and the kernel.
  
  Staggering the mount-counts at which filesystems are forcibly checked will avoid all filesystems being checked at one time when using journaled filesystems.
  
  You should strongly consider the consequences of disabling mount-count-dependent checking entirely. Bad disk drives, cables, memory, and kernel bugs could all corrupt a filesystem without marking the filesystem dirty or in error. If you are using journaling on your filesystem, your filesystem will **never** be marked dirty, so it will not normally be checked. A filesystem error detected by the kernel will still force an fsck on the next reboot, but it may already be too late to prevent data loss at that point.
  
  See also the **-i** option for time-dependent checking.

**-C** *mount-count*
: Set the number of times the filesystem has been mounted. If set to a greater value than the max-mount-counts parameter set by the **-c** option, ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* will check the filesystem at the next reboot.

**-e** *error-behavior*
: Change the behavior of the kernel code when errors are detected. In all cases, a filesystem error will cause ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* to check the filesystem on the next boot. *error-behavior* can be one of the following:

**continue**
: Continue normal execution.

**remount-ro**
: Remount filesystem read-only.

**panic**
: Cause a kernel panic.

**-E** *extended-options*
: Set extended options for the filesystem. Extended options are comma separated, and may take an argument using the equals ('=') sign. The following extended options are supported:

**stride=** *stride-size*
: Configure the filesystem for a RAID array with *stride-size* filesystem blocks. This is the number of blocks read or written to disk before moving to next disk. This mostly affects placement of filesystem metadata like bitmaps at ***mke2fs** (2)* time to avoid placing them on a single disk, which can hurt the performance. It may also be used by block allocator.

**stripe_width=** *stripe-width*
: Configure the filesystem for a RAID array with *stripe-width* filesystem blocks per stripe. This is typically be stride-size * N, where N is the number of data disks in the RAID (e.g. RAID 5 N+1, RAID 6 N+2). This allows the block allocator to prevent read-modify-write of the parity in a RAID stripe if possible when the data is written.

**hash_alg=** *hash-alg*
: Set the default hash algorithm used for filesystems with hashed b-tree directories. Valid algorithms accepted are: *legacy* , *half_md4* , and *tea* .

**mount_opts=** *mount_option_string*
: Set a set of default mount options which will be used when the file system is mounted. Unlike the bitmask-based default mount options which can be specified with the **-o** option, *mount_option_string* is an arbitrary string with a maximum length of 63 bytes, which is stored in the superblock.

The ext4 file system driver will first apply
: the bitmask-based default options, and then parse the *mount_option_string* , before parsing the mount options passed from the ***[mount](https://linux.die.net/man/8/mount)** (8)* program.

This superblock setting is only honored in 2.6.35+ kernels;
: and not at all by the ext2 and ext3 file system drivers.

**test_fs**
: Set a flag in the filesystem superblock indicating that it may be mounted using experimental kernel code, such as the ext4dev filesystem.

**^test_fs**
: Clear the test_fs flag, indicating the filesystem should only be mounted using production-level filesystem code.

**-f**
: 
  Force the tune2fs operation to complete even in the face of errors. This option is useful when removing the **has_journal** filesystem feature from a filesystem which has an external journal (or is corrupted such that it appears to have an external journal), but that external journal is not available.
  
  **WARNING:** Removing an external journal from a filesystem which was not cleanly unmounted without first replaying the external journal can result in severe data loss and filesystem corruption.

**-g** *group*
: Set the group which can use the reserved filesystem blocks. The *group* parameter can be a numerical gid or a group name. If a group name is given, it is converted to a numerical gid before it is stored in the superblock.

**-i " *interval-between-checks* [** d| **m** | **w** ]"
: 
  Adjust the maximal time between two filesystem checks. No suffix or **d** will interpret the number *interval-between-checks* as days, **m** as months, and **w** as weeks. A value of zero will disable the time-dependent checking.
  
  It is strongly recommended that either **-c** (mount-count-dependent) or **-i** (time-dependent) checking be enabled to force periodic full ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* checking of the filesystem. Failure to do so may lead to filesystem corruption (due to bad disks, cables, memory, or kernel bugs) going unnoticed, ultimately resulting in data loss or corruption.

**-j**
: Add an ext3 journal to the filesystem. If the **-J** option is not specified, the default journal parameters will be used to create an appropriately sized journal (given the size of the filesystem) stored within the filesystem. Note that you must be using a kernel which has ext3 support in order to actually make use of the journal.

If this option is used to create a journal on a mounted filesystem, an
: immutable file, **.journal** , will be created in the top-level directory of the filesystem, as it is the only safe way to create the journal inode while the filesystem is mounted. While the ext3 journal is visible, it is not safe to delete it, or modify it while the filesystem is mounted; for this reason the file is marked immutable. While checking unmounted filesystems, ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* will automatically move **.journal** files to the invisible, reserved journal inode. For all filesystems except for the root filesystem, this should happen automatically and naturally during the next reboot cycle. Since the root filesystem is mounted read-only, ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* must be run from a rescue floppy in order to effect this transition.

On some distributions, such as Debian, if an initial ramdisk is used,
: the initrd scripts will automatically convert an ext2 root filesystem to ext3 if the **/etc/fstab** file specifies the ext3 filesystem for the root filesystem in order to avoid requiring the use of a rescue floppy to add an ext3 journal to the root filesystem.

**-J** journal-options
: Override the default ext3 journal parameters. Journal options are comma separated, and may take an argument using the equals ('=') sign. The following journal options are supported:

**size=** *journal-size*
: Create a journal stored in the filesystem of size *journal-size* megabytes. The size of the journal must be at least 1024 filesystem blocks (i.e., 1MB if using 1k blocks, 4MB if using 4k blocks, etc.) and may be no more than 102,400 filesystem blocks. There must be enough free space in the filesystem to create a journal of that size.

**device=** *external-journal*
: Attach the filesystem to the journal block device located on *external-journal* . The external journal must have been already created using the command

**mke2fs -O journal_dev**
: *external-journal*

Note that
: *external-journal* must be formatted with the same block size as filesystems which will be using it. In addition, while there is support for attaching multiple filesystems to a single external journal, the Linux kernel and ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* do not currently support shared external journals yet.

Instead of specifying a device name directly,
: *external-journal* can also be specified by either **LABEL=** *label* or **UUID=** *UUID* to locate the external journal by either the volume label or UUID stored in the ext2 superblock at the start of the journal. Use ***[dumpe2fs](https://linux.die.net/man/8/dumpe2fs)** (8)* to display a journal device's volume label and UUID. See also the **-L** option of ***tune2fs** (8)* .

Only one of the
: **size** or **device** options can be given for a filesystem.

**-l**
: List the contents of the filesystem superblock, including the current values of the parameters that can be set via this program.

**-L** *volume-label*
: Set the volume label of the filesystem. Ext2 filesystem labels can be at most 16 characters long; if *volume-label* is longer than 16 characters, **tune2fs** will truncate it and print a warning. The volume label can be used by ***[mount](https://linux.die.net/man/8/mount)** (8)* , ***[fsck](https://linux.die.net/man/8/fsck)** (8)* , and **/etc/ *fstab*** *(5)* (and possibly others) by specifying **LABEL=** *volume_label* instead of a block special device name like **/dev/hda5** .

**-m** *reserved-blocks-percentage*
: Set the percentage of the filesystem which may only be allocated by privileged processes. Reserving some number of filesystem blocks for use by privileged processes is done to avoid filesystem fragmentation, and to allow system daemons, such as ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)* , to continue to function correctly after non-privileged processes are prevented from writing to the filesystem. Normally, the default percentage of reserved blocks is 5%.

**-M** *last-mounted-directory*
: Set the last-mounted directory for the filesystem.

**-o** [^] *mount-option* [,...]
: Set or clear the indicated default mount options in the filesystem. Default mount options can be overridden by mount options specified either in **/etc/ *fstab*** *(5)* or on the command line arguments to ***[mount](https://linux.die.net/man/8/mount)** (8)* . Older kernels may not support this feature; in particular, kernels which predate 2.4.20 will almost certainly ignore the default mount options field in the superblock.

More than one mount option can be cleared or set by separating
: features with commas. Mount options prefixed with a caret character ('^') will be cleared in the filesystem's superblock; mount options without a prefix character or prefixed with a plus character ('+') will be added to the filesystem.

The following mount options can be set or cleared using
: **tune2fs** :

**debug**
: Enable debugging code for this filesystem.

**bsdgroups**
: Emulate BSD behaviour when creating new files: they will take the group-id of the directory in which they were created. The standard System V behaviour is the default, where newly created files take on the fsgid of the current process, unless the directory has the setgid bit set, in which case it takes the gid from the parent directory, and also gets the setgid bit set if it is a directory itself.

**user_xattr**
: Enable user-specified extended attributes.

**acl**
: Enable Posix Access Control Lists.

**uid16**
: Disables 32-bit UIDs and GIDs. This is for interoperability with older kernels which only store and expect 16-bit values.

**journal_data**
: When the filesystem is mounted with journalling enabled, all data (not just metadata) is committed into the journal prior to being written into the main filesystem.

**journal_data_ordered**
: When the filesystem is mounted with journalling enabled, all data is forced directly out to the main file system prior to its metadata being committed to the journal.

**journal_data_writeback**
: When the filesystem is mounted with journalling enabled, data may be written into the main filesystem after its metadata has been committed to the journal. This may increase throughput, however, it may allow old data to appear in files after a crash and journal recovery.

**nobarrier**
: The file system will be mounted with barrier operations in the journal disabled. (This option is currently only supported by the ext4 file system driver in 2.6.35+ kernels.)

**block_validity**
: The file system will be mounted with the block_validity option enabled, which causes extra checks to be performed after reading or writing from the file system. This prevents corrupted metadata blocks from causing file system damage by overwriting parts of the inode table or block group descriptors. This comes at the cost of increased memory and CPU overhead, so it is enabled only for debugging purposes. (This option is currently only supported by the ext4 file system driver in 2.6.35+ kernels.)

**discard**
: The file system will be mouinted with the discard mount option. This will cause the file system driver to attempt to use the trim/discard feature of some storage devices (such as SSD's and thin-provisioned drives available in some enterprise storage arrays) to inform the storage device that blocks belonging to deleted files can be reused for other purposes. (This option is currently only supported by the ext4 file system driver in 2.6.35+ kernels.)

**nodelalloc**
: The file system will be mounted with the nodelalloc mount option. This will disable the delayed allocation feature. (This option is currently only supported by the ext4 file system driver in 2.6.35+ kernels.)

**-O** [^] *feature* [,...]
: Set or clear the indicated filesystem features (options) in the filesystem. More than one filesystem feature can be cleared or set by separating features with commas. Filesystem features prefixed with a caret character ('^') will be cleared in the filesystem's superblock; filesystem features without a prefix character or prefixed with a plus character ('+') will be added to the filesystem.

The following filesystem features can be set or cleared using
: **tune2fs** :

**dir_index**
: Use hashed b-trees to speed up lookups in large directories.

**filetype**
: Store file type information in directory entries.

**flex_bg**
: Allow bitmaps and inode tables for a block group to be placed anywhere on the storage media. **Tune2fs** will not reorganize the location of the inode tables and allocation bitmaps, as ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* will do when it creates a freshly formated file system with **flex_bg** enabled.

**has_journal**
: Use a journal to ensure filesystem consistency even across unclean shutdowns. Setting the filesystem feature is equivalent to using the **-j** option.

**large_file**
: Filesystem can contain files that are greater than 2GB. (Modern kernels set this feature automatically when a file > 2GB is created.)

**resize_inode**
: Reserve space so the block group descriptor table may grow in the future. **Tune2fs** only supports clearing this filesystem feature.

**sparse_super**
: Limit the number of backup superblocks to save space on large filesystems.

**uninit_bg**
: Allow the kernel to initialize bitmaps and inode tables and keep a high watermark for the unused inodes in a filesystem, to reduce ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* time. This first e2fsck run after enabling this feature will take the full time, but subsequent e2fsck runs will take only a fraction of the original time, depending on how full the file system is.

After setting or clearing
: **sparse_super** , **uninit_bg** , **filetype** , or **resize_inode** filesystem features, ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* must be run on the filesystem to return the filesystem to a consistent state. **Tune2fs** will print a message requesting that the system administrator run ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* if necessary. After setting the **dir_index** feature, **e2fsck -D** can be run to convert existing directories to the hashed B-tree format. Enabling certain filesystem features may prevent the filesystem from being mounted by kernels which do not support those features. In particular, the **uninit_bg** and **flex_bg** features are only supported by the ext4 filesystem.

**-r** *reserved-blocks-count*
: Set the number of reserved filesystem blocks.

**-T** *time-last-checked*
: Set the time the filesystem was last checked using **e2fsck** . The time is interpreted using the current (local) timezone. This can be useful in scripts which use a Logical Volume Manager to make a consistent snapshot of a filesystem, and then check the filesystem during off hours to make sure it hasn't been corrupted due to hardware problems, etc. If the filesystem was clean, then this option can be used to set the last checked time on the original filesystem. The format of *time-last-checked* is the international date format, with an optional time specifier, i.e. YYYYMMDD[HH[MM[SS]]]. The keyword **now** is also accepted, in which case the last checked time will be set to the current time.

**-u** *user*
: Set the user who can use the reserved filesystem blocks. *user* can be a numerical uid or a user name. If a user name is given, it is converted to a numerical uid before it is stored in the superblock.

**-U** *UUID*
: Set the universally unique identifier (UUID) of the filesystem to *UUID* . The format of the UUID is a series of hex digits separated by hyphens, like this: "c1b9d5a2-f162-11cf-9ece-0020afc76f16". The *UUID* parameter may also be one of the following:

*clear*
: clear the filesystem UUID

*random*
: generate a new randomly-generated UUID

*time*

generate a new time-based UUID

The UUID may be used by
: ***[mount](https://linux.die.net/man/8/mount)** (8)* , ***[fsck](https://linux.die.net/man/8/fsck)** (8)* , and **/etc/ *fstab*** *(5)* (and possibly others) by specifying **UUID=** *uuid* instead of a block special device name like **/dev/hda1** .

See
: ***uuidgen** (8)* for more information. If the system does not have a good random number generator such as */dev/random* or */dev/urandom* , **tune2fs** will automatically use a time-based UUID instead of a randomly-generated UUID.

## Bugs

We haven't found any bugs yet. That doesn't mean there aren't any...

## Author

**tune2fs** was written by Remy Card <[Remy.Card@linux.org](mailto:Remy.Card@linux.org)>. It is currently being maintained by Theodore Ts'o <[tytso@alum.mit.edu](mailto:tytso@alum.mit.edu)>. **tune2fs** uses the ext2fs library written by Theodore Ts'o <[tytso@mit.edu](mailto:tytso@mit.edu)>. This manual page was written by Christian Kuhtz <[chk@data-hh.Hanse.DE](mailto:chk@data-hh.hanse.de)>. Time-dependent checking was added by Uwe Ohse <[uwe@tirka.gun.de](mailto:uwe@tirka.gun.de)>.

## Availability

**tune2fs** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[debugfs](https://linux.die.net/man/8/debugfs)** (8)* , ***[dumpe2fs](https://linux.die.net/man/8/dumpe2fs)** (8)* , ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* , ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)*

## Referenced By

**[debuge4fs](https://linux.die.net/man/8/debuge4fs)** (8), **[e2label](https://linux.die.net/man/8/e2label)** (8), **[e4fsck](https://linux.die.net/man/8/e4fsck)** (8), **[e4undo](https://linux.die.net/man/8/e4undo)** (8), **[fsadm](https://linux.die.net/man/8/fsadm)** (8), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[mke4fs](https://linux.die.net/man/8/mke4fs)** (8), **[tune4fs](https://linux.die.net/man/8/tune4fs)** (8)