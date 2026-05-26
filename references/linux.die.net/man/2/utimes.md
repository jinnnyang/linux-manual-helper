---
title: utimes(2) - Linux man page
source: "https://linux.die.net/man/2/utimes"
---

# utimes(2) - Linux man page

## Name

utime, utimes - change file last access and modification times

## Synopsis

```
#include <sys/types.h>
#include <utime.h>

int utime(const char *  filename  , const struct utimbuf *  times  );

#include <sys/time.h>

int utimes(const char *  filename  , const struct timeval   times  [2]);
```

## Description

The **utime** () system call changes the access and modification times of the inode specified by *filename* to the *actime* and *modtime* fields of *times* respectively.

If *times* is NULL, then the access and modification times of the file are set to the current time.

Changing timestamps is permitted when: either the process has appropriate privileges, or the effective user ID equals the user ID of the file, or *times* is NULL and the process has write permission for the file.

The *utimbuf* structure is:

: 
  ```
  struct utimbuf {
      time_t actime;       /* access time */
      time_t modtime;      /* modification time */
  };
  ```

The **utime** () system call allows specification of timestamps with a resolution of 1 second.

The **utimes** () system call is similar, but the *times* argument refers to an array rather than a structure. The elements of this array are *timeval* structures, which allow a precision of 1 microsecond for specifying timestamps. The *timeval* structure is:
: 
  ```
  struct timeval {
      long tv_sec;        /* seconds */
      long tv_usec;       /* microseconds */
  };
  ```

