---
title: lvconvert(8) - Linux man page
source: "https://linux.die.net/man/8/lvconvert"
---

# lvconvert(8) - Linux man page

## Name

lvconvert - convert a logical volume from linear to mirror or snapshot

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQTHEzOFNWdHBRREZkWDVfUVVkTGRFY3J3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESuhEKqxFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2WC11MHNUQ0xHR1VhdGF6WUlqbkx4cUpTbEU0d3UxY09RckZRUEtFVzVQWXlZVVc4bFh0MVVxUkVjZkc3Y056UW1VWnN3UUR3bjJzOVJiUnVrMXBXYUlYM3VYaDRpMFU5SGhfUWcxNmg0eUZmTE9sV1JoVUlqRzFpWVpTeDY1dmd3TG1RdENMXzdNTDN0VFVjaWoyN0JWaVlycmxwVnFHU3Y0Y0lhaElHTEJIRWNkRDU2bVBDTkJybVc3dURGaHpDVHU0U082aHFWQ1JqZHpmTWFaQmNVdmpBMS1sZXFRMzM4WkI0emFYMURScEUtNXFmUVRubXNRSWRnLWxDVWZlMDd4dkFNdHVuQjc2SUVKYXZSX3RTd0pMMkRJdHJIcGYxTnFMT0hoWlh1dGljZ01tTnF1SGdabXdpOFg3c1h4ZjVNNjlNUHJSUXJteHBTX1g0YUh2eGdhRnZUd2xnYlB2UzNhWW5NektRSmxaZXBBLWx2bVZzRUQ4MEhrUGFMQzk3X0xMUDBPcElwTUhlU3ktLUtRcnRpaU5WMS1CNlFneFZvQlBrNnJrRlVsOFVOZTlOM1RmYlFVT0RHaUZ0cU93R21NWlY0ZWd0LTFsN042dldHSndJLS1TQWJtdFIxSUpDakZfZnBtUnAwZnU1enF2YWFsMlRKM1pGSk1mMDNNMlZfa0dpdEpzYlRlWEQwNlNxNlhMWTllQ0JNczlpR3FiQWhUeFR0WnZtVHhjbVBKUUxZbWxOZzlSbVhWaFRJRmdwS3RvNUd4bjZGR2VyaXppemVsbmxyMXhwSGsyYjVlTnlxbnFHR0w4bnd2ZWxDeTFHekJkZ1FNaEIxZmJnWGlFQXJCcFdQbDM4d3N3ajFOSUY1U05qLWplQ2I5emZyZnN4em9iNkJvYms1amVETVFLdTlraGFzVUt4RVNVblpwR2ZVWkFBVWVPWW5XNXNlNF9maVFfMl9CYjd4NGpEQllUYTRtbzJza0h1eEt3X1pRQlpnRnAtUF9PWm1ZMVJfS2JWM2MtR2ozekdXY2JmSHdJeVhkZVRqN09oQnJQN2s4Y2hENXhqeTRMVXJ2aUZPdUVicVdXejBnZ1d3dDBMNXVBSWxxSW05cEJJY1RkLUFYdHVuUVBVNFREbmdxLVQ4RlM5SktqMExRbVpMbnVEOUxLbzF4ZTdhU2pmSjBaMmcxRWE0cnBkc3dXZmZqUXVmZ0pZUnlQNC0xZHNIQUZiVDVpRXppNFh2TUV1cU15TVB6ZVo5RFZtRVdieEtiYlFyR1FsSm5DTWkxRmYwVEV1SHVrNG5mM01pdVluSHVMaXhoUU8yTE1nVmpBekM4ZDdKLVJ2UG5WVTRSMmJYUFBfZDk1NjVHREhIVjJveF9heEs0Mmp5VmkxY2FOZlRBMGoyYXNmZ19VZmVsb3dpeTJqRVdzdFRRNGNzZW9BR3BkQzhIWU8wZjhBR2RibmloQmpKTjlydk1xSzdhSGZNSHJpamFRX095YVBfcnJWeFpCMHhUWUpBY3ZjdnlvclhyZ3U3eWZoV01kcnBHSWZNM29fbFJKYk1TRU9pQWQ1MVJOMk9PYUozTFB1eU9jTmFMVkZHbUZ0cTRobHJWZDU3NHIzTTRwZldidXBlMjR0cGpTN3o2SXRyQlhLY1JmV1VYY3Fka1NQTnlwQ1VxSlBSMHRYa19qUS11MXVxTXRXUGdJNXlsalVnUC1qdGxuOWhwRW1NdC1HSWhheDdvU1VjS05MUDQxNl8tM0g2SXQ3Y1RuelIzT2MxWG4zRmsza0pCOEtkMlFqU2NYVFJPTDhZQndoSlozaTUwRmItU0ZuRmE1WGk0NTF1ejMyYWFnJnNhaT1BTWZsLVlRRmNjUkdGWEhOX0NmZmVJVHhJNVozSS12dVJDSTRVakFHelJQeGFvaEZPM243UVFpeGVDd1hHN0FWU3puMzc2VGtWbnRVYTl3ZURmbDVnMEp0MGVBMzFtWm05bFRfRHhRemh1d2NEN3oxYjg1RFlRYkI0bHZ0RUEza2M3OWVlNF9rSy1GdkRPUWwyMmNpREpUcHhYUjZPWDdBUlZESmREOFJrdGdrZkItRkxiR1c1dXZjcE5zd3drNWRfYkFXU0JvV1V0REZQN1RJM210UTlpWkE4TUhBY3dCczVERUxkeWcycTlGcTFsZms0eHZ6ZFFSak9jMm9BOW51aGNmaFg5Qld1eGxaM0NkbGlULU1ya3JFdnJvLWpYUFEzbldGc0xQZE5mSWVhZl9YMnh1S3d2SmxUb2I2TEV4cnpwekE3cVVoV0o3X2QyUmpGVjd4TDl3NzVRamxINFFLQk55Z21DaC1RRmNvUGw1Y3B1UHZ1SmFaS3B1ckFpRFNfbkJ4akxNbnV0UW52ZyZzaWc9Q2cwQXJLSlN6SDVTRFJMY2tlbkNFQUUmY2lkPUNBUVM5UUVBQmF1Z2ZhRmY5QnF0bDNsMmZrX29QMGppMVZ2TzJ3TkZ1SXFrOW5wZDAwME1FM3JQMDc5TjBNcE81UEFBMjZpWW8wSUNpbkVraDJvNHZXczVzQ0U2VTQ1LVJHLU1MSEZvV3V2bUg3N3ZTNy03QmF0OEowdGJndDYtWE1maTFkUDkxY3c0NlhNMWVQSmcwb3oybzJBR0E2LXZXblpmWVFtX0dJWXBRdWc0bUJPUGVqRlFXdmJlSmpTZFhFUmY4cWxRZm05Y09Qd0ZndGhDd3kweTgyclFWbjFlS01TRHEwMndZbGxQbVJkZzdMc0ZoXzNFa3p2UXA4S1gyUHRNS0NIbVBpMC0wc0k0OC1HWXBNZkhYM0JSUmpJMXpJY0NwaUJGZEZ1LWk0dlVzOW9tbDBGbFlQTldiR2p0SUo3Z1FwaFZiVHRyTFJnQhIAGgAgASgAMAQ4ABoeChpDUExxMzhTVnRwUURGZFg1X1FVZExkRWNydxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4s4AfWEEarK4KdXz998PraLz-Aqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE3AFP0KAcKMibGSmSBPO9520i-7aZ22b2oYvHoexVOcxC5dBlbQhxriPN_KTpzYjWBFaXEjLQmtZJwDLCcX6uj9YV1-nLz5GKLhkGRf1rVvn8_xmOzs3V4RlWqpjbKtVLm6mjVw7gv-Oxs83V3sbjQFjWT1SDk6WstfQWEgGZYW9eFAWR_WbN-MYoKRTVdJ0o4mTf-r0JingL8bgAcMhXbmrX4UBgXzUxIdAqxMPDU0olfNI_EHe6RqPMh7O1iIBVp1nqWlBdEhY6PeGl0KQP-qFDCyPyKu69WZutxROpwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysrfxJW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8PHfxJW2lAMV1fn9BR0t0Ryv8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE&num=1&cid=CAQS9QEABaugfaFf9Bqtl3l2fk_oP0ji1VvO2wNFuIqk9npd000ME3rP079N0MpO5PAA26iYo0ICinEkh2o4vWs5sCE6U45-RG-MLHFoWuvmH77vS7-7Bat8J0tbgt6-XMfi1dP91cw46XM1ePJg0oz2o2AGA6-vWnZfYQm_GIYpQug4mBOPejFQWvbeJjSdXERf8qlQfm9cOPwFgthCwy0y82rQVn1eKMSDq02wYllPmRdg7LsFh_3EkzvQp8KX2PtMKCHmPi0-0sI48-GYpMfHX3BRRjI1zIcCpiBFdFu-i4vUs9oml0FlYPNWbGjtIJ7gQphVbTtrLRgB&sig=AOD64_2MAKIu3uQW_0QM6dKQ7toSWeiAmA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8urfxJW2lAMV1fn9BR0t0RyvEAEYASAAEgL09vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVdMOZWKCgt68IxHUo7q8uALDvsxAQa0GwDkyGXB8ZU97kE_MMiXbAnGaYHRrUQK1VRirYFct4aOaIDwyly0MslVSEaV0jydVmNw6kxBNY3NWhH6yQ4seo6sOlV9UqgJnHXya_A2CEbrKH2tLwN1N5YQvoK62gPZDainFWkcW2gRjIeoa4u2iXjqpSxsS9Xa_-nBAEAkNjzTTCRjLmSI0zhIAxt-AHRW375NMWNcjfLnH539MS2ZBBDILeqZl0jCJHXlrTDSpdnDqI1SHUJfgsOc0hqBPyjXhW-0ikqMIPGylFJe7b2onDGop6UgFJEXGhRNEoaitCthluESv7m9-wregfjI9e4_A78QVbStcfbmWe_IDUbduQl15wMcpbuwUe0soqTZcowco98lPJLAn06X4gSr2QfbbvUTOeJbxl_A-ughJJL5JI9VzTsnYfQAlyQc5eapEO3tgTFfY0RZ81faDbU3ZLcXfvY5sNOeVOdazgBB2MOqx2XOxkZs5AKGlGDimRIk_LLPE9xBJFkb3_-UUYmHGnMPRPdEmW8vqitsh4pzezBPbtsRSKmD3571b5RDH8pDy4-4mRORY3MkxUIlYWAXZfmPK9QY_hYjaOTeVL6inI5_jKL1ksM4T8XW0rw3uCShmsdxTWbqTtUtMOSVq402MRd0Z-joyTQ3NJeLJHCNg0dDedHuVKWuh-6pdLmD5p7VvCOB39PujrYnTa7Y7dbMM7-s6jiRaPU1Gq2hFAj33GEVuohr7652n-dq_dF2ir1E85qDxFV_iATB1J35vDdB6fhXT8OMc64cg19fzkWer6eluiXS2FLqjRCmj2CK8yxrH3drR1h_XJZ0L8paWO-Z9FPvYQLt1E46-yahllxx5ABQ_2hhROVsBtFmiOC-LkBrjngb120wvBtC_OXEjvbx0vq7Cn6tzNZJLgjqoGafMzoL0dk9PrTuU_Gtno-X9lfPrNec062vxFJku2MpRk10NvxsJ_sheppADK_2o6yCRLhmuf3mv_iUUPkFpIa9zyiSwFag5QZ-zUhvUUsDVHJbeRLO0R5WwVMue8JHiqpUnmBYV-iPL7p9lS4t4aUFa6crenG74lq7rbveeoqX3GXej-kCwCLU2MblzmNqKWDQJpgAYnb2sGlP2ORpGLOX-6MsNPQpXGF4s9aZWpTEGEcvlBM1wEGaxdvI-ExsboA_P2Mp3qs-yBTIITk5pI98fe10pzQ73lkrwk9Qo_0yHRcGG1Vr5Nvb2C7WuETKOkYMMLO6KGtnzwmfSRVT2P7M8Dy2kkLnuymVA7yUs-zs8rf_jTbSNoomz6XKNXIUcX2vxT09hcemqvjOy4GdRDQIv9yozPDJRplGkjeA982XEuPZonxw1-C35Y3n8Rscxj4Jdj1I9N4DjmALUyJFUMvz6ES-A2xz-6ISFc3Lk1FPUwG6O890pVqC04BUsnh4mVLcBIfWXezswf_BPu12XcD2vcd1NUKUHv1PG_lvtlKMI5DgrEjXMTioLXlGKM73_dFHqss3fSZDviBUKuYGOSRkzuzp6IGOL7de_8gucFZPNT9p41vJMFH2bHzcnaSsXWoHLxYOefUpaERNg1K_JsSHvf22sct_v4Neyq0ZwXOTxWfzPEA4xGbHGEFYc2bMg0d-zU8pMWhdFBVrACsmX-65GuVKQLYWHoyy9fjP9nQpoguQ5Uw9wuFy0FKWYF9r6VEH-247UaU5WS6OkzpT4l9l7unKOtIHih-y3q4RUScUHrEVxcOgr9W-ZYxtTibumjOub4gukUugA8VQtq2k2wsEBMKpvRvYCo-yhSVK0O7Xl2lH7q7Yqr9GKZspNQn1bRV35G9iuCrcLjGZIH1jA6VleCln6RYgRfvHGk39dHl_IJHYE3Db2qpBneeENf6WRFdQRNwl4KYl0txnFZWrm66IbYXWrKSWsIZaFq8ReCtmwxJt8yCRCa7iJNBGgSzBsIxB4nCR_H7Z6D2uA_lRp43DkLzZaC6bXyuJU-KXuC3YW5CiVEeabo6AaCFzXVbCVQHlNqXskyLtwMiGfMTiBOrk9jMR0VRvVKQDWyDnyEUrMiJPNgGmELYztN3G5id1zJp_gqeU_U1_q-vKMYTfxvi8NlwvJOZ0ZDo6iS517twPKjcFRVQjsLEbqpxFL2CLds0JWynterwvSFcEXBRxjQTRgs_MHHc3zYj--c5_3D4doxx8Kgi281PLQYORGmwK517xpJ9rr1I33nBHIxz98EtQJO1olzOwk8bfUnHZqmiC8y4oVb__8Rb-E3lc-8JsWgXyUSaqiBJOMsJUAsl06K04jbp74wQVP_rI5YS4CMSoKgprbU8GnOLGUy-CD2lxW_gpLtwW1WzT5WtgCVJVzwoKnrpxLIAc7cgXWVVuDiC6w1Cba_lvF4qGOe9N9CC3MyAOFkFYHwQH6QCpTpW5CSR2cpImS5RYRLHzj0_K5pnQyxSNLc1HcoclMW5&opi=122715837) **lvconvert -m** | **--mirrors** *Mirrors* [ **--mirrorlog** { *disk* | *core* | *mirrored* }] [ **--corelog** ] [ **-R** | **--regionsize** *MirrorLogRegionSize* ] [ **--type** *SegmentType* ] [ **-A** | **--alloc** *AllocationPolicy* ] [ **-b** | **--background** ] [ **-f** | **--force** ] [ **-i** | **--interval** *Seconds* ] [ **-h** | **-?** | **--help** ] [ **--stripes** *Stripes* [ **-I** | **--stripesize** *StripeSize* ]] [ **--noudevsync** ] [ **-v** | **--verbose** ] [ **-y** | **--yes** ] [ **--version** ] *LogicalVolume* [ *Path* ] [ *PhysicalVolume* [ *Path* ][ *:PE* [ *-PE* ]]...]

