---
title: "pvmove(8): move physical extents - Linux man page"
source: "https://linux.die.net/man/8/pvmove"
---

# pvmove(8) - Linux man page

## Name

pvmove - move physical extents

## Synopsis

**pvmove** [ **--abort** ] [ **--alloc** *AllocationPolicy* ] [ **-b** | **--background** ] [ **-d** | **--debug** ] [ **-h** | **--help** ] [ **-i** | **--interval** *Seconds* ] [ **--noudevsync** ] [ **-v** | **--verbose** ] [ **-n** | **--name** *LogicalVolume* ] [ *SourcePhysicalVolume* [ *:PE* [ *-PE* ]...] [ *DestinationPhysicalVolume* [ *:PE* [ *-PE* ]...]...]]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpcBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJWFdoWVd5dHBRREZUOEs3d0lkMDVZSVRnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCijrhb-l-P____8BMOuFvyU4AUABSABQARLrBwrcB2h0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3ZORjA3X19jY1NYbE5rWjFMS0YwdWdmT2NRTUZnQ0xSbnhjREZkUUJsRTNQMTFoS0hQVm9jQUlRamw5VzhoNzR0UXVzbnlpOF9iZEFHUjJVQ0VtME9mS2JOSFpWWm1OVm1mVEQySEVaYlRYYVFEOUVJWWFtQ0hxSlZHMmFodktGOFNYS0Q0TXRGMkNvWWszSEZxbEFqREw2OUl5cHd4RTg1VVU0SjhPVDJlek02b184QXRrUzNPc1JGWnZkQnhMeHl5LUhyUHgzQ3hjUUhXYjFjZWt4ayZzYWk9QU1mbC1ZVEotRHluaWV0eHdVaERLZU00QkctOGdJQ3ZjWG8wMktjLXBDUU1iamx1dG5lY19VU1VwQUpmVl9VZ2tMeXVrSjl0aWg5N1JYZ3ZHRWxoOV91QzlqeUwzdmdPVGRvV3RPU2lxaXMxSzN2dVp5S2JTMW45QVhWbWZEZHE5TFMxNHRYakIxRmdLd3ktSnYtLUVVbV8wTU8wTmN5NC1BT1JlZF9uMjV1RjlPWVNMTnlqSm9mbjlrczBVRkt0c0Vac1pYbzhnSkY1djdMaEx4RHpmV1lLVHRXLWJ1ang4dEFPMnhQOUR1YTZUblYwZTRrMm1zbXBNckRwS3ptbHFjWE1NZEFmUThPeGVBNWp2cUVQRE5NdWE2d2gwSzNCelNvUzMxb05xNVFMTU9iS1E4RFVxSW9MQXRkemE3LU9Ud0tidGo4Q0ZYSVpncDJqejdaWkpiUHdYODdwUDM1aWFyek5Ba28mc2lnPUNnMEFyS0pTekx3aXFtMWhBRXRuRUFFJmNpZD1DQVFTNVFFQUJhdWdmY0hvNWVvZDIzc1Y0SW1VMEZTLVRuc0s1WUdnaVpYSmE4NGRHaFFzWDM5LWhqWEVLSG15S3dmLVU2dXR3NS1LaUc5bHJYcDdKOXdna3Z4dnNnZWdqNDdnMWE4LVRKLVRBd3FrMkZkY082aHdkdmlQWk9XdmY0LW5ab2dnLVBXS3ctNFJSQWhtbVZoSDFCbkgza3FkeElWR0JLZEM0aEdDWTNySkZFSUVMNE9CSmxRdEJ6MWx2aGdnRlFvQVNMajlFTDdPUW5nd1BjWll5T1BJdG8wVFFrR1RzcmVrNk1yX2JTWHpURkc5VVloMGltUS1tVXVSdHpaQUlFWWJwa09YSUxNTURBbVlWdnJVY09ieXdEWkhxLUZVNVAzaDFCdkZscDg4TURaaEt3VWtHQUUSABoAIAEoADAEOAAaHgoaQ0lYV2hZV3l0cFFERlQ4Szd3SWQwNVlJVGcQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-rda-vanilla" lang="en" data-creative-load-listener="">[Seamlessly Switch  
Identities](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ClU3aYH8EaoWmK7-UvMcP062i8ASLw876hgGE88r0uRWxvIDXlyoQASCHifUBYJ3B3oHYBaAB6fH-pULIAQGoAwHIA8sEqgTZAU_QpMX4s0wj25UNveGiTAvVeyDjV_P29_Pmtz3e9QiM3OjdkrCgxfDhPMMR0VRSUVlv1diU24WFdGosfLvioh_n4DHEyWbpszDtgD1AcG0iRUAlbypbfRf3dxMDkTfT-zlAUrDMIpgEsC-H4dPy3pwU3BW5wyw_yG7_nQ0uvxMeZehUF78aSMKU-SmSCIB-OVN9gng4X68SbTHyvZmXesRLqY4GoEgWmxSAA8sqN9uIWsVrtTJBFqFvXN3yLZzsOr87P3QSBNhM7mcETHPf3PYygU4qooIl-87ABNbes7DWBYgF3LyJ4ViAB-mpz4UdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlisuYWFsraUA7EJUZ2pykDS9U-ACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjc2YWFsraUAxU_Cu8CHdOWCE7wDQKIDgmwDqX57v8Y2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIA4_0ASCjE4NjI3Nzk2NDIYAbIYCRICsFMYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE&num=1&cid=CAQS5QEABaugfcHo5eod23sV4ImU0FS-TnsK5YGgiZXJa84dGhQsX39-hjXEKHmyKwf-U6utw5-KiG9lrXp7J9wgkvxvsgegj47g1a8-TJ-TAwqk2FdcO6hwdviPZOWvf4-nZogg-PWKw-4RRAhmmVhH1BnH3kqdxIVGBKdC4hGCY3rJFEIEL4OBJlQtBz1lvhggFQoASLj9EL7OQngwPcZYyOPIto0TQkGTsrek6Mr_bSXzTFG9UYh0imQ-mUuRtzZAIEYbpkOXILMMDAmYVvrUcObywDZHq-FU5P3h1BvFlp88MDZhKwUkGAE&sig=AOD64_3xfynKhZQgVlfs3l2v_3JrIC8Uew&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://delulu.cam/%3Fgad_source%3D5%26gad_campaignid%3D23825899100%26gclid%3DEAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE)[Create stunning avatars and switch  
identities in real-time. Get started for  
free.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ClU3aYH8EaoWmK7-UvMcP062i8ASLw876hgGE88r0uRWxvIDXlyoQASCHifUBYJ3B3oHYBaAB6fH-pULIAQGoAwHIA8sEqgTZAU_QpMX4s0wj25UNveGiTAvVeyDjV_P29_Pmtz3e9QiM3OjdkrCgxfDhPMMR0VRSUVlv1diU24WFdGosfLvioh_n4DHEyWbpszDtgD1AcG0iRUAlbypbfRf3dxMDkTfT-zlAUrDMIpgEsC-H4dPy3pwU3BW5wyw_yG7_nQ0uvxMeZehUF78aSMKU-SmSCIB-OVN9gng4X68SbTHyvZmXesRLqY4GoEgWmxSAA8sqN9uIWsVrtTJBFqFvXN3yLZzsOr87P3QSBNhM7mcETHPf3PYygU4qooIl-87ABNbes7DWBYgF3LyJ4ViAB-mpz4UdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlisuYWFsraUA7EJUZ2pykDS9U-ACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjc2YWFsraUAxU_Cu8CHdOWCE7wDQKIDgmwDqX57v8Y2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIA4_0ASCjE4NjI3Nzk2NDIYAbIYCRICsFMYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE&num=1&cid=CAQS5QEABaugfcHo5eod23sV4ImU0FS-TnsK5YGgiZXJa84dGhQsX39-hjXEKHmyKwf-U6utw5-KiG9lrXp7J9wgkvxvsgegj47g1a8-TJ-TAwqk2FdcO6hwdviPZOWvf4-nZogg-PWKw-4RRAhmmVhH1BnH3kqdxIVGBKdC4hGCY3rJFEIEL4OBJlQtBz1lvhggFQoASLj9EL7OQngwPcZYyOPIto0TQkGTsrek6Mr_bSXzTFG9UYh0imQ-mUuRtzZAIEYbpkOXILMMDAmYVvrUcObywDZHq-FU5P3h1BvFlp88MDZhKwUkGAE&sig=AOD64_3xfynKhZQgVlfs3l2v_3JrIC8Uew&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://delulu.cam/%3Fgad_source%3D5%26gad_campaignid%3D23825899100%26gclid%3DEAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE)[delulu](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ClU3aYH8EaoWmK7-UvMcP062i8ASLw876hgGE88r0uRWxvIDXlyoQASCHifUBYJ3B3oHYBaAB6fH-pULIAQGoAwHIA8sEqgTZAU_QpMX4s0wj25UNveGiTAvVeyDjV_P29_Pmtz3e9QiM3OjdkrCgxfDhPMMR0VRSUVlv1diU24WFdGosfLvioh_n4DHEyWbpszDtgD1AcG0iRUAlbypbfRf3dxMDkTfT-zlAUrDMIpgEsC-H4dPy3pwU3BW5wyw_yG7_nQ0uvxMeZehUF78aSMKU-SmSCIB-OVN9gng4X68SbTHyvZmXesRLqY4GoEgWmxSAA8sqN9uIWsVrtTJBFqFvXN3yLZzsOr87P3QSBNhM7mcETHPf3PYygU4qooIl-87ABNbes7DWBYgF3LyJ4ViAB-mpz4UdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlisuYWFsraUA7EJUZ2pykDS9U-ACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjc2YWFsraUAxU_Cu8CHdOWCE7wDQKIDgmwDqX57v8Y2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIA4_0ASCjE4NjI3Nzk2NDIYAbIYCRICsFMYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE&num=1&cid=CAQS5QEABaugfcHo5eod23sV4ImU0FS-TnsK5YGgiZXJa84dGhQsX39-hjXEKHmyKwf-U6utw5-KiG9lrXp7J9wgkvxvsgegj47g1a8-TJ-TAwqk2FdcO6hwdviPZOWvf4-nZogg-PWKw-4RRAhmmVhH1BnH3kqdxIVGBKdC4hGCY3rJFEIEL4OBJlQtBz1lvhggFQoASLj9EL7OQngwPcZYyOPIto0TQkGTsrek6Mr_bSXzTFG9UYh0imQ-mUuRtzZAIEYbpkOXILMMDAmYVvrUcObywDZHq-FU5P3h1BvFlp88MDZhKwUkGAE&sig=AOD64_3xfynKhZQgVlfs3l2v_3JrIC8Uew&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://delulu.cam/%3Fgad_source%3D5%26gad_campaignid%3D23825899100%26gclid%3DEAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE)[Open](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ClU3aYH8EaoWmK7-UvMcP062i8ASLw876hgGE88r0uRWxvIDXlyoQASCHifUBYJ3B3oHYBaAB6fH-pULIAQGoAwHIA8sEqgTZAU_QpMX4s0wj25UNveGiTAvVeyDjV_P29_Pmtz3e9QiM3OjdkrCgxfDhPMMR0VRSUVlv1diU24WFdGosfLvioh_n4DHEyWbpszDtgD1AcG0iRUAlbypbfRf3dxMDkTfT-zlAUrDMIpgEsC-H4dPy3pwU3BW5wyw_yG7_nQ0uvxMeZehUF78aSMKU-SmSCIB-OVN9gng4X68SbTHyvZmXesRLqY4GoEgWmxSAA8sqN9uIWsVrtTJBFqFvXN3yLZzsOr87P3QSBNhM7mcETHPf3PYygU4qooIl-87ABNbes7DWBYgF3LyJ4ViAB-mpz4UdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlisuYWFsraUA7EJUZ2pykDS9U-ACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjc2YWFsraUAxU_Cu8CHdOWCE7wDQKIDgmwDqX57v8Y2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAIA4_0ASCjE4NjI3Nzk2NDIYAbIYCRICsFMYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE&num=1&cid=CAQS5QEABaugfcHo5eod23sV4ImU0FS-TnsK5YGgiZXJa84dGhQsX39-hjXEKHmyKwf-U6utw5-KiG9lrXp7J9wgkvxvsgegj47g1a8-TJ-TAwqk2FdcO6hwdviPZOWvf4-nZogg-PWKw-4RRAhmmVhH1BnH3kqdxIVGBKdC4hGCY3rJFEIEL4OBJlQtBz1lvhggFQoASLj9EL7OQngwPcZYyOPIto0TQkGTsrek6Mr_bSXzTFG9UYh0imQ-mUuRtzZAIEYbpkOXILMMDAmYVvrUcObywDZHq-FU5P3h1BvFlp88MDZhKwUkGAE&sig=AOD64_3xfynKhZQgVlfs3l2v_3JrIC8Uew&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://delulu.cam/%3Fgad_source%3D5%26gad_campaignid%3D23825899100%26gclid%3DEAIaIQobChMIhdaFhbK2lAMVPwrvAh3TlghOEAEYASAAEgKZ-_D_BwE "delulu")[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWnV4YeMhsR40RpdxSXL7RtoBGzjzjKFroM6t17ZWu-sfaL6D1YJCqi2dY_BttEria0igMq7BKXgj9wngHEoAG8J-3y8P3Ie6SgYRLpUdjxmWj57TXS85G_IkhbBsqvVNBcCYo7ObftDc2gmcsoXfy2xvFHxrFh_Euij_LB5kYFCoSs6rHWJNp92XhvjdCbAwrOUx33n32RfUPopd8tglPIUpZH3yUQXTD2xBwHBfl3DBMQKLvmU4G3l6EvvXhJBONF670mXv0BwG2lPJ0M6k0s6-CLuBD6AHARVDp0crs7TUO0wbu8X5Tky5UqoEBA9Wuk4x8MB_BTQe5pYB02MWQpkmaru2YYkWm9pnO8_x1pHm_CqdkORMOIlNOsIj2S_-Kv8ZUsuLfLQK-6cGpgpLsVGQE4EHRllo_50Jbvg_RluefJ0-Venev37dSl865p5ZWBtiBf4YyMkKvthiTt9iyo1e4xFnzXyosH15kh4GQSUi2NFDhcUZF1aqAVU0z92G78C5Kq3C_rPF-QkvgZF_YFiM_2mSPZCObxmIEAWf_6HG3nXKo5qBFEGIo-_BzYtbyr61OTY50Ng-ybJGYHmtuYderfShdxRY5_1CZ-7BJZgvGel66cKsKKoMTrh3tnzmtC1IBTS5cjqV_y_ZPBbZnWT0XKZTBuGpQ4P3FF8mxmRaoA_diIF6toI1ffFdY78c58WsoNWG0T48U1I-Gya7_rbkMOuyW9SCSQXOa3mi-MDLbUBafpRLSWlGDgzFe6sJqaCOwWKuoaBkO3QYH-HsQvhcyUIXmefl6fbYPtgDZb9rQb0iDrgDfZW-WM1359pQb6bKHNlQT-DPix1hpRrqXWVmcWioG9CmCyBQ9-K5E0bWYDpQEv84suAWipHnP9GwCa7yCMt81625taA443AqO3igLebeigND2quNDBBfzfdMbYZ33_Rn-fy0oX5uBT2WIMa_FBxpFULBtJH61mai6zk4xL4IIAlEfV4x742DG907gAbKxcOO15ge2PNmeMtwor4JcKMllrk2egivhL8Sx-4oLfKDHvgu0EtMtJOAlj1eY09wWX1qK915wJoh3Ymv7j-gob4iokJnzAMozpSgJAhJ5-DLB9bAeqN1GQDWcVWBvT95eBe7O07xmasYtyLjAwcFbxuPI3pyBwmCI1IZ2WhAhmvrZchD5p2fGmQGWI-MMb8He83DDMq3NL8gJgHdfRmKSp0O3ZHwbfYqRBvvOjKjtqu6Z4PvS1vr2H0DJ6LTmW66IJxKV-pLyTOPaBeG01ue4zaX4Ocnjklf7lIW9KfnjuD4QYu1u_8yht4WpZtvpEN-r0siWaGJAYbHJHoJ-8xEhnemOFG9Ylf0oszkf7NitCCPHzTA2qscw6TfksVaaKMqPPfUflq4G5leKXUXA0q5tH31abM4vSP-ityIQtRJissa2Edi0SnCF557Hk-6HyrQ0Weg2g_xk5ROQymaLSbyZ2spaV7HfI1f9qIbb8q1N8yeoa7GhtX0zLfMmPYshanJemBbdyZqPgUTvwncXUx9mu75Oqw9gS_rEEof50b74wv-0PHeOX7_TqTB5Mci-1POPrGVm7Ppq_O44CPvaMRRjqp9DmKD9z-IAsea_rsZ4nF6NHKZWuu6K9O16Kbr9WWECx8VI5TgtjebBw_jyrEd-9h59txbr1fKXCiEu8XmBpQBxTQstlc6-NzDxQAROQpMAaOcIYHzIzvidkR4ju6qz3v3jeWqTuRXIHLBc5XscHy-QdrVb6XpMCA8cpEOO4b_61BpW7tkBIVIQECuMi3FREktGYzzkj2KXA7rhkIcicxCKE_Zt3jMmuwR7GyQFyd4qKacbujrSS8iuOgVHv5U06fhKeDsPtR7bUS2xdb5X7_azgTvpr7FxcSV4Ffs7SqP_essZJaJTUI9ltaVD_AjHk4AgImr8eyafkVGTsCOPYNuI2JWB_fCPQINOEClQ3B0ASO2i7akiyL5lMT-eNSyWtZIN42aSsx5_KinvnrEqyTjsavkWCFw1a68bIlFxL3eJgdBekBbFTGC5WRabKhtcb2uJ--rLOKQiC9Iz4wudr_XAVUCWJrtWsZ1DjGd_iFxlgJ85SBGNJFnWgLGMbYSmsFyUJinEjpJfdDm6_s5WMbyNrb07bEcKyuMziYoXleDxttVj_2HmMXBJLN8GZvU0KZ97y20ZQtaa8283bZW2Fap9y9viruQJbRbu2aaNlnoeWsvjnNZWyA6hec_HE_1e49sZUTdpBtwtmLYaznenjg9qzwfN9u8SyDxOClrLSOXugaWvozY7cRoPvp-b9CDp2_ymgMx3TW0buEDnOPHZPuGhA0ZigQiVZJUaT3Y5-W6Bz6-NiijsKjC2VZxGcFTA1qB4-VlUt6Q2RCEZzUA96ITpsmTS1L0GZJXLYU0k03hmlHYny-DX5Rxhfp51HMipODPXfuMkh4n5SmwAUKglOOCRxLlhqangT3_lJZoyHbZSGtp23OQ5K3sGXuqIW-8cP-m92Kg5l2iW7BHTSaLlFL2ex2UAe-OujNcRi6Coq4ePCjjZJHoPC0rERly8kvZcfENs6IIM07sx0wNN1gFy89nOVgAQtQ7KKN1kGRrbSnlsUaA7XwePB4PszvlQQtM_rp9gT5aSVWOB_78Gf-AhbLArCmT2-Y65n58z2VL1bNVh-3izkNqXypatgmB9JJuP9Gf0GBOXz3ni577VuroL9ySfNIQuU_RR8Ue06i16QZvFWOnU-O7QmolJ-v94--3fz&opi=122715837) pvmove allows you to move the allocated physical extents (PEs) on *SourcePhysicalVolume* to one or more other physical volumes (PVs). You can optionally specify a source *LogicalVolume* in which case only extents used by that LV will be moved to free (or specified) extents on **DestinationPhysicalVolume** (s). If no *DestinationPhysicalVolume* is specified, the normal allocation rules for the Volume Group are used.

If pvmove gets interrupted for any reason (e.g. the machine crashes) then run pvmove again without any PhysicalVolume arguments to restart any moves that were in progress from the last checkpoint. Alternatively use **pvmove --abort** at any time to abort them at the last checkpoint.

You can run more than one pvmove at once provided they are moving data off different SourcePhysicalVolumes, but additional pvmoves will ignore any Logical Volumes already in the process of being changed, so some data might not get moved.

**pvmove** works as follows:

1. A temporary 'pvmove' Logical Volume is created to store details of all the data movements required.

2. Every Logical Volume in the Volume Group is searched for contiguous data that need moving according to the command line arguments. For each piece of data found, a new segment is added to the end of the pvmove LV. This segment takes the form of a temporary mirror to copy the data from the original location to a newly-allocated location. The original LV is updated to use the new temporary mirror segment in the pvmove LV instead of accessing the data directly.

3. The Volume Group metadata is updated on disk.

4. The first segment of the pvmove Logical Volume is activated and starts to mirror the first part of the data. Only one segment is mirrored at once as this is usually more efficient.

5. A daemon repeatedly checks progress at the specified time interval. When it detects that the first temporary mirror is in-sync, it breaks that mirror so that only the new location for that data gets used and writes a checkpoint into the Volume Group metadata on disk. Then it activates the mirror for the next segment of the pvmove LV.

6. When there are no more segments left to be mirrored, the temporary Logical Volume is removed and the Volume Group metadata is updated so that the Logical Volumes reflect the new data locations.

Note that this new process cannot support the original LVM1 type of on-disk metadata. Metadata can be converted using ***[vgconvert](https://linux.die.net/man/8/vgconvert)** (8)* .

N.B. The moving of mirrors, snapshots and their origins is not yet supported.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**--abort**
: Abort any moves in progress.

**--noudevsync**
: Disable udev synchronisation. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. You should only use this if udev is not running or has rules that ignore the devices LVM2 creates.

**-b** , **--background**
: Run the daemon in the background.

**-i** , **--interval *Seconds***
: Report progress as a percentage at regular intervals.

**-n** , **--name *LogicalVolume***
: Move only the extents belonging to *LogicalVolume* from *SourcePhysicalVolume* instead of all allocated extents to the destination physical **volume** (s).

## Examples

To move all Physical Extents that are used by simple Logical Volumes on /dev/sdb1 to free Physical Extents elsewhere in the Volume Group use:

**pvmove /dev/sdb1**

Any mirrors, snapshots and their origins are left unchanged.

Additionally, a specific destination device /dev/sdc1 can be specified like this:

**pvmove /dev/sdb1 /dev/sdc1**

To perform the action only on extents belonging to the single Logical Volume lvol1 do this:

**pvmove -n lvol1 /dev/sdb1 /dev/sdc1**

Rather than moving the contents of the entire device, it is possible to move a range of Physical Extents - for example numbers 1000 to 1999 inclusive on /dev/sdb1 - like this:

**pvmove /dev/sdb1:1000-1999**

To move a range of Physical Extents to a specific location (which must have sufficent free extents) use the form:

**pvmove /dev/sdb1:1000-1999 /dev/sdc1**

or

**pvmove /dev/sdb1:1000-1999 /dev/sdc1:0-999**

If the source and destination are on the same disk, the **anywhere** allocation policy would be needed, like this:

**pvmove --alloc anywhere /dev/sdb1:1000-1999 /dev/sdb1:0-999**

The part of a specific Logical Volume present within in a range of Physical Extents can also be picked out and moved, like this:

**pvmove -n lvol1 /dev/sdb1:1000-1999 /dev/sdc1**

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgconvert](https://linux.die.net/man/8/vgconvert)** (8) **[pvs](https://linux.die.net/man/8/pvs)** (8)*

## Referenced By

**[lvs](https://linux.die.net/man/8/lvs)** (8), **[pvresize](https://linux.die.net/man/8/pvresize)** (8), **[vgsplit](https://linux.die.net/man/8/vgsplit)** (8)