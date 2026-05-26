---
title: "leex(3): Lexical analyzer generator for Erlang - Linux man page"
source: "https://linux.die.net/man/3/leex"
---

# leex(3) - Linux man page

## Name

leex - Lexical analyzer generator for Erlang

## Description

A regular expression based lexical analyzer generator for Erlang, similar to lex or flex.

> Note:

The Leex module should be considered experimental as it will be subject to changes in future releases.

## Data Types

```
ErrorInfo = {ErrorLine,module(),error_descriptor()}
ErrorLine = integer()
Token = tuple()
```

## Exports

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLSHdvUGJNdFpRREZjMEh2QUVkYk1ZbVNBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4RAK0hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2dVh2R013VGdUYmZhN2NlQVZVTWFuT0twcl81V1NzSU5zdjAzTVlsQjNkZllQcHBvRGVNSFNhQ0lGWmtIdFFYLTZLOGlHaS1jSHRFd3dtQlVkeEszNDBGN0lobHZfelN3NER4dlpMbnlZeHJMQVZQbGRGUnlSS09LTVk1TDRDeU5QbDlmdTJZTkZtcGotLVFCZHFyWXNzd2JMSVhpUkh6ZlNVSWNjU2duVTFEOXFHQnoybVhRSFRrSzBiM0FIWHBpYUZOMzFhOHVzUmEyNnhwZ29aZnV0Q1FFRlFiNGE2QVFjSm44Wmh2Q3UwQ2VGMGQwWFhtU1E1ZGhwRGw1UWhUV3lIWmlrcVpOdnlxRkU2V2tJeUdnUktiMWFWYkgtbjJXXzZXYmJidXlFSjBYakFmZmt0Q09lN004V3F3cjRuSlYyUW00YWgyWXIyQmtHSnlzVHd1ell4TGJqZmRIQ2tMZmd5RHNNVkdpSTRwSDBHODRFd2oxY1c1NUc1YUV3NXRuYi1vNUhEakNjZS04Vy1kb2lwa3JIaVhlRF9tSnBVaV9YWmpxZ2RqUEhiV3p4R0ZFVDBLcmFYeGw1OFVLSkNvS3ZlRk42YmVJRThxVUluRkU4bnpwZ2hSdmVFcEpNOG9KRVNDSVJIazl4QnZ5REJkdU1ESk15LXVaeU5SU3pXQlVuNEVwTGdVSHJ0ZlllVm5KU25tNzJ3eXp4cDZVWG1zNk0xQ3Y3YUh5MXQ3VVpwaTVPZzVvcHN6X1phN050alhxMkU5SEFqczluT0VfSHBaZHQ0MV82YTNxV0ZrMlE4ODRJTHRVamVKQWZmWWY0RmlmZ1FmcGtVR0loak5aX0xOOHNJSHJzNWoyclcxcnY5R004bXJjVGVmQjNFalBJV2xrR3pnZHlYOEFNVURRa2FLdXlYWHpsb0t0Uzh1aXF6YUZPZ0thbHBxQXZHc2NFdVkyNWlZb1dXVF9uX0J6dDdIclIxSlExVzJZVGZIN0VnZHYtVWI2ZXlxelF4QldlSXVIb0Q3Rzc2RDgzOWZJaFpmaHA0TWNaWnY1NHYtZVhEaVcwdEY4SmtkY25DSU5YU3JNdkk2NkY2bnNlcExvdWRiQWMzdkNvSTQzUy0yVWcxaURuTXU2NE1TYzBpaWpsZmJFZTdLWHVPOXdzUGhQYkpveEU2ckRvWVgwOVdyQ2xjVTRPd0RKeWJDdFV5SVJUU0RXRS1jZ2NmeDFjUkN2OVBLcEtSa05wUE1CdE9pNXNhSkxkYjdEUldNZk5HNHJiQi04YU9Oa1FDX2RlUTV0Y0lJdldJclVkMXZpd2Rncmo0NENza3otSEVUc05ldDh4WXFkMGRVNlpRdjE2aV8yVjl3UVVZWXBiaTBPNDlSYzc1RURxd0tvU1hpc2RHWWFSdTJjb2pfajZBam9UZXpXVmVac2g3VzJJV2Mxd3hjVWpKLXZqdDBmSGNzaWExeHpKX2ZWb0QwT0pSYjVQMVdaV251XzNxZVZjN1Ata0FkNkZNbVhCY1ZWRU1Md1kwekJoTldaNFhTZE13RjN1aHNXXzVmeWs0cEVjTnA3TDVNbDRIUHltTmZmRFBSLU1aWGltTnhHQ0U5QVF5dnBvb0lpZlVPbEpfSHhzeFZpNmlYX0NjVWRvY2lzLURfTkRzdVBueWkxVjAzZ0tjNlZtTGtZdmRaQ1BLYnhTU180S3VobVpuNS03VGtfelM2NUREYTJyem41bzJ1SzVNNTVoMHB5M1dhWkVnZFEtX3RMMENham41R1Y5YmtKQV8yUGh6RGNWZGxhQVkzeHlCbnBtQkNDQ0lmbTlRajFoWUlUSjFiT2w4a0p4S2g4eERBVWVzV0JGbHB3eiZzYWk9QU1mbC1ZUlpmcUJSV1lNWUt6T1NCLTVseGxSbWZETUdxdlhkVlJGWnFWaVRPZUswQWI4bXdzUGNyM2d5Z2pRdzE0Q1QtVWpkTGJGaEVhT3R3bmcxdncyRGtGbzlVMlNsYXYxVno5MjZfRlE5ZG1VOGFNRGlhRWFWY00wd2lCbkROS1N5VTdxUmEtbFhITXpSZ1d3RjAtZGpzdEczR0JTVk9TSGl4dUF3TjRJbElnc3N2MTRYaVdudmtxZGJqTExPQlNZdnhnTk5vMFhYRkVNT0N6RFJxVEFNeHFwY2RtLUVqQnRnd1o2WVBJWDZPWU1tdkpQZjZ5RUFZNGszcE9KbWdNU0hpWVRTMG5PR0U4VmRudnpNbUNubTM3bHpOM3Y1cEdodnVwblpyU3lJR2d5T2hPa0UtQzVxa3c2WDNUNEtDWlpxbE5idlVwd1F6ejFGbEE1UEk0NEd4V3M1JnNpZz1DZzBBcktKU3pEQ3pHZE9ZaGxaT0VBRSZjaWQ9Q0FRUzBBRUFCYXVnZmViUFJZclltakVUM3Zpb0NkNE5uY0xtMFY5Q1R6b1dSWm9EY201N2VLbGVkVW83SDJWZnpYT3h3aUo4NW5QWUM4VlZWVnRGb0FCWUVNTTg0YzdBU2VVa0VwMHlyQU1hbWZBTXR0UGJISE56N2MzQ1RTWVRpN1dCcmlaYmhGX3NxSjJSOTh0M1dwSG1rS0sxcE5WYkttcWt5T1JlZThpZ3ZaM0VNQnd1NktxY2ZhenI1Z1dkcGlHQXF2WEp6OW5DU1l6ZEo2X2J0dk5fQlp3cEEyOUQ5ajBuckpleHhkenRtbE4tLTNJMDg4XzZSRkY2bmZYLUxkUkFzYzd2a2xvR3ExQ01GY2kyVHE5aVBOdUlHQUUSABoAIAEoADAEOAAaHgoaQ0tId29QYk10WlFERmMwSHZBRWRiTVltU0EQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CnZR4WRUEauHfK82P8L0P7IybwQSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_Q5RT_60K7UHZiYSkTjKkxCbbhtfPgJKztntIMvYK6KrfEFyjHxb6abMaKEYnzlb18BqXsy_U2nEknV1wvO2ccWntyQ28dakFjlBLlPzifv-OEfom7P9xNNWEtPb2pK_dc9i467Bjs8kgu2HV1yERFnuq3mJKoDZPniaSt8j2e9Tgh6crOHim1drlVYRBSMMD8HAzLLEECDPSyUWUNWhim82P8T7TfoAKgFRXlAAfa3F6SZowNWOcp-9pwzyePWFnKmhaoQbsShszX63jvw8IlEotvDZYCi6gS8S0hC0sJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6dCg9sy1lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI1fWg9sy1lAMVzQe8AR1sxiZI8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE&num=1&cid=CAQS0AEABaugfebPRYrYmjET3vioCd4NncLm0V9CTzoWRZoDcm57eKledUo7H2VfzXOxwiJ85nPYC8VVVVtFoABYEMM84c7ASeUkEp0yrAMamfAMttPbHHNz7c3CTSYTi7WBriZbhF_sqJ2R98t3WpHmkKK1pNVbKmqkyORee8igvZ3EMBwu6Kqcfazr5gWdpiGAqvXJz9nCSYzdJ6_btvN_BZwpA29D9j0nrJexxdztmlN--3I088_6RFF6nfX-LdRAsc7vkloGq1CMFci2Tq9iPNuIGAE&sig=AOD64_0jpboxjqJ5p8jSvl6IIB02XWZUYQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIofCg9sy1lAMVzQe8AR1sxiZIEAEYASAAEgLb5PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXpApDc2_cf8DKZTHplhXWPdLyeQ74oKKUfD6RaM_-DgsR6pdkxbS_ELNTfTQzmha-I0WV9G5cwFPKfK6F9vcoG3RrvDFUyb9PT25F6DLJ680KjkhKbs_1jDaM2Xb-WXkB8aQ5nMIvqe42NZqpNsejw1mbU3QoJp3uq4yuadfac-RO0OOCpveqwyGjAH5T1P2tH6uZRrXPbg3XZ233N3a_CGbMhLXgsFFilgP2S7i2Tha_y2RKO5Pudsp2_vhrMLmT-EZTaMeJnvmkjYoWKgvCj9Z7v5JcRTKhJv26zRrU37l8vLojaEbJXb3e7VBCZ8imXH5TDVTd5mlH8O8R2_6AIC-7RYd20AwIPvyCjWQPwBZPi-fF-JZyah24xNMItdpAxHcQ3FPRbyPBQFMwwrGsEXO5kSrQxTElpyNIvf7YjiavqxTgfHBMt698CSW-vYv5CHgkeFCrZC7pJDWm6UCH1faUL1hZ4Ua4J1fqVRKd7qPvoFOEvyzTpqkZT6EKkp5GhK4bAnaICxjl4TbADYF8ih_Nq2Ak5Fma2n6hQ1ku6Ebg2q0KJGnX-va0ZUQnHmVPWXM6dsCLQWtkiOTJKmS9oYQFasJuPITchGFubvV1mG4gX-B4FoyUjjJcwU9RW8b4374HUOswC3pDSD5MIBSPS6zXpD8Bk9ILUKpHocNO7lmG3gY89lEBWjj4KQjfdSR26DAw9FECaEVBvq96RBSu2CCikEML8fnR8nWcYynys-kI9zZ-HPXchmVXvvRCfxhy4eIdheG4LpUzpPWPEDo1zRIZHCKRkx0b3847MEqFo9KICzoUIb2xffN8vHA_qXwe6yCK04Hk01_7ypLROGQFN8cEqBW6znrg1o5TEr1ZzWV2-qGtBCQGFisIfgWiQqtkIVdz6921_Q1-lc6OhdRCv2pDRj2pvHXvwUo8o4qUz7csrJXrF1PsO2xKRycJaCulrR_VqPIhyW869M3fQr5VzrKbGmlorAZHYV--zJK_qzBHlSV05ccJAbtvvLomkMObxBNU4mcSo0lYTpHnFbfMM66_hBOYHEnPZcbb_45eNeYOVGslw7emcSJFZ3VXojQ_-8dwN2gkBh_wR-y9iJWCR_-uDwl0I3a6Slaki4SCR9Xx-unP7dKoJRYMubkSrdieAAgfi-qZ8rLSEp_tAZmWW5-IYbEzVoUl4QFPDOR4DTZ7-DXfm8HxX6a_lDkKJvB4JM-GXmyhIGkviqZMAh6Uc3pp_ld9A3_46Jsg0lSdxvD5MPjI0EOWSlb2kaSkX_H_ukzGv-9sLuZNKBlzw2MHv1BCB6hkfKOEnCOG0rqa-_UKSYmjcSLD10TlqWdPKnORVXEU7Fm2bSauuX0W2zn6-17Ft398Y-2fxzvKC1SKGbgkBX1yaWcGiPRcpv7Qm-P3uDykJj2x9VfqJyVqeEmNDKVbKDGnmOQ8AwtU-cjQkLuz4W3WMXH5oV9BNaFAinrSR96lTxFYzAt3sgRb4xHjZaIx6KrWeoVXc4JW1x-ESUl2yQXl7DLPJC0dhQ3JizITZHme5OuCqqehikSl-vT_thXOrVoe0DUUroWAQUHFjOtIDlHu97olg7WIVm1lRIg-frn6XcB1Dhneew_ZhJcBMDhHUE1O8y5FB-Pxg_s4hPSqBCFi_lwLrKOTaSGt3aYqH3lMdDoVI1n6Lrr49o7bcs2GzYVlPb8RvKtBIpwii1YQVU9fTlypQOBruFKsKW-RLasx6IbRJvx2-t-64eC3mpRcSYToSiHfJWQq47ERhojaypkPNchXFfI5TWbAAjS5S5Wfs5llD5AMok8c2ZzL20PmowDM74e4CHq7vIpf5G4DFr3iSQTe0GqpFHhUvNoKWZqcgqgSIQYCm2NFV_p5iolgjgCCpTtRBU-IxiIceCSYWTZv0qUm6uy3zy16xBq3rnRPl4ovvVD-EmPEcIDjIRjZ3l-sPvGNpFBQQBXbg2UfamX4JueWVEz5xs8M_cV56-YUd2csUwKbJSChbOYXSyxi1jpZMSZGoeXHYsUaJXJv_qTBoioybo8z7THmlhfueEpQUi7OF3G94wftjt5UW6bTv1PL9xbAE5XXw8TsllBf1S4doEX1hkVtIHG_3xbRHJisscowLM_VIyWXtejP_AHdjJd4bU8iiwkMf2yILgc4RLxiNMdFWYYc3oKAtSMu0kD90LNfcboe9xOLgkdKkO3vD4ssZLdJ3FZ-Bo_C3MCBZzBR_Aw5UX1xlhVQuKi0bbeQiuqIP5vvKuZvKpxiZekSt8LJSMl4RpZIM6fC7s2eZuf2MxjQKV3kJEDKRMNCLCc6rlfVSfHJiM-cF8ResLzlehE0pFZnLfAZ6VtaXLY3MxZtpx-fv2rO-yBOHB_fY_6dxVDqQLEsb7ppSTlo8c_KgoXmgazzLp7Kdg_mIFAIB&opi=122715837)

