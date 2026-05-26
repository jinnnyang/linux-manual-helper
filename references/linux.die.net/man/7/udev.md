---
title: "udev(7): dynamic device management - Linux man page"
source: "https://linux.die.net/man/7/udev"
---

# udev(7) - Linux man page

## Name

udev - dynamic device management

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNQSGN1SkxKdFpRREZkbEpMUVFka0VVeEFBGAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiu1ZPi-_____8BMK7Vk-IDOAFAAUgAUAESswcKpAdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzR29ZUTl3OTlkbGxaU3dfS2FlbWU5cWhBRWl0LXNVTVJTVGJrS3lYbXNiRlUwRW5RSVhKRG9EOGx6UWNscGl6Q0JRekxIU1JQUGZFREpCMG9FTHRld0dGc3BsM1RON25BdExYT2tubEg4LUc0QUM1NWN2Yld0MmZPRkhaTUp5YUN5WlRWc0QxYmVTNk51N183TnNYcTNaQ0FoNVc2MFRMcU0zUk5qM3Q0LWNjVDlKNXdPME54NENqRDdweHBVVFVQYUJtYUt3eTVhYmRoTHZRby05ajAmc2FpPUFNZmwtWVM0R3FMcl96N04yaFViU3NjYTdObWsyZ0d3NWJYQmduSGlOUUlQMGxYUFItSzgxSGZjZF82UkY3ZkRxNVlGMUdqYzdFV2JXaHdfbmtGRzVPbzBvOXhlei1VMi1HdW13dXFRcTRrcHM3dUJkV3F2QWtIeXhQV2NFOExaSFZxaEtZYnc2Rm90V2I1S0FDb1lFd3NhcThyQnFzcjNBOEQtM0h6WFhWbXlobGVaSU9sM2U4WnpsbHlpemJIU2ROakJJd3VCUEtZUkNYODN4LUpiOXphNDZ0TE1LT1VTVWFkcHVvUjExVmZZbE8xZEVHMnNfUW5RUzFRRmNwOWNVdHV3UGhCU0FBTFhtTWVYdTROeTZSVmljNTZRLWRJMmFLVWdKWEZ6RkRqV2lYRmx6RXpwd3FGM2k0QWVTMmdDUnVvaktiRnZoQ00mc2lnPUNnMEFyS0pTek91c1JPSGctdnBPRUFFJmNpZD1DQVFTMEFFQUJhdWdmUU5lTTVFQTI1dldyd2hGT1NyS2hQWnJrcmJhaGVYeEZua3dMbGdIVEZteml3NXVsd2R6NDJoVDE3R1RncHhjVkg1SW8tTGQ2emE5bEdhQ0U4QUdXVldvaTVEV0hfQmZoeDIwMHliY1ZFWnlRTDdzWnlJWDBxUW55cVp6YkZFZ0NKYThWRlRvOU9oOEJuRUpQamQzYlhYNDdlRDl3VFFXZWZZbjZXWHRxT2s2elh0eTJCMklnczhSMER6Qnh5Wm1iY2RWQmkzM0lPVU5WbGhRMndMUWJWZWxXRC00b3YzNThlaG5PZTlZbERqMVM1TkVqNEEzMWdrb0VsMDlFQjBoZFdUYmpGNHdnMnJucWZQRUdBRRIAGgAgASgAMAQ4ABoeChpDUEhjdUpMSnRaUURGZGxKTFFRZGtFVXhBQRAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[Best hosting panel 2024](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CcdbfYxEEarGfBdmTtdEPkIvFAaLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0GOj4wptIx8vvnQWg_gF5RG5Kj1u8yvAcO0S2XMvvT1nd2hvSTFf-NuawZzBGOmDOIixaJ9iMqOSSB_NOGQrsNbYSKfTUGLdE4tFwI9-uSZnHVCEan8eZ80WoNgCxZr29220aqx1bA7KvhRIrLQH_IROyAOoeiiydxXJRj6bHNEz6nbdabJglK2DJiFPStNXp2pOZQ7_P3v_FwesIXWF8xJsasy9uHxBOip1R7hMPktD1fPagnod35Wj3KMirsnghSrmkcAIHNt35HpVY3YPGmMErLNSxsAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WN_VtJLJtZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwin4riSybWUAxXZSS0EHZBFMQDwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAwInzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE&num=1&cid=CAQS0AEABaugfQNeM5EA25vWrwhFOSrKhPZrkrbaheXxFnkwLlgHTFmziw5ulwdz42hT17GTgpxcVH5Io-Ld6za9lGaCE8AGWVWoi5DWH_Bfhx200ybcVEZyQL7sZyIX0qQnyqZzbFEgCJa8VFTo9Oh8BnEJPjd3bXX47eD9wTQWefYn6WXtqOk6zXty2B2Igs8R0DzBxyZmbcdVBi33IOUNVlhQ2wLQbVelWD-4ov358ehnOe9YlDj1S5NEj4A31gkoEl09EB0hdWTbjF4wg2rnqfPEGAE&sig=AOD64_3lTcX6XR98vp6OIn0ylOkLY2_apQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE)[Best hosting panel 2024](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CcdbfYxEEarGfBdmTtdEPkIvFAaLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0GOj4wptIx8vvnQWg_gF5RG5Kj1u8yvAcO0S2XMvvT1nd2hvSTFf-NuawZzBGOmDOIixaJ9iMqOSSB_NOGQrsNbYSKfTUGLdE4tFwI9-uSZnHVCEan8eZ80WoNgCxZr29220aqx1bA7KvhRIrLQH_IROyAOoeiiydxXJRj6bHNEz6nbdabJglK2DJiFPStNXp2pOZQ7_P3v_FwesIXWF8xJsasy9uHxBOip1R7hMPktD1fPagnod35Wj3KMirsnghSrmkcAIHNt35HpVY3YPGmMErLNSxsAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WN_VtJLJtZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwin4riSybWUAxXZSS0EHZBFMQDwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAwInzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE&num=1&cid=CAQS0AEABaugfQNeM5EA25vWrwhFOSrKhPZrkrbaheXxFnkwLlgHTFmziw5ulwdz42hT17GTgpxcVH5Io-Ld6za9lGaCE8AGWVWoi5DWH_Bfhx200ybcVEZyQL7sZyIX0qQnyqZzbFEgCJa8VFTo9Oh8BnEJPjd3bXX47eD9wTQWefYn6WXtqOk6zXty2B2Igs8R0DzBxyZmbcdVBi33IOUNVlhQ2wLQbVelWD-4ov358ehnOe9YlDj1S5NEj4A31gkoEl09EB0hdWTbjF4wg2rnqfPEGAE&sig=AOD64_3lTcX6XR98vp6OIn0ylOkLY2_apQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CcdbfYxEEarGfBdmTtdEPkIvFAaLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0GOj4wptIx8vvnQWg_gF5RG5Kj1u8yvAcO0S2XMvvT1nd2hvSTFf-NuawZzBGOmDOIixaJ9iMqOSSB_NOGQrsNbYSKfTUGLdE4tFwI9-uSZnHVCEan8eZ80WoNgCxZr29220aqx1bA7KvhRIrLQH_IROyAOoeiiydxXJRj6bHNEz6nbdabJglK2DJiFPStNXp2pOZQ7_P3v_FwesIXWF8xJsasy9uHxBOip1R7hMPktD1fPagnod35Wj3KMirsnghSrmkcAIHNt35HpVY3YPGmMErLNSxsAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WN_VtJLJtZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwin4riSybWUAxXZSS0EHZBFMQDwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAwInzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE&num=1&cid=CAQS0AEABaugfQNeM5EA25vWrwhFOSrKhPZrkrbaheXxFnkwLlgHTFmziw5ulwdz42hT17GTgpxcVH5Io-Ld6za9lGaCE8AGWVWoi5DWH_Bfhx200ybcVEZyQL7sZyIX0qQnyqZzbFEgCJa8VFTo9Oh8BnEJPjd3bXX47eD9wTQWefYn6WXtqOk6zXty2B2Igs8R0DzBxyZmbcdVBi33IOUNVlhQ2wLQbVelWD-4ov358ehnOe9YlDj1S5NEj4A31gkoEl09EB0hdWTbjF4wg2rnqfPEGAE&sig=AOD64_3lTcX6XR98vp6OIn0ylOkLY2_apQ&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CcdbfYxEEarGfBdmTtdEPkIvFAaLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0GOj4wptIx8vvnQWg_gF5RG5Kj1u8yvAcO0S2XMvvT1nd2hvSTFf-NuawZzBGOmDOIixaJ9iMqOSSB_NOGQrsNbYSKfTUGLdE4tFwI9-uSZnHVCEan8eZ80WoNgCxZr29220aqx1bA7KvhRIrLQH_IROyAOoeiiydxXJRj6bHNEz6nbdabJglK2DJiFPStNXp2pOZQ7_P3v_FwesIXWF8xJsasy9uHxBOip1R7hMPktD1fPagnod35Wj3KMirsnghSrmkcAIHNt35HpVY3YPGmMErLNSxsAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WN_VtJLJtZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwin4riSybWUAxXZSS0EHZBFMQDwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAwInzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE&num=1&cid=CAQS0AEABaugfQNeM5EA25vWrwhFOSrKhPZrkrbaheXxFnkwLlgHTFmziw5ulwdz42hT17GTgpxcVH5Io-Ld6za9lGaCE8AGWVWoi5DWH_Bfhx200ybcVEZyQL7sZyIX0qQnyqZzbFEgCJa8VFTo9Oh8BnEJPjd3bXX47eD9wTQWefYn6WXtqOk6zXty2B2Igs8R0DzBxyZmbcdVBi33IOUNVlhQ2wLQbVelWD-4ov358ehnOe9YlDj1S5NEj4A31gkoEl09EB0hdWTbjF4wg2rnqfPEGAE&sig=AOD64_3lTcX6XR98vp6OIn0ylOkLY2_apQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE)[Install](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CcdbfYxEEarGfBdmTtdEPkIvFAaLWhq6GAduq5N78EMCNtwEQASCHifUBYImLxIT0E6AB0cDysALIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0GOj4wptIx8vvnQWg_gF5RG5Kj1u8yvAcO0S2XMvvT1nd2hvSTFf-NuawZzBGOmDOIixaJ9iMqOSSB_NOGQrsNbYSKfTUGLdE4tFwI9-uSZnHVCEan8eZ80WoNgCxZr29220aqx1bA7KvhRIrLQH_IROyAOoeiiydxXJRj6bHNEz6nbdabJglK2DJiFPStNXp2pOZQ7_P3v_FwesIXWF8xJsasy9uHxBOip1R7hMPktD1fPagnod35Wj3KMirsnghSrmkcAIHNt35HpVY3YPGmMErLNSxsAEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WN_VtJLJtZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwin4riSybWUAxXZSS0EHZBFMQDwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAwInzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE&num=1&cid=CAQS0AEABaugfQNeM5EA25vWrwhFOSrKhPZrkrbaheXxFnkwLlgHTFmziw5ulwdz42hT17GTgpxcVH5Io-Ld6za9lGaCE8AGWVWoi5DWH_Bfhx200ybcVEZyQL7sZyIX0qQnyqZzbFEgCJa8VFTo9Oh8BnEJPjd3bXX47eD9wTQWefYn6WXtqOk6zXty2B2Igs8R0DzBxyZmbcdVBi33IOUNVlhQ2wLQbVelWD-4ov358ehnOe9YlDj1S5NEj4A31gkoEl09EB0hdWTbjF4wg2rnqfPEGAE&sig=AOD64_3lTcX6XR98vp6OIn0ylOkLY2_apQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI8dy4ksm1lAMV2UktBB2QRTEAEAEYASAAEgIlrvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV7LWgfqR0d93FSFuUD07cdyM4kkD-KxvfCRiF-EAFumAq7_GKhplZ9qx3wTJZlUxPDe03ESaMgsKs2buSrZR0Ou6VdEKWbGCrN62wRGrkBzd51JXBuBgjPOHrtME10wygoEIr8P00L1hSECgqhdkgmiGvMPkfF7g7B3lh0PHdzhiXdHtCJV_w-1gK47KOh3KH5COGw26hk9GeBcqRxEZlIBpnlBVGotL9VevGFfwhk2a5FN7ogVBMZwxQteHxDh1GCcpupmH3zIabiGzB3_l8hsEWUHhxlyDv9hGIPQwdvrr268w9oPclKENHLKD-T1n2SLI0GFktWZBMMSiFUOJrpZgVAdwKrmek6p8p89fN1osIBzkXLXzDwkarXNbcV8oVn_FqLwJGoNPy2Rrs9kPszU-RgaPN4iRvBS5S0rnsZZTajexbPslRNXMVT7kXBn4m-rnEQd9qbbaP7XBCAGp3JSy1uA6jzosDwP1MR_UnFSrLwIcHgl25-0g97n7e4viFXNeJ_xrQPe-0zRjjoNkIi6wMjgvJXG9PJ2_myDQWCtWu_t5A-lYi1XutbDhUMAfn4gvRz67rdAwDDNNQ9y22qFeM1QnManTvMiL4Txy480OypyegcmT1WO8JqE6VCQPusXzOmqpJT0bm3PwmubPcKt7bpNAWWtusXUy-r1p90mgkPL-tVn9QWmowLFP4efLQqF3auuC9XoiWdEcfXAUMqu18hVrPIBVNaLTpNhYmRsURCG1f9pVP_GHeTUNpULdt8-fSP2r6zv8cR4gdsyDon8oGyhs2QpwMP2iYNEY6xVkFScbZbFHn52XKmMmrbZ0GIBDzeqWqCH6rKuyh_9cwQfbIdzhDuxfIfA5iWUEcZuZt2oUISPwvX6NFGHDGzJwgFWxJ7tRaeKwpW8em3QkLxMV_9MFjeGXi-ZTERBGkwXAxGHALkWB8inD1yzDNPgMxgBvtHKOtXNWQteMV0Wi_0EVMlZcWN5jzrtGqCkt7zdkl95yvNg6DnSqlfV7N3w2L6gcvVHQPQ3aLd9OZfyAsB09sSDleMfA_nXH5p34EgKSfKN-xO34rjm67N7A_sTUDMQo0bj-W-EAO0TjRmo-J8lxKA7O9EYMoI0kZuA9XvWRg2wem_QPjIUJkLEzFk_6jiTn3KCqRm20_JwOv8nbCAVSwAPn0xNxh3pm5r6zrAfbWO5Rnoif33ZpGHC29Y8pYOhIOhN2tamfCy0RigJKYoAJuDjFS0TqiiLwDJNLpUBIxAmCN11Hmi7hzqQdmZw6M9BWT47fTNWboY-2tKcXIfAnnJKC4uLzCzq_ESXCDrHOydNQd43XVlgkTLI1ap9B6HK8BiR24nx9eazAp-CFk4-rmFtq0PrMFpKPcMIplctvU92MwAlToVzIn4LfKsTq0bJxh6Cv_hn9dloEtVTO7GkF2N9E3BHB4iA-WJEKdC05eESHuUI96WskAFKGC_zuJvEPfj3sMfMTHJcspebN0Qw8HEIbPzBO--ob0daHz62VUktWyFxqQNgaAsgOTpwQ3PxMEyOAHz1lTaOXMCAqaH-XsJOBXoOz3aQ9fes5-pF5iuGGDkVKF26tI7Nt4lwXeQ0Im-tdrTBcca4IZ0GQa1VgEAzl2lBlX_5SJIYSMlC9z8nPCnkT1BUUPegYRJbS1IdZ6DKPxM6AoX3dVofpXiZGE7xbmevHaxURFFNvISXX0SMHbe6rondbf4FwWyfFm_NQSz4-6pVs4NYf2rKFrMA2uV0N2c5O6gKzHYm9jzOfGQnLT4o6Pket72cj44ESpKU29BII3c6-SH9URrSoVWznVz-FJyrlh-1CreH_8gpSIz6BSTgPbuJULi5aY9osNZSFf_duKALJRx3Bpm9-nqEBvgo9ckpIxwSBDZYD02ZFsiKIfqGsZKMlRpVk63wKyFtk_L0cYOYAxVwxX-RcHUkpJVG-LRwliCG-RIt5TGcazltQTDAtki95lyCGB9vtiswjNdHoBVb7XSiZj2SSPFQDOMu_2Vc6bgzsncRxPoaV0Nqr71Knr0UjydfRdf3hwhADe_A8o0gf65rPXM8OTPWO6PgJ2tjrI61LPcwpW_NYC4c-FqwIuy_qqUkG1qHT8hAo1x6C2yJCdS2XVWjM4LvWFVFxScP05Ip_5ttuPLsO79qydSDMYNwG6MggH3k5VlrGN6dlmq32gOFhqFkFFBUOVLg9Ke2WtP0-GV7JhIxBa4DPkGb1KUm-bQAY9sDZN43J73n6ECx8E69XbLa5RHx3CeNxJTqWsk2zuUtnKg4b06MG8pv16BvdiaeLyuiOK6PM6sgJK2msNN8-gg5HzKZmJF8Pz3IXxa0RzWu1w70Bu_BNCO76LEdWyHbGeGbL5aFHMvnLHY_yzoD3hsmzBJS7b0wuATa3zTBkuLE2O8eMQHDkUEPaqxjFzKWUAyCGWkDadkVEaIT-hkUIWcPykqKD6qKXtOpW1JTAHOm4sTbpA9rT1kCQX_NwWCkX8iJqWHo0yYfQ7UDVMHU3Fg5ukSirSq68AQRQQAexqvUYw_nre05AL8rpAuk6QV7-mr0PupuTl3kUHlPu0aWltSvN03jiTnH0DAay8VA_Ujy6GGeP_xQTEh3RcZFe74&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2wwkEBvs9K3CEs1mTNsvfdtA-rev7BsFpQs5xqsWi6WjTk4F3hZgBvPckL3tCt5cDZ9L9C7bqdGJQCFUTRICxzt3G1A)