**lvconvert --splitmirrors *Images*** *[ **--name** SplitLogicalVolumeName] [ **--trackchanges** ] MirrorLogicalVolume[Path] [SplittablePhysicalVolume[Path][:PE[-PE]]...]*

**lvconvert -s** | **--snapshot** [ **-c** | **--chunksize** *ChunkSize* [ *bBsSkK* ]] [ **-h** | **-?** | **--help** ] [ **--noudevsync** ] [ **-v** | **--verbose** ] [ **-Z** | **--zero** { *y* | *n* }] [ **--version** ] *OriginalLogicalVolume* [ *Path* ] *SnapshotLogicalVolume* [ *Path* ]

**lvconvert --merge** [ **-b** | **--background** ] [ **-i** | **--interval** *Seconds* ] [ **-h** | **-?** | **--help** ] [ **-v** | **--verbose** ] [ **--version** ] *LogicalVolume* [ *Path* ]...

**lvconvert --repair** [ **-h** | **-?** | **--help** ] [ **-v** | **--verbose** ] [ **--version** ] *LogicalVolume* [ *Path* ] [ *PhysicalVolume* [ *Path* ]...]

**lvconvert --replace *PhysicalVolume*** *[ **-h** | **-?** | **--help** ] [ **-v** | **--verbose** ] [ **--version** ] LogicalVolume[Path] [PhysicalVolume[Path]...]*