file(FileName) -> ok | error  
file(FileName, Options) -> ok | error

> Types:
> : 
>   FileName = filename()  
>   Options = Option | [Option]  
>   Option = - see below -  
>   FileReturn = {ok, Scannerfile} | {ok, Scannerfile, Warnings} | error | {error, Warnings, Errors}  
>   Scannerfile = filename()  
>   Warnings = Errors = [{filename(), [ErrorInfo]}]

> Generates a lexical analyzer from the definition in the input file. The input file has the extension *.xrl* . This is added to the filename if it is not given. The resulting module is the Xrl filename without the *.xrl* extension.
> 
> The current options are:
> 
> > *dfa_graph* :
> > : Generates a *.dot* file which contains a description of the DFA in a format which can be viewed with Graphviz, *www.graphviz.com* .
> > 
> > *{includefile,Includefile}* :
> > : Uses a specific or customised prologue file instead of default *lib/parsetools/include/leexinc.hrl* which is otherwise included.
> > 
> > *{report_errors, bool()}* :
> > : Causes errors to be printed as they occur. Default is *true* .
> > 
> > *{report_warnings, bool()}* :
> > : Causes warnings to be printed as they occur. Default is *true* .
> > 
> > *warnings_as_errors* :
> > : Causes warnings to be treated as errors.
> > 
> > *{report, bool()}* :
> > : This is a short form for both *report_errors* and *report_warnings* .
> > 
> > *{return_errors, bool()}* :
> > : If this flag is set, *{error, Errors, Warnings}* is returned when there are errors. Default is *false* .
> > 
> > *{return_warnings, bool()}* :
> > : If this flag is set, an extra field containing *Warnings* is added to the tuple returned upon success. Default is *false* .
> > 
> > *{return, bool()}* :
> > : This is a short form for both *return_errors* and *return_warnings* .
> > 
> > *{scannerfile, Scannerfile}* :
> > : *Scannerfile* is the name of the file that will contain the Erlang scanner code that is generated. The default ( *""* ) is to add the extension *.erl* to *FileName* stripped of the *.xrl* extension.
> > 
> > *{verbose, bool()}* :
> > : Outputs information from parsing the input file and generating the internal tables.
> 
> Any of the Boolean options can be set to *true* by stating the name of the option. For example, *verbose* is equivalent to *{verbose, true}* .
> 
> Leex will add the extension *.hrl* to the *Includefile* name and the extension *.erl* to the *Scannerfile* name, unless the extension is already there.