*times* [0] specifies the new access time, and *times* [1] specifies the new modification time. If *times* is NULL, then analogously to **utime** (), the access and modification times of the file are set to the current time.

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Text and images  
in seconds](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cwj9rL9IBapboFoOztdEPyrqi6AWdra39hgGBwdLcqRWhpvjz0B0QASCHifUBYInrxYT0E6ABiMvZninIAQGpAmQo7Mqdv4M-qAMByAPLBKoE1QFP0NtVxgsN_qPM6H7yXcfn0YSLecWwU2yqSTzanNl1n-QZGzvGeKz7M5Pyz_c_AZtLm1gLxghA4-rieXYhm8GrnjcphyXdPs7F6HnDs4EvLklry1i3jWvi6vbvs26gJq5YvmMM3hCcfnairtP4WPmiSTDUVThmaF1cBTTJLb94Ql4YWX17uvPwcA3c0fSA0pdkB58xW1VIcKs9xbkSRxeMetkNft2HL9k_G5-SCwkI5mw3OrTJaRGuAjSf2EVZ6MlZLP8DsHi8flwfbm-kGAz2P6g_fDbABL2egLTXBYgF9cvytFiAB4iDqv4DqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlikvKnLpLGUA7EJyXFhkzXY5zuACgGYCwHICwGqDQJKUMgNAeoNEwiow63LpLGUAxWDWS0EHUqdCF3wDQKIDgmwDtWvh_oY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIAd0kASCjE4NjI3Nzk2NDIYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE&num=1&cid=CAQS_AEABaugfTEz0tCbYbhHI9La-KdyXrmPA-GnjwvMWZEb5UrYFB0h5_brHOm6Ldp9V-nZrWiOZ0_SZPTECr4YmGq9YT9PNAIGPO6lRNG1dcg7ZI37fm6SAHxl9-Ai3D8basibhznI_7mvtHlR1q_yQ8suU7MzH6n8by1dm16GMe6qljj9Ixl8Dk1EsPjE3_HVLcDXW8hizoFyToNupGs3Df3xjqD0wxJZ54N36QxCNi3BQa5P3JukTZquMqC7fhDGRiGP2c9Gw2liKeJ9DV7A6ecJiEjU1H8KTkZ9pai67dr704CSybzEGYm-rRWqa2qSBzvCC2Z3VEo5uZB4Sx8YAQ&sig=AOD64_1XdF-k_Bk1uZ27-bi4bXi2wBCeHQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE)[Turn text and images into 3D models in  
minutes using AI. Fast, easy, and  
accurate results.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cwj9rL9IBapboFoOztdEPyrqi6AWdra39hgGBwdLcqRWhpvjz0B0QASCHifUBYInrxYT0E6ABiMvZninIAQGpAmQo7Mqdv4M-qAMByAPLBKoE1QFP0NtVxgsN_qPM6H7yXcfn0YSLecWwU2yqSTzanNl1n-QZGzvGeKz7M5Pyz_c_AZtLm1gLxghA4-rieXYhm8GrnjcphyXdPs7F6HnDs4EvLklry1i3jWvi6vbvs26gJq5YvmMM3hCcfnairtP4WPmiSTDUVThmaF1cBTTJLb94Ql4YWX17uvPwcA3c0fSA0pdkB58xW1VIcKs9xbkSRxeMetkNft2HL9k_G5-SCwkI5mw3OrTJaRGuAjSf2EVZ6MlZLP8DsHi8flwfbm-kGAz2P6g_fDbABL2egLTXBYgF9cvytFiAB4iDqv4DqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlikvKnLpLGUA7EJyXFhkzXY5zuACgGYCwHICwGqDQJKUMgNAeoNEwiow63LpLGUAxWDWS0EHUqdCF3wDQKIDgmwDtWvh_oY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIAd0kASCjE4NjI3Nzk2NDIYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE&num=1&cid=CAQS_AEABaugfTEz0tCbYbhHI9La-KdyXrmPA-GnjwvMWZEb5UrYFB0h5_brHOm6Ldp9V-nZrWiOZ0_SZPTECr4YmGq9YT9PNAIGPO6lRNG1dcg7ZI37fm6SAHxl9-Ai3D8basibhznI_7mvtHlR1q_yQ8suU7MzH6n8by1dm16GMe6qljj9Ixl8Dk1EsPjE3_HVLcDXW8hizoFyToNupGs3Df3xjqD0wxJZ54N36QxCNi3BQa5P3JukTZquMqC7fhDGRiGP2c9Gw2liKeJ9DV7A6ecJiEjU1H8KTkZ9pai67dr704CSybzEGYm-rRWqa2qSBzvCC2Z3VEo5uZB4Sx8YAQ&sig=AOD64_1XdF-k_Bk1uZ27-bi4bXi2wBCeHQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cwj9rL9IBapboFoOztdEPyrqi6AWdra39hgGBwdLcqRWhpvjz0B0QASCHifUBYInrxYT0E6ABiMvZninIAQGpAmQo7Mqdv4M-qAMByAPLBKoE1QFP0NtVxgsN_qPM6H7yXcfn0YSLecWwU2yqSTzanNl1n-QZGzvGeKz7M5Pyz_c_AZtLm1gLxghA4-rieXYhm8GrnjcphyXdPs7F6HnDs4EvLklry1i3jWvi6vbvs26gJq5YvmMM3hCcfnairtP4WPmiSTDUVThmaF1cBTTJLb94Ql4YWX17uvPwcA3c0fSA0pdkB58xW1VIcKs9xbkSRxeMetkNft2HL9k_G5-SCwkI5mw3OrTJaRGuAjSf2EVZ6MlZLP8DsHi8flwfbm-kGAz2P6g_fDbABL2egLTXBYgF9cvytFiAB4iDqv4DqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlikvKnLpLGUA7EJyXFhkzXY5zuACgGYCwHICwGqDQJKUMgNAeoNEwiow63LpLGUAxWDWS0EHUqdCF3wDQKIDgmwDtWvh_oY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIAd0kASCjE4NjI3Nzk2NDIYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE&num=1&cid=CAQS_AEABaugfTEz0tCbYbhHI9La-KdyXrmPA-GnjwvMWZEb5UrYFB0h5_brHOm6Ldp9V-nZrWiOZ0_SZPTECr4YmGq9YT9PNAIGPO6lRNG1dcg7ZI37fm6SAHxl9-Ai3D8basibhznI_7mvtHlR1q_yQ8suU7MzH6n8by1dm16GMe6qljj9Ixl8Dk1EsPjE3_HVLcDXW8hizoFyToNupGs3Df3xjqD0wxJZ54N36QxCNi3BQa5P3JukTZquMqC7fhDGRiGP2c9Gw2liKeJ9DV7A6ecJiEjU1H8KTkZ9pai67dr704CSybzEGYm-rRWqa2qSBzvCC2Z3VEo5uZB4Sx8YAQ&sig=AOD64_1XdF-k_Bk1uZ27-bi4bXi2wBCeHQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE)[Meshy.AI](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cwj9rL9IBapboFoOztdEPyrqi6AWdra39hgGBwdLcqRWhpvjz0B0QASCHifUBYInrxYT0E6ABiMvZninIAQGpAmQo7Mqdv4M-qAMByAPLBKoE1QFP0NtVxgsN_qPM6H7yXcfn0YSLecWwU2yqSTzanNl1n-QZGzvGeKz7M5Pyz_c_AZtLm1gLxghA4-rieXYhm8GrnjcphyXdPs7F6HnDs4EvLklry1i3jWvi6vbvs26gJq5YvmMM3hCcfnairtP4WPmiSTDUVThmaF1cBTTJLb94Ql4YWX17uvPwcA3c0fSA0pdkB58xW1VIcKs9xbkSRxeMetkNft2HL9k_G5-SCwkI5mw3OrTJaRGuAjSf2EVZ6MlZLP8DsHi8flwfbm-kGAz2P6g_fDbABL2egLTXBYgF9cvytFiAB4iDqv4DqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlikvKnLpLGUA7EJyXFhkzXY5zuACgGYCwHICwGqDQJKUMgNAeoNEwiow63LpLGUAxWDWS0EHUqdCF3wDQKIDgmwDtWvh_oY2BMM0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIAd0kASCjE4NjI3Nzk2NDIYAbIYCRIC6FgYASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE&num=1&cid=CAQS_AEABaugfTEz0tCbYbhHI9La-KdyXrmPA-GnjwvMWZEb5UrYFB0h5_brHOm6Ldp9V-nZrWiOZ0_SZPTECr4YmGq9YT9PNAIGPO6lRNG1dcg7ZI37fm6SAHxl9-Ai3D8basibhznI_7mvtHlR1q_yQ8suU7MzH6n8by1dm16GMe6qljj9Ixl8Dk1EsPjE3_HVLcDXW8hizoFyToNupGs3Df3xjqD0wxJZ54N36QxCNi3BQa5P3JukTZquMqC7fhDGRiGP2c9Gw2liKeJ9DV7A6ecJiEjU1H8KTkZ9pai67dr704CSybzEGYm-rRWqa2qSBzvCC2Z3VEo5uZB4Sx8YAQ&sig=AOD64_1XdF-k_Bk1uZ27-bi4bXi2wBCeHQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI1ruty6SxlAMVg1ktBB1KnQhdEAEYASAAEgKJBvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXUEUrtYlXMRkKqPgTpsUrLQHvY_lFo-xnICdvmKFsJwwUGC-biM2KA1SjiqdWICbNxOdOcU4M8CePgc_B_NdXBLfyQ9vey_nYDj_G5NKgfni23e55iYC5m8FMp-tkvNLYqvwHxdJlgu2nSHkk8cqrtojZ2CUlm2xHnsNQYtIRTRjbBDS8lyoQhrohFrXGBkAS7Ns3mweSWCzdLG1VQ8umAoC952FXiZvoJsUOZpAeZoYvJVzsYWuhbKzpOjuZHQlcsbY7A0FMhL0iq0Kf7zplI3PDUHlA8AxkvPzuaqahOdyPOUkWQvLleYy2-8EGK4AOtSzgi8evIdpzyPvAXwhJc2NHRCVaeMgpn633cy8ZqQiJQAJtLJ6JjZGXGVtXVAtclBXm1OFt0IKQtp8VTZQx19NE1_snsxb11rAk808sDnab4f4IbQ3X3CBxMDLqfiTh23D91PbycRWybbhWqyOHUPNLODEeOkQ0EAcELmm9urvLloVO0CxKoS6-9v8MArZBCldaGtsnA68kg4_JYUm0PRmvK57xooNsz2bfFuu_zujBRil5q_hQNUzn2rvl4DRhPoseVF1cK_pemhzoaIYLuagXw-u38h4IRk7Lau7BJi9PWZ6lRtItsj6svcFT9sF3CtNrmCfRoy120EVyfSaEOkG-n8Qb1MtAw5CjwoIRyYtaJoJHI_hwJwWKloSTeU0Mr9PR7M6lOTzAMr_CHW19mGn8dWsqHEqKAl64kV-IXmlxXVM3PGRYcGNaBpSuCzXgniq4uvwNgg0qRcyLY5Gm3GTN3Htg4s5lnDsJASIn3T7NwgNpQU3HvhTozlWN5MzfUglyPKSpCO0Q8yUNOLsls94KdRfIvywaIz67V8chEu3K2NcuXrERW2quhoFb8WqZjTcn0G9WNJ6v6TR1Dt1G11gkS6QuhVOWbXA4Gn_4LJgPPAJRLqMv3Mm5xzvInYQe_dR84NcM4RVbv-xo7ME4fVXjzfpYL-JAmwDkiPhor1O6NTO2qCDR0RDReInWN-cFKtA3dxe-utbK_VoeD45rLwd-udQ8cOXJXnRC06eDK-MnKJEuaKelSuSJGYYoarXWDEcNFwFbv1TG93kBKaywRe-owMzQNtjFQE850PrBcYcgcXBGSsxJvdv9711U1RvFMVQZQHGi0kBQINK2hXbTdet6yeGo-T7nq1F_sDJIjTrdxW1P2AgXkdhVlJjVU5RlcubXJjVZs3murvLIIRraOBPDK_4DkINhVVByJftRf0K4sKRQK2_CZa4lC4Im2QnsDDEILRnHXI7w-vTXLVXaz0-LqEGUAx94dwBOD3EpS2yGolGxEWvc97F2ITnDnypgczEKTAjVGoQhAw1-ip2CPt6VV-RQrzuuUzqSwg3P3bZrGBXaEE-0K8u0X50B7v-H6e86KpIBj7z13mDtMVRYEJZipC_tZah7x2F5NEHFSOSMiutjkmxKx6nknXQQ_rkDK6pwDuT7-mUSK7RmXZ2-0XdBe2e1X17QwrtarUG6zgFaw0cUb0m4vYJMsuk8FLqbdcCuen7kbxqBRl3qq04NCMBOOrTwuHjeA7YQDGeBNgLjh0lgrL9E_y1np5H4kxyLM9s3P8htCiSVo0p1yQqOehZ7lINn5CflbG8jnbUDluvkL126d7tgEUgeMYGng2RgxKxnx6cGHTvvXB2BLZiyGG2SXen-EWNfhnB7NRgTvjRIhy02qCSElfNC5j-uvnytcqW0CR768kHzWocfG8ElJm-o8Ye-8imlKYjGstW1XZtulp2Nkt8UT9MMLUUjIX-Y2Ui2LtS_GMUN1AuTEQ0e9F5RKF2bKtg0mIaTNpiQkXvQHHHug1gDE5iEDKZqIrcFoEuM1RRZVcbwB5oJofPWixHN3lpI95bE4nyjImBR42-vOQsT5umvNuBjOmqDujzpnDdEPw2Avh2EpWP3w86MB-bwN_72RlEqlRc7ytcIkdnyJAQtrc_9y4Z4xSlhMnYY1WUHIPThHm8UNlYDIm7zVHo2S4p6gmMLVAoF9A7PcTgK2RhGyWduOacqwkoeS9mzPfS5N9ZgRg_ukU9kf4SVW8iMgCQLpOyYS_UVses-hbMS8qHFlTWMRMi0mhZ9x3oaqt2PGEn8YoxPN3wWmEnv_7Bal5KfxE-_HRVWYzf2oO22s8TuKTYyaKiwA6uUeMlQbZeexfzCaqKhZpQDO-iRU2JOAoI769HxmiCyg6wgs9fJ8JEjxDHSrjAKIkRPW3fXq1UTutgWsV1JkP1x2scQqrxruQMc1AIaflaDI1WdFIs8hvjtBJmoGTuqa8kVOo_Grroa3wf7SbC34WfK-UtaabWQ1_e1dOTA-lwjlJsMnI9Q20ylzy0TeP8ypWY3wKFRyuaHgiF87H1jKRoWkJctf9WRF8po64kSZlA34B_-ql0fkDskp2O038Br7-Ok0IebD5pXtbQPCpxv9NeIkT9uYL1Z8lHeSIPD3dq6uRXrMyg6ojURXFICKSB80cNVe-uGcKb7DvSxx_VMnkCkJNa2_lFp36l5D38yvRF5xKMFKnK411V5Ktspc852uPEu72mFVN_LIc2vgP6oncNCvayNBlFzV0H2virsOwvOxaOFN_D1IRQA2V6XZfLsup8OxzzK71D-RoYUhPZyYOH0AtM9uGjSQxVwtHGflh_AWKji0DOW-zBZIqYyoXFICVeExE1bM9f_OuOjpkLt3n1QWI93dOTyGrnSUHTeAIJAvMDZcLthRHQ9MeAUxrBNIFo0525vjtfZgNXbh0wgUUO6YBZIY7EW3n2dA-ijzh-2r8720D7vQSDO3tKOrOWtbFOH9jO25Ttd1aNAEUm9gWbD2vI5DHKsFGJG64Q&opi=122715837)

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**