udev provides a dynamic device directory containing only the files for actually present devices. It creates or removes device node files in the /dev directory, or it renames network interfaces.

Usually udev runs as **[udevd](https://linux.die.net/man/8/udevd)** (8) and receives uevents directly from the kernel if a device is added or removed from the system.

If udev receives a device event, it matches its configured rules against the available device attributes provided in sysfs to identify the device. Rules that match may provide additional device information or specify a device node name and multiple symlink names and instruct udev to run additional programs as part of the device event handling.

## Configuration

udev configuration files are placed in /etc/udev/ and /lib/udev/. All empty lines, or lines beginning with '#' will be ignored.

**Configuration file**

udev expects its main configuration file at /etc/udev/udev.conf. It consists of a set of variables allowing the user to override default udev values. The following variables can be set:

**udev_root**
: Specifies where to place the device nodes in the filesystem. The default value is /dev.

**udev_log**
: The logging priority. Valid values are the numerical syslog priorities or their textual representations: **err** , **info** and **debug** .

**Rules files**

The udev rules are read from the files located in the default rules directory /lib/udev/rules.d/, the custom rules directory /etc/udev/rules.d/ and the temporary rules directory /dev/.udev/rules.d/. All rule files are sorted and processed in lexical order, regardless in which of these directories they live.

Rule files are required to have a unique name, duplicate file names are ignored. Files in /etc/udev/rules.d/ have precedence over files with the same name in /lib/udev/rules.d/. This can be used to ignore a default rules file if needed.

Every line in the rules file contains at least one key value pair. There are two kind of keys, match and assignment keys. If all match keys are matching against its value, the rule gets applied and the assign keys get the specified value assigned.

A matching rule may specify the name of the device node, add a symlink pointing to the node, or run a specified program as part of the event handling. If no matching rule is found, the default device node name is used.

A rule consists of a list of one or more key value pairs separated by a comma. Each key has a distinct operation, depending on the used operator. Valid operators are:

**==**
: Compare for equality.

**!=**
: Compare for inequality.

**=**
: Assign a value to a key. Keys that represent a list, are reset and only this single value is assigned.

**+=**
: Add the value to a key that holds a list of entries.

**:=**
: Assign a value to a key finally; disallow any later changes, which may be used to prevent changes by any later rules.

The following key names can be used to match against device properties. Some of the keys also match against properties of the parent devices in sysfs, not only the device that has generated the event. If multiple keys that match a parent device are specified in a single rule, all these keys must match at one and the same parent device.

**ACTION**
: Match the name of the event action.

**DEVPATH**
: Match the devpath of the event device.

**KERNEL**
: Match the name of the event device.

**NAME**
: Match the name of the node or network interface. It can be used once the NAME key has been set in one of the preceding rules.

**SYMLINK**
: Match the name of a symlink targeting the node. It can be used once a SYMLINK key has been set in one of the preceding rules. There may be multiple symlinks; only one needs to match.

**SUBSYSTEM**
: Match the subsystem of the event device.

**DRIVER**
: Match the driver name of the event device. Only set for devices which are bound to a driver at the time the event is generated.

**ATTR{** *filename* **}**
: Match sysfs attribute values of the event device. Trailing whitespace in the attribute values is ignored, if the specified match value does not contain trailing whitespace itself.

**KERNELS**
: Search the devpath upwards for a matching device name.

**SUBSYSTEMS**
: Search the devpath upwards for a matching device subsystem name.

**DRIVERS**
: Search the devpath upwards for a matching device driver name.

**ATTRS{** *filename* **}**
: Search the devpath upwards for a device with matching sysfs attribute values. If multiple **ATTRS** matches are specified, all of them must match on the same device. Trailing whitespace in the attribute values is ignored, if the specified match value does not contain trailing whitespace itself.

**ENV{** *key* **}**
: Match against a device property value.

**TEST{** *octal mode mask* **}**
: Test the existence of a file. An octal mode mask can be specified if needed.

**PROGRAM**
: Execute a program. The key is true, if the program returns successfully. The device properties are made available to the executed program in the environment. The program's output printed to stdout, is available in the RESULT key.

**RESULT**
: Match the returned string of the last PROGRAM call. This key can be used in the same or in any later rule after a PROGRAM call.

Most of the fields support a shell style pattern matching. The following pattern characters are supported:

*****
: Matches zero, or any number of characters.

**?**
: Matches any single character.

**[]**
: Matches any single character specified within the brackets. For example, the pattern string 'tty[SR]' would match either 'ttyS' or 'ttyR'. Ranges are also supported within this match with the '-' character. For example, to match on the range of all digits, the pattern [0-9] would be used. If the first character following the '[' is a '!', any characters not enclosed are matched.

The following keys can get values assigned:

**NAME**
: The name of the node to be created, or the name the network interface should be renamed to.

**SYMLINK**
: 
  The name of a symlink targeting the node. Every matching rule adds this value to the list of symlinks to be created.
  
  The set of characters to name a symlink is limited. Allowed characters are [0-9A-Za-z#+-.:=@_/], valid utf8 character sequences, and "\x00" hex encoding. All other characters are replaced by a _ character.
  
  Multiple symlinks may be specified by separating the names by the space character. In case multiple devices claim the same name, the link always points to the device with the highest link_priority. If the current device goes away, the links are re-evaluated and the device with the next highest link_priority becomes the owner of the link. If no link_priority is specified, the order of the devices (and which one of them owns the link) is undefined.
  
  Symlink names must never conflict with the kernels default device node names, as that would result in unpredictable behavior.

**OWNER, GROUP, MODE**
: The permissions for the device node. Every specified value overwrites the compiled-in default value.

**ATTR{** *key* **}**
: The value that should be written to a sysfs attribute of the event device.

**ENV{** *key* **}**
: Set a device property value. Property names with a leading '.' are not stored in the database or exported to external tool or events.

**RUN**
: 
  Add a program to the list of programs to be executed for a specific device. This can only be used for very short running tasks. Running an event process for a long period of time may block all further events for this or a dependent device. Long running tasks need to be immediately detached from the event process itself. If the option **RUN{** *fail_event_on_error* **}** is specified, and the executed program returns non-zero, the event will be marked as failed for a possible later handling.
  
  If the specified string starts with **socket:** *path* , all current event values will be passed to the specified socket, as a message in the same format the kernel sends an uevent. If the first character of the specified path is an @ character, an abstract namespace socket is used, instead of an existing socket file.

**LABEL**
: Named label where a GOTO can jump to.

**GOTO**
: Jumps to the next LABEL with a matching name

**IMPORT{** *type* **}**
: 
  Import a set of variables as device properties, depending on *type* :
  
  **program**
: Execute an external program specified as the assigned value and import its output, which must be in environment key format.
: **file**
: Import a text file specified as the assigned value, which must be in environment key format.
: **db**
: Import a single property specified as the assigned value from the current device database. This works only if the database is already populated by an earlier event.
: **cmdline**
: Import a single property from the kernel commandline. For simple flags the value of the property will be set to '1'.
: **parent**
: Import the stored keys from the parent device by reading the database entry of the parent device. The value assigned to **IMPORT{parent}** is used as a filter of key names to import (with the same shell-style pattern matching used for comparisons).
: If no option is given, udev will choose between **program** and **file** based on the executable bit of the file permissions.

**WAIT_FOR**
: Wait for a file to become available.

**OPTIONS**
: 
  Rule and device options:
  
  **ignore_device**
: Ignore this event completely.
: **ignore_remove**
: Do not remove the device node when the device goes away. This may be useful as a workaround for broken device drivers.
: **link_priority=** *value*
: Specify the priority of the created symlinks. Devices with higher priorities overwrite existing symlinks of other devices. The default is 0.
: **all_partitions**
: Create the device nodes for all available partitions of a block device. This may be useful for removable media devices where media changes are not detected.
: **event_timeout=**
: Number of seconds an event will wait for operations to finish, before it will terminate itself.
: **string_escape=** *none|replace*
: Usually control and other possibly unsafe characters are replaced in strings used for device naming. The mode of replacement can be specified with this option.
: **watch**
: Watch the device node with inotify, when closed after being opened for writing, a change uevent will be synthesised.
: **nowatch**
: Disable the watching of a device node with inotify.

The **NAME** , **SYMLINK** , **PROGRAM** , **OWNER** , **GROUP** , **MODE** and **RUN** fields support simple printf-like string substitutions. The **RUN** format chars gets applied after all rules have been processed, right before the program is executed. It allows the use of device properties set by earlier matching rules. For all other fields, substitutions are applied while the individual rule is being processed. The available substitutions are:

**$kernel** , **%k**
: The kernel name for this device.

**$number** , **%n**
: The kernel number for this device. For example, 'sda3' has kernel number of '3'

**$devpath** , **%p**
: The devpath of the device.

**$id** , **%b**
: The name of the device matched while searching the devpath upwards for **SUBSYSTEMS** , **KERNELS** , **DRIVERS** and **ATTRS** .

**$driver**
: The driver name of the device matched while searching the devpath upwards for **SUBSYSTEMS** , **KERNELS** , **DRIVERS** and **ATTRS** .

**$attr{** *file* **}** , **%s{** *file* **}**
: The value of a sysfs attribute found at the device, where all keys of the rule have matched. If the matching device does not have such an attribute, follow the chain of parent devices and use the value of the first attribute that matches. If the attribute is a symlink, the last element of the symlink target is returned as the value.

**$env{** *key* **}** , **%E{** *key* **}**
: A device property value.

**$major** , **%M**
: The kernel major number for the device.

**$minor** , **%m**
: The kernel minor number for the device.

**$result** , **%c**
: The string returned by the external program requested with PROGRAM. A single part of the string, separated by a space character may be selected by specifying the part number as an attribute: **%c{N}** . If the number is followed by the '+' char this part plus all remaining parts of the result string are substituted: **%c{N+}**

**$parent** , **%P**
: The node name of the parent device.

**$name**
: The current name of the device node. If not changed by a rule, it is the name of the kernel device.

**$links**
: The current list of symlinks, separated by a space character. The value is only set if an earlier rule assigned a value, or during a remove events.

**$root** , **%r**
: The udev_root value.

**$sys** , **%S**
: The sysfs mount point.

**$tempnode** , **%N**
: The name of a created temporary device node to provide access to the device from a external program before the real node is created.

**%%**
: The '%' character itself.

**$$**
: The '$' character itself.

## Author

Written by Greg Kroah-Hartman [greg@kroah.com](mailto:greg@kroah.com) and Kay Sievers [kay.sievers@vrfy.org](mailto:kay.sievers@vrfy.org). With much help from Dan Stekloff and many others.

## See Also

**[udevd](https://linux.die.net/man/8/udevd)** (8), **[udevadm](https://linux.die.net/man/8/udevadm)** (8)

## Referenced By

**[aoe-mkdevs](https://linux.die.net/man/8/aoe-mkdevs)** (8), **[aoe-mkshelf](https://linux.die.net/man/8/aoe-mkshelf)** (8), **[aoe-stat](https://linux.die.net/man/8/aoe-stat)** (8), **[ata_id](https://linux.die.net/man/8/ata_id)** (8), **[btkbdd](https://linux.die.net/man/8/btkbdd)** (8), **[edd_id](https://linux.die.net/man/8/edd_id)** (8), **[hald](https://linux.die.net/man/8/hald)** (8), **[lvs](https://linux.die.net/man/8/lvs)** (8), **[modprobe](https://linux.die.net/man/8/modprobe)** (8), **[nameif](https://linux.die.net/man/8/nameif)** (8), **[pvs](https://linux.die.net/man/8/pvs)** (8), **[scsi_id](https://linux.die.net/man/8/scsi_id)** (8), **[udevinfo](https://linux.die.net/man/8/udevinfo)** (8), **[udevmonitor](https://linux.die.net/man/8/udevmonitor)** (8), **[udevsettle](https://linux.die.net/man/8/udevsettle)** (8), **[udevtest](https://linux.die.net/man/8/udevtest)** (8), **[udevtrigger](https://linux.die.net/man/8/udevtrigger)** (8), **[udisks](https://linux.die.net/man/7/udisks)** (7), **[vgs](https://linux.die.net/man/8/vgs)** (8), **[vol_id](https://linux.die.net/man/8/vol_id)** (8), **[wdaemon](https://linux.die.net/man/1/wdaemon)** (1)