format_error(ErrorInfo) -> Chars

> Types:
> : 
>   Chars = [char() | Chars]

> Returns a string which describes the error *ErrorInfo* returned when there is an error in a regular expression.

## Generated Scanner Exports

The following functions are exported by the generated scanner.

## Exports

string(String) -> StringRet  
string(String, StartLine) -> StringRet

> Types:
> : 
>   String = string()  
>   StringRet = {ok,Tokens,EndLine} | ErrorInfo  
>   Tokens = [Token]  
>   EndLine = StartLine = integer()

> Scans *String* and returns all the tokens in it, or an error.
> 
> > Note:
> 
> It is an error if not all of the characters in *String* are consumed.

token(Cont, Chars) -> {more,Cont1} | {done,TokenRet,RestChars}  
token(Cont, Chars, StartLine) -> {more,Cont1} | {done,TokenRet,RestChars}

> Types:
> : 
>   Cont = [] | Cont1  
>   Cont1 = tuple()  
>   Chars = RestChars = string() | eof  
>   TokenRet = {ok, Token, EndLine} | {eof, EndLine} | ErrorInfo  
>   StartLine = EndLine = integer()

> This is a re-entrant call to try and scan one token from *Chars* . If there are enough characters in *Chars* to either scan a token or detect an error then this will be returned with *{done,...}* . Otherwise *{cont,Cont}* will be returned where *Cont* is used in the next call to *token()* with more characters to try an scan the token. This is continued until a token has been scanned. *Cont* is initially *[]* .
> 
> It is not designed to be called directly by an application but used through the i/o system where it can typically be called in an application by:
> 
> ```
> io:request(InFile, {get_until,Prompt,Module,token,[Line]})
>   -> TokenRet
> ```

