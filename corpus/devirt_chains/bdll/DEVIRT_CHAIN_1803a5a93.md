# Devirtualized pseudocode — chain bdll_1803a5a93

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5a93` |
| seed | `0xc54ace6581714281` |
| insns_emulated | `3948` |
| expected_insns | `1449` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681957` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1409 |
| raw mem_writes | 6385 |
| stmts after lifting | 3142 |
| constant-only writes before fold | 1350 |
| constant-only writes after fold  | 1350 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 710 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681959
```

## CSE common sub-expressions

```
    t1 = concat(v1103, v1101, v1099, v1097, v1095, v1093, v1091, v1089)
    t2 = (v3241 >> 0x21)
    t3 = -(v3250)
    t4 = (v3252 & v3260)
    t5 = (v3269 - v3202)
    t6 = (v3271 & v3260)
    t7 = zext<?>(v3294)
    t8 = zext<?>(v3311)
    t9 = zext<?>(v3320)
   t10 = zext<?>(v3329)
   t11 = zext<?>(v3337)
   t12 = (v3345 >> 0x3f)
   t13 = zext<?>(v3354)
   t14 = concat(extract<63:8>(v3355), (extract<7:0>(v3347) & extract<7:0>(v3337)))
   t15 = concat(extract<63:8>(v3355), ((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)))
   t16 = (v3373 ^ v3371)
   t17 = (v3375 * v3371)
   t18 = (v3386 >> 0x3c)
   t19 = (v3395 >> 0x20)
   t20 = (v3397 >> (zext<64>(extract<7:0>(v3388)) & 0x3f))
   t21 = (v3404 ^ v3382)
   t22 = (v3420 ^ v3418)
   t23 = (v3422 * v3418)
   t24 = (v3433 >> 0x3c)
   t25 = (v3442 >> 0x20)
   t26 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
   t27 = (v3411 * v3371)
   t28 = (v3451 ^ v3429)
   t29 = (v3462 * v3418)
   t30 = (v3469 ^ v3458)
   t31 = (v3482 ^ v3480)
   t32 = (v3495 * v3480)
   t33 = (v3506 >> 0x3c)
   t34 = (v3515 >> 0x20)
   t35 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t36 = (v3531 ^ v3473)
   t37 = (v3524 ^ v3502)
   t38 = (v3540 * v3480)
   t39 = (v3547 ^ v3458)
   t40 = (v3558 ^ v3551)
   t41 = (v3560 | v3533)
   t42 = (v3202 ^ v3574)
   t43 = (v3576 * v3574)
   t44 = (v3587 >> 0x3c)
   t45 = (v3596 >> 0x20)
   t46 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t47 = (v3605 ^ v3583)
   t48 = (v3612 * v3574)
   t49 = (v3619 ^ v3458)
   t50 = (v3630 ^ v3623)
   t51 = concat(extract<63:8>(v3355), (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1))
   t52 = (v3632 | v3567)
   t53 = concat(extract<63:8>(v3567), ((v3651 == 0) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v3567), (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1)))
   t55 = concat(extract<63:8>(v3347), (extract<7:0>(v3347) & (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1))))
   t56 = concat(extract<63:8>(v3347), ((extract<7:0>(v3347) & (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1))) ^ (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1))))
   t57 = zext<?>(v3708)
   t58 = (v3233 * v3709)
   t59 = (v3726 - v3722)
   t60 = (v3722 + v3667)
   t61 = (v4290 + v4306)
   t62 = (v4308 - v3657)
   t63 = (v4422 & v4420)
   t64 = (0x8 + v4306)
   t65 = (v4431 & v4420)
   t66 = (v4440 >> 0x22)
   t67 = zext<?>(v4457)
   t68 = (v4433 + v4406)
   t69 = (v4458 << 0x22)
   t70 = (v4466 - v4402)
   t71 = (v4481 + v4474)
   t72 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
   t73 = (0x1 + v4690)
   t74 = (v4779 & v4781)
   t75 = (v4805 >> 0x21)
   t76 = zext<?>(v4822)
   t77 = (v4823 << 0x21)
   t78 = (v4831 | v4783)
   t79 = (v4847 - v4838)
   t80 = (v4881 ^ v4877)
   t81 = (v4883 * v4877)
   t82 = (v4894 >> 0x3c)
   t83 = (v4903 >> 0x20)
   t84 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t85 = (v4919 + v4856)
   t86 = (v4912 ^ v4890)
   t87 = (v4929 * v4877)
   t88 = (v4942 ^ v4940)
   t89 = (v4946 * v4940)
   t90 = (v4957 >> 0x3c)
   t91 = (v4966 >> 0x20)
   t92 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t93 = (v4984 ^ v4982)
   t94 = (v4986 * v4982)
   t95 = (v4997 >> 0x3c)
   t96 = (v5006 >> 0x20)
   t97 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t98 = (v4975 ^ v4953)
   t99 = (v5022 * v4940)
  t100 = (v5015 ^ v4993)
  t101 = (v5033 * v4982)
  t102 = (v5029 ^ v4936)
  t103 = (v5138 + v5118)
  t104 = (v5040 ^ v4936)
  t105 = concat(extract<63:8>(v5050), ((v5171 == 1) ? 0x1 : 0x0))
  t106 = (v5183 ^ v5179)
  t107 = (v5185 * v5179)
  t108 = (v5196 >> 0x3c)
  t109 = (v5205 >> 0x20)
  t110 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
  t111 = (v5214 ^ v5192)
  t112 = (v5221 * v5179)
  t113 = (v5228 ^ v4936)
  t114 = concat(extract<63:8>(v4944), ((v5247 == 1) ? 0x1 : 0x0))
  t115 = (v5257 ^ v5255)
  t116 = (v5259 * v5255)
  t117 = (v5270 >> 0x3c)
  t118 = (v5279 >> 0x20)
  t119 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
  t120 = (v5288 ^ v5266)
  t121 = (v5295 * v5255)
  t122 = (v5302 ^ v4936)
  t123 = concat(extract<63:8>(v4864), ((v5321 == 1) ? 0x1 : 0x0))
  t124 = (v5333 ^ v5329)
  t125 = (v5335 * v5329)
  t126 = (v5346 >> 0x3c)
  t127 = (v5355 >> 0x20)
  t128 = (v5357 >> (zext<64>(extract<7:0>(v5348)) & 0x3f))
  t129 = (v5373 ^ v5371)
  t130 = (v5375 * v5371)
  t131 = (v5386 >> 0x3c)
  t132 = (v5395 >> 0x20)
  t133 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
  t134 = (v5364 ^ v5342)
  t135 = (v5411 * v5329)
  t136 = (v5404 ^ v5382)
  t137 = (v5422 * v5371)
  t138 = (v5429 ^ v5418)
  t139 = (v5440 ^ v5433)
  t140 = (v5451 ^ v5449)
  t141 = (v5453 * v5449)
  t142 = (v5464 >> 0x3c)
  t143 = (v5473 >> 0x20)
  t144 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
  t145 = (v5482 ^ v5460)
  t146 = (v5489 * v5449)
  t147 = (v5496 ^ v5418)
  t148 = (v5507 ^ v5500)
  t149 = (v5518 ^ v5516)
  t150 = (v5520 * v5516)
  t151 = (v5531 >> 0x3c)
  t152 = (v5540 >> 0x20)
  t153 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t154 = (v5509 | v5442)
  t155 = (v5549 ^ v5527)
  t156 = (v5563 * v5516)
  t157 = (v5570 ^ v5418)
  t158 = (v5581 ^ v5574)
  t159 = zext<?>(v5590)
  t160 = concat(extract<63:8>(v5591), (((v5247 == 1) ? 0x1 : 0x0) & ((v5171 == 1) ? 0x1 : 0x0)))
  t161 = concat(extract<63:8>(v5591), ((((v5247 == 1) ? 0x1 : 0x0) & ((v5171 == 1) ? 0x1 : 0x0)) & ((v5321 == 1) ? 0x1 : 0x0)))
  t162 = zext<?>(v5608)
  t163 = (v5583 | v5556)
  t164 = concat(0x0, ((v5660 == 1) ? 0x1 : 0x0))
  t165 = (v5666 ^ v5664)
  t166 = (v5670 * v5664)
  t167 = (v5681 >> 0x3c)
  t168 = (v5690 >> 0x20)
  t169 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
  t170 = (v5699 ^ v5677)
  t171 = (v5710 * v5664)
  t172 = (v5717 ^ v5418)
  t173 = (v5728 + v5721)
  t174 = (v5869 >> 0x22)
  t175 = (v5873 & v5860)
  t176 = zext<?>(v5910)
  t177 = zext<?>(v5927)
  t178 = (v5936 << 0x22)
  t179 = (v5944 | v5895)
  t180 = (v5960 ^ v5958)
  t181 = (v5962 * v5958)
  t182 = (v5973 >> 0x3c)
  t183 = (v5982 >> 0x20)
  t184 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
  t185 = (v5991 ^ v5969)
  t186 = (v6007 ^ v6005)
  t187 = (v6009 * v6005)
  t188 = (v6020 >> 0x3c)
  t189 = (v6029 >> 0x20)
  t190 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
  t191 = (v5998 * v5958)
  t192 = (v6038 ^ v6016)
  t193 = (v6049 * v6005)
  t194 = (v6056 ^ v6045)
  t195 = concat(0x0, ((v6082 == 1) ? 0x1 : 0x0))
  t196 = (v6099 ^ v6097)
  t197 = (v6101 * v6097)
  t198 = (v6112 >> 0x3c)
  t199 = (v6121 >> 0x20)
  t200 = (v6123 >> (zext<64>(extract<7:0>(v6114)) & 0x3f))
  t201 = (v6130 ^ v6108)
  t202 = (v6137 * v6097)
  t203 = (v6144 ^ v6045)
  t204 = concat(0x2d31ba36a89d92, ((v6163 == 1) ? 0x1 : 0x0))
  t205 = (v6173 ^ v6171)
  t206 = (v6175 * v6171)
  t207 = (v6186 >> 0x3c)
  t208 = (v6195 >> 0x20)
  t209 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
  t210 = (v6204 ^ v6182)
  t211 = (v6211 * v6171)
  t212 = zext<?>(v6222)
  t213 = concat(extract<63:8>(v6223), (((v6082 == 1) ? 0x1 : 0x0) & ((v6163 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v6223), 0x0)
  t215 = (v6218 ^ v6045)
  t216 = concat(0x0, ((v6261 == 1) ? 0x1 : 0x0))
  t217 = (v6274 ^ v6272)
  t218 = (v6276 * v6272)
  t219 = (v6287 >> 0x3c)
  t220 = (v6296 >> 0x20)
  t221 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t222 = (v6305 ^ v6283)
  t223 = (v6312 * v6272)
  t224 = (v6319 ^ v6045)
  t225 = (v6355 ^ v6351)
  t226 = (v6357 * v6351)
  t227 = (v6368 >> 0x3c)
  t228 = (v6377 >> 0x20)
  t229 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t230 = (v6386 ^ v6364)
  t231 = (v6403 * v6351)
  t232 = (v6416 ^ v6414)
  t233 = (v6418 * v6414)
  t234 = (v6429 >> 0x3c)
  t235 = (v6438 >> 0x20)
  t236 = (v6440 >> (zext<64>(extract<7:0>(v6431)) & 0x3f))
  t237 = (v6447 ^ v6425)
  t238 = (v6454 * v6414)
  t239 = (v6461 ^ v6410)
  t240 = (v6474 ^ v6472)
  t241 = (v6476 * v6472)
  t242 = (v6487 >> 0x3c)
  t243 = (v6496 >> 0x20)
  t244 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t245 = (v6512 ^ v6465)
  t246 = (v6505 ^ v6483)
  t247 = (v6521 * v6472)
  t248 = (v6528 ^ v6410)
  t249 = (v6539 ^ v6532)
  t250 = (v6541 | v6514)
  t251 = (v6557 ^ v6555)
  t252 = (v6559 * v6555)
  t253 = (v6570 >> 0x3c)
  t254 = (v6579 >> 0x20)
  t255 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
  t256 = (v6588 ^ v6566)
  t257 = (v6595 * v6555)
  t258 = (v6602 ^ v6410)
  t259 = (v6613 ^ v6606)
  t260 = (v6395 + v6330)
  t261 = (v6615 | v6548)
  t262 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v6661)
  t264 = (v6353 ^ v6671)
  t265 = (v6673 * v6671)
  t266 = (v6684 >> 0x3c)
  t267 = (v6693 >> 0x20)
  t268 = (v6695 >> (zext<64>(extract<7:0>(v6686)) & 0x3f))
  t269 = (v6702 ^ v6680)
  t270 = (v6709 * v6671)
  t271 = (v6716 ^ v6410)
  t272 = (v6759 + v6751)
  t273 = (v6861 - v6865)
  t274 = (v6875 + v6867)
  t275 = (v6887 ^ v6885)
  t276 = (v6889 * v6885)
  t277 = (v6900 >> 0x3c)
  t278 = (v6909 >> 0x20)
  t279 = (v6911 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
  t280 = (v6918 ^ v6896)
  t281 = (v6939 * v6885)
  t282 = (v5951 ^ v6950)
  t283 = (v6952 * v6950)
  t284 = (v6963 >> 0x3c)
  t285 = (v6972 >> 0x20)
  t286 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t287 = (v6981 ^ v6959)
  t288 = (v6988 * v6950)
  t289 = (v6995 ^ v6946)
  t290 = (v7017 ^ v6999)
  t291 = (v7026 + v7019)
  t292 = (v7036 & v7038)
  t293 = (v7028 + v6859)
  t294 = (v7047 & v7038)
  t295 = (v7028 >> 0x22)
  t296 = zext<?>(v7091)
  t297 = (v7092 << 0x22)
  t298 = (v7100 | v7049)
  t299 = (v7114 * v7107)
  t300 = (v7131 - v6931)
  t301 = (v7133 + v7124)
  t302 = (v7116 - v6931)
  t303 = (v7179 + v7171)
  t304 = (v7212 - v7214)
  t305 = (v7238 - v7230)
  t306 = -(v7276)
  t307 = (v7403 >> 0x37)
  t308 = (v7455 ^ v7453)
  t309 = (v7457 * v7453)
  t310 = (v7468 >> 0x3c)
  t311 = (v7477 >> 0x20)
  t312 = (v7479 >> (zext<64>(extract<7:0>(v7470)) & 0x3f))
  t313 = (v7486 ^ v7464)
  t314 = (v7501 * v7453)
  t315 = (v7514 ^ v7512)
  t316 = (v7516 * v7512)
  t317 = (v7527 >> 0x3c)
  t318 = (v7536 >> 0x20)
  t319 = (v7538 >> (zext<64>(extract<7:0>(v7529)) & 0x3f))
  t320 = (v7545 ^ v7523)
  t321 = (v7552 * v7512)
  t322 = (v7559 ^ v7508)
  t323 = (v7581 ^ v7563)
  t324 = (v7590 * v7583)
  t325 = (v7596 + v7592)
  t326 = (v7688 ^ v7684)
  t327 = (v7690 * v7684)
  t328 = (v7701 >> 0x3c)
  t329 = (v7710 >> 0x20)
  t330 = (v7712 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
  t331 = (v7719 ^ v7697)
  t332 = (v7745 * v7684)
  t333 = (v7758 ^ v7756)
  t334 = (v7760 * v7756)
  t335 = (v7771 >> 0x3c)
  t336 = (v7780 >> 0x20)
  t337 = (v7782 >> (zext<64>(extract<7:0>(v7773)) & 0x3f))
  t338 = (v7789 ^ v7767)
  t339 = (v7796 * v7756)
  t340 = (v7752 ^ v7803)
  t341 = (v7814 ^ v7807)
  t342 = (v7825 ^ v7823)
  t343 = (v7827 * v7823)
  t344 = (v7838 >> 0x3c)
  t345 = (v7847 >> 0x20)
  t346 = (v7849 >> (zext<64>(extract<7:0>(v7840)) & 0x3f))
  t347 = (v7856 ^ v7834)
  t348 = (v7863 * v7823)
  t349 = (v7870 ^ v7803)
  t350 = (v7881 ^ v7874)
  t351 = (v7883 | v7816)
  t352 = concat(0x0, ((v7914 == 1) ? 0x1 : 0x0))
  t353 = (v7920 ^ v7918)
  t354 = (v7922 * v7918)
  t355 = (v7933 >> 0x3c)
  t356 = (v7942 >> 0x20)
  t357 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t358 = (v7951 ^ v7929)
  t359 = (v7958 * v7918)
  t360 = (v7965 ^ v7803)
  t361 = concat(0x0, ((v7991 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v7995)
  t363 = (v7996 | v3709)
  t364 = (v8003 * v7894)
  t365 = (v8016 >> 0x19)
  t366 = zext<?>(v8027)
  t367 = zext<?>(v8030)
  t368 = zext<?>(v8038)
  t369 = zext<?>(v8047)
  t370 = (v8048 << 0x19)
  t371 = zext<?>(v8065)
  t372 = zext<?>(v8068)
  t373 = (v8069 | v8058)
  t374 = zext<?>(v8085)
  t375 = zext<?>(v8088)
  t376 = zext<?>(v8096)
  t377 = zext<?>(v8099)
  t378 = zext<?>(v8107)
  t379 = zext<?>(v8115)
  t380 = zext<?>(v8118)
  t381 = concat(0x0, (((~(v8137) & ~(v8141)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v8145)
  t383 = zext<?>(v8148)
  t384 = zext<?>(v8157)
  t385 = concat(0x0, (((~(v8174) & ~(v8178)) == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v8182)
  t387 = concat(0x0, ((v8203 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v8207)
  t389 = zext<?>(v8215)
  t390 = concat(extract<63:16>(v8216), (extract<15:0>(v8215) - zext<?>(v8225)))
  t391 = zext<?>(v8276)
  t392 = (v8277 << 0x32)
  t393 = (v8076 & v8292)
  t394 = (v8294 - v8268)
  t395 = (v8301 + v8285)
  t396 = (v8323 - v8268)
  t397 = -(v8452)
  t398 = (v8486 * v8488)
  t399 = (v8490 + v8478)
  t400 = (v8478 + v8488)
  t401 = (v8554 + v3059)
  t402 = (v8556 + v8546)
  t403 = (v8595 ^ v8597)
  t404 = (v8606 * v8599)
  t405 = (v8546 - v8572)
  t406 = (v8587 + v8612)
  t407 = (v8644 + v8636)
  t408 = (v8646 + v8608)
  t409 = (v8572 + v8245)
  t410 = (v8736 ^ v8597)
  t411 = (v8745 + v8738)
  t412 = (v8769 & v8771)
  t413 = (v8747 + v8720)
  t414 = (v8780 & v8771)
  t415 = (v8747 >> 0x22)
  t416 = zext<?>(v8804)
  t417 = (v8805 << 0x22)
  t418 = (v8813 | v8782)
  t419 = (v8827 * v8820)
  t420 = (v8829 + v8761)
  t421 = zext<?>(v8877)
  t422 = zext<?>(v8882)
  t423 = zext<?>(v8892)
  t424 = zext<?>(v8895)
  t425 = zext<?>(v8903)
  t426 = zext<?>(v8912)
  t427 = zext<?>(v8921)
  t428 = zext<?>(v8929)
  t429 = zext<?>(v8938)
  t430 = zext<?>(v8941)
  t431 = zext<?>(v8950)
  t432 = (v8958 >> 0x19)
  t433 = zext<?>(v8967)
  t434 = zext<?>(v8970)
  t435 = (v8985 >> 0x18)
  t436 = zext<?>(v8994)
  t437 = concat(0x0, (((~(v9011) & ~(v9015)) == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v9027)
  t439 = zext<?>(v9038)
  t440 = zext<?>(v9047)
  t441 = (v9048 << 0x19)
  t442 = (v8951 | v9058)
  t443 = zext<?>(v9072)
  t444 = zext<?>(v9080)
  t445 = (v9090 >> 0x32)
  t446 = (v9088 >> 0x31)
  t447 = zext<?>(v9106)
  t448 = concat(0x0, (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0))
  t449 = zext<?>(v9148)
  t450 = zext<?>(v9156)
  t451 = concat(0x0, ((v9177 == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v9181)
  t453 = zext<?>(v9189)
  t454 = zext<?>(v9197)
  t455 = concat(extract<63:16>(v9092), (extract<15:0>(v9092) + zext<?>(v9208)))
  t456 = zext<?>(v9320)
  t457 = (v9065 & v9329)
  t458 = zext<?>(v9338)
  t459 = (v9339 << 0x32)
  t460 = (v9331 - v9354)
  t461 = (v9356 + v9347)
  t462 = (v9378 - v9354)
  t463 = (v9427 - v9429)
  t464 = (v9464 - v9466)
  t465 = (v9499 ^ v6999)
  t466 = (v9508 + v9501)
  t467 = (v9518 & v9520)
  t468 = (v9529 + v9510)
  t469 = (v9531 & v9520)
  t470 = -(v9548)
  t471 = (v9510 >> 0x22)
  t472 = zext<?>(v9594)
  t473 = (v9595 << 0x22)
  t474 = (v9603 | v9539)
  t475 = (v9617 * v9610)
  t476 = (v9619 - v9571)
  t477 = (v9742 ^ v7563)
  t478 = (v9751 * v9744)
  t479 = (v9744 * v9757)
  t480 = extract<127:64>((zext<?>(v9744) * 0xb21f629144ef9f81))
  t481 = (v9764 + v9760)
  t482 = (v9766 + v9753)
  t483 = (v9774 - zext<?>(v9784))
  t484 = (v9790 - zext<?>(v9800))
  t485 = (v9814 + v9798)
  t486 = ((v9824 + v9806) + zext<?>(v9818))
  t487 = concat(0x0, ((v5247 == 1) ? 0x1 : 0x0))
  t488 = concat(0x0, (((v5247 == 1) ? 0x1 : 0x0) & ((v5321 == 1) ? 0x1 : 0x0)))
  t489 = concat(0x0, ((((v5247 == 1) ? 0x1 : 0x0) & ((v5321 == 1) ? 0x1 : 0x0)) & ((v5171 == 1) ? 0x1 : 0x0)))
  t490 = zext<?>(v9851)
  t491 = zext<?>(v9943)
  t492 = zext<?>(v9946)
  t493 = zext<?>(v9954)
  t494 = concat(extract<63:8>(v9955), (((v6261 == 1) ? 0x1 : 0x0) & ((v6163 == 1) ? 0x1 : 0x0)))
  t495 = concat(extract<63:8>(v9955), 0x0)
  t496 = (v10061 - v10063)
  t497 = (v10087 - v10079)
  t498 = (v10097 + v10089)
  t499 = (v10079 + v2805)
  t500 = (v10115 + v10107)
  t501 = (v10550 * v10548)
  t502 = (v10556 >> 0x20)
  t503 = (v10565 >> 0x3c)
  t504 = (v10558 >> (zext<64>(extract<7:0>(v10567)) & 0x3f))
  t505 = (v10552 ^ v10574)
  t506 = (v10612 * v10548)
  t507 = (v10619 ^ v10386)
  t508 = (v10674 * v10623)
  t509 = (v10680 ^ v10676)
  t510 = zext<?>(v10702)
  t511 = (v10712 * v10623)
  t512 = (v10718 ^ v10714)
  t513 = (((v10746 | v10750) == 1) ? v10664 : v10736)
  t514 = (((~(v10767) & ~(v10771)) == 1) ? v10720 : v10763)
  t515 = (v10775 * v10623)
  t516 = (v10781 ^ v10386)
  t517 = (v10794 ^ v10777)
  t518 = (v10808 * v10623)
  t519 = (v10814 - v10810)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2050)
  t528 = extract<55:48>(v2050)
  t529 = extract<47:40>(v2050)
  t530 = extract<39:32>(v2050)
  t531 = extract<31:24>(v2050)
  t532 = extract<23:16>(v2050)
  t533 = extract<15:8>(v2050)
  t534 = extract<63:56>(v2056)
  t535 = extract<55:48>(v2056)
  t536 = extract<47:40>(v2056)
  t537 = extract<39:32>(v2056)
  t538 = extract<31:24>(v2056)
  t539 = extract<23:16>(v2056)
  t540 = extract<15:8>(v2056)
  t541 = extract<63:56>(v2048)
  t542 = extract<55:48>(v2048)
  t543 = extract<47:40>(v2048)
  t544 = extract<39:32>(v2048)
  t545 = extract<31:24>(v2048)
  t546 = extract<23:16>(v2048)
  t547 = extract<15:8>(v2048)
  t548 = extract<63:56>(v2049)
  t549 = extract<55:48>(v2049)
  t550 = extract<47:40>(v2049)
  t551 = extract<39:32>(v2049)
  t552 = extract<31:24>(v2049)
  t553 = extract<23:16>(v2049)
  t554 = extract<15:8>(v2049)
  t555 = extract<63:56>(v2055)
  t556 = extract<55:48>(v2055)
  t557 = extract<47:40>(v2055)
  t558 = extract<39:32>(v2055)
  t559 = extract<31:24>(v2055)
  t560 = extract<23:16>(v2055)
  t561 = extract<15:8>(v2055)
  t562 = extract<63:56>(v2054)
  t563 = extract<55:48>(v2054)
  t564 = extract<47:40>(v2054)
  t565 = extract<39:32>(v2054)
  t566 = extract<31:24>(v2054)
  t567 = extract<23:16>(v2054)
  t568 = extract<15:8>(v2054)
  t569 = extract<63:56>(v2051)
  t570 = extract<55:48>(v2051)
  t571 = extract<47:40>(v2051)
  t572 = extract<39:32>(v2051)
  t573 = extract<31:24>(v2051)
  t574 = extract<23:16>(v2051)
  t575 = extract<15:8>(v2051)
  t576 = extract<63:56>(v2247)
  t577 = extract<55:48>(v2247)
  t578 = extract<47:40>(v2247)
  t579 = extract<39:32>(v2247)
  t580 = extract<31:24>(v2247)
  t581 = extract<23:16>(v2247)
  t582 = extract<15:8>(v2247)
  t583 = extract<63:56>(v2058)
  t584 = extract<55:48>(v2058)
  t585 = extract<47:40>(v2058)
  t586 = extract<39:32>(v2058)
  t587 = extract<31:24>(v2058)
  t588 = extract<23:16>(v2058)
  t589 = extract<15:8>(v2058)
  t590 = extract<63:56>(v2053)
  t591 = extract<55:48>(v2053)
  t592 = extract<47:40>(v2053)
  t593 = extract<39:32>(v2053)
  t594 = extract<31:24>(v2053)
  t595 = extract<23:16>(v2053)
  t596 = extract<15:8>(v2053)
  t597 = extract<63:56>(v2057)
  t598 = extract<55:48>(v2057)
  t599 = extract<47:40>(v2057)
  t600 = extract<39:32>(v2057)
  t601 = extract<31:24>(v2057)
  t602 = extract<23:16>(v2057)
  t603 = extract<15:8>(v2057)
  t604 = extract<63:56>(v2818)
  t605 = extract<55:48>(v2818)
  t606 = extract<47:40>(v2818)
  t607 = extract<39:32>(v2818)
  t608 = extract<31:24>(v2818)
  t609 = extract<23:16>(v2818)
  t610 = extract<15:8>(v2818)
  t611 = extract<63:56>(v2994)
  t612 = extract<55:48>(v2994)
  t613 = extract<47:40>(v2994)
  t614 = extract<39:32>(v2994)
  t615 = extract<31:24>(v2994)
  t616 = extract<23:16>(v2994)
  t617 = extract<15:8>(v2994)
  t618 = extract<63:56>(v3020)
  t619 = extract<55:48>(v3020)
  t620 = extract<47:40>(v3020)
  t621 = extract<39:32>(v3020)
  t622 = extract<31:24>(v3020)
  t623 = extract<23:16>(v3020)
  t624 = extract<15:8>(v3020)
  t625 = extract<63:56>(v3033)
  t626 = extract<55:48>(v3033)
  t627 = extract<47:40>(v3033)
  t628 = extract<39:32>(v3033)
  t629 = extract<31:24>(v3033)
  t630 = extract<23:16>(v3033)
  t631 = extract<15:8>(v3033)
  t632 = extract<63:56>(v3046)
  t633 = extract<55:48>(v3046)
  t634 = extract<47:40>(v3046)
  t635 = extract<39:32>(v3046)
  t636 = extract<31:24>(v3046)
  t637 = extract<23:16>(v3046)
  t638 = extract<15:8>(v3046)
  t639 = extract<63:56>(v3059)
  t640 = extract<55:48>(v3059)
  t641 = extract<47:40>(v3059)
  t642 = extract<39:32>(v3059)
  t643 = extract<31:24>(v3059)
  t644 = extract<23:16>(v3059)
  t645 = extract<15:8>(v3059)
  t646 = extract<63:56>(v3085)
  t647 = extract<55:48>(v3085)
  t648 = extract<47:40>(v3085)
  t649 = extract<39:32>(v3085)
  t650 = extract<31:24>(v3085)
  t651 = extract<23:16>(v3085)
  t652 = extract<15:8>(v3085)
  t653 = extract<63:56>(v3098)
  t654 = extract<55:48>(v3098)
  t655 = extract<47:40>(v3098)
  t656 = extract<39:32>(v3098)
  t657 = extract<31:24>(v3098)
  t658 = extract<23:16>(v3098)
  t659 = extract<15:8>(v3098)
  t660 = extract<63:56>(v3111)
  t661 = extract<55:48>(v3111)
  t662 = extract<47:40>(v3111)
  t663 = extract<39:32>(v3111)
  t664 = extract<31:24>(v3111)
  t665 = extract<23:16>(v3111)
  t666 = extract<15:8>(v3111)
  t667 = extract<63:56>(v3124)
  t668 = extract<55:48>(v3124)
  t669 = extract<47:40>(v3124)
  t670 = extract<39:32>(v3124)
  t671 = extract<31:24>(v3124)
  t672 = extract<23:16>(v3124)
  t673 = extract<15:8>(v3124)
  t674 = extract<63:56>(v3150)
  t675 = extract<55:48>(v3150)
  t676 = extract<47:40>(v3150)
  t677 = extract<39:32>(v3150)
  t678 = extract<31:24>(v3150)
  t679 = extract<23:16>(v3150)
  t680 = extract<15:8>(v3150)
  t681 = (v3262 - 0x1)
  t682 = (extract<31:0>(v3243) - (0xffffffff + zext<?>(v3288)))
  t683 = (v3279 - v3262)
  t684 = (v3294 - zext<?>(v3305))
  t685 = -(v3311)
  t686 = (v3320 >> 0x1e)
  t687 = (v3329 & 0x1)
  t688 = extract<31:0>(v3347)
  t689 = ((extract<7:0>(v3347) & (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1))) ^ (((v3651 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3347) & extract<7:0>(v3337)) ^ extract<7:0>(v3337)) ^ 0x1)))
  t690 = zext<?>(v3707)
  t691 = extract<63:56>(v3709)
  t692 = extract<55:48>(v3709)
  t693 = extract<47:40>(v3709)
  t694 = extract<39:32>(v3709)
  t695 = extract<31:24>(v3708)
  t696 = extract<23:16>(v3708)
  t697 = extract<15:8>(v3708)
  t698 = extract<63:56>(v3835)
  t699 = extract<55:48>(v3835)
  t700 = extract<47:40>(v3835)
  t701 = extract<39:32>(v3835)
  t702 = extract<31:24>(v3835)
  t703 = extract<23:16>(v3835)
  t704 = extract<15:8>(v3835)
  t705 = extract<63:56>(v3879)
  t706 = extract<55:48>(v3879)
  t707 = extract<47:40>(v3879)
  t708 = extract<39:32>(v3879)
  t709 = extract<31:24>(v3879)
  t710 = extract<23:16>(v3879)
  t711 = extract<15:8>(v3879)
  t712 = extract<63:56>(v3923)
  t713 = extract<55:48>(v3923)
  t714 = extract<47:40>(v3923)
  t715 = extract<39:32>(v3923)
  t716 = extract<31:24>(v3923)
  t717 = extract<23:16>(v3923)
  t718 = extract<15:8>(v3923)
  t719 = extract<63:56>(v4009)
  t720 = extract<55:48>(v4009)
  t721 = extract<47:40>(v4009)
  t722 = extract<39:32>(v4009)
  t723 = extract<31:24>(v4009)
  t724 = extract<23:16>(v4009)
  t725 = extract<15:8>(v4009)
  t726 = extract<63:56>(v4053)
  t727 = extract<55:48>(v4053)
  t728 = extract<47:40>(v4053)
  t729 = extract<39:32>(v4053)
  t730 = extract<31:24>(v4053)
  t731 = extract<23:16>(v4053)
  t732 = extract<15:8>(v4053)
  t733 = extract<63:56>(v4097)
  t734 = extract<55:48>(v4097)
  t735 = extract<47:40>(v4097)
  t736 = extract<39:32>(v4097)
  t737 = extract<31:24>(v4097)
  t738 = extract<23:16>(v4097)
  t739 = extract<15:8>(v4097)
  t740 = extract<63:56>(v4141)
  t741 = extract<55:48>(v4141)
  t742 = extract<47:40>(v4141)
  t743 = extract<39:32>(v4141)
  t744 = extract<31:24>(v4141)
  t745 = extract<23:16>(v4141)
  t746 = extract<15:8>(v4141)
  t747 = (v4433 - v4424)
  t748 = (extract<31:0>(v4442) + zext<?>(v4451))
  t749 = (v4783 - 0x1)
  t750 = (extract<31:0>(v4807) + zext<?>(v4816))
  t751 = extract<63:56>(v4838)
  t752 = extract<55:48>(v4838)
  t753 = extract<47:40>(v4838)
  t754 = extract<39:32>(v4838)
  t755 = extract<31:24>(v4838)
  t756 = extract<23:16>(v4838)
  t757 = extract<15:8>(v4838)
  t758 = extract<63:56>(v5050)
  t759 = extract<55:48>(v5050)
  t760 = extract<47:40>(v5050)
  t761 = extract<39:32>(v5050)
  t762 = extract<31:24>(v5050)
  t763 = extract<23:16>(v5050)
  t764 = extract<15:8>(v5050)
  t765 = extract<63:56>(v5118)
  t766 = extract<55:48>(v5118)
  t767 = extract<47:40>(v5118)
  t768 = extract<39:32>(v5118)
  t769 = extract<31:24>(v5118)
  t770 = extract<23:16>(v5118)
  t771 = extract<15:8>(v5118)
  t772 = (v5156 - v5163)
  t773 = ((v5171 == 1) ? 0x1 : 0x0)
  t774 = (v5232 - v5239)
  t775 = ((v5247 == 1) ? 0x1 : 0x0)
  t776 = (v5306 - v5313)
  t777 = ((v5321 == 1) ? 0x1 : 0x0)
  t778 = extract<31:0>(v5249)
  t779 = ((((v5247 == 1) ? 0x1 : 0x0) & ((v5171 == 1) ? 0x1 : 0x0)) & ((v5321 == 1) ? 0x1 : 0x0))
  t780 = zext<?>(v5607)
  t781 = (extract<31:0>(v5881) + zext<?>(v5904))
  t782 = ((v5910 + 0xffffffff) + 0x1)
  t783 = (v6060 - v6067)
  t784 = (v6148 - v6155)
  t785 = ((v6163 == 1) ? 0x1 : 0x0)
  t786 = extract<31:0>(v6084)
  t787 = (v6239 - v6246)
  t788 = ((v6261 == 1) ? 0x1 : 0x0)
  t789 = extract<31:0>(v6263)
  t790 = extract<63:56>(v6323)
  t791 = extract<55:48>(v6323)
  t792 = extract<47:40>(v6323)
  t793 = extract<39:32>(v6323)
  t794 = extract<31:24>(v6323)
  t795 = extract<23:16>(v6323)
  t796 = extract<15:8>(v6323)
  t797 = extract<31:0>(v6659)
  t798 = ((v6657 == 1) ? 0x1 : 0x0)
  t799 = extract<63:56>(v6999)
  t800 = extract<55:48>(v6999)
  t801 = extract<47:40>(v6999)
  t802 = extract<39:32>(v6999)
  t803 = extract<31:24>(v6999)
  t804 = extract<23:16>(v6999)
  t805 = extract<15:8>(v6999)
  t806 = (v7049 - v7040)
  t807 = ((extract<31:0>(v7076) + 0x1fff) + zext<?>(v7085))
  t808 = extract<63:56>(v7193)
  t809 = extract<55:48>(v7193)
  t810 = extract<47:40>(v7193)
  t811 = extract<39:32>(v7193)
  t812 = extract<31:24>(v7193)
  t813 = extract<23:16>(v7193)
  t814 = extract<15:8>(v7193)
  t815 = extract<63:56>(v7412)
  t816 = extract<55:48>(v7412)
  t817 = extract<47:40>(v7412)
  t818 = extract<39:32>(v7412)
  t819 = extract<31:24>(v7412)
  t820 = extract<23:16>(v7412)
  t821 = extract<15:8>(v7412)
  t822 = extract<63:56>(v7563)
  t823 = extract<55:48>(v7563)
  t824 = extract<47:40>(v7563)
  t825 = extract<39:32>(v7563)
  t826 = extract<31:24>(v7563)
  t827 = extract<23:16>(v7563)
  t828 = extract<15:8>(v7563)
  t829 = (v7969 - v7976)
  t830 = (extract<31:0>(v7993) & extract<31:0>(v7916))
  t831 = extract<31:0>(v8018)
  t832 = (v8027 | 0x3ffff)
  t833 = (0x3ffff + extract<31:0>(v8018))
  t834 = (v8038 - v8030)
  t835 = extract<31:0>(v8014)
  t836 = (v8065 & 0x1ffffff)
  t837 = (v8085 & 0x1ffffff)
  t838 = (v8096 & 0x1ffffff)
  t839 = (v8047 & 0x1ffffff)
  t840 = extract<31:0>((0xffffffffffffffff + v8014))
  t841 = (v8115 & 0x1ffffff)
  t842 = (v8088 - v8118)
  t843 = extract<31:0>((v8018 + v8143))
  t844 = (v8145 + 0x3ffff)
  t845 = (v8148 & 0x1ffffff)
  t846 = (v8107 - v8157)
  t847 = (v8030 + extract<31:0>(v8143))
  t848 = (v8182 & 0x1ffffff)
  t849 = (extract<31:0>(v8205) & extract<31:0>(v8143))
  t850 = (v8207 | extract<31:0>(v8180))
  t851 = (v8157 - v8099)
  t852 = -(extract<31:0>(v8237))
  t853 = (v8782 - v8773)
  t854 = ((extract<31:0>(v8789) + 0x1fff) + zext<?>(v8798))
  t855 = extract<31:0>(v8875)
  t856 = (v8877 & 0x1ffffff)
  t857 = (v8892 & 0x62618d)
  t858 = (v8895 + v8895)
  t859 = (0x62618d + extract<31:0>(v8875))
  t860 = (v8912 & 0x1ffffff)
  t861 = -(v8903)
  t862 = extract<31:0>((v8875 + v8930))
  t863 = (v8938 + 0x62618d)
  t864 = (v8941 & 0x1ffffff)
  t865 = extract<31:0>(v8960)
  t866 = (v8967 & 0x1ffffff)
  t867 = extract<31:24>(v8970)
  t868 = extract<23:16>(v8970)
  t869 = extract<15:8>(v8970)
  t870 = (extract<31:0>(v8987) & 0xf3a086)
  t871 = (v8950 - v8921)
  t872 = (v8921 - v8882)
  t873 = ((extract<31:0>(v8960) + 0x179d043) + zext<?>(v9021))
  t874 = (v9027 - v8994)
  t875 = (v9038 - extract<31:0>(v9017))
  t876 = (v9047 & 0x1ffffff)
  t877 = (v9027 & 0x1ffffff)
  t878 = (extract<31:0>(v9099) & 0x39df)
  t879 = (v9072 - v9080)
  t880 = extract<63:56>(v9135)
  t881 = extract<55:48>(v9135)
  t882 = extract<47:40>(v9135)
  t883 = extract<39:32>(v9135)
  t884 = extract<31:24>(v9135)
  t885 = extract<23:16>(v9135)
  t886 = extract<15:8>(v9135)
  t887 = (v8994 | extract<31:0>(v9017))
  t888 = -(v9148)
  t889 = (v9156 & 0x1ffffff)
  t890 = (extract<31:0>(v9179) & extract<31:0>(v9017))
  t891 = (v9181 | extract<31:0>(v9129))
  t892 = (v9189 + v9106)
  t893 = (v9080 - v8970)
  t894 = extract<63:56>(v9229)
  t895 = extract<55:48>(v9229)
  t896 = extract<47:40>(v9229)
  t897 = extract<39:32>(v9229)
  t898 = extract<31:24>(v9229)
  t899 = extract<23:16>(v9229)
  t900 = extract<15:8>(v9229)
  t901 = extract<63:56>(v9242)
  t902 = extract<55:48>(v9242)
  t903 = extract<47:40>(v9242)
  t904 = extract<39:32>(v9242)
  t905 = extract<31:24>(v9242)
  t906 = extract<23:16>(v9242)
  t907 = extract<15:8>(v9242)
  t908 = extract<63:56>(v8406)
  t909 = extract<55:48>(v8406)
  t910 = extract<47:40>(v8406)
  t911 = extract<39:32>(v8406)
  t912 = extract<31:24>(v8406)
  t913 = extract<23:16>(v8406)
  t914 = extract<15:8>(v8406)
  t915 = extract<63:56>(v8534)
  t916 = extract<55:48>(v8534)
  t917 = extract<47:40>(v8534)
  t918 = extract<39:32>(v8534)
  t919 = extract<31:24>(v8534)
  t920 = extract<23:16>(v8534)
  t921 = extract<15:8>(v8534)
  t922 = extract<63:56>(v8710)
  t923 = extract<55:48>(v8710)
  t924 = extract<47:40>(v8710)
  t925 = extract<39:32>(v8710)
  t926 = extract<31:24>(v8710)
  t927 = extract<23:16>(v8710)
  t928 = extract<15:8>(v8710)
  t929 = (extract<31:0>(v9312) - v9197)
  t930 = (v9320 + 0x1cef)
  t931 = extract<63:56>(v9408)
  t932 = extract<55:48>(v9408)
  t933 = extract<47:40>(v9408)
  t934 = extract<39:32>(v9408)
  t935 = extract<31:24>(v9408)
  t936 = extract<23:16>(v9408)
  t937 = extract<15:8>(v9408)
  t938 = extract<63:56>(v9445)
  t939 = extract<55:48>(v9445)
  t940 = extract<47:40>(v9445)
  t941 = extract<39:32>(v9445)
  t942 = extract<31:24>(v9445)
  t943 = extract<23:16>(v9445)
  t944 = extract<15:8>(v9445)
  t945 = extract<63:56>(v9480)
  t946 = extract<55:48>(v9480)
  t947 = extract<47:40>(v9480)
  t948 = extract<39:32>(v9480)
  t949 = extract<31:24>(v9480)
  t950 = extract<23:16>(v9480)
  t951 = extract<15:8>(v9480)
  t952 = (v9539 - v9522)
  t953 = ((extract<31:0>(v9579) + 0x1fff) + zext<?>(v9588))
  t954 = ((((v5247 == 1) ? 0x1 : 0x0) & ((v5321 == 1) ? 0x1 : 0x0)) & ((v5171 == 1) ? 0x1 : 0x0))
  t955 = zext<?>(v9850)
  t956 = extract<63:56>(v9885)
  t957 = extract<55:48>(v9885)
  t958 = extract<47:40>(v9885)
  t959 = extract<39:32>(v9885)
  t960 = extract<31:24>(v9885)
  t961 = extract<23:16>(v9885)
  t962 = extract<15:8>(v9885)
  t963 = extract<63:56>(v9665)
  t964 = extract<55:48>(v9665)
  t965 = extract<47:40>(v9665)
  t966 = extract<39:32>(v9665)
  t967 = extract<31:24>(v9665)
  t968 = extract<23:16>(v9665)
  t969 = extract<15:8>(v9665)
  t970 = (v9943 | 0xab5fc541)
  t971 = extract<63:56>(v10131)
  t972 = extract<55:48>(v10131)
  t973 = extract<47:40>(v10131)
  t974 = extract<39:32>(v10131)
  t975 = extract<31:24>(v10131)
  t976 = extract<23:16>(v10131)
  t977 = extract<15:8>(v10131)
  t978 = extract<63:56>(v10380)
  t979 = extract<55:48>(v10380)
  t980 = extract<47:40>(v10380)
  t981 = extract<39:32>(v10380)
  t982 = extract<31:24>(v10380)
  t983 = extract<23:16>(v10380)
  t984 = extract<15:8>(v10380)
  t985 = extract<63:56>(v10384)
  t986 = extract<55:48>(v10384)
  t987 = extract<47:40>(v10384)
  t988 = extract<39:32>(v10384)
  t989 = extract<31:24>(v10384)
  t990 = extract<23:16>(v10384)
  t991 = extract<15:8>(v10384)
  t992 = extract<63:56>(v10404)
  t993 = extract<55:48>(v10404)
  t994 = extract<47:40>(v10404)
  t995 = extract<39:32>(v10404)
  t996 = extract<31:24>(v10404)
  t997 = extract<23:16>(v10404)
  t998 = extract<15:8>(v10404)
  t999 = extract<63:56>(v10400)
  t1000 = extract<55:48>(v10400)
  t1001 = extract<47:40>(v10400)
  t1002 = extract<39:32>(v10400)
  t1003 = extract<31:24>(v10400)
  t1004 = extract<23:16>(v10400)
  t1005 = extract<15:8>(v10400)
  t1006 = extract<63:56>(v10358)
  t1007 = extract<55:48>(v10358)
  t1008 = extract<47:40>(v10358)
  t1009 = extract<39:32>(v10358)
  t1010 = extract<31:24>(v10358)
  t1011 = extract<23:16>(v10358)
  t1012 = extract<15:8>(v10358)
  t1013 = extract<63:56>(v10414)
  t1014 = extract<55:48>(v10414)
  t1015 = extract<47:40>(v10414)
  t1016 = extract<39:32>(v10414)
  t1017 = extract<31:24>(v10414)
  t1018 = extract<23:16>(v10414)
  t1019 = extract<15:8>(v10414)
  t1020 = extract<63:56>(v10392)
  t1021 = extract<55:48>(v10392)
  t1022 = extract<47:40>(v10392)
  t1023 = extract<39:32>(v10392)
  t1024 = extract<31:24>(v10392)
  t1025 = extract<23:16>(v10392)
  t1026 = extract<15:8>(v10392)
  t1027 = extract<63:56>(v10540)
  t1028 = extract<55:48>(v10540)
  t1029 = extract<47:40>(v10540)
  t1030 = extract<39:32>(v10540)
  t1031 = extract<31:24>(v10540)
  t1032 = extract<23:16>(v10540)
  t1033 = extract<15:8>(v10540)
  t1034 = extract<63:56>(v10542)
  t1035 = extract<55:48>(v10542)
  t1036 = extract<47:40>(v10542)
  t1037 = extract<39:32>(v10542)
  t1038 = extract<31:24>(v10542)
  t1039 = extract<23:16>(v10542)
  t1040 = extract<15:8>(v10542)
  t1041 = extract<31:0>(v10682)
  t1042 = -(v10664)
  t1043 = extract<63:56>(v10664)
  t1044 = extract<55:48>(v10664)
  t1045 = extract<47:40>(v10664)
  t1046 = extract<39:32>(v10664)
  t1047 = extract<31:24>(v10664)
  t1048 = extract<23:16>(v10664)
  t1049 = extract<15:8>(v10664)
  t1050 = -(v10729)
  t1051 = extract<63:56>(v10386)
  t1052 = extract<55:48>(v10386)
  t1053 = extract<47:40>(v10386)
  t1054 = extract<39:32>(v10386)
  t1055 = extract<31:24>(v10386)
  t1056 = extract<23:16>(v10386)
  t1057 = extract<15:8>(v10386)
  t1058 = extract<7:0>(v10810)
  t1059 = (0x2 * extract<7:0>(v10810))
  t1060 = (0x3 * extract<7:0>(v10810))
  t1061 = (0x4 * extract<7:0>(v10810))
  t1062 = (0x5 * extract<7:0>(v10810))
  t1063 = (0x6 * extract<7:0>(v10810))
  t1064 = (0x7 * extract<7:0>(v10810))
  t1065 = (0x8 * extract<7:0>(v10810))
  t1066 = (0x9 * extract<7:0>(v10810))
  t1067 = (0xa * extract<7:0>(v10810))
  t1068 = (0xb * extract<7:0>(v10810))
  t1069 = (0xc * extract<7:0>(v10810))
  t1070 = (0xd * extract<7:0>(v10810))
  t1071 = (0xe * extract<7:0>(v10810))
  t1072 = (0xf * extract<7:0>(v10810))
  t1073 = (0x10 * extract<7:0>(v10810))
  t1074 = (0x11 * extract<7:0>(v10810))
  t1075 = (0x12 * extract<7:0>(v10810))
  t1076 = (0x13 * extract<7:0>(v10810))
  t1077 = (0x14 * extract<7:0>(v10810))
  t1078 = (0x15 * extract<7:0>(v10810))
  t1079 = (0x16 * extract<7:0>(v10810))
  t1080 = (0x17 * extract<7:0>(v10810))
  t1081 = (0x18 * extract<7:0>(v10810))
  t1082 = (0x19 * extract<7:0>(v10810))
  t1083 = (0x1a * extract<7:0>(v10810))
  t1084 = (0x1b * extract<7:0>(v10810))
  t1085 = (0x1c * extract<7:0>(v10810))
  t1086 = (0x1d * extract<7:0>(v10810))
  t1087 = (0x1e * extract<7:0>(v10810))
  t1088 = (0x1f * extract<7:0>(v10810))
  t1089 = (0x20 * extract<7:0>(v10810))
  t1090 = (0x21 * extract<7:0>(v10810))
  t1091 = (0x22 * extract<7:0>(v10810))
  t1092 = (0x23 * extract<7:0>(v10810))
  t1093 = (0x24 * extract<7:0>(v10810))
  t1094 = (0x25 * extract<7:0>(v10810))
  t1095 = (0x26 * extract<7:0>(v10810))
  t1096 = (0x27 * extract<7:0>(v10810))
  t1097 = (0x28 * extract<7:0>(v10810))
  t1098 = (0x29 * extract<7:0>(v10810))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18156c077: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180734ed8: mov rbp, rsp
    rbp = v2770;

    // 0x180734ee2: mov rsi, r12
    rsi = v2673;

    // 0x180734eec: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180734ef7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180734f08: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180734f5a: mov r12, r10
    r12 = v2915;

    // 0x180734f89: mov rdx, rcx
    rdx = v2973;

    // 0x180734f93: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x180734f9b: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x180734fa6: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x180734fb1: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x180734fbc: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x180734fc7: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x180734fd5: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x180734fe0: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x180734fee: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2247;

    // 0x180734ffc: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x18073500a: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x180735015: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2411;

    // 0x180735023: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x180735052: mov rsi, qword ptr [rax + rcx]
    rsi = t1;

    // 0x18073507d: mov rcx, rsi
    rcx = v3202;

    // 0x180735080: shr rcx, 0x21
    rcx = t2;

    // 0x180735084: mov rax, rsi
    rax = v3202;

    // 0x180735087: neg rax
    rax = t3;

    // 0x180735094: and rax, rdi
    rax = t4;

    // 0x18073509c: sub rdx, rsi
    rdx = t5;

    // 0x18073509f: and rdx, rdi
    rdx = t6;

    // 0x1807350a6: sbb ecx, -1
    rcx = t7;

    // 0x1807350ac: sbb ecx, 0
    rcx = t8;

    // 0x1807350af: neg ecx
    rcx = t9;

    // 0x1807350b1: shr ecx, 0x1e
    rcx = t10;

    // 0x1807350b4: and ecx, 1
    rcx = t11;

    // 0x1807350b7: mov r15, rsi
    r15 = v3202;

    // 0x1807350ba: shr r15, 0x3f
    r15 = t12;

    // 0x1807350be: mov r9d, r15d
    r9 = t13;

    // 0x1807350c1: and r9b, cl
    r9 = t14;

    // 0x1807350c4: xor r9b, cl
    r9 = t15;

    // 0x1807350d1: mov rax, rsi
    rax = v3202;

    // 0x1807350d4: xor rax, r8
    rax = t16;

    // 0x1807350d7: imul rax, r8
    rax = t17;

    // 0x1807350db: mov rcx, rax
    rcx = v3382;

    // 0x1807350de: shr rcx, 0x3c
    rcx = t18;

    // 0x1807350e2: mov rbx, rax
    rbx = v3382;

    // 0x1807350e5: shr rbx, 0x20
    rbx = t19;

    // 0x1807350e9: shr rbx, cl
    rbx = t20;

    // 0x1807350ec: xor rbx, rax
    rbx = t21;

    // 0x1807350f9: mov rdx, rsi
    rdx = v3202;

    // 0x1807350fc: xor rdx, rdi
    rdx = t22;

    // 0x1807350ff: imul rdx, rdi
    rdx = t23;

    // 0x180735103: mov rcx, rdx
    rcx = v3429;

    // 0x180735106: shr rcx, 0x3c
    rcx = t24;

    // 0x18073510a: mov rax, rdx
    rax = v3429;

    // 0x18073510d: shr rax, 0x20
    rax = t25;

    // 0x180735111: shr rax, cl
    rax = t26;

    // 0x180735114: imul rbx, r8
    rbx = t27;

    // 0x180735118: xor rax, rdx
    rax = t28;

    // 0x18073511b: imul rax, rdi
    rax = t29;

    // 0x18073511f: xor rax, rbx
    rax = t30;

    // 0x18073512c: mov rdi, rsi
    rdi = v3202;

    // 0x180735136: xor rdi, rdx
    rdi = t31;

    // 0x180735139: imul rdi, rdx
    rdi = t32;

    // 0x18073513d: mov rcx, rdi
    rcx = v3502;

    // 0x180735140: shr rcx, 0x3c
    rcx = t33;

    // 0x180735144: mov r8, rdi
    r8 = v3502;

    // 0x180735147: shr r8, 0x20
    r8 = t34;

    // 0x18073514b: shr r8, cl
    r8 = t35;

    // 0x180735158: xor rcx, rax
    rcx = t36;

    // 0x18073515b: xor r8, rdi
    r8 = t37;

    // 0x18073515e: imul r8, rdx
    r8 = t38;

    // 0x180735162: xor r8, rbx
    r8 = t39;

    // 0x18073516f: xor rax, r8
    rax = t40;

    // 0x180735172: or rax, rcx
    rax = t41;

    // 0x18073517f: xor rsi, rdx
    rsi = t42;

    // 0x180735182: imul rsi, rdx
    rsi = t43;

    // 0x180735186: mov rcx, rsi
    rcx = v3583;

    // 0x180735189: shr rcx, 0x3c
    rcx = t44;

    // 0x18073518d: mov r8, rsi
    r8 = v3583;

    // 0x180735190: shr r8, 0x20
    r8 = t45;

    // 0x180735194: shr r8, cl
    r8 = t46;

    // 0x180735197: xor r8, rsi
    r8 = t47;

    // 0x18073519a: imul r8, rdx
    r8 = t48;

    // 0x18073519e: xor r8, rbx
    r8 = t49;

    // 0x1807351ab: xor rcx, r8
    rcx = t50;

    // 0x1807351ae: xor r9b, 1
    r9 = t51;

    // 0x1807351b2: or rcx, rax
    rcx = t52;

    // 0x1807351b5: setne al
    rax = t53;

    // 0x1807351c2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x1807351d3: and al, r9b
    rax = t54;

    // 0x1807351d6: and r15b, al
    r15 = t55;

    // 0x1807351d9: xor r15b, al
    r15 = t56;

    // 0x1807351dc: movzx eax, r15b
    rax = t57;

    // 0x1807351e7: imul r14, rax
    r14 = t58;

    // 0x1807351ee: sub r11, r14
    r11 = t59;

    // 0x1807351f1: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2902;

    // 0x1807351fc: add r14, rcx
    r14 = t60;

    // 0x180735216: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2833;

    // 0x180735220: mov r11, rcx
    r11 = v3788;

    // 0x180735223: mov r8, qword ptr [rbp - 0x70]
    r8 = v3072;

    // 0x180735227: mov rax, r8
    rax = v3792;

    // 0x18073524e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3046;

    // 0x180735277: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3059;

    // 0x1807352a3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3124;

    // 0x1807352f1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3111;

    // 0x18073531d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x180735346: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3150;

    // 0x18073536f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3098;

    // 0x180735391: mov rsi, r8
    rsi = v3792;

    // 0x1807353b4: mov rcx, rax
    rcx = v4175;

    // 0x1807353cf: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3007;

    // 0x18073540e: mov r14, qword ptr [rbp - 0x98]
    r14 = v3020;

    // 0x180735415: add rcx, r14
    rcx = t61;

    // 0x180735418: sub rcx, rdi
    rcx = t62;

    // 0x180735422: sub rcx, r12
    rcx = v4316;

    // 0x180735425: add rax, r12
    rax = v4324;

    // 0x18073542c: add rax, rcx
    rax = v4344;

    // 0x18073543c: mov rcx, rsi
    rcx = v4165;

    // 0x18073544c: mov r15, rsi
    r15 = v4165;

    // 0x18073546e: mov rdi, r14
    rdi = v4306;

    // 0x180735471: and rdi, r9
    rdi = t63;

    // 0x180735474: lea rdx, [r14 + 8]
    rdx = t64;

    // 0x180735478: and rdx, r9
    rdx = t65;

    // 0x18073547b: mov r9, r14
    r9 = v4306;

    // 0x18073547e: shr r9, 0x22
    r9 = t66;

    // 0x180735485: adc r9d, 0
    r9 = t67;

    // 0x180735489: add rdx, rsi
    rdx = t68;

    // 0x18073548c: shl r9, 0x22
    r9 = t69;

    // 0x180735490: sub rdx, r15
    rdx = t70;

    // 0x180735493: add rdx, r9
    rdx = t71;

    // 0x180735496: sub rdx, rcx
    rdx = v4489;

    // 0x18073549c: add r8, rcx
    r8 = v4505;

    // 0x1807354a3: add r8, rdx
    r8 = v4513;

    // 0x1807354b3: mov rcx, r10
    rcx = v4394;

    // 0x1807354cd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2861;

    // 0x1807354d4: or rsi, r11
    rsi = v4573;

    // 0x1807354de: imul rsi, rcx
    rsi = v4565;

    // 0x180735538: mov rdx, qword ptr [rcx + rax]
    rdx = t72;

    // 0x180735562: sub r10, rcx
    r10 = v4719;

    // 0x180735565: mov rax, qword ptr [rbp - 0xb0]
    rax = v2973;

    // 0x18073556f: add rax, rcx
    rax = v4741;

    // 0x180735580: lea rax, [rdx + 1]
    rax = t73;

    // 0x18073558e: and rax, rcx
    rax = t74;

    // 0x18073559c: mov rcx, rdx
    rcx = v4690;

    // 0x18073559f: shr rcx, 0x21
    rcx = t75;

    // 0x1807355a7: adc ecx, 0
    rcx = t76;

    // 0x1807355aa: shl rcx, 0x21
    rcx = t77;

    // 0x1807355ae: or rcx, rax
    rcx = t78;

    // 0x1807355be: mov r15, rbx
    r15 = v3778;

    // 0x1807355c1: sub rdx, rcx
    rdx = t79;

    // 0x1807355c4: mov rbx, rcx
    rbx = v4838;

    // 0x1807355d8: mov r9, r14
    r9 = v4306;

    // 0x1807355db: mov rdi, r14
    rdi = v4306;

    // 0x1807355de: xor rdi, rsi
    rdi = t80;

    // 0x1807355e1: imul rdi, rsi
    rdi = t81;

    // 0x1807355e5: mov rcx, rdi
    rcx = v4890;

    // 0x1807355e8: shr rcx, 0x3c
    rcx = t82;

    // 0x1807355ec: mov rax, rdi
    rax = v4890;

    // 0x1807355ef: shr rax, 0x20
    rax = t83;

    // 0x1807355f3: shr rax, cl
    rax = t84;

    // 0x180735600: add r14, rdx
    r14 = t85;

    // 0x180735603: xor rax, rdi
    rax = t86;

    // 0x180735606: imul rax, rsi
    rax = t87;

    // 0x180735614: mov rsi, r9
    rsi = v4879;

    // 0x180735617: mov r12, r9
    r12 = v4879;

    // 0x18073561a: xor rsi, rdx
    rsi = t88;

    // 0x18073561d: imul rsi, rdx
    rsi = t89;

    // 0x180735621: mov rcx, rsi
    rcx = v4953;

    // 0x180735624: shr rcx, 0x3c
    rcx = t90;

    // 0x180735628: mov r11, rsi
    r11 = v4953;

    // 0x18073562b: shr r11, 0x20
    r11 = t91;

    // 0x18073562f: shr r11, cl
    r11 = t92;

    // 0x18073563c: mov r10, r9
    r10 = v4879;

    // 0x18073563f: xor r10, rdi
    r10 = t93;

    // 0x180735642: imul r10, rdi
    r10 = t94;

    // 0x180735646: mov rcx, r10
    rcx = v4993;

    // 0x180735649: shr rcx, 0x3c
    rcx = t95;

    // 0x18073564d: mov r9, r10
    r9 = v4993;

    // 0x180735650: shr r9, 0x20
    r9 = t96;

    // 0x180735654: shr r9, cl
    r9 = t97;

    // 0x180735657: xor r11, rsi
    r11 = t98;

    // 0x18073565a: imul r11, rdx
    r11 = t99;

    // 0x18073565e: xor r9, r10
    r9 = t100;

    // 0x180735661: imul r9, rdi
    r9 = t101;

    // 0x180735665: mov rcx, r13
    rcx = v3742;

    // 0x18073566c: add r14, rbx
    r14 = v4864;

    // 0x18073568a: mov rsi, rcx
    rsi = v5076;

    // 0x1807356ac: xor r11, rax
    r11 = t102;

    // 0x1807356c0: add rcx, r13
    rcx = v5136;

    // 0x1807356c3: add rcx, r11
    rcx = t103;

    // 0x1807356c6: mov r15, rcx
    r15 = v5146;

    // 0x1807356c9: xor r9, rax
    r9 = t104;

    // 0x1807356d9: sete r14b
    r14 = t105;

    // 0x1807356eb: mov rdi, r12
    rdi = v4944;

    // 0x1807356ee: mov rsi, r12
    rsi = v4944;

    // 0x1807356f1: xor rsi, rdx
    rsi = t106;

    // 0x1807356f4: imul rsi, rdx
    rsi = t107;

    // 0x1807356f8: mov rcx, rsi
    rcx = v5192;

    // 0x1807356fb: shr rcx, 0x3c
    rcx = t108;

    // 0x1807356ff: mov r9, rsi
    r9 = v5192;

    // 0x180735702: shr r9, 0x20
    r9 = t109;

    // 0x180735706: shr r9, cl
    r9 = t110;

    // 0x180735709: xor r9, rsi
    r9 = t111;

    // 0x18073570c: imul r9, rdx
    r9 = t112;

    // 0x180735710: xor r9, rax
    r9 = t113;

    // 0x180735720: sete r12b
    r12 = t114;

    // 0x180735732: mov rsi, rdi
    rsi = v5181;

    // 0x180735735: xor rsi, rdx
    rsi = t115;

    // 0x180735738: imul rsi, rdx
    rsi = t116;

    // 0x18073573c: mov rcx, rsi
    rcx = v5266;

    // 0x18073573f: shr rcx, 0x3c
    rcx = t117;

    // 0x180735743: mov r9, rsi
    r9 = v5266;

    // 0x180735746: shr r9, 0x20
    r9 = t118;

    // 0x18073574a: shr r9, cl
    r9 = t119;

    // 0x18073574d: xor r9, rsi
    r9 = t120;

    // 0x180735750: imul r9, rdx
    r9 = t121;

    // 0x180735754: xor r9, rax
    r9 = t122;

    // 0x180735764: sete bl
    rbx = t123;

    // 0x180735774: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2994;

    // 0x180735778: mov rsi, rdi
    rsi = v5331;

    // 0x18073577b: xor rsi, rdx
    rsi = t124;

    // 0x18073577e: imul rsi, rdx
    rsi = t125;

    // 0x180735782: mov rcx, rsi
    rcx = v5342;

    // 0x180735785: shr rcx, 0x3c
    rcx = t126;

    // 0x180735789: mov rax, rsi
    rax = v5342;

    // 0x18073578c: shr rax, 0x20
    rax = t127;

    // 0x180735790: shr rax, cl
    rax = t128;

    // 0x18073579d: mov r10, rdi
    r10 = v5331;

    // 0x1807357a0: xor r10, r9
    r10 = t129;

    // 0x1807357a3: imul r10, r9
    r10 = t130;

    // 0x1807357a7: mov rcx, r10
    rcx = v5382;

    // 0x1807357aa: shr rcx, 0x3c
    rcx = t131;

    // 0x1807357ae: mov r11, r10
    r11 = v5382;

    // 0x1807357b1: shr r11, 0x20
    r11 = t132;

    // 0x1807357b5: shr r11, cl
    r11 = t133;

    // 0x1807357b8: xor rax, rsi
    rax = t134;

    // 0x1807357bb: imul rax, rdx
    rax = t135;

    // 0x1807357bf: xor r11, r10
    r11 = t136;

    // 0x1807357c2: imul r11, r9
    r11 = t137;

    // 0x1807357c6: xor r11, rax
    r11 = t138;

    // 0x1807357d3: xor rdx, r11
    rdx = t139;

    // 0x1807357e0: mov r9, rdi
    r9 = v5331;

    // 0x1807357e3: xor r9, rsi
    r9 = t140;

    // 0x1807357e6: imul r9, rsi
    r9 = t141;

    // 0x1807357ea: mov rcx, r9
    rcx = v5460;

    // 0x1807357ed: shr rcx, 0x3c
    rcx = t142;

    // 0x1807357f1: mov r10, r9
    r10 = v5460;

    // 0x1807357f4: shr r10, 0x20
    r10 = t143;

    // 0x1807357f8: shr r10, cl
    r10 = t144;

    // 0x1807357fb: xor r10, r9
    r10 = t145;

    // 0x1807357fe: imul r10, rsi
    r10 = t146;

    // 0x180735802: xor r10, rax
    r10 = t147;

    // 0x18073580f: xor rsi, r10
    rsi = t148;

    // 0x18073581c: mov r10, rdi
    r10 = v5331;

    // 0x18073581f: xor r10, r9
    r10 = t149;

    // 0x180735822: imul r10, r9
    r10 = t150;

    // 0x180735826: mov rcx, r10
    rcx = v5527;

    // 0x180735829: shr rcx, 0x3c
    rcx = t151;

    // 0x18073582d: mov r11, r10
    r11 = v5527;

    // 0x180735830: shr r11, 0x20
    r11 = t152;

    // 0x180735834: shr r11, cl
    r11 = t153;

    // 0x180735837: or rsi, rdx
    rsi = t154;

    // 0x18073583a: xor r11, r10
    r11 = t155;

    // 0x18073583d: imul r11, r9
    r11 = t156;

    // 0x180735841: xor r11, rax
    r11 = t157;

    // 0x18073584e: xor rcx, r11
    rcx = t158;

    // 0x180735851: mov edx, r12d
    rdx = t159;

    // 0x180735854: and dl, r14b
    rdx = t160;

    // 0x180735857: and dl, bl
    rdx = t161;

    // 0x180735859: movzx edx, dl
    rdx = t162;

    // 0x18073585c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2902;

    // 0x18073586d: mov rbx, r15
    rbx = v5154;

    // 0x18073587b: or rcx, rsi
    rcx = t163;

    // 0x18073587e: sete r10b
    r10 = t164;

    // 0x18073588c: mov rsi, rdi
    rsi = v5331;

    // 0x18073588f: mov r11, rdi
    r11 = v5331;

    // 0x180735892: xor rsi, rdx
    rsi = t165;

    // 0x180735895: imul rsi, rdx
    rsi = t166;

    // 0x180735899: mov rcx, rsi
    rcx = v5677;

    // 0x18073589c: shr rcx, 0x3c
    rcx = t167;

    // 0x1807358a0: mov r9, rsi
    r9 = v5677;

    // 0x1807358a3: shr r9, 0x20
    r9 = t168;

    // 0x1807358a7: shr r9, cl
    r9 = t169;

    // 0x1807358b8: xor r9, rsi
    r9 = t170;

    // 0x1807358bb: imul r9, rdx
    r9 = t171;

    // 0x1807358bf: xor r9, rax
    r9 = t172;

    // 0x1807358cc: add r15, r9
    r15 = t173;

    // 0x1807358d9: sub r13, rbx
    r13 = v5114;

    // 0x1807358dc: add r15, r13
    r15 = v5730;

    // 0x1807358e7: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x1807358eb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3790;

    // 0x1807358f4: mov r10, r13
    r10 = v5756;

    // 0x1807358f7: sub r10, r15
    r10 = v5798;

    // 0x180735904: add r12, r10
    r12 = v5808;

    // 0x180735912: mov rdx, rdi
    rdx = v5708;

    // 0x180735919: mov r13, rdi
    r13 = v5708;

    // 0x18073591f: mov rax, r13
    rax = v5850;

    // 0x18073592f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4690;

    // 0x180735936: mov rcx, r8
    rcx = v5869;

    // 0x180735939: sub rcx, rdi
    rcx = v5871;

    // 0x18073593c: shr r8, 0x22
    r8 = t174;

    // 0x180735944: and rcx, rsi
    rcx = t175;

    // 0x18073594a: adc r8d, 0
    r8 = t176;

    // 0x180735952: adc r8d, -1
    r8 = t177;

    // 0x180735956: sub r8d, edx
    r8 = t177;

    // 0x180735959: shl r8, 0x22
    r8 = t178;

    // 0x18073595d: or r8, rcx
    r8 = t179;

    // 0x18073596a: mov r14, r8
    r14 = v5951;

    // 0x18073596d: xor r14, rdx
    r14 = t180;

    // 0x180735970: imul r14, rdx
    r14 = t181;

    // 0x180735974: mov rcx, r14
    rcx = v5969;

    // 0x180735977: shr rcx, 0x3c
    rcx = t182;

    // 0x18073597b: mov rax, r14
    rax = v5969;

    // 0x18073597e: shr rax, 0x20
    rax = t183;

    // 0x180735982: shr rax, cl
    rax = t184;

    // 0x180735985: xor rax, r14
    rax = t185;

    // 0x180735992: mov rdi, r8
    rdi = v5951;

    // 0x180735995: xor rdi, r14
    rdi = t186;

    // 0x180735998: imul rdi, r14
    rdi = t187;

    // 0x18073599c: mov rcx, rdi
    rcx = v6016;

    // 0x18073599f: shr rcx, 0x3c
    rcx = t188;

    // 0x1807359a3: mov r9, rdi
    r9 = v6016;

    // 0x1807359a6: shr r9, 0x20
    r9 = t189;

    // 0x1807359aa: shr r9, cl
    r9 = t190;

    // 0x1807359ad: imul rax, rdx
    rax = t191;

    // 0x1807359b1: xor r9, rdi
    r9 = t192;

    // 0x1807359b4: imul r9, r14
    r9 = t193;

    // 0x1807359b8: xor r9, rax
    r9 = t194;

    // 0x1807359ca: sete sil
    rsi = t195;

    // 0x1807359df: mov rdi, r8
    rdi = v5951;

    // 0x1807359e2: xor rdi, rdx
    rdi = t196;

    // 0x1807359e5: imul rdi, rdx
    rdi = t197;

    // 0x1807359e9: mov rcx, rdi
    rcx = v6108;

    // 0x1807359ec: shr rcx, 0x3c
    rcx = t198;

    // 0x1807359f0: mov r9, rdi
    r9 = v6108;

    // 0x1807359f3: shr r9, 0x20
    r9 = t199;

    // 0x1807359f7: shr r9, cl
    r9 = t200;

    // 0x1807359fa: xor r9, rdi
    r9 = t201;

    // 0x1807359fd: imul r9, rdx
    r9 = t202;

    // 0x180735a01: xor r9, rax
    r9 = t203;

    // 0x180735a11: sete dl
    rdx = t204;

    // 0x180735a21: mov rdi, r8
    rdi = v5951;

    // 0x180735a24: xor rdi, r14
    rdi = t205;

    // 0x180735a27: imul rdi, r14
    rdi = t206;

    // 0x180735a2b: mov rcx, rdi
    rcx = v6182;

    // 0x180735a2e: shr rcx, 0x3c
    rcx = t207;

    // 0x180735a32: mov r9, rdi
    r9 = v6182;

    // 0x180735a35: shr r9, 0x20
    r9 = t208;

    // 0x180735a39: shr r9, cl
    r9 = t209;

    // 0x180735a3c: xor r9, rdi
    r9 = t210;

    // 0x180735a3f: imul r9, r14
    r9 = t211;

    // 0x180735a43: mov r14d, esi
    r14 = t212;

    // 0x180735a46: and r14b, dl
    r14 = t213;

    // 0x180735a49: and r14b, bl
    r14 = t214;

    // 0x180735a4c: xor r9, rax
    r9 = t215;

    // 0x180735a5e: sete dl
    rdx = t216;

    // 0x180735a6e: mov rdi, r8
    rdi = v5951;

    // 0x180735a71: xor rdi, rdx
    rdi = t217;

    // 0x180735a74: imul rdi, rdx
    rdi = t218;

    // 0x180735a78: mov rcx, rdi
    rcx = v6283;

    // 0x180735a7b: shr rcx, 0x3c
    rcx = t219;

    // 0x180735a7f: mov rsi, rdi
    rsi = v6283;

    // 0x180735a82: shr rsi, 0x20
    rsi = t220;

    // 0x180735a86: shr rsi, cl
    rsi = t221;

    // 0x180735a89: xor rsi, rdi
    rsi = t222;

    // 0x180735a8c: imul rsi, rdx
    rsi = t223;

    // 0x180735a90: xor rsi, rax
    rsi = t224;

    // 0x180735a93: mov rbx, rsi
    rbx = v6323;

    // 0x180735a9d: sub r10, r12
    r10 = v5800;

    // 0x180735aaa: mov rdi, r11
    rdi = v5668;

    // 0x180735aad: mov r9, r11
    r9 = v5668;

    // 0x180735ab0: xor r9, rax
    r9 = t225;

    // 0x180735ab3: imul r9, rax
    r9 = t226;

    // 0x180735ab7: mov rcx, r9
    rcx = v6364;

    // 0x180735aba: shr rcx, 0x3c
    rcx = t227;

    // 0x180735abe: mov rdx, r9
    rdx = v6364;

    // 0x180735ac1: shr rdx, 0x20
    rdx = t228;

    // 0x180735ac5: shr rdx, cl
    rdx = t229;

    // 0x180735ad2: add r11, r10
    r11 = v6393;

    // 0x180735ad5: xor rdx, r9
    rdx = t230;

    // 0x180735ad8: imul rdx, rax
    rdx = t231;

    // 0x180735ae6: mov r9, rdi
    r9 = v6353;

    // 0x180735ae9: xor r9, rax
    r9 = t232;

    // 0x180735aec: imul r9, rax
    r9 = t233;

    // 0x180735af0: mov rcx, r9
    rcx = v6425;

    // 0x180735af3: shr rcx, 0x3c
    rcx = t234;

    // 0x180735af7: mov rsi, r9
    rsi = v6425;

    // 0x180735afa: shr rsi, 0x20
    rsi = t235;

    // 0x180735afe: shr rsi, cl
    rsi = t236;

    // 0x180735b01: xor rsi, r9
    rsi = t237;

    // 0x180735b04: imul rsi, rax
    rsi = t238;

    // 0x180735b08: xor rsi, rdx
    rsi = t239;

    // 0x180735b15: mov rax, rdi
    rax = v6353;

    // 0x180735b18: xor rax, r10
    rax = t240;

    // 0x180735b1b: imul rax, r10
    rax = t241;

    // 0x180735b1f: mov rcx, rax
    rcx = v6483;

    // 0x180735b22: shr rcx, 0x3c
    rcx = t242;

    // 0x180735b26: mov r9, rax
    r9 = v6483;

    // 0x180735b29: shr r9, 0x20
    r9 = t243;

    // 0x180735b2d: shr r9, cl
    r9 = t244;

    // 0x180735b3a: xor rcx, rsi
    rcx = t245;

    // 0x180735b3d: xor r9, rax
    r9 = t246;

    // 0x180735b40: imul r9, r10
    r9 = t247;

    // 0x180735b44: xor r9, rdx
    r9 = t248;

    // 0x180735b51: xor rsi, r9
    rsi = t249;

    // 0x180735b54: or rsi, rcx
    rsi = t250;

    // 0x180735b61: mov r9, rdi
    r9 = v6353;

    // 0x180735b64: xor r9, rax
    r9 = t251;

    // 0x180735b67: imul r9, rax
    r9 = t252;

    // 0x180735b6b: mov rcx, r9
    rcx = v6566;

    // 0x180735b6e: shr rcx, 0x3c
    rcx = t253;

    // 0x180735b72: mov r10, r9
    r10 = v6566;

    // 0x180735b75: shr r10, 0x20
    r10 = t254;

    // 0x180735b79: shr r10, cl
    r10 = t255;

    // 0x180735b7c: xor r10, r9
    r10 = t256;

    // 0x180735b7f: imul r10, rax
    r10 = t257;

    // 0x180735b83: xor r10, rdx
    r10 = t258;

    // 0x180735b90: xor rax, r10
    rax = t259;

    // 0x180735b9a: add r11, rbx
    r11 = t260;

    // 0x180735ba1: mov r10, rcx
    r10 = v6624;

    // 0x180735ba6: or rax, rsi
    rax = t261;

    // 0x180735ba9: sete cl
    rcx = t262;

    // 0x180735bac: mov ebx, ecx
    rbx = t263;

    // 0x180735bbe: xor rdi, rax
    rdi = t264;

    // 0x180735bc1: imul rdi, rax
    rdi = t265;

    // 0x180735bc5: mov rcx, rdi
    rcx = v6680;

    // 0x180735bc8: shr rcx, 0x3c
    rcx = t266;

    // 0x180735bcc: mov r9, rdi
    r9 = v6680;

    // 0x180735bcf: shr r9, 0x20
    r9 = t267;

    // 0x180735bd3: shr r9, cl
    r9 = t268;

    // 0x180735bd6: xor r9, rdi
    r9 = t269;

    // 0x180735bd9: imul r9, rax
    r9 = t270;

    // 0x180735bdd: xor r9, rdx
    r9 = t271;

    // 0x180735be0: add r9, qword ptr [rbp - 0x60]
    r9 = v6720;

    // 0x180735be4: sub r9, r15
    r9 = v6727;

    // 0x180735be7: sub r9, r12
    r9 = v6735;

    // 0x180735bea: sub r9, r11
    r9 = v6743;

    // 0x180735bf7: add rax, r9
    rax = t272;

    // 0x180735bfa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5093;

    // 0x180735bfe: add rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x180735c05: add rcx, qword ptr [rbp - 0x10]
    rcx = v6771;

    // 0x180735c09: add rcx, r15
    rcx = v6779;

    // 0x180735c0c: add rcx, r12
    rcx = v6787;

    // 0x180735c0f: add rcx, r11
    rcx = v6795;

    // 0x180735c12: mov rdx, rcx
    rdx = v6803;

    // 0x180735c22: mov edx, ebx
    rdx = t263;

    // 0x180735c2e: mov rbx, rdx
    rbx = v6825;

    // 0x180735c31: add rcx, rax
    rcx = v6815;

    // 0x180735c42: mov r11, qword ptr [rbp - 0x70]
    r11 = v3072;

    // 0x180735c4a: mov r9, qword ptr [rbp - 0x20]
    r9 = v2818;

    // 0x180735c4e: sub rcx, r9
    rcx = t273;

    // 0x180735c5b: add rax, rcx
    rax = t274;

    // 0x180735c68: mov rdi, r8
    rdi = v5951;

    // 0x180735c6b: xor rdi, rsi
    rdi = t275;

    // 0x180735c6e: imul rdi, rsi
    rdi = t276;

    // 0x180735c72: mov rcx, rdi
    rcx = v6896;

    // 0x180735c75: shr rcx, 0x3c
    rcx = t277;

    // 0x180735c79: mov rdx, rdi
    rdx = v6896;

    // 0x180735c7c: shr rdx, 0x20
    rdx = t278;

    // 0x180735c80: shr rdx, cl
    rdx = t279;

    // 0x180735c83: mov r14, qword ptr [rbp - 0x30]
    r14 = v5818;

    // 0x180735c8b: add rax, r9
    rax = v6865;

    // 0x180735c8e: xor rdx, rdi
    rdx = t280;

    // 0x180735c91: imul rdx, rsi
    rdx = t281;

    // 0x180735c9f: xor r8, rsi
    r8 = t282;

    // 0x180735ca2: imul r8, rsi
    r8 = t283;

    // 0x180735ca6: mov rcx, r8
    rcx = v6959;

    // 0x180735ca9: shr rcx, 0x3c
    rcx = t284;

    // 0x180735cad: mov rdi, r8
    rdi = v6959;

    // 0x180735cb0: shr rdi, 0x20
    rdi = t285;

    // 0x180735cb4: shr rdi, cl
    rdi = t286;

    // 0x180735cb7: xor rdi, r8
    rdi = t287;

    // 0x180735cba: imul rdi, rsi
    rdi = t288;

    // 0x180735cbe: xor rdi, rdx
    rdi = t289;

    // 0x180735ccf: xor rcx, rdi
    rcx = t290;

    // 0x180735cdc: add rdx, rcx
    rdx = t291;

    // 0x180735cdf: mov rcx, rdx
    rcx = v7028;

    // 0x180735cec: and rcx, r8
    rcx = t292;

    // 0x180735cef: lea rsi, [rdx + r11]
    rsi = t293;

    // 0x180735cf3: and rsi, r8
    rsi = t294;

    // 0x180735cf6: mov r8, r11
    r8 = v6859;

    // 0x180735d01: shr rdx, 0x22
    rdx = t295;

    // 0x180735d08: adc edx, r8d
    rdx = t296;

    // 0x180735d0b: shl rdx, 0x22
    rdx = t297;

    // 0x180735d0f: or rdx, rsi
    rdx = t298;

    // 0x180735d1c: imul rcx, rdx
    rcx = t299;

    // 0x180735d2a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x180735d31: mov rsi, r11
    rsi = v6859;

    // 0x180735d34: sub rsi, rax
    rsi = t300;

    // 0x180735d37: add rsi, rdx
    rsi = t301;

    // 0x180735d3a: sub rcx, rax
    rcx = t302;

    // 0x180735d3d: mov r11, r10
    r11 = v6643;

    // 0x180735d44: add rax, rcx
    rax = v6931;

    // 0x180735d47: sub rsi, rcx
    rsi = v7141;

    // 0x180735d54: add rcx, rsi
    rcx = t303;

    // 0x180735d5b: add rcx, rax
    rcx = v7163;

    // 0x180735d65: mov rax, qword ptr [rbp - 0xe8]
    rax = v4618;

    // 0x180735d6c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3046;

    // 0x180735d70: sub rax, rcx
    rax = t304;

    // 0x180735d73: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5076;

    // 0x180735d7b: add rax, rcx
    rax = v7214;

    // 0x180735d7e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2994;

    // 0x180735d82: sub rdx, rax
    rdx = t305;

    // 0x180735d85: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5738;

    // 0x180735d8c: mov rcx, r9
    rcx = v7248;

    // 0x180735d8f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5613;

    // 0x180735d96: or rcx, r8
    rcx = v7252;

    // 0x180735da4: add rax, rcx
    rax = v7230;

    // 0x180735da7: sub rdx, rcx
    rdx = v7240;

    // 0x180735daa: mov r12, qword ptr [rbp - 0x80]
    r12 = v5708;

    // 0x180735dae: mov r15, r12
    r15 = v7292;

    // 0x180735db1: sub r15, rax
    r15 = t306;

    // 0x180735db4: mov rcx, r15
    rcx = v7296;

    // 0x180735dbb: mov r10, r14
    r10 = v6925;

    // 0x180735dbe: add rax, rcx
    rax = v7276;

    // 0x180735dc1: sub rdx, rcx
    rdx = v7284;

    // 0x180735dc4: sub r15, rcx
    r15 = v7296;

    // 0x180735dcb: mov r14, r11
    r14 = v7157;

    // 0x180735dd2: add rax, rdx
    rax = v7312;

    // 0x180735dd5: sub r15, rdx
    r15 = v7328;

    // 0x180735de8: mov r11, qword ptr [rbp - 0x98]
    r11 = v3020;

    // 0x180735def: mov rdx, r11
    rdx = v7401;

    // 0x180735df2: shr rdx, cl
    rdx = t307;

    // 0x180735df5: add r15, rax
    r15 = v7353;

    // 0x180735dff: mov r15, r12
    r15 = v7292;

    // 0x180735e02: sub rdx, r12
    rdx = v7405;

    // 0x180735e09: add r15, rdx
    r15 = v7441;

    // 0x180735e16: mov rdi, r11
    rdi = v7401;

    // 0x180735e19: xor rdi, rsi
    rdi = t308;

    // 0x180735e1c: imul rdi, rsi
    rdi = t309;

    // 0x180735e20: mov rcx, rdi
    rcx = v7464;

    // 0x180735e23: shr rcx, 0x3c
    rcx = t310;

    // 0x180735e27: mov rax, rdi
    rax = v7464;

    // 0x180735e2a: shr rax, 0x20
    rax = t311;

    // 0x180735e2e: shr rax, cl
    rax = t312;

    // 0x180735e31: sub r13, rdx
    r13 = v5850;

    // 0x180735e34: xor rax, rdi
    rax = t313;

    // 0x180735e37: imul rax, rsi
    rax = t314;

    // 0x180735e45: mov rsi, r11
    rsi = v7401;

    // 0x180735e48: xor rsi, rdx
    rsi = t315;

    // 0x180735e4b: imul rsi, rdx
    rsi = t316;

    // 0x180735e4f: mov rcx, rsi
    rcx = v7523;

    // 0x180735e52: shr rcx, 0x3c
    rcx = t317;

    // 0x180735e56: mov rdi, rsi
    rdi = v7523;

    // 0x180735e59: shr rdi, 0x20
    rdi = t318;

    // 0x180735e5d: shr rdi, cl
    rdi = t319;

    // 0x180735e60: xor rdi, rsi
    rdi = t320;

    // 0x180735e63: imul rdi, rdx
    rdi = t321;

    // 0x180735e67: xor rdi, rax
    rdi = t322;

    // 0x180735e78: xor rax, rdi
    rax = t323;

    // 0x180735e85: imul rcx, rax
    rcx = t324;

    // 0x180735e93: add rax, rcx
    rax = t325;

    // 0x180735e96: add rax, r13
    rax = v7598;

    // 0x180735e9d: add r15, rax
    r15 = v7614;

    // 0x180735ea0: add r13, r11
    r13 = v7401;

    // 0x180735ea3: sub r13, rax
    r13 = v7626;

    // 0x180735ea6: mov rdi, r14
    rdi = v7340;

    // 0x180735ea9: or rdi, rbx
    rdi = v6836;

    // 0x180735eac: mov rax, rdi
    rax = v7644;

    // 0x180735eaf: or rax, r10
    rax = v7310;

    // 0x180735eb6: or rax, r9
    rax = v7248;

    // 0x180735ebd: mov r8, rax
    r8 = v7678;

    // 0x180735eca: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3202;

    // 0x180735ed1: mov rsi, rbx
    rsi = v7686;

    // 0x180735ed4: xor rsi, rax
    rsi = t326;

    // 0x180735ed7: imul rsi, rax
    rsi = t327;

    // 0x180735edb: mov rcx, rsi
    rcx = v7697;

    // 0x180735ede: shr rcx, 0x3c
    rcx = t328;

    // 0x180735ee2: mov rdx, rsi
    rdx = v7697;

    // 0x180735ee5: shr rdx, 0x20
    rdx = t329;

    // 0x180735ee9: shr rdx, cl
    rdx = t330;

    // 0x180735eec: add r8, r15
    r8 = v7618;

    // 0x180735ef6: xor rdx, rsi
    rdx = t331;

    // 0x180735ef9: imul rdx, rax
    rdx = t332;

    // 0x180735f07: mov r8, rbx
    r8 = v7686;

    // 0x180735f0a: xor r8, rsi
    r8 = t333;

    // 0x180735f0d: imul r8, rsi
    r8 = t334;

    // 0x180735f11: mov rcx, r8
    rcx = v7767;

    // 0x180735f14: shr rcx, 0x3c
    rcx = t335;

    // 0x180735f18: mov rax, r8
    rax = v7767;

    // 0x180735f1b: shr rax, 0x20
    rax = t336;

    // 0x180735f1f: shr rax, cl
    rax = t337;

    // 0x180735f22: xor rax, r8
    rax = t338;

    // 0x180735f25: imul rax, rsi
    rax = t339;

    // 0x180735f29: xor rdx, rax
    rdx = t340;

    // 0x180735f36: xor rsi, rdx
    rsi = t341;

    // 0x180735f43: mov r8, rbx
    r8 = v7686;

    // 0x180735f46: xor r8, rdx
    r8 = t342;

    // 0x180735f49: imul r8, rdx
    r8 = t343;

    // 0x180735f4d: mov rcx, r8
    rcx = v7834;

    // 0x180735f50: shr rcx, 0x3c
    rcx = t344;

    // 0x180735f54: mov r9, r8
    r9 = v7834;

    // 0x180735f57: shr r9, 0x20
    r9 = t345;

    // 0x180735f5b: shr r9, cl
    r9 = t346;

    // 0x180735f5e: xor r9, r8
    r9 = t347;

    // 0x180735f61: imul r9, rdx
    r9 = t348;

    // 0x180735f65: xor r9, rax
    r9 = t349;

    // 0x180735f72: xor rcx, r9
    rcx = t350;

    // 0x180735f75: mov r12, qword ptr [rbp - 0x168]
    r12 = v3756;

    // 0x180735f7c: mov r14, qword ptr [rbp - 0x88]
    r14 = v3667;

    // 0x180735f83: sub r14, r12
    r14 = v7892;

    // 0x180735f88: or rcx, rsi
    rcx = t351;

    // 0x180735f8b: sete dl
    rdx = t352;

    // 0x180735f98: mov r9, rbx
    r9 = v7686;

    // 0x180735f9b: xor r9, rsi
    r9 = t353;

    // 0x180735f9e: imul r9, rsi
    r9 = t354;

    // 0x180735fa2: mov rcx, r9
    rcx = v7929;

    // 0x180735fa5: shr rcx, 0x3c
    rcx = t355;

    // 0x180735fa9: mov r8, r9
    r8 = v7929;

    // 0x180735fac: shr r8, 0x20
    r8 = t356;

    // 0x180735fb0: shr r8, cl
    r8 = t357;

    // 0x180735fb3: xor r8, r9
    r8 = t358;

    // 0x180735fb6: imul r8, rsi
    r8 = t359;

    // 0x180735fba: xor r8, rax
    r8 = t360;

    // 0x180735fcc: sete al
    rax = t361;

    // 0x180735fcf: and eax, edx
    rax = t362;

    // 0x180735fd1: or rax, qword ptr [rbp - 0x90]
    rax = t363;

    // 0x180735fd8: imul rax, r14
    rax = t364;

    // 0x180735fdc: mov r8, r11
    r8 = v7401;

    // 0x180735fdf: mov rdx, r11
    rdx = v7401;

    // 0x180735fe2: shr rdx, 0x19
    rdx = t365;

    // 0x180735feb: mov ecx, edx
    rcx = t366;

    // 0x180735fed: or ecx, esi
    rcx = t367;

    // 0x180735fef: add esi, edx
    rsi = t368;

    // 0x180735ff1: sub esi, ecx
    rsi = t369;

    // 0x180735ff3: mov ebx, esi
    rbx = t369;

    // 0x180735ff5: shl rsi, 0x19
    rsi = t370;

    // 0x180735ff9: mov r13d, r8d
    r13 = t371;

    // 0x180735ffc: and r13d, 0x1ffffff
    r13 = t372;

    // 0x180736003: or r13, rsi
    r13 = t373;

    // 0x18073600c: mov r9d, r8d
    r9 = t374;

    // 0x18073600f: and r9d, r11d
    r9 = t375;

    // 0x180736012: mov esi, edx
    rsi = t376;

    // 0x180736014: and esi, r11d
    rsi = t377;

    // 0x180736017: and ebx, r11d
    rbx = t378;

    // 0x18073601a: lea r14d, [r8 - 1]
    r14 = t379;

    // 0x18073601e: and r14d, r11d
    r14 = t380;

    // 0x18073602d: seta r15b
    r15 = t381;

    // 0x180736031: lea r9d, [rdx + r15]
    r9 = t382;

    // 0x180736035: add r9d, 0x3ffff
    r9 = t383;

    // 0x18073603c: and r9d, r8d
    r9 = t384;

    // 0x180736045: seta r14b
    r14 = t385;

    // 0x180736049: add ecx, r15d
    rcx = t386;

    // 0x180736054: sete dl
    rdx = t387;

    // 0x180736057: and edx, r15d
    rdx = t388;

    // 0x18073605a: or edx, r14d
    rdx = t389;

    // 0x180736070: sbb dx, 0
    rdx = t390;

    // 0x180736074: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4618;

    // 0x18073607b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4593;

    // 0x180736087: add rax, r12
    rax = v8010;

    // 0x18073608a: neg edx
    rdx = t391;

    // 0x18073608c: shl rdx, 0x32
    rdx = t392;

    // 0x18073609a: and r13, rcx
    r13 = t393;

    // 0x18073609d: sub r13, rax
    r13 = t394;

    // 0x1807360a0: add r13, rdx
    r13 = t395;

    // 0x1807360a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5076;

    // 0x1807360ab: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3033;

    // 0x1807360af: sub rcx, rax
    rcx = t396;

    // 0x1807360b2: sub rcx, r13
    rcx = v8325;

    // 0x1807360b5: add r13, rax
    r13 = v8268;

    // 0x1807360b8: mov r10, qword ptr [rbp - 0x118]
    r10 = v7254;

    // 0x1807360bf: mov rax, r10
    rax = v8349;

    // 0x1807360c2: mov r9, qword ptr [rbp - 0x30]
    r9 = v5818;

    // 0x1807360c6: or rax, r9
    rax = v8353;

    // 0x1807360d0: mov r15, qword ptr [rbp - 0x10]
    r15 = v6836;

    // 0x1807360d4: or rax, r15
    rax = v8373;

    // 0x1807360d7: mov r12, qword ptr [rbp - 0x28]
    r12 = v7157;

    // 0x1807360db: or rax, r12
    rax = v8382;

    // 0x1807360e9: add r13, rcx
    r13 = v8341;

    // 0x1807360ec: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2833;

    // 0x1807360fc: or r8, qword ptr [rbp - 0xf8]
    r8 = v2861;

    // 0x180736103: mov rax, r10
    rax = v8349;

    // 0x180736106: or r8, r10
    r8 = v8429;

    // 0x180736109: or rax, rdx
    rax = v8317;

    // 0x18073610c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3046;

    // 0x180736130: add rcx, rdx
    rcx = v8452;

    // 0x180736133: sub r10, rdx
    r10 = t397;

    // 0x180736140: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4690;

    // 0x180736147: imul rax, rdx
    rax = t398;

    // 0x18073614b: add rax, r10
    rax = t399;

    // 0x18073614e: add r10, rdx
    r10 = t400;

    // 0x180736155: add rcx, rax
    rcx = v8470;

    // 0x180736158: sub r10, rax
    r10 = v8502;

    // 0x18073615f: add r10, rcx
    r10 = v8514;

    // 0x180736162: mov rbx, qword ptr [rbp - 0x178]
    rbx = v4375;

    // 0x180736169: mov rcx, rbx
    rcx = v8542;

    // 0x18073617d: add rax, qword ptr [rbp - 0xc0]
    rax = t401;

    // 0x180736184: add rax, rcx
    rax = t402;

    // 0x180736187: imul r8, rax
    r8 = v8564;

    // 0x1807361af: mov r11, qword ptr [rbp - 0x50]
    r11 = v6999;

    // 0x1807361b3: xor rdx, r11
    rdx = t403;

    // 0x1807361c0: imul rdi, rdx
    rdi = t404;

    // 0x1807361c4: sub rcx, r8
    rcx = t405;

    // 0x1807361c7: add rax, rcx
    rax = t406;

    // 0x1807361ca: mov rdx, rax
    rdx = v8620;

    // 0x1807361cd: mov rsi, r9
    rsi = v8353;

    // 0x1807361d4: sub rcx, rdx
    rcx = v8612;

    // 0x1807361e1: add r9, rcx
    r9 = t407;

    // 0x1807361e4: add r9, rdi
    r9 = t408;

    // 0x1807361e7: add r8, r14
    r8 = t409;

    // 0x1807361ea: sub rax, rdx
    rax = v8620;

    // 0x1807361ed: add r8, rdx
    r8 = v8662;

    // 0x1807361f4: sub rax, r9
    rax = v8670;

    // 0x1807361f7: add r8, r9
    r8 = v8678;

    // 0x1807361fe: add r8, rax
    r8 = v8698;

    // 0x18073620b: mov r14, qword ptr [rbp - 0x70]
    r14 = v3072;

    // 0x18073622a: xor rcx, r11
    rcx = t410;

    // 0x180736237: add rdx, rcx
    rdx = t411;

    // 0x18073623e: mov r9, rbx
    r9 = v8542;

    // 0x180736241: sub r9, rax
    r9 = v8759;

    // 0x180736244: mov rcx, rdx
    rcx = v8747;

    // 0x180736251: and rcx, rsi
    rcx = t412;

    // 0x180736254: lea rdi, [rdx + r14]
    rdi = t413;

    // 0x180736258: and rdi, rsi
    rdi = t414;

    // 0x18073625b: shr rdx, 0x22
    rdx = t415;

    // 0x180736262: adc edx, dword ptr [rbp - 0x20]
    rdx = t416;

    // 0x180736265: shl rdx, 0x22
    rdx = t417;

    // 0x180736269: or rdx, rdi
    rdx = t418;

    // 0x180736276: imul rbx, rdx
    rbx = t419;

    // 0x18073627a: add rbx, r9
    rbx = t420;

    // 0x180736281: add rbx, rax
    rbx = v8755;

    // 0x180736284: lea rax, [rbx + r14]
    rax = v8720;

    // 0x18073628f: add rbx, rax
    rbx = v8853;

    // 0x180736292: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3111;

    // 0x180736299: mov edi, r14d
    rdi = t421;

    // 0x1807362a1: and edi, edx
    rdi = t422;

    // 0x1807362a8: mov ecx, r14d
    rcx = t423;

    // 0x1807362ab: and ecx, eax
    rcx = t424;

    // 0x1807362ad: add ecx, ecx
    rcx = t425;

    // 0x1807362af: add eax, r14d
    rax = t426;

    // 0x1807362b2: and eax, edx
    rax = t427;

    // 0x1807362b4: neg ecx
    rcx = t428;

    // 0x1807362b6: lea r15d, [r14 + rcx]
    r15 = t429;

    // 0x1807362ba: add r15d, 0x62618d
    r15 = t430;

    // 0x1807362c1: and r15d, edx
    r15 = t431;

    // 0x1807362c4: mov r12, r14
    r12 = v8875;

    // 0x1807362c7: shr r12, 0x19
    r12 = t432;

    // 0x1807362cb: mov ecx, r12d
    rcx = t433;

    // 0x1807362ce: and ecx, edx
    rcx = t434;

    // 0x1807362d3: mov rcx, r14
    rcx = v8875;

    // 0x1807362d6: shr rcx, 0x18
    rcx = t435;

    // 0x1807362da: and ecx, 0xf3a086
    rcx = t436;

    // 0x1807362e5: seta sil
    rsi = t437;

    // 0x1807362eb: adc r12d, 0x179d043
    r12 = t438;

    // 0x1807362f2: mov eax, r12d
    rax = t438;

    // 0x1807362f5: sub eax, ecx
    rax = t439;

    // 0x1807362f7: sub eax, esi
    rax = t440;

    // 0x1807362f9: mov edi, eax
    rdi = t440;

    // 0x1807362fb: shl rax, 0x19
    rax = t441;

    // 0x1807362ff: or r15, rax
    r15 = t442;

    // 0x180736302: and edi, edx
    rdi = t443;

    // 0x180736304: and r12d, edx
    r12 = t444;

    // 0x180736307: mov rax, r14
    rax = v8875;

    // 0x18073630a: mov r11, r14
    r11 = v8875;

    // 0x18073630d: shr r11, 0x32
    r11 = t445;

    // 0x180736311: shr rax, 0x31
    rax = t446;

    // 0x180736315: and eax, 0x39df
    rax = t447;

    // 0x18073631f: seta dl
    rdx = t448;

    // 0x180736322: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4749;

    // 0x180736329: mov r14, qword ptr [rbp - 0x188]
    r14 = v4790;

    // 0x180736330: mov r9, qword ptr [rbp - 0x170]
    r9 = v5050;

    // 0x18073633b: or ecx, esi
    rcx = t449;

    // 0x18073633d: neg ecx
    rcx = t450;

    // 0x180736347: sete dil
    rdi = t451;

    // 0x18073634b: and edi, esi
    rdi = t452;

    // 0x18073634d: or edi, edx
    rdi = t453;

    // 0x18073634f: add edi, eax
    rdi = t454;

    // 0x180736355: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x18073635c: mov rax, qword ptr [rbp - 0x60]
    rax = v6838;

    // 0x180736364: mov rax, qword ptr [rbp - 0x130]
    rax = v7193;

    // 0x180736370: mov rax, qword ptr [rbp - 0x128]
    rax = v7412;

    // 0x18073637c: mov rax, qword ptr [rbp - 0x120]
    rax = v7726;

    // 0x1807363a8: adc r11w, 0
    r11 = t455;

    // 0x1807363ad: sub r11d, edi
    r11 = t456;

    // 0x1807363ba: and r15, rax
    r15 = t457;

    // 0x1807363bd: add r11d, 0x1cef
    r11 = t458;

    // 0x1807363c4: shl r11, 0x32
    r11 = t459;

    // 0x1807363c8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3059;

    // 0x1807363cf: sub r15, rax
    r15 = t460;

    // 0x1807363d2: add r15, r11
    r15 = t461;

    // 0x1807363d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v5076;

    // 0x1807363dd: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3085;

    // 0x1807363e4: sub rcx, rax
    rcx = t462;

    // 0x1807363e7: add rax, r15
    rax = v9354;

    // 0x1807363ea: sub rcx, r15
    rcx = v9380;

    // 0x1807363f5: add rcx, rax
    rcx = v9388;

    // 0x180736400: mov rax, qword ptr [rbp - 0x98]
    rax = v3020;

    // 0x180736407: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3098;

    // 0x18073640e: sub rax, rcx
    rax = t463;

    // 0x180736411: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7653;

    // 0x180736419: add rax, rcx
    rax = v9429;

    // 0x180736424: mov rax, qword ptr [rbp - 0x78]
    rax = v3033;

    // 0x180736428: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3111;

    // 0x18073642f: sub rax, rcx
    rax = t464;

    // 0x180736436: add rax, rcx
    rax = v9466;

    // 0x180736447: xor rax, qword ptr [rbp - 0x50]
    rax = t465;

    // 0x180736455: add rcx, rax
    rcx = t466;

    // 0x180736458: mov rax, rcx
    rax = v9510;

    // 0x180736465: and rax, rsi
    rax = t467;

    // 0x180736468: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3072;

    // 0x18073646c: add rdx, rcx
    rdx = t468;

    // 0x18073646f: and rdx, rsi
    rdx = t469;

    // 0x180736472: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v3137;

    // 0x180736479: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4838;

    // 0x180736480: sub r13, rsi
    r13 = t470;

    // 0x180736483: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8355;

    // 0x18073648a: or rdi, r8
    rdi = v9372;

    // 0x180736491: add rsi, rdi
    rsi = v9548;

    // 0x180736494: shr rcx, 0x22
    rcx = t471;

    // 0x18073649b: adc ecx, dword ptr [rbp - 0x20]
    rcx = t472;

    // 0x18073649e: shl rcx, 0x22
    rcx = t473;

    // 0x1807364a2: or rcx, rdx
    rcx = t474;

    // 0x1807364af: imul rax, rcx
    rax = t475;

    // 0x1807364b3: sub r13, rdi
    r13 = v9550;

    // 0x1807364b6: mov rcx, rsi
    rcx = v9571;

    // 0x1807364b9: sub rax, rsi
    rax = t476;

    // 0x1807364c1: add rcx, rax
    rcx = v9631;

    // 0x1807364c4: sub r13, rax
    r13 = v9623;

    // 0x1807364cc: add r13, rcx
    r13 = v9645;

    // 0x1807364cf: mov r10, qword ptr [rbp - 0x40]
    r10 = v2833;

    // 0x1807364d6: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2902;

    // 0x1807364e0: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3176;

    // 0x1807364e7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4648;

    // 0x1807364eb: sub rdi, rbx
    rdi = v9688;

    // 0x1807364ee: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3163;

    // 0x1807364f5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4669;

    // 0x1807364fc: sbb r8, r11
    r8 = v9700;

    // 0x180736507: mov rcx, rdi
    rcx = v9714;

    // 0x18073650a: mov r14, rdi
    r14 = v9714;

    // 0x18073650d: add rcx, rbx
    rcx = v9686;

    // 0x180736510: mov rsi, r8
    rsi = v9710;

    // 0x180736513: mov r15, r8
    r15 = v9710;

    // 0x180736523: xor rax, qword ptr [rbp - 0x58]
    rax = t477;

    // 0x180736531: imul rdi, rax
    rdi = t478;

    // 0x18073653f: mul rdx
    rax = t479;
    rdx = t480;

    // 0x18073654c: add r8, rdx
    r8 = t481;

    // 0x18073654f: add r8, rdi
    r8 = t482;

    // 0x180736552: sub rax, rbx
    rax = v9759;

    // 0x180736555: sbb r8, r11
    r8 = t483;

    // 0x180736558: sub rax, r14
    rax = v9782;

    // 0x18073655b: sbb r8, r15
    r8 = t484;

    // 0x180736568: add rdx, rax
    rdx = t485;

    // 0x180736575: adc rax, r8
    rax = t486;

    // 0x180736578: mov bl, byte ptr [rbp - 3]
    rbx = t487;

    // 0x18073657b: and bl, byte ptr [rbp - 2]
    rbx = t488;

    // 0x18073657e: and bl, byte ptr [rbp - 4]
    rbx = t489;

    // 0x180736581: movzx edi, bl
    rdi = t490;

    // 0x18073658f: add rcx, rdx
    rcx = v9865;

    // 0x180736595: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9480;

    // 0x1807365a1: add rdx, r14
    rdx = v9720;

    // 0x1807365b7: sbb rdi, rax
    rdi = v9933;

    // 0x1807365ba: mov r8d, dword ptr [rbp - 0xc4]
    r8 = t491;

    // 0x1807365c1: or r8d, r10d
    r8 = t492;

    // 0x1807365c4: mov ebx, dword ptr [rbp - 0x44]
    rbx = t493;

    // 0x1807365c7: and bl, byte ptr [rbp - 1]
    rbx = t494;

    // 0x1807365ca: mov rax, qword ptr [rbp - 0xa0]
    rax = v3790;

    // 0x1807365d4: and bl, al
    rbx = t495;

    // 0x1807365d9: mov rax, qword ptr [rbp - 0x150]
    rax = v6084;

    // 0x1807365e2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5738;

    // 0x1807365f6: or rdx, rdi
    rdx = v10007;

    // 0x1807365f9: add rax, rcx
    rax = v9869;

    // 0x180736619: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5118;

    // 0x180736620: sub rax, rcx
    rax = t496;

    // 0x180736623: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5818;

    // 0x18073662b: add rax, rcx
    rax = v10063;

    // 0x18073662e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6323;

    // 0x180736635: sub rdx, rax
    rdx = t497;

    // 0x180736642: add rcx, rdx
    rcx = t498;

    // 0x180736645: add rax, qword ptr [rbp - 0x108]
    rax = t499;

    // 0x180736656: add rdx, rax
    rdx = t500;

    // 0x180736659: mov r10, qword ptr [rbp - 0x28]
    r10 = v7157;

    // 0x180736661: add rdx, rcx
    rdx = v10117;

    // 0x18073667e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5076;

    // 0x180736690: lea rcx, [r8 + rax]
    rcx = v10168;

    // 0x18073669c: sub r8, rcx
    r8 = v10164;

    // 0x1807366a9: add rdx, r8
    rdx = v10184;

    // 0x1807366b0: sub r8, rdx
    r8 = v10176;

    // 0x1807366b3: add rax, r8
    rax = v10168;

    // 0x1807366ba: sub r8, rax
    r8 = v10198;

    // 0x1807366c7: add rsi, r8
    rsi = v10226;

    // 0x1807366dc: sub r8, rsi
    r8 = v10218;

    // 0x1807366df: add r8, r9
    r8 = v10240;

    // 0x1807366e7: add rdi, qword ptr [rbp - 0x110]
    rdi = v3007;

    // 0x1807366ee: add rdi, rcx
    rdi = v10266;

    // 0x1807366f1: add rdi, rdx
    rdi = v10274;

    // 0x1807366f4: add rdi, rax
    rdi = v10282;

    // 0x1807366f7: add rdi, rsi
    rdi = v10290;

    // 0x1807366fa: add rdi, r8
    rdi = v10298;

    // 0x180736715: pop rbp
    rbp = v2057;

    // 0x1803eea9d: mov rsp, r12
    rsp = v9214;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9229;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9242;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9255;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8406;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8534;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8710;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9408;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9445;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9885;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9665;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v10364;

    // 0x180019c53: mov rbp, rdx
    rbp = v10374;

    // 0x180019c56: mov rsi, rcx
    rsi = v10372;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v9135;

    // 0x180019c6b: mov rdi, r9
    rdi = v10386;

    // 0x180019c6e: imul rdi, rdx
    rdi = t501;

    // 0x180019c72: mov r8, rdi
    r8 = v10552;

    // 0x180019c75: shr r8, 0x20
    r8 = t502;

    // 0x180019c79: mov rcx, rdi
    rcx = v10552;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t503;

    // 0x180019c80: shr r8, cl
    r8 = t504;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10591;

    // 0x180019c97: sub rcx, r12
    rcx = v10593;

    // 0x180019ca3: xor rdi, r8
    rdi = t505;

    // 0x180019ca6: imul rdi, rdx
    rdi = t506;

    // 0x180019caa: xor rdi, r9
    rdi = t507;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10589;

    // 0x180019cb8: sub rcx, r13
    rcx = v10643;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v10546;

    // 0x180019cc4: sub rax, r13
    rax = v10591;

    // 0x180019cd1: imul rcx, rdi
    rcx = t508;

    // 0x180019cdf: xor r15, rcx
    r15 = t509;

    // 0x180019ce7: mov rbp, rax
    rbp = v10666;

    // 0x180019cea: mov ecx, r15d
    rcx = t510;

    // 0x180019cfa: imul rcx, rdi
    rcx = t511;

    // 0x180019d08: xor rdx, rcx
    rdx = t512;

    // 0x180019d0b: mov rcx, rdx
    rcx = v10720;

    // 0x180019d0e: xor rcx, rbp
    rcx = v10727;

    // 0x180019d11: add rbp, rax
    rbp = v10666;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t513;

    // 0x180019d23: cmova rbp, rdx
    rbp = t514;

    // 0x180019d31: imul rax, rdi
    rax = t515;

    // 0x180019d44: xor rcx, r9
    rcx = t516;

    // 0x180019d47: xor rcx, rax
    rcx = t517;

    // 0x180019d54: imul rax, rdi
    rax = t518;

    // 0x180019d5f: sub r8, rax
    r8 = t519;

    // 0x180019d62: mov rdx, rbp
    rdx = v10773;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t527;
    *(uint8_t*)0x7fff001fee7e = t528;
    *(uint8_t*)0x7fff001fee7d = t529;
    *(uint8_t*)0x7fff001fee7c = t530;
    *(uint8_t*)0x7fff001fee7b = t531;
    *(uint8_t*)0x7fff001fee7a = t532;
    *(uint8_t*)0x7fff001fee79 = t533;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t541;
    *(uint8_t*)0x7fff001feebe = t542;
    *(uint8_t*)0x7fff001feebd = t543;
    *(uint8_t*)0x7fff001feebc = t544;
    *(uint8_t*)0x7fff001feebb = t545;
    *(uint8_t*)0x7fff001feeba = t546;
    *(uint8_t*)0x7fff001feeb9 = t547;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t548;
    *(uint8_t*)0x7fff001feec6 = t549;
    *(uint8_t*)0x7fff001feec5 = t550;
    *(uint8_t*)0x7fff001feec4 = t551;
    *(uint8_t*)0x7fff001feec3 = t552;
    *(uint8_t*)0x7fff001feec2 = t553;
    *(uint8_t*)0x7fff001feec1 = t554;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t555;
    *(uint8_t*)0x7fff001feee6 = t556;
    *(uint8_t*)0x7fff001feee5 = t557;
    *(uint8_t*)0x7fff001feee4 = t558;
    *(uint8_t*)0x7fff001feee3 = t559;
    *(uint8_t*)0x7fff001feee2 = t560;
    *(uint8_t*)0x7fff001feee1 = t561;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t562;
    *(uint8_t*)0x7fff001feefe = t563;
    *(uint8_t*)0x7fff001feefd = t564;
    *(uint8_t*)0x7fff001feefc = t565;
    *(uint8_t*)0x7fff001feefb = t566;
    *(uint8_t*)0x7fff001feefa = t567;
    *(uint8_t*)0x7fff001feef9 = t568;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t569;
    *(uint8_t*)0x7fff001fef0e = t570;
    *(uint8_t*)0x7fff001fef0d = t571;
    *(uint8_t*)0x7fff001fef0c = t572;
    *(uint8_t*)0x7fff001fef0b = t573;
    *(uint8_t*)0x7fff001fef0a = t574;
    *(uint8_t*)0x7fff001fef09 = t575;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t576;
    *(uint8_t*)0x7fff001fef36 = t577;
    *(uint8_t*)0x7fff001fef35 = t578;
    *(uint8_t*)0x7fff001fef34 = t579;
    *(uint8_t*)0x7fff001fef33 = t580;
    *(uint8_t*)0x7fff001fef32 = t581;
    *(uint8_t*)0x7fff001fef31 = t582;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t583;
    *(uint8_t*)0x7fff001fef66 = t584;
    *(uint8_t*)0x7fff001fef65 = t585;
    *(uint8_t*)0x7fff001fef64 = t586;
    *(uint8_t*)0x7fff001fef63 = t587;
    *(uint8_t*)0x7fff001fef62 = t588;
    *(uint8_t*)0x7fff001fef61 = t589;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t590;
    *(uint8_t*)0x7fff001fef7e = t591;
    *(uint8_t*)0x7fff001fef7d = t592;
    *(uint8_t*)0x7fff001fef7c = t593;
    *(uint8_t*)0x7fff001fef7b = t594;
    *(uint8_t*)0x7fff001fef7a = t595;
    *(uint8_t*)0x7fff001fef79 = t596;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t597;
    *(uint8_t*)0x7fff001fefbe = t598;
    *(uint8_t*)0x7fff001fefbd = t599;
    *(uint8_t*)0x7fff001fefbc = t600;
    *(uint8_t*)0x7fff001fefbb = t601;
    *(uint8_t*)0x7fff001fefba = t602;
    *(uint8_t*)0x7fff001fefb9 = t603;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a5aaa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18156c088: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18156c099: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180734ed7: push rbp
    *(uint8_t*)0x7fff001fee37 = t597;
    *(uint8_t*)0x7fff001fee36 = t598;
    *(uint8_t*)0x7fff001fee35 = t599;
    *(uint8_t*)0x7fff001fee34 = t600;
    *(uint8_t*)0x7fff001fee33 = t601;
    *(uint8_t*)0x7fff001fee32 = t602;
    *(uint8_t*)0x7fff001fee31 = t603;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180734ee5: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180734ef0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0x42;
    *(uint8_t*)0x7fff001fed2d = 0x2a;
    *(uint8_t*)0x7fff001fed2c = 0x88;
    *(uint8_t*)0x7fff001fed2b = 0xbc;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0x87;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x180734efc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t604;
    *(uint8_t*)0x7fff001fee16 = t605;
    *(uint8_t*)0x7fff001fee15 = t606;
    *(uint8_t*)0x7fff001fee14 = t607;
    *(uint8_t*)0x7fff001fee13 = t608;
    *(uint8_t*)0x7fff001fee12 = t609;
    *(uint8_t*)0x7fff001fee11 = t610;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x180734f29: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc5fe028078c66aaf;

    // 0x180734f2f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2861;

    // 0x180734f42: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc5fe028078c66ab0;

    // 0x180734f45: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x42;
    *(uint8_t*)0x7fff001fedf6 = 0xaa;
    *(uint8_t*)0x7fff001fedf5 = 0x7c;
    *(uint8_t*)0x7fff001fedf4 = 0x76;
    *(uint8_t*)0x7fff001fedf3 = 0xab;
    *(uint8_t*)0x7fff001fedf2 = 0x5f;
    *(uint8_t*)0x7fff001fedf1 = 0xc5;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x180734f4c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2902;

    // 0x180734f6a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x180734f71: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x180734f8c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2973;

    // 0x180734f97: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t611;
    *(uint8_t*)0x7fff001fedde = t612;
    *(uint8_t*)0x7fff001feddd = t613;
    *(uint8_t*)0x7fff001feddc = t614;
    *(uint8_t*)0x7fff001feddb = t615;
    *(uint8_t*)0x7fff001fedda = t616;
    *(uint8_t*)0x7fff001fedd9 = t617;
    *(uint64_t*)0x7fff001fedd8 = v2994;

    // 0x180734f9f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3007;

    // 0x180734faa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t618;
    *(uint8_t*)0x7fff001fed9e = t619;
    *(uint8_t*)0x7fff001fed9d = t620;
    *(uint8_t*)0x7fff001fed9c = t621;
    *(uint8_t*)0x7fff001fed9b = t622;
    *(uint8_t*)0x7fff001fed9a = t623;
    *(uint8_t*)0x7fff001fed99 = t624;
    *(uint64_t*)0x7fff001fed98 = v3020;

    // 0x180734fb8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t625;
    *(uint8_t*)0x7fff001fedbe = t626;
    *(uint8_t*)0x7fff001fedbd = t627;
    *(uint8_t*)0x7fff001fedbc = t628;
    *(uint8_t*)0x7fff001fedbb = t629;
    *(uint8_t*)0x7fff001fedba = t630;
    *(uint8_t*)0x7fff001fedb9 = t631;
    *(uint64_t*)0x7fff001fedb8 = v3033;

    // 0x180734fc3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t632;
    *(uint8_t*)0x7fff001fedfe = t633;
    *(uint8_t*)0x7fff001fedfd = t634;
    *(uint8_t*)0x7fff001fedfc = t635;
    *(uint8_t*)0x7fff001fedfb = t636;
    *(uint8_t*)0x7fff001fedfa = t637;
    *(uint8_t*)0x7fff001fedf9 = t638;
    *(uint64_t*)0x7fff001fedf8 = v3046;

    // 0x180734fce: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t639;
    *(uint8_t*)0x7fff001fed76 = t640;
    *(uint8_t*)0x7fff001fed75 = t641;
    *(uint8_t*)0x7fff001fed74 = t642;
    *(uint8_t*)0x7fff001fed73 = t643;
    *(uint8_t*)0x7fff001fed72 = t644;
    *(uint8_t*)0x7fff001fed71 = t645;
    *(uint64_t*)0x7fff001fed70 = v3059;

    // 0x180734fdc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3072;

    // 0x180734fe7: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t646;
    *(uint8_t*)0x7fff001fec9e = t647;
    *(uint8_t*)0x7fff001fec9d = t648;
    *(uint8_t*)0x7fff001fec9c = t649;
    *(uint8_t*)0x7fff001fec9b = t650;
    *(uint8_t*)0x7fff001fec9a = t651;
    *(uint8_t*)0x7fff001fec99 = t652;
    *(uint64_t*)0x7fff001fec98 = v3085;

    // 0x180734ff5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t653;
    *(uint8_t*)0x7fff001fed36 = t654;
    *(uint8_t*)0x7fff001fed35 = t655;
    *(uint8_t*)0x7fff001fed34 = t656;
    *(uint8_t*)0x7fff001fed33 = t657;
    *(uint8_t*)0x7fff001fed32 = t658;
    *(uint8_t*)0x7fff001fed31 = t659;
    *(uint64_t*)0x7fff001fed30 = v3098;

    // 0x180735003: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t660;
    *(uint8_t*)0x7fff001fed7e = t661;
    *(uint8_t*)0x7fff001fed7d = t662;
    *(uint8_t*)0x7fff001fed7c = t663;
    *(uint8_t*)0x7fff001fed7b = t664;
    *(uint8_t*)0x7fff001fed7a = t665;
    *(uint8_t*)0x7fff001fed79 = t666;
    *(uint64_t*)0x7fff001fed78 = v3111;

    // 0x180735011: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t667;
    *(uint8_t*)0x7fff001fee0e = t668;
    *(uint8_t*)0x7fff001fee0d = t669;
    *(uint8_t*)0x7fff001fee0c = t670;
    *(uint8_t*)0x7fff001fee0b = t671;
    *(uint8_t*)0x7fff001fee0a = t672;
    *(uint8_t*)0x7fff001fee09 = t673;
    *(uint64_t*)0x7fff001fee08 = v3124;

    // 0x18073501c: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3137;

    // 0x18073502a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t674;
    *(uint8_t*)0x7fff001fee06 = t675;
    *(uint8_t*)0x7fff001fee05 = t676;
    *(uint8_t*)0x7fff001fee04 = t677;
    *(uint8_t*)0x7fff001fee03 = t678;
    *(uint8_t*)0x7fff001fee02 = t679;
    *(uint8_t*)0x7fff001fee01 = t680;
    *(uint64_t*)0x7fff001fee00 = v3150;

    // 0x180735035: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3163;

    // 0x180735043: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3176;

    // 0x18073504a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1807350a2: cmp rax, 1
    *(bytes<0>*)<sym> = t681;

    // 0x1807350a6: sbb ecx, -1
    *(bytes<0>*)<sym> = t682;

    // 0x1807350a9: cmp rdx, rax
    *(bytes<0>*)<sym> = t683;

    // 0x1807350ac: sbb ecx, 0
    *(bytes<0>*)<sym> = t684;

    // 0x1807350af: neg ecx
    *(bytes<0>*)<sym> = t685;

    // 0x1807350b1: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t686;

    // 0x1807350b4: and ecx, 1
    *(bytes<0>*)<sym> = t687;

    // 0x1807350be: mov r9d, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x18073512f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = v1103;
    *(uint8_t*)0x7fff001fecd6 = v1101;
    *(uint8_t*)0x7fff001fecd5 = v1099;
    *(uint8_t*)0x7fff001fecd4 = v1097;
    *(uint8_t*)0x7fff001fecd3 = v1095;
    *(uint8_t*)0x7fff001fecd2 = v1093;
    *(uint8_t*)0x7fff001fecd1 = v1091;
    *(uint64_t*)0x7fff001fecd0 = v3202;

    // 0x1807351cc: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3667;

    // 0x1807351dc: movzx eax, r15b
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x1807351e0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t691;
    *(uint8_t*)0x7fff001feda6 = t692;
    *(uint8_t*)0x7fff001feda5 = t693;
    *(uint8_t*)0x7fff001feda4 = t694;
    *(uint8_t*)0x7fff001feda3 = t695;
    *(uint8_t*)0x7fff001feda2 = t696;
    *(uint8_t*)0x7fff001feda1 = t697;
    *(uint64_t*)0x7fff001feda0 = v3709;

    // 0x180735203: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3756;

    // 0x18073521a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4af0910f190f6206;

    // 0x180735252: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t698;
    *(uint8_t*)0x7fff001fec66 = t699;
    *(uint8_t*)0x7fff001fec65 = t700;
    *(uint8_t*)0x7fff001fec64 = t701;
    *(uint8_t*)0x7fff001fec63 = t702;
    *(uint8_t*)0x7fff001fec62 = t703;
    *(uint8_t*)0x7fff001fec61 = t704;
    *(uint64_t*)0x7fff001fec60 = v3835;

    // 0x18073527e: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t705;
    *(uint8_t*)0x7fff001fec66 = t706;
    *(uint8_t*)0x7fff001fec65 = t707;
    *(uint8_t*)0x7fff001fec64 = t708;
    *(uint8_t*)0x7fff001fec63 = t709;
    *(uint8_t*)0x7fff001fec62 = t710;
    *(uint8_t*)0x7fff001fec61 = t711;
    *(uint64_t*)0x7fff001fec60 = v3879;

    // 0x1807352a7: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t712;
    *(uint8_t*)0x7fff001fec66 = t713;
    *(uint8_t*)0x7fff001fec65 = t714;
    *(uint8_t*)0x7fff001fec64 = t715;
    *(uint8_t*)0x7fff001fec63 = t716;
    *(uint8_t*)0x7fff001fec62 = t717;
    *(uint8_t*)0x7fff001fec61 = t718;
    *(uint64_t*)0x7fff001fec60 = v3923;

    // 0x1807352cc: mov qword ptr [rdx + r10], rdi
    *(uint64_t*)0x7fff001fec60 = v3657;

    // 0x1807352f8: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t719;
    *(uint8_t*)0x7fff001fec66 = t720;
    *(uint8_t*)0x7fff001fec65 = t721;
    *(uint8_t*)0x7fff001fec64 = t722;
    *(uint8_t*)0x7fff001fec63 = t723;
    *(uint8_t*)0x7fff001fec62 = t724;
    *(uint8_t*)0x7fff001fec61 = t725;
    *(uint64_t*)0x7fff001fec60 = v4009;

    // 0x180735321: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t726;
    *(uint8_t*)0x7fff001fec66 = t727;
    *(uint8_t*)0x7fff001fec65 = t728;
    *(uint8_t*)0x7fff001fec64 = t729;
    *(uint8_t*)0x7fff001fec63 = t730;
    *(uint8_t*)0x7fff001fec62 = t731;
    *(uint8_t*)0x7fff001fec61 = t732;
    *(uint64_t*)0x7fff001fec60 = v4053;

    // 0x18073534a: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t733;
    *(uint8_t*)0x7fff001fec66 = t734;
    *(uint8_t*)0x7fff001fec65 = t735;
    *(uint8_t*)0x7fff001fec64 = t736;
    *(uint8_t*)0x7fff001fec63 = t737;
    *(uint8_t*)0x7fff001fec62 = t738;
    *(uint8_t*)0x7fff001fec61 = t739;
    *(uint64_t*)0x7fff001fec60 = v4097;

    // 0x180735376: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001fec67 = t740;
    *(uint8_t*)0x7fff001fec66 = t741;
    *(uint8_t*)0x7fff001fec65 = t742;
    *(uint8_t*)0x7fff001fec64 = t743;
    *(uint8_t*)0x7fff001fec63 = t744;
    *(uint8_t*)0x7fff001fec62 = t745;
    *(uint8_t*)0x7fff001fec61 = t746;
    *(uint64_t*)0x7fff001fec60 = v4141;

    // 0x1807353be: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fec60 = v4194;

    // 0x1807353ed: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001fec60 = v4175;

    // 0x180735442: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x80;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0x10;
    *(uint64_t*)0x7fff001fecb8 = v4375;

    // 0x180735482: cmp rdx, rdi
    *(bytes<0>*)<sym> = t747;

    // 0x180735485: adc r9d, 0
    *(bytes<0>*)<sym> = t748;

    // 0x1807354b9: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xfb;
    *(uint8_t*)0x7fff001fecde = 0x17;
    *(uint8_t*)0x7fff001fecdd = 0x8;
    *(uint8_t*)0x7fff001fecdc = 0xc9;
    *(uint8_t*)0x7fff001fecdb = 0x43;
    *(uint8_t*)0x7fff001fecda = 0xa2;
    *(uint8_t*)0x7fff001fecd9 = 0x7b;
    *(uint64_t*)0x7fff001fecd8 = v4535;

    // 0x1807354d7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3790;

    // 0x1807354e2: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x34;
    *(uint8_t*)0x7fff001fecee = 0x88;
    *(uint8_t*)0x7fff001feced = 0xfe;
    *(uint8_t*)0x7fff001fecec = 0x6f;
    *(uint8_t*)0x7fff001feceb = 0xa4;
    *(uint8_t*)0x7fff001fecea = 0xc0;
    *(uint8_t*)0x7fff001fece9 = 0xb2;
    *(uint64_t*)0x7fff001fece8 = v4593;

    // 0x1807354f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xcb;
    *(uint8_t*)0x7fff001fed4e = 0x77;
    *(uint8_t*)0x7fff001fed4d = 0x81;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x5b;
    *(uint8_t*)0x7fff001fed4a = 0x5f;
    *(uint8_t*)0x7fff001fed49 = 0x3a;
    *(uint64_t*)0x7fff001fed48 = v4618;

    // 0x18073551a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xf2;
    *(uint8_t*)0x7fff001fedcc = 0xd1;
    *(uint8_t*)0x7fff001fedcb = 0xa6;
    *(uint8_t*)0x7fff001fedca = 0xbf;
    *(uint8_t*)0x7fff001fedc9 = 0x37;
    *(uint64_t*)0x7fff001fedc8 = v4648;

    // 0x180735527: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4669;

    // 0x180735572: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4749;

    // 0x180735579: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = v1087;
    *(uint8_t*)0x7fff001fed56 = v1085;
    *(uint8_t*)0x7fff001fed55 = v1083;
    *(uint8_t*)0x7fff001fed54 = v1081;
    *(uint8_t*)0x7fff001fed53 = v1079;
    *(uint8_t*)0x7fff001fed52 = v1077;
    *(uint8_t*)0x7fff001fed51 = v1075;
    *(uint64_t*)0x7fff001fed50 = v4690;

    // 0x180735595: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4790;

    // 0x1807355a3: cmp rax, 1
    *(bytes<0>*)<sym> = t749;

    // 0x1807355a7: adc ecx, 0
    *(bytes<0>*)<sym> = t750;

    // 0x1807355c7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t751;
    *(uint8_t*)0x7fff001fecb6 = t752;
    *(uint8_t*)0x7fff001fecb5 = t753;
    *(uint8_t*)0x7fff001fecb4 = t754;
    *(uint8_t*)0x7fff001fecb3 = t755;
    *(uint8_t*)0x7fff001fecb2 = t756;
    *(uint8_t*)0x7fff001fecb1 = t757;
    *(uint64_t*)0x7fff001fecb0 = v4838;

    // 0x18073566f: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t758;
    *(uint8_t*)0x7fff001fecc6 = t759;
    *(uint8_t*)0x7fff001fecc5 = t760;
    *(uint8_t*)0x7fff001fecc4 = t761;
    *(uint8_t*)0x7fff001fecc3 = t762;
    *(uint8_t*)0x7fff001fecc2 = t763;
    *(uint8_t*)0x7fff001fecc1 = t764;
    *(uint64_t*)0x7fff001fecc0 = v5050;

    // 0x18073567c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5076;

    // 0x180735691: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5093;

    // 0x1807356af: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t765;
    *(uint8_t*)0x7fff001feca6 = t766;
    *(uint8_t*)0x7fff001feca5 = t767;
    *(uint8_t*)0x7fff001feca4 = t768;
    *(uint8_t*)0x7fff001feca3 = t769;
    *(uint8_t*)0x7fff001feca2 = t770;
    *(uint8_t*)0x7fff001feca1 = t771;
    *(uint64_t*)0x7fff001feca0 = v5118;

    // 0x1807356d6: cmp r9, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x1807356dd: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t773;
    *(uint8_t*)0x7fff001fee2c = t773;

    // 0x18073571d: cmp r9, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x180735724: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t775;
    *(uint8_t*)0x7fff001fee2d = t775;

    // 0x180735761: cmp r9, rax
    *(bytes<0>*)<sym> = t776;

    // 0x180735767: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t777;
    *(uint8_t*)0x7fff001fee2e = t777;

    // 0x180735851: mov edx, r12d
    *(bytes<0>*)<sym> = t778;

    // 0x180735859: movzx edx, dl
    *(bytes<0>*)<sym> = t779;
    *(bytes<0>*)<sym> = t780;

    // 0x180735866: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5613;

    // 0x180735874: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x1807358d2: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5738;

    // 0x1807358df: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v5756;

    // 0x18073590a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5818;

    // 0x180735915: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5708;

    // 0x180735947: cmp rcx, rax
    *(bytes<0>*)<sym> = v5895;

    // 0x18073594a: adc r8d, 0
    *(bytes<0>*)<sym> = t781;

    // 0x18073594e: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180735952: adc r8d, -1
    *(bytes<0>*)<sym> = t782;

    // 0x1807359c7: cmp r9, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x1807359ce: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6084;

    // 0x180735a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = t784;

    // 0x180735a14: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t785;
    *(uint8_t*)0x7fff001fee2f = t785;

    // 0x180735a43: mov r14d, esi
    *(bytes<0>*)<sym> = t786;

    // 0x180735a5b: cmp r9, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x180735a61: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t788;
    *(uint32_t*)0x7fff001fedec = t789;

    // 0x180735a96: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t790;
    *(uint8_t*)0x7fff001fecfe = t791;
    *(uint8_t*)0x7fff001fecfd = t792;
    *(uint8_t*)0x7fff001fecfc = t793;
    *(uint8_t*)0x7fff001fecfb = t794;
    *(uint8_t*)0x7fff001fecfa = t795;
    *(uint8_t*)0x7fff001fecf9 = t796;
    *(uint64_t*)0x7fff001fecf8 = v6323;

    // 0x180735bac: mov ebx, ecx
    *(bytes<0>*)<sym> = t797;

    // 0x180735bae: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t798;
    *(uint32_t*)0x7fff001fed6c = t797;

    // 0x180735c34: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x23;
    *(uint8_t*)0x7fff001fedd6 = 0xc0;
    *(uint8_t*)0x7fff001fedd5 = 0x36;
    *(uint8_t*)0x7fff001fedd4 = 0x2a;
    *(uint8_t*)0x7fff001fedd3 = 0x18;
    *(uint8_t*)0x7fff001fedd2 = 0xfc;
    *(uint8_t*)0x7fff001fedd1 = 0xe4;
    *(uint64_t*)0x7fff001fedd0 = v6838;

    // 0x180735cc1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t799;
    *(uint8_t*)0x7fff001fede6 = t800;
    *(uint8_t*)0x7fff001fede5 = t801;
    *(uint8_t*)0x7fff001fede4 = t802;
    *(uint8_t*)0x7fff001fede3 = t803;
    *(uint8_t*)0x7fff001fede2 = t804;
    *(uint8_t*)0x7fff001fede1 = t805;
    *(uint64_t*)0x7fff001fede0 = v6999;

    // 0x180735cfd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v7058;

    // 0x180735d05: cmp rsi, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x180735d08: adc edx, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x180735d5e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t808;
    *(uint8_t*)0x7fff001fed06 = t809;
    *(uint8_t*)0x7fff001fed05 = t810;
    *(uint8_t*)0x7fff001fed04 = t811;
    *(uint8_t*)0x7fff001fed03 = t812;
    *(uint8_t*)0x7fff001fed02 = t813;
    *(uint8_t*)0x7fff001fed01 = t814;
    *(uint64_t*)0x7fff001fed00 = v7193;

    // 0x180735d99: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7254;

    // 0x180735dce: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7157;

    // 0x180735ddc: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6836;

    // 0x180735df8: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t815;
    *(uint8_t*)0x7fff001fed0e = t816;
    *(uint8_t*)0x7fff001fed0d = t817;
    *(uint8_t*)0x7fff001fed0c = t818;
    *(uint8_t*)0x7fff001fed0b = t819;
    *(uint8_t*)0x7fff001fed0a = t820;
    *(uint8_t*)0x7fff001fed09 = t821;
    *(uint64_t*)0x7fff001fed08 = v7412;

    // 0x180735e6a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t822;
    *(uint8_t*)0x7fff001fedde = t823;
    *(uint8_t*)0x7fff001feddd = t824;
    *(uint8_t*)0x7fff001feddc = t825;
    *(uint8_t*)0x7fff001feddb = t826;
    *(uint8_t*)0x7fff001fedda = t827;
    *(uint8_t*)0x7fff001fedd9 = t828;
    *(uint64_t*)0x7fff001fedd8 = v7563;

    // 0x180735eb2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7653;

    // 0x180735eef: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7726;

    // 0x180735fc9: cmp r8, rcx
    *(bytes<0>*)<sym> = t829;

    // 0x180735fcf: and eax, edx
    *(bytes<0>*)<sym> = t830;

    // 0x180735feb: mov ecx, edx
    *(bytes<0>*)<sym> = t831;

    // 0x180735fed: or ecx, esi
    *(bytes<0>*)<sym> = t832;

    // 0x180735fef: add esi, edx
    *(bytes<0>*)<sym> = t833;

    // 0x180735ff1: sub esi, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x180735ff9: mov r13d, r8d
    *(bytes<0>*)<sym> = t835;

    // 0x180735ffc: and r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t836;

    // 0x18073600c: mov r9d, r8d
    *(bytes<0>*)<sym> = t835;

    // 0x18073600f: and r9d, r11d
    *(bytes<0>*)<sym> = t837;

    // 0x180736012: mov esi, edx
    *(bytes<0>*)<sym> = t831;

    // 0x180736014: and esi, r11d
    *(bytes<0>*)<sym> = t838;

    // 0x180736017: and ebx, r11d
    *(bytes<0>*)<sym> = t839;

    // 0x18073601a: lea r14d, [r8 - 1]
    *(bytes<0>*)<sym> = t840;

    // 0x18073601e: and r14d, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x18073602a: cmp r9d, r14d
    *(bytes<0>*)<sym> = t842;

    // 0x180736031: lea r9d, [rdx + r15]
    *(bytes<0>*)<sym> = t843;

    // 0x180736035: add r9d, 0x3ffff
    *(bytes<0>*)<sym> = t844;

    // 0x18073603c: and r9d, r8d
    *(bytes<0>*)<sym> = t845;

    // 0x180736042: cmp ebx, r9d
    *(bytes<0>*)<sym> = t846;

    // 0x180736049: add ecx, r15d
    *(bytes<0>*)<sym> = t847;

    // 0x18073604e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t848;

    // 0x180736057: and edx, r15d
    *(bytes<0>*)<sym> = t849;

    // 0x18073605a: or edx, r14d
    *(bytes<0>*)<sym> = t850;

    // 0x18073605d: cmp r9d, esi
    *(bytes<0>*)<sym> = t851;

    // 0x180736082: movups xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint8_t*)0x7fff001fec67 = 0x33;
    *(uint8_t*)0x7fff001fec66 = 0x52;
    *(uint8_t*)0x7fff001fec65 = 0xf2;
    *(uint8_t*)0x7fff001fec64 = 0xd1;
    *(uint8_t*)0x7fff001fec63 = 0xa6;
    *(uint8_t*)0x7fff001fec62 = 0xbf;
    *(uint8_t*)0x7fff001fec61 = 0x37;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffff3352f2d1a6bf37d4;

    // 0x18073608a: neg edx
    *(bytes<0>*)<sym> = t852;

    // 0x1807360c9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8355;

    // 0x1807360de: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8384;

    // 0x18073625f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t853;

    // 0x180736262: adc edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t854;

    // 0x180736299: mov edi, r14d
    *(bytes<0>*)<sym> = t855;

    // 0x1807362a1: and edi, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1807362a8: mov ecx, r14d
    *(bytes<0>*)<sym> = t855;

    // 0x1807362ab: and ecx, eax
    *(bytes<0>*)<sym> = t857;

    // 0x1807362ad: add ecx, ecx
    *(bytes<0>*)<sym> = t858;

    // 0x1807362af: add eax, r14d
    *(bytes<0>*)<sym> = t859;

    // 0x1807362b2: and eax, edx
    *(bytes<0>*)<sym> = t860;

    // 0x1807362b4: neg ecx
    *(bytes<0>*)<sym> = t861;

    // 0x1807362b6: lea r15d, [r14 + rcx]
    *(bytes<0>*)<sym> = t862;

    // 0x1807362ba: add r15d, 0x62618d
    *(bytes<0>*)<sym> = t863;

    // 0x1807362c1: and r15d, edx
    *(bytes<0>*)<sym> = t864;

    // 0x1807362cb: mov ecx, r12d
    *(bytes<0>*)<sym> = t865;

    // 0x1807362ce: and ecx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1807362d0: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t867;
    *(uint8_t*)0x7fff001fedfa = t868;
    *(uint8_t*)0x7fff001fedf9 = t869;
    *(uint32_t*)0x7fff001fedf8 = v8970;

    // 0x1807362da: and ecx, 0xf3a086
    *(bytes<0>*)<sym> = t870;

    // 0x1807362e2: cmp r15d, eax
    *(bytes<0>*)<sym> = t871;

    // 0x1807362e9: cmp eax, edi
    *(bytes<0>*)<sym> = t872;

    // 0x1807362eb: adc r12d, 0x179d043
    *(bytes<0>*)<sym> = t873;

    // 0x1807362f5: sub eax, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x1807362f7: sub eax, esi
    *(bytes<0>*)<sym> = t875;

    // 0x180736302: and edi, edx
    *(bytes<0>*)<sym> = t876;

    // 0x180736304: and r12d, edx
    *(bytes<0>*)<sym> = t877;

    // 0x180736315: and eax, 0x39df
    *(bytes<0>*)<sym> = t878;

    // 0x18073631c: cmp edi, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x180736337: mov qword ptr [r14 + rdi], r9
    *(uint8_t*)0x7fff001ff027 = t880;
    *(uint8_t*)0x7fff001ff026 = t881;
    *(uint8_t*)0x7fff001ff025 = t882;
    *(uint8_t*)0x7fff001ff024 = t883;
    *(uint8_t*)0x7fff001ff023 = t884;
    *(uint8_t*)0x7fff001ff022 = t885;
    *(uint8_t*)0x7fff001ff021 = t886;
    *(uint64_t*)0x7fff001ff020 = v9135;

    // 0x18073633b: or ecx, esi
    *(bytes<0>*)<sym> = t887;

    // 0x18073633d: neg ecx
    *(bytes<0>*)<sym> = t888;

    // 0x180736341: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t889;

    // 0x18073634b: and edi, esi
    *(bytes<0>*)<sym> = t890;

    // 0x18073634d: or edi, edx
    *(bytes<0>*)<sym> = t891;

    // 0x18073634f: add edi, eax
    *(bytes<0>*)<sym> = t892;

    // 0x180736351: cmp r12d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t893;

    // 0x180736360: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0x36;
    *(uint8_t*)0x7fff001fee44 = 0x2a;
    *(uint8_t*)0x7fff001fee43 = 0x18;
    *(uint8_t*)0x7fff001fee42 = 0xfc;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v9216;

    // 0x18073636b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t894;
    *(uint8_t*)0x7fff001fee4e = t895;
    *(uint8_t*)0x7fff001fee4d = t896;
    *(uint8_t*)0x7fff001fee4c = t897;
    *(uint8_t*)0x7fff001fee4b = t898;
    *(uint8_t*)0x7fff001fee4a = t899;
    *(uint8_t*)0x7fff001fee49 = t900;
    *(uint64_t*)0x7fff001fee48 = v9229;

    // 0x180736377: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t901;
    *(uint8_t*)0x7fff001fee7e = t902;
    *(uint8_t*)0x7fff001fee7d = t903;
    *(uint8_t*)0x7fff001fee7c = t904;
    *(uint8_t*)0x7fff001fee7b = t905;
    *(uint8_t*)0x7fff001fee7a = t906;
    *(uint8_t*)0x7fff001fee79 = t907;
    *(uint64_t*)0x7fff001fee78 = v9242;

    // 0x180736383: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9255;

    // 0x180736388: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t908;
    *(uint8_t*)0x7fff001feec6 = t909;
    *(uint8_t*)0x7fff001feec5 = t910;
    *(uint8_t*)0x7fff001feec4 = t911;
    *(uint8_t*)0x7fff001feec3 = t912;
    *(uint8_t*)0x7fff001feec2 = t913;
    *(uint8_t*)0x7fff001feec1 = t914;
    *(uint64_t*)0x7fff001feec0 = v8406;

    // 0x180736390: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t915;
    *(uint8_t*)0x7fff001feee6 = t916;
    *(uint8_t*)0x7fff001feee5 = t917;
    *(uint8_t*)0x7fff001feee4 = t918;
    *(uint8_t*)0x7fff001feee3 = t919;
    *(uint8_t*)0x7fff001feee2 = t920;
    *(uint8_t*)0x7fff001feee1 = t921;
    *(uint64_t*)0x7fff001feee0 = v8534;

    // 0x180736398: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t922;
    *(uint8_t*)0x7fff001feefe = t923;
    *(uint8_t*)0x7fff001feefd = t924;
    *(uint8_t*)0x7fff001feefc = t925;
    *(uint8_t*)0x7fff001feefb = t926;
    *(uint8_t*)0x7fff001feefa = t927;
    *(uint8_t*)0x7fff001feef9 = t928;
    *(uint64_t*)0x7fff001feef8 = v8710;

    // 0x1807363a0: mov qword ptr [r12 + 0xc0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8867;

    // 0x1807363ad: sub r11d, edi
    *(bytes<0>*)<sym> = t929;

    // 0x1807363bd: add r11d, 0x1cef
    *(bytes<0>*)<sym> = t930;

    // 0x1807363f8: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t931;
    *(uint8_t*)0x7fff001fef0e = t932;
    *(uint8_t*)0x7fff001fef0d = t933;
    *(uint8_t*)0x7fff001fef0c = t934;
    *(uint8_t*)0x7fff001fef0b = t935;
    *(uint8_t*)0x7fff001fef0a = t936;
    *(uint8_t*)0x7fff001fef09 = t937;
    *(uint64_t*)0x7fff001fef08 = v9408;

    // 0x18073641c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t938;
    *(uint8_t*)0x7fff001fef36 = t939;
    *(uint8_t*)0x7fff001fef35 = t940;
    *(uint8_t*)0x7fff001fef34 = t941;
    *(uint8_t*)0x7fff001fef33 = t942;
    *(uint8_t*)0x7fff001fef32 = t943;
    *(uint8_t*)0x7fff001fef31 = t944;
    *(uint64_t*)0x7fff001fef30 = v9445;

    // 0x180736439: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t945;
    *(uint8_t*)0x7fff001fedbe = t946;
    *(uint8_t*)0x7fff001fedbd = t947;
    *(uint8_t*)0x7fff001fedbc = t948;
    *(uint8_t*)0x7fff001fedbb = t949;
    *(uint8_t*)0x7fff001fedba = t950;
    *(uint8_t*)0x7fff001fedb9 = t951;
    *(uint64_t*)0x7fff001fedb8 = v9480;

    // 0x180736498: cmp rdx, rax
    *(bytes<0>*)<sym> = t952;

    // 0x18073649b: adc ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t953;

    // 0x180736581: movzx edi, bl
    *(bytes<0>*)<sym> = t954;
    *(bytes<0>*)<sym> = t955;

    // 0x180736599: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t956;
    *(uint8_t*)0x7fff001fef66 = t957;
    *(uint8_t*)0x7fff001fef65 = t958;
    *(uint8_t*)0x7fff001fef64 = t959;
    *(uint8_t*)0x7fff001fef63 = t960;
    *(uint8_t*)0x7fff001fef62 = t961;
    *(uint8_t*)0x7fff001fef61 = t962;
    *(uint64_t*)0x7fff001fef60 = v9885;

    // 0x1807365a7: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t963;
    *(uint8_t*)0x7fff001fefb6 = t964;
    *(uint8_t*)0x7fff001fefb5 = t965;
    *(uint8_t*)0x7fff001fefb4 = t966;
    *(uint8_t*)0x7fff001fefb3 = t967;
    *(uint8_t*)0x7fff001fefb2 = t968;
    *(uint8_t*)0x7fff001fefb1 = t969;
    *(uint64_t*)0x7fff001fefb0 = v9665;

    // 0x1807365ba: mov r8d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t797;

    // 0x1807365c1: or r8d, r10d
    *(bytes<0>*)<sym> = t970;

    // 0x1807365c4: mov ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t789;

    // 0x1807365ff: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10023;

    // 0x180736607: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10031;

    // 0x180736664: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t971;
    *(uint8_t*)0x7fff001fefde = t972;
    *(uint8_t*)0x7fff001fefdd = t973;
    *(uint8_t*)0x7fff001fefdc = t974;
    *(uint8_t*)0x7fff001fefdb = t975;
    *(uint8_t*)0x7fff001fefda = t976;
    *(uint8_t*)0x7fff001fefd9 = t977;
    *(uint64_t*)0x7fff001fefd8 = v10131;

    // 0x1803eeaa0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x1803eeaa5;

    // 0x1803eeaad: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1803eeab2;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t978;
    *(uint8_t*)0x7fff001feff6 = t979;
    *(uint8_t*)0x7fff001feff5 = t980;
    *(uint8_t*)0x7fff001feff4 = t981;
    *(uint8_t*)0x7fff001feff3 = t982;
    *(uint8_t*)0x7fff001feff2 = t983;
    *(uint8_t*)0x7fff001feff1 = t984;
    *(uint64_t*)0x7fff001feff0 = v10380;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t985;
    *(uint8_t*)0x7fff001fefee = t986;
    *(uint8_t*)0x7fff001fefed = t987;
    *(uint8_t*)0x7fff001fefec = t988;
    *(uint8_t*)0x7fff001fefeb = t989;
    *(uint8_t*)0x7fff001fefea = t990;
    *(uint8_t*)0x7fff001fefe9 = t991;
    *(uint64_t*)0x7fff001fefe8 = v10384;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t992;
    *(uint8_t*)0x7fff001fefe6 = t993;
    *(uint8_t*)0x7fff001fefe5 = t994;
    *(uint8_t*)0x7fff001fefe4 = t995;
    *(uint8_t*)0x7fff001fefe3 = t996;
    *(uint8_t*)0x7fff001fefe2 = t997;
    *(uint8_t*)0x7fff001fefe1 = t998;
    *(uint64_t*)0x7fff001fefe0 = v10404;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10394;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t999;
    *(uint8_t*)0x7fff001fefd6 = t1000;
    *(uint8_t*)0x7fff001fefd5 = t1001;
    *(uint8_t*)0x7fff001fefd4 = t1002;
    *(uint8_t*)0x7fff001fefd3 = t1003;
    *(uint8_t*)0x7fff001fefd2 = t1004;
    *(uint8_t*)0x7fff001fefd1 = t1005;
    *(uint64_t*)0x7fff001fefd0 = v10400;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1006;
    *(uint8_t*)0x7fff001fefce = t1007;
    *(uint8_t*)0x7fff001fefcd = t1008;
    *(uint8_t*)0x7fff001fefcc = t1009;
    *(uint8_t*)0x7fff001fefcb = t1010;
    *(uint8_t*)0x7fff001fefca = t1011;
    *(uint8_t*)0x7fff001fefc9 = t1012;
    *(uint64_t*)0x7fff001fefc8 = v10358;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1013;
    *(uint8_t*)0x7fff001fefc6 = t1014;
    *(uint8_t*)0x7fff001fefc5 = t1015;
    *(uint8_t*)0x7fff001fefc4 = t1016;
    *(uint8_t*)0x7fff001fefc3 = t1017;
    *(uint8_t*)0x7fff001fefc2 = t1018;
    *(uint8_t*)0x7fff001fefc1 = t1019;
    *(uint64_t*)0x7fff001fefc0 = v10414;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1020;
    *(uint8_t*)0x7fff001fefbe = t1021;
    *(uint8_t*)0x7fff001fefbd = t1022;
    *(uint8_t*)0x7fff001fefbc = t1023;
    *(uint8_t*)0x7fff001fefbb = t1024;
    *(uint8_t*)0x7fff001fefba = t1025;
    *(uint8_t*)0x7fff001fefb9 = t1026;
    *(uint64_t*)0x7fff001fefb8 = v10392;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10546;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10546;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1027;
    *(uint8_t*)0x7fff001fefb6 = t1028;
    *(uint8_t*)0x7fff001fefb5 = t1029;
    *(uint8_t*)0x7fff001fefb4 = t1030;
    *(uint8_t*)0x7fff001fefb3 = t1031;
    *(uint8_t*)0x7fff001fefb2 = t1032;
    *(uint8_t*)0x7fff001fefb1 = t1033;
    *(uint64_t*)0x7fff001fefb0 = v10540;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10645;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1034;
    *(uint8_t*)0x7fff001fef86 = t1035;
    *(uint8_t*)0x7fff001fef85 = t1036;
    *(uint8_t*)0x7fff001fef84 = t1037;
    *(uint8_t*)0x7fff001fef83 = t1038;
    *(uint8_t*)0x7fff001fef82 = t1039;
    *(uint8_t*)0x7fff001fef81 = t1040;
    *(uint64_t*)0x7fff001fef80 = v10542;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1041;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t1042;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1043;
    *(uint8_t*)0x7fff001fefae = t1044;
    *(uint8_t*)0x7fff001fefad = t1045;
    *(uint8_t*)0x7fff001fefac = t1046;
    *(uint8_t*)0x7fff001fefab = t1047;
    *(uint8_t*)0x7fff001fefaa = t1048;
    *(uint8_t*)0x7fff001fefa9 = t1049;
    *(uint64_t*)0x7fff001fefa8 = v10664;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1050;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1051;
    *(uint8_t*)0x7fff001fefa6 = t1052;
    *(uint8_t*)0x7fff001fefa5 = t1053;
    *(uint8_t*)0x7fff001fefa4 = t1054;
    *(uint8_t*)0x7fff001fefa3 = t1055;
    *(uint8_t*)0x7fff001fefa2 = t1056;
    *(uint8_t*)0x7fff001fefa1 = t1057;
    *(uint64_t*)0x7fff001fefa0 = v10386;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;
```