**lvconvert --thinpool** *ThinPoolLogicalVolume* { *Name* | *Path* } [ **-c** | **--chunksize** *ChunkSize* [ *bBsSkKmMgG* ]] [ **--discards** { *ignore* | *nopassdown* | *passdown* }] [[ **--poolmetadata** *ThinPoolMetadataLogicalVolume* { *Name* | *Path* }] | [ **--poolmetadatasize** *ThinPoolMetadataSize* [ *bBsSkKmMgG* ]] [ **-r** | **--readahead** { *ReadAheadSectors* | *auto* | *none* }] [ **--stripes** *Stripes* [ **-I** | **--stripesize** *StripeSize* ]]] [ **-Z** | **--zero** { *y* | *n* }] [ **-h** | **-?** | **--help** ] [ **-v** | **--verbose** ] [ **--version** ] [ *PhysicalVolume* [ *Path* ][ *:PE* [ *-PE* ]]...]

## Description

lvconvert is used to change the segment type (i.e. linear, mirror, etc) or characteristics of a logical volume. For example, it can add or remove the redundant images of a logical volume, change the log type of a mirror, or designate a logical volume as a snapshot repository.  
If the conversion requires allocation of physical extents (for example, when converting from linear to mirror) and you specify one or more PhysicalVolumes (optionally with ranges of physical extents), allocation of physical extents will be restricted to these physical extents. If the conversion frees physical extents (for example, when converting from a mirror to a linear, or reducing mirror legs) and you specify one or more PhysicalVolumes, the freed extents come first from the specified PhysicalVolumes.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.  
Exactly one of **--merge** , **--mirrors** , **--repair** , **--replace** , **--snapshot** , **--splitmirrors** or **--thinpool** arguments is required.