tokens(Cont, Chars) -> {more,Cont1} | {done,TokensRet,RestChars}  
tokens(Cont, Chars, StartLine) -> {more,Cont1} | {done,TokensRet,RestChars}

> Types:
> : 
>   Cont = [] | Cont1  
>   Cont1 = tuple()  
>   Chars = RestChars = string() | eof  
>   TokensRet = {ok, Tokens, EndLine} | {eof, EndLine} | ErrorInfo  
>   Tokens = [Token]  
>   StartLine = EndLine = integer()

> This is a re-entrant call to try and scan tokens from *Chars* . If there are enough characters in *Chars* to either scan tokens or detect an error then this will be returned with *{done,...}* . Otherwise *{cont,Cont}* will be returned where *Cont* is used in the next call to *tokens()* with more characters to try an scan the tokens. This is continued until all tokens have been scanned. *Cont* is initially *[]* .
> 
> This functions differs from *token* in that it will continue to scan tokens upto and including an *{end_token,Token}* has been scanned (see next section). It will then return all the tokens. This is typically used for scanning grammars like Erlang where there is an explicit end token, *'.'* . If no end token is found then the whole file will be scanned and returned. If an error occurs then all tokens upto and including the next end token will be skipped.
> 
> It is not designed to be called directly by an application but used through the i/o system where it can typically be called in an application by:
> 
> ```
> io:request(InFile, {get_until,Prompt,Module,tokens,[Line]})
>   -> TokensRet
> ```