Search permission is denied for one of the directories in the path prefix of *path* (see also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)).

**EACCES**

*times* is NULL, the caller's effective user ID does not match the owner of the file, the caller does not have write access to the file, and the caller is not privileged (Linux: does not have either the **CAP_DAC_OVERRIDE** or the **CAP_FOWNER** capability).

**ENOENT**

*filename* does not exist.

**EPERM**

*times* is not NULL, the caller's effective UID does not match the owner of the file, and the caller is not privileged (Linux: does not have the **CAP_FOWNER** capability).

**EROFS**

*path* resides on a read-only file system.

## Conforming To

**utime** (): SVr4, POSIX.1-2001. POSIX.1-2008 marks **utime** () as obsolete. **  
utimes** (): 4.3BSD, POSIX.1-2001.

## Notes

Linux does not allow changing the timestamps on an immutable file, or setting the timestamps to something other than the current time on an append-only file.

In libc4 and libc5, **utimes** () is just a wrapper for **utime** () and hence does not allow a subsecond resolution.

## See Also

**[chattr](https://linux.die.net/man/1/chattr)** (1), **[futimesat](https://linux.die.net/man/2/futimesat)** (2), **[stat](https://linux.die.net/man/2/stat)** (2), **[utimensat](https://linux.die.net/man/2/utimensat)** (2), **[futimens](https://linux.die.net/man/3/futimens)** (3), **[futimes](https://linux.die.net/man/3/futimes)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_utimes](https://linux.die.net/man/3/explain_utimes)** (3), **[explain_utimes_or_die](https://linux.die.net/man/3/explain_utimes_or_die)** (3), **[file](https://linux.die.net/man/1/file)** (1), **[libmagic](https://linux.die.net/man/3/libmagic)** (3)