**-m** , **--mirrors *Mirrors***
: Specifies the degree of the mirror you wish to create. For example, " **-m 1** " would convert the original logical volume to a mirror volume with 2-sides; that is, a linear volume plus one copy.

***--mirrorlog*** **{ *disk* | *core* | *mirrored* }**
: Specifies the type of log to use. The default is disk, which is persistent and requires a small amount of storage space, usually on a separate device from the data being mirrored. Core may be useful for short-lived mirrors: It means the mirror is regenerated by copying the data from the first device again every time the device is activated - perhaps, for example, after every reboot. Using "mirrored" will create a persistent log that is itself mirrored.

**--corelog**
: The optional argument **--corelog** is the same as specifying **--mirrorlog core** .

**-R** , **--regionsize *MirrorLogRegionSize***
: A mirror is divided into regions of this size (in MB), and the mirror log uses this granularity to track which regions are in sync.

**--type *SegmentType***
: Used to convert a logical volume to another segment type or to explicitly state the desired RAID1 segment type ( *mirror* or *raid1* ) when converting a linear logical volume to a mirror with the **-m** argument.

**-b** , **--background**
: Run the daemon in the background.

**-i** , **--interval *Seconds***
: Report progress as a percentage at regular intervals.

**--noudevsync**
: Disable udev synchronisation. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. You should only use this if udev is not running or has rules that ignore the devices LVM2 creates.