## Input File Format

Erlang style comments starting with a *%* are allowed in scanner files. A definition file has the following format:

```
<Header>
Definitions.
<Macro Definitions>
Rules.
<Token Rules>
Erlang code.
<Erlang code>
```

The "Definitions.", "Rules." and "Erlang code." headings are mandatory and must occur at the beginning of a source line. The <Header>, <Macro Definitions> and <Erlang code> sections may be empty but there must be at least one rule.

Macro definitions have the following format:

```
NAME = VALUE
```

and there must be spaces around *=* . Macros can be used in the regular expressions of rules by writing *{NAME}* .

> Note:

When macros are expanded in expressions the macro calls are replaced by the macro value without any form of quoting or enclosing in parentheses.

Rules have the following format:

```
<Regexp> : <Erlang code>.
```

The <Regexp> must occur at the start of a line and not include any blanks; use *\t* and *\s* to include TAB and SPACE characters in the regular expression. If <Regexp> matches then the corresponding <Erlang code> is evaluated to generate a token. With the Erlang code the following predefined variables are available:

> *TokenChars* :
> : A list of the characters in the matched token.
> 
> *TokenLen* :
> : The number of characters in the matched token.
> 
> *TokenLine* :
> : The line number where the token occurred.

The code must return:

> *{token,Token}* :
> : Return *Token* to the caller.
> 
> *{end_token,Token}* :
> : Return *Token* and is last token in a tokens call.
> 
> *skip_token* :
> : Skip this token completely.
> 
> *{error,ErrString}* :
> : An error in the token, *ErrString* is a string describing the error.

