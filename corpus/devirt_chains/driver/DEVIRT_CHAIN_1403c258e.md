# Devirtualized pseudocode — chain driver_1403c258e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c258e` |
| seed | `0x47da71fd012b67ca` |
| insns_emulated | `4000` |
| expected_insns | `1677` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x90f0bae5ca05009c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1582 |
| raw mem_writes | 6189 |
| stmts after lifting | 3390 |
| constant-only writes before fold | 1636 |
| constant-only writes after fold  | 1636 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 979 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.15 |

## Final register state (meta.final_regs)

```
   rax = 0x90f0bae5ca04ef30
   rcx = 0x47025904ade3e5ec
   rdx = 0x9b442d6b98245c3c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x90f0bae5ca05009e
```

## CSE common sub-expressions

```
    t1 = (v2949 - v2807)
    t2 = (v3153 - v3146)
    t3 = (v3163 + v3155)
    t4 = (v3146 + v2807)
    t5 = (v3177 + v3173)
    t6 = -(v3217)
    t7 = (v3219 - v3240)
    t8 = (v3266 + v3258)
    t9 = (v3131 + v3268)
   t10 = (v3306 - v3090)
   t11 = (v3423 - v3416)
   t12 = (v3433 + v3425)
   t13 = (v3416 + v3090)
   t14 = (v3447 + v3443)
   t15 = (v3308 - v3500)
   t16 = (v3515 + v3507)
   t17 = (v3500 + v3090)
   t18 = (v3529 + v3525)
   t19 = (v3582 - v3575)
   t20 = (v3592 + v3584)
   t21 = (v3575 + v2807)
   t22 = (v3606 + v3602)
   t23 = (v3652 - v3645)
   t24 = (v3662 + v3654)
   t25 = (v3645 + v2807)
   t26 = (v3676 + v3672)
   t27 = (v3755 - v3748)
   t28 = (v3765 + v3757)
   t29 = (v3748 + v2807)
   t30 = (v3779 + v3775)
   t31 = (v3822 - v3804)
   t32 = (v3832 + v3824)
   t33 = (v3804 + v2807)
   t34 = (v3857 + v3853)
   t35 = (v3903 - v3896)
   t36 = (v3913 + v3905)
   t37 = (v3896 + v2807)
   t38 = (v3938 + v3923)
   t39 = (v3956 - v3954)
   t40 = (v3992 + v3958)
   t41 = (v4068 + v3999)
   t42 = (v4486 + v3958)
   t43 = (v4501 - v4478)
   t44 = (v4517 + v4509)
   t45 = (v4639 - v4632)
   t46 = (v4649 + v4641)
   t47 = (v4632 + v4663)
   t48 = (v4665 + v4659)
   t49 = (v4663 - v4452)
   t50 = (v4704 + v4711)
   t51 = (v4727 + v4719)
   t52 = (v4754 * v2982)
   t53 = zext<?>(v4771)
   t54 = zext<?>(v4774)
   t55 = zext<?>(v4789)
   t56 = zext<?>(v4792)
   t57 = (v4829 >> 0x17)
   t58 = zext<?>(v4838)
   t59 = zext<?>(v4841)
   t60 = concat(0x0, (((~(v4865) & ~(v4869)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4873)
   t62 = zext<?>(v4876)
   t63 = (v4877 << 0x17)
   t64 = (v4793 | v4887)
   t65 = zext<?>(v4901)
   t66 = (v4916 >> 0x2e)
   t67 = zext<?>(v4925)
   t68 = concat(0x0, (((~(v4943) & ~(v4947)) == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((v4963 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4967)
   t71 = zext<?>(v4975)
   t72 = zext<?>(v4983)
   t73 = (v4984 << 0x2e)
   t74 = (v4894 & v4999)
   t75 = (v5001 - v5008)
   t76 = (v5010 + v4992)
   t77 = (v5028 + v4711)
   t78 = (v5043 + v5035)
   t79 = (v5055 + v5064)
   t80 = (v5074 + v5066)
   t81 = (v5139 - v5112)
   t82 = (v5131 + v5141)
   t83 = zext<?>(v5196)
   t84 = zext<?>(v5199)
   t85 = concat(0x0, (((~(v5225) & ~(v5229)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5233)
   t87 = zext<?>(v5242)
   t88 = zext<?>(v5251)
   t89 = (v5243 << 0x17)
   t90 = (v5200 | v5259)
   t91 = zext<?>(v5280)
   t92 = concat(0x0, (((~(v5298) & ~(v5302)) == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v5318 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5322)
   t95 = zext<?>(v5330)
   t96 = zext<?>(v5338)
   t97 = (v5266 & v5347)
   t98 = (v5349 - v5366)
   t99 = (v5339 << 0x2e)
  t100 = (v5374 + v5382)
  t101 = (v5397 * v3118)
  t102 = zext<?>(v5405)
  t103 = zext<?>(v5413)
  t104 = zext<?>(v5431)
  t105 = zext<?>(v5440)
  t106 = zext<?>(v5460)
  t107 = zext<?>(v5468)
  t108 = zext<?>(v5531)
  t109 = zext<?>(v5534)
  t110 = zext<?>(v5542)
  t111 = concat(extract<63:16>(v5543), (extract<15:0>(v5542) + zext<?>(v5552)))
  t112 = concat(extract<63:16>(v5535), ((extract<15:0>(v5534) + 0x576) + zext<?>(v5568)))
  t113 = zext<?>(v5582)
  t114 = zext<?>(v5599)
  t115 = zext<?>(v5607)
  t116 = zext<?>(v5616)
  t117 = zext<?>(v5619)
  t118 = (v5632 + v3958)
  t119 = (v5647 * v2982)
  t120 = (v5655 ^ v5653)
  t121 = (v5659 * v5653)
  t122 = (v5670 >> 0x3c)
  t123 = zext<?>(v5710)
  t124 = (v5703 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
  t125 = (v5720 + v5639)
  t126 = (v5713 ^ v5666)
  t127 = (v5730 * v5653)
  t128 = (v5743 ^ v5741)
  t129 = (v5745 * v5741)
  t130 = (v5756 >> 0x3c)
  t131 = zext<?>(v5776)
  t132 = (v5769 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
  t133 = (v5779 ^ v5752)
  t134 = (v5786 * v5741)
  t135 = (v5737 ^ v5793)
  t136 = concat(0x0, ((v5846 == 1) ? 0x1 : 0x0))
  t137 = (v5859 ^ v5857)
  t138 = (v5874 * v5857)
  t139 = (v5885 >> 0x3c)
  t140 = zext<?>(v5912)
  t141 = (v5905 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
  t142 = (v5915 ^ v5881)
  t143 = (v5922 * v5857)
  t144 = (v5929 ^ v5793)
  t145 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
  t146 = (v5861 ^ v5977)
  t147 = (v5979 * v5977)
  t148 = (v5990 >> 0x3c)
  t149 = zext<?>(v6010)
  t150 = (v6003 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t151 = (v6013 ^ v5986)
  t152 = (v6047 * v5977)
  t153 = zext<?>(v6058)
  t154 = (v6054 ^ v5793)
  t155 = concat(0x0, ((v6088 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6103)
  t157 = (v5722 * v6104)
  t158 = (v6111 + v5816)
  t159 = (v6204 + v3958)
  t160 = (v6219 + v6211)
  t161 = (v6221 * v6104)
  t162 = (v6251 + v6229)
  t163 = (v6315 - v6317)
  t164 = (v6319 + v6308)
  t165 = (v6327 - v6337)
  t166 = (v6352 + v6344)
  t167 = (v6484 ^ v6480)
  t168 = (v6486 * v6480)
  t169 = (v6497 >> 0x3c)
  t170 = (v6523 >> 0x20)
  t171 = zext<?>(v6534)
  t172 = (v6527 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
  t173 = (v6537 ^ v6493)
  t174 = (v6553 ^ v6551)
  t175 = (v6555 * v6551)
  t176 = (v6566 >> 0x3c)
  t177 = (v6575 >> 0x20)
  t178 = zext<?>(v6586)
  t179 = (v6579 >> (zext<64>(extract<7:0>(v6568)) & 0x3f))
  t180 = (v6544 * v6480)
  t181 = (v6589 ^ v6562)
  t182 = (v6600 * v6551)
  t183 = (v6596 ^ v6607)
  t184 = (v6620 ^ v6618)
  t185 = (v6622 * v6618)
  t186 = (v6633 >> 0x3c)
  t187 = (v6642 >> 0x20)
  t188 = zext<?>(v6653)
  t189 = (v6646 >> (zext<64>(extract<7:0>(v6635)) & 0x3f))
  t190 = (v6663 ^ v6611)
  t191 = (v6656 ^ v6629)
  t192 = (v6672 * v6618)
  t193 = (v6679 ^ v6607)
  t194 = (v6690 ^ v6683)
  t195 = (v6692 | v6665)
  t196 = concat(0x0, ((v6754 == 1) ? 0x1 : 0x0))
  t197 = (v6760 ^ v6758)
  t198 = (v6762 * v6758)
  t199 = (v6773 >> 0x3c)
  t200 = (v6782 >> 0x20)
  t201 = zext<?>(v6793)
  t202 = (v6786 >> (zext<64>(extract<7:0>(v6775)) & 0x3f))
  t203 = (v6796 ^ v6769)
  t204 = (v6803 * v6758)
  t205 = concat(0x0, (0x1 & ((v6754 == 1) ? 0x1 : 0x0)))
  t206 = (v6810 ^ v6607)
  t207 = concat(0x0, ((v6838 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6845)
  t209 = zext<?>(v6848)
  t210 = (v6871 ^ v6869)
  t211 = (v6873 * v6869)
  t212 = (v6884 >> 0x3c)
  t213 = (v6893 >> 0x20)
  t214 = zext<?>(v6904)
  t215 = (v6897 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
  t216 = (v6907 ^ v6880)
  t217 = (v6914 * v6869)
  t218 = (v6921 ^ v6607)
  t219 = (v6951 - v6943)
  t220 = (v6961 + v6953)
  t221 = (v6963 * v6856)
  t222 = (v6971 + v6943)
  t223 = (v6985 ^ v6983)
  t224 = (v6987 * v6983)
  t225 = (v6998 >> 0x3c)
  t226 = (v7024 >> 0xa)
  t227 = zext<?>(v7035)
  t228 = (v7028 >> (zext<64>(extract<7:0>(v7000)) & 0x3f))
  t229 = (v7038 ^ v6994)
  t230 = (v7054 ^ v7052)
  t231 = (v7056 * v7052)
  t232 = (v7067 >> 0x3c)
  t233 = (v7076 >> 0xa)
  t234 = zext<?>(v7087)
  t235 = (v7080 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t236 = (v7045 * v6983)
  t237 = (v7090 ^ v7063)
  t238 = (v7101 * v7052)
  t239 = (v7138 - v6975)
  t240 = (v7097 ^ v7108)
  t241 = concat(0x0, ((v7198 == 1) ? 0x1 : 0x0))
  t242 = (v7208 ^ v7206)
  t243 = (v7210 * v7206)
  t244 = (v7221 >> 0x3c)
  t245 = (v7230 >> 0xa)
  t246 = zext<?>(v7241)
  t247 = (v7234 >> (zext<64>(extract<7:0>(v7223)) & 0x3f))
  t248 = (v7244 ^ v7217)
  t249 = (v7258 * v7206)
  t250 = (v7265 ^ v7108)
  t251 = concat(0x0, ((v7291 == 1) ? 0x1 : 0x0))
  t252 = (v7301 ^ v7299)
  t253 = (v7303 * v7299)
  t254 = (v7314 >> 0x3c)
  t255 = (v7323 >> 0xa)
  t256 = zext<?>(v7334)
  t257 = (v7327 >> (zext<64>(extract<7:0>(v7316)) & 0x3f))
  t258 = (v7337 ^ v7310)
  t259 = (v7344 * v7299)
  t260 = (v7351 ^ v7108)
  t261 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
  t262 = (v7387 ^ v7385)
  t263 = (v7389 * v7385)
  t264 = (v7400 >> 0x3c)
  t265 = (v7409 >> 0xa)
  t266 = zext<?>(v7420)
  t267 = (v7413 >> (zext<64>(extract<7:0>(v7402)) & 0x3f))
  t268 = zext<?>(v7432)
  t269 = (v7423 ^ v7396)
  t270 = (v7458 * v7385)
  t271 = (v7465 ^ v7108)
  t272 = (v7487 - v6975)
  t273 = (v7555 + v7499)
  t274 = (v7665 - v7646)
  t275 = (v7905 ^ v7903)
  t276 = (v7907 * v7903)
  t277 = (v7918 >> 0x3c)
  t278 = zext<?>(v7938)
  t279 = (v7931 >> (zext<64>(extract<7:0>(v7920)) & 0x3f))
  t280 = (v7941 ^ v7914)
  t281 = (v7959 * v7903)
  t282 = (v7966 ^ v5793)
  t283 = (v7988 - v6975)
  t284 = (v8022 + v8014)
  t285 = (v8032 + v2794)
  t286 = (v8042 + v8067)
  t287 = zext<?>(v8100)
  t288 = zext<?>(v8103)
  t289 = zext<?>(v8113)
  t290 = zext<?>(v8116)
  t291 = zext<?>(v8124)
  t292 = zext<?>(v8133)
  t293 = zext<?>(v8142)
  t294 = zext<?>(v8150)
  t295 = zext<?>(v8159)
  t296 = zext<?>(v8168)
  t297 = zext<?>(v8177)
  t298 = (v8185 >> 0x1a)
  t299 = zext<?>(v8194)
  t300 = zext<?>(v8197)
  t301 = (v8205 >> 0x19)
  t302 = zext<?>(v8216)
  t303 = concat(0x0, (((~(v8233) & ~(v8237)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v8249)
  t305 = zext<?>(v8260)
  t306 = zext<?>(v8269)
  t307 = (v8270 << 0x1a)
  t308 = (v8178 | v8280)
  t309 = zext<?>(v8294)
  t310 = (v8302 >> 0x34)
  t311 = (v8207 >> 0x33)
  t312 = zext<?>(v8318)
  t313 = zext<?>(v8326)
  t314 = concat(0x0, (((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v8351)
  t316 = zext<?>(v8359)
  t317 = concat(0x0, ((v8380 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v8384)
  t319 = zext<?>(v8392)
  t320 = zext<?>(v8400)
  t321 = concat(extract<63:16>(v8304), (extract<15:0>(v8304) + zext<?>(v8410)))
  t322 = zext<?>(v8424)
  t323 = zext<?>(v8433)
  t324 = (v8434 << 0x34)
  t325 = (v8287 & v8449)
  t326 = (v8451 | v8442)
  t327 = (v8539 - v8458)
  t328 = (v8521 * v8541)
  t329 = (v8541 - v8549)
  t330 = (v8563 + v8561)
  t331 = (v8575 - v8458)
  t332 = (v8458 + v8549)
  t333 = (v8582 - v8549)
  t334 = (v8628 + v8620)
  t335 = (v9107 - v9068)
  t336 = (v9109 * v9100)
  t337 = (v9117 + v9068)
  t338 = concat(0x328b801c609850, ((v7377 == 0) ? 0x1 : 0x0))
  t339 = concat(0x328b801c609850, (((v7377 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0)))
  t340 = concat(0x9908fc, (0x1 | ((v7198 == 0) ? 0x1 : 0x0)))
  t341 = concat(0x9908fc, ((0x1 | ((v7198 == 0) ? 0x1 : 0x0)) | (((v7377 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))))
  t342 = concat(0x9908fc, (((0x1 | ((v7198 == 0) ? 0x1 : 0x0)) | (((v7377 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))) & 0xd1))
  t343 = zext<?>(v9222)
  t344 = (v9225 * v9141)
  t345 = (v9232 + v3714)
  t346 = (v9248 & v9244)
  t347 = (v9250 + v9250)
  t348 = (v9246 + v9244)
  t349 = (v9265 - v9257)
  t350 = (v9277 * v9284)
  t351 = (v9292 & v9290)
  t352 = (v9267 & v9290)
  t353 = (v9319 >> 0x29)
  t354 = (v9328 >> 0x28)
  t355 = zext<?>(v9348)
  t356 = (v9269 & v9290)
  t357 = concat(0x0, (((~(v9372) & ~(v9376)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v9397)
  t359 = zext<?>(v9461)
  t360 = zext<?>(v9464)
  t361 = zext<?>(v9473)
  t362 = zext<?>(v9482)
  t363 = (v9483 << 0x29)
  t364 = (v9491 | v9356)
  t365 = (v9505 + v9507)
  t366 = (v9509 + v3240)
  t367 = (v9525 * v9498)
  t368 = (v9527 + v9531)
  t369 = (v9533 - v9286)
  t370 = (v9498 + v9531)
  t371 = (v9555 - v9286)
  t372 = (v9579 - v9286)
  t373 = (v9286 + v9517)
  t374 = (v9660 * v9507)
  t375 = (v9664 - v9668)
  t376 = (v9678 + v9670)
  t377 = (v9662 - v9668)
  t378 = (v9699 + v9692)
  t379 = (v9727 + v9719)
  t380 = (v9786 ^ v9782)
  t381 = (v9788 * v9782)
  t382 = (v9799 >> 0x3c)
  t383 = zext<?>(v9821)
  t384 = (v9814 >> (zext<64>(extract<7:0>(v9801)) & 0x3f))
  t385 = zext<?>(v9831)
  t386 = zext<?>(v9839)
  t387 = (v9846 ^ v9844)
  t388 = (v9848 * v9844)
  t389 = (v9859 >> 0x3c)
  t390 = zext<?>(v9881)
  t391 = (v9874 >> (zext<64>(extract<7:0>(v9861)) & 0x3f))
  t392 = zext<?>(v9891)
  t393 = zext<?>(v9899)
  t394 = zext<?>(v9904)
  t395 = zext<?>(v9914)
  t396 = zext<?>(v9924)
  t397 = zext<?>(v9932)
  t398 = zext<?>(v9941)
  t399 = zext<?>(v9946)
  t400 = zext<?>(v9949)
  t401 = concat(extract<63:8>(v9922), (extract<7:0>(v9904) ^ 0x13))
  t402 = concat(extract<63:8>(v9922), ((extract<7:0>(v9904) ^ 0x13) + 0xcf))
  t403 = zext<?>(v9974)
  t404 = zext<?>(v9979)
  t405 = zext<?>(v10006)
  t406 = zext<?>(v10013)
  t407 = zext<?>(v10022)
  t408 = zext<?>(v10033)
  t409 = zext<?>(v10043)
  t410 = zext<?>(v10051)
  t411 = (v10059 * v10052)
  t412 = (v10061 - v10065)
  t413 = (v10163 | v6849)
  t414 = (v10165 | v10156)
  t415 = (v10172 * v10123)
  t416 = (v10179 + v10102)
  t417 = (v10191 - v10183)
  t418 = (v10201 + v10183)
  t419 = (v10234 * v10236)
  t420 = (v10238 - v10242)
  t421 = (v10252 + v10244)
  t422 = (v10271 - v10242)
  t423 = (v10273 + v10264)
  t424 = (v10303 + v10295)
  t425 = (v10355 & v9668)
  t426 = (v10364 + v9668)
  t427 = (v10357 + v10357)
  t428 = (v10366 - v10374)
  t429 = (v10382 & v10392)
  t430 = zext<?>(v10403)
  t431 = zext<?>(v10419)
  t432 = (v10384 & v10392)
  t433 = zext<?>(v10443)
  t434 = zext<?>(v10463)
  t435 = (v10464 << 0x29)
  t436 = (v10472 | v10428)
  t437 = (v10486 * v10479)
  t438 = (v10488 - v10492)
  t439 = (v10479 - v10492)
  t440 = zext<?>(v10615)
  t441 = concat(extract<63:8>(v10616), 0x0)
  t442 = zext<?>(v10625)
  t443 = concat(extract<63:8>(v10626), (((v6088 == 1) ? 0x1 : 0x0) & v5854))
  t444 = concat(extract<63:8>(v10626), 0x0)
  t445 = concat(extract<63:8>(v10616), 0x1)
  t446 = zext<?>(v10658)
  t447 = concat(extract<63:8>(v10626), ((v7198 == 0) ? 0x1 : 0x0))
  t448 = concat(extract<63:8>(v10626), (((v7198 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0)))
  t449 = concat(0x0, (0x1 | ((v7377 == 0) ? 0x1 : 0x0)))
  t450 = concat(0x0, ((0x1 | ((v7377 == 0) ? 0x1 : 0x0)) | (((v7198 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))))
  t451 = concat(0x0, (((0x1 | ((v7377 == 0) ? 0x1 : 0x0)) | (((v7198 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))) & v9211))
  t452 = zext<?>(v10704)
  t453 = zext<?>(v10717)
  t454 = (v10727 * v10588)
  t455 = extract<127:64>((zext<?>(v10727) * 0xc0348d84a892685a))
  t456 = (v10596 * v10720)
  t457 = (v10730 + v10734)
  t458 = (v10729 + v3351)
  t459 = (v10738 + zext<?>(v10748))
  t460 = (v10784 + v10786)
  t461 = (v10788 * v8521)
  t462 = zext<?>(v10837)
  t463 = zext<?>(v10842)
  t464 = zext<?>(v10851)
  t465 = zext<?>(v10860)
  t466 = (v10865 * v10861)
  t467 = (v10867 + v10786)
  t468 = (v10835 + v10786)
  t469 = (v10871 - v10796)
  t470 = (v10879 - v10796)
  t471 = (v10887 + v9517)
  t472 = (v10958 - v10804)
  t473 = (v10960 + v10968)
  t474 = (v10978 + v10970)
  t475 = (v10980 + v6460)
  t476 = (v10996 + v6925)
  t477 = (v10804 + v10236)
  t478 = (v10998 + v11020)
  t479 = (v11028 * v11036)
  t480 = (v11006 + v11042)
  t481 = (v11020 - v11038)
  t482 = (v11066 + v7469)
  t483 = (v11076 - v11050)
  t484 = (v11068 + v11090)
  t485 = (v11118 + v11110)
  t486 = (v11156 - v11148)
  t487 = (v11166 + v11148)
  t488 = (v11268 + v7970)
  t489 = (v11347 * v11036)
  t490 = (v11337 - v11355)
  t491 = (v11367 + v11359)
  t492 = (v11389 + v11381)
  t493 = (v11411 + v11403)
  t494 = (v11413 + 0x8a1a0)
  t495 = (v11441 + v11433)
  t496 = (v11463 + v11355)
  t497 = (v11511 + v11503)
  t498 = (v11513 + v8077)
  t499 = zext<?>(v11609)
  t500 = (v11698 * v11696)
  t501 = (v11704 >> 0x20)
  t502 = (v11713 >> 0x3c)
  t503 = (v11706 >> (zext<64>(extract<7:0>(v11715)) & 0x3f))
  t504 = (v11722 ^ v11700)
  t505 = (v11729 * v11696)
  t506 = (v11736 ^ v11692)
  t507 = (v11760 * v11740)
  t508 = (v11766 ^ v11692)
  t509 = (v11768 ^ v11762)
  t510 = (v11740 * v11694)
  t511 = (v11786 - v11782)
  t512 = extract<63:56>(v2048)
  t513 = extract<55:48>(v2048)
  t514 = extract<47:40>(v2048)
  t515 = extract<39:32>(v2048)
  t516 = extract<31:24>(v2048)
  t517 = extract<23:16>(v2048)
  t518 = extract<15:8>(v2048)
  t519 = extract<63:56>(v2050)
  t520 = extract<55:48>(v2050)
  t521 = extract<47:40>(v2050)
  t522 = extract<39:32>(v2050)
  t523 = extract<31:24>(v2050)
  t524 = extract<23:16>(v2050)
  t525 = extract<15:8>(v2050)
  t526 = extract<63:56>(v2054)
  t527 = extract<55:48>(v2054)
  t528 = extract<47:40>(v2054)
  t529 = extract<39:32>(v2054)
  t530 = extract<31:24>(v2054)
  t531 = extract<23:16>(v2054)
  t532 = extract<15:8>(v2054)
  t533 = extract<63:56>(v2058)
  t534 = extract<55:48>(v2058)
  t535 = extract<47:40>(v2058)
  t536 = extract<39:32>(v2058)
  t537 = extract<31:24>(v2058)
  t538 = extract<23:16>(v2058)
  t539 = extract<15:8>(v2058)
  t540 = extract<63:56>(v2056)
  t541 = extract<55:48>(v2056)
  t542 = extract<47:40>(v2056)
  t543 = extract<39:32>(v2056)
  t544 = extract<31:24>(v2056)
  t545 = extract<23:16>(v2056)
  t546 = extract<15:8>(v2056)
  t547 = extract<63:56>(v2051)
  t548 = extract<55:48>(v2051)
  t549 = extract<47:40>(v2051)
  t550 = extract<39:32>(v2051)
  t551 = extract<31:24>(v2051)
  t552 = extract<23:16>(v2051)
  t553 = extract<15:8>(v2051)
  t554 = extract<63:56>(v2053)
  t555 = extract<55:48>(v2053)
  t556 = extract<47:40>(v2053)
  t557 = extract<39:32>(v2053)
  t558 = extract<31:24>(v2053)
  t559 = extract<23:16>(v2053)
  t560 = extract<15:8>(v2053)
  t561 = extract<63:56>(v2055)
  t562 = extract<55:48>(v2055)
  t563 = extract<47:40>(v2055)
  t564 = extract<39:32>(v2055)
  t565 = extract<31:24>(v2055)
  t566 = extract<23:16>(v2055)
  t567 = extract<15:8>(v2055)
  t568 = extract<63:56>(v2057)
  t569 = extract<55:48>(v2057)
  t570 = extract<47:40>(v2057)
  t571 = extract<39:32>(v2057)
  t572 = extract<31:24>(v2057)
  t573 = extract<23:16>(v2057)
  t574 = extract<15:8>(v2057)
  t575 = extract<63:56>(v2403)
  t576 = extract<55:48>(v2403)
  t577 = extract<47:40>(v2403)
  t578 = extract<39:32>(v2403)
  t579 = extract<31:24>(v2403)
  t580 = extract<23:16>(v2403)
  t581 = extract<15:8>(v2403)
  t582 = extract<63:56>(v2059)
  t583 = extract<55:48>(v2059)
  t584 = extract<47:40>(v2059)
  t585 = extract<39:32>(v2059)
  t586 = extract<31:24>(v2059)
  t587 = extract<23:16>(v2059)
  t588 = extract<15:8>(v2059)
  t589 = extract<63:56>(v2049)
  t590 = extract<55:48>(v2049)
  t591 = extract<47:40>(v2049)
  t592 = extract<39:32>(v2049)
  t593 = extract<31:24>(v2049)
  t594 = extract<23:16>(v2049)
  t595 = extract<15:8>(v2049)
  t596 = extract<63:56>(v2982)
  t597 = extract<55:48>(v2982)
  t598 = extract<47:40>(v2982)
  t599 = extract<39:32>(v2982)
  t600 = extract<31:24>(v2982)
  t601 = extract<23:16>(v2982)
  t602 = extract<15:8>(v2982)
  t603 = extract<63:56>(v2995)
  t604 = extract<55:48>(v2995)
  t605 = extract<47:40>(v2995)
  t606 = extract<39:32>(v2995)
  t607 = extract<31:24>(v2995)
  t608 = extract<23:16>(v2995)
  t609 = extract<15:8>(v2995)
  t610 = extract<63:56>(v3021)
  t611 = extract<55:48>(v3021)
  t612 = extract<47:40>(v3021)
  t613 = extract<39:32>(v3021)
  t614 = extract<31:24>(v3021)
  t615 = extract<23:16>(v3021)
  t616 = extract<15:8>(v3021)
  t617 = extract<63:56>(v3060)
  t618 = extract<55:48>(v3060)
  t619 = extract<47:40>(v3060)
  t620 = extract<39:32>(v3060)
  t621 = extract<31:24>(v3060)
  t622 = extract<23:16>(v3060)
  t623 = extract<15:8>(v3060)
  t624 = extract<63:56>(v3077)
  t625 = extract<55:48>(v3077)
  t626 = extract<47:40>(v3077)
  t627 = extract<39:32>(v3077)
  t628 = extract<31:24>(v3077)
  t629 = extract<23:16>(v3077)
  t630 = extract<15:8>(v3077)
  t631 = extract<63:56>(v3118)
  t632 = extract<55:48>(v3118)
  t633 = extract<47:40>(v3118)
  t634 = extract<39:32>(v3118)
  t635 = extract<31:24>(v3118)
  t636 = extract<23:16>(v3118)
  t637 = extract<15:8>(v3118)
  t638 = extract<63:56>(v3075)
  t639 = extract<55:48>(v3075)
  t640 = extract<47:40>(v3075)
  t641 = extract<39:32>(v3075)
  t642 = extract<31:24>(v3075)
  t643 = extract<23:16>(v3075)
  t644 = extract<15:8>(v3075)
  t645 = extract<63:56>(v3219)
  t646 = extract<55:48>(v3219)
  t647 = extract<47:40>(v3219)
  t648 = extract<39:32>(v3219)
  t649 = extract<31:24>(v3219)
  t650 = extract<23:16>(v3219)
  t651 = extract<15:8>(v3219)
  t652 = extract<63:56>(v3268)
  t653 = extract<55:48>(v3268)
  t654 = extract<47:40>(v3268)
  t655 = extract<39:32>(v3268)
  t656 = extract<31:24>(v3268)
  t657 = extract<23:16>(v3268)
  t658 = extract<15:8>(v3268)
  t659 = extract<63:56>(v3287)
  t660 = extract<55:48>(v3287)
  t661 = extract<47:40>(v3287)
  t662 = extract<39:32>(v3287)
  t663 = extract<31:24>(v3287)
  t664 = extract<23:16>(v3287)
  t665 = extract<15:8>(v3287)
  t666 = extract<63:56>(v3090)
  t667 = extract<55:48>(v3090)
  t668 = extract<47:40>(v3090)
  t669 = extract<39:32>(v3090)
  t670 = extract<31:24>(v3090)
  t671 = extract<23:16>(v3090)
  t672 = extract<15:8>(v3090)
  t673 = extract<63:56>(v2961)
  t674 = extract<55:48>(v2961)
  t675 = extract<47:40>(v2961)
  t676 = extract<39:32>(v2961)
  t677 = extract<31:24>(v2961)
  t678 = extract<23:16>(v2961)
  t679 = extract<15:8>(v2961)
  t680 = extract<63:56>(v2807)
  t681 = extract<55:48>(v2807)
  t682 = extract<47:40>(v2807)
  t683 = extract<39:32>(v2807)
  t684 = extract<31:24>(v2807)
  t685 = extract<23:16>(v2807)
  t686 = extract<15:8>(v2807)
  t687 = extract<63:56>(v3958)
  t688 = extract<55:48>(v3958)
  t689 = extract<47:40>(v3958)
  t690 = extract<39:32>(v3958)
  t691 = extract<31:24>(v3958)
  t692 = extract<23:16>(v3958)
  t693 = extract<15:8>(v3958)
  t694 = extract<31:0>(v4756)
  t695 = (v4771 & 0x7ffffc)
  t696 = extract<31:24>(v4774)
  t697 = extract<23:16>(v4774)
  t698 = extract<15:8>(v4774)
  t699 = extract<31:0>((v4741 + v4756))
  t700 = (v4789 & 0x7fffff)
  t701 = extract<31:0>(v4831)
  t702 = (v4838 & 0x7fffff)
  t703 = extract<31:24>(v4841)
  t704 = extract<23:16>(v4841)
  t705 = extract<15:8>(v4841)
  t706 = (0x6d97a6 - v4792)
  t707 = extract<31:0>((v4871 + v4831))
  t708 = (0x96e4f6ae + v4873)
  t709 = (v4876 & 0x7fffff)
  t710 = (0xff2d + extract<31:0>(v4918))
  t711 = (0x64f6ae - v4901)
  t712 = (v4873 & 0x7fffff)
  t713 = (extract<31:0>(v4965) & extract<31:0>(v4871))
  t714 = (v4967 | extract<31:0>(v4949))
  t715 = (v4975 + v4925)
  t716 = extract<31:0>((v5169 + v4756))
  t717 = (v5196 & 0x7fffff)
  t718 = (v4774 - v5199)
  t719 = (0x96e4f6ae + extract<31:0>(v5231))
  t720 = (extract<31:0>(v4831) + v5233)
  t721 = (0x7fffff & v5242)
  t722 = (v4841 - v5251)
  t723 = (v5233 & 0x7fffff)
  t724 = (extract<31:0>(v5320) & extract<31:0>(v5231))
  t725 = (v5322 | extract<31:0>(v5304))
  t726 = (v5330 + v5280)
  t727 = (0x576d97a6 & extract<31:0>(v5399))
  t728 = extract<31:0>((v5163 + v5399))
  t729 = extract<63:56>(v5399)
  t730 = extract<55:48>(v5399)
  t731 = extract<47:40>(v5399)
  t732 = extract<39:32>(v5399)
  t733 = extract<31:24>(v5399)
  t734 = extract<23:16>(v5399)
  t735 = extract<15:8>(v5399)
  t736 = (v5413 - v5405)
  t737 = (v5431 - v5405)
  t738 = (v5413 & 0xfffff)
  t739 = (v5440 & 0xfffff)
  t740 = extract<31:0>(v5416)
  t741 = (v5531 >> 0x14)
  t742 = (v5405 >> 0x13)
  t743 = (v5460 - v5468)
  t744 = (v5460 - 0xd97a6)
  t745 = (extract<31:0>(v5574) - extract<31:0>(v5558))
  t746 = (v5582 << 0x14)
  t747 = (v5468 - 0x7148c455)
  t748 = extract<31:0>((v5608 + v5600))
  t749 = (v5616 + 0xa2053f50)
  t750 = extract<31:0>(v5672)
  t751 = extract<31:0>(v5758)
  t752 = (v5824 - v5831)
  t753 = ((v5846 == 1) ? 0x1 : 0x0)
  t754 = extract<31:0>(v5848)
  t755 = extract<63:56>(v5657)
  t756 = extract<55:48>(v5657)
  t757 = extract<47:40>(v5657)
  t758 = extract<39:32>(v5657)
  t759 = extract<31:24>(v5657)
  t760 = extract<23:16>(v5657)
  t761 = extract<15:8>(v5657)
  t762 = extract<31:0>(v5887)
  t763 = extract<63:56>(v5793)
  t764 = extract<55:48>(v5793)
  t765 = extract<47:40>(v5793)
  t766 = extract<39:32>(v5793)
  t767 = extract<31:24>(v5793)
  t768 = extract<23:16>(v5793)
  t769 = extract<15:8>(v5793)
  t770 = (v5933 - v5951)
  t771 = ((v5966 == 1) ? 0x1 : 0x0)
  t772 = extract<31:0>(v5968)
  t773 = extract<31:0>(v5992)
  t774 = (extract<31:0>(v5968) & extract<31:0>(v5848))
  t775 = extract<31:24>(v6058)
  t776 = extract<23:16>(v6058)
  t777 = extract<15:8>(v6058)
  t778 = extract<7:0>(v6058)
  t779 = (v6073 - v6080)
  t780 = extract<31:0>(v6092)
  t781 = (v6058 & extract<31:0>(v6092))
  t782 = extract<31:0>(v6499)
  t783 = extract<31:0>(v6568)
  t784 = extract<31:0>(v6635)
  t785 = extract<31:0>(v6775)
  t786 = (v6823 - v6830)
  t787 = (0x1 & ((v6754 == 1) ? 0x1 : 0x0))
  t788 = zext<?>(v6844)
  t789 = (extract<31:0>(v6842) & v6845)
  t790 = extract<63:56>(v6849)
  t791 = extract<55:48>(v6849)
  t792 = extract<47:40>(v6849)
  t793 = extract<39:32>(v6849)
  t794 = extract<31:24>(v6848)
  t795 = extract<23:16>(v6848)
  t796 = extract<15:8>(v6848)
  t797 = extract<31:0>(v6886)
  t798 = extract<63:56>(v6925)
  t799 = extract<55:48>(v6925)
  t800 = extract<47:40>(v6925)
  t801 = extract<39:32>(v6925)
  t802 = extract<31:24>(v6925)
  t803 = extract<23:16>(v6925)
  t804 = extract<15:8>(v6925)
  t805 = extract<31:0>(v7000)
  t806 = extract<31:0>(v7069)
  t807 = (v7176 - v7183)
  t808 = extract<31:0>(v7223)
  t809 = (v7269 - v7276)
  t810 = ((v7291 == 0) ? 0x1 : 0x0)
  t811 = extract<31:0>(v7316)
  t812 = (v7355 - v7362)
  t813 = extract<31:0>(v7402)
  t814 = (extract<31:0>(v7430) & extract<31:0>(v7293))
  t815 = extract<63:56>(v7469)
  t816 = extract<55:48>(v7469)
  t817 = extract<47:40>(v7469)
  t818 = extract<39:32>(v7469)
  t819 = extract<31:24>(v7469)
  t820 = extract<23:16>(v7469)
  t821 = extract<15:8>(v7469)
  t822 = extract<63:56>(v7646)
  t823 = extract<55:48>(v7646)
  t824 = extract<47:40>(v7646)
  t825 = extract<39:32>(v7646)
  t826 = extract<31:24>(v7646)
  t827 = extract<23:16>(v7646)
  t828 = extract<15:8>(v7646)
  t829 = extract<31:0>(v7920)
  t830 = extract<63:56>(v7970)
  t831 = extract<55:48>(v7970)
  t832 = extract<47:40>(v7970)
  t833 = extract<39:32>(v7970)
  t834 = extract<31:24>(v7970)
  t835 = extract<23:16>(v7970)
  t836 = extract<15:8>(v7970)
  t837 = extract<63:56>(v8077)
  t838 = extract<55:48>(v8077)
  t839 = extract<47:40>(v8077)
  t840 = extract<39:32>(v8077)
  t841 = extract<31:24>(v8077)
  t842 = extract<23:16>(v8077)
  t843 = extract<15:8>(v8077)
  t844 = extract<31:0>(v8098)
  t845 = (v8100 & 0x3ffffff)
  t846 = (v8113 & 0x168b511)
  t847 = (v8116 + v8116)
  t848 = (0x168b511 + extract<31:0>(v8098))
  t849 = (v8133 & 0x3ffffff)
  t850 = -(v8124)
  t851 = (v8150 + extract<31:0>(v8098))
  t852 = (v8159 + 0x168b511)
  t853 = (v8168 & 0x3ffffff)
  t854 = extract<31:0>(v8187)
  t855 = (v8194 & 0x3ffffff)
  t856 = (extract<31:0>(v8209) & 0x31d0a78)
  t857 = (v8177 - v8142)
  t858 = (v8142 - v8103)
  t859 = ((extract<31:0>(v8187) + 0x18e853c) + zext<?>(v8243))
  t860 = (v8249 - v8216)
  t861 = (v8260 - extract<31:0>(v8239))
  t862 = (v8269 & 0x3ffffff)
  t863 = (extract<31:0>(v8311) & 0xe7a)
  t864 = (v8249 & 0x3ffffff)
  t865 = (v8294 - v8326)
  t866 = (v8216 | extract<31:0>(v8239))
  t867 = -(v8351)
  t868 = (v8359 & 0x3ffffff)
  t869 = (extract<31:0>(v8382) & extract<31:0>(v8239))
  t870 = (v8384 | extract<31:0>(v8349))
  t871 = (v8392 | v8318)
  t872 = (v8326 - v8197)
  t873 = (extract<31:0>(v8416) - v8400)
  t874 = (v8424 + 0xf3d)
  t875 = extract<63:56>(v8521)
  t876 = extract<55:48>(v8521)
  t877 = extract<47:40>(v8521)
  t878 = extract<39:32>(v8521)
  t879 = (((0x1 | ((v7198 == 0) ? 0x1 : 0x0)) | (((v7377 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))) & 0xd1)
  t880 = zext<?>(v9221)
  t881 = extract<63:56>(v9294)
  t882 = extract<55:48>(v9294)
  t883 = extract<47:40>(v9294)
  t884 = extract<39:32>(v9294)
  t885 = extract<31:24>(v9294)
  t886 = extract<23:16>(v9294)
  t887 = extract<15:8>(v9294)
  t888 = extract<63:56>(v9330)
  t889 = extract<55:48>(v9330)
  t890 = extract<47:40>(v9330)
  t891 = extract<39:32>(v9330)
  t892 = extract<31:24>(v9330)
  t893 = extract<23:16>(v9330)
  t894 = extract<15:8>(v9330)
  t895 = (extract<31:0>(v9330) & 0x436e82)
  t896 = (v9356 - v9312)
  t897 = (extract<31:0>(v9378) | v9348)
  t898 = (v9312 - v9244)
  t899 = extract<63:56>(v9415)
  t900 = extract<55:48>(v9415)
  t901 = extract<47:40>(v9415)
  t902 = extract<39:32>(v9415)
  t903 = extract<31:24>(v9415)
  t904 = extract<23:16>(v9415)
  t905 = extract<15:8>(v9415)
  t906 = extract<63:56>(v8642)
  t907 = extract<55:48>(v8642)
  t908 = extract<47:40>(v8642)
  t909 = extract<39:32>(v8642)
  t910 = extract<31:24>(v8642)
  t911 = extract<23:16>(v8642)
  t912 = extract<15:8>(v8642)
  t913 = extract<63:56>(v9121)
  t914 = extract<55:48>(v9121)
  t915 = extract<47:40>(v9121)
  t916 = extract<39:32>(v9121)
  t917 = extract<31:24>(v9121)
  t918 = extract<23:16>(v9121)
  t919 = extract<15:8>(v9121)
  t920 = extract<63:56>(v9236)
  t921 = extract<55:48>(v9236)
  t922 = extract<47:40>(v9236)
  t923 = extract<39:32>(v9236)
  t924 = extract<31:24>(v9236)
  t925 = extract<23:16>(v9236)
  t926 = extract<15:8>(v9236)
  t927 = extract<31:0>(v9321)
  t928 = (v9461 + zext<?>(v9407))
  t929 = (v9464 - v9397)
  t930 = (v9473 + 0x61b741)
  t931 = extract<63:56>(v9641)
  t932 = extract<55:48>(v9641)
  t933 = extract<47:40>(v9641)
  t934 = extract<39:32>(v9641)
  t935 = extract<31:24>(v9641)
  t936 = extract<23:16>(v9641)
  t937 = extract<15:8>(v9641)
  t938 = extract<63:56>(v9763)
  t939 = extract<55:48>(v9763)
  t940 = extract<47:40>(v9763)
  t941 = extract<39:32>(v9763)
  t942 = extract<31:24>(v9763)
  t943 = extract<23:16>(v9763)
  t944 = extract<15:8>(v9763)
  t945 = extract<31:0>(v9801)
  t946 = (extract<31:0>(v9795) ^ extract<31:0>(v9824))
  t947 = (0x253b562b * v9831)
  t948 = extract<31:0>(v9861)
  t949 = (extract<31:0>(v9870) ^ extract<31:0>(v9884))
  t950 = (0xc5d5d64f * v9891)
  t951 = (v9899 ^ v9839)
  t952 = (v9904 ^ 0x34f35077)
  t953 = (v9904 ^ 0xbaaba493)
  t954 = (v9924 + 0x2554a776)
  t955 = (v9932 * extract<31:0>(v5399))
  t956 = extract<31:0>((v9915 + v9942))
  t957 = (v9946 + 0xabf5d3f7)
  t958 = ((extract<7:0>(v9904) ^ 0x13) + 0xcf)
  t959 = zext<?>(v9973)
  t960 = (v9974 & 0x1f)
  t961 = (0x635f259f * v9979)
  t962 = (0x921194bc + v10006)
  t963 = (v10013 + 0xcee6d3c4)
  t964 = (v9949 << (zext<?>(v9973) & 0x1f))
  t965 = (v9949 >> (zext<32>(extract<7:0>(v10022)) & 0x1f))
  t966 = (v10043 | v10033)
  t967 = extract<63:56>(v10081)
  t968 = extract<55:48>(v10081)
  t969 = extract<47:40>(v10081)
  t970 = extract<39:32>(v10081)
  t971 = extract<31:24>(v10081)
  t972 = extract<23:16>(v10081)
  t973 = extract<15:8>(v10081)
  t974 = extract<63:56>(v10215)
  t975 = extract<55:48>(v10215)
  t976 = extract<47:40>(v10215)
  t977 = extract<39:32>(v10215)
  t978 = extract<31:24>(v10215)
  t979 = extract<23:16>(v10215)
  t980 = extract<15:8>(v10215)
  t981 = (extract<31:0>(v10401) & 0x2ec41b)
  t982 = (v10394 - v9294)
  t983 = (extract<31:0>(v9321) + zext<?>(v10413))
  t984 = (v10394 - v10428)
  t985 = (v10419 - (v10403 + zext<?>(v10437)))
  t986 = extract<63:56>(v10347)
  t987 = extract<55:48>(v10347)
  t988 = extract<47:40>(v10347)
  t989 = extract<39:32>(v10347)
  t990 = extract<31:24>(v10347)
  t991 = extract<23:16>(v10347)
  t992 = extract<15:8>(v10347)
  t993 = (v10443 + 0x57620d)
  t994 = extract<63:56>(v10556)
  t995 = extract<55:48>(v10556)
  t996 = extract<47:40>(v10556)
  t997 = extract<39:32>(v10556)
  t998 = extract<31:24>(v10556)
  t999 = extract<23:16>(v10556)
  t1000 = extract<15:8>(v10556)
  t1001 = extract<31:0>(v10651)
  t1002 = extract<31:0>(v10697)
  t1003 = (((0x1 | ((v7377 == 0) ? 0x1 : 0x0)) | (((v7198 == 0) ? 0x1 : 0x0) | ((v7291 == 0) ? 0x1 : 0x0))) & v9211)
  t1004 = zext<?>(v10716)
  t1005 = extract<63:56>(v10754)
  t1006 = extract<55:48>(v10754)
  t1007 = extract<47:40>(v10754)
  t1008 = extract<39:32>(v10754)
  t1009 = extract<31:24>(v10754)
  t1010 = extract<23:16>(v10754)
  t1011 = extract<15:8>(v10754)
  t1012 = extract<63:56>(v10746)
  t1013 = extract<55:48>(v10746)
  t1014 = extract<47:40>(v10746)
  t1015 = extract<39:32>(v10746)
  t1016 = extract<31:24>(v10746)
  t1017 = extract<23:16>(v10746)
  t1018 = extract<15:8>(v10746)
  t1019 = (0xa109760b * extract<31:0>(v10835))
  t1020 = (v10837 + 0xcf2b519)
  t1021 = (v10842 + 0x50f0998f)
  t1022 = extract<63:56>(v10939)
  t1023 = extract<55:48>(v10939)
  t1024 = extract<47:40>(v10939)
  t1025 = extract<39:32>(v10939)
  t1026 = extract<31:24>(v10939)
  t1027 = extract<23:16>(v10939)
  t1028 = extract<15:8>(v10939)
  t1029 = extract<63:56>(v11180)
  t1030 = extract<55:48>(v11180)
  t1031 = extract<47:40>(v11180)
  t1032 = extract<39:32>(v11180)
  t1033 = extract<31:24>(v11180)
  t1034 = extract<23:16>(v11180)
  t1035 = extract<15:8>(v11180)
  t1036 = concat(v10763, v10764, v10765, v10766, v10767, v10768, v10769, v10770, v10774, v10775, v10776, v10777, v10778, v10779, v10780, v10781)
  t1037 = extract<63:56>(v11567)
  t1038 = extract<55:48>(v11567)
  t1039 = extract<47:40>(v11567)
  t1040 = extract<39:32>(v11567)
  t1041 = extract<31:24>(v11567)
  t1042 = extract<23:16>(v11567)
  t1043 = extract<15:8>(v11567)
  t1044 = extract<63:56>(v11575)
  t1045 = extract<55:48>(v11575)
  t1046 = extract<47:40>(v11575)
  t1047 = extract<39:32>(v11575)
  t1048 = extract<31:24>(v11575)
  t1049 = extract<23:16>(v11575)
  t1050 = extract<15:8>(v11575)
  t1051 = extract<63:56>(v11607)
  t1052 = extract<55:48>(v11607)
  t1053 = extract<47:40>(v11607)
  t1054 = extract<39:32>(v11607)
  t1055 = extract<31:24>(v11607)
  t1056 = extract<23:16>(v11607)
  t1057 = extract<15:8>(v11607)
  t1058 = extract<63:56>(v11605)
  t1059 = extract<55:48>(v11605)
  t1060 = extract<47:40>(v11605)
  t1061 = extract<39:32>(v11605)
  t1062 = extract<31:24>(v11605)
  t1063 = extract<23:16>(v11605)
  t1064 = extract<15:8>(v11605)
  t1065 = extract<63:56>(v11561)
  t1066 = extract<55:48>(v11561)
  t1067 = extract<47:40>(v11561)
  t1068 = extract<39:32>(v11561)
  t1069 = extract<31:24>(v11561)
  t1070 = extract<23:16>(v11561)
  t1071 = extract<15:8>(v11561)
  t1072 = extract<7:0>(v11788)
  t1073 = (0x2 * extract<7:0>(v11788))
  t1074 = (0x3 * extract<7:0>(v11788))
  t1075 = (0x4 * extract<7:0>(v11788))
  t1076 = (0x5 * extract<7:0>(v11788))
  t1077 = (0x6 * extract<7:0>(v11788))
  t1078 = (0x7 * extract<7:0>(v11788))
  t1079 = (0x8 * extract<7:0>(v11788))
  t1080 = (0x9 * extract<7:0>(v11788))
  t1081 = (0xa * extract<7:0>(v11788))
  t1082 = (0xb * extract<7:0>(v11788))
  t1083 = (0xc * extract<7:0>(v11788))
  t1084 = (0xd * extract<7:0>(v11788))
  t1085 = (0xe * extract<7:0>(v11788))
  t1086 = (0xf * extract<7:0>(v11788))
  t1087 = (0x10 * extract<7:0>(v11788))
  t1088 = (0x11 * extract<7:0>(v11788))
  t1089 = (0x12 * extract<7:0>(v11788))
  t1090 = (0x13 * extract<7:0>(v11788))
  t1091 = (0x14 * extract<7:0>(v11788))
  t1092 = (0x15 * extract<7:0>(v11788))
  t1093 = (0x16 * extract<7:0>(v11788))
  t1094 = (0x17 * extract<7:0>(v11788))
  t1095 = (0x18 * extract<7:0>(v11788))
  t1096 = (0x19 * extract<7:0>(v11788))
  t1097 = (0x1a * extract<7:0>(v11788))
  t1098 = (0x1b * extract<7:0>(v11788))
  t1099 = (0x1c * extract<7:0>(v11788))
  t1100 = (0x1d * extract<7:0>(v11788))
  t1101 = (0x1e * extract<7:0>(v11788))
  t1102 = (0x1f * extract<7:0>(v11788))
  t1103 = (0x20 * extract<7:0>(v11788))
  t1104 = (0x21 * extract<7:0>(v11788))
  t1105 = (0x22 * extract<7:0>(v11788))
  t1106 = (0x23 * extract<7:0>(v11788))
  t1107 = (0x24 * extract<7:0>(v11788))
  t1108 = (0x25 * extract<7:0>(v11788))
  t1109 = (0x26 * extract<7:0>(v11788))
  t1110 = (0x27 * extract<7:0>(v11788))
  t1111 = (0x28 * extract<7:0>(v11788))
  t1112 = (0x29 * extract<7:0>(v11788))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e2fc9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421f16d0: mov rbp, rsp
    rbp = v2770;

    // 0x1421f16da: mov r13, r12
    r13 = v2673;

    // 0x1421f16dd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421f16e8: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1421f16f0: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1421f176b: mov rcx, rax
    rcx = v2947;

    // 0x1421f176e: mov r10, rax
    r10 = v2947;

    // 0x1421f1771: sub rcx, r11
    rcx = t1;

    // 0x1421f1774: mov r14, rcx
    r14 = v2953;

    // 0x1421f177f: mov rax, rcx
    rax = v2972;

    // 0x1421f1782: mov r15, rcx
    r15 = v2972;

    // 0x1421f1785: imul rax, r14
    rax = v2961;

    // 0x1421f1789: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1421f1792: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1421f17aa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1421f17b9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1421f17c5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1421f17d4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1421f17e3: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1421f17eb: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1421f17f3: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1421f1802: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1421f1828: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1421f1837: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1421f184d: mov rcx, r14
    rcx = v2961;

    // 0x1421f1850: sub rcx, rax
    rcx = t2;

    // 0x1421f185d: add rdx, rcx
    rdx = t3;

    // 0x1421f1860: imul rdx, r15
    rdx = v3165;

    // 0x1421f1864: add rax, r11
    rax = t4;

    // 0x1421f1867: add rax, rdx
    rax = t5;

    // 0x1421f187f: mov rax, r11
    rax = v2807;

    // 0x1421f1882: neg rax
    rax = t6;

    // 0x1421f18a0: sub rax, rcx
    rax = t7;

    // 0x1421f18ad: add rcx, rax
    rcx = t8;

    // 0x1421f18b7: add rsi, rcx
    rsi = t9;

    // 0x1421f18c1: mov rax, r10
    rax = v2951;

    // 0x1421f18c4: sub rax, r8
    rax = t10;

    // 0x1421f18c7: mov rcx, r15
    rcx = v2976;

    // 0x1421f18ca: imul rcx, rax
    rcx = v3308;

    // 0x1421f1924: mov rcx, rax
    rcx = v3308;

    // 0x1421f1927: sub rcx, rdx
    rcx = t11;

    // 0x1421f1934: add rsi, rcx
    rsi = t12;

    // 0x1421f1937: imul rsi, r15
    rsi = v3435;

    // 0x1421f193b: add rdx, r8
    rdx = t13;

    // 0x1421f1945: add rdx, rsi
    rdx = t14;

    // 0x1421f1971: sub rax, rdx
    rax = t15;

    // 0x1421f197e: add rsi, rax
    rsi = t16;

    // 0x1421f1981: imul rsi, r15
    rsi = v3517;

    // 0x1421f1985: add rdx, r8
    rdx = t17;

    // 0x1421f1988: add rdx, rsi
    rdx = t18;

    // 0x1421f19b1: mov rsi, r14
    rsi = v2961;

    // 0x1421f19b4: sub rsi, rdx
    rsi = t19;

    // 0x1421f19c1: add r8, rsi
    r8 = t20;

    // 0x1421f19c4: imul r8, r15
    r8 = v3594;

    // 0x1421f19c8: add rdx, r11
    rdx = t21;

    // 0x1421f19cb: add rdx, r8
    rdx = t22;

    // 0x1421f19ea: mov rsi, r14
    rsi = v2961;

    // 0x1421f19ed: sub rsi, rdx
    rsi = t23;

    // 0x1421f19fa: add r8, rsi
    r8 = t24;

    // 0x1421f19fd: imul r8, r15
    r8 = v3664;

    // 0x1421f1a01: add rdx, r11
    rdx = t25;

    // 0x1421f1a04: add rdx, r8
    rdx = t26;

    // 0x1421f1a4a: mov rsi, r14
    rsi = v2961;

    // 0x1421f1a4d: sub rsi, rdx
    rsi = t27;

    // 0x1421f1a5a: add r8, rsi
    r8 = t28;

    // 0x1421f1a5d: imul r8, r15
    r8 = v3767;

    // 0x1421f1a61: add rdx, r11
    rdx = t29;

    // 0x1421f1a64: add rdx, r8
    rdx = t30;

    // 0x1421f1a86: mov rdx, r14
    rdx = v2961;

    // 0x1421f1a89: sub rdx, rcx
    rdx = t31;

    // 0x1421f1a96: add rsi, rdx
    rsi = t32;

    // 0x1421f1a9d: imul rsi, r15
    rsi = v3834;

    // 0x1421f1aa1: add rcx, r11
    rcx = t33;

    // 0x1421f1aa4: add rcx, rsi
    rcx = t34;

    // 0x1421f1ac3: mov rcx, r14
    rcx = v2961;

    // 0x1421f1ac6: sub rcx, r9
    rcx = t35;

    // 0x1421f1ad3: add rdx, rcx
    rdx = t36;

    // 0x1421f1ad6: imul rdx, r15
    rdx = v3915;

    // 0x1421f1ae1: add r9, r11
    r9 = t37;

    // 0x1421f1ae4: add r9, rdx
    r9 = t38;

    // 0x1421f1aeb: mov rcx, r11
    rcx = v2807;

    // 0x1421f1aee: sub rcx, rax
    rcx = t39;

    // 0x1421f1aff: mov rax, rdi
    rax = v2809;

    // 0x1421f1b09: add r11, rcx
    r11 = t40;

    // 0x1421f1b19: mov rbx, rdi
    rbx = v4007;

    // 0x1421f1b1c: xor rbx, r10
    rbx = v4009;

    // 0x1421f1b23: mov rsi, rbx
    rsi = v4020;

    // 0x1421f1b2e: mov r8, rbx
    r8 = v4020;

    // 0x1421f1b45: add rdx, r11
    rdx = t41;

    // 0x1421f1b52: mov r14, rdi
    r14 = v4007;

    // 0x1421f1b55: xor r14, r11
    r14 = v4078;

    // 0x1421f1b5c: mov rsi, r14
    rsi = v4089;

    // 0x1421f1b63: mov r15, r14
    r15 = v4089;

    // 0x1421f1b6d: shr r15, cl
    r15 = v4106;

    // 0x1421f1b81: mov r10, r8
    r10 = v4129;

    // 0x1421f1ba7: mov r15, rdi
    r15 = v4007;

    // 0x1421f1bb1: mov rbx, rdi
    rbx = v4007;

    // 0x1421f1bb4: xor rbx, r11
    rbx = v4182;

    // 0x1421f1bbb: mov rsi, rbx
    rsi = v4206;

    // 0x1421f1bc2: mov r14, rbx
    r14 = v4206;

    // 0x1421f1bde: mov rax, qword ptr [rbp - 0xa0]
    rax = v3714;

    // 0x1421f1c26: mov r9, r15
    r9 = v4184;

    // 0x1421f1c29: xor r9, r8
    r9 = v4334;

    // 0x1421f1c30: mov rsi, r9
    rsi = v4345;

    // 0x1421f1c37: mov r11, r9
    r11 = v4345;

    // 0x1421f1c41: shr r11, cl
    r11 = v4362;

    // 0x1421f1c84: mov r12, r10
    r12 = v4452;

    // 0x1421f1c8e: mov rcx, r12
    rcx = v4458;

    // 0x1421f1c91: sub rcx, rdx
    rcx = v4466;

    // 0x1421f1c94: mov rsi, rcx
    rsi = v4468;

    // 0x1421f1c97: imul rsi, qword ptr [rbp - 0x28]
    rsi = v4476;

    // 0x1421f1ca6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2809;

    // 0x1421f1cad: add r8, qword ptr [rbp - 0x20]
    r8 = t42;

    // 0x1421f1cb1: sub r8, rdx
    r8 = v4493;

    // 0x1421f1cb4: sub r8, rsi
    r8 = t43;

    // 0x1421f1cc1: add r9, r8
    r9 = t44;

    // 0x1421f1cc4: add rdx, rax
    rdx = v4456;

    // 0x1421f1ccd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2858;

    // 0x1421f1cd5: add rdx, r9
    rdx = v4535;

    // 0x1421f1cd8: sub rcx, r9
    rcx = v4543;

    // 0x1421f1ce0: mov rax, qword ptr [rbp - 0x18]
    rax = v3547;

    // 0x1421f1ced: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2934;

    // 0x1421f1d07: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2961;

    // 0x1421f1d0b: sub rdx, rax
    rdx = t45;

    // 0x1421f1d18: add rcx, rdx
    rcx = t46;

    // 0x1421f1d1b: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4651;

    // 0x1421f1d20: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2807;

    // 0x1421f1d27: add rax, r15
    rax = t47;

    // 0x1421f1d2a: add rax, rcx
    rax = t48;

    // 0x1421f1d49: sub r15, r10
    r15 = t49;

    // 0x1421f1d4c: add rax, r15
    rax = t50;

    // 0x1421f1d59: add rcx, rax
    rcx = t51;

    // 0x1421f1d79: imul r14, qword ptr [rbp - 0x48]
    r14 = t52;

    // 0x1421f1d85: mov ecx, r14d
    rcx = t53;

    // 0x1421f1d88: and ecx, 0x7ffffc
    rcx = t54;

    // 0x1421f1d94: lea ecx, [rax + r14]
    rcx = t55;

    // 0x1421f1d98: and ecx, ebx
    rcx = t56;

    // 0x1421f1d9a: mov r11, rax
    r11 = v4741;

    // 0x1421f1dab: mov r9, r14
    r9 = v4756;

    // 0x1421f1dae: shr r9, 0x17
    r9 = t57;

    // 0x1421f1db2: mov edx, r9d
    rdx = t58;

    // 0x1421f1db5: and edx, ebx
    rdx = t59;

    // 0x1421f1dbf: seta sil
    rsi = t60;

    // 0x1421f1dc3: lea r8d, [rsi + r9]
    r8 = t61;

    // 0x1421f1dc7: add r11d, r8d
    r11 = t62;

    // 0x1421f1dca: mov r13d, r11d
    r13 = t62;

    // 0x1421f1dcd: shl r11, 0x17
    r11 = t63;

    // 0x1421f1dd1: or rcx, r11
    rcx = t64;

    // 0x1421f1dd4: and r13d, ebx
    r13 = t65;

    // 0x1421f1ddb: mov r11, r14
    r11 = v4756;

    // 0x1421f1dde: shr r11, 0x2e
    r11 = t66;

    // 0x1421f1de2: add eax, r11d
    rax = t67;

    // 0x1421f1dea: seta dl
    rdx = t68;

    // 0x1421f1df7: sete r10b
    r10 = t69;

    // 0x1421f1dfb: and r10d, esi
    r10 = t70;

    // 0x1421f1dfe: or r10d, edx
    r10 = t71;

    // 0x1421f1e01: add r10d, eax
    r10 = t72;

    // 0x1421f1e04: shl r10, 0x2e
    r10 = t73;

    // 0x1421f1e12: and rcx, rax
    rcx = t74;

    // 0x1421f1e1c: sub rcx, r13
    rcx = t75;

    // 0x1421f1e1f: add rcx, r10
    rcx = t76;

    // 0x1421f1e2f: add rdx, r15
    rdx = t77;

    // 0x1421f1e3c: add rax, rdx
    rax = t78;

    // 0x1421f1e4c: mov r10, rdi
    r10 = v4484;

    // 0x1421f1e4f: mov r8, qword ptr [rbp - 0x20]
    r8 = v3958;

    // 0x1421f1e53: add rdx, r8
    rdx = t79;

    // 0x1421f1e60: add rsi, rdx
    rsi = t80;

    // 0x1421f1e6b: sub r12, rsi
    r12 = v4458;

    // 0x1421f1e6e: imul r12, qword ptr [rbp - 0x28]
    r12 = v5088;

    // 0x1421f1e77: lea rdi, [rsi + rdx]
    rdi = v5100;

    // 0x1421f1e7e: add r12, rsi
    r12 = v5096;

    // 0x1421f1e9b: mov rdx, r8
    rdx = v5064;

    // 0x1421f1e9e: sub rdx, r12
    rdx = t81;

    // 0x1421f1ea1: add r10, rdx
    r10 = t82;

    // 0x1421f1ea4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2934;

    // 0x1421f1eb8: mov r13, qword ptr [rbp - 0x10]
    r13 = v2858;

    // 0x1421f1ec0: add rdi, r10
    rdi = v5104;

    // 0x1421f1ec7: lea r15d, [rcx + r14]
    r15 = t83;

    // 0x1421f1ecb: and r15d, ebx
    r15 = t84;

    // 0x1421f1ece: mov rax, rcx
    rax = v5169;

    // 0x1421f1ede: seta dl
    rdx = t85;

    // 0x1421f1ee1: add eax, edx
    rax = t86;

    // 0x1421f1ee3: add r9d, eax
    r9 = t87;

    // 0x1421f1ee6: and ebx, r9d
    rbx = t88;

    // 0x1421f1ee9: shl r9, 0x17
    r9 = t89;

    // 0x1421f1eed: or r15, r9
    r15 = t90;

    // 0x1421f1ef4: add ecx, r11d
    rcx = t91;

    // 0x1421f1efc: seta sil
    rsi = t92;

    // 0x1421f1f07: sete dil
    rdi = t93;

    // 0x1421f1f0b: and edi, edx
    rdi = t94;

    // 0x1421f1f0d: or edi, esi
    rdi = t95;

    // 0x1421f1f0f: add edi, ecx
    rdi = t96;

    // 0x1421f1f1b: and r15, rax
    r15 = t97;

    // 0x1421f1f26: add r10, rax
    r10 = v5358;

    // 0x1421f1f29: sub r15, r10
    r15 = t98;

    // 0x1421f1f2c: shl rdi, 0x2e
    rdi = t99;

    // 0x1421f1f30: add r15, rdi
    r15 = t100;

    // 0x1421f1f3d: imul rcx, qword ptr [rbp - 0x108]
    rcx = t101;

    // 0x1421f1f48: and edi, ecx
    rdi = t102;

    // 0x1421f1f4a: lea eax, [r8 + rcx]
    rax = t103;

    // 0x1421f1f4e: mov r11, rcx
    r11 = v5399;

    // 0x1421f1f55: mov ebx, eax
    rbx = t103;

    // 0x1421f1f57: sub eax, edi
    rax = t104;

    // 0x1421f1f59: sub eax, edi
    rax = t105;

    // 0x1421f1f65: and ebx, edx
    rbx = t106;

    // 0x1421f1f67: and eax, edx
    rax = t107;

    // 0x1421f1f69: mov r12, qword ptr [rbp - 0x50]
    r12 = v2934;

    // 0x1421f1f71: mov r10, qword ptr [rbp - 0x30]
    r10 = v2809;

    // 0x1421f1f81: mov r9, r10
    r9 = v5482;

    // 0x1421f1f9a: mov r10d, r11d
    r10 = t108;

    // 0x1421f1f9d: shr r10d, 0x14
    r10 = t109;

    // 0x1421f1fa1: shr edi, 0x13
    rdi = t110;

    // 0x1421f1fa6: adc di, 0
    rdi = t111;

    // 0x1421f1fac: adc r10w, r8w
    r10 = t112;

    // 0x1421f1fb0: sub r10d, edi
    r10 = t113;

    // 0x1421f1fb5: shl r10d, 0x14
    r10 = t114;

    // 0x1421f1fb9: sub eax, esi
    rax = t115;

    // 0x1421f1fbb: lea r13d, [rax + r10]
    r13 = t116;

    // 0x1421f1fbf: add r13d, 0xa2053f50
    r13 = t117;

    // 0x1421f1fd0: mov rcx, r9
    rcx = v5495;

    // 0x1421f1fd6: add rdi, qword ptr [rbp - 0x20]
    rdi = t118;

    // 0x1421f1fe4: imul rax, qword ptr [rbp - 0x48]
    rax = t119;

    // 0x1421f1ff3: mov r10, rax
    r10 = v5649;

    // 0x1421f1ff6: mov r11, rax
    r11 = v5649;

    // 0x1421f1ff9: xor r10, rdx
    r10 = t120;

    // 0x1421f1ffc: imul r10, rdx
    r10 = t121;

    // 0x1421f2000: mov rax, r10
    rax = v5666;

    // 0x1421f2003: shr rax, 0x3c
    rax = t122;

    // 0x1421f201b: mov r8, r10
    r8 = v5666;

    // 0x1421f2021: shr r8, cl
    r8 = v5699;

    // 0x1421f2024: mov ecx, eax
    rcx = t123;

    // 0x1421f2026: shr r8, cl
    r8 = t124;

    // 0x1421f2033: add rbx, rdi
    rbx = t125;

    // 0x1421f2036: xor r8, r10
    r8 = t126;

    // 0x1421f2039: imul r8, rdx
    r8 = t127;

    // 0x1421f2047: mov rdi, r11
    rdi = v5657;

    // 0x1421f204a: xor rdi, rdx
    rdi = t128;

    // 0x1421f204d: imul rdi, rdx
    rdi = t129;

    // 0x1421f2051: mov rax, rdi
    rax = v5752;

    // 0x1421f2054: shr rax, 0x3c
    rax = t130;

    // 0x1421f2058: mov r10, rdi
    r10 = v5752;

    // 0x1421f205e: shr r10, cl
    r10 = v5765;

    // 0x1421f2061: mov ecx, eax
    rcx = t131;

    // 0x1421f2063: shr r10, cl
    r10 = t132;

    // 0x1421f2066: xor r10, rdi
    r10 = t133;

    // 0x1421f2069: imul r10, rdx
    r10 = t134;

    // 0x1421f2083: xor r8, r10
    r8 = t135;

    // 0x1421f2096: sete r13b
    r13 = t136;

    // 0x1421f20ab: mov r8, r11
    r8 = v5657;

    // 0x1421f20ae: mov rdi, r11
    rdi = v5657;

    // 0x1421f20b8: xor r8, rdx
    r8 = t137;

    // 0x1421f20bb: imul r8, rdx
    r8 = t138;

    // 0x1421f20bf: mov rax, r8
    rax = v5881;

    // 0x1421f20c2: shr rax, 0x3c
    rax = t139;

    // 0x1421f20c6: mov r11, r8
    r11 = v5881;

    // 0x1421f20d0: shr r11, cl
    r11 = v5894;

    // 0x1421f20d3: mov ecx, eax
    rcx = t140;

    // 0x1421f20d5: shr r11, cl
    r11 = t141;

    // 0x1421f20d8: xor r11, r8
    r11 = t142;

    // 0x1421f20db: imul r11, rdx
    r11 = t143;

    // 0x1421f20df: xor r11, r10
    r11 = t144;

    // 0x1421f20f8: sete dl
    rdx = t145;

    // 0x1421f210b: xor rdi, r9
    rdi = t146;

    // 0x1421f210e: imul rdi, r9
    rdi = t147;

    // 0x1421f2112: mov rax, rdi
    rax = v5986;

    // 0x1421f2115: shr rax, 0x3c
    rax = t148;

    // 0x1421f2119: mov r11, rdi
    r11 = v5986;

    // 0x1421f211f: shr r11, cl
    r11 = v5999;

    // 0x1421f2122: mov ecx, eax
    rcx = t149;

    // 0x1421f2124: shr r11, cl
    r11 = t150;

    // 0x1421f2127: mov rax, qword ptr [rbp - 0x80]
    rax = v5797;

    // 0x1421f2132: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5177;

    // 0x1421f213a: xor r11, rdi
    r11 = t151;

    // 0x1421f213d: imul r11, r9
    r11 = t152;

    // 0x1421f2141: and edx, r13d
    rdx = t153;

    // 0x1421f214a: xor r11, r10
    r11 = t154;

    // 0x1421f215f: sete al
    rax = t155;

    // 0x1421f2165: mov ecx, edx
    rcx = t153;

    // 0x1421f2167: and ecx, eax
    rcx = t156;

    // 0x1421f2169: imul rbx, rcx
    rbx = t157;

    // 0x1421f216d: add rbx, r12
    rbx = t158;

    // 0x1421f2170: mov r10, qword ptr [rbp - 0x50]
    r10 = v2934;

    // 0x1421f219f: mov r12, qword ptr [rbp - 0x30]
    r12 = v2809;

    // 0x1421f21b0: mov r9, qword ptr [rbp - 0x60]
    r9 = v3034;

    // 0x1421f21bd: mov rsi, rdx
    rsi = v6179;

    // 0x1421f21c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2828;

    // 0x1421f21c4: or rdx, qword ptr [rbp - 0x10]
    rdx = v2858;

    // 0x1421f21d9: add rsi, qword ptr [rbp - 0x20]
    rsi = t159;

    // 0x1421f21e7: add rdi, rsi
    rdi = t160;

    // 0x1421f21ea: imul rdi, rcx
    rdi = t161;

    // 0x1421f21f8: sub rax, rdx
    rax = v6243;

    // 0x1421f21fb: add rax, rdi
    rax = t162;

    // 0x1421f2201: add r8, rdx
    r8 = v6267;

    // 0x1421f2208: add r8, rax
    r8 = v6275;

    // 0x1421f221f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2807;

    // 0x1421f2226: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3047;

    // 0x1421f222d: sub rcx, rsi
    rcx = t163;

    // 0x1421f2230: add rcx, rax
    rcx = t164;

    // 0x1421f2240: sub rcx, rax
    rcx = t165;

    // 0x1421f224d: add rdx, rcx
    rdx = t166;

    // 0x1421f2264: add rcx, rdx
    rcx = v6372;

    // 0x1421f2278: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4007;

    // 0x1421f227f: xor rcx, rdx
    rcx = v6403;

    // 0x1421f2286: mov rax, rcx
    rax = v6414;

    // 0x1421f228d: mov rsi, rcx
    rsi = v6414;

    // 0x1421f2290: mov rdi, rcx
    rdi = v6414;

    // 0x1421f22ac: mov r10, rsi
    r10 = v6460;

    // 0x1421f22c0: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3021;

    // 0x1421f22c7: mov rsi, r15
    rsi = v6482;

    // 0x1421f22ca: xor rsi, r8
    rsi = t167;

    // 0x1421f22cd: imul rsi, r8
    rsi = t168;

    // 0x1421f22d1: mov rdx, rsi
    rdx = v6493;

    // 0x1421f22d4: shr rdx, 0x3c
    rdx = t169;

    // 0x1421f22df: mov rdi, rsi
    rdi = v6493;

    // 0x1421f22e4: shr rdi, cl
    rdi = t170;

    // 0x1421f22e7: mov ecx, edx
    rcx = t171;

    // 0x1421f22e9: shr rdi, cl
    rdi = t172;

    // 0x1421f22ec: xor rdi, rsi
    rdi = t173;

    // 0x1421f22f9: mov r11, r15
    r11 = v6482;

    // 0x1421f22fc: xor r11, r9
    r11 = t174;

    // 0x1421f22ff: imul r11, r9
    r11 = t175;

    // 0x1421f2303: mov rdx, r11
    rdx = v6562;

    // 0x1421f2306: shr rdx, 0x3c
    rdx = t176;

    // 0x1421f230a: mov rsi, r11
    rsi = v6562;

    // 0x1421f230f: shr rsi, cl
    rsi = t177;

    // 0x1421f2312: mov ecx, edx
    rcx = t178;

    // 0x1421f2314: shr rsi, cl
    rsi = t179;

    // 0x1421f2317: imul rdi, r8
    rdi = t180;

    // 0x1421f231b: xor rsi, r11
    rsi = t181;

    // 0x1421f231e: imul rsi, r9
    rsi = t182;

    // 0x1421f2322: xor rdi, rsi
    rdi = t183;

    // 0x1421f232f: mov r9, r15
    r9 = v6482;

    // 0x1421f2332: xor r9, r8
    r9 = t184;

    // 0x1421f2335: imul r9, r8
    r9 = t185;

    // 0x1421f2339: mov rdx, r9
    rdx = v6629;

    // 0x1421f233c: shr rdx, 0x3c
    rdx = t186;

    // 0x1421f2340: mov r11, r9
    r11 = v6629;

    // 0x1421f2345: shr r11, cl
    r11 = t187;

    // 0x1421f2348: mov ecx, edx
    rcx = t188;

    // 0x1421f234a: shr r11, cl
    r11 = t189;

    // 0x1421f2357: xor rcx, rdi
    rcx = t190;

    // 0x1421f235a: xor r11, r9
    r11 = t191;

    // 0x1421f235d: imul r11, r8
    r11 = t192;

    // 0x1421f2361: xor r11, rsi
    r11 = t193;

    // 0x1421f236e: xor rdx, r11
    rdx = t194;

    // 0x1421f2389: mov r10, qword ptr [rbp - 0x28]
    r10 = v2888;

    // 0x1421f23a1: sub r9, rdi
    r9 = v6735;

    // 0x1421f23a4: imul r9, r8
    r9 = v6737;

    // 0x1421f23a8: or rdx, rcx
    rdx = t195;

    // 0x1421f23ab: sete bl
    rbx = t196;

    // 0x1421f23b8: mov r11, r15
    r11 = v6482;

    // 0x1421f23bb: xor r11, r8
    r11 = t197;

    // 0x1421f23be: imul r11, r8
    r11 = t198;

    // 0x1421f23c2: mov rdx, r11
    rdx = v6769;

    // 0x1421f23c5: shr rdx, 0x3c
    rdx = t199;

    // 0x1421f23c9: mov r14, r11
    r14 = v6769;

    // 0x1421f23ce: shr r14, cl
    r14 = t200;

    // 0x1421f23d1: mov ecx, edx
    rcx = t201;

    // 0x1421f23d3: shr r14, cl
    r14 = t202;

    // 0x1421f23d6: xor r14, r11
    r14 = t203;

    // 0x1421f23d9: imul r14, r8
    r14 = t204;

    // 0x1421f23dd: mov r8, r10
    r8 = v6715;

    // 0x1421f23e0: and r8b, bl
    r8 = t205;

    // 0x1421f23e3: xor r14, rsi
    r14 = t206;

    // 0x1421f23f8: sete dl
    rdx = t207;

    // 0x1421f23fb: movzx ecx, r8b
    rcx = t208;

    // 0x1421f23ff: and edx, ecx
    rdx = t209;

    // 0x1421f2401: mov r10, rdx
    r10 = v6849;

    // 0x1421f2412: mov r11, r15
    r11 = v6482;

    // 0x1421f2415: xor r11, r8
    r11 = t210;

    // 0x1421f2418: imul r11, r8
    r11 = t211;

    // 0x1421f241c: mov rdx, r11
    rdx = v6880;

    // 0x1421f241f: shr rdx, 0x3c
    rdx = t212;

    // 0x1421f2423: mov rbx, r11
    rbx = v6880;

    // 0x1421f2428: shr rbx, cl
    rbx = t213;

    // 0x1421f242b: mov ecx, edx
    rcx = t214;

    // 0x1421f242d: shr rbx, cl
    rbx = t215;

    // 0x1421f2430: xor rbx, r11
    rbx = t216;

    // 0x1421f2433: imul rbx, r8
    rbx = t217;

    // 0x1421f2437: xor rbx, rsi
    rbx = t218;

    // 0x1421f2441: add r9, rdi
    r9 = v6745;

    // 0x1421f2444: mov rax, rbx
    rax = v6925;

    // 0x1421f2447: sub rax, r9
    rax = t219;

    // 0x1421f2454: add r13, rax
    r13 = t220;

    // 0x1421f2457: imul r13, r10
    r13 = t221;

    // 0x1421f245b: add r13, r9
    r13 = t222;

    // 0x1421f2468: mov rsi, r15
    rsi = v6482;

    // 0x1421f246b: xor rsi, r9
    rsi = t223;

    // 0x1421f246e: imul rsi, r9
    rsi = t224;

    // 0x1421f2472: mov rdx, rsi
    rdx = v6994;

    // 0x1421f2475: shr rdx, 0x3c
    rdx = t225;

    // 0x1421f2480: mov rdi, rsi
    rdi = v6994;

    // 0x1421f2485: shr rdi, cl
    rdi = t226;

    // 0x1421f2488: mov ecx, edx
    rcx = t227;

    // 0x1421f248a: shr rdi, cl
    rdi = t228;

    // 0x1421f248d: xor rdi, rsi
    rdi = t229;

    // 0x1421f249a: mov rbx, r15
    rbx = v6482;

    // 0x1421f249d: xor rbx, r11
    rbx = t230;

    // 0x1421f24a0: imul rbx, r11
    rbx = t231;

    // 0x1421f24a4: mov rdx, rbx
    rdx = v7063;

    // 0x1421f24a7: shr rdx, 0x3c
    rdx = t232;

    // 0x1421f24ab: mov rsi, rbx
    rsi = v7063;

    // 0x1421f24b0: shr rsi, cl
    rsi = t233;

    // 0x1421f24b3: mov ecx, edx
    rcx = t234;

    // 0x1421f24b5: shr rsi, cl
    rsi = t235;

    // 0x1421f24b8: imul rdi, r9
    rdi = t236;

    // 0x1421f24bc: xor rsi, rbx
    rsi = t237;

    // 0x1421f24bf: imul rsi, r11
    rsi = t238;

    // 0x1421f24c3: mov rdx, r12
    rdx = v6150;

    // 0x1421f24d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2858;

    // 0x1421f24e1: sub rdx, r13
    rdx = t239;

    // 0x1421f24f3: xor rdi, rsi
    rdi = t240;

    // 0x1421f2505: sete bl
    rbx = t241;

    // 0x1421f2519: mov r11, r15
    r11 = v6482;

    // 0x1421f251c: xor r11, rdi
    r11 = t242;

    // 0x1421f251f: imul r11, rdi
    r11 = t243;

    // 0x1421f2523: mov rdx, r11
    rdx = v7217;

    // 0x1421f2526: shr rdx, 0x3c
    rdx = t244;

    // 0x1421f252a: mov r14, r11
    r14 = v7217;

    // 0x1421f252f: shr r14, cl
    r14 = t245;

    // 0x1421f2532: mov ecx, edx
    rcx = t246;

    // 0x1421f2534: shr r14, cl
    r14 = t247;

    // 0x1421f253a: xor r14, r11
    r14 = t248;

    // 0x1421f253d: imul r14, rdi
    r14 = t249;

    // 0x1421f2541: xor r14, rsi
    r14 = t250;

    // 0x1421f2553: sete dil
    rdi = t251;

    // 0x1421f2565: mov r14, r15
    r14 = v6482;

    // 0x1421f2568: xor r14, r11
    r14 = t252;

    // 0x1421f256b: imul r14, r11
    r14 = t253;

    // 0x1421f256f: mov rdx, r14
    rdx = v7310;

    // 0x1421f2572: shr rdx, 0x3c
    rdx = t254;

    // 0x1421f2576: mov r12, r14
    r12 = v7310;

    // 0x1421f257b: shr r12, cl
    r12 = t255;

    // 0x1421f257e: mov ecx, edx
    rcx = t256;

    // 0x1421f2580: shr r12, cl
    r12 = t257;

    // 0x1421f2583: xor r12, r14
    r12 = t258;

    // 0x1421f2586: imul r12, r11
    r12 = t259;

    // 0x1421f258a: xor r12, rsi
    r12 = t260;

    // 0x1421f259d: sete r10b
    r10 = t261;

    // 0x1421f25af: mov r14, r15
    r14 = v6482;

    // 0x1421f25b2: xor r14, r11
    r14 = t262;

    // 0x1421f25b5: imul r14, r11
    r14 = t263;

    // 0x1421f25b9: mov rdx, r14
    rdx = v7396;

    // 0x1421f25bc: shr rdx, 0x3c
    rdx = t264;

    // 0x1421f25c0: mov r12, r14
    r12 = v7396;

    // 0x1421f25c5: shr r12, cl
    r12 = t265;

    // 0x1421f25c8: mov ecx, edx
    rcx = t266;

    // 0x1421f25ca: shr r12, cl
    r12 = t267;

    // 0x1421f25cd: mov rdx, r10
    rdx = v7379;

    // 0x1421f25d0: and edx, edi
    rdx = t268;

    // 0x1421f25db: xor r12, r14
    r12 = t269;

    // 0x1421f25de: imul r12, r11
    r12 = t270;

    // 0x1421f25e2: xor r12, rsi
    r12 = t271;

    // 0x1421f25ec: mov rsi, r12
    rsi = v7469;

    // 0x1421f25ef: sub rsi, r13
    rsi = t272;

    // 0x1421f25f2: mov r15, qword ptr [rbp - 0x78]
    r15 = v7161;

    // 0x1421f25f6: sub rsi, r15
    rsi = v7489;

    // 0x1421f2603: mov r14, qword ptr [rbp - 0x18]
    r14 = v4741;

    // 0x1421f2607: mov r11, r14
    r11 = v7509;

    // 0x1421f2611: mov rax, r11
    rax = v7520;

    // 0x1421f2618: mov rbx, r11
    rbx = v7520;

    // 0x1421f2622: shr rbx, cl
    rbx = v7533;

    // 0x1421f2634: add r9, rsi
    r9 = t273;

    // 0x1421f2648: mov rax, r14
    rax = v7574;

    // 0x1421f264f: mov r12, r14
    r12 = v7574;

    // 0x1421f2655: shr r12, cl
    r12 = v7587;

    // 0x1421f266f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2934;

    // 0x1421f267d: add rcx, r13
    rcx = v6975;

    // 0x1421f268e: sub rsi, rcx
    rsi = t274;

    // 0x1421f26c1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4741;

    // 0x1421f26c5: mov r11, rdx
    r11 = v7717;

    // 0x1421f26cf: mov rax, r11
    rax = v7728;

    // 0x1421f26d6: mov r14, r11
    r14 = v7728;

    // 0x1421f26df: shr r14, cl
    r14 = v7741;

    // 0x1421f2717: mov rax, rdx
    rax = v7806;

    // 0x1421f271e: mov r11, rdx
    r11 = v7806;

    // 0x1421f2724: shr r11, cl
    r11 = v7819;

    // 0x1421f2765: mov r14, qword ptr [rbp - 0x98]
    r14 = v5657;

    // 0x1421f276c: xor r14, r11
    r14 = t275;

    // 0x1421f276f: imul r14, r11
    r14 = t276;

    // 0x1421f2773: mov rax, r14
    rax = v7914;

    // 0x1421f2776: shr rax, 0x3c
    rax = t277;

    // 0x1421f277a: mov r10, r14
    r10 = v7914;

    // 0x1421f2780: shr r10, cl
    r10 = v7927;

    // 0x1421f2783: mov ecx, eax
    rcx = t278;

    // 0x1421f2785: shr r10, cl
    r10 = t279;

    // 0x1421f278e: mov rdi, rax
    rdi = v7950;

    // 0x1421f2791: xor r10, r14
    r10 = t280;

    // 0x1421f2794: imul r10, r11
    r10 = t281;

    // 0x1421f2798: xor r10, qword ptr [rbp - 0xb8]
    r10 = t282;

    // 0x1421f27a6: mov rax, r10
    rax = v7970;

    // 0x1421f27a9: sub rax, r13
    rax = t283;

    // 0x1421f27ac: sub rax, qword ptr [rbp - 0x78]
    rax = v7990;

    // 0x1421f27b0: sub rax, r9
    rax = v7998;

    // 0x1421f27b3: sub rax, rsi
    rax = v8006;

    // 0x1421f27c0: add rcx, rax
    rcx = t284;

    // 0x1421f27c3: mov r13, qword ptr [rbp - 0x10]
    r13 = v7646;

    // 0x1421f27c7: add r13, qword ptr [rbp - 0x110]
    r13 = t285;

    // 0x1421f27ce: add r13, rsi
    r13 = v8034;

    // 0x1421f27d5: mov r12, rdi
    r12 = v7957;

    // 0x1421f27e6: add r13, rax
    r13 = t286;

    // 0x1421f27e9: add r13, rcx
    r13 = v8069;

    // 0x1421f27f6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3021;

    // 0x1421f27fd: mov ebx, r15d
    rbx = t287;

    // 0x1421f2800: and ebx, r14d
    rbx = t288;

    // 0x1421f2809: mov eax, r15d
    rax = t289;

    // 0x1421f280c: and eax, r8d
    rax = t290;

    // 0x1421f280f: add eax, eax
    rax = t291;

    // 0x1421f2811: add r8d, r15d
    r8 = t292;

    // 0x1421f2814: and r8d, r14d
    r8 = t293;

    // 0x1421f2817: neg eax
    rax = t294;

    // 0x1421f2819: add eax, r15d
    rax = t295;

    // 0x1421f281c: add eax, 0x168b511
    rax = t296;

    // 0x1421f2821: and eax, r14d
    rax = t297;

    // 0x1421f2824: mov rcx, r15
    rcx = v8098;

    // 0x1421f2827: shr rcx, 0x1a
    rcx = t298;

    // 0x1421f282b: mov edx, ecx
    rdx = t299;

    // 0x1421f282d: and edx, r14d
    rdx = t300;

    // 0x1421f2830: mov rsi, r15
    rsi = v8098;

    // 0x1421f2833: mov r9, r15
    r9 = v8098;

    // 0x1421f2836: shr rsi, 0x19
    rsi = t301;

    // 0x1421f283a: and esi, 0x31d0a78
    rsi = t302;

    // 0x1421f2845: seta dil
    rdi = t303;

    // 0x1421f284c: adc ecx, 0x18e853c
    rcx = t304;

    // 0x1421f2852: mov r8d, ecx
    r8 = t304;

    // 0x1421f2855: sub r8d, esi
    r8 = t305;

    // 0x1421f2858: sub r8d, edi
    r8 = t306;

    // 0x1421f285b: mov ebx, r8d
    rbx = t306;

    // 0x1421f285e: shl r8, 0x1a
    r8 = t307;

    // 0x1421f2862: or rax, r8
    rax = t308;

    // 0x1421f2865: and ebx, r14d
    rbx = t309;

    // 0x1421f2868: mov r8, r15
    r8 = v8098;

    // 0x1421f286b: shr r8, 0x34
    r8 = t310;

    // 0x1421f286f: shr r9, 0x33
    r9 = t311;

    // 0x1421f2873: and r9d, 0xe7a
    r9 = t312;

    // 0x1421f287a: and ecx, r14d
    rcx = t313;

    // 0x1421f2882: seta r10b
    r10 = t314;

    // 0x1421f2886: or esi, edi
    rsi = t315;

    // 0x1421f2888: neg esi
    rsi = t316;

    // 0x1421f2892: sete bl
    rbx = t317;

    // 0x1421f2895: and ebx, edi
    rbx = t318;

    // 0x1421f2897: or ebx, r10d
    rbx = t319;

    // 0x1421f289a: or ebx, r9d
    rbx = t320;

    // 0x1421f289f: adc r8w, 0
    r8 = t321;

    // 0x1421f28a4: sub r8d, ebx
    r8 = t322;

    // 0x1421f28a7: add r8d, 0xf3d
    r8 = t323;

    // 0x1421f28ae: shl r8, 0x34
    r8 = t324;

    // 0x1421f28bc: and rax, rcx
    rax = t325;

    // 0x1421f28bf: or rax, r8
    rax = t326;

    // 0x1421f28cf: or r9, qword ptr [rbp - 0x58]
    r9 = v2828;

    // 0x1421f28d3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7440;

    // 0x1421f28da: or rcx, qword ptr [rbp - 0x20]
    rcx = v7148;

    // 0x1421f28e2: or rcx, r9
    rcx = v8485;

    // 0x1421f28e5: mov r13, qword ptr [rbp - 0x28]
    r13 = v6849;

    // 0x1421f28e9: or rcx, r13
    rcx = v8519;

    // 0x1421f28f0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2982;

    // 0x1421f28f4: sub rdx, rax
    rdx = t327;

    // 0x1421f28f7: imul rcx, rdx
    rcx = t328;

    // 0x1421f28fb: sub rdx, rcx
    rdx = t329;

    // 0x1421f28fe: mov rsi, rdx
    rsi = v8553;

    // 0x1421f290b: add rdx, rsi
    rdx = t330;

    // 0x1421f291c: sub rsi, rax
    rsi = t331;

    // 0x1421f291f: add rax, rcx
    rax = t332;

    // 0x1421f2922: sub rsi, rcx
    rsi = t333;

    // 0x1421f2925: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7675;

    // 0x1421f2930: add rax, rdx
    rax = v8590;

    // 0x1421f2933: sub rsi, rdx
    rsi = v8598;

    // 0x1421f2940: add r11, rsi
    r11 = t334;

    // 0x1421f2947: add r11, rax
    r11 = v8612;

    // 0x1421f294a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3073;

    // 0x1421f2951: mov rdi, rsi
    rdi = v8650;

    // 0x1421f2962: mov rax, rdi
    rax = v8654;

    // 0x1421f2968: mov r8, rax
    r8 = v8665;

    // 0x1421f2988: mov rax, rdi
    rax = v8684;

    // 0x1421f298e: mov rsi, rax
    rsi = v8695;

    // 0x1421f299c: add rsi, r8
    rsi = v8670;

    // 0x1421f29c8: mov rdi, rsi
    rdi = v8714;

    // 0x1421f29d5: mov rax, rsi
    rax = v8714;

    // 0x1421f2a06: mov rcx, rsi
    rcx = v8714;

    // 0x1421f2a67: mov rax, r9
    rax = v8485;

    // 0x1421f2a6a: or rax, r15
    rax = v8606;

    // 0x1421f2a6d: or rax, qword ptr [rbp - 0x58]
    rax = v8494;

    // 0x1421f2a71: or rax, r13
    rax = v8519;

    // 0x1421f2a74: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7957;

    // 0x1421f2a78: or rax, rsi
    rax = v9091;

    // 0x1421f2a7b: mov r10, qword ptr [rbp - 0x170]
    r10 = v2995;

    // 0x1421f2a82: sub r10, rdx
    r10 = t335;

    // 0x1421f2a85: imul r10, rax
    r10 = t336;

    // 0x1421f2a89: add r10, rdx
    r10 = t337;

    // 0x1421f2a8c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3008;

    // 0x1421f2aa7: mov al, byte ptr [rbp - 0x80]
    rax = t338;

    // 0x1421f2aaa: or al, byte ptr [rbp - 1]
    rax = t339;

    // 0x1421f2ab2: or bl, byte ptr [rbp - 0x90]
    rbx = t340;

    // 0x1421f2ab8: or bl, al
    rbx = t341;

    // 0x1421f2aba: or rsi, r15
    rsi = v8606;

    // 0x1421f2ac1: mov rax, qword ptr [rbp - 0x18]
    rax = v8465;

    // 0x1421f2acb: and bl, al
    rbx = t342;

    // 0x1421f2acd: movzx eax, bl
    rax = t343;

    // 0x1421f2ad0: or rax, rsi
    rax = v9223;

    // 0x1421f2ad3: imul rax, rcx
    rax = t344;

    // 0x1421f2ad7: add rax, qword ptr [rbp - 0xa0]
    rax = t345;

    // 0x1421f2ae8: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3021;

    // 0x1421f2aef: mov r8, r15
    r8 = v9246;

    // 0x1421f2af2: and r8, rsi
    r8 = t346;

    // 0x1421f2af5: add r8, r8
    r8 = t347;

    // 0x1421f2af8: lea rcx, [r15 + rsi]
    rcx = t348;

    // 0x1421f2afc: mov rdi, rcx
    rdi = v9265;

    // 0x1421f2aff: sub rcx, r8
    rcx = t349;

    // 0x1421f2b02: or r9, r13
    r9 = v8519;

    // 0x1421f2b05: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3287;

    // 0x1421f2b0c: imul r9, rdx
    r9 = t350;

    // 0x1421f2b1a: mov rbx, r15
    rbx = v9246;

    // 0x1421f2b1d: and rbx, r14
    rbx = t351;

    // 0x1421f2b27: and rdi, r14
    rdi = t352;

    // 0x1421f2b2a: mov r8, r15
    r8 = v9246;

    // 0x1421f2b2d: shr r8, 0x29
    r8 = t353;

    // 0x1421f2b31: mov rbx, r15
    rbx = v9246;

    // 0x1421f2b34: shr rbx, 0x28
    rbx = t354;

    // 0x1421f2b3f: and ebx, 0x436e82
    rbx = t355;

    // 0x1421f2b45: and rcx, r14
    rcx = t356;

    // 0x1421f2b4e: seta r14b
    r14 = t357;

    // 0x1421f2b5c: mov r13, qword ptr [rbp - 0x130]
    r13 = v6287;

    // 0x1421f2b63: mov r15, qword ptr [rbp - 0x128]
    r15 = v6384;

    // 0x1421f2b6e: or r14d, ebx
    r14 = t358;

    // 0x1421f2b74: mov r12, qword ptr [rbp - 0x158]
    r12 = v2792;

    // 0x1421f2b7b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8077;

    // 0x1421f2b92: mov eax, r8d
    rax = t359;

    // 0x1421f2b95: adc eax, 0
    rax = t360;

    // 0x1421f2b98: sub eax, r14d
    rax = t361;

    // 0x1421f2b9b: add eax, 0x61b741
    rax = t362;

    // 0x1421f2ba0: shl rax, 0x29
    rax = t363;

    // 0x1421f2ba4: or rax, rcx
    rax = t364;

    // 0x1421f2bb1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2807;

    // 0x1421f2bb8: add r13, r10
    r13 = t365;

    // 0x1421f2bbb: add r13, qword ptr [rbp - 0x190]
    r13 = t366;

    // 0x1421f2bcc: imul rcx, rax
    rcx = t367;

    // 0x1421f2bd0: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3268;

    // 0x1421f2bd7: add rcx, rsi
    rcx = t368;

    // 0x1421f2bda: sub rcx, r9
    rcx = t369;

    // 0x1421f2bdd: mov r11, qword ptr [rbp - 0x20]
    r11 = v7148;

    // 0x1421f2be5: add rax, rsi
    rax = t370;

    // 0x1421f2be8: sub rax, r9
    rax = t371;

    // 0x1421f2beb: sub rax, rcx
    rax = v9563;

    // 0x1421f2bee: mov rsi, rdx
    rsi = v9284;

    // 0x1421f2bf1: sub rsi, r9
    rsi = t372;

    // 0x1421f2bf4: sub rsi, rcx
    rsi = v9581;

    // 0x1421f2bf7: add r9, r13
    r9 = t373;

    // 0x1421f2bfa: add r9, rcx
    r9 = v9597;

    // 0x1421f2bfd: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7440;

    // 0x1421f2c08: sub rsi, rax
    rsi = v9589;

    // 0x1421f2c0b: add r9, rax
    r9 = v9605;

    // 0x1421f2c0e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9176;

    // 0x1421f2c16: add r9, rsi
    r9 = v9627;

    // 0x1421f2c28: mov rsi, r10
    rsi = v9507;

    // 0x1421f2c2b: imul rax, r10
    rax = t374;

    // 0x1421f2c2f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3021;

    // 0x1421f2c36: sub rax, r14
    rax = t375;

    // 0x1421f2c43: add rcx, rax
    rcx = t376;

    // 0x1421f2c50: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2809;

    // 0x1421f2c57: sub rsi, r14
    rsi = t377;

    // 0x1421f2c5a: add rsi, rax
    rsi = t378;

    // 0x1421f2c61: sub rsi, rcx
    rsi = v9707;

    // 0x1421f2c6e: add rax, rsi
    rax = t379;

    // 0x1421f2c75: add rax, rcx
    rax = v9715;

    // 0x1421f2c78: lea rcx, [rax + r14]
    rcx = v9668;

    // 0x1421f2c83: add rax, rcx
    rax = v9749;

    // 0x1421f2c98: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5657;

    // 0x1421f2c9f: mov r9, rdx
    r9 = v9784;

    // 0x1421f2ca2: xor r9, rsi
    r9 = t380;

    // 0x1421f2ca5: imul r9, rsi
    r9 = t381;

    // 0x1421f2ca9: mov rax, r9
    rax = v9795;

    // 0x1421f2cac: shr rax, 0x3c
    rax = t382;

    // 0x1421f2cb0: mov r11, r9
    r11 = v9795;

    // 0x1421f2cba: shr r11, cl
    r11 = v9808;

    // 0x1421f2cbd: mov ecx, eax
    rcx = t383;

    // 0x1421f2cbf: shr r11, cl
    r11 = t384;

    // 0x1421f2cc2: xor r9d, r11d
    r9 = t385;

    // 0x1421f2cc5: imul esi, r9d
    rsi = t386;

    // 0x1421f2cd3: mov rcx, rdx
    rcx = v9784;

    // 0x1421f2cd6: xor rcx, r9
    rcx = t387;

    // 0x1421f2cd9: imul rcx, r9
    rcx = t388;

    // 0x1421f2cdd: mov rax, rcx
    rax = v9855;

    // 0x1421f2ce0: shr rax, 0x3c
    rax = t389;

    // 0x1421f2ce4: mov r11, rcx
    r11 = v9855;

    // 0x1421f2ce7: mov rdx, rcx
    rdx = v9855;

    // 0x1421f2ced: shr r11, cl
    r11 = v9868;

    // 0x1421f2cf0: mov ecx, eax
    rcx = t390;

    // 0x1421f2cf2: shr r11, cl
    r11 = t391;

    // 0x1421f2cf5: xor edx, r11d
    rdx = t392;

    // 0x1421f2cf8: imul r9d, edx
    r9 = t393;

    // 0x1421f2cfc: xor r9d, esi
    r9 = t394;

    // 0x1421f2cff: mov eax, r9d
    rax = t394;

    // 0x1421f2d02: xor eax, 0x34f35077
    rax = t395;

    // 0x1421f2d07: mov ecx, r9d
    rcx = t394;

    // 0x1421f2d0a: xor r9d, 0xbaaba493
    r9 = t396;

    // 0x1421f2d11: add r9d, 0x2554a776
    r9 = t397;

    // 0x1421f2d18: imul r9d, dword ptr [rbp - 0x40]
    r9 = t398;

    // 0x1421f2d1d: lea esi, [rax + r9]
    rsi = t399;

    // 0x1421f2d21: add esi, 0xabf5d3f7
    rsi = t400;

    // 0x1421f2d27: xor cl, 0x13
    rcx = t401;

    // 0x1421f2d2a: add cl, 0xcf
    rcx = t402;

    // 0x1421f2d2d: movzx ecx, cl
    rcx = t403;

    // 0x1421f2d30: mov eax, ecx
    rax = t403;

    // 0x1421f2d32: and eax, 0x1f
    rax = t404;

    // 0x1421f2d35: mov r10, rbx
    r10 = v9690;

    // 0x1421f2d49: imul r9d, eax
    r9 = t405;

    // 0x1421f2d4d: mov rax, qword ptr [rbp - 0x150]
    rax = v5679;

    // 0x1421f2d54: add eax, r9d
    rax = t406;

    // 0x1421f2d57: add eax, 0xcee6d3c4
    rax = t407;

    // 0x1421f2d5c: mov ebx, esi
    rbx = t400;

    // 0x1421f2d5e: shl ebx, cl
    rbx = t408;

    // 0x1421f2d60: mov ecx, eax
    rcx = t407;

    // 0x1421f2d62: shr esi, cl
    rsi = t409;

    // 0x1421f2d64: or esi, ebx
    rsi = t410;

    // 0x1421f2d70: imul rax, rsi
    rax = t411;

    // 0x1421f2d74: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3060;

    // 0x1421f2d7b: sub rax, rcx
    rax = t412;

    // 0x1421f2d7e: mov r9, qword ptr [rbp - 0x60]
    r9 = v7957;

    // 0x1421f2d86: add rax, rcx
    rax = v10065;

    // 0x1421f2d9e: mov rdi, r10
    rdi = v9987;

    // 0x1421f2da1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3073;

    // 0x1421f2db8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6717;

    // 0x1421f2dbf: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7675;

    // 0x1421f2dc6: or rsi, r10
    rsi = v10131;

    // 0x1421f2dd0: or rsi, qword ptr [rbp - 0x180]
    rsi = v10142;

    // 0x1421f2dd7: or rsi, qword ptr [rbp - 0x58]
    rsi = v10149;

    // 0x1421f2ddb: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4169;

    // 0x1421f2de2: or rdx, qword ptr [rbp - 0x28]
    rdx = t413;

    // 0x1421f2de6: or rdx, rsi
    rdx = t414;

    // 0x1421f2de9: imul rdx, rcx
    rdx = t415;

    // 0x1421f2ded: add rdx, rax
    rdx = t416;

    // 0x1421f2dfa: sub rax, rdx
    rax = t417;

    // 0x1421f2e07: add rcx, rdx
    rcx = t418;

    // 0x1421f2e0e: add rcx, rax
    rcx = v10203;

    // 0x1421f2e23: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2807;

    // 0x1421f2e2a: imul rax, r11
    rax = t419;

    // 0x1421f2e2e: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3077;

    // 0x1421f2e35: sub rax, r9
    rax = t420;

    // 0x1421f2e42: add rcx, rax
    rcx = t421;

    // 0x1421f2e52: mov rsi, r11
    rsi = v10236;

    // 0x1421f2e55: sub rsi, r9
    rsi = t422;

    // 0x1421f2e58: add rsi, rax
    rsi = t423;

    // 0x1421f2e5b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7148;

    // 0x1421f2e63: sub rsi, rcx
    rsi = v10281;

    // 0x1421f2e70: add rax, rsi
    rax = t424;

    // 0x1421f2e77: add rax, rcx
    rax = v10291;

    // 0x1421f2e7a: add r9, rax
    r9 = v10242;

    // 0x1421f2e80: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9176;

    // 0x1421f2e88: add rax, r9
    rax = v10325;

    // 0x1421f2e95: and rcx, r14
    rcx = t425;

    // 0x1421f2ea2: add rsi, r14
    rsi = t426;

    // 0x1421f2ea5: add rcx, rcx
    rcx = t427;

    // 0x1421f2ea8: mov r9, rsi
    r9 = v10366;

    // 0x1421f2eab: sub rsi, rcx
    rsi = t428;

    // 0x1421f2eb8: and r9, rcx
    r9 = t429;

    // 0x1421f2ebb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9330;

    // 0x1421f2ec2: and edx, 0x2ec41b
    rdx = t430;

    // 0x1421f2ecf: adc r8d, 0
    r8 = t431;

    // 0x1421f2ed3: and rsi, rcx
    rsi = t432;

    // 0x1421f2ed9: sbb r8d, edx
    r8 = t433;

    // 0x1421f2ee4: add r8d, 0x57620d
    r8 = t434;

    // 0x1421f2eeb: shl r8, 0x29
    r8 = t435;

    // 0x1421f2eef: or r8, rsi
    r8 = t436;

    // 0x1421f2efc: imul rax, r8
    rax = t437;

    // 0x1421f2f00: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3090;

    // 0x1421f2f07: sub rax, rcx
    rax = t438;

    // 0x1421f2f0e: sub r8, rcx
    r8 = t439;

    // 0x1421f2f11: sub r8, rax
    r8 = v10506;

    // 0x1421f2f18: mov r14, r15
    r14 = v9613;

    // 0x1421f2f1b: add r8, rax
    r8 = v10502;

    // 0x1421f2f1e: add rcx, r8
    rcx = v10492;

    // 0x1421f2f28: add r8, rcx
    r8 = v10536;

    // 0x1421f2f2b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3105;

    // 0x1421f2f43: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3092;

    // 0x1421f2f65: mov eax, dword ptr [rbp - 0xd8]
    rax = t440;

    // 0x1421f2f6b: and al, byte ptr [rbp - 0x50]
    rax = t441;

    // 0x1421f2f6e: mov ecx, dword ptr [rbp - 0x38]
    rcx = t442;

    // 0x1421f2f71: and cl, byte ptr [rbp - 0xdc]
    rcx = t443;

    // 0x1421f2f77: and cl, al
    rcx = t444;

    // 0x1421f2f79: mov al, byte ptr [rbp - 5]
    rax = t445;

    // 0x1421f2f7c: or al, byte ptr [rbp - 4]
    rax = t445;

    // 0x1421f2f7f: or al, byte ptr [rbp - 6]
    rax = t445;

    // 0x1421f2f82: mov esi, eax
    rsi = t446;

    // 0x1421f2f8d: mov cl, byte ptr [rbp - 0x90]
    rcx = t447;

    // 0x1421f2f93: or cl, byte ptr [rbp - 1]
    rcx = t448;

    // 0x1421f2f99: or al, byte ptr [rbp - 0x80]
    rax = t449;

    // 0x1421f2f9c: or al, cl
    rax = t450;

    // 0x1421f2f9e: and al, byte ptr [rbp - 0x18]
    rax = t451;

    // 0x1421f2fa1: mov ecx, eax
    rcx = t452;

    // 0x1421f2fa6: or al, cl
    rax = t451;

    // 0x1421f2fa8: movzx ecx, al
    rcx = t453;

    // 0x1421f2fab: or rcx, rsi
    rcx = v10718;

    // 0x1421f2fae: mov rax, rcx
    rax = v10720;

    // 0x1421f2fb1: mul rdx
    rax = t454;
    rdx = t455;

    // 0x1421f2fb4: imul r9, rcx
    r9 = t456;

    // 0x1421f2fb8: add rdx, r9
    rdx = t457;

    // 0x1421f2fbb: add rax, qword ptr [rbp - 0x1c0]
    rax = t458;

    // 0x1421f2fc2: adc rdx, qword ptr [rbp - 0x1d0]
    rdx = t459;

    // 0x1421f2fd9: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3118;

    // 0x1421f2fe0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3268;

    // 0x1421f2fe7: add rsi, rdi
    rsi = t460;

    // 0x1421f2fea: imul rsi, qword ptr [rbp - 0x78]
    rsi = t461;

    // 0x1421f2ff9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2809;

    // 0x1421f3014: mov r8, qword ptr [rbp - 0x40]
    r8 = v5399;

    // 0x1421f3018: imul ecx, r8d
    rcx = t462;

    // 0x1421f301c: add ecx, edx
    rcx = t463;

    // 0x1421f301e: add ecx, 0x50f0998f
    rcx = t464;

    // 0x1421f3024: rol ecx, 4
    rcx = t465;

    // 0x1421f3031: imul rdx, rcx
    rdx = t466;

    // 0x1421f3035: add rdx, rdi
    rdx = t467;

    // 0x1421f3038: add r8, rdi
    r8 = t468;

    // 0x1421f303b: mov rcx, rsi
    rcx = v10796;

    // 0x1421f303e: sub rdx, rsi
    rdx = t469;

    // 0x1421f3041: sub r8, rsi
    r8 = t470;

    // 0x1421f3044: add rcx, r13
    rcx = t471;

    // 0x1421f304b: sub r8, rdx
    r8 = v10897;

    // 0x1421f304e: add rcx, rdx
    rcx = v10905;

    // 0x1421f3051: mov r15, qword ptr [rbp - 0x60]
    r15 = v7957;

    // 0x1421f3059: add rcx, r8
    rcx = v10925;

    // 0x1421f3064: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3219;

    // 0x1421f306b: sub r8, rax
    r8 = t472;

    // 0x1421f306e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2794;

    // 0x1421f3075: add r8, rdi
    r8 = t473;

    // 0x1421f3082: add rcx, r8
    rcx = t474;

    // 0x1421f3085: add rcx, qword ptr [rbp - 0x148]
    rcx = t475;

    // 0x1421f3096: add rdx, qword ptr [rbp - 0x140]
    rdx = t476;

    // 0x1421f309d: add rax, r11
    rax = t477;

    // 0x1421f30a0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4430;

    // 0x1421f30ab: sub r8, rcx
    r8 = v10970;

    // 0x1421f30ae: add rdx, r8
    rdx = t478;

    // 0x1421f30b1: mov r13, qword ptr [rbp - 0x28]
    r13 = v6849;

    // 0x1421f30b5: imul rdx, r13
    rdx = t479;

    // 0x1421f30b9: add rcx, rdx
    rcx = v11038;

    // 0x1421f30bc: add rax, rcx
    rax = t480;

    // 0x1421f30bf: sub r8, rdx
    r8 = t481;

    // 0x1421f30cc: add rdx, qword ptr [rbp - 0x138]
    rdx = t482;

    // 0x1421f30dd: sub rcx, rax
    rcx = t483;

    // 0x1421f30e4: sub r8, rcx
    r8 = v11058;

    // 0x1421f30e7: add rdx, r8
    rdx = t484;

    // 0x1421f30ee: sub r8, rdx
    r8 = v11090;

    // 0x1421f30fb: add rsi, r8
    rsi = t485;

    // 0x1421f30fe: add rcx, rax
    rcx = v11050;

    // 0x1421f3101: add rcx, rdx
    rcx = v11128;

    // 0x1421f3108: add rcx, rsi
    rcx = v11136;

    // 0x1421f3115: sub rax, rcx
    rax = t486;

    // 0x1421f3122: add rdx, rcx
    rdx = t487;

    // 0x1421f3129: add rdx, rax
    rdx = v11168;

    // 0x1421f3134: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3047;

    // 0x1421f3150: add rcx, rax
    rcx = v11201;

    // 0x1421f3171: add rdx, rax
    rdx = v11237;

    // 0x1421f3186: add rax, qword ptr [rbp - 0xb8]
    rax = t488;

    // 0x1421f319e: add rcx, rax
    rcx = v11280;

    // 0x1421f31cf: add rcx, rdx
    rcx = v11323;

    // 0x1421f31d2: imul rcx, qword ptr [rbp - 0x88]
    rcx = v11325;

    // 0x1421f31ea: imul rsi, r13
    rsi = t489;

    // 0x1421f31ee: sub rdx, rsi
    rdx = t490;

    // 0x1421f31fb: add rdi, rdx
    rdi = t491;

    // 0x1421f3202: sub rdx, rdi
    rdx = v11359;

    // 0x1421f320f: add r8, rdx
    r8 = t492;

    // 0x1421f3216: sub rdx, r8
    rdx = v11381;

    // 0x1421f3223: add r9, rdx
    r9 = t493;

    // 0x1421f3226: add r9, 0x8a1a0
    r9 = t494;

    // 0x1421f3231: sub rdx, r9
    rdx = v11403;

    // 0x1421f323e: add r10, rdx
    r10 = t495;

    // 0x1421f3245: add rax, r11
    rax = v11199;

    // 0x1421f324b: add rax, rsi
    rax = t496;

    // 0x1421f324e: add rax, rdi
    rax = v11471;

    // 0x1421f3251: add rax, r8
    rax = v11479;

    // 0x1421f3254: add rax, r9
    rax = v11487;

    // 0x1421f3257: add rax, r10
    rax = v11495;

    // 0x1421f3264: add rcx, rax
    rcx = t497;

    // 0x1421f3267: add rcx, qword ptr [rbp - 0x10]
    rcx = t498;

    // 0x1421f3272: pop rbp
    rbp = v2057;

    // 0x140469006: mov rsp, r12
    rsp = v9413;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8642;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9121;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9236;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9641;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9763;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10081;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10215;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10347;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10556;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t499;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10939;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025bf3: mov rsi, rdx
    rsi = v11612;

    // 0x140025bf6: mov rax, rcx
    rax = v11555;

    // 0x140025bf9: movabs rdx, 0x9b442d6b98245c3c
    rdx = 0x9b442d6b98245c3c;

    // 0x140025c03: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025c0d: mov r10, rcx
    r10 = v11555;

    // 0x140025c10: imul r10, r9
    r10 = t500;

    // 0x140025c14: mov rbx, r10
    rbx = v11700;

    // 0x140025c17: shr rbx, 0x20
    rbx = t501;

    // 0x140025c1b: mov rcx, r10
    rcx = v11700;

    // 0x140025c1e: shr rcx, 0x3c
    rcx = t502;

    // 0x140025c22: shr rbx, cl
    rbx = t503;

    // 0x140025c25: xor rbx, r10
    rbx = t504;

    // 0x140025c28: imul rbx, r9
    rbx = t505;

    // 0x140025c2c: xor rbx, rax
    rbx = t506;

    // 0x140025c32: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025c45: imul rcx, rbx
    rcx = t507;

    // 0x140025c53: xor rdi, rax
    rdi = t508;

    // 0x140025c56: xor rdi, rcx
    rdi = t509;

    // 0x140025c59: imul rbx, rdx
    rbx = t510;

    // 0x140025c64: sub rax, rbx
    rax = t511;

    // 0x140025c67: mov rcx, rdi
    rcx = v11775;

    // 0x140025c6a: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v2048;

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
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v2050;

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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t526;
    *(uint8_t*)0x7fff001fee96 = t527;
    *(uint8_t*)0x7fff001fee95 = t528;
    *(uint8_t*)0x7fff001fee94 = t529;
    *(uint8_t*)0x7fff001fee93 = t530;
    *(uint8_t*)0x7fff001fee92 = t531;
    *(uint8_t*)0x7fff001fee91 = t532;
    *(uint64_t*)0x7fff001fee90 = v2054;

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
    *(uint8_t*)0x7fff001feecf = t533;
    *(uint8_t*)0x7fff001feece = t534;
    *(uint8_t*)0x7fff001feecd = t535;
    *(uint8_t*)0x7fff001feecc = t536;
    *(uint8_t*)0x7fff001feecb = t537;
    *(uint8_t*)0x7fff001feeca = t538;
    *(uint8_t*)0x7fff001feec9 = t539;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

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
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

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
    *(uint8_t*)0x7fff001fef2f = t547;
    *(uint8_t*)0x7fff001fef2e = t548;
    *(uint8_t*)0x7fff001fef2d = t549;
    *(uint8_t*)0x7fff001fef2c = t550;
    *(uint8_t*)0x7fff001fef2b = t551;
    *(uint8_t*)0x7fff001fef2a = t552;
    *(uint8_t*)0x7fff001fef29 = t553;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t575;
    *(uint8_t*)0x7fff001fef96 = t576;
    *(uint8_t*)0x7fff001fef95 = t577;
    *(uint8_t*)0x7fff001fef94 = t578;
    *(uint8_t*)0x7fff001fef93 = t579;
    *(uint8_t*)0x7fff001fef92 = t580;
    *(uint8_t*)0x7fff001fef91 = t581;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t582;
    *(uint8_t*)0x7fff001fef9e = t583;
    *(uint8_t*)0x7fff001fef9d = t584;
    *(uint8_t*)0x7fff001fef9c = t585;
    *(uint8_t*)0x7fff001fef9b = t586;
    *(uint8_t*)0x7fff001fef9a = t587;
    *(uint8_t*)0x7fff001fef99 = t588;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c25a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e2fda: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e2feb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421f16cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421f16e1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xfb;
    *(uint8_t*)0x7fff001fed26 = 0xed;
    *(uint8_t*)0x7fff001fed25 = 0x8c;
    *(uint8_t*)0x7fff001fed24 = 0xc8;
    *(uint8_t*)0x7fff001fed23 = 0x10;
    *(uint8_t*)0x7fff001fed22 = 0xfb;
    *(uint8_t*)0x7fff001fed21 = 0x90;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x1421f1704: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf1a9f566ba02ecf;

    // 0x1421f170a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2828;

    // 0x1421f171a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcd1118ec0f351ea6;

    // 0x1421f1720: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2858;

    // 0x1421f1730: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf1a9f566ba02ed0;

    // 0x1421f1736: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2888;

    // 0x1421f1744: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcd1118ec0f351ea5;

    // 0x1421f174a: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1421f1759: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad0da6adae3e5b12;

    // 0x1421f1760: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2934;

    // 0x1421f178e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t596;
    *(uint8_t*)0x7fff001fedee = t597;
    *(uint8_t*)0x7fff001feded = t598;
    *(uint8_t*)0x7fff001fedec = t599;
    *(uint8_t*)0x7fff001fedeb = t600;
    *(uint8_t*)0x7fff001fedea = t601;
    *(uint8_t*)0x7fff001fede9 = t602;
    *(uint64_t*)0x7fff001fede8 = v2982;

    // 0x1421f1797: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t603;
    *(uint8_t*)0x7fff001fecc6 = t604;
    *(uint8_t*)0x7fff001fecc5 = t605;
    *(uint8_t*)0x7fff001fecc4 = t606;
    *(uint8_t*)0x7fff001fecc3 = t607;
    *(uint8_t*)0x7fff001fecc2 = t608;
    *(uint8_t*)0x7fff001fecc1 = t609;
    *(uint64_t*)0x7fff001fecc0 = v2995;

    // 0x1421f17a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3008;

    // 0x1421f17b2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t610;
    *(uint8_t*)0x7fff001fed8e = t611;
    *(uint8_t*)0x7fff001fed8d = t612;
    *(uint8_t*)0x7fff001fed8c = t613;
    *(uint8_t*)0x7fff001fed8b = t614;
    *(uint8_t*)0x7fff001fed8a = t615;
    *(uint8_t*)0x7fff001fed89 = t616;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x1421f17c1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3034;

    // 0x1421f17cd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x1421f17dc: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t617;
    *(uint8_t*)0x7fff001fec9e = t618;
    *(uint8_t*)0x7fff001fec9d = t619;
    *(uint8_t*)0x7fff001fec9c = t620;
    *(uint8_t*)0x7fff001fec9b = t621;
    *(uint8_t*)0x7fff001fec9a = t622;
    *(uint8_t*)0x7fff001fec99 = t623;
    *(uint64_t*)0x7fff001fec98 = v3060;

    // 0x1421f17fb: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t624;
    *(uint8_t*)0x7fff001fec8e = t625;
    *(uint8_t*)0x7fff001fec8d = t626;
    *(uint8_t*)0x7fff001fec8c = t627;
    *(uint8_t*)0x7fff001fec8b = t628;
    *(uint8_t*)0x7fff001fec8a = t629;
    *(uint8_t*)0x7fff001fec89 = t630;
    *(uint64_t*)0x7fff001fec88 = v3077;

    // 0x1421f1812: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3092;

    // 0x1421f1821: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3105;

    // 0x1421f1830: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t631;
    *(uint8_t*)0x7fff001fed2e = t632;
    *(uint8_t*)0x7fff001fed2d = t633;
    *(uint8_t*)0x7fff001fed2c = t634;
    *(uint8_t*)0x7fff001fed2b = t635;
    *(uint8_t*)0x7fff001fed2a = t636;
    *(uint8_t*)0x7fff001fed29 = t637;
    *(uint64_t*)0x7fff001fed28 = v3118;

    // 0x1421f183c: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fed17 = t638;
    *(uint8_t*)0x7fff001fed16 = t639;
    *(uint8_t*)0x7fff001fed15 = t640;
    *(uint8_t*)0x7fff001fed14 = t641;
    *(uint8_t*)0x7fff001fed13 = t642;
    *(uint8_t*)0x7fff001fed12 = t643;
    *(uint8_t*)0x7fff001fed11 = t644;
    *(uint64_t*)0x7fff001fed10 = v3075;

    // 0x1421f1874: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fed10 = v3073;

    // 0x1421f1878: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3073;

    // 0x1421f1885: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t645;
    *(uint8_t*)0x7fff001fec5e = t646;
    *(uint8_t*)0x7fff001fec5d = t647;
    *(uint8_t*)0x7fff001fec5c = t648;
    *(uint8_t*)0x7fff001fec5b = t649;
    *(uint8_t*)0x7fff001fec5a = t650;
    *(uint8_t*)0x7fff001fec59 = t651;
    *(uint64_t*)0x7fff001fec58 = v3219;

    // 0x1421f1899: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x3c;
    *(uint8_t*)0x7fff001feca6 = 0xc5;
    *(uint8_t*)0x7fff001feca5 = 0x11;
    *(uint8_t*)0x7fff001feca4 = 0x8e;
    *(uint8_t*)0x7fff001feca3 = 0xef;
    *(uint8_t*)0x7fff001feca2 = 0xcf;
    *(uint8_t*)0x7fff001feca1 = 0xc5;
    *(uint64_t*)0x7fff001feca0 = v3240;

    // 0x1421f18b0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t652;
    *(uint8_t*)0x7fff001fed36 = t653;
    *(uint8_t*)0x7fff001fed35 = t654;
    *(uint8_t*)0x7fff001fed34 = t655;
    *(uint8_t*)0x7fff001fed33 = t656;
    *(uint8_t*)0x7fff001fed32 = t657;
    *(uint8_t*)0x7fff001fed31 = t658;
    *(uint64_t*)0x7fff001fed30 = v3268;

    // 0x1421f18ba: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t659;
    *(uint8_t*)0x7fff001fecbe = t660;
    *(uint8_t*)0x7fff001fecbd = t661;
    *(uint8_t*)0x7fff001fecbc = t662;
    *(uint8_t*)0x7fff001fecbb = t663;
    *(uint8_t*)0x7fff001fecba = t664;
    *(uint8_t*)0x7fff001fecb9 = t665;
    *(uint64_t*)0x7fff001fecb8 = v3287;

    // 0x1421f18db: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x82;
    *(uint8_t*)0x7fff001fec86 = 0xd6;
    *(uint8_t*)0x7fff001fec85 = 0xbb;
    *(uint8_t*)0x7fff001fec84 = 0x68;
    *(uint8_t*)0x7fff001fec83 = 0x97;
    *(uint8_t*)0x7fff001fec82 = 0xbb;
    *(uint8_t*)0x7fff001fec81 = 0x4b;
    *(uint64_t*)0x7fff001fec80 = v3324;

    // 0x1421f18f1: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x3f;
    *(uint8_t*)0x7fff001fec76 = 0xcb;
    *(uint8_t*)0x7fff001fec75 = 0x72;
    *(uint8_t*)0x7fff001fec74 = 0x7b;
    *(uint8_t*)0x7fff001fec73 = 0x57;
    *(uint8_t*)0x7fff001fec72 = 0x6d;
    *(uint8_t*)0x7fff001fec71 = 0x97;
    *(uint64_t*)0x7fff001fec70 = v3351;

    // 0x1421f18fc: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3370;

    // 0x1421f193e: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t666;
    *(uint8_t*)0x7fff001fec96 = t667;
    *(uint8_t*)0x7fff001fec95 = t668;
    *(uint8_t*)0x7fff001fec94 = t669;
    *(uint8_t*)0x7fff001fec93 = t670;
    *(uint8_t*)0x7fff001fec92 = t671;
    *(uint8_t*)0x7fff001fec91 = t672;
    *(uint64_t*)0x7fff001fec90 = v3090;

    // 0x1421f198f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3547;

    // 0x1421f1a14: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xcd;
    *(uint8_t*)0x7fff001fecd6 = 0x74;
    *(uint8_t*)0x7fff001fecd5 = 0xdf;
    *(uint8_t*)0x7fff001fecd4 = 0xe3;
    *(uint8_t*)0x7fff001fecd3 = 0x9f;
    *(uint8_t*)0x7fff001fecd2 = 0x67;
    *(uint8_t*)0x7fff001fecd1 = 0xb3;
    *(uint64_t*)0x7fff001fecd0 = v3694;

    // 0x1421f1a28: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3714;

    // 0x1421f1a39: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fed10 = v3714;

    // 0x1421f1a71: mov word ptr [rsi + rdx], cx
    *(uint16_t*)0x7fff001fed10 = 0xc7aa;

    // 0x1421f1a82: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t673;
    *(uint8_t*)0x7fff001fedf6 = t674;
    *(uint8_t*)0x7fff001fedf5 = t675;
    *(uint8_t*)0x7fff001fedf4 = t676;
    *(uint8_t*)0x7fff001fedf3 = t677;
    *(uint8_t*)0x7fff001fedf2 = t678;
    *(uint8_t*)0x7fff001fedf1 = t679;
    *(uint64_t*)0x7fff001fedf0 = v2961;

    // 0x1421f1a99: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x1421f1ada: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t680;
    *(uint8_t*)0x7fff001fed86 = t681;
    *(uint8_t*)0x7fff001fed85 = t682;
    *(uint8_t*)0x7fff001fed84 = t683;
    *(uint8_t*)0x7fff001fed83 = t684;
    *(uint8_t*)0x7fff001fed82 = t685;
    *(uint8_t*)0x7fff001fed81 = t686;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x1421f1af1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t687;
    *(uint8_t*)0x7fff001fee16 = t688;
    *(uint8_t*)0x7fff001fee15 = t689;
    *(uint8_t*)0x7fff001fee14 = t690;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v3958;

    // 0x1421f1b02: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x60;
    *(uint8_t*)0x7fff001fee06 = 0xc8;
    *(uint8_t*)0x7fff001fee05 = 0xcf;
    *(uint8_t*)0x7fff001fee04 = 0x9d;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0x8;
    *(uint8_t*)0x7fff001fee01 = 0xa9;
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x1421f1b96: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4169;

    // 0x1421f1baa: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4007;

    // 0x1421f1be5: mov qword ptr [rcx + r9], rax
    *(uint64_t*)0x7fff001fed10 = v4247;

    // 0x1421f1bf0: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4151;

    // 0x1421f1c0d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4305;

    // 0x1421f1c5a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf37afad4f888854;

    // 0x1421f1c61: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4413;

    // 0x1421f1c72: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x1421f1d37: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x3fcb727b576d97a6;

    // 0x1421f1d7e: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1421f1d85: mov ecx, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x1421f1d88: and ecx, 0x7ffffc
    *(bytes<0>*)<sym> = t695;

    // 0x1421f1d8e: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t696;
    *(uint8_t*)0x7fff001fed9a = t697;
    *(uint8_t*)0x7fff001fed99 = t698;
    *(uint32_t*)0x7fff001fed98 = v4774;

    // 0x1421f1d94: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t699;

    // 0x1421f1d98: and ecx, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x1421f1d9d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4741;

    // 0x1421f1db2: mov edx, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x1421f1db5: and edx, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1421f1db7: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t703;
    *(uint8_t*)0x7fff001fedf2 = t704;
    *(uint8_t*)0x7fff001fedf1 = t705;
    *(uint32_t*)0x7fff001fedf0 = v4841;

    // 0x1421f1dbc: cmp r8d, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1421f1dc3: lea r8d, [rsi + r9]
    *(bytes<0>*)<sym> = t707;

    // 0x1421f1dc7: add r11d, r8d
    *(bytes<0>*)<sym> = t708;

    // 0x1421f1dd4: and r13d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x1421f1de2: add eax, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x1421f1de7: cmp r10d, r13d
    *(bytes<0>*)<sym> = t711;

    // 0x1421f1df0: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t712;

    // 0x1421f1dfb: and r10d, esi
    *(bytes<0>*)<sym> = t713;

    // 0x1421f1dfe: or r10d, edx
    *(bytes<0>*)<sym> = t714;

    // 0x1421f1e01: add r10d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1421f1ec3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v5177;

    // 0x1421f1ec7: lea r15d, [rcx + r14]
    *(bytes<0>*)<sym> = t716;

    // 0x1421f1ecb: and r15d, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x1421f1ed7: cmp dword ptr [rbp - 0x98], r15d
    *(bytes<0>*)<sym> = t718;

    // 0x1421f1ee1: add eax, edx
    *(bytes<0>*)<sym> = t719;

    // 0x1421f1ee3: add r9d, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1421f1ee6: and ebx, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x1421f1ef4: add ecx, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x1421f1ef9: cmp dword ptr [rbp - 0x40], ebx
    *(bytes<0>*)<sym> = t722;

    // 0x1421f1f02: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t723;

    // 0x1421f1f0b: and edi, edx
    *(bytes<0>*)<sym> = t724;

    // 0x1421f1f0d: or edi, esi
    *(bytes<0>*)<sym> = t725;

    // 0x1421f1f0f: add edi, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x1421f1f48: and edi, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x1421f1f4a: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t728;

    // 0x1421f1f51: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t729;
    *(uint8_t*)0x7fff001fedf6 = t730;
    *(uint8_t*)0x7fff001fedf5 = t731;
    *(uint8_t*)0x7fff001fedf4 = t732;
    *(uint8_t*)0x7fff001fedf3 = t733;
    *(uint8_t*)0x7fff001fedf2 = t734;
    *(uint8_t*)0x7fff001fedf1 = t735;
    *(uint64_t*)0x7fff001fedf0 = v5399;

    // 0x1421f1f57: sub eax, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1421f1f59: sub eax, edi
    *(bytes<0>*)<sym> = t737;

    // 0x1421f1f65: and ebx, edx
    *(bytes<0>*)<sym> = t738;

    // 0x1421f1f67: and eax, edx
    *(bytes<0>*)<sym> = t739;

    // 0x1421f1f9a: mov r10d, r11d
    *(bytes<0>*)<sym> = t740;

    // 0x1421f1f9d: shr r10d, 0x14
    *(bytes<0>*)<sym> = t741;

    // 0x1421f1fa1: shr edi, 0x13
    *(bytes<0>*)<sym> = t742;

    // 0x1421f1fa4: cmp ebx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1421f1faa: cmp ebx, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x1421f1fb0: sub r10d, edi
    *(bytes<0>*)<sym> = t745;

    // 0x1421f1fb5: shl r10d, 0x14
    *(bytes<0>*)<sym> = t746;

    // 0x1421f1fb9: sub eax, esi
    *(bytes<0>*)<sym> = t747;

    // 0x1421f1fbb: lea r13d, [rax + r10]
    *(bytes<0>*)<sym> = t748;

    // 0x1421f1fbf: add r13d, 0xa2053f50
    *(bytes<0>*)<sym> = t749;

    // 0x1421f200d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x92;
    *(uint8_t*)0x7fff001fece2 = 0x11;
    *(uint8_t*)0x7fff001fece1 = 0x94;
    *(uint64_t*)0x7fff001fece0 = v5679;

    // 0x1421f2024: mov ecx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1421f2061: mov ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x1421f2071: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5797;

    // 0x1421f2093: cmp r8, rax
    *(bytes<0>*)<sym> = t752;

    // 0x1421f209a: mov dword ptr [rbp - 0xdc], r13d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t753;
    *(uint32_t*)0x7fff001fed54 = t754;

    // 0x1421f20b1: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t755;
    *(uint8_t*)0x7fff001fed9e = t756;
    *(uint8_t*)0x7fff001fed9d = t757;
    *(uint8_t*)0x7fff001fed9c = t758;
    *(uint8_t*)0x7fff001fed9b = t759;
    *(uint8_t*)0x7fff001fed9a = t760;
    *(uint8_t*)0x7fff001fed99 = t761;
    *(uint64_t*)0x7fff001fed98 = v5657;

    // 0x1421f20cc: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x60;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0x68;
    *(uint8_t*)0x7fff001fedc4 = 0x80;
    *(uint32_t*)0x7fff001fedc4 = 0x60f86880;

    // 0x1421f20d3: mov ecx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x1421f20e2: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t763;
    *(uint8_t*)0x7fff001fed7e = t764;
    *(uint8_t*)0x7fff001fed7d = t765;
    *(uint8_t*)0x7fff001fed7c = t766;
    *(uint8_t*)0x7fff001fed7b = t767;
    *(uint8_t*)0x7fff001fed7a = t768;
    *(uint8_t*)0x7fff001fed79 = t769;
    *(uint64_t*)0x7fff001fed78 = v5793;

    // 0x1421f20f5: cmp r11, rax
    *(bytes<0>*)<sym> = t770;

    // 0x1421f20fb: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t771;
    *(uint32_t*)0x7fff001fed58 = t772;

    // 0x1421f2122: mov ecx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x1421f2136: mov dword ptr [r15 + rcx], eax
    *(uint32_t*)0x7fff001fed10 = 0xcf438505;

    // 0x1421f2141: and edx, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x1421f2144: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = t775;
    *(uint8_t*)0x7fff001fed5e = t776;
    *(uint8_t*)0x7fff001fed5d = t777;
    *(uint8_t*)0x7fff001fed5c = t778;
    *(uint32_t*)0x7fff001fed5c = v6058;

    // 0x1421f2157: cmp r11, rax
    *(bytes<0>*)<sym> = t779;

    // 0x1421f2162: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t780;

    // 0x1421f2167: and ecx, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1421f2191: mov qword ptr [rbx + rdx], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6131;

    // 0x1421f220b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x80;
    *(uint8_t*)0x7fff001fed06 = 0xaa;
    *(uint8_t*)0x7fff001fed05 = 0x5e;
    *(uint8_t*)0x7fff001fed04 = 0xf3;
    *(uint8_t*)0x7fff001fed03 = 0x35;
    *(uint8_t*)0x7fff001fed02 = 0x83;
    *(uint8_t*)0x7fff001fed01 = 0xf;
    *(uint64_t*)0x7fff001fed00 = v6287;

    // 0x1421f2267: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x2;
    *(uint8_t*)0x7fff001fed09 = 0x5b;
    *(uint64_t*)0x7fff001fed08 = v6384;

    // 0x1421f22af: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xc3;
    *(uint8_t*)0x7fff001fecee = 0x21;
    *(uint8_t*)0x7fff001feced = 0x88;
    *(uint8_t*)0x7fff001fecec = 0xc8;
    *(uint8_t*)0x7fff001feceb = 0xdb;
    *(uint8_t*)0x7fff001fecea = 0xa6;
    *(uint8_t*)0x7fff001fece9 = 0xa2;
    *(uint64_t*)0x7fff001fece8 = v6460;

    // 0x1421f22e7: mov ecx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x1421f2312: mov ecx, edx
    *(bytes<0>*)<sym> = t783;

    // 0x1421f2348: mov ecx, edx
    *(bytes<0>*)<sym> = t784;

    // 0x1421f2390: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6717;

    // 0x1421f23d1: mov ecx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x1421f23f0: cmp r14, rcx
    *(bytes<0>*)<sym> = t786;

    // 0x1421f23fb: movzx ecx, r8b
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x1421f23ff: and edx, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x1421f2404: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t790;
    *(uint8_t*)0x7fff001fee0e = t791;
    *(uint8_t*)0x7fff001fee0d = t792;
    *(uint8_t*)0x7fff001fee0c = t793;
    *(uint8_t*)0x7fff001fee0b = t794;
    *(uint8_t*)0x7fff001fee0a = t795;
    *(uint8_t*)0x7fff001fee09 = t796;
    *(uint64_t*)0x7fff001fee08 = v6849;

    // 0x1421f242b: mov ecx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x1421f243a: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t798;
    *(uint8_t*)0x7fff001fecf6 = t799;
    *(uint8_t*)0x7fff001fecf5 = t800;
    *(uint8_t*)0x7fff001fecf4 = t801;
    *(uint8_t*)0x7fff001fecf3 = t802;
    *(uint8_t*)0x7fff001fecf2 = t803;
    *(uint8_t*)0x7fff001fecf1 = t804;
    *(uint64_t*)0x7fff001fecf0 = v6925;

    // 0x1421f2488: mov ecx, edx
    *(bytes<0>*)<sym> = t805;

    // 0x1421f24b3: mov ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x1421f24cb: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xd0;

    // 0x1421f24e7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7148;

    // 0x1421f24ef: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7161;

    // 0x1421f2502: cmp rdi, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x1421f2532: mov ecx, edx
    *(bytes<0>*)<sym> = t808;

    // 0x1421f2550: cmp r14, rcx
    *(bytes<0>*)<sym> = t809;

    // 0x1421f2557: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t810;
    *(uint8_t*)0x7fff001fee2f = t810;

    // 0x1421f257e: mov ecx, edx
    *(bytes<0>*)<sym> = t811;

    // 0x1421f259a: cmp r12, rcx
    *(bytes<0>*)<sym> = t812;

    // 0x1421f25c8: mov ecx, edx
    *(bytes<0>*)<sym> = t813;

    // 0x1421f25d0: and edx, edi
    *(bytes<0>*)<sym> = t814;

    // 0x1421f25d4: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7440;

    // 0x1421f25e5: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t815;
    *(uint8_t*)0x7fff001fecfe = t816;
    *(uint8_t*)0x7fff001fecfd = t817;
    *(uint8_t*)0x7fff001fecfc = t818;
    *(uint8_t*)0x7fff001fecfb = t819;
    *(uint8_t*)0x7fff001fecfa = t820;
    *(uint8_t*)0x7fff001fecf9 = t821;
    *(uint64_t*)0x7fff001fecf8 = v7469;

    // 0x1421f2680: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t822;
    *(uint8_t*)0x7fff001fee26 = t823;
    *(uint8_t*)0x7fff001fee25 = t824;
    *(uint8_t*)0x7fff001fee24 = t825;
    *(uint8_t*)0x7fff001fee23 = t826;
    *(uint8_t*)0x7fff001fee22 = t827;
    *(uint8_t*)0x7fff001fee21 = t828;
    *(uint64_t*)0x7fff001fee20 = v7646;

    // 0x1421f2694: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7675;

    // 0x1421f26ac: cmp r12, rax
    *(bytes<0>*)<sym> = 0xab41728a07a0c19;

    // 0x1421f26b3: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1421f26fb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x808a9a573b8b44fa;

    // 0x1421f2702: mov byte ptr [rbp - 6], r8b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1421f2743: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6ead0d591e10da7;

    // 0x1421f2749: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1421f2783: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1421f279f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t830;
    *(uint8_t*)0x7fff001fed7e = t831;
    *(uint8_t*)0x7fff001fed7d = t832;
    *(uint8_t*)0x7fff001fed7c = t833;
    *(uint8_t*)0x7fff001fed7b = t834;
    *(uint8_t*)0x7fff001fed7a = t835;
    *(uint8_t*)0x7fff001fed79 = t836;
    *(uint64_t*)0x7fff001fed78 = v7970;

    // 0x1421f27d8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7957;

    // 0x1421f27ec: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t837;
    *(uint8_t*)0x7fff001fee26 = t838;
    *(uint8_t*)0x7fff001fee25 = t839;
    *(uint8_t*)0x7fff001fee24 = t840;
    *(uint8_t*)0x7fff001fee23 = t841;
    *(uint8_t*)0x7fff001fee22 = t842;
    *(uint8_t*)0x7fff001fee21 = t843;
    *(uint64_t*)0x7fff001fee20 = v8077;

    // 0x1421f27fd: mov ebx, r15d
    *(bytes<0>*)<sym> = t844;

    // 0x1421f2800: and ebx, r14d
    *(bytes<0>*)<sym> = t845;

    // 0x1421f2809: mov eax, r15d
    *(bytes<0>*)<sym> = t844;

    // 0x1421f280c: and eax, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x1421f280f: add eax, eax
    *(bytes<0>*)<sym> = t847;

    // 0x1421f2811: add r8d, r15d
    *(bytes<0>*)<sym> = t848;

    // 0x1421f2814: and r8d, r14d
    *(bytes<0>*)<sym> = t849;

    // 0x1421f2817: neg eax
    *(bytes<0>*)<sym> = t850;

    // 0x1421f2819: add eax, r15d
    *(bytes<0>*)<sym> = t851;

    // 0x1421f281c: add eax, 0x168b511
    *(bytes<0>*)<sym> = t852;

    // 0x1421f2821: and eax, r14d
    *(bytes<0>*)<sym> = t853;

    // 0x1421f282b: mov edx, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x1421f282d: and edx, r14d
    *(bytes<0>*)<sym> = t855;

    // 0x1421f283a: and esi, 0x31d0a78
    *(bytes<0>*)<sym> = t856;

    // 0x1421f2842: cmp eax, r8d
    *(bytes<0>*)<sym> = t857;

    // 0x1421f2849: cmp r8d, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x1421f284c: adc ecx, 0x18e853c
    *(bytes<0>*)<sym> = t859;

    // 0x1421f2855: sub r8d, esi
    *(bytes<0>*)<sym> = t860;

    // 0x1421f2858: sub r8d, edi
    *(bytes<0>*)<sym> = t861;

    // 0x1421f2865: and ebx, r14d
    *(bytes<0>*)<sym> = t862;

    // 0x1421f2873: and r9d, 0xe7a
    *(bytes<0>*)<sym> = t863;

    // 0x1421f287a: and ecx, r14d
    *(bytes<0>*)<sym> = t864;

    // 0x1421f2880: cmp ebx, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x1421f2886: or esi, edi
    *(bytes<0>*)<sym> = t866;

    // 0x1421f2888: neg esi
    *(bytes<0>*)<sym> = t867;

    // 0x1421f288c: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t868;

    // 0x1421f2895: and ebx, edi
    *(bytes<0>*)<sym> = t869;

    // 0x1421f2897: or ebx, r10d
    *(bytes<0>*)<sym> = t870;

    // 0x1421f289a: or ebx, r9d
    *(bytes<0>*)<sym> = t871;

    // 0x1421f289d: cmp ecx, edx
    *(bytes<0>*)<sym> = t872;

    // 0x1421f28a4: sub r8d, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x1421f28a7: add r8d, 0xf3d
    *(bytes<0>*)<sym> = t874;

    // 0x1421f28c7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8465;

    // 0x1421f28de: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8494;

    // 0x1421f28ec: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t875;
    *(uint8_t*)0x7fff001fedbe = t876;
    *(uint8_t*)0x7fff001fedbd = t877;
    *(uint8_t*)0x7fff001fedbc = t878;
    *(uint8_t*)0x7fff001fedbb = t794;
    *(uint8_t*)0x7fff001fedba = t795;
    *(uint8_t*)0x7fff001fedb9 = t796;
    *(uint64_t*)0x7fff001fedb8 = v8521;

    // 0x1421f29e3: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f29e9: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x108fcbe;

    // 0x1421f2a23: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f2a31: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f2a43: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x29536e6;

    // 0x1421f2abd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9176;

    // 0x1421f2ac7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9196;

    // 0x1421f2acd: movzx eax, bl
    *(bytes<0>*)<sym> = t879;
    *(bytes<0>*)<sym> = t880;

    // 0x1421f2b20: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t881;
    *(uint8_t*)0x7fff001fed96 = t882;
    *(uint8_t*)0x7fff001fed95 = t883;
    *(uint8_t*)0x7fff001fed94 = t884;
    *(uint8_t*)0x7fff001fed93 = t885;
    *(uint8_t*)0x7fff001fed92 = t886;
    *(uint8_t*)0x7fff001fed91 = t887;
    *(uint64_t*)0x7fff001fed90 = v9294;

    // 0x1421f2b38: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t888;
    *(uint8_t*)0x7fff001fed76 = t889;
    *(uint8_t*)0x7fff001fed75 = t890;
    *(uint8_t*)0x7fff001fed74 = t891;
    *(uint8_t*)0x7fff001fed73 = t892;
    *(uint8_t*)0x7fff001fed72 = t893;
    *(uint8_t*)0x7fff001fed71 = t894;
    *(uint64_t*)0x7fff001fed70 = v9330;

    // 0x1421f2b3f: and ebx, 0x436e82
    *(bytes<0>*)<sym> = t895;

    // 0x1421f2b4b: cmp rcx, rdi
    *(bytes<0>*)<sym> = t896;

    // 0x1421f2b6a: mov qword ptr [r12 + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5b;
    *(uint64_t*)0x7fff001ff008 = v9384;

    // 0x1421f2b6e: or r14d, ebx
    *(bytes<0>*)<sym> = t897;

    // 0x1421f2b71: cmp rdi, rsi
    *(bytes<0>*)<sym> = t898;

    // 0x1421f2b7f: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t899;
    *(uint8_t*)0x7fff001fee46 = t900;
    *(uint8_t*)0x7fff001fee45 = t901;
    *(uint8_t*)0x7fff001fee44 = t902;
    *(uint8_t*)0x7fff001fee43 = t903;
    *(uint8_t*)0x7fff001fee42 = t904;
    *(uint8_t*)0x7fff001fee41 = t905;
    *(uint64_t*)0x7fff001fee40 = v9415;

    // 0x1421f2b83: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t906;
    *(uint8_t*)0x7fff001fee4e = t907;
    *(uint8_t*)0x7fff001fee4d = t908;
    *(uint8_t*)0x7fff001fee4c = t909;
    *(uint8_t*)0x7fff001fee4b = t910;
    *(uint8_t*)0x7fff001fee4a = t911;
    *(uint8_t*)0x7fff001fee49 = t912;
    *(uint64_t*)0x7fff001fee48 = v8642;

    // 0x1421f2b88: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t913;
    *(uint8_t*)0x7fff001fee76 = t914;
    *(uint8_t*)0x7fff001fee75 = t915;
    *(uint8_t*)0x7fff001fee74 = t916;
    *(uint8_t*)0x7fff001fee73 = t917;
    *(uint8_t*)0x7fff001fee72 = t918;
    *(uint8_t*)0x7fff001fee71 = t919;
    *(uint64_t*)0x7fff001fee70 = v9121;

    // 0x1421f2b8d: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t920;
    *(uint8_t*)0x7fff001fee8e = t921;
    *(uint8_t*)0x7fff001fee8d = t922;
    *(uint8_t*)0x7fff001fee8c = t923;
    *(uint8_t*)0x7fff001fee8b = t924;
    *(uint8_t*)0x7fff001fee8a = t925;
    *(uint8_t*)0x7fff001fee89 = t926;
    *(uint64_t*)0x7fff001fee88 = v9236;

    // 0x1421f2b92: mov eax, r8d
    *(bytes<0>*)<sym> = t927;

    // 0x1421f2b95: adc eax, 0
    *(bytes<0>*)<sym> = t928;

    // 0x1421f2b98: sub eax, r14d
    *(bytes<0>*)<sym> = t929;

    // 0x1421f2b9b: add eax, 0x61b741
    *(bytes<0>*)<sym> = t930;

    // 0x1421f2c19: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t931;
    *(uint8_t*)0x7fff001fee96 = t932;
    *(uint8_t*)0x7fff001fee95 = t933;
    *(uint8_t*)0x7fff001fee94 = t934;
    *(uint8_t*)0x7fff001fee93 = t935;
    *(uint8_t*)0x7fff001fee92 = t936;
    *(uint8_t*)0x7fff001fee91 = t937;
    *(uint64_t*)0x7fff001fee90 = v9641;

    // 0x1421f2c86: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t938;
    *(uint8_t*)0x7fff001feece = t939;
    *(uint8_t*)0x7fff001feecd = t940;
    *(uint8_t*)0x7fff001feecc = t941;
    *(uint8_t*)0x7fff001feecb = t942;
    *(uint8_t*)0x7fff001feeca = t943;
    *(uint8_t*)0x7fff001feec9 = t944;
    *(uint64_t*)0x7fff001feec8 = v9763;

    // 0x1421f2cbd: mov ecx, eax
    *(bytes<0>*)<sym> = t945;

    // 0x1421f2cc2: xor r9d, r11d
    *(bytes<0>*)<sym> = t946;

    // 0x1421f2cc5: imul esi, r9d
    *(bytes<0>*)<sym> = t947;

    // 0x1421f2cf0: mov ecx, eax
    *(bytes<0>*)<sym> = t948;

    // 0x1421f2cf5: xor edx, r11d
    *(bytes<0>*)<sym> = t949;

    // 0x1421f2cf8: imul r9d, edx
    *(bytes<0>*)<sym> = t950;

    // 0x1421f2cfc: xor r9d, esi
    *(bytes<0>*)<sym> = t951;

    // 0x1421f2d02: xor eax, 0x34f35077
    *(bytes<0>*)<sym> = t952;

    // 0x1421f2d0a: xor r9d, 0xbaaba493
    *(bytes<0>*)<sym> = t953;

    // 0x1421f2d11: add r9d, 0x2554a776
    *(bytes<0>*)<sym> = t954;

    // 0x1421f2d18: imul r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t955;

    // 0x1421f2d1d: lea esi, [rax + r9]
    *(bytes<0>*)<sym> = t956;

    // 0x1421f2d21: add esi, 0xabf5d3f7
    *(bytes<0>*)<sym> = t957;

    // 0x1421f2d2d: movzx ecx, cl
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x1421f2d32: and eax, 0x1f
    *(bytes<0>*)<sym> = t960;

    // 0x1421f2d49: imul r9d, eax
    *(bytes<0>*)<sym> = t961;

    // 0x1421f2d54: add eax, r9d
    *(bytes<0>*)<sym> = t962;

    // 0x1421f2d57: add eax, 0xcee6d3c4
    *(bytes<0>*)<sym> = t963;

    // 0x1421f2d5e: shl ebx, cl
    *(bytes<0>*)<sym> = t964;

    // 0x1421f2d62: shr esi, cl
    *(bytes<0>*)<sym> = t965;

    // 0x1421f2d64: or esi, ebx
    *(bytes<0>*)<sym> = t966;

    // 0x1421f2d89: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t967;
    *(uint8_t*)0x7fff001fef2e = t968;
    *(uint8_t*)0x7fff001fef2d = t969;
    *(uint8_t*)0x7fff001fef2c = t970;
    *(uint8_t*)0x7fff001fef2b = t971;
    *(uint8_t*)0x7fff001fef2a = t972;
    *(uint8_t*)0x7fff001fef29 = t973;
    *(uint64_t*)0x7fff001fef28 = v10081;

    // 0x1421f2e11: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t974;
    *(uint8_t*)0x7fff001fef36 = t975;
    *(uint8_t*)0x7fff001fef35 = t976;
    *(uint8_t*)0x7fff001fef34 = t977;
    *(uint8_t*)0x7fff001fef33 = t978;
    *(uint8_t*)0x7fff001fef32 = t979;
    *(uint8_t*)0x7fff001fef31 = t980;
    *(uint64_t*)0x7fff001fef30 = v10215;

    // 0x1421f2ec2: and edx, 0x2ec41b
    *(bytes<0>*)<sym> = t981;

    // 0x1421f2ec8: cmp r9, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t982;

    // 0x1421f2ecf: adc r8d, 0
    *(bytes<0>*)<sym> = t983;

    // 0x1421f2ed6: cmp r9, rsi
    *(bytes<0>*)<sym> = t984;

    // 0x1421f2ed9: sbb r8d, edx
    *(bytes<0>*)<sym> = t985;

    // 0x1421f2edc: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t986;
    *(uint8_t*)0x7fff001fef46 = t987;
    *(uint8_t*)0x7fff001fef45 = t988;
    *(uint8_t*)0x7fff001fef44 = t989;
    *(uint8_t*)0x7fff001fef43 = t990;
    *(uint8_t*)0x7fff001fef42 = t991;
    *(uint8_t*)0x7fff001fef41 = t992;
    *(uint64_t*)0x7fff001fef40 = v10347;

    // 0x1421f2ee4: add r8d, 0x57620d
    *(bytes<0>*)<sym> = t993;

    // 0x1421f2f5d: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t994;
    *(uint8_t*)0x7fff001fef96 = t995;
    *(uint8_t*)0x7fff001fef95 = t996;
    *(uint8_t*)0x7fff001fef94 = t997;
    *(uint8_t*)0x7fff001fef93 = t998;
    *(uint8_t*)0x7fff001fef92 = t999;
    *(uint8_t*)0x7fff001fef91 = t1000;
    *(uint64_t*)0x7fff001fef90 = v10556;

    // 0x1421f2f65: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t772;

    // 0x1421f2f6e: mov ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t780;

    // 0x1421f2f82: mov esi, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x1421f2fa1: mov ecx, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x1421f2fa8: movzx ecx, al
    *(bytes<0>*)<sym> = t1003;
    *(bytes<0>*)<sym> = t1004;

    // 0x1421f2fc9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t1005;
    *(uint8_t*)0x7fff001fefae = t1006;
    *(uint8_t*)0x7fff001fefad = t1007;
    *(uint8_t*)0x7fff001fefac = t1008;
    *(uint8_t*)0x7fff001fefab = t1009;
    *(uint8_t*)0x7fff001fefaa = t1010;
    *(uint8_t*)0x7fff001fefa9 = t1011;
    *(uint64_t*)0x7fff001fefa8 = v10754;

    // 0x1421f2fd1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t1012;
    *(uint8_t*)0x7fff001fefa6 = t1013;
    *(uint8_t*)0x7fff001fefa5 = t1014;
    *(uint8_t*)0x7fff001fefa4 = t1015;
    *(uint8_t*)0x7fff001fefa3 = t1016;
    *(uint8_t*)0x7fff001fefa2 = t1017;
    *(uint8_t*)0x7fff001fefa1 = t1018;
    *(uint64_t*)0x7fff001fefa0 = v10746;

    // 0x1421f3018: imul ecx, r8d
    *(bytes<0>*)<sym> = t1019;

    // 0x1421f301c: add ecx, edx
    *(bytes<0>*)<sym> = t1020;

    // 0x1421f301e: add ecx, 0x50f0998f
    *(bytes<0>*)<sym> = t1021;

    // 0x1421f305c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1022;
    *(uint8_t*)0x7fff001fefb6 = t1023;
    *(uint8_t*)0x7fff001fefb5 = t1024;
    *(uint8_t*)0x7fff001fefb4 = t1025;
    *(uint8_t*)0x7fff001fefb3 = t1026;
    *(uint8_t*)0x7fff001fefb2 = t1027;
    *(uint8_t*)0x7fff001fefb1 = t1028;
    *(uint64_t*)0x7fff001fefb0 = v10939;

    // 0x1421f312c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1029;
    *(uint8_t*)0x7fff001fefde = t1030;
    *(uint8_t*)0x7fff001fefdd = t1031;
    *(uint8_t*)0x7fff001fefdc = t1032;
    *(uint8_t*)0x7fff001fefdb = t1033;
    *(uint8_t*)0x7fff001fefda = t1034;
    *(uint8_t*)0x7fff001fefd9 = t1035;
    *(uint64_t*)0x7fff001fefd8 = v11180;

    // 0x1421f3174: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11249;

    // 0x1421f31a1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11292;

    // 0x140469009: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x14046900e;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1036;

    // 0x140469016: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x14046901a;

    // 0x140025bea: push r14
    *(uint8_t*)0x7fff001feff7 = t1037;
    *(uint8_t*)0x7fff001feff6 = t1038;
    *(uint8_t*)0x7fff001feff5 = t1039;
    *(uint8_t*)0x7fff001feff4 = t1040;
    *(uint8_t*)0x7fff001feff3 = t1041;
    *(uint8_t*)0x7fff001feff2 = t1042;
    *(uint8_t*)0x7fff001feff1 = t1043;
    *(uint64_t*)0x7fff001feff0 = v11567;

    // 0x140025bec: push rsi
    *(uint8_t*)0x7fff001fefef = t1044;
    *(uint8_t*)0x7fff001fefee = t1045;
    *(uint8_t*)0x7fff001fefed = t1046;
    *(uint8_t*)0x7fff001fefec = t1047;
    *(uint8_t*)0x7fff001fefeb = t1048;
    *(uint8_t*)0x7fff001fefea = t1049;
    *(uint8_t*)0x7fff001fefe9 = t1050;
    *(uint64_t*)0x7fff001fefe8 = v11575;

    // 0x140025bed: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1051;
    *(uint8_t*)0x7fff001fefe6 = t1052;
    *(uint8_t*)0x7fff001fefe5 = t1053;
    *(uint8_t*)0x7fff001fefe4 = t1054;
    *(uint8_t*)0x7fff001fefe3 = t1055;
    *(uint8_t*)0x7fff001fefe2 = t1056;
    *(uint8_t*)0x7fff001fefe1 = t1057;
    *(uint64_t*)0x7fff001fefe0 = v11607;

    // 0x140025bee: push rbx
    *(uint8_t*)0x7fff001fefdf = t1058;
    *(uint8_t*)0x7fff001fefde = t1059;
    *(uint8_t*)0x7fff001fefdd = t1060;
    *(uint8_t*)0x7fff001fefdc = t1061;
    *(uint8_t*)0x7fff001fefdb = t1062;
    *(uint8_t*)0x7fff001fefda = t1063;
    *(uint8_t*)0x7fff001fefd9 = t1064;
    *(uint64_t*)0x7fff001fefd8 = v11605;

    // 0x140025c2f: mov qword ptr [rsi], r8
    *(uint8_t*)0x287 = t1065;
    *(uint8_t*)0x286 = t1066;
    *(uint8_t*)0x285 = t1067;
    *(uint8_t*)0x284 = t1068;
    *(uint8_t*)0x283 = t1069;
    *(uint8_t*)0x282 = t1070;
    *(uint8_t*)0x281 = t1071;
    *(uint64_t*)0x280 = v11561;

    // 0x140025c6a: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x5c;
    *(uint64_t*)0x7fff001fefa8 = 0x140025c6c;

    // 0x90f0bae5ca04ef30: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1072;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1072;

    // 0x90f0bae5ca04ef32: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1073;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1073;

    // 0x90f0bae5ca04ef34: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1074;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1074;

    // 0x90f0bae5ca04ef36: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1075;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1075;

    // 0x90f0bae5ca04ef38: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1076;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1076;

    // 0x90f0bae5ca04ef3a: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1077;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1077;

    // 0x90f0bae5ca04ef3c: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1078;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1078;

    // 0x90f0bae5ca04ef3e: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1079;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1079;

    // 0x90f0bae5ca04ef40: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1080;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1080;

    // 0x90f0bae5ca04ef42: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1081;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1081;

    // 0x90f0bae5ca04ef44: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1082;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1082;

    // 0x90f0bae5ca04ef46: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1083;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1083;

    // 0x90f0bae5ca04ef48: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1084;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1084;

    // 0x90f0bae5ca04ef4a: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1085;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1085;

    // 0x90f0bae5ca04ef4c: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1086;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1086;

    // 0x90f0bae5ca04ef4e: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1087;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1087;

    // 0x90f0bae5ca04ef50: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1088;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1088;

    // 0x90f0bae5ca04ef52: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1089;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1089;

    // 0x90f0bae5ca04ef54: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1090;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1090;

    // 0x90f0bae5ca04ef56: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1091;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1091;

    // 0x90f0bae5ca04ef58: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1092;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1092;

    // 0x90f0bae5ca04ef5a: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1093;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1093;

    // 0x90f0bae5ca04ef5c: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1094;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1094;

    // 0x90f0bae5ca04ef5e: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1095;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1095;

    // 0x90f0bae5ca04ef60: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1096;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1096;

    // 0x90f0bae5ca04ef62: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1097;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1097;

    // 0x90f0bae5ca04ef64: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1098;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1098;

    // 0x90f0bae5ca04ef66: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1099;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1099;

    // 0x90f0bae5ca04ef68: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1100;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1100;

    // 0x90f0bae5ca04ef6a: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1101;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1101;

    // 0x90f0bae5ca04ef6c: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1102;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1102;

    // 0x90f0bae5ca04ef6e: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1103;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1103;

    // 0x90f0bae5ca04ef70: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1104;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1104;

    // 0x90f0bae5ca04ef72: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1105;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1105;

    // 0x90f0bae5ca04ef74: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1106;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1106;

    // 0x90f0bae5ca04ef76: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1107;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1107;

    // 0x90f0bae5ca04ef78: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1108;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1108;

    // 0x90f0bae5ca04ef7a: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1109;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1109;

    // 0x90f0bae5ca04ef7c: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1110;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1110;

    // 0x90f0bae5ca04ef7e: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1111;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1111;

    // 0x90f0bae5ca04ef80: add byte ptr [rax], al
    *(uint8_t*)0x90f0bae5ca04ef30 = t1112;
    *(uint8_t*)0x90f0bae5ca04ef30 = t1112;
```