**--splitmirrors *Images***
: The number of redundant Images of a mirror to be split off and used to form a new logical volume. A name must be supplied for the newly-split-off logical volume using the **--name** argument, unless the **--trackchanges** argument is given.

**-n *Name***
: The name to apply to a logical volume which has been split off from a mirror logical volume.

**--trackchanges**
: 
  Used with **--splitmirrors** on a raid1 device, this tracks changes so that the read-only detached image can be merged efficiently back into the mirror later. Only the regions of the detatched device where the data changed get resynchronized.
  
  Please note that this feature is only supported with the new md-based mirror implementation and not with the original device-mapper mirror implementation.

**-s, --snapshot**
: Create a snapshot from existing logical volume using another existing logical volume as its origin.

**-c** , **--chunksize *ChunkSize*** *[ ***bBsSkKmMgG* ]***
: Gives the size of chunk for snapshot and thin pool logical volumes. For snapshots the value must be power of 2 between 4KiB and 512KiB and the default value is 4. For thin pools the value must be between 64KiB and 1GiB and the default value starts with 64 and scales up to fit the pool metadata size within 128MB, if the pool metadata size is not specified. Older dm thin pool target version (<1.4) requires the value to be power of 2. The newer version requires to be the multiple of 64KiB, however discard is not supported for non power of 2 values. Default unit is in kilobytes.