It is also possible to push back characters into the input characters with the following returns:

> *
> : *{token,Token,PushBackList}*
> 
> *
> : *{end_token,Token,PushBackList}*
> 
> *
> : *{skip_token,PushBackList}*

These have the same meanings as the normal returns but the characters in *PushBackList* will be prepended to the input characters and scanned for the next token. Note that pushing back a newline will mean the line numbering will no longer be correct.

> Note:

Pushing back characters gives you unexpected possibilities to cause the scanner to loop!

The following example would match a simple Erlang integer or float and return a token which could be sent to the Erlang parser:

```
D = [0-9]
{D}+ :
  {token,{integer,TokenLine,list_to_integer(TokenChars)}}.
{D}+\.{D}+((E|e)(\+|\-)?{D}+)? :
  {token,{float,TokenLine,list_to_float(TokenChars)}}.
```

The Erlang code in the "Erlang code." section is written into the output file directly after the module declaration and predefined exports declaration so it is possible to add extra exports, define imports and other attributes which are then visible in the whole file.

## Regular Expressions

The regular expressions allowed here is a subset of the set found in *egrep* and in the AWK programming language, as defined in the book, The AWK Programming Language, by A. V. Aho, B. W. Kernighan, P. J. Weinberger. They are composed of the following characters:

> *c* :
> : Matches the non-metacharacter c.
> 
> *\c* :
> : Matches the escape sequence or literal character c.
> 
> *.* :
> : Matches any character.
> 
> *^* :
> : Matches the beginning of a string.
> 
> *$* :
> : Matches the end of a string.
> 
> *[abc...]* :
> : Character class, which matches any of the characters *abc...* . Character ranges are specified by a pair of characters separated by a *-* .
> 
> *[^abc...]* :
> : Negated character class, which matches any character except *abc...* .
> 
> *r1 | r2* :
> : Alternation. It matches either *r1* or *r2* .
> 
> *r1r2* :
> : Concatenation. It matches *r1* and then *r2* .
> 
> *r+* :
> : Matches one or more *rs* .
> 
> *r** :
> : Matches zero or more *rs* .
> 
> *r?* :
> : Matches zero or one *rs* .
> 
> *(r)* :
> : Grouping. It matches *r* .

The escape sequences allowed are the same as for Erlang strings:

> *\b* :
> : Backspace.
> 
> *\f* :
> : Form feed.
> 
> *\n* :
> : Newline (line feed).
> 
> *\r* :
> : Carriage return.
> 
> *\t* :
> : Tab.
> 
> *\e* :
> : Escape.
> 
> *\v* :
> : Vertical tab.
> 
> *\s* :
> : Space.
> 
> *\d* :
> : Delete.
> 
> *\ddd* :
> : The octal value *ddd* .
> 
> *\xhh* :
> : The hexadecimal value *hh* .
> 
> *\x{h...}* :
> : The hexadecimal value *h...* .
> 
> *\c* :
> : Any other character literally, for example *\\* for backslash, *\"* for *"* .

The following examples define Erlang data types:

```
Atoms [a-z][0-9a-zA-Z_]*
Variables [A-Z_][0-9a-zA-Z_]*
Floats (\+|-)?[0-9]+\.[0-9]+((E|e)(\+|-)?[0-9]+)?
```

> Note:

Anchoring a regular expression with *^* and *$* is not implemented in the current version of Leex and just generates a parse error.