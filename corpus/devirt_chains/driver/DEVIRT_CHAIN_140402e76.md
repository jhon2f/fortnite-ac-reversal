# Devirtualized pseudocode — chain driver_140402e76

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402e76` |
| seed | `0xf148ac3864342cff` |
| insns_emulated | `4000` |
| expected_insns | `1038` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e20ee417b3e9a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2210 |
| raw mem_writes | 5743 |
| stmts after lifting | 7953 |
| constant-only writes before fold | 5684 |
| constant-only writes after fold  | 5684 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 4984 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e20ee417b3dda7
   rcx = 0xa991e937b476d3ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc3e20ee417b3e9a9
```

## CSE common sub-expressions

```
    t1 = (v2841 + v2794)
    t2 = (v2794 - v2837)
    t3 = (v2856 + v2830)
    t4 = (v2872 + v2864)
    t5 = (v2886 ^ v2882)
    t6 = (v2888 * v2882)
    t7 = (v2899 >> 0x3c)
    t8 = (v2936 >> 0x2)
    t9 = zext<?>(v2947)
   t10 = (v2940 >> (zext<64>(extract<7:0>(v2901)) & 0x3f))
   t11 = (v2950 ^ v2895)
   t12 = (v2966 ^ v2964)
   t13 = (v2968 * v2964)
   t14 = (v2979 >> 0x3c)
   t15 = (v2988 >> 0x2)
   t16 = zext<?>(v2999)
   t17 = (v2992 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
   t18 = (v2957 * v2882)
   t19 = (v3002 ^ v2975)
   t20 = (v3013 * v2964)
   t21 = (v3009 ^ v3020)
   t22 = (v3033 ^ v3031)
   t23 = (v3046 * v3031)
   t24 = (v3057 >> 0x3c)
   t25 = (v3066 >> 0x2)
   t26 = zext<?>(v3077)
   t27 = (v3070 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
   t28 = (v3087 ^ v3024)
   t29 = (v3080 ^ v3053)
   t30 = (v3096 * v3031)
   t31 = (v3103 ^ v3020)
   t32 = (v3116 ^ v3114)
   t33 = (v3118 * v3114)
   t34 = (v3129 >> 0x3c)
   t35 = (v3138 >> 0x2)
   t36 = zext<?>(v3149)
   t37 = (v3142 >> (zext<64>(extract<7:0>(v3131)) & 0x3f))
   t38 = (v3159 ^ v3107)
   t39 = (v3152 ^ v3125)
   t40 = (v3168 * v3114)
   t41 = (v3183 - v2848)
   t42 = (v3179 ^ v3020)
   t43 = (v3200 ^ v3193)
   t44 = concat(0x0, ((v3207 == 1) ? 0x1 : 0x0))
   t45 = (v3161 | v3089)
   t46 = concat(0x0, ((v3236 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3251)
   t48 = (v3185 + v3270)
   t49 = (v3272 * v3252)
   t50 = (v3185 + v3416)
   t51 = (v3420 - v3274)
   t52 = (v3560 + v3185)
   t53 = (v3582 - v3274)
   t54 = (v3590 + v2848)
   t55 = (v3592 - v3430)
   t56 = (v3600 + v3430)
   t57 = (v3678 * v3686)
   t58 = (v3701 - v3688)
   t59 = (v3717 + v3709)
   t60 = (v3737 - v3755)
   t61 = (v3759 - v3688)
   t62 = (v3745 + v3688)
   t63 = (v3775 + v3755)
   t64 = (v3895 ^ v3891)
   t65 = (v3897 * v3891)
   t66 = (v3908 >> 0x3c)
   t67 = (v3917 >> 0x2)
   t68 = zext<?>(v3928)
   t69 = (v3921 >> (zext<64>(extract<7:0>(v3910)) & 0x3f))
   t70 = (v3931 ^ v3904)
   t71 = (v3938 * v3891)
   t72 = (v3951 ^ v3949)
   t73 = (v3953 * v3949)
   t74 = (v3964 >> 0x3c)
   t75 = (v3973 >> 0x2)
   t76 = zext<?>(v3984)
   t77 = (v3977 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t78 = (v3987 ^ v3960)
   t79 = (v4005 ^ v4003)
   t80 = (v4007 * v4003)
   t81 = (v4018 >> 0x3c)
   t82 = (v4027 >> 0x2)
   t83 = zext<?>(v4038)
   t84 = (v4031 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t85 = (v4001 * v3949)
   t86 = (v4041 ^ v4014)
   t87 = (v4052 * v4003)
   t88 = (v4059 ^ v3945)
   t89 = (v4072 ^ v4070)
   t90 = (v4074 * v4070)
   t91 = (v4085 >> 0x3c)
   t92 = (v4094 >> 0x2)
   t93 = zext<?>(v4105)
   t94 = (v4098 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t95 = (v4115 ^ v4063)
   t96 = (v4108 ^ v4081)
   t97 = (v4137 * v4070)
   t98 = (v4144 ^ v3945)
   t99 = (v4155 ^ v4148)
  t100 = (v4048 ^ v3945)
  t101 = (v4193 + v4175)
  t102 = (v4157 | v4124)
  t103 = concat(0x0, ((v4215 == 1) ? 0x1 : 0x0))
  t104 = (v4221 ^ v4219)
  t105 = (v4223 * v4219)
  t106 = (v4234 >> 0x3c)
  t107 = (v4243 >> 0x2)
  t108 = zext<?>(v4254)
  t109 = (v4247 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
  t110 = (v4257 ^ v4230)
  t111 = (v4264 * v4219)
  t112 = (v4271 ^ v3945)
  t113 = (v4282 ^ v4275)
  t114 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4306)
  t116 = (v3893 ^ v4327)
  t117 = (v4329 * v4327)
  t118 = (v4340 >> 0x3c)
  t119 = (v4349 >> 0x2)
  t120 = zext<?>(v4360)
  t121 = (v4353 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t122 = (v4363 ^ v4336)
  t123 = (v4370 * v4327)
  t124 = (v4377 ^ v3020)
  t125 = (v4195 * v4314)
  t126 = (v4403 - v4399)
  t127 = (v4413 + v4405)
  t128 = (v4415 * v3686)
  t129 = (v4423 + v4399)
  t130 = (v4439 ^ v4435)
  t131 = (v4441 * v4435)
  t132 = (v4452 >> 0x3c)
  t133 = (v4480 >> 0x20)
  t134 = zext<?>(v4491)
  t135 = (v4484 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
  t136 = (v4494 ^ v4448)
  t137 = (v4510 ^ v4508)
  t138 = (v4514 * v4508)
  t139 = (v4525 >> 0x3c)
  t140 = (v4534 >> 0x20)
  t141 = zext<?>(v4545)
  t142 = (v4538 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
  t143 = (v4501 * v4435)
  t144 = (v4548 ^ v4521)
  t145 = (v4559 * v4508)
  t146 = (v4590 - v4427)
  t147 = (v4566 ^ v4555)
  t148 = concat(0x0, ((v4626 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v4630)
  t150 = (v4642 ^ v4640)
  t151 = (v4644 * v4640)
  t152 = (v4655 >> 0x3c)
  t153 = (v4664 >> 0x20)
  t154 = zext<?>(v4675)
  t155 = (v4668 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
  t156 = (v4678 ^ v4651)
  t157 = (v4685 * v4640)
  t158 = zext<?>(v4698)
  t159 = (v4692 ^ v4555)
  t160 = concat(0x0, ((v4728 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v4732)
  t162 = (v4744 ^ v4742)
  t163 = (v4746 * v4742)
  t164 = (v4757 >> 0x3c)
  t165 = (v4766 >> 0x20)
  t166 = zext<?>(v4777)
  t167 = (v4770 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
  t168 = (v4780 ^ v4753)
  t169 = (v4787 * v4742)
  t170 = (v4794 ^ v4555)
  t171 = concat(0x0, ((v4813 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v4834)
  t173 = zext<?>(v4842)
  t174 = (v4865 ^ v4863)
  t175 = (v4867 * v4863)
  t176 = (v4878 >> 0x3c)
  t177 = (v4887 >> 0x20)
  t178 = zext<?>(v4898)
  t179 = (v4891 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
  t180 = (v4901 ^ v4874)
  t181 = (v4908 * v4863)
  t182 = (v4915 ^ v4555)
  t183 = (v4937 - v4427)
  t184 = (v4939 - v4600)
  t185 = (v4966 + v4958)
  t186 = (v4968 * v4850)
  t187 = (v4976 + v4600)
  t188 = (v5002 + v4427)
  t189 = (v5040 - v5021)
  t190 = (v5813 - v5021)
  t191 = (v5831 + v5823)
  t192 = (v5845 ^ v5841)
  t193 = (v5847 * v5841)
  t194 = (v5858 >> 0x3c)
  t195 = (v5867 >> 0x22)
  t196 = zext<?>(v5878)
  t197 = (v5871 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t198 = (v5881 ^ v5854)
  t199 = (v5888 * v5841)
  t200 = (v5901 ^ v5899)
  t201 = (v5903 * v5899)
  t202 = (v5914 >> 0x3c)
  t203 = (v5923 >> 0x22)
  t204 = zext<?>(v5934)
  t205 = (v5927 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
  t206 = (v5937 ^ v5910)
  t207 = (v5944 * v5899)
  t208 = (v5951 ^ v5895)
  t209 = concat(0x0, ((v5981 == 1) ? 0x1 : 0x0))
  t210 = (v5987 ^ v5985)
  t211 = (v5989 * v5985)
  t212 = (v6000 >> 0x3c)
  t213 = (v6009 >> 0x22)
  t214 = zext<?>(v6020)
  t215 = (v6013 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
  t216 = (v6023 ^ v5996)
  t217 = (v6047 * v5985)
  t218 = (v6054 ^ v5895)
  t219 = concat(0x0, ((v6087 == 1) ? 0x1 : 0x0))
  t220 = (v6093 ^ v6091)
  t221 = (v6095 * v6091)
  t222 = (v6106 >> 0x3c)
  t223 = (v6115 >> 0x22)
  t224 = zext<?>(v6126)
  t225 = (v6119 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t226 = (v6129 ^ v6102)
  t227 = (v6136 * v6091)
  t228 = (v6143 ^ v5895)
  t229 = concat(0x0, ((v6169 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6173)
  t231 = (v5843 ^ v6188)
  t232 = (v6190 * v6188)
  t233 = (v6201 >> 0x3c)
  t234 = (v6210 >> 0x22)
  t235 = zext<?>(v6221)
  t236 = (v6214 >> (zext<64>(extract<7:0>(v6203)) & 0x3f))
  t237 = (v6224 ^ v6197)
  t238 = (v6231 * v6188)
  t239 = (v6238 ^ v5895)
  t240 = (v6242 - v4427)
  t241 = (v6249 - v4600)
  t242 = (v6257 - v4976)
  t243 = (v6289 + v6281)
  t244 = (v4427 + v3310)
  t245 = (v6299 + v5002)
  t246 = (v6331 + v6323)
  t247 = (v6370 * v6366)
  t248 = (v6372 + v2884)
  t249 = (v6384 * v6368)
  t250 = (v6394 | v6396)
  t251 = (v6418 | v3202)
  t252 = concat(0x0, ((v6425 == 0) ? 0x1 : 0x0))
  t253 = (v6429 | v4117)
  t254 = (v6431 | v4157)
  t255 = concat(0x0, ((v6450 == 0) ? 0x1 : 0x0))
  t256 = zext<?>(v6454)
  t257 = concat(extract<63:8>(v6455), (((v6450 == 0) ? 0x1 : 0x0) & ((v6425 == 0) ? 0x1 : 0x0)))
  t258 = zext<?>(v6465)
  t259 = (v6466 | v6405)
  t260 = (v6468 * v6376)
  t261 = (v6479 * v6390)
  t262 = (v6481 - v6475)
  t263 = (v6507 * v6390)
  t264 = (v6513 * v6390)
  t265 = (v6386 + v6499)
  t266 = (v6509 - v6499)
  t267 = (v6520 - v6499)
  t268 = (v6452 | v6614)
  t269 = -(v6756)
  t270 = (v6800 * v6802)
  t271 = (v6808 + v6804)
  t272 = (v6810 * v6614)
  t273 = (v6804 - v6820)
  t274 = (v6843 + v6835)
  t275 = (v6835 - v6853)
  t276 = (v6868 + v6876)
  t277 = (v6878 * v6713)
  t278 = (v6868 - v6880)
  t279 = (v6903 + v6895)
  t280 = (v6876 + v6928)
  t281 = (v6956 + v6948)
  t282 = (v7017 + v4175)
  t283 = zext<?>(v7047)
  t284 = zext<?>(v7056)
  t285 = zext<?>(v7061)
  t286 = (v7025 >> 0x20)
  t287 = zext<?>(v7079)
  t288 = zext<?>(v7088)
  t289 = (v6818 | v6802)
  t290 = (v7093 * v7037)
  t291 = (v7106 - v7100)
  t292 = (v7116 * v7124)
  t293 = (v7182 * v7173)
  t294 = (v7188 + v7184)
  t295 = (v7190 * v3377)
  t296 = (v7037 - v7100)
  t297 = (v7232 + v7126)
  t298 = (v7234 - v7126)
  t299 = zext<?>(v7283)
  t300 = zext<?>(v7286)
  t301 = zext<?>(v7294)
  t302 = zext<?>(v7297)
  t303 = zext<?>(v7305)
  t304 = zext<?>(v7315)
  t305 = zext<?>(v7324)
  t306 = zext<?>(v7329)
  t307 = zext<?>(v7361)
  t308 = zext<?>(v7378)
  t309 = zext<?>(v7395)
  t310 = zext<?>(v7423)
  t311 = zext<?>(v7434)
  t312 = zext<?>(v7443)
  t313 = zext<?>(v7448)
  t314 = zext<?>(v7464)
  t315 = zext<?>(v7479)
  t316 = zext<?>(v7496)
  t317 = zext<?>(v7524)
  t318 = zext<?>(v7529)
  t319 = zext<?>(v7542)
  t320 = zext<?>(v7555)
  t321 = zext<?>(v7571)
  t322 = zext<?>(v7576)
  t323 = zext<?>(v7589)
  t324 = zext<?>(v7602)
  t325 = zext<?>(v7618)
  t326 = zext<?>(v7623)
  t327 = zext<?>(v7636)
  t328 = zext<?>(v7649)
  t329 = (v7667 + v4919)
  t330 = zext<?>(v7703)
  t331 = zext<?>(v7706)
  t332 = zext<?>(v7713)
  t333 = zext<?>(v7722)
  t334 = zext<?>(v7737)
  t335 = (v7755 + v4381)
  t336 = (v7675 >> 0x20)
  t337 = zext<?>(v7778)
  t338 = zext<?>(v7787)
  t339 = zext<?>(v7792)
  t340 = zext<?>(v7808)
  t341 = (v7763 >> 0x20)
  t342 = (v7850 * v4307)
  t343 = (v7852 + v3351)
  t344 = (v7856 + v6820)
  t345 = (v7864 + v6853)
  t346 = (v7872 + v6880)
  t347 = (v7904 + v6345)
  t348 = (v7920 + v7912)
  t349 = (v8108 * v8106)
  t350 = (v8114 >> 0x20)
  t351 = (v8123 >> 0x3c)
  t352 = (v8132 >> (zext<64>(extract<7:0>(v8125)) & 0x3f))
  t353 = concat(extract<63:8>(v8164), 0x0)
  t354 = (v9057 - v9055)
  t355 = (v9069 + v9059)
  t356 = (v9084 + v9076)
  t357 = zext<?>(v9114)
  t358 = concat(extract<63:8>(v9115), 0x0)
  t359 = -(v9124)
  t360 = (v9139 - v9107)
  t361 = (v9168 + v9158)
  t362 = (v9192 + v9158)
  t363 = (v9222 * v9207)
  t364 = (v9199 + v9229)
  t365 = (v9249 + v9241)
  t366 = (v9107 + v9126)
  t367 = (v9289 + v9059)
  t368 = (v9304 + v9296)
  t369 = (v9316 + v9059)
  t370 = (v9323 - v9344)
  t371 = (v9356 + v9348)
  t372 = (v9229 - v9055)
  t373 = (v9393 + v9366)
  t374 = (v9400 - v9344)
  t375 = (v9344 + v9055)
  t376 = (v9449 + v9441)
  t377 = (v11345 ^ v11341)
  t378 = (v11347 * v11341)
  t379 = (v11358 >> 0x3c)
  t380 = (v11384 >> 0xc)
  t381 = zext<?>(v11395)
  t382 = (v11388 >> (zext<64>(extract<7:0>(v11360)) & 0x3f))
  t383 = (v11398 ^ v11354)
  t384 = (v11405 * v11341)
  t385 = (v11418 ^ v11416)
  t386 = (v11422 * v11416)
  t387 = (v11433 >> 0x3c)
  t388 = (v11442 >> 0xc)
  t389 = zext<?>(v11453)
  t390 = (v11446 >> (zext<64>(extract<7:0>(v11435)) & 0x3f))
  t391 = (v11456 ^ v11429)
  t392 = (v11463 * v11416)
  t393 = (v11470 ^ v11412)
  t394 = (v11481 ^ v11474)
  t395 = (v11492 ^ v11490)
  t396 = (v11494 * v11490)
  t397 = (v11505 >> 0x3c)
  t398 = (v11514 >> 0xc)
  t399 = zext<?>(v11525)
  t400 = (v11518 >> (zext<64>(extract<7:0>(v11507)) & 0x3f))
  t401 = (v11528 ^ v11501)
  t402 = (v11535 * v11490)
  t403 = (v11542 ^ v11412)
  t404 = (v11553 ^ v11546)
  t405 = (v11555 | v11483)
  t406 = concat(0x69fcc87b46307e, ((v11607 == 1) ? 0x1 : 0x0))
  t407 = (v11613 ^ v11611)
  t408 = (v11615 * v11611)
  t409 = (v11626 >> 0x3c)
  t410 = (v11635 >> 0xc)
  t411 = zext<?>(v11646)
  t412 = (v11639 >> (zext<64>(extract<7:0>(v11628)) & 0x3f))
  t413 = (v11649 ^ v11622)
  t414 = (v11663 * v11611)
  t415 = (v11670 ^ v11412)
  t416 = concat(0x0, ((v11696 == 1) ? 0x1 : 0x0))
  t417 = (v11704 ^ v11702)
  t418 = (v11706 * v11702)
  t419 = (v11717 >> 0x3c)
  t420 = (v11726 >> 0xc)
  t421 = zext<?>(v11737)
  t422 = (v11730 >> (zext<64>(extract<7:0>(v11719)) & 0x3f))
  t423 = (v11740 ^ v11713)
  t424 = (v11767 * v11702)
  t425 = (v11774 ^ v11412)
  t426 = (v11796 - v11333)
  t427 = (v11827 + v11806)
  t428 = (v12392 * v12394)
  t429 = (v12400 * v12394)
  t430 = (v12609 - v12602)
  t431 = (v12619 + v12611)
  t432 = concat(extract<63:8>(v12611), 0x1)
  t433 = concat(extract<63:8>(v12611), 0x95)
  t434 = (v12654 + v12621)
  t435 = -(v12670)
  t436 = (v12672 & v12680)
  t437 = (v12691 - v12668)
  t438 = (v12693 & v12680)
  t439 = (v12689 >> 0x26)
  t440 = (v12736 >> 0x26)
  t441 = zext<?>(v12753)
  t442 = zext<?>(v12770)
  t443 = zext<?>(v12779)
  t444 = (v12780 << 0x26)
  t445 = (v12788 | v12701)
  t446 = (v12804 & v12802)
  t447 = (v12815 * v12813)
  t448 = extract<127:64>((zext<?>(v12815) * 0x5e57a42bd))
  t449 = (v12806 * 0xd6bf94d)
  t450 = (v12828 >> 0x1c)
  t451 = (v12837 << 0x24)
  t452 = (v12839 + v12817)
  t453 = ((v12830 + v12822) + zext<?>(v12848))
  t454 = (v12864 & v12862)
  t455 = (v12795 >> 0x24)
  t456 = (v12873 * 0xd6bf94d)
  t457 = (v12873 * v12813)
  t458 = (v12888 >> 0x1c)
  t459 = (v12897 << 0x24)
  t460 = (v12899 + v12846)
  t461 = ((v12890 + v12854) + zext<?>(v12908))
  t462 = (v12824 >> 0x24)
  t463 = (v12922 + v12880)
  t464 = (v12884 >> 0x24)
  t465 = (v12937 + v12929)
  t466 = (v12914 & v12952)
  t467 = (v12969 - (v12822 + zext<?>(v12963)))
  t468 = concat(extract<63:8>(v12971), ((v12973 == 1) ? 0x1 : 0x0))
  t469 = (v12989 - (v12866 + zext<?>(v12983)))
  t470 = zext<?>(v13000)
  t471 = ((v13001 + v12944) + zext<?>(v12993))
  t472 = (v13003 << 0x8)
  t473 = (v13011 | v12954)
  t474 = concat(extract<63:8>(v12991), 0x7)
  t475 = (v13018 >> 0x7)
  t476 = (v13034 * v10249)
  t477 = (v12621 - v12664)
  t478 = (v13027 + v13040)
  t479 = (v13036 + v13040)
  t480 = (v12602 + v9034)
  t481 = (v13064 + v12664)
  t482 = (v13102 + v13094)
  t483 = (v13148 * v13150)
  t484 = (v13190 * v13192)
  t485 = (v13223 - v13221)
  t486 = (v13237 * v13221)
  t487 = (v14036 * v14038)
  t488 = concat(extract<63:8>(v14038), 0x7)
  t489 = concat(extract<63:8>(v14050), 0x94)
  t490 = concat(extract<63:8>(v14050), 0x95)
  t491 = (v14204 * v14206)
  t492 = (v14350 * v14352)
  t493 = (v14583 - v14581)
  t494 = (v14812 + v14585)
  t495 = extract<63:56>(v2048)
  t496 = extract<55:48>(v2048)
  t497 = extract<47:40>(v2048)
  t498 = extract<39:32>(v2048)
  t499 = extract<31:24>(v2048)
  t500 = extract<23:16>(v2048)
  t501 = extract<15:8>(v2048)
  t502 = extract<63:56>(v2050)
  t503 = extract<55:48>(v2050)
  t504 = extract<47:40>(v2050)
  t505 = extract<39:32>(v2050)
  t506 = extract<31:24>(v2050)
  t507 = extract<23:16>(v2050)
  t508 = extract<15:8>(v2050)
  t509 = extract<63:56>(v2054)
  t510 = extract<55:48>(v2054)
  t511 = extract<47:40>(v2054)
  t512 = extract<39:32>(v2054)
  t513 = extract<31:24>(v2054)
  t514 = extract<23:16>(v2054)
  t515 = extract<15:8>(v2054)
  t516 = extract<63:56>(v2058)
  t517 = extract<55:48>(v2058)
  t518 = extract<47:40>(v2058)
  t519 = extract<39:32>(v2058)
  t520 = extract<31:24>(v2058)
  t521 = extract<23:16>(v2058)
  t522 = extract<15:8>(v2058)
  t523 = extract<63:56>(v2056)
  t524 = extract<55:48>(v2056)
  t525 = extract<47:40>(v2056)
  t526 = extract<39:32>(v2056)
  t527 = extract<31:24>(v2056)
  t528 = extract<23:16>(v2056)
  t529 = extract<15:8>(v2056)
  t530 = extract<63:56>(v2051)
  t531 = extract<55:48>(v2051)
  t532 = extract<47:40>(v2051)
  t533 = extract<39:32>(v2051)
  t534 = extract<31:24>(v2051)
  t535 = extract<23:16>(v2051)
  t536 = extract<15:8>(v2051)
  t537 = extract<63:56>(v2053)
  t538 = extract<55:48>(v2053)
  t539 = extract<47:40>(v2053)
  t540 = extract<39:32>(v2053)
  t541 = extract<31:24>(v2053)
  t542 = extract<23:16>(v2053)
  t543 = extract<15:8>(v2053)
  t544 = extract<63:56>(v2055)
  t545 = extract<55:48>(v2055)
  t546 = extract<47:40>(v2055)
  t547 = extract<39:32>(v2055)
  t548 = extract<31:24>(v2055)
  t549 = extract<23:16>(v2055)
  t550 = extract<15:8>(v2055)
  t551 = extract<63:56>(v2057)
  t552 = extract<55:48>(v2057)
  t553 = extract<47:40>(v2057)
  t554 = extract<39:32>(v2057)
  t555 = extract<31:24>(v2057)
  t556 = extract<23:16>(v2057)
  t557 = extract<15:8>(v2057)
  t558 = extract<63:56>(v2403)
  t559 = extract<55:48>(v2403)
  t560 = extract<47:40>(v2403)
  t561 = extract<39:32>(v2403)
  t562 = extract<31:24>(v2403)
  t563 = extract<23:16>(v2403)
  t564 = extract<15:8>(v2403)
  t565 = extract<63:56>(v2059)
  t566 = extract<55:48>(v2059)
  t567 = extract<47:40>(v2059)
  t568 = extract<39:32>(v2059)
  t569 = extract<31:24>(v2059)
  t570 = extract<23:16>(v2059)
  t571 = extract<15:8>(v2059)
  t572 = extract<63:56>(v2049)
  t573 = extract<55:48>(v2049)
  t574 = extract<47:40>(v2049)
  t575 = extract<39:32>(v2049)
  t576 = extract<31:24>(v2049)
  t577 = extract<23:16>(v2049)
  t578 = extract<15:8>(v2049)
  t579 = extract<31:0>(v2901)
  t580 = extract<31:0>(v2981)
  t581 = extract<63:56>(v2884)
  t582 = extract<55:48>(v2884)
  t583 = extract<47:40>(v2884)
  t584 = extract<39:32>(v2884)
  t585 = extract<31:24>(v2884)
  t586 = extract<23:16>(v2884)
  t587 = extract<15:8>(v2884)
  t588 = extract<31:0>(v3059)
  t589 = extract<31:0>(v3131)
  t590 = extract<63:56>(v3202)
  t591 = extract<55:48>(v3202)
  t592 = extract<47:40>(v3202)
  t593 = extract<39:32>(v3202)
  t594 = extract<31:24>(v3202)
  t595 = extract<23:16>(v3202)
  t596 = extract<15:8>(v3202)
  t597 = extract<63:56>(v3231)
  t598 = extract<55:48>(v3231)
  t599 = extract<47:40>(v3231)
  t600 = extract<39:32>(v3231)
  t601 = extract<31:24>(v3231)
  t602 = extract<23:16>(v3231)
  t603 = extract<15:8>(v3231)
  t604 = (extract<31:0>(v3222) & extract<31:0>(v3249))
  t605 = extract<63:56>(v3252)
  t606 = extract<55:48>(v3252)
  t607 = extract<47:40>(v3252)
  t608 = extract<39:32>(v3252)
  t609 = extract<31:24>(v3251)
  t610 = extract<23:16>(v3251)
  t611 = extract<15:8>(v3251)
  t612 = extract<63:56>(v3323)
  t613 = extract<55:48>(v3323)
  t614 = extract<47:40>(v3323)
  t615 = extract<39:32>(v3323)
  t616 = extract<31:24>(v3323)
  t617 = extract<23:16>(v3323)
  t618 = extract<15:8>(v3323)
  t619 = extract<63:56>(v3336)
  t620 = extract<55:48>(v3336)
  t621 = extract<47:40>(v3336)
  t622 = extract<39:32>(v3336)
  t623 = extract<31:24>(v3336)
  t624 = extract<23:16>(v3336)
  t625 = extract<15:8>(v3336)
  t626 = extract<63:56>(v3377)
  t627 = extract<55:48>(v3377)
  t628 = extract<47:40>(v3377)
  t629 = extract<39:32>(v3377)
  t630 = extract<31:24>(v3377)
  t631 = extract<23:16>(v3377)
  t632 = extract<15:8>(v3377)
  t633 = extract<63:56>(v3390)
  t634 = extract<55:48>(v3390)
  t635 = extract<47:40>(v3390)
  t636 = extract<39:32>(v3390)
  t637 = extract<31:24>(v3390)
  t638 = extract<23:16>(v3390)
  t639 = extract<15:8>(v3390)
  t640 = extract<63:56>(v3403)
  t641 = extract<55:48>(v3403)
  t642 = extract<47:40>(v3403)
  t643 = extract<39:32>(v3403)
  t644 = extract<31:24>(v3403)
  t645 = extract<23:16>(v3403)
  t646 = extract<15:8>(v3403)
  t647 = extract<63:56>(v3630)
  t648 = extract<55:48>(v3630)
  t649 = extract<47:40>(v3630)
  t650 = extract<39:32>(v3630)
  t651 = extract<31:24>(v3630)
  t652 = extract<23:16>(v3630)
  t653 = extract<15:8>(v3630)
  t654 = extract<63:56>(v3795)
  t655 = extract<55:48>(v3795)
  t656 = extract<47:40>(v3795)
  t657 = extract<39:32>(v3795)
  t658 = extract<31:24>(v3795)
  t659 = extract<23:16>(v3795)
  t660 = extract<15:8>(v3795)
  t661 = extract<31:0>(v3910)
  t662 = extract<31:0>(v3966)
  t663 = extract<31:0>(v4020)
  t664 = extract<31:0>(v4087)
  t665 = extract<63:56>(v4117)
  t666 = extract<55:48>(v4117)
  t667 = extract<47:40>(v4117)
  t668 = extract<39:32>(v4117)
  t669 = extract<31:24>(v4117)
  t670 = extract<23:16>(v4117)
  t671 = extract<15:8>(v4117)
  t672 = extract<63:56>(v4157)
  t673 = extract<55:48>(v4157)
  t674 = extract<47:40>(v4157)
  t675 = extract<39:32>(v4157)
  t676 = extract<31:24>(v4157)
  t677 = extract<23:16>(v4157)
  t678 = extract<15:8>(v4157)
  t679 = extract<63:56>(v4175)
  t680 = extract<55:48>(v4175)
  t681 = extract<47:40>(v4175)
  t682 = extract<39:32>(v4175)
  t683 = extract<31:24>(v4175)
  t684 = extract<23:16>(v4175)
  t685 = extract<15:8>(v4175)
  t686 = extract<31:0>(v4236)
  t687 = extract<63:56>(v4284)
  t688 = extract<55:48>(v4284)
  t689 = extract<47:40>(v4284)
  t690 = extract<39:32>(v4284)
  t691 = extract<31:24>(v4284)
  t692 = extract<23:16>(v4284)
  t693 = extract<15:8>(v4284)
  t694 = (extract<31:0>(v4304) & extract<31:0>(v4217))
  t695 = extract<63:56>(v4307)
  t696 = extract<55:48>(v4307)
  t697 = extract<47:40>(v4307)
  t698 = extract<39:32>(v4307)
  t699 = extract<31:24>(v4306)
  t700 = extract<23:16>(v4306)
  t701 = extract<15:8>(v4306)
  t702 = extract<31:0>(v4342)
  t703 = extract<63:56>(v4381)
  t704 = extract<55:48>(v4381)
  t705 = extract<47:40>(v4381)
  t706 = extract<39:32>(v4381)
  t707 = extract<31:24>(v4381)
  t708 = extract<23:16>(v4381)
  t709 = extract<15:8>(v4381)
  t710 = extract<31:0>(v4454)
  t711 = extract<31:0>(v4527)
  t712 = (v4604 - v4611)
  t713 = extract<31:0>(v4628)
  t714 = ((v4626 == 1) ? 0x1 : 0x0)
  t715 = extract<31:0>(v4657)
  t716 = (v4630 & 0x1)
  t717 = (v4706 - v4713)
  t718 = extract<31:0>(v4730)
  t719 = extract<31:0>(v4759)
  t720 = (v4798 - v4805)
  t721 = ((v4813 == 1) ? 0x1 : 0x0)
  t722 = extract<31:0>(v4823)
  t723 = (v4732 & extract<31:0>(v4823))
  t724 = (v4834 & v4698)
  t725 = extract<63:56>(v4843)
  t726 = extract<55:48>(v4843)
  t727 = extract<47:40>(v4843)
  t728 = extract<39:32>(v4843)
  t729 = extract<31:24>(v4842)
  t730 = extract<23:16>(v4842)
  t731 = extract<15:8>(v4842)
  t732 = extract<31:0>(v4880)
  t733 = extract<63:56>(v4919)
  t734 = extract<55:48>(v4919)
  t735 = extract<47:40>(v4919)
  t736 = extract<39:32>(v4919)
  t737 = extract<31:24>(v4919)
  t738 = extract<23:16>(v4919)
  t739 = extract<15:8>(v4919)
  t740 = extract<63:56>(v4600)
  t741 = extract<55:48>(v4600)
  t742 = extract<47:40>(v4600)
  t743 = extract<39:32>(v4600)
  t744 = extract<31:24>(v4600)
  t745 = extract<23:16>(v4600)
  t746 = extract<15:8>(v4600)
  t747 = extract<63:56>(v4976)
  t748 = extract<55:48>(v4976)
  t749 = extract<47:40>(v4976)
  t750 = extract<39:32>(v4976)
  t751 = extract<31:24>(v4976)
  t752 = extract<23:16>(v4976)
  t753 = extract<15:8>(v4976)
  t754 = extract<63:56>(v5002)
  t755 = extract<55:48>(v5002)
  t756 = extract<47:40>(v5002)
  t757 = extract<39:32>(v5002)
  t758 = extract<31:24>(v5002)
  t759 = extract<23:16>(v5002)
  t760 = extract<15:8>(v5002)
  t761 = extract<63:56>(v5021)
  t762 = extract<55:48>(v5021)
  t763 = extract<47:40>(v5021)
  t764 = extract<39:32>(v5021)
  t765 = extract<31:24>(v5021)
  t766 = extract<23:16>(v5021)
  t767 = extract<15:8>(v5021)
  t768 = extract<31:0>(v5860)
  t769 = extract<31:0>(v5916)
  t770 = (v5959 - v5966)
  t771 = extract<31:0>(v6002)
  t772 = (v6065 - v6072)
  t773 = extract<31:0>(v6108)
  t774 = (v6147 - v6154)
  t775 = (extract<31:0>(v6171) & extract<31:0>(v6089))
  t776 = extract<31:0>(v6203)
  t777 = extract<63:56>(v6345)
  t778 = extract<55:48>(v6345)
  t779 = extract<47:40>(v6345)
  t780 = extract<39:32>(v6345)
  t781 = extract<31:24>(v6345)
  t782 = extract<23:16>(v6345)
  t783 = extract<15:8>(v6345)
  t784 = extract<63:56>(v6398)
  t785 = extract<55:48>(v6398)
  t786 = extract<47:40>(v6398)
  t787 = extract<39:32>(v6398)
  t788 = extract<31:24>(v6398)
  t789 = extract<23:16>(v6398)
  t790 = extract<15:8>(v6398)
  t791 = extract<31:0>(v6452)
  t792 = (((v6450 == 0) ? 0x1 : 0x0) & ((v6425 == 0) ? 0x1 : 0x0))
  t793 = zext<?>(v6464)
  t794 = extract<63:56>(v6353)
  t795 = extract<55:48>(v6353)
  t796 = extract<47:40>(v6353)
  t797 = extract<39:32>(v6353)
  t798 = extract<31:24>(v6353)
  t799 = extract<23:16>(v6353)
  t800 = extract<15:8>(v6353)
  t801 = extract<63:56>(v6574)
  t802 = extract<55:48>(v6574)
  t803 = extract<47:40>(v6574)
  t804 = extract<39:32>(v6574)
  t805 = extract<31:24>(v6574)
  t806 = extract<23:16>(v6574)
  t807 = extract<15:8>(v6574)
  t808 = extract<63:56>(v6820)
  t809 = extract<55:48>(v6820)
  t810 = extract<47:40>(v6820)
  t811 = extract<39:32>(v6820)
  t812 = extract<31:24>(v6820)
  t813 = extract<23:16>(v6820)
  t814 = extract<15:8>(v6820)
  t815 = extract<63:56>(v6853)
  t816 = extract<55:48>(v6853)
  t817 = extract<47:40>(v6853)
  t818 = extract<39:32>(v6853)
  t819 = extract<31:24>(v6853)
  t820 = extract<23:16>(v6853)
  t821 = extract<15:8>(v6853)
  t822 = extract<63:56>(v6880)
  t823 = extract<55:48>(v6880)
  t824 = extract<47:40>(v6880)
  t825 = extract<39:32>(v6880)
  t826 = extract<31:24>(v6880)
  t827 = extract<23:16>(v6880)
  t828 = extract<15:8>(v6880)
  t829 = extract<63:56>(v6966)
  t830 = extract<55:48>(v6966)
  t831 = extract<47:40>(v6966)
  t832 = extract<39:32>(v6966)
  t833 = extract<31:24>(v6966)
  t834 = extract<23:16>(v6966)
  t835 = extract<15:8>(v6966)
  t836 = (0x25f754bf - extract<31:0>(v7025))
  t837 = (v7047 * v3251)
  t838 = (v7056 + extract<31:0>(v7025))
  t839 = (0x509f934b - extract<31:0>(v7070))
  t840 = (v7079 * v3251)
  t841 = extract<63:56>(v7198)
  t842 = extract<55:48>(v7198)
  t843 = extract<47:40>(v7198)
  t844 = extract<39:32>(v7198)
  t845 = extract<31:24>(v7198)
  t846 = extract<23:16>(v7198)
  t847 = extract<15:8>(v7198)
  t848 = extract<63:56>(v7213)
  t849 = extract<55:48>(v7213)
  t850 = extract<47:40>(v7213)
  t851 = extract<39:32>(v7213)
  t852 = extract<31:24>(v7213)
  t853 = extract<23:16>(v7213)
  t854 = extract<15:8>(v7213)
  t855 = extract<63:56>(v7262)
  t856 = extract<55:48>(v7262)
  t857 = extract<47:40>(v7262)
  t858 = extract<39:32>(v7262)
  t859 = extract<31:24>(v7262)
  t860 = extract<23:16>(v7262)
  t861 = extract<15:8>(v7262)
  t862 = (v7283 & 0x1)
  t863 = (v7294 & extract<31:0>(v4628))
  t864 = (v7297 & v7286)
  t865 = (0x72b55087 - v7061)
  t866 = (v7315 * v7305)
  t867 = (v7324 + v7061)
  t868 = (0x72dd6123 - v7329)
  t869 = -(v7329)
  t870 = (v7378 + 0xd7459663)
  t871 = extract<31:24>(v7329)
  t872 = extract<23:16>(v7329)
  t873 = extract<15:8>(v7329)
  t874 = (v7088 + extract<31:0>(v7070))
  t875 = (0x921c9937 - v7423)
  t876 = (v7434 * v7305)
  t877 = (v7443 + v7423)
  t878 = (0xeb557ada - v7448)
  t879 = -(v7448)
  t880 = (v7479 + 0xd578849e)
  t881 = extract<31:24>(v7448)
  t882 = extract<23:16>(v7448)
  t883 = extract<15:8>(v7448)
  t884 = extract<7:0>(v7448)
  t885 = (v7305 * 0x74588334)
  t886 = (v7524 + 0xeb41f8c5)
  t887 = (v7305 * 0x8ba77ccc)
  t888 = (v7542 + 0xc32df746)
  t889 = extract<31:24>(v7555)
  t890 = extract<23:16>(v7555)
  t891 = extract<15:8>(v7555)
  t892 = (v7305 * 0x53b06aad)
  t893 = (v7571 + 0x5f7b6426)
  t894 = (v7305 * 0xac4f9553)
  t895 = (v7589 + 0x4f5e7d3c)
  t896 = extract<31:24>(v7602)
  t897 = extract<23:16>(v7602)
  t898 = extract<15:8>(v7602)
  t899 = extract<7:0>(v7602)
  t900 = (v7305 * 0x6f19ad92)
  t901 = (v7618 + 0xcbc60665)
  t902 = (v7305 * 0x90e6526e)
  t903 = (v7636 + 0x96b550d8)
  t904 = extract<31:24>(v7649)
  t905 = extract<23:16>(v7649)
  t906 = extract<15:8>(v7649)
  t907 = extract<31:0>((v7675 + v7701))
  t908 = (v7703 * v7305)
  t909 = (0xb80795b7 - v7706)
  t910 = (v7713 + 0x10b375cd)
  t911 = (v7706 + 0xef4c8a33)
  t912 = extract<31:24>(v7737)
  t913 = extract<23:16>(v7737)
  t914 = extract<15:8>(v7737)
  t915 = extract<7:0>(v7737)
  t916 = (extract<31:0>(v7771) - extract<31:0>(v7763))
  t917 = (v7778 * v7305)
  t918 = (v7787 + extract<31:0>(v7763))
  t919 = (0x3aa9a015 - v7792)
  t920 = extract<31:24>(v7792)
  t921 = extract<23:16>(v7792)
  t922 = extract<15:8>(v7792)
  t923 = extract<31:24>(v7836)
  t924 = extract<23:16>(v7836)
  t925 = extract<15:8>(v7836)
  t926 = extract<7:0>(v7836)
  t927 = extract<31:0>(v7836)
  t928 = extract<63:56>(v7994)
  t929 = extract<55:48>(v7994)
  t930 = extract<47:40>(v7994)
  t931 = extract<39:32>(v7994)
  t932 = extract<31:24>(v7994)
  t933 = extract<23:16>(v7994)
  t934 = extract<15:8>(v7994)
  t935 = extract<63:56>(v7970)
  t936 = extract<55:48>(v7970)
  t937 = extract<47:40>(v7970)
  t938 = extract<39:32>(v7970)
  t939 = extract<31:24>(v7970)
  t940 = extract<23:16>(v7970)
  t941 = extract<15:8>(v7970)
  t942 = extract<63:56>(v7978)
  t943 = extract<55:48>(v7978)
  t944 = extract<47:40>(v7978)
  t945 = extract<39:32>(v7978)
  t946 = extract<31:24>(v7978)
  t947 = extract<23:16>(v7978)
  t948 = extract<15:8>(v7978)
  t949 = extract<63:56>(v8010)
  t950 = extract<55:48>(v8010)
  t951 = extract<47:40>(v8010)
  t952 = extract<39:32>(v8010)
  t953 = extract<31:24>(v8010)
  t954 = extract<23:16>(v8010)
  t955 = extract<15:8>(v8010)
  t956 = extract<63:56>(v8008)
  t957 = extract<55:48>(v8008)
  t958 = extract<47:40>(v8008)
  t959 = extract<39:32>(v8008)
  t960 = extract<31:24>(v8008)
  t961 = extract<23:16>(v8008)
  t962 = extract<15:8>(v8008)
  t963 = extract<63:56>(v8125)
  t964 = extract<55:48>(v8125)
  t965 = extract<47:40>(v8125)
  t966 = extract<39:32>(v8125)
  t967 = extract<31:24>(v8125)
  t968 = extract<23:16>(v8125)
  t969 = extract<15:8>(v8125)
  t970 = extract<63:56>(v8110)
  t971 = extract<55:48>(v8110)
  t972 = extract<47:40>(v8110)
  t973 = extract<39:32>(v8110)
  t974 = extract<31:24>(v8110)
  t975 = extract<23:16>(v8110)
  t976 = extract<15:8>(v8110)
  t977 = extract<63:56>(v8167)
  t978 = extract<55:48>(v8167)
  t979 = extract<47:40>(v8167)
  t980 = extract<39:32>(v8167)
  t981 = extract<31:24>(v8167)
  t982 = extract<23:16>(v8167)
  t983 = extract<15:8>(v8167)
  t984 = extract<63:56>(v8164)
  t985 = extract<55:48>(v8164)
  t986 = extract<47:40>(v8164)
  t987 = extract<39:32>(v8164)
  t988 = extract<31:24>(v8164)
  t989 = extract<23:16>(v8164)
  t990 = extract<15:8>(v8164)
  t991 = extract<63:56>(v8158)
  t992 = extract<55:48>(v8158)
  t993 = extract<47:40>(v8158)
  t994 = extract<39:32>(v8158)
  t995 = extract<31:24>(v8158)
  t996 = extract<23:16>(v8158)
  t997 = extract<15:8>(v8158)
  t998 = extract<63:56>(v7988)
  t999 = extract<55:48>(v7988)
  t1000 = extract<47:40>(v7988)
  t1001 = extract<39:32>(v7988)
  t1002 = extract<31:24>(v7988)
  t1003 = extract<23:16>(v7988)
  t1004 = extract<15:8>(v7988)
  t1005 = extract<63:56>(v7992)
  t1006 = extract<55:48>(v7992)
  t1007 = extract<47:40>(v7992)
  t1008 = extract<39:32>(v7992)
  t1009 = extract<31:24>(v7992)
  t1010 = extract<23:16>(v7992)
  t1011 = extract<15:8>(v7992)
  t1012 = extract<63:56>(v8170)
  t1013 = extract<55:48>(v8170)
  t1014 = extract<47:40>(v8170)
  t1015 = extract<39:32>(v8170)
  t1016 = extract<31:24>(v8170)
  t1017 = extract<23:16>(v8170)
  t1018 = extract<15:8>(v8170)
  t1019 = extract<63:56>(v8000)
  t1020 = extract<55:48>(v8000)
  t1021 = extract<47:40>(v8000)
  t1022 = extract<39:32>(v8000)
  t1023 = extract<31:24>(v8000)
  t1024 = extract<23:16>(v8000)
  t1025 = extract<15:8>(v8000)
  t1026 = extract<63:56>(v8518)
  t1027 = extract<55:48>(v8518)
  t1028 = extract<47:40>(v8518)
  t1029 = extract<39:32>(v8518)
  t1030 = extract<31:24>(v8518)
  t1031 = extract<23:16>(v8518)
  t1032 = extract<15:8>(v8518)
  t1033 = extract<63:56>(v8161)
  t1034 = extract<55:48>(v8161)
  t1035 = extract<47:40>(v8161)
  t1036 = extract<39:32>(v8161)
  t1037 = extract<31:24>(v8161)
  t1038 = extract<23:16>(v8161)
  t1039 = extract<15:8>(v8161)
  t1040 = extract<63:56>(v8014)
  t1041 = extract<55:48>(v8014)
  t1042 = extract<47:40>(v8014)
  t1043 = extract<39:32>(v8014)
  t1044 = extract<31:24>(v8014)
  t1045 = extract<23:16>(v8014)
  t1046 = extract<15:8>(v8014)
  t1047 = extract<63:56>(v9086)
  t1048 = extract<55:48>(v9086)
  t1049 = extract<47:40>(v9086)
  t1050 = extract<39:32>(v9086)
  t1051 = extract<31:24>(v9086)
  t1052 = extract<23:16>(v9086)
  t1053 = extract<15:8>(v9086)
  t1054 = extract<31:0>(v9007)
  t1055 = extract<63:56>(v9034)
  t1056 = extract<55:48>(v9034)
  t1057 = extract<47:40>(v9034)
  t1058 = extract<39:32>(v9034)
  t1059 = extract<31:24>(v9034)
  t1060 = extract<23:16>(v9034)
  t1061 = extract<15:8>(v9034)
  t1062 = extract<63:56>(v9139)
  t1063 = extract<55:48>(v9139)
  t1064 = extract<47:40>(v9139)
  t1065 = extract<39:32>(v9139)
  t1066 = extract<31:24>(v9139)
  t1067 = extract<23:16>(v9139)
  t1068 = extract<15:8>(v9139)
  t1069 = extract<63:56>(v9207)
  t1070 = extract<55:48>(v9207)
  t1071 = extract<47:40>(v9207)
  t1072 = extract<39:32>(v9207)
  t1073 = extract<31:24>(v9207)
  t1074 = extract<23:16>(v9207)
  t1075 = extract<15:8>(v9207)
  t1076 = extract<63:56>(v9422)
  t1077 = extract<55:48>(v9422)
  t1078 = extract<47:40>(v9422)
  t1079 = extract<39:32>(v9422)
  t1080 = extract<31:24>(v9422)
  t1081 = extract<23:16>(v9422)
  t1082 = extract<15:8>(v9422)
  t1083 = extract<63:56>(v9451)
  t1084 = extract<55:48>(v9451)
  t1085 = extract<47:40>(v9451)
  t1086 = extract<39:32>(v9451)
  t1087 = extract<31:24>(v9451)
  t1088 = extract<23:16>(v9451)
  t1089 = extract<15:8>(v9451)
  t1090 = extract<63:56>(v10236)
  t1091 = extract<55:48>(v10236)
  t1092 = extract<47:40>(v10236)
  t1093 = extract<39:32>(v10236)
  t1094 = extract<31:24>(v10236)
  t1095 = extract<23:16>(v10236)
  t1096 = extract<15:8>(v10236)
  t1097 = extract<63:56>(v10249)
  t1098 = extract<55:48>(v10249)
  t1099 = extract<47:40>(v10249)
  t1100 = extract<39:32>(v10249)
  t1101 = extract<31:24>(v10249)
  t1102 = extract<23:16>(v10249)
  t1103 = extract<15:8>(v10249)
  t1104 = extract<63:56>(v10275)
  t1105 = extract<55:48>(v10275)
  t1106 = extract<47:40>(v10275)
  t1107 = extract<39:32>(v10275)
  t1108 = extract<31:24>(v10275)
  t1109 = extract<23:16>(v10275)
  t1110 = extract<15:8>(v10275)
  t1111 = extract<63:56>(v10288)
  t1112 = extract<55:48>(v10288)
  t1113 = extract<47:40>(v10288)
  t1114 = extract<39:32>(v10288)
  t1115 = extract<31:24>(v10288)
  t1116 = extract<23:16>(v10288)
  t1117 = extract<15:8>(v10288)
  t1118 = extract<63:56>(v10303)
  t1119 = extract<55:48>(v10303)
  t1120 = extract<47:40>(v10303)
  t1121 = extract<39:32>(v10303)
  t1122 = extract<31:24>(v10303)
  t1123 = extract<23:16>(v10303)
  t1124 = extract<15:8>(v10303)
  t1125 = extract<63:56>(v10342)
  t1126 = extract<55:48>(v10342)
  t1127 = extract<47:40>(v10342)
  t1128 = extract<39:32>(v10342)
  t1129 = extract<31:24>(v10342)
  t1130 = extract<23:16>(v10342)
  t1131 = extract<15:8>(v10342)
  t1132 = extract<63:56>(v10381)
  t1133 = extract<55:48>(v10381)
  t1134 = extract<47:40>(v10381)
  t1135 = extract<39:32>(v10381)
  t1136 = extract<31:24>(v10381)
  t1137 = extract<23:16>(v10381)
  t1138 = extract<15:8>(v10381)
  t1139 = extract<63:56>(v10424)
  t1140 = extract<55:48>(v10424)
  t1141 = extract<47:40>(v10424)
  t1142 = extract<39:32>(v10424)
  t1143 = extract<31:24>(v10424)
  t1144 = extract<23:16>(v10424)
  t1145 = extract<15:8>(v10424)
  t1146 = extract<63:56>(v10437)
  t1147 = extract<55:48>(v10437)
  t1148 = extract<47:40>(v10437)
  t1149 = extract<39:32>(v10437)
  t1150 = extract<31:24>(v10437)
  t1151 = extract<23:16>(v10437)
  t1152 = extract<15:8>(v10437)
  t1153 = extract<31:0>(v11360)
  t1154 = extract<31:0>(v11435)
  t1155 = extract<31:0>(v11507)
  t1156 = extract<31:0>(v11628)
  t1157 = (v11674 - v11681)
  t1158 = extract<31:0>(v11719)
  t1159 = extract<63:56>(v11778)
  t1160 = extract<55:48>(v11778)
  t1161 = extract<47:40>(v11778)
  t1162 = extract<39:32>(v11778)
  t1163 = extract<31:24>(v11778)
  t1164 = extract<23:16>(v11778)
  t1165 = extract<15:8>(v11778)
  t1166 = (v12701 - v12682)
  t1167 = (extract<31:0>(v12729) + zext<?>(v12747))
  t1168 = (v12682 - 0x1)
  t1169 = ((v12753 + 0xffffffff) + zext<?>(v12764))
  t1170 = (v12770 - extract<31:0>(v12738))
  t1171 = (v12846 - v12817)
  t1172 = (v12906 - v12846)
  t1173 = ((v12973 == 1) ? 0x1 : 0x0)
  t1174 = zext<?>(v12999)
  t1175 = extract<63:56>(v13118)
  t1176 = extract<55:48>(v13118)
  t1177 = extract<47:40>(v13118)
  t1178 = extract<39:32>(v13118)
  t1179 = extract<31:24>(v13118)
  t1180 = extract<23:16>(v13118)
  t1181 = extract<15:8>(v13118)
  t1182 = extract<63:56>(v13171)
  t1183 = extract<55:48>(v13171)
  t1184 = extract<47:40>(v13171)
  t1185 = extract<39:32>(v13171)
  t1186 = extract<31:24>(v13171)
  t1187 = extract<23:16>(v13171)
  t1188 = extract<15:8>(v13171)
  t1189 = extract<63:56>(v13202)
  t1190 = extract<55:48>(v13202)
  t1191 = extract<47:40>(v13202)
  t1192 = extract<39:32>(v13202)
  t1193 = extract<31:24>(v13202)
  t1194 = extract<23:16>(v13202)
  t1195 = extract<15:8>(v13202)
  t1196 = extract<63:56>(v13884)
  t1197 = extract<55:48>(v13884)
  t1198 = extract<47:40>(v13884)
  t1199 = extract<39:32>(v13884)
  t1200 = extract<31:24>(v13884)
  t1201 = extract<23:16>(v13884)
  t1202 = extract<15:8>(v13884)
  t1203 = extract<63:56>(v13897)
  t1204 = extract<55:48>(v13897)
  t1205 = extract<47:40>(v13897)
  t1206 = extract<39:32>(v13897)
  t1207 = extract<31:24>(v13897)
  t1208 = extract<23:16>(v13897)
  t1209 = extract<15:8>(v13897)
  t1210 = extract<63:56>(v13910)
  t1211 = extract<55:48>(v13910)
  t1212 = extract<47:40>(v13910)
  t1213 = extract<39:32>(v13910)
  t1214 = extract<31:24>(v13910)
  t1215 = extract<23:16>(v13910)
  t1216 = extract<15:8>(v13910)
  t1217 = extract<63:56>(v13263)
  t1218 = extract<55:48>(v13263)
  t1219 = extract<47:40>(v13263)
  t1220 = extract<39:32>(v13263)
  t1221 = extract<31:24>(v13263)
  t1222 = extract<23:16>(v13263)
  t1223 = extract<15:8>(v13263)
  t1224 = extract<63:56>(v14050)
  t1225 = extract<55:48>(v14050)
  t1226 = extract<47:40>(v14050)
  t1227 = extract<39:32>(v14050)
  t1228 = extract<31:24>(v14050)
  t1229 = extract<23:16>(v14050)
  t1230 = extract<15:8>(v14050)
  t1231 = extract<63:56>(v14216)
  t1232 = extract<55:48>(v14216)
  t1233 = extract<47:40>(v14216)
  t1234 = extract<39:32>(v14216)
  t1235 = extract<31:24>(v14216)
  t1236 = extract<23:16>(v14216)
  t1237 = extract<15:8>(v14216)
  t1238 = extract<63:56>(v15121)
  t1239 = extract<55:48>(v15121)
  t1240 = extract<47:40>(v15121)
  t1241 = extract<39:32>(v15121)
  t1242 = extract<31:24>(v15121)
  t1243 = extract<23:16>(v15121)
  t1244 = extract<15:8>(v15121)
  t1245 = extract<63:56>(v15097)
  t1246 = extract<55:48>(v15097)
  t1247 = extract<47:40>(v15097)
  t1248 = extract<39:32>(v15097)
  t1249 = extract<31:24>(v15097)
  t1250 = extract<23:16>(v15097)
  t1251 = extract<15:8>(v15097)
  t1252 = extract<63:56>(v15119)
  t1253 = extract<55:48>(v15119)
  t1254 = extract<47:40>(v15119)
  t1255 = extract<39:32>(v15119)
  t1256 = extract<31:24>(v15119)
  t1257 = extract<23:16>(v15119)
  t1258 = extract<15:8>(v15119)
  t1259 = extract<63:56>(v15105)
  t1260 = extract<55:48>(v15105)
  t1261 = extract<47:40>(v15105)
  t1262 = extract<39:32>(v15105)
  t1263 = extract<31:24>(v15105)
  t1264 = extract<23:16>(v15105)
  t1265 = extract<15:8>(v15105)
  t1266 = extract<63:56>(v15137)
  t1267 = extract<55:48>(v15137)
  t1268 = extract<47:40>(v15137)
  t1269 = extract<39:32>(v15137)
  t1270 = extract<31:24>(v15137)
  t1271 = extract<23:16>(v15137)
  t1272 = extract<15:8>(v15137)
  t1273 = extract<63:56>(v15127)
  t1274 = extract<55:48>(v15127)
  t1275 = extract<47:40>(v15127)
  t1276 = extract<39:32>(v15127)
  t1277 = extract<31:24>(v15127)
  t1278 = extract<23:16>(v15127)
  t1279 = extract<15:8>(v15127)
  t1280 = extract<63:56>(v15135)
  t1281 = extract<55:48>(v15135)
  t1282 = extract<47:40>(v15135)
  t1283 = extract<39:32>(v15135)
  t1284 = extract<31:24>(v15135)
  t1285 = extract<23:16>(v15135)
  t1286 = extract<15:8>(v15135)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418503f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14139af51: mov rbp, rsp
    rbp = v2770;

    // 0x14139af5b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14139af63: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14139af6b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14139afaa: add r9, rax
    r9 = t1;

    // 0x14139afad: sub rax, rdx
    rax = t2;

    // 0x14139afb0: add rax, rcx
    rax = t3;

    // 0x14139afbd: add r10, rax
    r10 = t4;

    // 0x14139afca: mov rax, rsi
    rax = v2792;

    // 0x14139afcd: mov r8, rsi
    r8 = v2792;

    // 0x14139afd0: xor r8, r11
    r8 = t5;

    // 0x14139afd3: imul r8, r11
    r8 = t6;

    // 0x14139afd7: mov rdx, r8
    rdx = v2895;

    // 0x14139afda: shr rdx, 0x3c
    rdx = t7;

    // 0x14139afed: mov rsi, r8
    rsi = v2895;

    // 0x14139aff2: shr rsi, cl
    rsi = t8;

    // 0x14139aff5: mov ecx, edx
    rcx = t9;

    // 0x14139aff7: shr rsi, cl
    rsi = t10;

    // 0x14139affa: xor rsi, r8
    rsi = t11;

    // 0x14139b007: mov r14, rax
    r14 = v2884;

    // 0x14139b00a: xor r14, rbx
    r14 = t12;

    // 0x14139b00d: imul r14, rbx
    r14 = t13;

    // 0x14139b011: mov rdx, r14
    rdx = v2975;

    // 0x14139b014: shr rdx, 0x3c
    rdx = t14;

    // 0x14139b018: mov r8, r14
    r8 = v2975;

    // 0x14139b01d: shr r8, cl
    r8 = t15;

    // 0x14139b020: mov ecx, edx
    rcx = t16;

    // 0x14139b022: shr r8, cl
    r8 = t17;

    // 0x14139b025: imul rsi, r11
    rsi = t18;

    // 0x14139b029: xor r8, r14
    r8 = t19;

    // 0x14139b02c: imul r8, rbx
    r8 = t20;

    // 0x14139b030: xor rsi, r8
    rsi = t21;

    // 0x14139b03d: mov r15, rax
    r15 = v2884;

    // 0x14139b044: xor r15, r14
    r15 = t22;

    // 0x14139b047: imul r15, r14
    r15 = t23;

    // 0x14139b04b: mov rdx, r15
    rdx = v3053;

    // 0x14139b04e: shr rdx, 0x3c
    rdx = t24;

    // 0x14139b052: mov rbx, r15
    rbx = v3053;

    // 0x14139b057: shr rbx, cl
    rbx = t25;

    // 0x14139b05a: mov ecx, edx
    rcx = t26;

    // 0x14139b05c: shr rbx, cl
    rbx = t27;

    // 0x14139b069: xor r11, rsi
    r11 = t28;

    // 0x14139b06c: xor rbx, r15
    rbx = t29;

    // 0x14139b06f: imul rbx, r14
    rbx = t30;

    // 0x14139b073: xor rbx, r8
    rbx = t31;

    // 0x14139b080: mov r14, rax
    r14 = v2884;

    // 0x14139b083: xor r14, rsi
    r14 = t32;

    // 0x14139b086: imul r14, rsi
    r14 = t33;

    // 0x14139b08a: mov rdx, r14
    rdx = v3125;

    // 0x14139b08d: shr rdx, 0x3c
    rdx = t34;

    // 0x14139b091: mov r15, r14
    r15 = v3125;

    // 0x14139b096: shr r15, cl
    r15 = t35;

    // 0x14139b099: mov ecx, edx
    rcx = t36;

    // 0x14139b09b: shr r15, cl
    r15 = t37;

    // 0x14139b0a8: xor rax, rbx
    rax = t38;

    // 0x14139b0ab: xor r15, r14
    r15 = t39;

    // 0x14139b0b3: imul r15, rsi
    r15 = t40;

    // 0x14139b0c1: sub rbx, r9
    rbx = t41;

    // 0x14139b0c4: xor r15, r8
    r15 = t42;

    // 0x14139b0d1: xor rcx, r15
    rcx = t43;

    // 0x14139b0dd: sete dl
    rdx = t44;

    // 0x14139b0e2: or rax, r11
    rax = t45;

    // 0x14139b0e9: sete cl
    rcx = t46;

    // 0x14139b0ec: and edx, ecx
    rdx = t47;

    // 0x14139b0fc: lea rsi, [rbx + rcx]
    rsi = t48;

    // 0x14139b100: imul rsi, rdx
    rsi = t49;

    // 0x14139b118: mov rdx, r11
    rdx = v3295;

    // 0x14139b122: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14139b12a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14139b133: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14139b13c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14139b144: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14139b153: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14139b15f: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x14139b16e: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14139b17a: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14139b194: lea r10, [rbx + rax]
    r10 = t50;

    // 0x14139b198: sub r10, rsi
    r10 = t51;

    // 0x14139b19b: imul r10, rdx
    r10 = v3422;

    // 0x14139b1ae: mov rax, r15
    rax = v3418;

    // 0x14139b1d7: or r14, r15
    r14 = v3449;

    // 0x14139b1dd: mov r15, rax
    r15 = v3447;

    // 0x14139b1f8: add r14, rbx
    r14 = t52;

    // 0x14139b1ff: add r14, r15
    r14 = v3567;

    // 0x14139b202: mov rax, rsi
    rax = v3274;

    // 0x14139b205: sub r14, rsi
    r14 = t53;

    // 0x14139b208: add rax, r9
    rax = t54;

    // 0x14139b20b: sub r14, r10
    r14 = t55;

    // 0x14139b20e: add rax, r10
    rax = t56;

    // 0x14139b211: mov rsi, qword ptr [rbp - 8]
    rsi = v2815;

    // 0x14139b219: add rax, r14
    rax = v3616;

    // 0x14139b22a: mov r9, qword ptr [rbp - 0x20]
    r9 = v2796;

    // 0x14139b244: mov r11, qword ptr [rbp - 0x88]
    r11 = v3252;

    // 0x14139b24b: imul rcx, r11
    rcx = t57;

    // 0x14139b25f: sub rbx, rcx
    rbx = t58;

    // 0x14139b26c: add r14, rbx
    r14 = t59;

    // 0x14139b27f: mov r13, qword ptr [rbp - 0x98]
    r13 = v3295;

    // 0x14139b286: imul r14, r13
    r14 = v3719;

    // 0x14139b28a: sub r10, r14
    r10 = t60;

    // 0x14139b28d: sub r10, rcx
    r10 = t61;

    // 0x14139b290: add rax, rcx
    rax = t62;

    // 0x14139b293: add rax, r14
    rax = t63;

    // 0x14139b29a: add rax, r10
    rax = v3783;

    // 0x14139b2df: imul r9, r13
    r9 = v3842;

    // 0x14139b2f7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2884;

    // 0x14139b2fb: mov rbx, rsi
    rbx = v3893;

    // 0x14139b2fe: xor rbx, r10
    rbx = t64;

    // 0x14139b301: imul rbx, r10
    rbx = t65;

    // 0x14139b305: mov rdx, rbx
    rdx = v3904;

    // 0x14139b308: shr rdx, 0x3c
    rdx = t66;

    // 0x14139b30c: mov r9, rbx
    r9 = v3904;

    // 0x14139b311: shr r9, cl
    r9 = t67;

    // 0x14139b314: mov ecx, edx
    rcx = t68;

    // 0x14139b316: shr r9, cl
    r9 = t69;

    // 0x14139b319: xor r9, rbx
    r9 = t70;

    // 0x14139b31c: imul r9, r10
    r9 = t71;

    // 0x14139b32a: mov rbx, rsi
    rbx = v3893;

    // 0x14139b32d: xor rbx, r10
    rbx = t72;

    // 0x14139b330: imul rbx, r10
    rbx = t73;

    // 0x14139b334: mov rdx, rbx
    rdx = v3960;

    // 0x14139b337: shr rdx, 0x3c
    rdx = t74;

    // 0x14139b33b: mov r14, rbx
    r14 = v3960;

    // 0x14139b340: shr r14, cl
    r14 = t75;

    // 0x14139b343: mov ecx, edx
    rcx = t76;

    // 0x14139b345: shr r14, cl
    r14 = t77;

    // 0x14139b348: xor r14, rbx
    r14 = t78;

    // 0x14139b34b: mov r12, r14
    r12 = v3994;

    // 0x14139b358: mov r15, rsi
    r15 = v3893;

    // 0x14139b35b: xor r15, r14
    r15 = t79;

    // 0x14139b35e: imul r15, r14
    r15 = t80;

    // 0x14139b362: mov rdx, r15
    rdx = v4014;

    // 0x14139b365: shr rdx, 0x3c
    rdx = t81;

    // 0x14139b369: mov rbx, r15
    rbx = v4014;

    // 0x14139b36e: shr rbx, cl
    rbx = t82;

    // 0x14139b371: mov ecx, edx
    rcx = t83;

    // 0x14139b373: shr rbx, cl
    rbx = t84;

    // 0x14139b376: imul r12, r10
    r12 = t85;

    // 0x14139b37a: xor rbx, r15
    rbx = t86;

    // 0x14139b37d: imul rbx, r14
    rbx = t87;

    // 0x14139b381: xor rbx, r9
    rbx = t88;

    // 0x14139b38e: mov r14, rsi
    r14 = v3893;

    // 0x14139b391: xor r14, r10
    r14 = t89;

    // 0x14139b394: imul r14, r10
    r14 = t90;

    // 0x14139b398: mov rdx, r14
    rdx = v4081;

    // 0x14139b39b: shr rdx, 0x3c
    rdx = t91;

    // 0x14139b39f: mov r15, r14
    r15 = v4081;

    // 0x14139b3a4: shr r15, cl
    r15 = t92;

    // 0x14139b3a7: mov ecx, edx
    rcx = t93;

    // 0x14139b3a9: shr r15, cl
    r15 = t94;

    // 0x14139b3b6: xor rcx, rbx
    rcx = t95;

    // 0x14139b3b9: mov rdx, rcx
    rdx = v4117;

    // 0x14139b3c3: xor r15, r14
    r15 = t96;

    // 0x14139b3c6: imul r15, r10
    r15 = t97;

    // 0x14139b3ca: xor r15, r9
    r15 = t98;

    // 0x14139b3d7: xor rcx, r15
    rcx = t99;

    // 0x14139b3de: xor r12, r9
    r12 = t100;

    // 0x14139b3f2: add r10, r12
    r10 = t101;

    // 0x14139b3f7: or rcx, rdx
    rcx = t102;

    // 0x14139b3fa: sete bl
    rbx = t103;

    // 0x14139b407: mov r15, rsi
    r15 = v3893;

    // 0x14139b40a: xor r15, r14
    r15 = t104;

    // 0x14139b40d: imul r15, r14
    r15 = t105;

    // 0x14139b411: mov rdx, r15
    rdx = v4230;

    // 0x14139b414: shr rdx, 0x3c
    rdx = t106;

    // 0x14139b418: mov r12, r15
    r12 = v4230;

    // 0x14139b41d: shr r12, cl
    r12 = t107;

    // 0x14139b420: mov ecx, edx
    rcx = t108;

    // 0x14139b422: shr r12, cl
    r12 = t109;

    // 0x14139b425: xor r12, r15
    r12 = t110;

    // 0x14139b428: imul r12, r14
    r12 = t111;

    // 0x14139b42c: xor r12, r9
    r12 = t112;

    // 0x14139b439: xor rax, r12
    rax = t113;

    // 0x14139b448: sete cl
    rcx = t114;

    // 0x14139b44b: and ecx, ebx
    rcx = t115;

    // 0x14139b44d: mov rax, rcx
    rax = v4307;

    // 0x14139b461: xor rsi, r9
    rsi = t116;

    // 0x14139b464: imul rsi, r9
    rsi = t117;

    // 0x14139b468: mov rdx, rsi
    rdx = v4336;

    // 0x14139b46b: shr rdx, 0x3c
    rdx = t118;

    // 0x14139b46f: mov r15, rsi
    r15 = v4336;

    // 0x14139b474: shr r15, cl
    r15 = t119;

    // 0x14139b477: mov ecx, edx
    rcx = t120;

    // 0x14139b479: shr r15, cl
    r15 = t121;

    // 0x14139b47c: xor r15, rsi
    r15 = t122;

    // 0x14139b47f: imul r15, r9
    r15 = t123;

    // 0x14139b483: xor r15, r8
    r15 = t124;

    // 0x14139b48d: imul r10, rax
    r10 = t125;

    // 0x14139b491: mov rax, r15
    rax = v4381;

    // 0x14139b494: sub rax, r10
    rax = t126;

    // 0x14139b4a1: add r9, rax
    r9 = t127;

    // 0x14139b4a4: imul r9, r11
    r9 = t128;

    // 0x14139b4a8: add r9, r10
    r9 = t129;

    // 0x14139b4b5: mov r15, qword ptr [rbp - 0x80]
    r15 = v3390;

    // 0x14139b4b9: mov rbx, r15
    rbx = v4437;

    // 0x14139b4bc: xor rbx, r10
    rbx = t130;

    // 0x14139b4bf: imul rbx, r10
    rbx = t131;

    // 0x14139b4c3: mov rdx, rbx
    rdx = v4448;

    // 0x14139b4c6: shr rdx, 0x3c
    rdx = t132;

    // 0x14139b4ca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x14139b4d4: mov r8, rbx
    r8 = v4448;

    // 0x14139b4d9: shr r8, cl
    r8 = t133;

    // 0x14139b4dc: mov ecx, edx
    rcx = t134;

    // 0x14139b4de: shr r8, cl
    r8 = t135;

    // 0x14139b4e1: xor r8, rbx
    r8 = t136;

    // 0x14139b4ee: mov r14, r15
    r14 = v4437;

    // 0x14139b4f1: mov r12, r15
    r12 = v4437;

    // 0x14139b4f4: xor r14, rbx
    r14 = t137;

    // 0x14139b4f7: imul r14, rbx
    r14 = t138;

    // 0x14139b4fb: mov rdx, r14
    rdx = v4521;

    // 0x14139b4fe: shr rdx, 0x3c
    rdx = t139;

    // 0x14139b502: mov r15, r14
    r15 = v4521;

    // 0x14139b507: shr r15, cl
    r15 = t140;

    // 0x14139b50a: mov ecx, edx
    rcx = t141;

    // 0x14139b50c: shr r15, cl
    r15 = t142;

    // 0x14139b50f: imul r8, r10
    r8 = t143;

    // 0x14139b513: xor r15, r14
    r15 = t144;

    // 0x14139b516: imul r15, rbx
    r15 = t145;

    // 0x14139b530: sub r11, r9
    r11 = t146;

    // 0x14139b533: imul r11, rcx
    r11 = v4592;

    // 0x14139b537: xor r15, r8
    r15 = t147;

    // 0x14139b549: sete dl
    rdx = t148;

    // 0x14139b54c: mov edi, edx
    rdi = t149;

    // 0x14139b55b: mov rbx, r12
    rbx = v4512;

    // 0x14139b55e: xor rbx, r10
    rbx = t150;

    // 0x14139b561: imul rbx, r10
    rbx = t151;

    // 0x14139b565: mov rdx, rbx
    rdx = v4651;

    // 0x14139b568: shr rdx, 0x3c
    rdx = t152;

    // 0x14139b56c: mov r14, rbx
    r14 = v4651;

    // 0x14139b571: shr r14, cl
    r14 = t153;

    // 0x14139b574: mov ecx, edx
    rcx = t154;

    // 0x14139b576: shr r14, cl
    r14 = t155;

    // 0x14139b579: xor r14, rbx
    r14 = t156;

    // 0x14139b57c: imul r14, r10
    r14 = t157;

    // 0x14139b580: mov ebx, edi
    rbx = t149;

    // 0x14139b582: and ebx, r13d
    rbx = t158;

    // 0x14139b585: xor r14, r8
    r14 = t159;

    // 0x14139b597: sete dl
    rdx = t160;

    // 0x14139b59a: mov edi, edx
    rdi = t161;

    // 0x14139b5a9: mov r14, r12
    r14 = v4512;

    // 0x14139b5ac: xor r14, r10
    r14 = t162;

    // 0x14139b5af: imul r14, r10
    r14 = t163;

    // 0x14139b5b3: mov rdx, r14
    rdx = v4753;

    // 0x14139b5b6: shr rdx, 0x3c
    rdx = t164;

    // 0x14139b5ba: mov r15, r14
    r15 = v4753;

    // 0x14139b5bf: shr r15, cl
    r15 = t165;

    // 0x14139b5c2: mov ecx, edx
    rcx = t166;

    // 0x14139b5c4: shr r15, cl
    r15 = t167;

    // 0x14139b5c7: xor r15, r14
    r15 = t168;

    // 0x14139b5ca: imul r15, r10
    r15 = t169;

    // 0x14139b5ce: xor r15, r8
    r15 = t170;

    // 0x14139b5e8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3630;

    // 0x14139b5f5: sete cl
    rcx = t171;

    // 0x14139b5fb: mov edx, edi
    rdx = t161;

    // 0x14139b5fd: and edx, ecx
    rdx = t172;

    // 0x14139b5ff: and edx, ebx
    rdx = t173;

    // 0x14139b601: mov rbx, rdx
    rbx = v4843;

    // 0x14139b615: mov r10, r12
    r10 = v4512;

    // 0x14139b618: xor r10, rsi
    r10 = t174;

    // 0x14139b61b: imul r10, rsi
    r10 = t175;

    // 0x14139b61f: mov rdx, r10
    rdx = v4874;

    // 0x14139b622: shr rdx, 0x3c
    rdx = t176;

    // 0x14139b626: mov rdi, r10
    rdi = v4874;

    // 0x14139b62b: shr rdi, cl
    rdi = t177;

    // 0x14139b62e: mov ecx, edx
    rcx = t178;

    // 0x14139b630: shr rdi, cl
    rdi = t179;

    // 0x14139b633: xor rdi, r10
    rdi = t180;

    // 0x14139b636: imul rdi, rsi
    rdi = t181;

    // 0x14139b63a: xor rdi, r8
    rdi = t182;

    // 0x14139b641: mov rax, rdi
    rax = v4919;

    // 0x14139b644: sub rax, r9
    rax = t183;

    // 0x14139b64e: sub rax, r11
    rax = t184;

    // 0x14139b65b: add rcx, rax
    rcx = t185;

    // 0x14139b65e: imul rcx, rbx
    rcx = t186;

    // 0x14139b669: mov rax, qword ptr [rbp - 8]
    rax = v2815;

    // 0x14139b66d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2796;

    // 0x14139b674: add rcx, r11
    rcx = t187;

    // 0x14139b67e: add rcx, r9
    rcx = t188;

    // 0x14139b692: sub r8, rcx
    r8 = t189;

    // 0x14139b6a3: mov rcx, r14
    rcx = v4819;

    // 0x14139b6a8: mov rax, qword ptr [rbp - 0x10]
    rax = v3364;

    // 0x14139b6b0: mov r14, rax
    r14 = v5071;

    // 0x14139b6c4: mov r10, rcx
    r10 = v5067;

    // 0x14139b6c7: mov rsi, rcx
    rsi = v5067;

    // 0x14139b6d5: mov rcx, r14
    rcx = v5083;

    // 0x14139b6d8: mov r15, r14
    r15 = v5083;

    // 0x14139b705: or rbx, rdx
    rbx = v5225;

    // 0x14139b708: mov rdx, rsi
    rdx = v5113;

    // 0x14139b764: or rbx, rdx
    rbx = v5382;

    // 0x14139b771: mov r11, rbx
    r11 = v5389;

    // 0x14139b774: xor r11, r10
    r11 = v5396;

    // 0x14139b77b: mov rdx, r11
    rdx = v5407;

    // 0x14139b788: mov r15, r11
    r15 = v5407;

    // 0x14139b79f: mov r12, rbx
    r12 = v5389;

    // 0x14139b7a2: xor r12, r14
    r12 = v5457;

    // 0x14139b7a9: mov rdx, r12
    rdx = v5468;

    // 0x14139b7b0: mov r13, r12
    r13 = v5468;

    // 0x14139b7ba: shr r13, cl
    r13 = v5485;

    // 0x14139b7ec: mov r11, rbx
    r11 = v5389;

    // 0x14139b7ef: xor r11, r10
    r11 = v5549;

    // 0x14139b7f6: mov rdx, r11
    rdx = v5560;

    // 0x14139b7fd: mov r12, r11
    r12 = v5560;

    // 0x14139b807: shr r12, cl
    r12 = v5577;

    // 0x14139b832: mov r13, rbx
    r13 = v5389;

    // 0x14139b835: xor r13, r11
    r13 = v5630;

    // 0x14139b83c: mov rdx, r13
    rdx = v5641;

    // 0x14139b843: mov r12, r13
    r12 = v5641;

    // 0x14139b857: mov r13, qword ptr [rbp - 8]
    r13 = v2815;

    // 0x14139b87c: mov rdi, rcx
    rdi = v5722;

    // 0x14139b890: xor rbx, r10
    rbx = v5742;

    // 0x14139b897: mov rdx, rbx
    rdx = v5751;

    // 0x14139b89e: mov rsi, rbx
    rsi = v5751;

    // 0x14139b8bc: mov rcx, rsi
    rcx = v5795;

    // 0x14139b8bf: sub rcx, qword ptr [rbp - 0xc0]
    rcx = t190;

    // 0x14139b8c6: sub rcx, r8
    rcx = v5815;

    // 0x14139b8d3: add rbx, rcx
    rbx = t191;

    // 0x14139b8e0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3336;

    // 0x14139b8e4: mov r11, rsi
    r11 = v5843;

    // 0x14139b8e7: xor r11, r10
    r11 = t192;

    // 0x14139b8ea: imul r11, r10
    r11 = t193;

    // 0x14139b8ee: mov rdx, r11
    rdx = v5854;

    // 0x14139b8f1: shr rdx, 0x3c
    rdx = t194;

    // 0x14139b8f5: mov r15, r11
    r15 = v5854;

    // 0x14139b8fa: shr r15, cl
    r15 = t195;

    // 0x14139b8fd: mov ecx, edx
    rcx = t196;

    // 0x14139b8ff: shr r15, cl
    r15 = t197;

    // 0x14139b902: xor r15, r11
    r15 = t198;

    // 0x14139b905: imul r15, r10
    r15 = t199;

    // 0x14139b913: mov r11, rsi
    r11 = v5843;

    // 0x14139b916: xor r11, r10
    r11 = t200;

    // 0x14139b919: imul r11, r10
    r11 = t201;

    // 0x14139b91d: mov rdx, r11
    rdx = v5910;

    // 0x14139b920: shr rdx, 0x3c
    rdx = t202;

    // 0x14139b924: mov r12, r11
    r12 = v5910;

    // 0x14139b929: shr r12, cl
    r12 = t203;

    // 0x14139b92c: mov ecx, edx
    rcx = t204;

    // 0x14139b92e: shr r12, cl
    r12 = t205;

    // 0x14139b931: xor r12, r11
    r12 = t206;

    // 0x14139b934: imul r12, r10
    r12 = t207;

    // 0x14139b93c: xor r12, r15
    r12 = t208;

    // 0x14139b94f: sete r14b
    r14 = t209;

    // 0x14139b95d: mov r11, rsi
    r11 = v5843;

    // 0x14139b960: xor r11, r10
    r11 = t210;

    // 0x14139b963: imul r11, r10
    r11 = t211;

    // 0x14139b967: mov rdx, r11
    rdx = v5996;

    // 0x14139b96a: shr rdx, 0x3c
    rdx = t212;

    // 0x14139b96e: mov r12, r11
    r12 = v5996;

    // 0x14139b973: shr r12, cl
    r12 = t213;

    // 0x14139b976: mov ecx, edx
    rcx = t214;

    // 0x14139b978: shr r12, cl
    r12 = t215;

    // 0x14139b985: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3795;

    // 0x14139b989: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3872;

    // 0x14139b994: xor r12, r11
    r12 = t216;

    // 0x14139b997: imul r12, r10
    r12 = t217;

    // 0x14139b99e: xor r12, r15
    r12 = t218;

    // 0x14139b9b1: sete r10b
    r10 = t219;

    // 0x14139b9bf: mov r11, rsi
    r11 = v5843;

    // 0x14139b9c2: xor r11, rdi
    r11 = t220;

    // 0x14139b9c5: imul r11, rdi
    r11 = t221;

    // 0x14139b9c9: mov rdx, r11
    rdx = v6102;

    // 0x14139b9cc: shr rdx, 0x3c
    rdx = t222;

    // 0x14139b9d0: mov r12, r11
    r12 = v6102;

    // 0x14139b9d5: shr r12, cl
    r12 = t223;

    // 0x14139b9d8: mov ecx, edx
    rcx = t224;

    // 0x14139b9da: shr r12, cl
    r12 = t225;

    // 0x14139b9dd: xor r12, r11
    r12 = t226;

    // 0x14139b9e0: imul r12, rdi
    r12 = t227;

    // 0x14139b9e4: xor r12, r15
    r12 = t228;

    // 0x14139b9f6: sete dil
    rdi = t229;

    // 0x14139b9fa: and edi, r10d
    rdi = t230;

    // 0x14139ba0a: xor rsi, r10
    rsi = t231;

    // 0x14139ba0d: imul rsi, r10
    rsi = t232;

    // 0x14139ba11: mov rdx, rsi
    rdx = v6197;

    // 0x14139ba14: shr rdx, 0x3c
    rdx = t233;

    // 0x14139ba18: mov r11, rsi
    r11 = v6197;

    // 0x14139ba1d: shr r11, cl
    r11 = t234;

    // 0x14139ba20: mov ecx, edx
    rcx = t235;

    // 0x14139ba22: shr r11, cl
    r11 = t236;

    // 0x14139ba25: xor r11, rsi
    r11 = t237;

    // 0x14139ba28: imul r11, r10
    r11 = t238;

    // 0x14139ba2c: xor r11, r15
    r11 = t239;

    // 0x14139ba2f: sub r11, r9
    r11 = t240;

    // 0x14139ba32: sub r11, qword ptr [rbp - 0xc8]
    r11 = t241;

    // 0x14139ba39: sub r11, qword ptr [rbp - 0xd0]
    r11 = t242;

    // 0x14139ba40: sub r11, r8
    r11 = v6265;

    // 0x14139ba43: sub r11, rbx
    r11 = v6273;

    // 0x14139ba50: add rax, r11
    rax = t243;

    // 0x14139ba53: add r9, qword ptr [rbp - 0x68]
    r9 = t244;

    // 0x14139ba57: add r9, qword ptr [rbp - 0xd8]
    r9 = t245;

    // 0x14139ba5e: add r9, r8
    r9 = v6307;

    // 0x14139ba61: add r9, rbx
    r9 = v6315;

    // 0x14139ba6e: add rcx, r9
    rcx = t246;

    // 0x14139ba75: add rcx, rax
    rcx = v6333;

    // 0x14139ba78: mov r15, rcx
    r15 = v6345;

    // 0x14139ba89: mov rax, qword ptr [rbp - 0x40]
    rax = v3323;

    // 0x14139ba8d: mov rsi, rax
    rsi = v6368;

    // 0x14139ba90: imul rsi, rcx
    rsi = t247;

    // 0x14139ba94: add rsi, qword ptr [rbp - 0x18]
    rsi = t248;

    // 0x14139baa2: imul rdx, rax
    rdx = t249;

    // 0x14139baa6: mov r9, rax
    r9 = v6368;

    // 0x14139baa9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4843;

    // 0x14139bab0: mov rax, r14
    rax = v6392;

    // 0x14139bab3: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4572;

    // 0x14139baba: or rax, r10
    rax = t250;

    // 0x14139babd: mov r12, rax
    r12 = v6398;

    // 0x14139bac4: mov rax, qword ptr [rbp - 0x48]
    rax = v3231;

    // 0x14139bac8: or rax, qword ptr [rbp - 0x50]
    rax = t251;

    // 0x14139bacc: setne bl
    rbx = t252;

    // 0x14139bacf: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4284;

    // 0x14139bad6: or r8, qword ptr [rbp - 0x108]
    r8 = t253;

    // 0x14139badf: or r8, qword ptr [rbp - 0x28]
    r8 = t254;

    // 0x14139bae3: setne al
    rax = t255;

    // 0x14139bae6: mov r8d, eax
    r8 = t256;

    // 0x14139bae9: and r8b, bl
    r8 = t257;

    // 0x14139baec: movzx r8d, r8b
    r8 = t258;

    // 0x14139baf0: or r8, r12
    r8 = t259;

    // 0x14139baf3: imul r8, rsi
    r8 = t260;

    // 0x14139bb01: imul rsi, r9
    rsi = t261;

    // 0x14139bb05: sub rsi, r8
    rsi = t262;

    // 0x14139bb08: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5050;

    // 0x14139bb13: add rsi, r8
    rsi = v6475;

    // 0x14139bb20: imul r8, r9
    r8 = t263;

    // 0x14139bb27: imul rcx, r9
    rcx = t264;

    // 0x14139bb2b: add rdx, rsi
    rdx = t265;

    // 0x14139bb2e: sub r8, rsi
    r8 = t266;

    // 0x14139bb31: sub rcx, rsi
    rcx = t267;

    // 0x14139bb34: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5722;

    // 0x14139bb3f: add rdx, r8
    rdx = v6524;

    // 0x14139bb42: sub rcx, r8
    rcx = v6540;

    // 0x14139bb49: add rcx, rdx
    rcx = v6554;

    // 0x14139bb4c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x14139bb64: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3364;

    // 0x14139bb6c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3252;

    // 0x14139bb73: or rax, rdx
    rax = t268;

    // 0x14139bb88: add r8, rcx
    r8 = v6610;

    // 0x14139bb8b: mov r11, r8
    r11 = v6633;

    // 0x14139bbb8: add r8, rcx
    r8 = v6645;

    // 0x14139bbbb: add rax, rcx
    rax = v6645;

    // 0x14139bbbe: mov rcx, r8
    rcx = v6661;

    // 0x14139bbc5: mov rsi, r10
    rsi = v6396;

    // 0x14139bbc8: add r11, rcx
    r11 = v6679;

    // 0x14139bbcb: sub rax, rcx
    rax = v6669;

    // 0x14139bbce: sub r8, rcx
    r8 = v6661;

    // 0x14139bbd5: mov r10, r14
    r10 = v6392;

    // 0x14139bbd8: add r11, rax
    r11 = v6709;

    // 0x14139bbdf: sub r8, rax
    r8 = v6701;

    // 0x14139bbec: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3418;

    // 0x14139bc02: mov r15, qword ptr [rbp - 0x80]
    r15 = v3390;

    // 0x14139bc06: sub rax, r15
    rax = t269;

    // 0x14139bc0d: sub r11, r15
    r11 = t269;

    // 0x14139bc10: sub r11, rax
    r11 = v6770;

    // 0x14139bc17: mov r14, r9
    r14 = v6548;

    // 0x14139bc1a: add r11, rax
    r11 = v6766;

    // 0x14139bc27: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4307;

    // 0x14139bc2e: imul rax, r9
    rax = t270;

    // 0x14139bc3c: add r12, rax
    r12 = t271;

    // 0x14139bc3f: mov rcx, rdx
    rcx = v6614;

    // 0x14139bc42: imul r12, rdx
    r12 = t272;

    // 0x14139bc4a: sub rax, r12
    rax = t273;

    // 0x14139bc57: add rdx, rax
    rdx = t274;

    // 0x14139bc5a: imul rdx, rsi
    rdx = v6845;

    // 0x14139bc62: sub rax, rdx
    rax = t275;

    // 0x14139bc6f: lea rdx, [rax + r13]
    rdx = t276;

    // 0x14139bc73: imul rdx, r10
    rdx = t277;

    // 0x14139bc7b: sub rax, rdx
    rax = t278;

    // 0x14139bc88: add rsi, rax
    rsi = t279;

    // 0x14139bc93: sub rax, rsi
    rax = v6895;

    // 0x14139bc96: add r13, rax
    r13 = t280;

    // 0x14139bc9d: sub rax, r13
    rax = v6928;

    // 0x14139bcaa: add rsi, rax
    rsi = t281;

    // 0x14139bcad: lea rax, [r11 + r15]
    rax = v6756;

    // 0x14139bcc4: mov rsi, rdi
    rsi = v6181;

    // 0x14139bcc7: or rsi, rbx
    rsi = v6493;

    // 0x14139bcd8: add rdi, qword ptr [rbp - 0x120]
    rdi = t282;

    // 0x14139bcdf: mov r12, qword ptr [rbp - 0x130]
    r12 = v3403;

    // 0x14139bce6: mov rax, qword ptr [rbp - 0x118]
    rax = v5067;

    // 0x14139bced: sub r12, rax
    r12 = v7033;

    // 0x14139bcf5: sub edx, edi
    rdx = t283;

    // 0x14139bcf7: imul edx, ecx
    rdx = t284;

    // 0x14139bcfa: add edx, edi
    rdx = t285;

    // 0x14139bcfc: shr rdi, 0x20
    rdi = t286;

    // 0x14139bd05: sub ebx, edi
    rbx = t287;

    // 0x14139bd07: imul ebx, ecx
    rbx = t288;

    // 0x14139bd0a: or rcx, r9
    rcx = t289;

    // 0x14139bd0d: imul rcx, r12
    rcx = t290;

    // 0x14139bd11: mov r10, r15
    r10 = v6756;

    // 0x14139bd14: sub r10, rax
    r10 = v7104;

    // 0x14139bd17: mov r15, rax
    r15 = v7035;

    // 0x14139bd1a: sub r10, rcx
    r10 = t291;

    // 0x14139bd1d: mov rax, qword ptr [rbp - 0x18]
    rax = v6398;

    // 0x14139bd21: imul r10, rax
    r10 = t292;

    // 0x14139bd25: or rax, rsi
    rax = v7124;

    // 0x14139bd28: mov r9, r14
    r9 = v6790;

    // 0x14139bd2b: or rsi, r14
    rsi = v6790;

    // 0x14139bd2e: mov r14, r8
    r14 = v6734;

    // 0x14139bd35: add r14, qword ptr [rbp - 0x10]
    r14 = v6715;

    // 0x14139bd39: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x14139bd47: or rax, r9
    rax = v7130;

    // 0x14139bd4a: mov r14, r9
    r14 = v7137;

    // 0x14139bd57: imul r9, rax
    r9 = t293;

    // 0x14139bd65: add rax, r9
    rax = t294;

    // 0x14139bd68: imul rax, qword ptr [rbp - 0x138]
    rax = t295;

    // 0x14139bd77: add r11, qword ptr [rbp - 0x28]
    r11 = v6966;

    // 0x14139bd82: lea rax, [rcx + r15]
    rax = v7100;

    // 0x14139bd86: sub r12, rcx
    r12 = t296;

    // 0x14139bd89: add rax, r10
    rax = t297;

    // 0x14139bd8c: sub r12, r10
    r12 = t298;

    // 0x14139bd93: add r12, rax
    r12 = v7242;

    // 0x14139bd9d: mov r11, r8
    r11 = v7160;

    // 0x14139bda0: mov eax, dword ptr [rbp - 0x70]
    rax = t299;

    // 0x14139bda3: and eax, dword ptr [rbp - 0x98]
    rax = t300;

    // 0x14139bda9: mov r10d, dword ptr [rbp - 0x6c]
    r10 = t301;

    // 0x14139bdad: and r10d, dword ptr [rbp - 0x74]
    r10 = t302;

    // 0x14139bdb1: and r10d, eax
    r10 = t303;

    // 0x14139bdb9: sub eax, edx
    rax = t304;

    // 0x14139bdbb: imul eax, r10d
    rax = t305;

    // 0x14139bdbf: add eax, edx
    rax = t306;

    // 0x14139bdc1: mov rsi, qword ptr [rbp - 8]
    rsi = v2815;

    // 0x14139bdd2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3310;

    // 0x14139bddb: sub edx, eax
    rdx = t307;

    // 0x14139bde0: mov r8, rsi
    r8 = v7340;

    // 0x14139bde3: lea esi, [rax + rdx]
    rsi = t306;

    // 0x14139bde6: neg eax
    rax = t308;

    // 0x14139bde8: sub eax, edx
    rax = t308;

    // 0x14139bdea: add eax, 0xd7459663
    rax = t309;

    // 0x14139bdf3: add eax, esi
    rax = t306;

    // 0x14139bdfc: add ebx, edi
    rbx = t310;

    // 0x14139be03: sub eax, ebx
    rax = t311;

    // 0x14139be05: imul eax, r10d
    rax = t312;

    // 0x14139be09: add eax, ebx
    rax = t313;

    // 0x14139be0f: sub ecx, eax
    rcx = t314;

    // 0x14139be15: lea edx, [rax + rcx]
    rdx = t313;

    // 0x14139be18: neg eax
    rax = t315;

    // 0x14139be1a: sub eax, ecx
    rax = t315;

    // 0x14139be1c: add eax, 0xd578849e
    rax = t316;

    // 0x14139be25: add eax, edx
    rax = t313;

    // 0x14139be2e: imul eax, r10d, 0x74588334
    rax = t317;

    // 0x14139be35: add eax, 0xeb41f8c5
    rax = t318;

    // 0x14139be3e: imul ecx, r10d, 0x8ba77ccc
    rcx = t319;

    // 0x14139be45: add eax, ecx
    rax = t319;

    // 0x14139be47: add eax, 0xc32df746
    rax = t320;

    // 0x14139be53: imul eax, r10d, 0x53b06aad
    rax = t321;

    // 0x14139be5a: add eax, 0x5f7b6426
    rax = t322;

    // 0x14139be63: imul ecx, r10d, 0xac4f9553
    rcx = t323;

    // 0x14139be6a: add eax, ecx
    rax = t323;

    // 0x14139be6c: add eax, 0x4f5e7d3c
    rax = t324;

    // 0x14139be78: imul eax, r10d, 0x6f19ad92
    rax = t325;

    // 0x14139be7f: add eax, 0xcbc60665
    rax = t326;

    // 0x14139be88: imul ecx, r10d, 0x90e6526e
    rcx = t327;

    // 0x14139be8f: add eax, ecx
    rax = t327;

    // 0x14139be91: add eax, 0x96b550d8
    rax = t328;

    // 0x14139beaa: add rax, qword ptr [rbp - 0x58]
    rax = t329;

    // 0x14139bec7: lea esi, [rax + rdx]
    rsi = t330;

    // 0x14139beca: imul esi, r10d
    rsi = t331;

    // 0x14139bed0: sub edi, esi
    rdi = t332;

    // 0x14139bed2: add edi, edx
    rdi = t333;

    // 0x14139bed8: lea edx, [rsi + rdi]
    rdx = t331;

    // 0x14139bedb: add edx, 0xef4c8a33
    rdx = t334;

    // 0x14139bef5: add rdx, qword ptr [rbp - 0x128]
    rdx = t335;

    // 0x14139befc: shr rax, 0x20
    rax = t336;

    // 0x14139bf00: sub eax, edx
    rax = t337;

    // 0x14139bf02: imul eax, r10d
    rax = t338;

    // 0x14139bf06: add eax, edx
    rax = t339;

    // 0x14139bf0c: sub ecx, eax
    rcx = t340;

    // 0x14139bf12: add ecx, eax
    rcx = t339;

    // 0x14139bf1b: shr rdx, 0x20
    rdx = t341;

    // 0x14139bf30: imul rax, qword ptr [rbp - 0xa0]
    rax = t342;

    // 0x14139bf38: add rax, qword ptr [rbp - 0xa8]
    rax = t343;

    // 0x14139bf3f: add rax, qword ptr [rbp - 0x60]
    rax = t344;

    // 0x14139bf43: add rax, qword ptr [rbp - 0x50]
    rax = t345;

    // 0x14139bf47: add rax, qword ptr [rbp - 0x48]
    rax = t346;

    // 0x14139bf4b: add rax, qword ptr [rbp - 0x40]
    rax = v7880;

    // 0x14139bf4f: add rax, r13
    rax = v7888;

    // 0x14139bf52: add rax, qword ptr [rbp - 0x30]
    rax = v7896;

    // 0x14139bf56: add rax, qword ptr [rbp - 0x38]
    rax = t347;

    // 0x14139bf64: add rcx, rax
    rcx = t348;

    // 0x14139bf67: mov r12, r11
    r12 = v7281;

    // 0x14139bf71: pop rbp
    rbp = v2057;

    // 0x14045065e: mov rsp, r12
    rsp = v7930;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6574;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7152;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7198;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7213;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7262;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7958;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7958;

    // 0x1401b0df6: imul r8, rax
    r8 = t349;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8110;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t350;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8110;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t351;

    // 0x1401b0e08: mov r15, r14
    r15 = v8116;

    // 0x1401b0e0b: shr r15, cl
    r15 = t352;

    // 0x1401b0fb1: pop rbx
    rbx = v8008;

    // 0x1401b0fb2: pop rdi
    rdi = v8010;

    // 0x1401b0fb3: pop rsi
    rsi = v7978;

    // 0x1401b0fb4: pop r14
    r14 = v7970;

    // 0x1401b0fb6: pop r15
    r15 = v7994;

    // 0x14038d0ae: pop rax
    rax = v8106;

    // 0x14038d0c9: pop rax
    rax = v8396;

    // 0x14038d18b: pop rbx
    rbx = v8158;

    // 0x14038d18c: pop rax
    rax = v8443;

    // 0x141a0afc5: mov rax, qword ptr [r12]
    rax = v8792;

    // 0x14116b1c5: mov rbp, rsp
    rbp = v8924;

    // 0x14116b1cf: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v8885;

    // 0x14116b20b: mov r11, rdx
    r11 = v8993;

    // 0x14116b21b: setb sil
    rsi = t353;

    // 0x14116b235: mov r9, rdx
    r9 = v9030;

    // 0x14116b238: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8000;

    // 0x14116b25b: mov rax, rdx
    rax = v9034;

    // 0x14116b25e: sub rax, r15
    rax = t354;

    // 0x14116b26e: add rcx, rax
    rcx = t355;

    // 0x14116b27b: add rdi, rcx
    rdi = t356;

    // 0x14116b28f: mov ecx, esi
    rcx = t357;

    // 0x14116b291: or cl, r9b
    rcx = t358;

    // 0x14116b294: mov rsi, rdx
    rsi = v9034;

    // 0x14116b297: mov r8, rdx
    r8 = v9034;

    // 0x14116b2a1: neg rsi
    rsi = t359;

    // 0x14116b2ab: sub rsi, rbx
    rsi = t360;

    // 0x14116b2bb: add rdx, rsi
    rdx = t361;

    // 0x14116b2d2: add rdi, rsi
    rdi = t362;

    // 0x14116b2d5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v8167;

    // 0x14116b2eb: imul rcx, rsi
    rcx = t363;

    // 0x14116b2ef: add rdi, rcx
    rdi = t364;

    // 0x14116b2f2: sub rdi, rdx
    rdi = v9233;

    // 0x14116b2ff: add rsi, rdi
    rsi = t365;

    // 0x14116b302: add rbx, r8
    rbx = t366;

    // 0x14116b305: add rbx, rdx
    rbx = v9259;

    // 0x14116b30c: add rbx, rsi
    rbx = v9267;

    // 0x14116b31c: add rsi, rax
    rsi = t367;

    // 0x14116b329: add rdx, rsi
    rdx = t368;

    // 0x14116b339: add rsi, rax
    rsi = t369;

    // 0x14116b33c: mov rdi, r11
    rdi = v8995;

    // 0x14116b343: imul rdx, r11
    rdx = v9306;

    // 0x14116b347: sub rsi, rdx
    rsi = t370;

    // 0x14116b354: add rax, rsi
    rax = t371;

    // 0x14116b357: sub rcx, r15
    rcx = t372;

    // 0x14116b35a: mov rsi, r10
    rsi = v9053;

    // 0x14116b372: add r11, rcx
    r11 = t373;

    // 0x14116b375: sub r11, rdx
    r11 = t374;

    // 0x14116b378: lea rcx, [rdx + r15]
    rcx = t375;

    // 0x14116b380: add rcx, rax
    rcx = v9416;

    // 0x14116b387: sub r11, rax
    r11 = v9408;

    // 0x14116b394: add rax, r11
    rax = t376;

    // 0x14116b39b: mov rax, qword ptr [r12 + 0xa8]
    rax = v8430;

    // 0x14116b3d3: imul rdx, rdi
    rdx = v9499;

    // 0x14116b3ef: add r8, rdx
    r8 = v9524;

    // 0x14116b40c: mov rsi, r14
    rsi = v8946;

    // 0x14116b426: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8505;

    // 0x14116b449: add rcx, rdx
    rcx = v9641;

    // 0x14116b453: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v8870;

    // 0x14116b46c: mov r11, r14
    r11 = v9672;

    // 0x14116b476: mov rdx, r11
    rdx = v9696;

    // 0x14116b483: mov r15, r11
    r15 = v9696;

    // 0x14116b49d: mov r13, r14
    r13 = v9672;

    // 0x14116b4a7: mov rdx, r13
    rdx = v9764;

    // 0x14116b4ae: mov rdi, r13
    rdi = v9764;

    // 0x14116b4c9: mov r11, r14
    r11 = v9672;

    // 0x14116b4d3: mov rsi, r11
    rsi = v9812;

    // 0x14116b4da: mov rdx, r11
    rdx = v9812;

    // 0x14116b4f9: mov r11, qword ptr [rbp - 0x40]
    r11 = v9086;

    // 0x14116b501: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9451;

    // 0x14116b56b: mov r12, r14
    r12 = v9672;

    // 0x14116b575: mov rdx, r12
    rdx = v10031;

    // 0x14116b57c: mov rdi, r12
    rdi = v10031;

    // 0x14116b5c0: mov rdx, r14
    rdx = v10127;

    // 0x14116b5c7: mov rdi, r14
    rdi = v10127;

    // 0x14116b5fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8788;

    // 0x14116b603: mov rsi, qword ptr [rcx]
    rsi = v8825;

    // 0x14116b60d: mov rsi, qword ptr [rcx + 8]
    rsi = v8125;

    // 0x14116b618: mov rsi, qword ptr [rcx + 0x30]
    rsi = v8110;

    // 0x14116b620: mov rsi, qword ptr [rcx + 0x48]
    rsi = v7968;

    // 0x14116b62b: mov rsi, qword ptr [rcx + 0x88]
    rsi = v8164;

    // 0x14116b636: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v7988;

    // 0x14116b644: mov r9, qword ptr [rcx + 0xf0]
    r9 = v8521;

    // 0x14116b64b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v7992;

    // 0x14116b659: mov rsi, qword ptr [rcx + 0x108]
    rsi = v7996;

    // 0x14116b667: mov rsi, qword ptr [rcx + 0x128]
    rsi = v8002;

    // 0x14116b675: mov rsi, qword ptr [rcx + 0x150]
    rsi = v8518;

    // 0x14116b69f: mov rsi, qword ptr [rcx + 0x170]
    rsi = v8014;

    // 0x14116b6ad: mov rsi, qword ptr [rcx + 0x198]
    rsi = v8844;

    // 0x14116b6bb: mov rcx, qword ptr [rcx + 0x1a0]
    rcx = v8857;

    // 0x14116b6d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9376;

    // 0x14116b6d4: mov rcx, qword ptr [rcx + rsi]
    rcx = v5021;

    // 0x14116b6dc: mov rcx, qword ptr [r11 + rsi]
    rcx = v5021;

    // 0x14116b6ea: mov r12, rdx
    r12 = v10450;

    // 0x14116b6f7: mov r15, r9
    r15 = v10301;

    // 0x14116b701: mov rdx, r15
    rdx = v10465;

    // 0x14116b708: mov r14, r15
    r14 = v10465;

    // 0x14116b734: mov rdi, r9
    rdi = v10301;

    // 0x14116b73e: mov rdx, rdi
    rdx = v10524;

    // 0x14116b745: mov r8, rdi
    r8 = v10524;

    // 0x14116b78a: mov rdi, r9
    rdi = v10301;

    // 0x14116b794: mov rdx, rdi
    rdx = v10637;

    // 0x14116b79b: mov rbx, rdi
    rbx = v10637;

    // 0x14116b7a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9422;

    // 0x14116b7ac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9886;

    // 0x14116b7c8: mov rdi, r9
    rdi = v10301;

    // 0x14116b7d2: mov rdx, rdi
    rdx = v10705;

    // 0x14116b7d9: mov r9, rdi
    r9 = v10705;

    // 0x14116b827: mov r10, r14
    r10 = v10674;

    // 0x14116b82a: xor r10, r8
    r10 = v10808;

    // 0x14116b831: mov rdx, r10
    rdx = v10819;

    // 0x14116b838: mov r15, qword ptr [rbp - 0x98]
    r15 = v8946;

    // 0x14116b846: mov rdi, r10
    rdi = v10819;

    // 0x14116b867: mov rbx, r14
    rbx = v10674;

    // 0x14116b86a: xor rbx, r9
    rbx = v10889;

    // 0x14116b871: mov rdx, rbx
    rdx = v10900;

    // 0x14116b878: mov rsi, rbx
    rsi = v10900;

    // 0x14116b8a0: mov r9, r14
    r9 = v10674;

    // 0x14116b8a3: xor r9, r8
    r9 = v10962;

    // 0x14116b8aa: mov rdx, r9
    rdx = v10973;

    // 0x14116b8b1: mov r10, r9
    r10 = v10973;

    // 0x14116b8e2: mov r11, qword ptr [rbp - 0x30]
    r11 = v9965;

    // 0x14116b8ea: mov rdi, r15
    rdi = v10832;

    // 0x14116b8f8: mov r12, r15
    r12 = v10832;

    // 0x14116b8fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v8995;

    // 0x14116b910: sub rdi, r11
    rdi = v11087;

    // 0x14116b913: imul rdi, r8
    rdi = v11089;

    // 0x14116b92b: mov r9, r14
    r9 = v10674;

    // 0x14116b92e: xor r9, r8
    r9 = v11110;

    // 0x14116b935: mov rdx, r9
    rdx = v11132;

    // 0x14116b93c: mov r10, r9
    r10 = v11132;

    // 0x14116b950: mov r8, r15
    r8 = v11067;

    // 0x14116b974: mov r10, rdx
    r10 = v11208;

    // 0x14116b985: mov r9, r14
    r9 = v10674;

    // 0x14116b988: xor r9, r8
    r9 = v11228;

    // 0x14116b98f: mov rdx, r9
    rdx = v11239;

    // 0x14116b996: mov rbx, r9
    rbx = v11239;

    // 0x14116b9b4: add rdi, r11
    rdi = v11097;

    // 0x14116b9b7: mov rax, rbx
    rax = v11283;

    // 0x14116b9ce: add r13, rdi
    r13 = v11301;

    // 0x14116b9db: mov r10, qword ptr [rbp - 0x48]
    r10 = v9207;

    // 0x14116b9df: mov r8, r10
    r8 = v11343;

    // 0x14116b9e2: xor r8, rsi
    r8 = t377;

    // 0x14116b9e5: imul r8, rsi
    r8 = t378;

    // 0x14116b9e9: mov rdx, r8
    rdx = v11354;

    // 0x14116b9ec: shr rdx, 0x3c
    rdx = t379;

    // 0x14116b9f7: mov rdi, r8
    rdi = v11354;

    // 0x14116b9fc: shr rdi, cl
    rdi = t380;

    // 0x14116b9ff: mov ecx, edx
    rcx = t381;

    // 0x14116ba01: shr rdi, cl
    rdi = t382;

    // 0x14116ba04: xor rdi, r8
    rdi = t383;

    // 0x14116ba07: imul rdi, rsi
    rdi = t384;

    // 0x14116ba15: mov r8, r10
    r8 = v11343;

    // 0x14116ba18: mov r9, r10
    r9 = v11343;

    // 0x14116ba1b: xor r8, rsi
    r8 = t385;

    // 0x14116ba1e: imul r8, rsi
    r8 = t386;

    // 0x14116ba22: mov rdx, r8
    rdx = v11429;

    // 0x14116ba25: shr rdx, 0x3c
    rdx = t387;

    // 0x14116ba29: mov r10, r8
    r10 = v11429;

    // 0x14116ba2e: shr r10, cl
    r10 = t388;

    // 0x14116ba31: mov ecx, edx
    rcx = t389;

    // 0x14116ba33: shr r10, cl
    r10 = t390;

    // 0x14116ba36: xor r10, r8
    r10 = t391;

    // 0x14116ba39: imul r10, rsi
    r10 = t392;

    // 0x14116ba3d: xor r10, rdi
    r10 = t393;

    // 0x14116ba4a: xor r8, r10
    r8 = t394;

    // 0x14116ba57: mov r10, r9
    r10 = v11420;

    // 0x14116ba5a: xor r10, rsi
    r10 = t395;

    // 0x14116ba5d: imul r10, rsi
    r10 = t396;

    // 0x14116ba61: mov rdx, r10
    rdx = v11501;

    // 0x14116ba64: shr rdx, 0x3c
    rdx = t397;

    // 0x14116ba68: mov r11, r10
    r11 = v11501;

    // 0x14116ba6d: shr r11, cl
    r11 = t398;

    // 0x14116ba70: mov ecx, edx
    rcx = t399;

    // 0x14116ba72: shr r11, cl
    r11 = t400;

    // 0x14116ba75: xor r11, r10
    r11 = t401;

    // 0x14116ba78: imul r11, rsi
    r11 = t402;

    // 0x14116ba7c: xor r11, rdi
    r11 = t403;

    // 0x14116ba89: xor rcx, r11
    rcx = t404;

    // 0x14116ba8f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9032;

    // 0x14116baae: mov r14, r10
    r14 = v11596;

    // 0x14116bab1: or rcx, r8
    rcx = t405;

    // 0x14116bab4: sete bl
    rbx = t406;

    // 0x14116bac1: mov r10, r9
    r10 = v11420;

    // 0x14116bac4: xor r10, r8
    r10 = t407;

    // 0x14116bac7: imul r10, r8
    r10 = t408;

    // 0x14116bacb: mov rdx, r10
    rdx = v11622;

    // 0x14116bace: shr rdx, 0x3c
    rdx = t409;

    // 0x14116bad2: mov r11, r10
    r11 = v11622;

    // 0x14116bad7: shr r11, cl
    r11 = t410;

    // 0x14116bada: mov ecx, edx
    rcx = t411;

    // 0x14116badc: shr r11, cl
    r11 = t412;

    // 0x14116bae2: xor r11, r10
    r11 = t413;

    // 0x14116bae5: imul r11, r8
    r11 = t414;

    // 0x14116bae9: xor r11, rdi
    r11 = t415;

    // 0x14116bafb: sete dl
    rdx = t416;

    // 0x14116bafe: mov rsi, rdx
    rsi = v11698;

    // 0x14116bb0b: mov r10, r9
    r10 = v11420;

    // 0x14116bb0e: xor r10, r8
    r10 = t417;

    // 0x14116bb11: imul r10, r8
    r10 = t418;

    // 0x14116bb15: mov rdx, r10
    rdx = v11713;

    // 0x14116bb18: shr rdx, 0x3c
    rdx = t419;

    // 0x14116bb1c: mov r11, r10
    r11 = v11713;

    // 0x14116bb21: shr r11, cl
    r11 = t420;

    // 0x14116bb24: mov ecx, edx
    rcx = t421;

    // 0x14116bb26: shr r11, cl
    r11 = t422;

    // 0x14116bb32: xor r11, r10
    r11 = t423;

    // 0x14116bb35: imul r11, r8
    r11 = t424;

    // 0x14116bb39: xor r11, rdi
    r11 = t425;

    // 0x14116bb43: mov rax, r11
    rax = v11778;

    // 0x14116bb46: sub rax, r13
    rax = t426;

    // 0x14116bb49: sub rax, r14
    rax = v11798;

    // 0x14116bb4c: mov rdi, r14
    rdi = v11600;

    // 0x14116bb5d: add r9, rax
    r9 = t427;

    // 0x14116bb6a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10316;

    // 0x14116bb71: mov r11, r15
    r11 = v11839;

    // 0x14116bb74: xor r11, r10
    r11 = v11837;

    // 0x14116bb7b: mov rdx, r11
    rdx = v11850;

    // 0x14116bb82: mov rsi, r12
    rsi = v11065;

    // 0x14116bb8b: mov r8, r11
    r8 = v11850;

    // 0x14116bba5: mov r14, r15
    r14 = v11839;

    // 0x14116bba8: xor r14, rbx
    r14 = v11909;

    // 0x14116bbaf: mov rdx, r14
    rdx = v11920;

    // 0x14116bbb6: mov r11, r14
    r11 = v11920;

    // 0x14116bbdb: mov rbx, r15
    rbx = v11839;

    // 0x14116bbde: xor rbx, r10
    rbx = v11975;

    // 0x14116bbe5: mov rdx, rbx
    rdx = v11986;

    // 0x14116bbec: mov r14, rbx
    r14 = v11986;

    // 0x14116bc24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9053;

    // 0x14116bc2f: add r10, r13
    r10 = v11333;

    // 0x14116bc5a: mov rdi, r15
    rdi = v11839;

    // 0x14116bc5d: xor r15, r14
    r15 = v12116;

    // 0x14116bc64: mov rdx, r15
    rdx = v12127;

    // 0x14116bc6b: mov r12, r15
    r12 = v12127;

    // 0x14116bc97: mov rsi, rdx
    rsi = v12202;

    // 0x14116bca4: xor rdi, r14
    rdi = v12206;

    // 0x14116bcab: mov rdx, rdi
    rdx = v12215;

    // 0x14116bcb2: mov r12, rdi
    r12 = v12215;

    // 0x14116bcd5: mov rax, r12
    rax = v12268;

    // 0x14116bcdb: sub rax, qword ptr [rbp - 0x58]
    rax = v12288;

    // 0x14116bcdf: sub rax, r9
    rax = v12296;

    // 0x14116bce2: sub rax, r11
    rax = v12304;

    // 0x14116bcf9: add r10, r11
    r10 = v12330;

    // 0x14116bd0d: mov r8, rsi
    r8 = v12250;

    // 0x14116bd14: add rax, rcx
    rax = v12348;

    // 0x14116bd25: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10236;

    // 0x14116bd2c: imul rax, rdx
    rax = t428;

    // 0x14116bd3a: imul rcx, rdx
    rcx = t429;

    // 0x14116bd3e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10500;

    // 0x14116bd45: sub rdx, rdi
    rdx = v12394;

    // 0x14116bd58: or rsi, qword ptr [rbp - 0x30]
    rsi = v11208;

    // 0x14116bd64: add rdi, rsi
    rdi = v12454;

    // 0x14116bd67: mov r13, qword ptr [rbp - 0x38]
    r13 = v10674;

    // 0x14116bd6b: sub r13, rdi
    r13 = v12466;

    // 0x14116bd73: add rsi, r13
    rsi = v12476;

    // 0x14116bd76: sub rdx, rsi
    rdx = v12408;

    // 0x14116bd79: sub rax, rdi
    rax = v12396;

    // 0x14116bd7c: sub rax, r13
    rax = v12496;

    // 0x14116bd7f: sub rcx, rdi
    rcx = v12402;

    // 0x14116bd82: sub rcx, r13
    rcx = v12512;

    // 0x14116bd85: add r13, rdi
    r13 = v12458;

    // 0x14116bd88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11749;

    // 0x14116bd90: sub rax, rdx
    rax = v12504;

    // 0x14116bd93: sub rcx, rdx
    rcx = v12520;

    // 0x14116bd96: add r13, rdx
    r13 = v12538;

    // 0x14116bd9e: sub rcx, rax
    rcx = v12550;

    // 0x14116bda1: add r13, rax
    r13 = v12566;

    // 0x14116bda8: add r13, rcx
    r13 = v12586;

    // 0x14116bdb5: mov r8, qword ptr [rbp - 0x98]
    r8 = v8946;

    // 0x14116bdbf: mov rax, qword ptr [rbp - 0x88]
    rax = v9139;

    // 0x14116bdc6: sub rax, rsi
    rax = t430;

    // 0x14116bdd3: add r11, rax
    r11 = t431;

    // 0x14116bdd6: mov al, byte ptr [rbp - 1]
    rax = t432;

    // 0x14116bdd9: or al, r9b
    rax = t433;

    // 0x14116bde4: or r9, rdi
    r9 = v12640;

    // 0x14116bde7: mov rax, qword ptr [rbp - 0x60]
    rax = v10249;

    // 0x14116bdeb: add rax, r11
    rax = t434;

    // 0x14116bdee: imul r9, rax
    r9 = v12656;

    // 0x14116bdf2: mov r14, qword ptr [rbp - 0x50]
    r14 = v10424;

    // 0x14116bdf6: mov rax, r14
    rax = v12668;

    // 0x14116bdf9: neg rax
    rax = t435;

    // 0x14116be06: and rax, rcx
    rax = t436;

    // 0x14116be09: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10437;

    // 0x14116be10: mov rdx, r12
    rdx = v12689;

    // 0x14116be13: sub rdx, r14
    rdx = t437;

    // 0x14116be16: and rdx, rcx
    rdx = t438;

    // 0x14116be25: shr r12, 0x26
    r12 = t439;

    // 0x14116be29: mov rcx, r14
    rcx = v12668;

    // 0x14116be2c: shr rcx, 0x26
    rcx = t440;

    // 0x14116be33: adc r12d, 0
    r12 = t441;

    // 0x14116be3b: adc r12d, -1
    r12 = t442;

    // 0x14116be3f: sub r12d, ecx
    r12 = t443;

    // 0x14116be42: shl r12, 0x26
    r12 = t444;

    // 0x14116be46: or r12, rdx
    r12 = t445;

    // 0x14116be53: mov rdi, r12
    rdi = v12795;

    // 0x14116be56: and rdi, rax
    rdi = t446;

    // 0x14116be63: mov rax, rdi
    rax = v12806;

    // 0x14116be66: mul r10
    rax = t447;
    rdx = t448;

    // 0x14116be69: mov r14, rdx
    r14 = v12818;

    // 0x14116be6c: imul rdi, rdi, 0xd6bf94d
    rdi = t449;

    // 0x14116be73: mov rbx, rdi
    rbx = v12824;

    // 0x14116be76: shr rbx, 0x1c
    rbx = t450;

    // 0x14116be7a: mov rdx, rdi
    rdx = v12824;

    // 0x14116be7d: shl rdx, 0x24
    rdx = t451;

    // 0x14116be81: add rdx, rax
    rdx = t452;

    // 0x14116be84: adc rbx, r14
    rbx = t453;

    // 0x14116be8c: mov r8, rbx
    r8 = v12854;

    // 0x14116be8f: and r8, rcx
    r8 = t454;

    // 0x14116be92: shr r12, 0x24
    r12 = t455;

    // 0x14116be96: imul r15, r12, 0xd6bf94d
    r15 = t456;

    // 0x14116be9d: imul r12, r10
    r12 = t457;

    // 0x14116bea1: mov r10, r12
    r10 = v12884;

    // 0x14116bea4: shr r10, 0x1c
    r10 = t458;

    // 0x14116bea8: mov rcx, r12
    rcx = v12884;

    // 0x14116beab: shl rcx, 0x24
    rcx = t459;

    // 0x14116beaf: add rcx, rdx
    rcx = t460;

    // 0x14116beb2: adc r10, rbx
    r10 = t461;

    // 0x14116beb5: shr rdi, 0x24
    rdi = t462;

    // 0x14116beb9: add rdi, r15
    rdi = t463;

    // 0x14116bebc: shr r12, 0x24
    r12 = t464;

    // 0x14116bec0: add r12, rdi
    r12 = t465;

    // 0x14116bec8: and r10, rdi
    r10 = t466;

    // 0x14116bece: mov rax, r8
    rax = v12866;

    // 0x14116bed1: sbb rax, r14
    rax = t467;

    // 0x14116bed4: setb al
    rax = t468;

    // 0x14116beda: mov rcx, r10
    rcx = v12954;

    // 0x14116bedd: sbb rcx, r8
    rcx = t469;

    // 0x14116bee0: movzx eax, al
    rax = t470;

    // 0x14116bee3: adc rax, r12
    rax = t471;

    // 0x14116bee6: shl rax, 8
    rax = t472;

    // 0x14116beea: or rax, r10
    rax = t473;

    // 0x14116beed: mov cl, byte ptr [rbp - 1]
    rcx = t474;

    // 0x14116bef0: shr rax, cl
    rax = t475;

    // 0x14116befd: imul rcx, qword ptr [rbp - 0x60]
    rcx = t476;

    // 0x14116bf02: sub r11, r9
    r11 = t477;

    // 0x14116bf05: add rax, r11
    rax = t478;

    // 0x14116bf08: add rcx, r11
    rcx = t479;

    // 0x14116bf0b: add rsi, qword ptr [rbp - 0x90]
    rsi = t480;

    // 0x14116bf12: add rsi, r9
    rsi = t481;

    // 0x14116bf15: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12090;

    // 0x14116bf1d: sub rcx, rax
    rcx = v13056;

    // 0x14116bf20: add rsi, rax
    rsi = v13072;

    // 0x14116bf2d: add rdi, rsi
    rdi = t482;

    // 0x14116bf30: mov rax, qword ptr [rbp - 0x20]
    rax = v12250;

    // 0x14116bf38: add rdi, rcx
    rdi = v13104;

    // 0x14116bf42: mov rsi, rax
    rsi = v13112;

    // 0x14116bf45: mov rdi, rax
    rdi = v13112;

    // 0x14116bf48: or rsi, rdx
    rsi = v13080;

    // 0x14116bf55: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9207;

    // 0x14116bf59: imul rax, rcx
    rax = t483;

    // 0x14116bf68: add rax, rcx
    rax = v13150;

    // 0x14116bf79: mov rax, qword ptr [rbp - 0x70]
    rax = v10275;

    // 0x14116bf7d: imul rcx, rax
    rcx = t484;

    // 0x14116bf85: add rcx, rax
    rcx = v13192;

    // 0x14116bf8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v10288;

    // 0x14116bf93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10424;

    // 0x14116bf97: sub rcx, rax
    rcx = t485;

    // 0x14116bfa8: imul r15, rax
    r15 = t486;

    // 0x14116bfac: add rax, rcx
    rax = v13221;

    // 0x14116bfaf: sub r15, rcx
    r15 = v13239;

    // 0x14116bfb6: add r15, rax
    r15 = v13243;

    // 0x14116bfc3: mov rax, qword ptr [rbp - 0x100]
    rax = v10407;

    // 0x14116bfce: mov r11, rcx
    r11 = v13275;

    // 0x14116bfe3: mov r9, qword ptr [rbp - 0x40]
    r9 = v10301;

    // 0x14116bffb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10602;

    // 0x14116c004: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11069;

    // 0x14116c008: or rdi, qword ptr [rbp - 0x18]
    rdi = v13345;

    // 0x14116c013: or rdi, qword ptr [rbp - 0x80]
    rdi = v13354;

    // 0x14116c01e: or rdi, rcx
    rdi = v13368;

    // 0x14116c021: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10674;

    // 0x14116c025: mov rsi, rcx
    rsi = v13382;

    // 0x14116c041: mov rdx, rsi
    rdx = v13399;

    // 0x14116c048: add rdx, rax
    rdx = v13393;

    // 0x14116c04b: mov rax, rcx
    rax = v13382;

    // 0x14116c062: mov rcx, r8
    rcx = v13431;

    // 0x14116c069: add rcx, rdx
    rcx = v13412;

    // 0x14116c06c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11208;

    // 0x14116c070: or rdx, qword ptr [rbp - 0x10]
    rdx = v11749;

    // 0x14116c078: or rdi, rdx
    rdi = v13375;

    // 0x14116c07b: imul rdi, r9
    rdi = v13300;

    // 0x14116c089: mov r10, rsi
    r10 = v13399;

    // 0x14116c094: add rsi, rax
    rsi = v13502;

    // 0x14116c09a: mov r11, r10
    r11 = v13531;

    // 0x14116c0a9: mov rax, r11
    rax = v13543;

    // 0x14116c0ac: sbb rax, rdx
    rax = v13558;

    // 0x14116c0b2: mov rbx, r8
    rbx = v13431;

    // 0x14116c0bd: add r8, rsi
    r8 = v13523;

    // 0x14116c0c9: mov rdx, rbx
    rdx = v13602;

    // 0x14116c0cc: sbb rdx, r11
    rdx = v13617;

    // 0x14116c0d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v10500;

    // 0x14116c0dd: mov rcx, rax
    rcx = v13637;

    // 0x14116c0ee: mov r8, rsi
    r8 = v13655;

    // 0x14116c0fc: add r8, rdx
    r8 = v13668;

    // 0x14116c103: mov r9, rcx
    r9 = v13680;

    // 0x14116c10a: add r9, r8
    r9 = v13672;

    // 0x14116c10d: mov r14, r10
    r14 = v13629;

    // 0x14116c117: mov r8, rax
    r8 = v13710;

    // 0x14116c11a: mov r11, rdx
    r11 = v13711;

    // 0x14116c11d: mov rax, rcx
    rax = v13680;

    // 0x14116c128: add rcx, r8
    rcx = v13715;

    // 0x14116c12e: mov rdx, rax
    rdx = v13743;

    // 0x14116c13d: mov r8, rdx
    r8 = v13755;

    // 0x14116c140: sbb r8, r11
    r8 = v13770;

    // 0x14116c147: mov r8, rsi
    r8 = v13655;

    // 0x14116c152: add rsi, rcx
    rsi = v13735;

    // 0x14116c163: mov rax, r8
    rax = v13816;

    // 0x14116c166: sbb rax, rdx
    rax = v13831;

    // 0x14116c169: mov rax, qword ptr [rbp - 0x170]
    rax = v9653;

    // 0x14116c170: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9903;

    // 0x14116c177: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9930;

    // 0x14116c182: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8788;

    // 0x14116c189: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12373;

    // 0x14116c196: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13118;

    // 0x14116c1a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13171;

    // 0x14116c1ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13202;

    // 0x14116c1c6: mov rax, rdx
    rax = v13936;

    // 0x14116c1d0: add rax, qword ptr [rbp - 0x50]
    rax = v13283;

    // 0x14116c1d7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13300;

    // 0x14116c1de: mov r11, qword ptr [rbp - 0x28]
    r11 = v12090;

    // 0x14116c1e6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13483;

    // 0x14116c1ea: add rsi, rax
    rsi = v13993;

    // 0x14116c1ed: sub rcx, rax
    rcx = v13979;

    // 0x14116c1f0: mov r13, qword ptr [rbp - 0x20]
    r13 = v12250;

    // 0x14116c1f8: add rcx, rsi
    rcx = v13995;

    // 0x14116c20d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10303;

    // 0x14116c214: imul rax, rcx
    rax = t487;

    // 0x14116c218: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13141;

    // 0x14116c223: add rax, rcx
    rax = v14038;

    // 0x14116c22a: or r10, rbx
    r10 = v13602;

    // 0x14116c22d: mov cl, byte ptr [rbp - 1]
    rcx = t488;

    // 0x14116c23b: mov al, byte ptr [rbp - 2]
    rax = t489;

    // 0x14116c23e: or al, byte ptr [rbp - 3]
    rax = t490;

    // 0x14116c247: or rdi, r13
    rdi = v14103;

    // 0x14116c24a: mov rax, qword ptr [rbp - 0xa0]
    rax = v10316;

    // 0x14116c251: sub rax, r10
    rax = v14117;

    // 0x14116c258: add rax, r10
    rax = v14074;

    // 0x14116c267: or rdx, r8
    rdx = v13816;

    // 0x14116c26d: mov rax, qword ptr [rbp - 0x130]
    rax = v10329;

    // 0x14116c274: sub rax, rdx
    rax = v14171;

    // 0x14116c27b: add rax, rdx
    rax = v14164;

    // 0x14116c290: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10342;

    // 0x14116c297: imul rax, rcx
    rax = t491;

    // 0x14116c29f: add rax, rcx
    rax = v14206;

    // 0x14116c2bb: mov r8, qword ptr [rbp - 0x150]
    r8 = v10368;

    // 0x14116c2cf: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10355;

    // 0x14116c2e9: imul rsi, rdi
    rsi = v14276;

    // 0x14116c2ed: imul rdx, rdi
    rdx = v14268;

    // 0x14116c32b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10381;

    // 0x14116c332: imul rax, rcx
    rax = t492;

    // 0x14116c336: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10674;

    // 0x14116c33a: sub rcx, rdx
    rcx = v14352;

    // 0x14116c33d: mov r8, qword ptr [rbp - 0x78]
    r8 = v12436;

    // 0x14116c345: add rdx, r8
    rdx = v14370;

    // 0x14116c348: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10262;

    // 0x14116c34f: sub rsi, rdx
    rsi = v14382;

    // 0x14116c352: mov rdi, rdx
    rdi = v14374;

    // 0x14116c35a: add r8, rsi
    r8 = v14394;

    // 0x14116c35d: sub rcx, r8
    rcx = v14360;

    // 0x14116c360: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11749;

    // 0x14116c364: or rdx, r11
    rdx = v13987;

    // 0x14116c36b: sub rax, rdi
    rax = v14354;

    // 0x14116c36e: sub rax, rsi
    rax = v14427;

    // 0x14116c371: add rsi, rdi
    rsi = v14392;

    // 0x14116c374: sub rax, rcx
    rax = v14435;

    // 0x14116c377: add rsi, rcx
    rsi = v14423;

    // 0x14116c37e: add rsi, rax
    rsi = v14467;

    // 0x14116c393: mov rsi, qword ptr [rbp - 0x178]
    rsi = v10394;

    // 0x14116c39a: mov rcx, rsi
    rcx = v14492;

    // 0x14116c3b8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10223;

    // 0x14116c3bf: mov rax, rdx
    rax = v14549;

    // 0x14116c3c5: mov r8, rsi
    r8 = v14542;

    // 0x14116c3dc: mov r15, qword ptr [rbp - 0x118]
    r15 = v11283;

    // 0x14116c3e3: mov r14, qword ptr [rbp - 0xf0]
    r14 = v11778;

    // 0x14116c3ea: sub r14, r15
    r14 = t493;

    // 0x14116c3f0: mov r13, qword ptr [rbp - 0x188]
    r13 = v9618;

    // 0x14116c3fa: mov r10, qword ptr [rbp - 0x128]
    r10 = v10871;

    // 0x14116c405: add r8, rcx
    r8 = v14561;

    // 0x14116c415: mov r9, qword ptr [rbp - 0x60]
    r9 = v13454;

    // 0x14116c41d: mov rdi, rdx
    rdi = v14603;

    // 0x14116c423: add r8, rsi
    r8 = v14617;

    // 0x14116c426: sub rdi, rsi
    rdi = v14643;

    // 0x14116c429: add rsi, rcx
    rsi = v14613;

    // 0x14116c42c: sub rax, rsi
    rax = v14553;

    // 0x14116c44f: add r8, rsi
    r8 = v14651;

    // 0x14116c452: sub rax, rsi
    rax = v14683;

    // 0x14116c462: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12250;

    // 0x14116c46a: add rsi, r8
    rsi = v14707;

    // 0x14116c489: add rdx, rax
    rdx = v14772;

    // 0x14116c4b0: add rax, r14
    rax = t494;

    // 0x14116c4b3: mov r14, qword ptr [rbp - 0x10]
    r14 = v11749;

    // 0x14116c4c8: add rcx, rax
    rcx = v14830;

    // 0x14116c4f9: add rcx, rsi
    rcx = v14869;

    // 0x14116c4fc: imul rcx, qword ptr [rbp - 0x68]
    rcx = v14871;

    // 0x14116c517: sub rsi, rdi
    rsi = v14883;

    // 0x14116c52c: sub rsi, r8
    rsi = v14899;

    // 0x14116c536: sub rsi, rdx
    rsi = v14921;

    // 0x14116c54a: sub rsi, r9
    rsi = v14941;

    // 0x14116c55e: add rax, r13
    rax = v14601;

    // 0x14116c564: add rax, rdi
    rax = v14993;

    // 0x14116c567: add rax, r8
    rax = v15001;

    // 0x14116c56a: add rax, rdx
    rax = v15009;

    // 0x14116c56d: add rax, r9
    rax = v15017;

    // 0x14116c570: add rax, r10
    rax = v15025;

    // 0x14116c58b: pop rbp
    rbp = v8000;

    // 0x14047a534: mov rsp, r12
    rsp = v13858;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12590;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13884;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7968;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13897;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13910;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13263;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14017;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14050;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8170;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14131;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8000;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14185;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14216;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8161;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14471;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140088fcd: mov rsi, rdx
    rsi = v15141;

    // 0x140088fd0: mov rdi, rcx
    rdi = v15085;

    // 0x140088fdd: movabs r8, 0xa991e937b476d3ed
    r8 = 0xa991e937b476d3ed;

    // 0x140088ffb: mov r9, rcx
    r9 = v15085;

    // 0x140088ffe: imul r9, rax
    r9 = 0x0;

    // 0x140089002: mov r15, r9
    r15 = v15281;

    // 0x140089009: mov rcx, r9
    rcx = v15281;

    // 0x140089013: xor r15, r9
    r15 = v15303;

    // 0x14008901a: xor r15, rdi
    r15 = v15317;

    // 0x1400890a0: xor rdi, r8
    rdi = v15273;

    // 0x1400890a3: xor rdi, rdx
    rdi = v15342;

    // 0x1400890b1: sub rax, r15
    rax = v15360;

    // 0x1400890b4: mov rcx, rdi
    rcx = v15349;

    // 0x1400890b7: mov rdx, rsi
    rdx = v15267;

    // 0x1400890be: pop rbx
    rbx = v15135;

    // 0x1400890bf: pop rbp
    rbp = v15127;

    // 0x1400890c0: pop rdi
    rdi = v15137;

    // 0x1400890c1: pop rsi
    rsi = v15105;

    // 0x1400890c2: pop r12
    r12 = v15095;

    // 0x1400890c4: pop r13
    r13 = v15119;

    // 0x1400890c6: pop r14
    r14 = v15097;

    // 0x1400890c8: pop r15
    r15 = v15121;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t530;
    *(uint8_t*)0x7fff001fef2e = t531;
    *(uint8_t*)0x7fff001fef2d = t532;
    *(uint8_t*)0x7fff001fef2c = t533;
    *(uint8_t*)0x7fff001fef2b = t534;
    *(uint8_t*)0x7fff001fef2a = t535;
    *(uint8_t*)0x7fff001fef29 = t536;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t537;
    *(uint8_t*)0x7fff001fef3e = t538;
    *(uint8_t*)0x7fff001fef3d = t539;
    *(uint8_t*)0x7fff001fef3c = t540;
    *(uint8_t*)0x7fff001fef3b = t541;
    *(uint8_t*)0x7fff001fef3a = t542;
    *(uint8_t*)0x7fff001fef39 = t543;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t544;
    *(uint8_t*)0x7fff001fef46 = t545;
    *(uint8_t*)0x7fff001fef45 = t546;
    *(uint8_t*)0x7fff001fef44 = t547;
    *(uint8_t*)0x7fff001fef43 = t548;
    *(uint8_t*)0x7fff001fef42 = t549;
    *(uint8_t*)0x7fff001fef41 = t550;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t558;
    *(uint8_t*)0x7fff001fef96 = t559;
    *(uint8_t*)0x7fff001fef95 = t560;
    *(uint8_t*)0x7fff001fef94 = t561;
    *(uint8_t*)0x7fff001fef93 = t562;
    *(uint8_t*)0x7fff001fef92 = t563;
    *(uint8_t*)0x7fff001fef91 = t564;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t565;
    *(uint8_t*)0x7fff001fef9e = t566;
    *(uint8_t*)0x7fff001fef9d = t567;
    *(uint8_t*)0x7fff001fef9c = t568;
    *(uint8_t*)0x7fff001fef9b = t569;
    *(uint8_t*)0x7fff001fef9a = t570;
    *(uint8_t*)0x7fff001fef99 = t571;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140402e8d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141850403: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141850414: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14139af50: push rbp
    *(uint8_t*)0x7fff001fee37 = t551;
    *(uint8_t*)0x7fff001fee36 = t552;
    *(uint8_t*)0x7fff001fee35 = t553;
    *(uint8_t*)0x7fff001fee34 = t554;
    *(uint8_t*)0x7fff001fee33 = t555;
    *(uint8_t*)0x7fff001fee32 = t556;
    *(uint8_t*)0x7fff001fee31 = t557;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14139af7f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb2057357ebfd86fc;

    // 0x14139af85: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x14139afe1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x14139aff5: mov ecx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14139b020: mov ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x14139b040: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t581;
    *(uint8_t*)0x7fff001fee1e = t582;
    *(uint8_t*)0x7fff001fee1d = t583;
    *(uint8_t*)0x7fff001fee1c = t584;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x14139b05a: mov ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x14139b099: mov ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x14139b0d4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t594;
    *(uint8_t*)0x7fff001fede2 = t595;
    *(uint8_t*)0x7fff001fede1 = t596;
    *(uint64_t*)0x7fff001fede0 = v3202;

    // 0x14139b0e5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t597;
    *(uint8_t*)0x7fff001fedee = t598;
    *(uint8_t*)0x7fff001feded = t599;
    *(uint8_t*)0x7fff001fedec = t600;
    *(uint8_t*)0x7fff001fedeb = t601;
    *(uint8_t*)0x7fff001fedea = t602;
    *(uint8_t*)0x7fff001fede9 = t603;
    *(uint64_t*)0x7fff001fede8 = v3231;

    // 0x14139b0ec: and edx, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x14139b0ee: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t605;
    *(uint8_t*)0x7fff001fedae = t606;
    *(uint8_t*)0x7fff001fedad = t607;
    *(uint8_t*)0x7fff001fedac = t608;
    *(uint8_t*)0x7fff001fedab = t609;
    *(uint8_t*)0x7fff001fedaa = t610;
    *(uint8_t*)0x7fff001feda9 = t611;
    *(uint64_t*)0x7fff001feda8 = v3252;

    // 0x14139b111: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x81cec504b26d97a;

    // 0x14139b11b: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v3295;

    // 0x14139b126: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3310;

    // 0x14139b12f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t612;
    *(uint8_t*)0x7fff001fedf6 = t613;
    *(uint8_t*)0x7fff001fedf5 = t614;
    *(uint8_t*)0x7fff001fedf4 = t615;
    *(uint8_t*)0x7fff001fedf3 = t616;
    *(uint8_t*)0x7fff001fedf2 = t617;
    *(uint8_t*)0x7fff001fedf1 = t618;
    *(uint64_t*)0x7fff001fedf0 = v3323;

    // 0x14139b138: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v3336;

    // 0x14139b14c: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3351;

    // 0x14139b15b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3364;

    // 0x14139b167: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t626;
    *(uint8_t*)0x7fff001fecfe = t627;
    *(uint8_t*)0x7fff001fecfd = t628;
    *(uint8_t*)0x7fff001fecfc = t629;
    *(uint8_t*)0x7fff001fecfb = t630;
    *(uint8_t*)0x7fff001fecfa = t631;
    *(uint8_t*)0x7fff001fecf9 = t632;
    *(uint64_t*)0x7fff001fecf8 = v3377;

    // 0x14139b176: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t633;
    *(uint8_t*)0x7fff001fedb6 = t634;
    *(uint8_t*)0x7fff001fedb5 = t635;
    *(uint8_t*)0x7fff001fedb4 = t636;
    *(uint8_t*)0x7fff001fedb3 = t637;
    *(uint8_t*)0x7fff001fedb2 = t638;
    *(uint8_t*)0x7fff001fedb1 = t639;
    *(uint64_t*)0x7fff001fedb0 = v3390;

    // 0x14139b182: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t640;
    *(uint8_t*)0x7fff001fed06 = t641;
    *(uint8_t*)0x7fff001fed05 = t642;
    *(uint8_t*)0x7fff001fed04 = t643;
    *(uint8_t*)0x7fff001fed03 = t644;
    *(uint8_t*)0x7fff001fed02 = t645;
    *(uint8_t*)0x7fff001fed01 = t646;
    *(uint64_t*)0x7fff001fed00 = v3403;

    // 0x14139b1b4: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3418;

    // 0x14139b1bc: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14139b1c9: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14139b1e4: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b21c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v3630;

    // 0x14139b29d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t654;
    *(uint8_t*)0x7fff001fee06 = t655;
    *(uint8_t*)0x7fff001fee05 = t656;
    *(uint8_t*)0x7fff001fee04 = t657;
    *(uint8_t*)0x7fff001fee03 = t658;
    *(uint8_t*)0x7fff001fee02 = t659;
    *(uint8_t*)0x7fff001fee01 = t660;
    *(uint64_t*)0x7fff001fee00 = v3795;

    // 0x14139b2e6: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3872;

    // 0x14139b314: mov ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14139b343: mov ecx, edx
    *(bytes<0>*)<sym> = t662;

    // 0x14139b371: mov ecx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x14139b3a7: mov ecx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x14139b3bc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t665;
    *(uint8_t*)0x7fff001fed2e = t666;
    *(uint8_t*)0x7fff001fed2d = t667;
    *(uint8_t*)0x7fff001fed2c = t668;
    *(uint8_t*)0x7fff001fed2b = t669;
    *(uint8_t*)0x7fff001fed2a = t670;
    *(uint8_t*)0x7fff001fed29 = t671;
    *(uint64_t*)0x7fff001fed28 = v4117;

    // 0x14139b3da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t672;
    *(uint8_t*)0x7fff001fee0e = t673;
    *(uint8_t*)0x7fff001fee0d = t674;
    *(uint8_t*)0x7fff001fee0c = t675;
    *(uint8_t*)0x7fff001fee0b = t676;
    *(uint8_t*)0x7fff001fee0a = t677;
    *(uint8_t*)0x7fff001fee09 = t678;
    *(uint64_t*)0x7fff001fee08 = v4157;

    // 0x14139b3e1: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t679;
    *(uint8_t*)0x7fff001fed16 = t680;
    *(uint8_t*)0x7fff001fed15 = t681;
    *(uint8_t*)0x7fff001fed14 = t682;
    *(uint8_t*)0x7fff001fed13 = t683;
    *(uint8_t*)0x7fff001fed12 = t684;
    *(uint8_t*)0x7fff001fed11 = t685;
    *(uint64_t*)0x7fff001fed10 = v4175;

    // 0x14139b420: mov ecx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x14139b43c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t687;
    *(uint8_t*)0x7fff001fed3e = t688;
    *(uint8_t*)0x7fff001fed3d = t689;
    *(uint8_t*)0x7fff001fed3c = t690;
    *(uint8_t*)0x7fff001fed3b = t691;
    *(uint8_t*)0x7fff001fed3a = t692;
    *(uint8_t*)0x7fff001fed39 = t693;
    *(uint64_t*)0x7fff001fed38 = v4284;

    // 0x14139b44b: and ecx, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x14139b450: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t695;
    *(uint8_t*)0x7fff001fed96 = t696;
    *(uint8_t*)0x7fff001fed95 = t697;
    *(uint8_t*)0x7fff001fed94 = t698;
    *(uint8_t*)0x7fff001fed93 = t699;
    *(uint8_t*)0x7fff001fed92 = t700;
    *(uint8_t*)0x7fff001fed91 = t701;
    *(uint64_t*)0x7fff001fed90 = v4307;

    // 0x14139b477: mov ecx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x14139b486: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t703;
    *(uint8_t*)0x7fff001fed0e = t704;
    *(uint8_t*)0x7fff001fed0d = t705;
    *(uint8_t*)0x7fff001fed0c = t706;
    *(uint8_t*)0x7fff001fed0b = t707;
    *(uint8_t*)0x7fff001fed0a = t708;
    *(uint8_t*)0x7fff001fed09 = t709;
    *(uint64_t*)0x7fff001fed08 = v4381;

    // 0x14139b4dc: mov ecx, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14139b50a: mov ecx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14139b51f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4572;

    // 0x14139b546: cmp r15, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x14139b54c: mov edi, edx
    *(bytes<0>*)<sym> = t713;

    // 0x14139b54e: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbc = t714;
    *(uint32_t*)0x7fff001fedbc = t713;

    // 0x14139b574: mov ecx, edx
    *(bytes<0>*)<sym> = t715;

    // 0x14139b582: and ebx, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x14139b594: cmp r14, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x14139b59a: mov edi, edx
    *(bytes<0>*)<sym> = t718;

    // 0x14139b59c: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = t718;

    // 0x14139b5c2: mov ecx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x14139b5db: cmp r15, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x14139b5f8: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc4 = t721;
    *(uint32_t*)0x7fff001fedc4 = t722;

    // 0x14139b5fd: and edx, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x14139b5ff: and edx, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x14139b604: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t725;
    *(uint8_t*)0x7fff001fed56 = t726;
    *(uint8_t*)0x7fff001fed55 = t727;
    *(uint8_t*)0x7fff001fed54 = t728;
    *(uint8_t*)0x7fff001fed53 = t729;
    *(uint8_t*)0x7fff001fed52 = t730;
    *(uint8_t*)0x7fff001fed51 = t731;
    *(uint64_t*)0x7fff001fed50 = v4843;

    // 0x14139b62e: mov ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x14139b63d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t733;
    *(uint8_t*)0x7fff001fedde = t734;
    *(uint8_t*)0x7fff001feddd = t735;
    *(uint8_t*)0x7fff001feddc = t736;
    *(uint8_t*)0x7fff001feddb = t737;
    *(uint8_t*)0x7fff001fedda = t738;
    *(uint8_t*)0x7fff001fedd9 = t739;
    *(uint64_t*)0x7fff001fedd8 = v4919;

    // 0x14139b647: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t740;
    *(uint8_t*)0x7fff001fed6e = t741;
    *(uint8_t*)0x7fff001fed6d = t742;
    *(uint8_t*)0x7fff001fed6c = t743;
    *(uint8_t*)0x7fff001fed6b = t744;
    *(uint8_t*)0x7fff001fed6a = t745;
    *(uint8_t*)0x7fff001fed69 = t746;
    *(uint64_t*)0x7fff001fed68 = v4600;

    // 0x14139b662: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t747;
    *(uint8_t*)0x7fff001fed66 = t748;
    *(uint8_t*)0x7fff001fed65 = t749;
    *(uint8_t*)0x7fff001fed64 = t750;
    *(uint8_t*)0x7fff001fed63 = t751;
    *(uint8_t*)0x7fff001fed62 = t752;
    *(uint8_t*)0x7fff001fed61 = t753;
    *(uint64_t*)0x7fff001fed60 = v4976;

    // 0x14139b677: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t754;
    *(uint8_t*)0x7fff001fed5e = t755;
    *(uint8_t*)0x7fff001fed5d = t756;
    *(uint8_t*)0x7fff001fed5c = t757;
    *(uint8_t*)0x7fff001fed5b = t758;
    *(uint8_t*)0x7fff001fed5a = t759;
    *(uint8_t*)0x7fff001fed59 = t760;
    *(uint64_t*)0x7fff001fed58 = v5002;

    // 0x14139b681: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t761;
    *(uint8_t*)0x7fff001fed76 = t762;
    *(uint8_t*)0x7fff001fed75 = t763;
    *(uint8_t*)0x7fff001fed74 = t764;
    *(uint8_t*)0x7fff001fed73 = t765;
    *(uint8_t*)0x7fff001fed72 = t766;
    *(uint8_t*)0x7fff001fed71 = t767;
    *(uint64_t*)0x7fff001fed70 = v5021;

    // 0x14139b698: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5050;

    // 0x14139b6ca: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5067;

    // 0x14139b6e1: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b6e9: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b719: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b72a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b73a: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14139b7db: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8f5ab176be958e46;

    // 0x14139b821: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc6c569d7eba601ed;

    // 0x14139b86b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdf8807116ef0aee0;

    // 0x14139b87f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5722;

    // 0x14139b8b5: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v5795;

    // 0x14139b8fd: mov ecx, edx
    *(bytes<0>*)<sym> = t768;

    // 0x14139b92c: mov ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x14139b94c: cmp r12, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x14139b976: mov ecx, edx
    *(bytes<0>*)<sym> = t771;

    // 0x14139b990: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001ff008 = v6034;

    // 0x14139b9ae: cmp r12, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x14139b9d8: mov ecx, edx
    *(bytes<0>*)<sym> = t773;

    // 0x14139b9f3: cmp r12, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x14139b9fa: and edi, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x14139ba20: mov ecx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x14139ba7b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t777;
    *(uint8_t*)0x7fff001fedfe = t778;
    *(uint8_t*)0x7fff001fedfd = t779;
    *(uint8_t*)0x7fff001fedfc = t780;
    *(uint8_t*)0x7fff001fedfb = t781;
    *(uint8_t*)0x7fff001fedfa = t782;
    *(uint8_t*)0x7fff001fedf9 = t783;
    *(uint64_t*)0x7fff001fedf8 = v6345;

    // 0x14139bac0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t784;
    *(uint8_t*)0x7fff001fee1e = t785;
    *(uint8_t*)0x7fff001fee1d = t786;
    *(uint8_t*)0x7fff001fee1c = t787;
    *(uint8_t*)0x7fff001fee1b = t788;
    *(uint8_t*)0x7fff001fee1a = t789;
    *(uint8_t*)0x7fff001fee19 = t790;
    *(uint64_t*)0x7fff001fee18 = v6398;

    // 0x14139bae6: mov r8d, eax
    *(bytes<0>*)<sym> = t791;

    // 0x14139baec: movzx r8d, r8b
    *(bytes<0>*)<sym> = t792;
    *(bytes<0>*)<sym> = t793;

    // 0x14139bb53: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t794;
    *(uint8_t*)0x7fff001fee46 = t795;
    *(uint8_t*)0x7fff001fee45 = t796;
    *(uint8_t*)0x7fff001fee44 = t797;
    *(uint8_t*)0x7fff001fee43 = t798;
    *(uint8_t*)0x7fff001fee42 = t799;
    *(uint8_t*)0x7fff001fee41 = t800;
    *(uint64_t*)0x7fff001fee40 = v6353;

    // 0x14139bb56: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t801;
    *(uint8_t*)0x7fff001fee4e = t802;
    *(uint8_t*)0x7fff001fee4d = t803;
    *(uint8_t*)0x7fff001fee4c = t804;
    *(uint8_t*)0x7fff001fee4b = t805;
    *(uint8_t*)0x7fff001fee4a = t806;
    *(uint8_t*)0x7fff001fee49 = t807;
    *(uint64_t*)0x7fff001fee48 = v6574;

    // 0x14139bbdb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6715;

    // 0x14139bc46: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t808;
    *(uint8_t*)0x7fff001fedd6 = t809;
    *(uint8_t*)0x7fff001fedd5 = t810;
    *(uint8_t*)0x7fff001fedd4 = t811;
    *(uint8_t*)0x7fff001fedd3 = t812;
    *(uint8_t*)0x7fff001fedd2 = t813;
    *(uint8_t*)0x7fff001fedd1 = t814;
    *(uint64_t*)0x7fff001fedd0 = v6820;

    // 0x14139bc5e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t815;
    *(uint8_t*)0x7fff001fede6 = t816;
    *(uint8_t*)0x7fff001fede5 = t817;
    *(uint8_t*)0x7fff001fede4 = t818;
    *(uint8_t*)0x7fff001fede3 = t819;
    *(uint8_t*)0x7fff001fede2 = t820;
    *(uint8_t*)0x7fff001fede1 = t821;
    *(uint64_t*)0x7fff001fede0 = v6853;

    // 0x14139bc77: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v6880;

    // 0x14139bc8f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6913;

    // 0x14139bcb1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t829;
    *(uint8_t*)0x7fff001fee0e = t830;
    *(uint8_t*)0x7fff001fee0d = t831;
    *(uint8_t*)0x7fff001fee0c = t832;
    *(uint8_t*)0x7fff001fee0b = t833;
    *(uint8_t*)0x7fff001fee0a = t834;
    *(uint8_t*)0x7fff001fee09 = t835;
    *(uint64_t*)0x7fff001fee08 = v6966;

    // 0x14139bcc0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6991;

    // 0x14139bcf5: sub edx, edi
    *(bytes<0>*)<sym> = t836;

    // 0x14139bcf7: imul edx, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x14139bcfa: add edx, edi
    *(bytes<0>*)<sym> = t838;

    // 0x14139bd05: sub ebx, edi
    *(bytes<0>*)<sym> = t839;

    // 0x14139bd07: imul ebx, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x14139bd40: mov qword ptr [r8 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v7152;

    // 0x14139bd70: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t841;
    *(uint8_t*)0x7fff001fef96 = t842;
    *(uint8_t*)0x7fff001fef95 = t843;
    *(uint8_t*)0x7fff001fef94 = t844;
    *(uint8_t*)0x7fff001fef93 = t845;
    *(uint8_t*)0x7fff001fef92 = t846;
    *(uint8_t*)0x7fff001fef91 = t847;
    *(uint64_t*)0x7fff001fef90 = v7198;

    // 0x14139bd7b: mov qword ptr [r8 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t848;
    *(uint8_t*)0x7fff001fef9e = t849;
    *(uint8_t*)0x7fff001fef9d = t850;
    *(uint8_t*)0x7fff001fef9c = t851;
    *(uint8_t*)0x7fff001fef9b = t852;
    *(uint8_t*)0x7fff001fef9a = t853;
    *(uint8_t*)0x7fff001fef99 = t854;
    *(uint64_t*)0x7fff001fef98 = v7213;

    // 0x14139bd96: mov qword ptr [r8 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t855;
    *(uint8_t*)0x7fff001fefb6 = t856;
    *(uint8_t*)0x7fff001fefb5 = t857;
    *(uint8_t*)0x7fff001fefb4 = t858;
    *(uint8_t*)0x7fff001fefb3 = t859;
    *(uint8_t*)0x7fff001fefb2 = t860;
    *(uint8_t*)0x7fff001fefb1 = t861;
    *(uint64_t*)0x7fff001fefb0 = v7262;

    // 0x14139bda0: mov eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t718;

    // 0x14139bda3: and eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t862;

    // 0x14139bda9: mov r10d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t722;

    // 0x14139bdad: and r10d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t863;

    // 0x14139bdb1: and r10d, eax
    *(bytes<0>*)<sym> = t864;

    // 0x14139bdb9: sub eax, edx
    *(bytes<0>*)<sym> = t865;

    // 0x14139bdbb: imul eax, r10d
    *(bytes<0>*)<sym> = t866;

    // 0x14139bdbf: add eax, edx
    *(bytes<0>*)<sym> = t867;

    // 0x14139bddb: sub edx, eax
    *(bytes<0>*)<sym> = t868;

    // 0x14139bde6: neg eax
    *(bytes<0>*)<sym> = t869;

    // 0x14139bdea: add eax, 0xd7459663
    *(bytes<0>*)<sym> = t870;

    // 0x14139bdf5: mov dword ptr [r11 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t871;
    *(uint8_t*)0x7fff001fefda = t872;
    *(uint8_t*)0x7fff001fefd9 = t873;
    *(uint32_t*)0x7fff001fefd8 = v7329;

    // 0x14139bdfc: add ebx, edi
    *(bytes<0>*)<sym> = t874;

    // 0x14139be03: sub eax, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x14139be05: imul eax, r10d
    *(bytes<0>*)<sym> = t876;

    // 0x14139be09: add eax, ebx
    *(bytes<0>*)<sym> = t877;

    // 0x14139be0f: sub ecx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x14139be18: neg eax
    *(bytes<0>*)<sym> = t879;

    // 0x14139be1c: add eax, 0xd578849e
    *(bytes<0>*)<sym> = t880;

    // 0x14139be27: mov dword ptr [r11 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t881;
    *(uint8_t*)0x7fff001fefde = t882;
    *(uint8_t*)0x7fff001fefdd = t883;
    *(uint8_t*)0x7fff001fefdc = t884;
    *(uint32_t*)0x7fff001fefdc = v7448;

    // 0x14139be2e: imul eax, r10d, 0x74588334
    *(bytes<0>*)<sym> = t885;

    // 0x14139be35: add eax, 0xeb41f8c5
    *(bytes<0>*)<sym> = t886;

    // 0x14139be3e: imul ecx, r10d, 0x8ba77ccc
    *(bytes<0>*)<sym> = t887;

    // 0x14139be47: add eax, 0xc32df746
    *(bytes<0>*)<sym> = t888;

    // 0x14139be4c: mov dword ptr [r11 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t889;
    *(uint8_t*)0x7fff001fefe2 = t890;
    *(uint8_t*)0x7fff001fefe1 = t891;
    *(uint32_t*)0x7fff001fefe0 = v7555;

    // 0x14139be53: imul eax, r10d, 0x53b06aad
    *(bytes<0>*)<sym> = t892;

    // 0x14139be5a: add eax, 0x5f7b6426
    *(bytes<0>*)<sym> = t893;

    // 0x14139be63: imul ecx, r10d, 0xac4f9553
    *(bytes<0>*)<sym> = t894;

    // 0x14139be6c: add eax, 0x4f5e7d3c
    *(bytes<0>*)<sym> = t895;

    // 0x14139be71: mov dword ptr [r11 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t896;
    *(uint8_t*)0x7fff001fefe6 = t897;
    *(uint8_t*)0x7fff001fefe5 = t898;
    *(uint8_t*)0x7fff001fefe4 = t899;
    *(uint32_t*)0x7fff001fefe4 = v7602;

    // 0x14139be78: imul eax, r10d, 0x6f19ad92
    *(bytes<0>*)<sym> = t900;

    // 0x14139be7f: add eax, 0xcbc60665
    *(bytes<0>*)<sym> = t901;

    // 0x14139be88: imul ecx, r10d, 0x90e6526e
    *(bytes<0>*)<sym> = t902;

    // 0x14139be91: add eax, 0x96b550d8
    *(bytes<0>*)<sym> = t903;

    // 0x14139be96: mov dword ptr [r11 + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = t904;
    *(uint8_t*)0x7fff001fefea = t905;
    *(uint8_t*)0x7fff001fefe9 = t906;
    *(uint32_t*)0x7fff001fefe8 = v7649;

    // 0x14139bec7: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t907;

    // 0x14139beca: imul esi, r10d
    *(bytes<0>*)<sym> = t908;

    // 0x14139bed0: sub edi, esi
    *(bytes<0>*)<sym> = t909;

    // 0x14139bed2: add edi, edx
    *(bytes<0>*)<sym> = t910;

    // 0x14139bedb: add edx, 0xef4c8a33
    *(bytes<0>*)<sym> = t911;

    // 0x14139bee1: mov dword ptr [r11 + 0x1ac], edx
    *(uint8_t*)0x7fff001fefef = t912;
    *(uint8_t*)0x7fff001fefee = t913;
    *(uint8_t*)0x7fff001fefed = t914;
    *(uint8_t*)0x7fff001fefec = t915;
    *(uint32_t*)0x7fff001fefec = v7737;

    // 0x14139bf00: sub eax, edx
    *(bytes<0>*)<sym> = t916;

    // 0x14139bf02: imul eax, r10d
    *(bytes<0>*)<sym> = t917;

    // 0x14139bf06: add eax, edx
    *(bytes<0>*)<sym> = t918;

    // 0x14139bf0c: sub ecx, eax
    *(bytes<0>*)<sym> = t919;

    // 0x14139bf14: mov dword ptr [r11 + 0x1b0], ecx
    *(uint8_t*)0x7fff001feff3 = t920;
    *(uint8_t*)0x7fff001feff2 = t921;
    *(uint8_t*)0x7fff001feff1 = t922;
    *(uint32_t*)0x7fff001feff0 = v7792;

    // 0x14139bf1f: mov dword ptr [r11 + 0x1b4], edx
    *(uint8_t*)0x7fff001feff7 = t923;
    *(uint8_t*)0x7fff001feff6 = t924;
    *(uint8_t*)0x7fff001feff5 = t925;
    *(uint8_t*)0x7fff001feff4 = t926;
    *(uint32_t*)0x7fff001feff4 = t927;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t928;
    *(uint8_t*)0x7fff001feff6 = t929;
    *(uint8_t*)0x7fff001feff5 = t930;
    *(uint8_t*)0x7fff001feff4 = t931;
    *(uint8_t*)0x7fff001feff3 = t932;
    *(uint8_t*)0x7fff001feff2 = t933;
    *(uint8_t*)0x7fff001feff1 = t934;
    *(uint64_t*)0x7fff001feff0 = v7994;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t935;
    *(uint8_t*)0x7fff001fefee = t936;
    *(uint8_t*)0x7fff001fefed = t937;
    *(uint8_t*)0x7fff001fefec = t938;
    *(uint8_t*)0x7fff001fefeb = t939;
    *(uint8_t*)0x7fff001fefea = t940;
    *(uint8_t*)0x7fff001fefe9 = t941;
    *(uint64_t*)0x7fff001fefe8 = v7970;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t942;
    *(uint8_t*)0x7fff001fefe6 = t943;
    *(uint8_t*)0x7fff001fefe5 = t944;
    *(uint8_t*)0x7fff001fefe4 = t945;
    *(uint8_t*)0x7fff001fefe3 = t946;
    *(uint8_t*)0x7fff001fefe2 = t947;
    *(uint8_t*)0x7fff001fefe1 = t948;
    *(uint64_t*)0x7fff001fefe0 = v7978;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t949;
    *(uint8_t*)0x7fff001fefde = t950;
    *(uint8_t*)0x7fff001fefdd = t951;
    *(uint8_t*)0x7fff001fefdc = t952;
    *(uint8_t*)0x7fff001fefdb = t953;
    *(uint8_t*)0x7fff001fefda = t954;
    *(uint8_t*)0x7fff001fefd9 = t955;
    *(uint64_t*)0x7fff001fefd8 = v8010;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t956;
    *(uint8_t*)0x7fff001fefd6 = t957;
    *(uint8_t*)0x7fff001fefd5 = t958;
    *(uint8_t*)0x7fff001fefd4 = t959;
    *(uint8_t*)0x7fff001fefd3 = t960;
    *(uint8_t*)0x7fff001fefd2 = t961;
    *(uint8_t*)0x7fff001fefd1 = t962;
    *(uint64_t*)0x7fff001fefd0 = v8008;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v8014;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t963;
    *(uint8_t*)0x7fff001fee4e = t964;
    *(uint8_t*)0x7fff001fee4d = t965;
    *(uint8_t*)0x7fff001fee4c = t966;
    *(uint8_t*)0x7fff001fee4b = t967;
    *(uint8_t*)0x7fff001fee4a = t968;
    *(uint8_t*)0x7fff001fee49 = t969;
    *(uint64_t*)0x7fff001fee48 = v8125;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t970;
    *(uint8_t*)0x7fff001fee76 = t971;
    *(uint8_t*)0x7fff001fee75 = t972;
    *(uint8_t*)0x7fff001fee74 = t973;
    *(uint8_t*)0x7fff001fee73 = t974;
    *(uint8_t*)0x7fff001fee72 = t975;
    *(uint8_t*)0x7fff001fee71 = t976;
    *(uint64_t*)0x7fff001fee70 = v8110;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7968;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t977;
    *(uint8_t*)0x7fff001fee96 = t978;
    *(uint8_t*)0x7fff001fee95 = t979;
    *(uint8_t*)0x7fff001fee94 = t980;
    *(uint8_t*)0x7fff001fee93 = t981;
    *(uint8_t*)0x7fff001fee92 = t982;
    *(uint8_t*)0x7fff001fee91 = t983;
    *(uint64_t*)0x7fff001fee90 = v8167;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t984;
    *(uint8_t*)0x7fff001feece = t985;
    *(uint8_t*)0x7fff001feecd = t986;
    *(uint8_t*)0x7fff001feecc = t987;
    *(uint8_t*)0x7fff001feecb = t988;
    *(uint8_t*)0x7fff001feeca = t989;
    *(uint8_t*)0x7fff001feec9 = t990;
    *(uint64_t*)0x7fff001feec8 = v8164;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8106;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8382;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v8396;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8430;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2b = 0xed;
    *(uint8_t*)0x7fff001fee2a = 0x55;
    *(uint8_t*)0x7fff001fee29 = 0x8c;
    *(uint64_t*)0x7fff001fee28 = v8443;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t991;
    *(uint8_t*)0x7fff001fee26 = t992;
    *(uint8_t*)0x7fff001fee25 = t993;
    *(uint8_t*)0x7fff001fee24 = t994;
    *(uint8_t*)0x7fff001fee23 = t995;
    *(uint8_t*)0x7fff001fee22 = t996;
    *(uint8_t*)0x7fff001fee21 = t997;
    *(uint64_t*)0x7fff001fee20 = v8158;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8505;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t998;
    *(uint8_t*)0x7fff001fef2e = t999;
    *(uint8_t*)0x7fff001fef2d = t1000;
    *(uint8_t*)0x7fff001fef2c = t1001;
    *(uint8_t*)0x7fff001fef2b = t1002;
    *(uint8_t*)0x7fff001fef2a = t1003;
    *(uint8_t*)0x7fff001fef29 = t1004;
    *(uint64_t*)0x7fff001fef28 = v7988;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8521;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1005;
    *(uint8_t*)0x7fff001fef3e = t1006;
    *(uint8_t*)0x7fff001fef3d = t1007;
    *(uint8_t*)0x7fff001fef3c = t1008;
    *(uint8_t*)0x7fff001fef3b = t1009;
    *(uint8_t*)0x7fff001fef3a = t1010;
    *(uint8_t*)0x7fff001fef39 = t1011;
    *(uint64_t*)0x7fff001fef38 = v7992;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1012;
    *(uint8_t*)0x7fff001fef46 = t1013;
    *(uint8_t*)0x7fff001fef45 = t1014;
    *(uint8_t*)0x7fff001fef44 = t1015;
    *(uint8_t*)0x7fff001fef43 = t1016;
    *(uint8_t*)0x7fff001fef42 = t1017;
    *(uint8_t*)0x7fff001fef41 = t1018;
    *(uint64_t*)0x7fff001fef40 = v8170;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7996;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1019;
    *(uint8_t*)0x7fff001fef66 = t1020;
    *(uint8_t*)0x7fff001fef65 = t1021;
    *(uint8_t*)0x7fff001fef64 = t1022;
    *(uint8_t*)0x7fff001fef63 = t1023;
    *(uint8_t*)0x7fff001fef62 = t1024;
    *(uint8_t*)0x7fff001fef61 = t1025;
    *(uint64_t*)0x7fff001fef60 = v8000;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v8002;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1026;
    *(uint8_t*)0x7fff001fef96 = t1027;
    *(uint8_t*)0x7fff001fef95 = t1028;
    *(uint8_t*)0x7fff001fef94 = t1029;
    *(uint8_t*)0x7fff001fef93 = t1030;
    *(uint8_t*)0x7fff001fef92 = t1031;
    *(uint8_t*)0x7fff001fef91 = t1032;
    *(uint64_t*)0x7fff001fef90 = v8518;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1033;
    *(uint8_t*)0x7fff001fef9e = t1034;
    *(uint8_t*)0x7fff001fef9d = t1035;
    *(uint8_t*)0x7fff001fef9c = t1036;
    *(uint8_t*)0x7fff001fef9b = t1037;
    *(uint8_t*)0x7fff001fef9a = t1038;
    *(uint8_t*)0x7fff001fef99 = t1039;
    *(uint64_t*)0x7fff001fef98 = v8161;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t1040;
    *(uint8_t*)0x7fff001fefb6 = t1041;
    *(uint8_t*)0x7fff001fefb5 = t1042;
    *(uint8_t*)0x7fff001fefb4 = t1043;
    *(uint8_t*)0x7fff001fefb3 = t1044;
    *(uint8_t*)0x7fff001fefb2 = t1045;
    *(uint8_t*)0x7fff001fefb1 = t1046;
    *(uint64_t*)0x7fff001fefb0 = v8014;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140450689: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8792;

    // 0x141a0afd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8825;

    // 0x141a0afe4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8844;

    // 0x141a0aff6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8857;

    // 0x141a0b008: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8870;

    // 0x141a0b01d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8885;

    // 0x14116b1c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t1019;
    *(uint8_t*)0x7fff001fee36 = t1020;
    *(uint8_t*)0x7fff001fee35 = t1021;
    *(uint8_t*)0x7fff001fee34 = t1022;
    *(uint8_t*)0x7fff001fee33 = t1023;
    *(uint8_t*)0x7fff001fee32 = t1024;
    *(uint8_t*)0x7fff001fee31 = t1025;
    *(uint64_t*)0x7fff001fee30 = v8000;

    // 0x14116b1e1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbe25cb7992a1d39b;

    // 0x14116b1e4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14116b1f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf04735b164e1672d;

    // 0x14116b205: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6caa52f8d16a32;

    // 0x14116b218: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6caa52f8d16a31;

    // 0x14116b22f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf04735b164e1672e;

    // 0x14116b24d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbe25cb7992a1d39c;

    // 0x14116b27e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t1047;
    *(uint8_t*)0x7fff001fedf6 = t1048;
    *(uint8_t*)0x7fff001fedf5 = t1049;
    *(uint8_t*)0x7fff001fedf4 = t1050;
    *(uint8_t*)0x7fff001fedf3 = t1051;
    *(uint8_t*)0x7fff001fedf2 = t1052;
    *(uint8_t*)0x7fff001fedf1 = t1053;
    *(uint64_t*)0x7fff001fedf0 = v9086;

    // 0x14116b28f: mov ecx, esi
    *(bytes<0>*)<sym> = t1054;

    // 0x14116b29a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1055;
    *(uint8_t*)0x7fff001feda6 = t1056;
    *(uint8_t*)0x7fff001feda5 = t1057;
    *(uint8_t*)0x7fff001feda4 = t1058;
    *(uint8_t*)0x7fff001feda3 = t1059;
    *(uint8_t*)0x7fff001feda2 = t1060;
    *(uint8_t*)0x7fff001feda1 = t1061;
    *(uint64_t*)0x7fff001feda0 = v9034;

    // 0x14116b2a4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1062;
    *(uint8_t*)0x7fff001fedae = t1063;
    *(uint8_t*)0x7fff001fedad = t1064;
    *(uint8_t*)0x7fff001fedac = t1065;
    *(uint8_t*)0x7fff001fedab = t1066;
    *(uint8_t*)0x7fff001fedaa = t1067;
    *(uint8_t*)0x7fff001feda9 = t1068;
    *(uint64_t*)0x7fff001feda8 = v9139;

    // 0x14116b2da: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t1069;
    *(uint8_t*)0x7fff001fedee = t1070;
    *(uint8_t*)0x7fff001feded = t1071;
    *(uint8_t*)0x7fff001fedec = t1072;
    *(uint8_t*)0x7fff001fedeb = t1073;
    *(uint8_t*)0x7fff001fedea = t1074;
    *(uint8_t*)0x7fff001fede9 = t1075;
    *(uint64_t*)0x7fff001fede8 = v9207;

    // 0x14116b33f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8995;

    // 0x14116b361: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9376;

    // 0x14116b383: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1076;
    *(uint8_t*)0x7fff001fedfe = t1077;
    *(uint8_t*)0x7fff001fedfd = t1078;
    *(uint8_t*)0x7fff001fedfc = t1079;
    *(uint8_t*)0x7fff001fedfb = t1080;
    *(uint8_t*)0x7fff001fedfa = t1081;
    *(uint8_t*)0x7fff001fedf9 = t1082;
    *(uint64_t*)0x7fff001fedf8 = v9422;

    // 0x14116b397: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1083;
    *(uint8_t*)0x7fff001fee26 = t1084;
    *(uint8_t*)0x7fff001fee25 = t1085;
    *(uint8_t*)0x7fff001fee24 = t1086;
    *(uint8_t*)0x7fff001fee23 = t1087;
    *(uint8_t*)0x7fff001fee22 = t1088;
    *(uint8_t*)0x7fff001fee21 = t1089;
    *(uint64_t*)0x7fff001fee20 = v9451;

    // 0x14116b3e7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9032;

    // 0x14116b40f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x9b;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x19;
    *(uint8_t*)0x7fff001fed9b = 0xa5;
    *(uint8_t*)0x7fff001fed9a = 0x50;
    *(uint8_t*)0x7fff001fed99 = 0x5b;
    *(uint64_t*)0x7fff001fed98 = v8946;

    // 0x14116b42e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v9618;

    // 0x14116b44c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x8;
    *(uint8_t*)0x7fff001fecc1 = 0x8f;
    *(uint64_t*)0x7fff001fecc0 = v9653;

    // 0x14116b45b: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v8788;

    // 0x14116b4f5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9053;

    // 0x14116b509: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9886;

    // 0x14116b518: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v9903;

    // 0x14116b526: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9930;

    // 0x14116b530: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x64;
    *(uint8_t*)0x7fff001fecb6 = 0x88;
    *(uint8_t*)0x7fff001fecb5 = 0xf;
    *(uint8_t*)0x7fff001fecb4 = 0x38;
    *(uint8_t*)0x7fff001fecb3 = 0x3b;
    *(uint8_t*)0x7fff001fecb2 = 0xfb;
    *(uint8_t*)0x7fff001fecb1 = 0xf1;
    *(uint64_t*)0x7fff001fecb0 = v9945;

    // 0x14116b544: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9965;

    // 0x14116b55d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v10007;

    // 0x14116b5a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10098;

    // 0x14116b5f0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10194;

    // 0x14116b606: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v10223;

    // 0x14116b611: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1090;
    *(uint8_t*)0x7fff001fed6e = t1091;
    *(uint8_t*)0x7fff001fed6d = t1092;
    *(uint8_t*)0x7fff001fed6c = t1093;
    *(uint8_t*)0x7fff001fed6b = t1094;
    *(uint8_t*)0x7fff001fed6a = t1095;
    *(uint8_t*)0x7fff001fed69 = t1096;
    *(uint64_t*)0x7fff001fed68 = v10236;

    // 0x14116b61c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t1097;
    *(uint8_t*)0x7fff001fedd6 = t1098;
    *(uint8_t*)0x7fff001fedd5 = t1099;
    *(uint8_t*)0x7fff001fedd4 = t1100;
    *(uint8_t*)0x7fff001fedd3 = t1101;
    *(uint8_t*)0x7fff001fedd2 = t1102;
    *(uint8_t*)0x7fff001fedd1 = t1103;
    *(uint64_t*)0x7fff001fedd0 = v10249;

    // 0x14116b624: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v10262;

    // 0x14116b632: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t1104;
    *(uint8_t*)0x7fff001fedc6 = t1105;
    *(uint8_t*)0x7fff001fedc5 = t1106;
    *(uint8_t*)0x7fff001fedc4 = t1107;
    *(uint8_t*)0x7fff001fedc3 = t1108;
    *(uint8_t*)0x7fff001fedc2 = t1109;
    *(uint8_t*)0x7fff001fedc1 = t1110;
    *(uint64_t*)0x7fff001fedc0 = v10275;

    // 0x14116b63d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t1111;
    *(uint8_t*)0x7fff001fed3e = t1112;
    *(uint8_t*)0x7fff001fed3d = t1113;
    *(uint8_t*)0x7fff001fed3c = t1114;
    *(uint8_t*)0x7fff001fed3b = t1115;
    *(uint8_t*)0x7fff001fed3a = t1116;
    *(uint8_t*)0x7fff001fed39 = t1117;
    *(uint64_t*)0x7fff001fed38 = v10288;

    // 0x14116b652: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t1118;
    *(uint8_t*)0x7fff001fed16 = t1119;
    *(uint8_t*)0x7fff001fed15 = t1120;
    *(uint8_t*)0x7fff001fed14 = t1121;
    *(uint8_t*)0x7fff001fed13 = t1122;
    *(uint8_t*)0x7fff001fed12 = t1123;
    *(uint8_t*)0x7fff001fed11 = t1124;
    *(uint64_t*)0x7fff001fed10 = v10303;

    // 0x14116b660: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10316;

    // 0x14116b66e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10329;

    // 0x14116b67c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t1125;
    *(uint8_t*)0x7fff001fecee = t1126;
    *(uint8_t*)0x7fff001feced = t1127;
    *(uint8_t*)0x7fff001fecec = t1128;
    *(uint8_t*)0x7fff001feceb = t1129;
    *(uint8_t*)0x7fff001fecea = t1130;
    *(uint8_t*)0x7fff001fece9 = t1131;
    *(uint64_t*)0x7fff001fece8 = v10342;

    // 0x14116b68a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10355;

    // 0x14116b698: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10368;

    // 0x14116b6a6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t1132;
    *(uint8_t*)0x7fff001fecd6 = t1133;
    *(uint8_t*)0x7fff001fecd5 = t1134;
    *(uint8_t*)0x7fff001fecd4 = t1135;
    *(uint8_t*)0x7fff001fecd3 = t1136;
    *(uint8_t*)0x7fff001fecd2 = t1137;
    *(uint8_t*)0x7fff001fecd1 = t1138;
    *(uint64_t*)0x7fff001fecd0 = v10381;

    // 0x14116b6b4: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x2;
    *(uint8_t*)0x7fff001fecbe = 0x4a;
    *(uint8_t*)0x7fff001fecbd = 0x25;
    *(uint8_t*)0x7fff001fecbc = 0x6a;
    *(uint8_t*)0x7fff001fecbb = 0xbe;
    *(uint8_t*)0x7fff001fecba = 0x8f;
    *(uint8_t*)0x7fff001fecb9 = 0xab;
    *(uint64_t*)0x7fff001fecb8 = v10394;

    // 0x14116b6c2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0xb9;
    *(uint8_t*)0x7fff001fed35 = 0x39;
    *(uint8_t*)0x7fff001fed34 = 0x84;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0xc6;
    *(uint8_t*)0x7fff001fed31 = 0x83;
    *(uint64_t*)0x7fff001fed30 = v10407;

    // 0x14116b6d8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1139;
    *(uint8_t*)0x7fff001fede6 = t1140;
    *(uint8_t*)0x7fff001fede5 = t1141;
    *(uint8_t*)0x7fff001fede4 = t1142;
    *(uint8_t*)0x7fff001fede3 = t1143;
    *(uint8_t*)0x7fff001fede2 = t1144;
    *(uint8_t*)0x7fff001fede1 = t1145;
    *(uint64_t*)0x7fff001fede0 = v10424;

    // 0x14116b6e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1146;
    *(uint8_t*)0x7fff001fed5e = t1147;
    *(uint8_t*)0x7fff001fed5d = t1148;
    *(uint8_t*)0x7fff001fed5c = t1149;
    *(uint8_t*)0x7fff001fed5b = t1150;
    *(uint8_t*)0x7fff001fed5a = t1151;
    *(uint8_t*)0x7fff001fed59 = t1152;
    *(uint64_t*)0x7fff001fed58 = v10437;

    // 0x14116b723: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10500;

    // 0x14116b775: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10602;

    // 0x14116b786: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10301;

    // 0x14116b80d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xef;
    *(uint8_t*)0x7fff001fed56 = 0xcf;
    *(uint8_t*)0x7fff001fed55 = 0xb9;
    *(uint8_t*)0x7fff001fed54 = 0xb5;
    *(uint8_t*)0x7fff001fed53 = 0x2f;
    *(uint8_t*)0x7fff001fed52 = 0xaf;
    *(uint8_t*)0x7fff001fed51 = 0xfd;
    *(uint64_t*)0x7fff001fed50 = v10774;

    // 0x14116b856: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10871;

    // 0x14116b8f2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x94;

    // 0x14116b902: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11069;

    // 0x14116b927: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10674;

    // 0x14116b963: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd20fcd2f2cbc08a6;

    // 0x14116b977: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11208;

    // 0x14116b9ad: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0xfc;
    *(uint8_t*)0x7fff001fed1d = 0xc8;
    *(uint8_t*)0x7fff001fed1c = 0x7b;
    *(uint8_t*)0x7fff001fed1b = 0x46;
    *(uint8_t*)0x7fff001fed1a = 0x30;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v11283;

    // 0x14116b9ff: mov ecx, edx
    *(bytes<0>*)<sym> = t1153;

    // 0x14116ba31: mov ecx, edx
    *(bytes<0>*)<sym> = t1154;

    // 0x14116ba70: mov ecx, edx
    *(bytes<0>*)<sym> = t1155;

    // 0x14116baa6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11583;

    // 0x14116bada: mov ecx, edx
    *(bytes<0>*)<sym> = t1156;

    // 0x14116baf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t1157;

    // 0x14116bb24: mov ecx, edx
    *(bytes<0>*)<sym> = t1158;

    // 0x14116bb2e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11749;

    // 0x14116bb3c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t1159;
    *(uint8_t*)0x7fff001fed46 = t1160;
    *(uint8_t*)0x7fff001fed45 = t1161;
    *(uint8_t*)0x7fff001fed44 = t1162;
    *(uint8_t*)0x7fff001fed43 = t1163;
    *(uint8_t*)0x7fff001fed42 = t1164;
    *(uint8_t*)0x7fff001fed41 = t1165;
    *(uint64_t*)0x7fff001fed40 = v11778;

    // 0x14116bb4f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v11600;

    // 0x14116bc42: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12090;

    // 0x14116bc91: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x455d9bac0c0390f4;

    // 0x14116bcce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x10;
    *(uint8_t*)0x7fff001fed66 = 0x51;
    *(uint8_t*)0x7fff001fed65 = 0xed;
    *(uint8_t*)0x7fff001fed64 = 0xac;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v12268;

    // 0x14116bd10: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12250;

    // 0x14116bd17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x4e;
    *(uint8_t*)0x7fff001fedde = 0x68;
    *(uint8_t*)0x7fff001feddd = 0x69;
    *(uint8_t*)0x7fff001feddc = 0x91;
    *(uint8_t*)0x7fff001feddb = 0xe2;
    *(uint8_t*)0x7fff001fedda = 0xd9;
    *(uint8_t*)0x7fff001fedd9 = 0xea;
    *(uint64_t*)0x7fff001fedd8 = v12373;

    // 0x14116bd5c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12436;

    // 0x14116be22: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x7;

    // 0x14116be30: cmp rdx, rax
    *(bytes<0>*)<sym> = t1166;

    // 0x14116be33: adc r12d, 0
    *(bytes<0>*)<sym> = t1167;

    // 0x14116be37: cmp rax, 1
    *(bytes<0>*)<sym> = t1168;

    // 0x14116be3b: adc r12d, -1
    *(bytes<0>*)<sym> = t1169;

    // 0x14116be3f: sub r12d, ecx
    *(bytes<0>*)<sym> = t1170;

    // 0x14116becb: cmp rdx, rax
    *(bytes<0>*)<sym> = t1171;

    // 0x14116bed7: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1172;

    // 0x14116bee0: movzx eax, al
    *(bytes<0>*)<sym> = t1173;
    *(bytes<0>*)<sym> = t1174;

    // 0x14116bf3b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1175;
    *(uint8_t*)0x7fff001fedae = t1176;
    *(uint8_t*)0x7fff001fedad = t1177;
    *(uint8_t*)0x7fff001fedac = t1178;
    *(uint8_t*)0x7fff001fedab = t1179;
    *(uint8_t*)0x7fff001fedaa = t1180;
    *(uint8_t*)0x7fff001feda9 = t1181;
    *(uint64_t*)0x7fff001feda8 = v13118;

    // 0x14116bf61: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13141;

    // 0x14116bf6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1182;
    *(uint8_t*)0x7fff001fedee = t1183;
    *(uint8_t*)0x7fff001feded = t1184;
    *(uint8_t*)0x7fff001fedec = t1185;
    *(uint8_t*)0x7fff001fedeb = t1186;
    *(uint8_t*)0x7fff001fedea = t1187;
    *(uint8_t*)0x7fff001fede9 = t1188;
    *(uint64_t*)0x7fff001fede8 = v13171;

    // 0x14116bf88: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1189;
    *(uint8_t*)0x7fff001fedc6 = t1190;
    *(uint8_t*)0x7fff001fedc5 = t1191;
    *(uint8_t*)0x7fff001fedc4 = t1192;
    *(uint8_t*)0x7fff001fedc3 = t1193;
    *(uint8_t*)0x7fff001fedc2 = t1194;
    *(uint8_t*)0x7fff001fedc1 = t1195;
    *(uint64_t*)0x7fff001fedc0 = v13202;

    // 0x14116bfdf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x5;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0xb;
    *(uint8_t*)0x7fff001fede4 = 0x77;
    *(uint8_t*)0x7fff001fede3 = 0x7;
    *(uint8_t*)0x7fff001fede2 = 0x78;
    *(uint8_t*)0x7fff001fede1 = 0x7;
    *(uint64_t*)0x7fff001fede0 = v13283;

    // 0x14116bfea: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x4;
    *(uint8_t*)0x7fff001fedf6 = 0x64;
    *(uint8_t*)0x7fff001fedf5 = 0xbb;
    *(uint8_t*)0x7fff001fedf4 = 0x4e;
    *(uint8_t*)0x7fff001fedf3 = 0xf4;
    *(uint8_t*)0x7fff001fedf2 = 0xcd;
    *(uint8_t*)0x7fff001fedf1 = 0x94;
    *(uint64_t*)0x7fff001fedf0 = v13300;

    // 0x14116bff0: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v10774;

    // 0x14116c074: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13454;

    // 0x14116c082: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0x51;
    *(uint8_t*)0x7fff001fedb5 = 0xaf;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0xed;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0x8c;
    *(uint64_t*)0x7fff001fedb0 = v13483;

    // 0x14116c0a6: cmp rsi, rax
    *(bytes<0>*)<sym> = v13523;

    // 0x14116c0c6: cmp r8, rsi
    *(bytes<0>*)<sym> = v13586;

    // 0x14116c13a: cmp rcx, r8
    *(bytes<0>*)<sym> = v13735;

    // 0x14116c160: cmp rsi, rcx
    *(bytes<0>*)<sym> = v13798;

    // 0x14116c17e: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v13841;

    // 0x14116c18d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0x68;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0x91;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v13860;

    // 0x14116c191: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12590;

    // 0x14116c19d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1196;
    *(uint8_t*)0x7fff001fee76 = t1197;
    *(uint8_t*)0x7fff001fee75 = t1198;
    *(uint8_t*)0x7fff001fee74 = t1199;
    *(uint8_t*)0x7fff001fee73 = t1200;
    *(uint8_t*)0x7fff001fee72 = t1201;
    *(uint8_t*)0x7fff001fee71 = t1202;
    *(uint64_t*)0x7fff001fee70 = v13884;

    // 0x14116c1a6: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1203;
    *(uint8_t*)0x7fff001fee96 = t1204;
    *(uint8_t*)0x7fff001fee95 = t1205;
    *(uint8_t*)0x7fff001fee94 = t1206;
    *(uint8_t*)0x7fff001fee93 = t1207;
    *(uint8_t*)0x7fff001fee92 = t1208;
    *(uint8_t*)0x7fff001fee91 = t1209;
    *(uint64_t*)0x7fff001fee90 = v13897;

    // 0x14116c1af: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1210;
    *(uint8_t*)0x7fff001feece = t1211;
    *(uint8_t*)0x7fff001feecd = t1212;
    *(uint8_t*)0x7fff001feecc = t1213;
    *(uint8_t*)0x7fff001feecb = t1214;
    *(uint8_t*)0x7fff001feeca = t1215;
    *(uint8_t*)0x7fff001feec9 = t1216;
    *(uint64_t*)0x7fff001feec8 = v13910;

    // 0x14116c1b7: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t1217;
    *(uint8_t*)0x7fff001fef2e = t1218;
    *(uint8_t*)0x7fff001fef2d = t1219;
    *(uint8_t*)0x7fff001fef2c = t1220;
    *(uint8_t*)0x7fff001fef2b = t1221;
    *(uint8_t*)0x7fff001fef2a = t1222;
    *(uint8_t*)0x7fff001fef29 = t1223;
    *(uint64_t*)0x7fff001fef28 = v13263;

    // 0x14116c1fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v14017;

    // 0x14116c233: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1224;
    *(uint8_t*)0x7fff001fef3e = t1225;
    *(uint8_t*)0x7fff001fef3d = t1226;
    *(uint8_t*)0x7fff001fef3c = t1227;
    *(uint8_t*)0x7fff001fef3b = t1228;
    *(uint8_t*)0x7fff001fef3a = t1229;
    *(uint8_t*)0x7fff001fef39 = t1230;
    *(uint64_t*)0x7fff001fef38 = v14050;

    // 0x14116c25b: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14131;

    // 0x14116c27e: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14185;

    // 0x14116c2a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1231;
    *(uint8_t*)0x7fff001fef96 = t1232;
    *(uint8_t*)0x7fff001fef95 = t1233;
    *(uint8_t*)0x7fff001fef94 = t1234;
    *(uint8_t*)0x7fff001fef93 = t1235;
    *(uint8_t*)0x7fff001fef92 = t1236;
    *(uint8_t*)0x7fff001fef91 = t1237;
    *(uint64_t*)0x7fff001fef90 = v14216;

    // 0x14116c311: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14310;

    // 0x14116c319: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14320;

    // 0x14116c381: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14471;

    // 0x14116c3ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x14116c46d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v14739;

    // 0x14116c48c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14780;

    // 0x14116c49e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14799;

    // 0x14116c4cb: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v14838;

    // 0x14047a537: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14047a53c;

    // 0x14047a544: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14047a548;

    // 0x140088fbd: push r15
    *(uint8_t*)0x7fff001feff7 = t1238;
    *(uint8_t*)0x7fff001feff6 = t1239;
    *(uint8_t*)0x7fff001feff5 = t1240;
    *(uint8_t*)0x7fff001feff4 = t1241;
    *(uint8_t*)0x7fff001feff3 = t1242;
    *(uint8_t*)0x7fff001feff2 = t1243;
    *(uint8_t*)0x7fff001feff1 = t1244;
    *(uint64_t*)0x7fff001feff0 = v15121;

    // 0x140088fbf: push r14
    *(uint8_t*)0x7fff001fefef = t1245;
    *(uint8_t*)0x7fff001fefee = t1246;
    *(uint8_t*)0x7fff001fefed = t1247;
    *(uint8_t*)0x7fff001fefec = t1248;
    *(uint8_t*)0x7fff001fefeb = t1249;
    *(uint8_t*)0x7fff001fefea = t1250;
    *(uint8_t*)0x7fff001fefe9 = t1251;
    *(uint64_t*)0x7fff001fefe8 = v15097;

    // 0x140088fc1: push r13
    *(uint8_t*)0x7fff001fefe7 = t1252;
    *(uint8_t*)0x7fff001fefe6 = t1253;
    *(uint8_t*)0x7fff001fefe5 = t1254;
    *(uint8_t*)0x7fff001fefe4 = t1255;
    *(uint8_t*)0x7fff001fefe3 = t1256;
    *(uint8_t*)0x7fff001fefe2 = t1257;
    *(uint8_t*)0x7fff001fefe1 = t1258;
    *(uint64_t*)0x7fff001fefe0 = v15119;

    // 0x140088fc3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15095;

    // 0x140088fc5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1259;
    *(uint8_t*)0x7fff001fefd6 = t1260;
    *(uint8_t*)0x7fff001fefd5 = t1261;
    *(uint8_t*)0x7fff001fefd4 = t1262;
    *(uint8_t*)0x7fff001fefd3 = t1263;
    *(uint8_t*)0x7fff001fefd2 = t1264;
    *(uint8_t*)0x7fff001fefd1 = t1265;
    *(uint64_t*)0x7fff001fefd0 = v15105;

    // 0x140088fc6: push rdi
    *(uint8_t*)0x7fff001fefcf = t1266;
    *(uint8_t*)0x7fff001fefce = t1267;
    *(uint8_t*)0x7fff001fefcd = t1268;
    *(uint8_t*)0x7fff001fefcc = t1269;
    *(uint8_t*)0x7fff001fefcb = t1270;
    *(uint8_t*)0x7fff001fefca = t1271;
    *(uint8_t*)0x7fff001fefc9 = t1272;
    *(uint64_t*)0x7fff001fefc8 = v15137;

    // 0x140088fc7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1273;
    *(uint8_t*)0x7fff001fefc6 = t1274;
    *(uint8_t*)0x7fff001fefc5 = t1275;
    *(uint8_t*)0x7fff001fefc4 = t1276;
    *(uint8_t*)0x7fff001fefc3 = t1277;
    *(uint8_t*)0x7fff001fefc2 = t1278;
    *(uint8_t*)0x7fff001fefc1 = t1279;
    *(uint64_t*)0x7fff001fefc0 = v15127;

    // 0x140088fc8: push rbx
    *(uint8_t*)0x7fff001fefbf = t1280;
    *(uint8_t*)0x7fff001fefbe = t1281;
    *(uint8_t*)0x7fff001fefbd = t1282;
    *(uint8_t*)0x7fff001fefbc = t1283;
    *(uint8_t*)0x7fff001fefbb = t1284;
    *(uint8_t*)0x7fff001fefba = t1285;
    *(uint8_t*)0x7fff001fefb9 = t1286;
    *(uint64_t*)0x7fff001fefb8 = v15135;

    // 0x14008901f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0xc3e20ee417b3e9a7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = 0xa7;
```