**--discards** { ***ignore*** *| ***nopassdown* | *passdown* }***
: Sets discards behavior for thin pool. Default is *passdown* .

**-Z** , **--zero** { ***y*** *| ***n* }***
: Controls zeroing of the first KB of data in the snapshot. If the volume is read-only the snapshot will not be zeroed. For thin pool volumes it controls zeroing of provisioned blocks. Note: Provisioning of large zeroed chunks impacts performance.

**--merge**
: 
  Merges a snapshot into its origin volume or merges a raid1 image that has been split from its mirror with **--trackchanges** back into its mirror.
  
  To check if your kernel supports the snapshot merge feature, look for 'snapshot-merge' in the output of **dmsetup targets** . If both the origin and snapshot volume are not open the merge will start immediately. Otherwise, the merge will start the first time either the origin or snapshot are activated and both are closed. Merging a snapshot into an origin that cannot be closed, for example a root filesystem, is deferred until the next time the origin volume is activated. When merging starts, the resulting logical volume will have the origin's name, minor number and UUID. While the merge is in progress, reads or writes to the origin appear as they were directed to the snapshot being merged. When the merge finishes, the merged snapshot is removed. Multiple snapshots may be specified on the commandline or a @tag may be used to specify multiple snapshots be merged to their respective origin.

**--poolmetadata *ThinPoolMetadataLogicalVolume*** *{ ***Name* | *Path* }***
: Specifies thin pool metadata logical volume. The size should be in between 2MiB and 16GiB. Thin pool is specified with the option **--thinpool** . When the specified thin pool already exists, the thin pool's metadata volume will be swapped with the given LV. Properties of the thin pool like chunk size, discards or zero are preserved by default in this case. It can be useful for thin pool metadata repair or its offline resize, since the content of metadata becomes accessible for thin provisioning tools ***[thin_dump](https://linux.die.net/man/8/thin_dump)** (8)* and ***[thin_restore](https://linux.die.net/man/8/thin_restore)** (8)* .

**--poolmetadatasize *ThinPoolMetadataSize*** *[ ***bBsSkKmMgG* ]***
: Sets the size of thin pool's metadata logical volume, if the pool metadata volume is undefined. Thin pool is specified with the option **--thinpool** . Supported value is in the range between 2MiB and 16GiB. The default value is estimated with this formula (Pool_LV_size / Pool_LV_chunk_size * 64b). Default unit is megabytes.

***-r*** **, ***--readahead** {ReadAheadSectors|auto|none}***
: Sets read ahead sector count of thin pool metadata logical volume. The default value is "auto" which allows the kernel to choose a suitable value automatically. "None" is equivalent to specifying zero.

**--repair**
: Repair a mirror after suffering a disk failure. The mirror will be brought back into a consistent state. By default, the original number of mirrors will be restored if possible. Specify **-y** on the command line to skip the prompts. Use **-f** if you do not want any replacement. Additionally, you may use **--use-policies** to use the device replacement policy specified in ***[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5)* , viz. activation/mirror_log_fault_policy or activation/mirror_device_fault_policy.

**--replace *PhysicalVolume***
: Remove the specified device ( *PhysicalVolume* ) and replace it with one that is available in the volume group or from the specific list provided. This option is only available to RAID segment types (e.g. "raid1", "raid5", etc).

**--stripes *Stripes***
: Gives the number of stripes. This is equal to the number of physical volumes to scatter the logical volume.

**-I** , **--stripesize *StripeSize***
: Gives the number of kilobytes for the granularity of the stripes.  
  StripeSize must be 2^n (n = 2 to 9) for metadata in LVM1 format. For metadata in LVM2 format, the stripe size may be a larger power of 2 but must not exceed the physical extent size.

