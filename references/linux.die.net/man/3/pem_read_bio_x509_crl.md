---
title: "pem_read_bio_x509_crl(3): PEM routines - Linux man page"
source: "https://linux.die.net/man/3/pem_read_bio_x509_crl"
---

# pem_read_bio_x509_crl(3) - Linux man page

## Name

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPZXBtNHlFczVRREZZQlF1QVFkVjdNVUt3GAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARK3EQqoEWh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3V3cGtPSVRDNW54bDNybUJiaHZ0bVFERUVZM0FDTFZ3c2RVYllvcXpKRjBGMDRvWHlRMUFMX1VLZ0kxdnROeVFpT3ptN0hLMjFSMnJMUnREejVjREh3Q3hIcTZzMVQ1aUxrRnVSSGlDb2FhbW5yUW9vNlhqSzVjS0xjdjBfMzBjbW5YTXllTHdMdHhDTm03QjJ1UDRmVk45dDlaR3VEd1lGZlhFY3NsYXVPMGFGdW5HMnBiSXd4YjlMS2NGQUlfNWhWTHowUGlBNHVOSmx4Wk5NRlRDeDhnb05FX3psY0g2REZwZUQ0VjV2Q2l1TkQwV2Q1eTRkVzh2RW5RVnpVcU4zSkp6WEg3Z1MtbnlPaWIwUkhqVnM2cTV1UEVSUjhUZTAyLXhJTnpBNVlfcVNKTGNCYUdTVVcyT2tRb2ZyRHBtcTA0SjdsYWNyNENYZ3hwVkFlUDd6WDBjeDVuM0lSeGxZS2tzb3pWS3d4bTZFS016bS03cjVBZEpkUFNmSXdPaHBWWnQxdUlJU0VyZ2lPa2VhZmlUVnlyemdwYTBqa2NQMEsxVWMxSk1uLVFWUVg3dVR5QXBHZ2hJa3JLS2JTS0ktSlZNbHN1VlhOejN4MktmZEs3WjRuWDBNUzN1NUZlTWRSUTNkZWc3RXh2X20tNUtfeG94elR0WS1fMWhSNnU0Z1lxdE0tTlhkYUhUWXptNEcwQWNNWnlpcG9Xd0tfMFUxX0pTRlF3OHVQemEzZHMyazd3aGVvZ3B6MVNybVFWT3UyWmZYMFk2NTZwa2FkbWJ0NjJKVkE2OVhCbEV1QjYwSDh1akZYMHdQRmRXNjhnSkt3Q1dGR3AtVEFyaGstSHBCNHFJa3pUaHg2alJsLUc2eXd2eENjNlJSQzl1eFY1bGVaWlFhN0NDLWlRRDRfTXJob0pETm1Odk8zelhsNG9kZVktY3k4amRWQ0RXbEhweXJFdjF5U2NoN0ZMekZYUF9Xa3pkRUc3dy01OE9DZkVobTQ5dk1OR0o0VGZHVDZ0d1ZtQWI5UDBGLTVLR0JJNlJXLXRpWTMzQ0pEaHFkRnk3N005VVA5ZGVBb29IMHFSOW0wczZEZTdrZ1UwUDk1dDdBdjEtelFvSU5NTGRyWXNrZ2s2dDNWdm93OHlGM1hkbXNKOHgzYkI3eXd4SzliZFlHYnE4V0UydW5FMkVYRlNxWnhiQ2hycHBKTlRaaTdLd1pmU09yLWtTT1NKMFg1blM4cnE0d0d4S3hnSU9nQUpYNERXQThXSVdVTkdqYlpLZFlpV3M0R0Z0Qkk2TE1YOW9kNzlUOWdGNkpPaG1PQjZwZHFNX1dsWGhZYVRYWURWcTkwUGVFUHZ3eUVYTDB5NkpjSFhJVFZVUHh3cnhDSFVlcFpvMGhFbTZvbTE2VW4tWjd2NE1Tdm8tdkI3ZGgyRUpNcE5iYUlnREFOZ1JpTU44MHRhQ3hNZ0RMLVBrVFN4eWRDRHhQSW54d0RxZmY3T3kzemhxVTJINEpoWHNCSm13VXBnOWNBSXdRek9KbWdpOWthZndQZ1hKUmp4dkdkYmZYZDhYVlBWM0RWMTE1V05ndEt4V2VjM05nYTRsRUtGU01yM0piQlV5UUs1SFpqTnBVMHduRjdaR1Y1ZHFaaFZ4TjVqb2VGTHk0c0Q4THNYVDFXSHViWlhsWlhEODhRbWtmWUUya3kyLVoyLUJDSzRJcmJvQVp5VWlRYm5UY3F1NGhBVEtqUmVvZ1VFX09uOTNSVnF1MEhOWkYyLVZsMkJDc0F5VUpiSjBrWmU1dG9DMW9XTFJkdm0xWFpmMUgxeHVuRzJVNmV6T28wcE1lR2lyaDgzNnZ6aXg1a1UzeUFYTkdlejJxcDUtX1BNWFJXLTdFZmpfaHpJTUtNazBiZ0NiTTUmc2FpPUFNZmwtWVIxN0JiUy1sdUdITUJPaEdJVm9GZ1VBUzc2WldLV244ei1oR3o0b3NlRjI3Tmd4SHA3b0JRcWYxOW80QUw1VXRFYlVPcXVoUERrbHNlUkxFM2FoZFg2Mk54WnNQWmFKWVBPeW9NUi1lZ0Juc3JXaWMyTjJEZmZfcWdOa042R2RZV3dlZXhHdFVLTmRjQUZDUFZYejZOMmQtaXhFeGNMcEZUTXlTWk4wY21UZzZnYkpyblFwckJfUnppRFJ1NmpFOWtydkVOY2pFR2pzVXQ3T0lWNWxmMXd3dW5OVGFZSGVHNWdYVWtSYkk1QkN5akJLM3phWU1UdXZpRGlDVzgtYkxoSEVEaEo0b0g4RVc1YkZwcEFDVU9BcG5ScDgzMk5IQkU4bWp0LXV1RVhFb2haX0xnd0J0NWdIUE1jQU1xSnU5cnVJR3BRQTY5ZEl1dmdJUzZKZnM0dk5hdFZpNE5ZOFB5a0dibHVIRkVXNXdNUnI0cyZzaWc9Q2cwQXJLSlN6THJveWxDbUlLUW1FQUUmY2lkPUNBUVM1QUVBQmF1Z2ZTRzRPcTJTVWtibnZzU2EwaVRCb0dHT1JlNmJMM2RQVms5d3NjSFNVbUlPb1ZUUm1UMDZnUFJWN1hsZTA0NHNYTmN2Yk1IN1lMNE1BODJ1YXlNbnRQU3hqeVFqc0psR2d4a3dMekU4Y2tDekZlRk0tdFhnR3FiSDJYUnNJMHBmZ19NNkI1UXlwV0o1RHpHTTZqdXl4ZzVvMGJqRlRhOG5WbkxjbTJYb0dwc2tQb2U5eHRYbmpaZklSVjlwQ2YyWlBoY3R4UXZma3FDallhaU1GcUFDbENOQnNKWUM1LUlteXpPVW5XeXNTTTNhU2hYNWJObDRNbkJuOFp0RkpoZ1ZBTy1BNkdXcjJwQS1rV0pXMTdWLWpkRV9Nc3BmaWxnVHk1czR4X2d6bVZ3WUFREgAaACABKAAwBDgAGh4KGkNPZXBtNHlFczVRREZZQlF1QVFkVjdNVUt3EAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[OpenClaw一键部署，开箱即用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[查看详情](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Ci0MhjLwCauezHoCh4dUP1-bS2AKe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE8QFP0ALOe3xE37CnRyy8ykV0s6_pZcogQyiWOo_LeSxw2wuqBpEbUXlyZuLMopTSSQMUOhlKJfTjQ-8RbBeMP3vDNGcAIGp7NLxUSZSwWGDVK7mly5YHR7KDPlr5iXG7NOZVHwGKq97Hwld31m-lrPbBA17PoAi7iKa9-M3WtBrSrBXU1KHn6zbOqEuHVIZsqAoDIxMMSPeUobsaUJ5FyEwtVLBt62yCSSKmuRN6tZFDz9AhFV18gshFb7bZOC4imEBeFpAVSTNH9kPHxX29UjDRXVF7V6OFOKbP7vAXMJ1Di5h0WiTp8E3fYzizhBgU7FpkwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4sqXjISzlAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0K6bjISzlAMVgFC4BB1XsxQr8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE&num=1&cid=CAQS5AEABaugfSG4Oq2SUkbnvsSa0iTBoGGORe6bL3dPVk9wscHSUmIOoVTRmT06gPRV7Xle044sXNcvbMH7YL4MA82uayMntPSxjyQjsJlGgxkwLzE8ckCzFeFM-tXgGqbH2XRsI0pfg_M6B5QypWJ5DzGM6juyxg5o0bjFTa8nVnLcm2XoGpskPoe9xtXnjZfIRV9pCf2ZPhctxQvfkqCjYaiMFqAClCNBsJYC5-ImyzOUnWysSM3aShX5bNl4MnBn8ZtFJhgVAO-A6GWr2pA-kWJW17V-jdE_MspfilgTy5s4x_gzmVwYAQ&sig=AOD64_1p-xfldzEtcqBpOpda673zkSiJ5A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56mbjISzlAMVgFC4BB1XsxQrEAEYASAAEgKo1_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXNYc5jF-om9YTTIUN_dFU3YeORnUxZXEEKGLwQJt0ubI4jtjLw-jJtV8nWGP5Yd7NaAHsLQJNUN7GPZkR44OvG2BkMfraaU-yKGMDoEy3V1t53mqbbdqBicGi5MG8IZBB_oRlMHuJHc7asiTspZUVW7MXvr1OLIlYi7ooX32ZFdDj1PT2DiHD5M0G4GOBi1nP4Vu_8UZpq-B8hE4WOcEnF5Bkcdjvv7-VcnR1y6cgXqwYF1boTNquBd0AaftxCnfitwiO5VIMXugPSwGyce_n6ffifD-i31VbwxsTT1P3TiTvxcej8OnJ9Ee0Q4y-Q5qCjYQXYD-V_Ya__sUnTaLERqwf_RFstgnUl1OGz_FzRZhbdQh5AC0q8fLwXtYS08AgcB-DGc_q0mhzNr4NIgwmlAQ4TRaeXlEnlWAuJAVXx0eRC0h93UEcj7gbSHu1anoqzQ5fvxeG5fmjuLHbAIk3G3r0cIwv2z_PkLY80LMWGMaB2iKDukP5_d0SAJXeIkoaRmxb_BiA1MGmeHnsH0N1Mug2Q5UuBbgGTZENGARcTPy6jYNOT9kDDEwJn3fc13JCLCSslim0g1NxYDo7kN4mMrSH_wIJXi9qcyF6U4Cvgw7pg8jOSFRGVvFSjCGb-r9407CdF7GVtSjO-FYtol8HO65FQn43CHph8DMQkWxBZFRME4oEBtdapGutSKsrRwcia1H8zwjvNjPx_MlK8SbFi3n5J2x66Cq13FBrXwyhMCoaB11emEhmfNhEu19k0Mxw1jjjEheJJkHOHml_CGA4Ici02BW9kl0W-oKdvctNxueM0bEJVGzB9pYcHVsTHYXMjEnCIe53Y3_sdYBK6imdQGHhyna5TQPjoi8XIkDy3j9MpWG3nhV57kNnbNS__NJ-l1N0xLyAiOyl9NHY26lK4d8MeTILhwb_SvywfmzYCNG_zbyCHf-cwXf9l8iwKzhWkL1k7LgtfcxIO-WyQ9WXkMx8A3VlxyuRZ_Ucwb3blLqciM-LEzTwp1UL-qeJeiG0MtFmmw7EPb4vyxi-_qscdj1pl7FGcJdJ5PTG9xSoGkyc4qk80i_hvgWmlJItSVQShiNAUeD7H9BUYge3teyoEkC9VIK67Yv-OV4NDIhPanuGPq0X_Zjt6TA6f5C_eHIDeSm420127b4HQ1Oq2hv7_LTiLuSZCkPzYTHOzzAXYgIWkV7u49JFiCo7cF2ABrrsdG25hRqUeXx4xwj-8vw5LCRfbMZAzMEcpjgwJjz5W-mMiWvVpFy5vDmgyjAlIbkzhdzJptLPU3F2JbvJyKdPxLmwsY-VWJJQTCM8WwKSFH6qGosul43d3tvDiQ2hokjvcJmnwhq_MKvkBaOmNBN8HA3f4KFUaD3VA8yOuZwDrsAjrDWmEurw0MjSNEVp215Z40tSu5xcuGW9-kB3GPhnQv1hmg-L9ZrGsUqzrD6PCy77lZ7arY62vJkgDs9vwoqfymV_cULV9C30v6Kw-uXO86ECYFtDoXEGdpvl7rzFr-19a3BWBpPjS_3ebyffZplElj9yX9NVTG5Y-0ywCrV0cYPgKFjgjEfbVDvvqFqgaULun90DtGKybfOHqaCrA-_xtKR5QAEYKjUfxfQoRvZq-1iI1obSsMIeKF2XSqqw_5BdMf927VAD5TmVCd8tTOKumliE93UVpHq3HwTB6zcvAfEhAg5AtEnxkNMHLjGesjH_bbQkEzyCaYTkstnUuSXUe7FW0o6d65mUeorlKsVx60rlgWCCG1hMEUV54qh2-y0mdZmzVIPsTSoymhzL9IIY0hA_wT1nZoh7WtNkPjntG9wmmJvyn-3UTZVCeUh0IlVq2hbwbHUdePAzgsLCzaOjdiiIy03VHml1C1xiXJXLdXq1TSHXeXsOxYAQa-Pj0YzSooGX44uPIu4y5Gau842R7P_bAlku84Av2o-kDFZregEBEM11fkFVWL_qeN7QWbwpGO7620ObsfGLWxMmbzd4rUd8KlDewt3gLs6ikn5Ew6dsiQYRvoznqacTlgzPRpSbNLSLxWYOTlijFlS9Jzj9GVCii6O7yGlvXJ4KUJYF5bv1ZoJv_aNtQIiJRWyEM7y6L4_K_kTMaY0w5P_HkWTuxAGBFhn13xtk2G_VJpIygkmL6COAIrCQT0QX15bZiW3DwTqH6vExwzWNitWnQidlOUhtfqguQDDsee51-S9jgImFNVpKXTfLJ8Y8jrZNRF9DcvggNbeAulJM9ELLKcXpGJBc5P7tQN5c_0LQcJ4E1lT4WYwVmYAIkZd7S9BE5fid1d4y7IEkGCIxW7JdWAWopoQ1TqfF5gjLZimPcn82hah2wgLxiUX74m_q2vU7cpiSDQszBvYlYjsI9_jZz1xmrXDR2MDuGvuwtPvmEsdgEFiGz5Azg4Lu1LWY40rR9hzY6-D0dGwZwgvE_t_y509ZTwEo7WzX0ON7FSJPpSL5iv3Jy_KMn0H9W5TFsX33NTte3-7HwUPzfIMpL2vyiuTAnfTGFLgaZuFKBd0adOupKaz3OXKek1apcRfUlP1gw2jJTxLnSoTOxRLl8jYhTcunEKP-pQNAWk-duWUorcZleJ545Nxeo34Y7NKMLlOpKYDoXX8-pXpwbCVp8LQ_-fAwHjWjkNZOtRWyCfK3cH9OnjD8gwuCbrWxS-8QTBaBRfqkYT1cNmLo-foAgKw-QcdQjq4j9Qc3NXWbmuHHdcoK7sau5GyxLDpnssNk3qL4u6SUToCyWsyty2lHoaLJc0m5iLV1WftbLbfw3mvnwtIF7PqwPR8OKaiiT0xsbQcPfb9NpdJ31y7vVIA&opi=122715837)

PEM, PEM_read_bio_PrivateKey, PEM_read_PrivateKey, PEM_write_bio_PrivateKey, PEM_write_PrivateKey, PEM_write_bio_PKCS8PrivateKey, PEM_write_PKCS8PrivateKey, PEM_write_bio_PKCS8PrivateKey_nid, PEM_write_PKCS8PrivateKey_nid, PEM_read_bio_PUBKEY, PEM_read_PUBKEY, PEM_write_bio_PUBKEY, PEM_write_PUBKEY, PEM_read_bio_RSAPrivateKey, PEM_read_RSAPrivateKey, PEM_write_bio_RSAPrivateKey, PEM_write_RSAPrivateKey, PEM_read_bio_RSAPublicKey, PEM_read_RSAPublicKey, PEM_write_bio_RSAPublicKey, PEM_write_RSAPublicKey, PEM_read_bio_RSA_PUBKEY, PEM_read_RSA_PUBKEY, PEM_write_bio_RSA_PUBKEY, PEM_write_RSA_PUBKEY, PEM_read_bio_DSAPrivateKey, PEM_read_DSAPrivateKey, PEM_write_bio_DSAPrivateKey, PEM_write_DSAPrivateKey, PEM_read_bio_DSA_PUBKEY, PEM_read_DSA_PUBKEY, PEM_write_bio_DSA_PUBKEY, PEM_write_DSA_PUBKEY, PEM_read_bio_DSAparams, PEM_read_DSAparams, PEM_write_bio_DSAparams, PEM_write_DSAparams, PEM_read_bio_DHparams, PEM_read_DHparams, PEM_write_bio_DHparams, PEM_write_DHparams, PEM_read_bio_X509, PEM_read_X509, PEM_write_bio_X509, PEM_write_X509, PEM_read_bio_X509_AUX, PEM_read_X509_AUX, PEM_write_bio_X509_AUX, PEM_write_X509_AUX, PEM_read_bio_X509_REQ, PEM_read_X509_REQ, PEM_write_bio_X509_REQ, PEM_write_X509_REQ, PEM_write_bio_X509_REQ_NEW, PEM_write_X509_REQ_NEW, PEM_read_bio_X509_CRL, PEM_read_X509_CRL, PEM_write_bio_X509_CRL, PEM_write_X509_CRL, PEM_read_bio_PKCS7, PEM_read_PKCS7, PEM_write_bio_PKCS7, PEM_write_PKCS7, PEM_read_bio_NETSCAPE_CERT_SEQUENCE, PEM_read_NETSCAPE_CERT_SEQUENCE, PEM_write_bio_NETSCAPE_CERT_SEQUENCE, PEM_write_NETSCAPE_CERT_SEQUENCE - PEM routines

## Synopsis

```
#include <openssl/pem.h>

EVP_PKEY *PEM_read_bio_PrivateKey(BIO *bp, EVP_PKEY **x,
                                       pem_password_cb *cb, void *u);

EVP_PKEY *PEM_read_PrivateKey(FILE *fp, EVP_PKEY **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_PrivateKey(BIO *bp, EVP_PKEY *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_PrivateKey(FILE *fp, EVP_PKEY *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_PKCS8PrivateKey(BIO *bp, EVP_PKEY *x, const EVP_CIPHER *enc,
                                       char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_PKCS8PrivateKey(FILE *fp, EVP_PKEY *x, const EVP_CIPHER *enc,
                                       char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_PKCS8PrivateKey_nid(BIO *bp, EVP_PKEY *x, int nid,
                                       char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_PKCS8PrivateKey_nid(FILE *fp, EVP_PKEY *x, int nid,
                                       char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

EVP_PKEY *PEM_read_bio_PUBKEY(BIO *bp, EVP_PKEY **x,
                                       pem_password_cb *cb, void *u);

EVP_PKEY *PEM_read_PUBKEY(FILE *fp, EVP_PKEY **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_PUBKEY(BIO *bp, EVP_PKEY *x);
int PEM_write_PUBKEY(FILE *fp, EVP_PKEY *x);

RSA *PEM_read_bio_RSAPrivateKey(BIO *bp, RSA **x,
                                       pem_password_cb *cb, void *u);

RSA *PEM_read_RSAPrivateKey(FILE *fp, RSA **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_RSAPrivateKey(BIO *bp, RSA *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_RSAPrivateKey(FILE *fp, RSA *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

RSA *PEM_read_bio_RSAPublicKey(BIO *bp, RSA **x,
                                       pem_password_cb *cb, void *u);

RSA *PEM_read_RSAPublicKey(FILE *fp, RSA **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_RSAPublicKey(BIO *bp, RSA *x);

int PEM_write_RSAPublicKey(FILE *fp, RSA *x);

RSA *PEM_read_bio_RSA_PUBKEY(BIO *bp, RSA **x,
                                       pem_password_cb *cb, void *u);

RSA *PEM_read_RSA_PUBKEY(FILE *fp, RSA **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_RSA_PUBKEY(BIO *bp, RSA *x);

int PEM_write_RSA_PUBKEY(FILE *fp, RSA *x);

DSA *PEM_read_bio_DSAPrivateKey(BIO *bp, DSA **x,
                                       pem_password_cb *cb, void *u);

DSA *PEM_read_DSAPrivateKey(FILE *fp, DSA **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_DSAPrivateKey(BIO *bp, DSA *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

int PEM_write_DSAPrivateKey(FILE *fp, DSA *x, const EVP_CIPHER *enc,
                                       unsigned char *kstr, int klen,
                                       pem_password_cb *cb, void *u);

DSA *PEM_read_bio_DSA_PUBKEY(BIO *bp, DSA **x,
                                       pem_password_cb *cb, void *u);

DSA *PEM_read_DSA_PUBKEY(FILE *fp, DSA **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_DSA_PUBKEY(BIO *bp, DSA *x);

int PEM_write_DSA_PUBKEY(FILE *fp, DSA *x);

DSA *PEM_read_bio_DSAparams(BIO *bp, DSA **x, pem_password_cb *cb, void *u);

DSA *PEM_read_DSAparams(FILE *fp, DSA **x, pem_password_cb *cb, void *u);

int PEM_write_bio_DSAparams(BIO *bp, DSA *x);

int PEM_write_DSAparams(FILE *fp, DSA *x);

DH *PEM_read_bio_DHparams(BIO *bp, DH **x, pem_password_cb *cb, void *u);

DH *PEM_read_DHparams(FILE *fp, DH **x, pem_password_cb *cb, void *u);

int PEM_write_bio_DHparams(BIO *bp, DH *x);

int PEM_write_DHparams(FILE *fp, DH *x);

X509 *PEM_read_bio_X509(BIO *bp, X509 **x, pem_password_cb *cb, void *u);

X509 *PEM_read_X509(FILE *fp, X509 **x, pem_password_cb *cb, void *u);

int PEM_write_bio_X509(BIO *bp, X509 *x);

int PEM_write_X509(FILE *fp, X509 *x);

X509 *PEM_read_bio_X509_AUX(BIO *bp, X509 **x, pem_password_cb *cb, void *u);

X509 *PEM_read_X509_AUX(FILE *fp, X509 **x, pem_password_cb *cb, void *u);

int PEM_write_bio_X509_AUX(BIO *bp, X509 *x);

int PEM_write_X509_AUX(FILE *fp, X509 *x);

X509_REQ *PEM_read_bio_X509_REQ(BIO *bp, X509_REQ **x,
                                       pem_password_cb *cb, void *u);

X509_REQ *PEM_read_X509_REQ(FILE *fp, X509_REQ **x,
                                       pem_password_cb *cb, void *u);

int PEM_write_bio_X509_REQ(BIO *bp, X509_REQ *x);

int PEM_write_X509_REQ(FILE *fp, X509_REQ *x);

int PEM_write_bio_X509_REQ_NEW(BIO *bp, X509_REQ *x);

int PEM_write_X509_REQ_NEW(FILE *fp, X509_REQ *x);

X509_CRL *PEM_read_bio_X509_CRL(BIO *bp, X509_CRL **x,
                                       pem_password_cb *cb, void *u);
X509_CRL *PEM_read_X509_CRL(FILE *fp, X509_CRL **x,
                                       pem_password_cb *cb, void *u);
int PEM_write_bio_X509_CRL(BIO *bp, X509_CRL *x);
int PEM_write_X509_CRL(FILE *fp, X509_CRL *x);

PKCS7 *PEM_read_bio_PKCS7(BIO *bp, PKCS7 **x, pem_password_cb *cb, void *u);

PKCS7 *PEM_read_PKCS7(FILE *fp, PKCS7 **x, pem_password_cb *cb, void *u);

int PEM_write_bio_PKCS7(BIO *bp, PKCS7 *x);

int PEM_write_PKCS7(FILE *fp, PKCS7 *x);

NETSCAPE_CERT_SEQUENCE *PEM_read_bio_NETSCAPE_CERT_SEQUENCE(BIO *bp,
                                               NETSCAPE_CERT_SEQUENCE **x,
                                               pem_password_cb *cb, void *u);

NETSCAPE_CERT_SEQUENCE *PEM_read_NETSCAPE_CERT_SEQUENCE(FILE *fp,
                                               NETSCAPE_CERT_SEQUENCE **x,
                                               pem_password_cb *cb, void *u);

int PEM_write_bio_NETSCAPE_CERT_SEQUENCE(BIO *bp, NETSCAPE_CERT_SEQUENCE *x);

int PEM_write_NETSCAPE_CERT_SEQUENCE(FILE *fp, NETSCAPE_CERT_SEQUENCE *x);
```

## Description

The PEM functions read or write structures in PEM format. In this sense PEM format is simply base64 encoded data surrounded by header lines.

For more details about the meaning of arguments see the **PEM FUNCTION ARGUMENTS** section.

Each operation has four functions associated with it. For clarity the term " **foobar** functions" will be used to collectively refer to the *PEM_read_bio_foobar()* , *PEM_read_foobar()* , *PEM_write_bio_foobar()* and *PEM_write_foobar()* functions.

The **PrivateKey** functions read or write a private key in PEM format using an EVP_PKEY structure. The write routines use "traditional" private key format and can handle both RSA and DSA private keys. The read functions can additionally transparently handle PKCS#8 format encrypted and unencrypted keys too.

*PEM_write_bio_PKCS8PrivateKey()* and *PEM_write_PKCS8PrivateKey()* write a private key in an EVP_PKEY structure in PKCS#8 EncryptedPrivateKeyInfo format using PKCS#5 v2.0 password based encryption algorithms. The **cipher** argument specifies the encryption algoritm to use: unlike all other PEM routines the encryption is applied at the PKCS#8 level and not in the PEM headers. If **cipher** is NULL then no encryption is used and a PKCS#8 PrivateKeyInfo structure is used instead.

*PEM_write_bio_PKCS8PrivateKey_nid()* and *PEM_write_PKCS8PrivateKey_nid()* also write out a private key as a PKCS#8 EncryptedPrivateKeyInfo however it uses PKCS#5 v1.5 or PKCS#12 encryption algorithms instead. The algorithm to use is specified in the **nid** parameter and should be the NID of the corresponding OBJECT IDENTIFIER (see NOTES section).

The **PUBKEY** functions process a public key using an EVP_PKEY structure. The public key is encoded as a SubjectPublicKeyInfo structure.

The **RSAPrivateKey** functions process an RSA private key using an RSA structure. It handles the same formats as the **PrivateKey** functions but an error occurs if the private key is not RSA .

The **RSAPublicKey** functions process an RSA public key using an RSA structure. The public key is encoded using a PKCS#1 RSAPublicKey structure.

The **RSA_PUBKEY** functions also process an RSA public key using an RSA structure. However the public key is encoded using a SubjectPublicKeyInfo structure and an error occurs if the public key is not RSA .

The **DSAPrivateKey** functions process a DSA private key using a DSA structure. It handles the same formats as the **PrivateKey** functions but an error occurs if the private key is not DSA .

The **DSA_PUBKEY** functions process a DSA public key using a DSA structure. The public key is encoded using a SubjectPublicKeyInfo structure and an error occurs if the public key is not DSA .

The **DSAparams** functions process DSA parameters using a DSA structure. The parameters are encoded using a foobar structure.

The **DHparams** functions process DH parameters using a DH structure. The parameters are encoded using a PKCS#3 DHparameter structure.

The **X509** functions process an X509 certificate using an X509 structure. They will also process a trusted X509 certificate but any trust settings are discarded.

The **X509_AUX** functions process a trusted X509 certificate using an X509 structure.

The **X509_REQ** and **X509_REQ_NEW** functions process a PKCS#10 certificate request using an X509_REQ structure. The **X509_REQ** write functions use **CERTIFICATE REQUEST** in the header whereas the **X509_REQ_NEW** functions use **NEW CERTIFICATE REQUEST** (as required by some CAs). The **X509_REQ** read functions will handle either form so there are no **X509_REQ_NEW** read functions.

The **X509_CRL** functions process an X509 CRL using an X509_CRL structure.

The **PKCS7** functions process a PKCS#7 ContentInfo using a PKCS7 structure.

The **NETSCAPE_CERT_SEQUENCE** functions process a Netscape Certificate Sequence using a NETSCAPE_CERT_SEQUENCE structure.

## Pem Function Arguments

The PEM functions have many common arguments.

The **bp** BIO parameter (if present) specifies the BIO to read from or write to.

The **fp** FILE parameter (if present) specifies the FILE pointer to read from or write to.

The PEM read functions all take an argument **TYPE **x** and return a **TYPE *** pointer. Where **TYPE** is whatever structure the function uses. If **x** is NULL then the parameter is ignored. If **x** is not NULL but ***x** is NULL then the structure returned will be written to ***x** . If neither **x** nor ***x** is NULL then an attempt is made to reuse the structure at ***x** (but see BUGS and EXAMPLES sections). Irrespective of the value of **x** a pointer to the structure is always returned (or NULL if an error occurred).

The PEM functions which write private keys take an **enc** parameter which specifies the encryption algorithm to use, encryption is done at the PEM level. If this parameter is set to NULL then the private key is written in unencrypted form.

The **cb** argument is the callback to use when querying for the pass phrase used for encrypted PEM structures (normally only private keys).

For the PEM write routines if the **kstr** parameter is not NULL then **klen** bytes at **kstr** are used as the passphrase and **cb** is ignored.

If the **cb** parameters is set to NULL and the **u** parameter is not NULL then the **u** parameter is interpreted as a null terminated string to use as the passphrase. If both **cb** and **u** are NULL then the default callback routine is used which will typically prompt for the passphrase on the current terminal with echoing turned off.

The default passphrase callback is sometimes inappropriate (for example in a GUI application) so an alternative can be supplied. The callback routine has the following form:

```
int cb(char *buf, int size, int rwflag, void *u);
```

**buf** is the buffer to write the passphrase to. **size** is the maximum length of the passphrase (i.e. the size of buf). **rwflag** is a flag which is set to 0 when reading and 1 when writing. A typical routine will ask the user to verify the passphrase (for example by prompting for it twice) if **rwflag** is 1. The **u** parameter has the same value as the **u** parameter passed to the PEM routine. It allows arbitrary data to be passed to the callback by the application (for example a window handle in a GUI application). The callback **must** return the number of characters in the passphrase or 0 if an error occurred.

## Examples

Although the PEM routines take several arguments in almost all applications most of them are set to 0 or NULL .

Read a certificate in PEM format from a BIO:

```
X509 *x;
x = PEM_read_bio_X509(bp, NULL, 0, NULL);
if (x == NULL)
       {
       /* Error */
       }
```

Alternative method:

```
X509 *x = NULL;
if (!PEM_read_bio_X509(bp, &x, 0, NULL))
       {
       /* Error */
       }
```

Write a certificate to a BIO:

```
if (!PEM_write_bio_X509(bp, x))
       {
       /* Error */
       }
```

Write an unencrypted private key to a FILE pointer:

```
if (!PEM_write_PrivateKey(fp, key, NULL, NULL, 0, 0, NULL))
       {
       /* Error */
       }
```

Write a private key (using traditional format) to a BIO using triple DES encryption, the pass phrase is prompted for:

```
if (!PEM_write_bio_PrivateKey(bp, key, EVP_des_ede3_cbc(), NULL, 0, 0, NULL))
       {
       /* Error */
       }
```

Write a private key (using PKCS#8 format) to a BIO using triple DES encryption, using the pass phrase "hello":

```
if (!PEM_write_bio_PKCS8PrivateKey(bp, key, EVP_des_ede3_cbc(), NULL, 0, 0, "hello"))
       {
       /* Error */
       }
```

Read a private key from a BIO using the pass phrase "hello":

```
key = PEM_read_bio_PrivateKey(bp, NULL, 0, "hello");
if (key == NULL)
       {
       /* Error */
       }
```

Read a private key from a BIO using a pass phrase callback:

```
key = PEM_read_bio_PrivateKey(bp, NULL, pass_cb, "My Private Key");
if (key == NULL)
       {
       /* Error */
       }
```

Skeleton pass phrase callback:

```
int pass_cb(char *buf, int size, int rwflag, void *u);
       {
       int len;
       char *tmp;
       /* We'd probably do something else if 'rwflag' is 1 */
       printf("Enter pass phrase for \"%s\"\n", u);

       /* get pass phrase, length 'len' into 'tmp' */
       tmp = "hello";
       len = strlen(tmp);

       if (len <= 0) return 0;
       /* if too long, truncate */
       if (len > size) len = size;
       memcpy(buf, tmp, len);
       return len;
       }
```

## Notes

The old **PrivateKey** write routines are retained for compatibility. New applications should write private keys using the *PEM_write_bio_PKCS8PrivateKey()* or *PEM_write_PKCS8PrivateKey()* routines because they are more secure (they use an iteration count of 2048 whereas the traditional routines use a count of 1) unless compatibility with older versions of OpenSSL is important.

The **PrivateKey** read routines can be used in all applications because they handle all formats transparently.

A frequent cause of problems is attempting to use the PEM routines like this:

```
X509 *x;
PEM_read_bio_X509(bp, &x, 0, NULL);
```

this is a bug because an attempt will be made to reuse the data at **x** which is an uninitialised pointer.

## Pem Encryption Format

This old **PrivateKey** routines use a non standard technique for encryption.

The private key (or other data) takes the following form:

```
-----BEGIN RSA PRIVATE KEY-----
Proc-Type: 4,ENCRYPTED
DEK-Info: DES-EDE3-CBC,3F17F5316E2BAC89

...base64 encoded data...
-----END RSA PRIVATE KEY-----
```

The line beginning DEK-Info contains two comma separated pieces of information: the encryption algorithm name as used by *EVP_get_cipherbyname()* and an 8 byte **salt** encoded as a set of hexadecimal digits.

After this is the base64 encoded encrypted data.

The encryption key is determined using *EVP_bytestokey()* , using **salt** and an iteration count of 1. The IV used is the value of **salt** and *not* the IV returned by *EVP_bytestokey()* .

## Bugs

The PEM read routines in some versions of OpenSSL will not correctly reuse an existing structure. Therefore the following:

```
PEM_read_bio_X509(bp, &x, 0, NULL);
```

where **x** already contains a valid certificate, may not work, whereas:

```
X509_free (x);
x = PEM_read_bio_X509(bp, NULL, 0, NULL);
```

is guaranteed to work.

## Return Codes

The read routines return either a pointer to the structure read or NULL if an error occurred.

The write routines return 1 for success or 0 for failure.