***--thinpool*** ***ThinPoolLogicalVolume* { *Name* | *Path* }**
: Changes logical volume into a thin pool volume. The volume will store the pool's data. Thin pool metadata logical volume can be specified with the option **--poolmetadata** or allocated with **--poolmetadatasize** .

## Examples

Converts the linear logical volume "vg00/lvol1" to a two-way mirror logical volume:

**lvconvert -m1 vg00/lvol1**

Converts the linear logical volume "vg00/lvol1" to a two-way RAID1 logical volume:

**lvconvert --type raid1 -m1 vg00/lvol1**

Converts a mirror with a disk log to a mirror with an in-memory log:

**lvconvert --mirrorlog**

**core vg00/lvol1**

Converts a mirror with an in-memory log to a mirror with a disk log:

**lvconvert --mirrorlog disk vg00/lvol1**

Converts a mirror logical volume to a linear logical volume:

**lvconvert -m0 vg00/lvol1**

Converts a mirror logical volume to a RAID1 logical volume with the same number of images:

**lvconvert --type raid1 vg00/mirror_lv**

Converts logical volume "vg00/lvol2" to snapshot of original volume "vg00/lvol1":

**lvconvert -s vg00/lvol1 vg00/lvol2**

Converts linear logical volume "vg00/lvol1" to a two-way mirror, using physical extents /dev/sda:0-15 and /dev/sdb:0-15 for allocation of new extents:

**lvconvert -m1 vg00/lvol1 /dev/sda:0-15 /dev/sdb:0-15**

Converts mirror logical volume "vg00/lvmirror1" to linear, freeing physical extents from /dev/sda:

**lvconvert -m0 vg00/lvmirror1 /dev/sda**

Merges "vg00/lvol1_snap" into its origin:

**lvconvert --merge vg00/lvol1_snap**

If "vg00/lvol1", "vg00/lvol2" and "vg00/lvol3" are all tagged with "some_tag" each snapshot logical volume will be merged serially, e.g.: "vg00/lvol1", then "vg00/lvol2", then "vg00/lvol3". If --background were used it would start all snapshot logical volume merges in parallel.

**lvconvert --merge @some_tag**

Extracts one image from the mirror, making it a new logical volume named "lv_split". The mirror the image is extracted from is reduced accordingly. If it was a 2-way mirror (created with '-m 1'), then the resulting original volume will be linear.

**lvconvert**

**-**

**-**

**splitmirrors 1 --name lv_split vg00/lvmirror1**

A mirrored logical volume created with --type raid1 can use the --trackchanges argument when splitting off an image. Detach one image from the mirrored logical volume lv_raid1 as a separate read-only device and track the changes made to the mirror while it is detached. The split-off device has a name of the form lv_raid1_rimage_N, where N is a number, and it cannot be renamed.

**lvconvert --splitmirrors 1**

**-**

**-**

**trackchanges vg00/lv_raid1**

Merge an image that was detached temporarily from its mirror with the --trackchanges argument back into its original mirror and bring its contents back up-to-date.

**lvconvert --merge vg00/lv_raid1_rimage_1**

Replaces the physical volume "/dev/sdb1" in the RAID1 logical volume "my_raid1" with the specified physical volume "/dev/sdf1". Had the argument "/dev/sdf1" been left out, lvconvert would attempt to find a suitable device from those available in the volume group.

**lvconvert --replace /dev/sdb1 vg00/my_raid1**

**/dev/sdf1**

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[lvremove](https://linux.die.net/man/8/lvremove)** (8)* , ***[lvrename](https://linux.die.net/man/8/lvrename)** (8)* , ***[lvextend](https://linux.die.net/man/8/lvextend)** (8)* , ***[lvreduce](https://linux.die.net/man/8/lvreduce)** (8)* , ***[lvdisplay](https://linux.die.net/man/8/lvdisplay)** (8)* , ***[lvscan](https://linux.die.net/man/8/lvscan)** (8)* , *****[thin_dump](https://linux.die.net/man/8/thin_dump)** (8)*** **,** *****[thin_restore](https://linux.die.net/man/8/thin_restore)** (8)***

## Referenced By

**[lvresize](https://linux.die.net/man/8/lvresize)** (8)