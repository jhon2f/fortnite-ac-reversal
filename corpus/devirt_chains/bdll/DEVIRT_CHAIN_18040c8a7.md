# Devirtualized pseudocode — chain bdll_18040c8a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c8a7` |
| seed | `0x6b3e73b2727b7a52` |
| insns_emulated | `3685` |
| expected_insns | `1018` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x56288e07fc88a693` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 6413 |
| stmts after lifting | 2332 |
| constant-only writes before fold | 893 |
| constant-only writes after fold  | 893 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 463 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000578
   rdx = 0x5387c07f65ceb628
   r12 = 0x6000000004c8
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x56288e07fc88a695
```

## CSE common sub-expressions

```
    t1 = (v2853 - v2866)
    t2 = (v2880 ^ v2878)
    t3 = (v2882 * v2878)
    t4 = (v2893 >> 0x3c)
    t5 = (v2902 >> 0x20)
    t6 = (v2904 >> (zext<64>(extract<7:0>(v2895)) & 0x3f))
    t7 = (v2911 ^ v2889)
    t8 = (v2933 * v2878)
    t9 = (v2946 ^ v2944)
   t10 = (v2948 * v2944)
   t11 = (v2959 >> 0x3c)
   t12 = (v2968 >> 0x20)
   t13 = (v2970 >> (zext<64>(extract<7:0>(v2961)) & 0x3f))
   t14 = (v2977 ^ v2955)
   t15 = (v2984 * v2944)
   t16 = (v2991 ^ v2940)
   t17 = (v3002 ^ v2995)
   t18 = (v3013 ^ v3011)
   t19 = (v3015 * v3011)
   t20 = (v3026 >> 0x3c)
   t21 = (v3035 >> 0x20)
   t22 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t23 = (v3044 ^ v3022)
   t24 = (v3051 * v3011)
   t25 = (v3058 ^ v2940)
   t26 = (v3080 ^ v3062)
   t27 = (v3082 | v3004)
   t28 = concat(0x0, ((v3101 == 1) ? 0x1 : 0x0))
   t29 = (v3107 ^ v3105)
   t30 = (v3109 * v3105)
   t31 = (v3120 >> 0x3c)
   t32 = (v3129 >> 0x20)
   t33 = (v3131 >> (zext<64>(extract<7:0>(v3122)) & 0x3f))
   t34 = (v3138 ^ v3116)
   t35 = (v3145 * v3105)
   t36 = (v3152 ^ v2940)
   t37 = concat(0x0, ((v3171 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3190)
   t39 = (v3259 * v3198)
   t40 = (v3261 + v2234)
   t41 = zext<?>(v3299)
   t42 = zext<?>(v3308)
   t43 = zext<?>(v3313)
   t44 = zext<?>(v3322)
   t45 = (v3359 >> 0x16)
   t46 = concat(0x0, (((~(v3390) & ~(v3394)) == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v3410 == 0) ? 0x1 : 0x0))
   t48 = zext<?>(v3414)
   t49 = zext<?>(v3423)
   t50 = zext<?>(v3426)
   t51 = zext<?>(v3435)
   t52 = zext<?>(v3444)
   t53 = (v3436 << 0x16)
   t54 = (v3323 | v3452)
   t55 = zext<?>(v3466)
   t56 = (v3484 >> 0x2c)
   t57 = concat(0x0, ((v3514 == 0) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v3514 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3520)
   t60 = zext<?>(v3528)
   t61 = concat(0x0, (((~(v3545) & ~(v3549)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v3569)
   t64 = zext<?>(v3577)
   t65 = zext<?>(v3585)
   t66 = zext<?>(v3594)
   t67 = zext<?>(v3603)
   t68 = (v3612 & v3459)
   t69 = (v3604 << 0x2c)
   t70 = (v3614 | v3621)
   t71 = (v3637 ^ v3635)
   t72 = (v3639 * v3635)
   t73 = (v3650 >> 0x3c)
   t74 = (v3659 >> 0x20)
   t75 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t76 = (v3668 ^ v3646)
   t77 = (v3675 * v3635)
   t78 = (v3690 ^ v3688)
   t79 = (v3692 * v3688)
   t80 = (v3703 >> 0x3c)
   t81 = (v3712 >> 0x20)
   t82 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t83 = (v3721 ^ v3699)
   t84 = (v3728 * v3688)
   t85 = (v3735 ^ v3686)
   t86 = (v3746 ^ v3739)
   t87 = (v3757 ^ v3755)
   t88 = (v3759 * v3755)
   t89 = (v3770 >> 0x3c)
   t90 = (v3779 >> 0x20)
   t91 = (v3781 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t92 = (v3788 ^ v3766)
   t93 = (v3795 * v3755)
   t94 = (v3802 ^ v3686)
   t95 = (v3824 ^ v3806)
   t96 = (v3826 | v3748)
   t97 = concat(0x0, ((v3845 == 1) ? 0x1 : 0x0))
   t98 = (v3851 ^ v3849)
   t99 = (v3853 * v3849)
  t100 = (v3864 >> 0x3c)
  t101 = (v3873 >> 0x20)
  t102 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
  t103 = (v3882 ^ v3860)
  t104 = (v3889 * v3849)
  t105 = (v3896 ^ v3686)
  t106 = concat(0x0, ((v3915 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4031)
  t108 = (v4052 - v3220)
  t109 = (v4054 + v4045)
  t110 = (v3251 * v4039)
  t111 = (v4062 - v4070)
  t112 = (v4093 + v4085)
  t113 = (v4070 + v3220)
  t114 = (v4128 * v4039)
  t115 = (v4136 + v3220)
  t116 = (v4216 * v4019)
  t117 = zext<?>(v4230)
  t118 = zext<?>(v4233)
  t119 = zext<?>(v4241)
  t120 = zext<?>(v4244)
  t121 = (v4274 >> 0x19)
  t122 = zext<?>(v4283)
  t123 = zext<?>(v4286)
  t124 = zext<?>(v4319)
  t125 = (v4320 << 0x19)
  t126 = (v4245 | v4330)
  t127 = (v4224 >> 0x32)
  t128 = zext<?>(v4360)
  t129 = zext<?>(v4369)
  t130 = (v4424 << 0x32)
  t131 = (v4337 & v4439)
  t132 = (v4441 | v4432)
  t133 = (v4457 ^ v4455)
  t134 = (v4459 * v4455)
  t135 = (v4470 >> 0x3c)
  t136 = (v4479 >> 0x20)
  t137 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
  t138 = (v4488 ^ v4466)
  t139 = (v4495 * v4455)
  t140 = (v4508 ^ v4506)
  t141 = (v4510 * v4506)
  t142 = (v4521 >> 0x3c)
  t143 = (v4530 >> 0x20)
  t144 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
  t145 = (v4539 ^ v4517)
  t146 = (v4546 * v4506)
  t147 = (v4553 ^ v4502)
  t148 = (v4564 ^ v4557)
  t149 = (v4575 ^ v4573)
  t150 = (v4577 * v4573)
  t151 = (v4588 >> 0x3c)
  t152 = (v4597 >> 0x20)
  t153 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
  t154 = (v4606 ^ v4584)
  t155 = (v4613 * v4573)
  t156 = (v4620 ^ v4502)
  t157 = (v4631 ^ v4624)
  t158 = (v4633 | v4566)
  t159 = concat(0x0, ((v4652 == 1) ? 0x1 : 0x0))
  t160 = (v4658 ^ v4656)
  t161 = (v4660 * v4656)
  t162 = (v4671 >> 0x3c)
  t163 = (v4680 >> 0x20)
  t164 = (v4682 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
  t165 = (v4689 ^ v4667)
  t166 = (v4696 * v4656)
  t167 = (v4703 ^ v4502)
  t168 = concat(0x0, ((v4722 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v4728)
  t170 = (v4197 * v4729)
  t171 = zext<?>(v4762)
  t172 = zext<?>(v4792)
  t173 = (v4800 >> 0x19)
  t174 = concat(0x0, (((~(v4829) & ~(v4833)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v4853)
  t176 = (v4872 << 0x19)
  t177 = (v4793 | v4882)
  t178 = zext<?>(v4896)
  t179 = (v4019 >> 0x32)
  t180 = concat(0x0, ((v4932 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v4936)
  t182 = concat(0x0, (((~(v4976) & ~(v4980)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v4984)
  t184 = zext<?>(v5039)
  t185 = (v4889 & v5056)
  t186 = (v5048 << 0x32)
  t187 = (v5058 | v5065)
  t188 = (v5081 ^ v5079)
  t189 = (v5083 * v5079)
  t190 = (v5094 >> 0x3c)
  t191 = (v5103 >> 0x20)
  t192 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t193 = (v5121 ^ v5119)
  t194 = (v5123 * v5119)
  t195 = (v5134 >> 0x3c)
  t196 = (v5143 >> 0x20)
  t197 = (v5145 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
  t198 = (v5112 ^ v5090)
  t199 = (v5159 * v5079)
  t200 = (v5152 ^ v5130)
  t201 = (v5170 * v5119)
  t202 = (v5177 ^ v5166)
  t203 = (v5188 ^ v5181)
  t204 = (v5212 ^ v5210)
  t205 = (v5214 * v5210)
  t206 = (v5225 >> 0x3c)
  t207 = (v5234 >> 0x20)
  t208 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
  t209 = (v5243 ^ v5221)
  t210 = (v5250 * v5210)
  t211 = (v5257 ^ v5166)
  t212 = (v5268 ^ v5261)
  t213 = (v5270 | v5197)
  t214 = concat(0x0, ((v5300 == 1) ? 0x1 : 0x0))
  t215 = (v5306 ^ v5304)
  t216 = (v5308 * v5304)
  t217 = (v5319 >> 0x3c)
  t218 = (v5328 >> 0x20)
  t219 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t220 = (v5337 ^ v5315)
  t221 = (v5344 * v5304)
  t222 = (v5351 ^ v5166)
  t223 = (v5362 ^ v5355)
  t224 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v5386)
  t226 = (v5434 - v4136)
  t227 = (v5426 * v4729)
  t228 = (v5450 - v5454)
  t229 = (v5442 + v5454)
  t230 = (v5472 + v5464)
  t231 = (v5484 ^ v5482)
  t232 = (v5486 * v5482)
  t233 = (v5497 >> 0x3c)
  t234 = (v5506 >> 0x20)
  t235 = (v5508 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
  t236 = (v5456 * v5387)
  t237 = (v5474 + v5522)
  t238 = (v5515 ^ v5493)
  t239 = (v5545 * v5482)
  t240 = (v5552 ^ v2940)
  t241 = (v3628 ^ v5574)
  t242 = (v5576 * v5574)
  t243 = (v5587 >> 0x3c)
  t244 = (v5596 >> 0x20)
  t245 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
  t246 = (v5605 ^ v5583)
  t247 = (v5612 * v5574)
  t248 = (v5619 ^ v3686)
  t249 = (v5641 + v5556)
  t250 = (v5643 * v3191)
  t251 = (v5623 - v5651)
  t252 = (v4448 ^ v5663)
  t253 = (v5665 * v5663)
  t254 = (v5676 >> 0x3c)
  t255 = (v5685 >> 0x20)
  t256 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
  t257 = (v5701 + v5655)
  t258 = (v5703 * v4039)
  t259 = (v5715 - v5651)
  t260 = (v5717 - v5711)
  t261 = (v5694 ^ v5672)
  t262 = (v5733 * v5663)
  t263 = (v5740 ^ v4502)
  t264 = (v5796 - v5788)
  t265 = (v5798 - v5651)
  t266 = (v5814 + v5806)
  t267 = (v5072 ^ v5824)
  t268 = (v5826 * v5824)
  t269 = (v5837 >> 0x3c)
  t270 = (v5846 >> 0x20)
  t271 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t272 = (v5855 ^ v5833)
  t273 = (v5862 * v5824)
  t274 = (v5869 ^ v5166)
  t275 = (v5915 - v5651)
  t276 = (v5917 - v5788)
  t277 = (v5947 ^ v5943)
  t278 = (v5949 * v5943)
  t279 = (v5960 >> 0x3c)
  t280 = (v5969 >> 0x20)
  t281 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t282 = (v5985 + v5935)
  t283 = (v5978 ^ v5956)
  t284 = (v5995 * v5943)
  t285 = (v6008 ^ v6006)
  t286 = (v6010 * v6006)
  t287 = (v6021 >> 0x3c)
  t288 = (v6030 >> 0x20)
  t289 = (v6032 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
  t290 = (v6039 ^ v6017)
  t291 = (v6046 * v6006)
  t292 = (v6002 ^ v6053)
  t293 = (v6064 ^ v6057)
  t294 = (v6075 ^ v6073)
  t295 = (v6077 * v6073)
  t296 = (v6088 >> 0x3c)
  t297 = (v6097 >> 0x20)
  t298 = (v6099 >> (zext<64>(extract<7:0>(v6090)) & 0x3f))
  t299 = (v6106 ^ v6084)
  t300 = (v6113 * v6073)
  t301 = (v6120 ^ v6053)
  t302 = (v6133 ^ v6131)
  t303 = (v6135 * v6131)
  t304 = (v6146 >> 0x3c)
  t305 = (v6155 >> 0x20)
  t306 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t307 = (v6171 ^ v6124)
  t308 = (v6173 | v6066)
  t309 = (v6164 ^ v6142)
  t310 = (v6187 * v6131)
  t311 = (v6194 ^ v6053)
  t312 = (v6205 ^ v6198)
  t313 = (v6207 | v6180)
  t314 = concat(0x0, ((v6273 == 1) ? 0x1 : 0x0))
  t315 = (v5945 ^ v6279)
  t316 = (v6281 * v6279)
  t317 = (v6292 >> 0x3c)
  t318 = (v6301 >> 0x20)
  t319 = (v6303 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
  t320 = (v6310 ^ v6288)
  t321 = (v6324 * v6279)
  t322 = (v6331 ^ v6053)
  t323 = (v6335 - v5788)
  t324 = (v6342 - v5651)
  t325 = (v6374 + v6366)
  t326 = (v5925 + v6405)
  t327 = (v6478 + v6470)
  t328 = (v5651 + v3928)
  t329 = (v6488 + v5788)
  t330 = (v6528 + v6520)
  t331 = (v6574 | v5190)
  t332 = (v6583 - v6585)
  t333 = (v6576 | v5270)
  t334 = concat(0x0, ((v6622 == 0) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v6405), 0x1)
  t336 = concat(0x0, (((v6622 == 0) ? 0x1 : 0x0) | 0x1))
  t337 = zext<?>(v6678)
  t338 = zext<?>(v6681)
  t339 = (v6707 * v6689)
  t340 = (v6709 + v6585)
  t341 = (v6749 - v6753)
  t342 = (v6763 + v6755)
  t343 = (v6783 - v6775)
  t344 = (v6785 + v6795)
  t345 = (v6797 * v3191)
  t346 = -(v6753)
  t347 = (v6765 * v6813)
  t348 = (v6805 - v6815)
  t349 = (v6815 + v6753)
  t350 = -(v6870)
  t351 = (v6886 - v6753)
  t352 = (v6917 - v6799)
  t353 = (v6925 + v6795)
  t354 = (v6933 * v6813)
  t355 = (v6799 + v6941)
  t356 = (v6981 - v6979)
  t357 = (v6785 - v6979)
  t358 = (v7007 - v6979)
  t359 = (v6983 + v6795)
  t360 = (v7037 + v7017)
  t361 = (v7051 * v3191)
  t362 = (v6999 - v7053)
  t363 = (v7068 + v7017)
  t364 = (v7076 * v7084)
  t365 = (v7053 + v7086)
  t366 = (v7120 - v7101)
  t367 = (v7122 + v7130)
  t368 = (v6983 + v7153)
  t369 = (v7037 + v7153)
  t370 = (v7177 + v7153)
  t371 = (v6799 + v7195)
  t372 = (v7203 + v6941)
  t373 = (v7320 + v5623)
  t374 = (v7328 * v7084)
  t375 = (v7353 * v7355)
  t376 = (v7361 + v7357)
  t377 = (v7363 * v7340)
  t378 = (v7371 | v7355)
  t379 = (v7384 - v7386)
  t380 = (v7377 * v7388)
  t381 = (v7386 + v7396)
  t382 = (v6819 - v7396)
  t383 = (v7388 - v7396)
  t384 = (v7535 - v7533)
  t385 = (v7537 * v6689)
  t386 = (v7545 + v7533)
  t387 = (v7570 - v7336)
  t388 = (v7588 + v7580)
  t389 = (v7590 + v5744)
  t390 = (v7357 - v7373)
  t391 = (v7626 + v7618)
  t392 = (v7648 + v7640)
  t393 = (v7021 - v7053)
  t394 = (v7669 - v7086)
  t395 = (v7195 + v7101)
  t396 = (v7580 + v6405)
  t397 = (v7860 + v5873)
  t398 = (v7884 + v7876)
  t399 = (v7902 + v7894)
  t400 = (v7572 + v5556)
  t401 = (v7962 + v7954)
  t402 = (v7984 + v7976)
  t403 = (v8006 + v7998)
  t404 = (v7373 + v3265)
  t405 = (v8060 + v6553)
  t406 = (v8076 + v8068)
  t407 = (v8130 * v8264)
  t408 = (v8270 >> 0x20)
  t409 = (v8279 >> 0x3c)
  t410 = (v8272 >> (zext<64>(extract<7:0>(v8281)) & 0x3f))
  t411 = (v8288 ^ v8266)
  t412 = (v8295 * v8264)
  t413 = (v8302 ^ v8260)
  t414 = (0xb0 + v8262)
  t415 = (v8315 * v8306)
  t416 = (v8321 ^ v8260)
  t417 = (v8323 ^ v8317)
  t418 = (v8337 * v8306)
  t419 = (v8343 - v8339)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2050)
  t428 = extract<55:48>(v2050)
  t429 = extract<47:40>(v2050)
  t430 = extract<39:32>(v2050)
  t431 = extract<31:24>(v2050)
  t432 = extract<23:16>(v2050)
  t433 = extract<15:8>(v2050)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2247)
  t477 = extract<55:48>(v2247)
  t478 = extract<47:40>(v2247)
  t479 = extract<39:32>(v2247)
  t480 = extract<31:24>(v2247)
  t481 = extract<23:16>(v2247)
  t482 = extract<15:8>(v2247)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2853)
  t505 = extract<55:48>(v2853)
  t506 = extract<47:40>(v2853)
  t507 = extract<39:32>(v2853)
  t508 = extract<31:24>(v2853)
  t509 = extract<23:16>(v2853)
  t510 = extract<15:8>(v2853)
  t511 = extract<63:56>(v2940)
  t512 = extract<55:48>(v2940)
  t513 = extract<47:40>(v2940)
  t514 = extract<39:32>(v2940)
  t515 = extract<31:24>(v2940)
  t516 = extract<23:16>(v2940)
  t517 = extract<15:8>(v2940)
  t518 = (v3156 - v3163)
  t519 = (extract<31:0>(v3188) & extract<31:0>(v3103))
  t520 = extract<63:56>(v3191)
  t521 = extract<55:48>(v3191)
  t522 = extract<47:40>(v3191)
  t523 = extract<39:32>(v3191)
  t524 = extract<31:24>(v3190)
  t525 = extract<23:16>(v3190)
  t526 = extract<15:8>(v3190)
  t527 = extract<63:56>(v3265)
  t528 = extract<55:48>(v3265)
  t529 = extract<47:40>(v3265)
  t530 = extract<39:32>(v3265)
  t531 = extract<31:24>(v3265)
  t532 = extract<23:16>(v3265)
  t533 = extract<15:8>(v3265)
  t534 = (0x400 - extract<31:0>(v2792))
  t535 = extract<31:0>(v2792)
  t536 = -(v3308)
  t537 = (v3299 & 0x3fffff)
  t538 = extract<63:56>(v3311)
  t539 = extract<55:48>(v3311)
  t540 = extract<47:40>(v3311)
  t541 = extract<39:32>(v3311)
  t542 = extract<31:24>(v3311)
  t543 = extract<23:16>(v3311)
  t544 = extract<15:8>(v3311)
  t545 = (0x400 - v3322)
  t546 = (v3313 & 0x3fffff)
  t547 = (extract<31:0>(v3374) + extract<31:0>(v3412))
  t548 = extract<31:0>(v3396)
  t549 = (v3423 - v3414)
  t550 = (0x1800000 + v3426)
  t551 = (0x3fffff & v3435)
  t552 = -(v3414)
  t553 = (v3466 & 0x3fffff)
  t554 = (extract<31:0>(v3518) & extract<31:0>(v3412))
  t555 = (v3520 | extract<31:0>(v3516))
  t556 = -(v3444)
  t557 = (v3426 & 0x3fffff)
  t558 = (extract<31:0>(v3567) & extract<31:0>(v3396))
  t559 = (v3569 | extract<31:0>(v3551))
  t560 = (v3528 + extract<31:0>(v3486))
  t561 = (0x6 - v3585)
  t562 = (v3594 + v3577)
  t563 = extract<63:56>(v3686)
  t564 = extract<55:48>(v3686)
  t565 = extract<47:40>(v3686)
  t566 = extract<39:32>(v3686)
  t567 = extract<31:24>(v3686)
  t568 = extract<23:16>(v3686)
  t569 = extract<15:8>(v3686)
  t570 = (v3900 - v3907)
  t571 = extract<63:56>(v3941)
  t572 = extract<55:48>(v3941)
  t573 = extract<47:40>(v3941)
  t574 = extract<39:32>(v3941)
  t575 = extract<31:24>(v3941)
  t576 = extract<23:16>(v3941)
  t577 = extract<15:8>(v3941)
  t578 = extract<63:56>(v3954)
  t579 = extract<55:48>(v3954)
  t580 = extract<47:40>(v3954)
  t581 = extract<39:32>(v3954)
  t582 = extract<31:24>(v3954)
  t583 = extract<23:16>(v3954)
  t584 = extract<15:8>(v3954)
  t585 = extract<63:56>(v3967)
  t586 = extract<55:48>(v3967)
  t587 = extract<47:40>(v3967)
  t588 = extract<39:32>(v3967)
  t589 = extract<31:24>(v3967)
  t590 = extract<23:16>(v3967)
  t591 = extract<15:8>(v3967)
  t592 = extract<63:56>(v3980)
  t593 = extract<55:48>(v3980)
  t594 = extract<47:40>(v3980)
  t595 = extract<39:32>(v3980)
  t596 = extract<31:24>(v3980)
  t597 = extract<23:16>(v3980)
  t598 = extract<15:8>(v3980)
  t599 = extract<63:56>(v3993)
  t600 = extract<55:48>(v3993)
  t601 = extract<47:40>(v3993)
  t602 = extract<39:32>(v3993)
  t603 = extract<31:24>(v3993)
  t604 = extract<23:16>(v3993)
  t605 = extract<15:8>(v3993)
  t606 = extract<63:56>(v4006)
  t607 = extract<55:48>(v4006)
  t608 = extract<47:40>(v4006)
  t609 = extract<39:32>(v4006)
  t610 = extract<31:24>(v4006)
  t611 = extract<23:16>(v4006)
  t612 = extract<15:8>(v4006)
  t613 = (extract<31:0>(v4029) & extract<31:0>(v3847))
  t614 = extract<63:56>(v4039)
  t615 = extract<55:48>(v4039)
  t616 = extract<47:40>(v4039)
  t617 = extract<39:32>(v4039)
  t618 = extract<31:24>(v4031)
  t619 = extract<23:16>(v4031)
  t620 = extract<15:8>(v4031)
  t621 = extract<63:56>(v4136)
  t622 = extract<55:48>(v4136)
  t623 = extract<47:40>(v4136)
  t624 = extract<39:32>(v4136)
  t625 = extract<31:24>(v4136)
  t626 = extract<23:16>(v4136)
  t627 = extract<15:8>(v4136)
  t628 = extract<63:56>(v4160)
  t629 = extract<55:48>(v4160)
  t630 = extract<47:40>(v4160)
  t631 = extract<39:32>(v4160)
  t632 = extract<31:24>(v4160)
  t633 = extract<23:16>(v4160)
  t634 = extract<15:8>(v4160)
  t635 = extract<31:0>(v4224)
  t636 = (v4230 & 0x1ffffff)
  t637 = (v4241 & 0x1ffffff)
  t638 = extract<31:0>(v4276)
  t639 = (v4283 & 0x1ffffff)
  t640 = extract<31:0>(v4353)
  t641 = (v4319 & 0x1ffffff)
  t642 = (v4707 - v4714)
  t643 = (extract<31:0>(v4726) & extract<31:0>(v4654))
  t644 = extract<63:56>(v4729)
  t645 = extract<55:48>(v4729)
  t646 = extract<47:40>(v4729)
  t647 = extract<39:32>(v4729)
  t648 = extract<31:24>(v4728)
  t649 = extract<23:16>(v4728)
  t650 = extract<15:8>(v4728)
  t651 = extract<63:56>(v4747)
  t652 = extract<55:48>(v4747)
  t653 = extract<47:40>(v4747)
  t654 = extract<39:32>(v4747)
  t655 = extract<31:24>(v4747)
  t656 = extract<23:16>(v4747)
  t657 = extract<15:8>(v4747)
  t658 = extract<31:0>(v4019)
  t659 = (v4762 & 0x1ffffff)
  t660 = -(v4792)
  t661 = (extract<31:0>(v4802) + extract<31:0>(v4835))
  t662 = (v4853 & 0x1ffffff)
  t663 = (extract<31:0>(v4934) & extract<31:0>(v4835))
  t664 = -(v4896)
  t665 = (extract<31:0>(v4982) | v4936)
  t666 = (v4984 + extract<31:0>(v4904))
  t667 = extract<63:56>(v5190)
  t668 = extract<55:48>(v5190)
  t669 = extract<47:40>(v5190)
  t670 = extract<39:32>(v5190)
  t671 = extract<31:24>(v5190)
  t672 = extract<23:16>(v5190)
  t673 = extract<15:8>(v5190)
  t674 = extract<63:56>(v5270)
  t675 = extract<55:48>(v5270)
  t676 = extract<47:40>(v5270)
  t677 = extract<39:32>(v5270)
  t678 = extract<31:24>(v5270)
  t679 = extract<23:16>(v5270)
  t680 = extract<15:8>(v5270)
  t681 = extract<63:56>(v5364)
  t682 = extract<55:48>(v5364)
  t683 = extract<47:40>(v5364)
  t684 = extract<39:32>(v5364)
  t685 = extract<31:24>(v5364)
  t686 = extract<23:16>(v5364)
  t687 = extract<15:8>(v5364)
  t688 = (extract<31:0>(v5384) & extract<31:0>(v5302))
  t689 = extract<63:56>(v5387)
  t690 = extract<55:48>(v5387)
  t691 = extract<47:40>(v5387)
  t692 = extract<39:32>(v5387)
  t693 = extract<31:24>(v5386)
  t694 = extract<23:16>(v5386)
  t695 = extract<15:8>(v5386)
  t696 = extract<63:56>(v5526)
  t697 = extract<55:48>(v5526)
  t698 = extract<47:40>(v5526)
  t699 = extract<39:32>(v5526)
  t700 = extract<31:24>(v5526)
  t701 = extract<23:16>(v5526)
  t702 = extract<15:8>(v5526)
  t703 = extract<63:56>(v5556)
  t704 = extract<55:48>(v5556)
  t705 = extract<47:40>(v5556)
  t706 = extract<39:32>(v5556)
  t707 = extract<31:24>(v5556)
  t708 = extract<23:16>(v5556)
  t709 = extract<15:8>(v5556)
  t710 = extract<63:56>(v5623)
  t711 = extract<55:48>(v5623)
  t712 = extract<47:40>(v5623)
  t713 = extract<39:32>(v5623)
  t714 = extract<31:24>(v5623)
  t715 = extract<23:16>(v5623)
  t716 = extract<15:8>(v5623)
  t717 = extract<63:56>(v5744)
  t718 = extract<55:48>(v5744)
  t719 = extract<47:40>(v5744)
  t720 = extract<39:32>(v5744)
  t721 = extract<31:24>(v5744)
  t722 = extract<23:16>(v5744)
  t723 = extract<15:8>(v5744)
  t724 = extract<63:56>(v5873)
  t725 = extract<55:48>(v5873)
  t726 = extract<47:40>(v5873)
  t727 = extract<39:32>(v5873)
  t728 = extract<31:24>(v5873)
  t729 = extract<23:16>(v5873)
  t730 = extract<15:8>(v5873)
  t731 = extract<63:56>(v6405)
  t732 = extract<55:48>(v6405)
  t733 = extract<47:40>(v6405)
  t734 = extract<39:32>(v6405)
  t735 = extract<31:24>(v6405)
  t736 = extract<23:16>(v6405)
  t737 = extract<15:8>(v6405)
  t738 = extract<63:56>(v6553)
  t739 = extract<55:48>(v6553)
  t740 = extract<47:40>(v6553)
  t741 = extract<39:32>(v6553)
  t742 = extract<31:24>(v6553)
  t743 = extract<23:16>(v6553)
  t744 = extract<15:8>(v6553)
  t745 = (((v6622 == 0) ? 0x1 : 0x0) | 0x1)
  t746 = zext<?>(v6677)
  t747 = (v6678 & 0x1)
  t748 = extract<63:56>(v6689)
  t749 = extract<55:48>(v6689)
  t750 = extract<47:40>(v6689)
  t751 = extract<39:32>(v6689)
  t752 = extract<31:24>(v6681)
  t753 = extract<23:16>(v6681)
  t754 = extract<15:8>(v6681)
  t755 = extract<63:56>(v6561)
  t756 = extract<55:48>(v6561)
  t757 = extract<47:40>(v6561)
  t758 = extract<39:32>(v6561)
  t759 = extract<31:24>(v6561)
  t760 = extract<23:16>(v6561)
  t761 = extract<15:8>(v6561)
  t762 = extract<63:56>(v6721)
  t763 = extract<55:48>(v6721)
  t764 = extract<47:40>(v6721)
  t765 = extract<39:32>(v6721)
  t766 = extract<31:24>(v6721)
  t767 = extract<23:16>(v6721)
  t768 = extract<15:8>(v6721)
  t769 = extract<63:56>(v6821)
  t770 = extract<55:48>(v6821)
  t771 = extract<47:40>(v6821)
  t772 = extract<39:32>(v6821)
  t773 = extract<31:24>(v6821)
  t774 = extract<23:16>(v6821)
  t775 = extract<15:8>(v6821)
  t776 = extract<63:56>(v6857)
  t777 = extract<55:48>(v6857)
  t778 = extract<47:40>(v6857)
  t779 = extract<39:32>(v6857)
  t780 = extract<31:24>(v6857)
  t781 = extract<23:16>(v6857)
  t782 = extract<15:8>(v6857)
  t783 = extract<63:56>(v6898)
  t784 = extract<55:48>(v6898)
  t785 = extract<47:40>(v6898)
  t786 = extract<39:32>(v6898)
  t787 = extract<31:24>(v6898)
  t788 = extract<23:16>(v6898)
  t789 = extract<15:8>(v6898)
  t790 = extract<63:56>(v7053)
  t791 = extract<55:48>(v7053)
  t792 = extract<47:40>(v7053)
  t793 = extract<39:32>(v7053)
  t794 = extract<31:24>(v7053)
  t795 = extract<23:16>(v7053)
  t796 = extract<15:8>(v7053)
  t797 = extract<63:56>(v7086)
  t798 = extract<55:48>(v7086)
  t799 = extract<47:40>(v7086)
  t800 = extract<39:32>(v7086)
  t801 = extract<31:24>(v7086)
  t802 = extract<23:16>(v7086)
  t803 = extract<15:8>(v7086)
  t804 = extract<63:56>(v7101)
  t805 = extract<55:48>(v7101)
  t806 = extract<47:40>(v7101)
  t807 = extract<39:32>(v7101)
  t808 = extract<31:24>(v7101)
  t809 = extract<23:16>(v7101)
  t810 = extract<15:8>(v7101)
  t811 = extract<63:56>(v7132)
  t812 = extract<55:48>(v7132)
  t813 = extract<47:40>(v7132)
  t814 = extract<39:32>(v7132)
  t815 = extract<31:24>(v7132)
  t816 = extract<23:16>(v7132)
  t817 = extract<15:8>(v7132)
  t818 = extract<63:56>(v7297)
  t819 = extract<55:48>(v7297)
  t820 = extract<47:40>(v7297)
  t821 = extract<39:32>(v7297)
  t822 = extract<31:24>(v7297)
  t823 = extract<23:16>(v7297)
  t824 = extract<15:8>(v7297)
  t825 = extract<63:56>(v7336)
  t826 = extract<55:48>(v7336)
  t827 = extract<47:40>(v7336)
  t828 = extract<39:32>(v7336)
  t829 = extract<31:24>(v7336)
  t830 = extract<23:16>(v7336)
  t831 = extract<15:8>(v7336)
  t832 = extract<63:56>(v7512)
  t833 = extract<55:48>(v7512)
  t834 = extract<47:40>(v7512)
  t835 = extract<39:32>(v7512)
  t836 = extract<31:24>(v7512)
  t837 = extract<23:16>(v7512)
  t838 = extract<15:8>(v7512)
  t839 = extract<63:56>(v7549)
  t840 = extract<55:48>(v7549)
  t841 = extract<47:40>(v7549)
  t842 = extract<39:32>(v7549)
  t843 = extract<31:24>(v7549)
  t844 = extract<23:16>(v7549)
  t845 = extract<15:8>(v7549)
  t846 = extract<63:56>(v7756)
  t847 = extract<55:48>(v7756)
  t848 = extract<47:40>(v7756)
  t849 = extract<39:32>(v7756)
  t850 = extract<31:24>(v7756)
  t851 = extract<23:16>(v7756)
  t852 = extract<15:8>(v7756)
  t853 = extract<63:56>(v7841)
  t854 = extract<55:48>(v7841)
  t855 = extract<47:40>(v7841)
  t856 = extract<39:32>(v7841)
  t857 = extract<31:24>(v7841)
  t858 = extract<23:16>(v7841)
  t859 = extract<15:8>(v7841)
  t860 = extract<63:56>(v7916)
  t861 = extract<55:48>(v7916)
  t862 = extract<47:40>(v7916)
  t863 = extract<39:32>(v7916)
  t864 = extract<31:24>(v7916)
  t865 = extract<23:16>(v7916)
  t866 = extract<15:8>(v7916)
  t867 = extract<63:56>(v7935)
  t868 = extract<55:48>(v7935)
  t869 = extract<47:40>(v7935)
  t870 = extract<39:32>(v7935)
  t871 = extract<31:24>(v7935)
  t872 = extract<23:16>(v7935)
  t873 = extract<15:8>(v7935)
  t874 = extract<63:56>(v8136)
  t875 = extract<55:48>(v8136)
  t876 = extract<47:40>(v8136)
  t877 = extract<39:32>(v8136)
  t878 = extract<31:24>(v8136)
  t879 = extract<23:16>(v8136)
  t880 = extract<15:8>(v8136)
  t881 = extract<63:56>(v8140)
  t882 = extract<55:48>(v8140)
  t883 = extract<47:40>(v8140)
  t884 = extract<39:32>(v8140)
  t885 = extract<31:24>(v8140)
  t886 = extract<23:16>(v8140)
  t887 = extract<15:8>(v8140)
  t888 = extract<63:56>(v8156)
  t889 = extract<55:48>(v8156)
  t890 = extract<47:40>(v8156)
  t891 = extract<39:32>(v8156)
  t892 = extract<31:24>(v8156)
  t893 = extract<23:16>(v8156)
  t894 = extract<15:8>(v8156)
  t895 = extract<63:56>(v8114)
  t896 = extract<55:48>(v8114)
  t897 = extract<47:40>(v8114)
  t898 = extract<39:32>(v8114)
  t899 = extract<31:24>(v8114)
  t900 = extract<23:16>(v8114)
  t901 = extract<15:8>(v8114)
  t902 = extract<63:56>(v8148)
  t903 = extract<55:48>(v8148)
  t904 = extract<47:40>(v8148)
  t905 = extract<39:32>(v8148)
  t906 = extract<31:24>(v8148)
  t907 = extract<23:16>(v8148)
  t908 = extract<15:8>(v8148)
  t909 = extract<7:0>(v8339)
  t910 = (0x2 * extract<7:0>(v8339))
  t911 = (0x3 * extract<7:0>(v8339))
  t912 = (0x4 * extract<7:0>(v8339))
  t913 = (0x5 * extract<7:0>(v8339))
  t914 = (0x6 * extract<7:0>(v8339))
  t915 = (0x7 * extract<7:0>(v8339))
  t916 = (0x8 * extract<7:0>(v8339))
  t917 = (0x9 * extract<7:0>(v8339))
  t918 = (0xa * extract<7:0>(v8339))
  t919 = (0xb * extract<7:0>(v8339))
  t920 = (0xc * extract<7:0>(v8339))
  t921 = (0xd * extract<7:0>(v8339))
  t922 = (0xe * extract<7:0>(v8339))
  t923 = (0xf * extract<7:0>(v8339))
  t924 = (0x10 * extract<7:0>(v8339))
  t925 = (0x11 * extract<7:0>(v8339))
  t926 = (0x12 * extract<7:0>(v8339))
  t927 = (0x13 * extract<7:0>(v8339))
  t928 = (0x14 * extract<7:0>(v8339))
  t929 = (0x15 * extract<7:0>(v8339))
  t930 = (0x16 * extract<7:0>(v8339))
  t931 = (0x17 * extract<7:0>(v8339))
  t932 = (0x18 * extract<7:0>(v8339))
  t933 = (0x19 * extract<7:0>(v8339))
  t934 = (0x1a * extract<7:0>(v8339))
  t935 = (0x1b * extract<7:0>(v8339))
  t936 = (0x1c * extract<7:0>(v8339))
  t937 = (0x1d * extract<7:0>(v8339))
  t938 = (0x1e * extract<7:0>(v8339))
  t939 = (0x1f * extract<7:0>(v8339))
  t940 = (0x20 * extract<7:0>(v8339))
  t941 = (0x21 * extract<7:0>(v8339))
  t942 = (0x22 * extract<7:0>(v8339))
  t943 = (0x23 * extract<7:0>(v8339))
  t944 = (0x24 * extract<7:0>(v8339))
  t945 = (0x25 * extract<7:0>(v8339))
  t946 = (0x26 * extract<7:0>(v8339))
  t947 = (0x27 * extract<7:0>(v8339))
  t948 = (0x28 * extract<7:0>(v8339))
  t949 = (0x29 * extract<7:0>(v8339))
  t950 = (0x2a * extract<7:0>(v8339))
  t951 = (0x2b * extract<7:0>(v8339))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180076c3c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18119039f: mov rbp, rsp
    rbp = v2770;

    // 0x1811903a9: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1811903ae: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1811903e0: mov rdi, rdx
    rdi = v2838;

    // 0x1811903e7: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1811903fd: sub rax, rcx
    rax = t1;

    // 0x181190400: mov r8, rax
    r8 = v2868;

    // 0x18119040d: mov rsi, r9
    rsi = v2792;

    // 0x181190410: xor rsi, rdx
    rsi = t2;

    // 0x181190413: imul rsi, rdx
    rsi = t3;

    // 0x181190417: mov rcx, rsi
    rcx = v2889;

    // 0x18119041a: shr rcx, 0x3c
    rcx = t4;

    // 0x18119041e: mov rax, rsi
    rax = v2889;

    // 0x181190421: shr rax, 0x20
    rax = t5;

    // 0x181190425: shr rax, cl
    rax = t6;

    // 0x181190430: xor rax, rsi
    rax = t7;

    // 0x181190433: imul rax, rdx
    rax = t8;

    // 0x181190441: mov rsi, r9
    rsi = v2792;

    // 0x181190444: xor rsi, rdx
    rsi = t9;

    // 0x181190447: imul rsi, rdx
    rsi = t10;

    // 0x18119044b: mov rcx, rsi
    rcx = v2955;

    // 0x18119044e: shr rcx, 0x3c
    rcx = t11;

    // 0x181190452: mov rdi, rsi
    rdi = v2955;

    // 0x181190455: shr rdi, 0x20
    rdi = t12;

    // 0x181190459: shr rdi, cl
    rdi = t13;

    // 0x18119045c: xor rdi, rsi
    rdi = t14;

    // 0x18119045f: imul rdi, rdx
    rdi = t15;

    // 0x181190463: xor rdi, rax
    rdi = t16;

    // 0x181190470: xor rsi, rdi
    rsi = t17;

    // 0x18119047d: mov rdi, r9
    rdi = v2792;

    // 0x181190480: xor rdi, rdx
    rdi = t18;

    // 0x181190483: imul rdi, rdx
    rdi = t19;

    // 0x181190487: mov rcx, rdi
    rcx = v3022;

    // 0x18119048a: shr rcx, 0x3c
    rcx = t20;

    // 0x18119048e: mov r8, rdi
    r8 = v3022;

    // 0x181190491: shr r8, 0x20
    r8 = t21;

    // 0x181190495: shr r8, cl
    r8 = t22;

    // 0x181190498: xor r8, rdi
    r8 = t23;

    // 0x18119049b: imul r8, rdx
    r8 = t24;

    // 0x18119049f: xor r8, rax
    r8 = t25;

    // 0x1811904b0: xor rcx, r8
    rcx = t26;

    // 0x1811904b5: or rcx, rsi
    rcx = t27;

    // 0x1811904b8: sete dl
    rdx = t28;

    // 0x1811904c5: mov rdi, r9
    rdi = v2792;

    // 0x1811904c8: xor rdi, rsi
    rdi = t29;

    // 0x1811904cb: imul rdi, rsi
    rdi = t30;

    // 0x1811904cf: mov rcx, rdi
    rcx = v3116;

    // 0x1811904d2: shr rcx, 0x3c
    rcx = t31;

    // 0x1811904d6: mov r8, rdi
    r8 = v3116;

    // 0x1811904d9: shr r8, 0x20
    r8 = t32;

    // 0x1811904dd: shr r8, cl
    r8 = t33;

    // 0x1811904e0: xor r8, rdi
    r8 = t34;

    // 0x1811904e3: imul r8, rsi
    r8 = t35;

    // 0x1811904e7: xor r8, rax
    r8 = t36;

    // 0x1811904f7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181190508: sete al
    rax = t37;

    // 0x18119050b: and eax, edx
    rax = t38;

    // 0x18119050d: mov rdx, rax
    rdx = v3191;

    // 0x181190549: imul rax, rdx
    rax = t39;

    // 0x18119054d: add rax, qword ptr [r12 + 0x50]
    rax = t40;

    // 0x18119056e: sub ecx, r9d
    rcx = t41;

    // 0x181190571: mov r11d, r9d
    r11 = t42;

    // 0x181190574: mov rbx, r9
    rbx = v2792;

    // 0x181190577: neg r11d
    r11 = t43;

    // 0x18119057a: and ecx, esi
    rcx = t44;

    // 0x18119057c: mov rdx, rax
    rdx = v3284;

    // 0x18119058d: mov r14, rbx
    r14 = v3311;

    // 0x181190590: mov r15, rbx
    r15 = v3311;

    // 0x181190597: shr r14, 0x16
    r14 = t45;

    // 0x1811905a0: seta bl
    rbx = t46;

    // 0x1811905ad: setne r13b
    r13 = t47;

    // 0x1811905b1: add r14d, r13d
    r14 = t48;

    // 0x1811905b4: mov r11d, ebx
    r11 = t49;

    // 0x1811905b7: sub r11d, r14d
    r11 = t50;

    // 0x1811905ba: add edx, r11d
    rdx = t51;

    // 0x1811905bd: and esi, edx
    rsi = t52;

    // 0x1811905bf: shl rdx, 0x16
    rdx = t53;

    // 0x1811905c3: or rcx, rdx
    rcx = t54;

    // 0x1811905c6: neg r14d
    r14 = t55;

    // 0x1811905c9: mov r10, rax
    r10 = v3284;

    // 0x1811905d0: mov rdx, r15
    rdx = v3361;

    // 0x1811905d3: shr rdx, 0x2c
    rdx = t56;

    // 0x1811905d9: mov r15, r12
    r15 = v2673;

    // 0x1811905e6: setne al
    rax = t57;

    // 0x1811905e9: sete r12b
    r12 = t58;

    // 0x1811905ed: and r12d, r13d
    r12 = t59;

    // 0x1811905f0: or r12d, eax
    r12 = t60;

    // 0x1811905f8: seta al
    rax = t61;

    // 0x181190604: sete sil
    rsi = t62;

    // 0x181190608: and esi, ebx
    rsi = t63;

    // 0x18119060a: or esi, eax
    rsi = t64;

    // 0x18119060c: add r12d, edx
    r12 = t65;

    // 0x18119060f: sub r10d, r12d
    r10 = t66;

    // 0x181190612: add r10d, esi
    r10 = t67;

    // 0x18119061f: and r12, rcx
    r12 = t68;

    // 0x181190622: shl r10, 0x2c
    r10 = t69;

    // 0x181190626: or r12, r10
    r12 = t70;

    // 0x181190633: mov rdx, r12
    rdx = v3628;

    // 0x181190636: xor rdx, rax
    rdx = t71;

    // 0x181190639: imul rdx, rax
    rdx = t72;

    // 0x18119063d: mov rcx, rdx
    rcx = v3646;

    // 0x181190640: shr rcx, 0x3c
    rcx = t73;

    // 0x181190644: mov rsi, rdx
    rsi = v3646;

    // 0x181190647: shr rsi, 0x20
    rsi = t74;

    // 0x18119064b: shr rsi, cl
    rsi = t75;

    // 0x18119064e: xor rsi, rdx
    rsi = t76;

    // 0x181190651: imul rsi, rax
    rsi = t77;

    // 0x181190655: mov r9, rsi
    r9 = v3682;

    // 0x181190662: mov rdx, r12
    rdx = v3628;

    // 0x181190665: xor rdx, rax
    rdx = t78;

    // 0x181190668: imul rdx, rax
    rdx = t79;

    // 0x18119066c: mov rcx, rdx
    rcx = v3699;

    // 0x18119066f: shr rcx, 0x3c
    rcx = t80;

    // 0x181190673: mov rsi, rdx
    rsi = v3699;

    // 0x181190676: shr rsi, 0x20
    rsi = t81;

    // 0x18119067a: shr rsi, cl
    rsi = t82;

    // 0x18119067d: xor rsi, rdx
    rsi = t83;

    // 0x181190680: imul rsi, rax
    rsi = t84;

    // 0x181190684: xor rsi, r9
    rsi = t85;

    // 0x181190691: xor rax, rsi
    rax = t86;

    // 0x18119069e: mov rsi, r12
    rsi = v3628;

    // 0x1811906a1: xor rsi, rdx
    rsi = t87;

    // 0x1811906a4: imul rsi, rdx
    rsi = t88;

    // 0x1811906a8: mov rcx, rsi
    rcx = v3766;

    // 0x1811906ab: shr rcx, 0x3c
    rcx = t89;

    // 0x1811906af: mov r10, rsi
    r10 = v3766;

    // 0x1811906b2: shr r10, 0x20
    r10 = t90;

    // 0x1811906b6: shr r10, cl
    r10 = t91;

    // 0x1811906b9: xor r10, rsi
    r10 = t92;

    // 0x1811906bc: imul r10, rdx
    r10 = t93;

    // 0x1811906c0: xor r10, r9
    r10 = t94;

    // 0x1811906d1: xor rcx, r10
    rcx = t95;

    // 0x1811906d7: or rcx, rax
    rcx = t96;

    // 0x1811906da: sete r10b
    r10 = t97;

    // 0x1811906e8: mov rdx, r12
    rdx = v3628;

    // 0x1811906eb: xor rdx, rax
    rdx = t98;

    // 0x1811906ee: imul rdx, rax
    rdx = t99;

    // 0x1811906f2: mov rcx, rdx
    rcx = v3860;

    // 0x1811906f5: shr rcx, 0x3c
    rcx = t100;

    // 0x1811906f9: mov rsi, rdx
    rsi = v3860;

    // 0x1811906fc: shr rsi, 0x20
    rsi = t101;

    // 0x181190700: shr rsi, cl
    rsi = t102;

    // 0x181190703: xor rsi, rdx
    rsi = t103;

    // 0x181190706: imul rsi, rax
    rsi = t104;

    // 0x18119070a: xor rsi, r9
    rsi = t105;

    // 0x181190721: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x18119072b: mov rax, qword ptr [r15 + 0x38]
    rax = v2050;

    // 0x181190736: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x181190741: mov rcx, qword ptr [r15 + 0x80]
    rcx = v2049;

    // 0x18119074f: mov rax, qword ptr [r15 + 0xa0]
    rax = v2055;

    // 0x18119075a: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x181190768: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x181190776: mov r9, qword ptr [r15 + 0xf0]
    r9 = v2247;

    // 0x181190784: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2918;

    // 0x181190791: sete al
    rax = t106;

    // 0x181190794: and eax, r10d
    rax = t107;

    // 0x181190797: mov rsi, rax
    rsi = v4032;

    // 0x1811907a4: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x1811907ab: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2853;

    // 0x1811907b2: sub rcx, rdi
    rcx = t108;

    // 0x1811907b5: add rcx, rax
    rcx = t109;

    // 0x1811907b8: imul r8, rsi
    r8 = t110;

    // 0x1811907c3: sub rcx, r8
    rcx = t111;

    // 0x1811907d0: add rax, rcx
    rax = t112;

    // 0x1811907d3: add r8, rdi
    r8 = t113;

    // 0x1811907e6: imul rax, rsi
    rax = t114;

    // 0x1811907fb: add rax, rdi
    rax = t115;

    // 0x181190833: imul rcx, r9
    rcx = t116;

    // 0x18119083d: mov esi, ecx
    rsi = t117;

    // 0x18119083f: and esi, r10d
    rsi = t118;

    // 0x181190842: lea r14d, [rdx + rcx]
    r14 = t119;

    // 0x181190846: and r14d, r10d
    r14 = t120;

    // 0x181190849: mov rax, rdx
    rax = v4025;

    // 0x18119084c: mov r11, rdx
    r11 = v4025;

    // 0x181190857: mov rbx, rcx
    rbx = v4224;

    // 0x18119085a: shr rbx, 0x19
    rbx = t121;

    // 0x18119085e: mov edx, ebx
    rdx = t122;

    // 0x181190860: and edx, r10d
    rdx = t123;

    // 0x18119086e: add ebx, eax
    rbx = t124;

    // 0x181190870: mov esi, ebx
    rsi = t124;

    // 0x181190872: shl rbx, 0x19
    rbx = t125;

    // 0x181190876: or r14, rbx
    r14 = t126;

    // 0x181190879: mov rbx, r11
    rbx = v4254;

    // 0x181190880: shr rcx, 0x32
    rcx = t127;

    // 0x181190884: add ecx, ebx
    rcx = t128;

    // 0x181190886: and esi, r10d
    rsi = t129;

    // 0x18119089e: add edx, ecx
    rdx = t128;

    // 0x1811908a0: shl rdx, 0x32
    rdx = t130;

    // 0x1811908ae: and r14, rax
    r14 = t131;

    // 0x1811908b1: or r14, rdx
    r14 = t132;

    // 0x1811908be: mov rdx, r14
    rdx = v4448;

    // 0x1811908c1: xor rdx, rax
    rdx = t133;

    // 0x1811908c4: imul rdx, rax
    rdx = t134;

    // 0x1811908c8: mov rcx, rdx
    rcx = v4466;

    // 0x1811908cb: shr rcx, 0x3c
    rcx = t135;

    // 0x1811908cf: mov r13, rdx
    r13 = v4466;

    // 0x1811908d2: shr r13, 0x20
    r13 = t136;

    // 0x1811908d6: shr r13, cl
    r13 = t137;

    // 0x1811908d9: xor r13, rdx
    r13 = t138;

    // 0x1811908dc: imul r13, rax
    r13 = t139;

    // 0x1811908ea: mov rdx, r14
    rdx = v4448;

    // 0x1811908ed: xor rdx, rax
    rdx = t140;

    // 0x1811908f0: imul rdx, rax
    rdx = t141;

    // 0x1811908f4: mov rcx, rdx
    rcx = v4517;

    // 0x1811908f7: shr rcx, 0x3c
    rcx = t142;

    // 0x1811908fb: mov rsi, rdx
    rsi = v4517;

    // 0x1811908fe: shr rsi, 0x20
    rsi = t143;

    // 0x181190902: shr rsi, cl
    rsi = t144;

    // 0x181190905: xor rsi, rdx
    rsi = t145;

    // 0x181190908: imul rsi, rax
    rsi = t146;

    // 0x18119090c: xor rsi, r13
    rsi = t147;

    // 0x181190919: xor rdx, rsi
    rdx = t148;

    // 0x181190926: mov rsi, r14
    rsi = v4448;

    // 0x181190929: xor rsi, rax
    rsi = t149;

    // 0x18119092c: imul rsi, rax
    rsi = t150;

    // 0x181190930: mov rcx, rsi
    rcx = v4584;

    // 0x181190933: shr rcx, 0x3c
    rcx = t151;

    // 0x181190937: mov rdi, rsi
    rdi = v4584;

    // 0x18119093a: shr rdi, 0x20
    rdi = t152;

    // 0x18119093e: shr rdi, cl
    rdi = t153;

    // 0x181190941: xor rdi, rsi
    rdi = t154;

    // 0x181190944: imul rdi, rax
    rdi = t155;

    // 0x181190948: xor rdi, r13
    rdi = t156;

    // 0x181190955: xor rcx, rdi
    rcx = t157;

    // 0x18119095a: or rcx, rdx
    rcx = t158;

    // 0x18119095d: sete al
    rax = t159;

    // 0x18119096a: mov rsi, r14
    rsi = v4448;

    // 0x18119096d: xor rsi, rdx
    rsi = t160;

    // 0x181190970: imul rsi, rdx
    rsi = t161;

    // 0x181190974: mov rcx, rsi
    rcx = v4667;

    // 0x181190977: shr rcx, 0x3c
    rcx = t162;

    // 0x18119097b: mov rdi, rsi
    rdi = v4667;

    // 0x18119097e: shr rdi, 0x20
    rdi = t163;

    // 0x181190982: shr rdi, cl
    rdi = t164;

    // 0x181190985: xor rdi, rsi
    rdi = t165;

    // 0x181190988: imul rdi, rdx
    rdi = t166;

    // 0x18119098c: xor rdi, r13
    rdi = t167;

    // 0x1811909a1: sete cl
    rcx = t168;

    // 0x1811909a4: and ecx, eax
    rcx = t169;

    // 0x1811909aa: imul r8, rcx
    r8 = t170;

    // 0x1811909b2: mov r11d, r9d
    r11 = t171;

    // 0x1811909b5: mov r8, qword ptr [rbp - 0x60]
    r8 = v4115;

    // 0x1811909b9: sub r11d, r8d
    r11 = t171;

    // 0x1811909c4: and r11d, r10d
    r11 = t172;

    // 0x1811909c7: mov rbx, r9
    rbx = v4019;

    // 0x1811909ca: shr rbx, 0x19
    rbx = t173;

    // 0x1811909ce: mov rcx, r8
    rcx = v4765;

    // 0x1811909d1: mov rdx, r8
    rdx = v4765;

    // 0x1811909dd: seta al
    rax = t174;

    // 0x1811909e9: add ebx, eax
    rbx = t175;

    // 0x1811909eb: mov esi, ebx
    rsi = t175;

    // 0x1811909ed: sub esi, ecx
    rsi = t175;

    // 0x1811909ef: sub esi, r8d
    rsi = t175;

    // 0x1811909f2: mov edi, esi
    rdi = t175;

    // 0x1811909f4: shl rsi, 0x19
    rsi = t176;

    // 0x1811909f8: or r11, rsi
    r11 = t177;

    // 0x1811909fb: and edi, r10d
    rdi = t178;

    // 0x1811909fe: shr r9, 0x32
    r9 = t179;

    // 0x181190a02: mov rsi, rdx
    rsi = v4811;

    // 0x181190a11: sete dl
    rdx = t180;

    // 0x181190a14: and edx, eax
    rdx = t181;

    // 0x181190a22: seta al
    rax = t182;

    // 0x181190a25: or eax, edx
    rax = t183;

    // 0x181190a3b: add eax, r9d
    rax = t184;

    // 0x181190a3e: sub eax, edi
    rax = t184;

    // 0x181190a4a: and r11, rcx
    r11 = t185;

    // 0x181190a4d: shl rax, 0x32
    rax = t186;

    // 0x181190a51: or r11, rax
    r11 = t187;

    // 0x181190a5e: mov rsi, r11
    rsi = v5072;

    // 0x181190a61: xor rsi, rax
    rsi = t188;

    // 0x181190a64: imul rsi, rax
    rsi = t189;

    // 0x181190a68: mov rcx, rsi
    rcx = v5090;

    // 0x181190a6b: shr rcx, 0x3c
    rcx = t190;

    // 0x181190a6f: mov r10, rsi
    r10 = v5090;

    // 0x181190a72: shr r10, 0x20
    r10 = t191;

    // 0x181190a76: shr r10, cl
    r10 = t192;

    // 0x181190a83: mov r8, r11
    r8 = v5072;

    // 0x181190a86: xor r8, rdi
    r8 = t193;

    // 0x181190a89: imul r8, rdi
    r8 = t194;

    // 0x181190a8d: mov rcx, r8
    rcx = v5130;

    // 0x181190a90: shr rcx, 0x3c
    rcx = t195;

    // 0x181190a94: mov rbx, r8
    rbx = v5130;

    // 0x181190a97: shr rbx, 0x20
    rbx = t196;

    // 0x181190a9b: shr rbx, cl
    rbx = t197;

    // 0x181190a9e: xor r10, rsi
    r10 = t198;

    // 0x181190aa1: imul r10, rax
    r10 = t199;

    // 0x181190aa5: xor rbx, r8
    rbx = t200;

    // 0x181190aa8: imul rbx, rdi
    rbx = t201;

    // 0x181190aac: xor rbx, r10
    rbx = t202;

    // 0x181190ab9: xor rax, rbx
    rax = t203;

    // 0x181190abc: mov r8, rax
    r8 = v5190;

    // 0x181190ad0: mov rsi, r11
    rsi = v5072;

    // 0x181190ad3: xor rsi, rax
    rsi = t204;

    // 0x181190ad6: imul rsi, rax
    rsi = t205;

    // 0x181190ada: mov rcx, rsi
    rcx = v5221;

    // 0x181190add: shr rcx, 0x3c
    rcx = t206;

    // 0x181190ae1: mov rdi, rsi
    rdi = v5221;

    // 0x181190ae4: shr rdi, 0x20
    rdi = t207;

    // 0x181190ae8: shr rdi, cl
    rdi = t208;

    // 0x181190aeb: xor rdi, rsi
    rdi = t209;

    // 0x181190aee: imul rdi, rax
    rdi = t210;

    // 0x181190af2: xor rdi, r10
    rdi = t211;

    // 0x181190aff: xor rcx, rdi
    rcx = t212;

    // 0x181190b0b: or rcx, r8
    rcx = t213;

    // 0x181190b0e: sete al
    rax = t214;

    // 0x181190b1b: mov rdi, r11
    rdi = v5072;

    // 0x181190b1e: xor rdi, rsi
    rdi = t215;

    // 0x181190b21: imul rdi, rsi
    rdi = t216;

    // 0x181190b25: mov rcx, rdi
    rcx = v5315;

    // 0x181190b28: shr rcx, 0x3c
    rcx = t217;

    // 0x181190b2c: mov r8, rdi
    r8 = v5315;

    // 0x181190b2f: shr r8, 0x20
    r8 = t218;

    // 0x181190b33: shr r8, cl
    r8 = t219;

    // 0x181190b36: xor r8, rdi
    r8 = t220;

    // 0x181190b39: imul r8, rsi
    r8 = t221;

    // 0x181190b3d: xor r8, r10
    r8 = t222;

    // 0x181190b4a: xor rcx, r8
    rcx = t223;

    // 0x181190b5a: sete r9b
    r9 = t224;

    // 0x181190b5e: and r9d, eax
    r9 = t225;

    // 0x181190b6f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x181190b8a: sub r15, qword ptr [rbp - 0x58]
    r15 = t226;

    // 0x181190b8e: imul rax, qword ptr [rbp - 0x18]
    rax = t227;

    // 0x181190b93: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4747;

    // 0x181190b97: sub rax, rcx
    rax = t228;

    // 0x181190b9a: add r15, rcx
    r15 = t229;

    // 0x181190ba7: add rdx, r15
    rdx = t230;

    // 0x181190bb4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3311;

    // 0x181190bb8: xor rdi, rsi
    rdi = t231;

    // 0x181190bbb: imul rdi, rsi
    rdi = t232;

    // 0x181190bbf: mov rcx, rdi
    rcx = v5493;

    // 0x181190bc2: shr rcx, 0x3c
    rcx = t233;

    // 0x181190bc6: mov r8, rdi
    r8 = v5493;

    // 0x181190bc9: shr r8, 0x20
    r8 = t234;

    // 0x181190bcd: shr r8, cl
    r8 = t235;

    // 0x181190bd0: imul rax, r9
    rax = t236;

    // 0x181190bd4: add rdx, rax
    rdx = t237;

    // 0x181190bdb: xor r8, rdi
    r8 = t238;

    // 0x181190bde: imul r8, rsi
    r8 = t239;

    // 0x181190be2: xor r8, qword ptr [rbp - 0x40]
    r8 = t240;

    // 0x181190bf4: xor r12, rax
    r12 = t241;

    // 0x181190bf7: imul r12, rax
    r12 = t242;

    // 0x181190bfb: mov rcx, r12
    rcx = v5583;

    // 0x181190bfe: shr rcx, 0x3c
    rcx = t243;

    // 0x181190c02: mov rsi, r12
    rsi = v5583;

    // 0x181190c05: shr rsi, 0x20
    rsi = t244;

    // 0x181190c09: shr rsi, cl
    rsi = t245;

    // 0x181190c0c: xor rsi, r12
    rsi = t246;

    // 0x181190c0f: imul rsi, rax
    rsi = t247;

    // 0x181190c13: xor rsi, qword ptr [rbp - 0x50]
    rsi = t248;

    // 0x181190c28: add rax, r8
    rax = t249;

    // 0x181190c2b: imul rax, qword ptr [rbp - 0x70]
    rax = t250;

    // 0x181190c30: sub rsi, rax
    rsi = t251;

    // 0x181190c3d: xor r14, rdi
    r14 = t252;

    // 0x181190c40: imul r14, rdi
    r14 = t253;

    // 0x181190c44: mov rcx, r14
    rcx = v5672;

    // 0x181190c47: shr rcx, 0x3c
    rcx = t254;

    // 0x181190c4b: mov r9, r14
    r9 = v5672;

    // 0x181190c4e: shr r9, 0x20
    r9 = t255;

    // 0x181190c52: shr r9, cl
    r9 = t256;

    // 0x181190c5f: add rcx, rsi
    rcx = t257;

    // 0x181190c62: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t258;

    // 0x181190c74: sub rsi, rax
    rsi = t259;

    // 0x181190c77: sub rsi, rcx
    rsi = t260;

    // 0x181190c7a: xor r9, r14
    r9 = t261;

    // 0x181190c7d: imul r9, rdi
    r9 = t262;

    // 0x181190c81: xor r9, r13
    r9 = t263;

    // 0x181190c8a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x181190c99: add rsi, rcx
    rsi = v5711;

    // 0x181190c9c: mov rdi, r9
    rdi = v5744;

    // 0x181190c9f: sub rdi, rsi
    rdi = t264;

    // 0x181190ca2: sub rdi, rax
    rdi = t265;

    // 0x181190caf: add r8, rdi
    r8 = t266;

    // 0x181190cbc: xor r11, rdi
    r11 = t267;

    // 0x181190cbf: imul r11, rdi
    r11 = t268;

    // 0x181190cc3: mov rcx, r11
    rcx = v5833;

    // 0x181190cc6: shr rcx, 0x3c
    rcx = t269;

    // 0x181190cca: mov r9, r11
    r9 = v5833;

    // 0x181190ccd: shr r9, 0x20
    r9 = t270;

    // 0x181190cd1: shr r9, cl
    r9 = t271;

    // 0x181190cd4: xor r9, r11
    r9 = t272;

    // 0x181190cd7: imul r9, rdi
    r9 = t273;

    // 0x181190cdb: xor r9, r10
    r9 = t274;

    // 0x181190ce5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4729;

    // 0x181190cf4: mov rdx, r9
    rdx = v5873;

    // 0x181190cf7: sub rdx, rax
    rdx = t275;

    // 0x181190cfa: sub rdx, rsi
    rdx = t276;

    // 0x181190cfd: mov r9, rdx
    r9 = v5925;

    // 0x181190d00: sub r9, r8
    r9 = v5933;

    // 0x181190d0d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3311;

    // 0x181190d11: mov r11, r15
    r11 = v5945;

    // 0x181190d14: xor r11, r10
    r11 = t277;

    // 0x181190d17: imul r11, r10
    r11 = t278;

    // 0x181190d1b: mov rcx, r11
    rcx = v5956;

    // 0x181190d1e: shr rcx, 0x3c
    rcx = t279;

    // 0x181190d22: mov rbx, r11
    rbx = v5956;

    // 0x181190d25: shr rbx, 0x20
    rbx = t280;

    // 0x181190d29: shr rbx, cl
    rbx = t281;

    // 0x181190d36: add rdi, r9
    rdi = t282;

    // 0x181190d39: xor rbx, r11
    rbx = t283;

    // 0x181190d3c: imul rbx, r10
    rbx = t284;

    // 0x181190d4a: mov r11, r15
    r11 = v5945;

    // 0x181190d4d: xor r11, r10
    r11 = t285;

    // 0x181190d50: imul r11, r10
    r11 = t286;

    // 0x181190d54: mov rcx, r11
    rcx = v6017;

    // 0x181190d57: shr rcx, 0x3c
    rcx = t287;

    // 0x181190d5b: mov r9, r11
    r9 = v6017;

    // 0x181190d5e: shr r9, 0x20
    r9 = t288;

    // 0x181190d62: shr r9, cl
    r9 = t289;

    // 0x181190d65: xor r9, r11
    r9 = t290;

    // 0x181190d68: imul r9, r10
    r9 = t291;

    // 0x181190d6c: xor rbx, r9
    rbx = t292;

    // 0x181190d79: xor r10, rbx
    r10 = t293;

    // 0x181190d86: mov r14, r15
    r14 = v5945;

    // 0x181190d89: xor r14, r11
    r14 = t294;

    // 0x181190d8c: imul r14, r11
    r14 = t295;

    // 0x181190d90: mov rcx, r14
    rcx = v6084;

    // 0x181190d93: shr rcx, 0x3c
    rcx = t296;

    // 0x181190d97: mov rbx, r14
    rbx = v6084;

    // 0x181190d9a: shr rbx, 0x20
    rbx = t297;

    // 0x181190d9e: shr rbx, cl
    rbx = t298;

    // 0x181190da1: xor rbx, r14
    rbx = t299;

    // 0x181190da4: imul rbx, r11
    rbx = t300;

    // 0x181190da8: xor rbx, r9
    rbx = t301;

    // 0x181190db5: mov r14, r15
    r14 = v5945;

    // 0x181190db8: xor r14, r11
    r14 = t302;

    // 0x181190dbb: imul r14, r11
    r14 = t303;

    // 0x181190dbf: mov rcx, r14
    rcx = v6142;

    // 0x181190dc2: shr rcx, 0x3c
    rcx = t304;

    // 0x181190dc6: mov r12, r14
    r12 = v6142;

    // 0x181190dc9: shr r12, 0x20
    r12 = t305;

    // 0x181190dcd: shr r12, cl
    r12 = t306;

    // 0x181190dda: xor rcx, rbx
    rcx = t307;

    // 0x181190ddd: or rcx, r10
    rcx = t308;

    // 0x181190de0: xor r12, r14
    r12 = t309;

    // 0x181190de3: imul r12, r11
    r12 = t310;

    // 0x181190de7: xor r12, r9
    r12 = t311;

    // 0x181190df4: xor r10, r12
    r10 = t312;

    // 0x181190df7: mov r11, r13
    r11 = v5764;

    // 0x181190dfa: mov rbx, qword ptr [rbp - 8]
    rbx = v5526;

    // 0x181190e06: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5387;

    // 0x181190e0d: mov r14, r13
    r14 = v5764;

    // 0x181190e14: mov r13, rbx
    r13 = v6235;

    // 0x181190e1e: or r10, rcx
    r10 = t313;

    // 0x181190e21: sete r11b
    r11 = t314;

    // 0x181190e25: mov r12, r11
    r12 = v6275;

    // 0x181190e32: xor r15, r10
    r15 = t315;

    // 0x181190e35: imul r15, r10
    r15 = t316;

    // 0x181190e39: mov rcx, r15
    rcx = v6288;

    // 0x181190e3c: shr rcx, 0x3c
    rcx = t317;

    // 0x181190e40: mov r11, r15
    r11 = v6288;

    // 0x181190e43: shr r11, 0x20
    r11 = t318;

    // 0x181190e47: shr r11, cl
    r11 = t319;

    // 0x181190e4d: xor r11, r15
    r11 = t320;

    // 0x181190e50: imul r11, r10
    r11 = t321;

    // 0x181190e54: xor r11, r9
    r11 = t322;

    // 0x181190e57: sub r11, rsi
    r11 = t323;

    // 0x181190e5a: sub r11, rax
    r11 = t324;

    // 0x181190e5d: sub r11, r8
    r11 = v6350;

    // 0x181190e60: sub r11, rdi
    r11 = v6358;

    // 0x181190e6d: add r9, r11
    r9 = t325;

    // 0x181190e70: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x181190e80: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5744;

    // 0x181190e94: mov r11, rcx
    r11 = v6422;

    // 0x181190e9f: add rdx, rbx
    rdx = t326;

    // 0x181190ea2: sub rdx, r8
    rdx = v6446;

    // 0x181190ea5: sub rdx, rdi
    rdx = v6454;

    // 0x181190ea8: sub rdx, r9
    rdx = v6462;

    // 0x181190eb5: add rcx, rdx
    rcx = t327;

    // 0x181190eb8: add rax, qword ptr [rbp - 0xb0]
    rax = t328;

    // 0x181190ebf: add rax, rsi
    rax = t329;

    // 0x181190ec2: add rax, r8
    rax = v6496;

    // 0x181190ec5: add rax, rdi
    rax = v6504;

    // 0x181190ec8: add rax, r9
    rax = v6512;

    // 0x181190ed5: add rdx, rax
    rdx = t330;

    // 0x181190ee0: add rdx, rcx
    rdx = v6530;

    // 0x181190ee3: mov r8, rdx
    r8 = v6553;

    // 0x181190eed: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5364;

    // 0x181190ef4: or rcx, qword ptr [rbp - 0xc8]
    rcx = t331;

    // 0x181190efb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3941;

    // 0x181190f02: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3980;

    // 0x181190f06: sub rsi, rdi
    rsi = t332;

    // 0x181190f09: mov rax, r11
    rax = v6429;

    // 0x181190f0c: or rax, r12
    rax = v6317;

    // 0x181190f0f: mov r9, rax
    r9 = v6597;

    // 0x181190f16: or rcx, qword ptr [rbp - 0xd0]
    rcx = t333;

    // 0x181190f1d: mov rax, qword ptr [rbp - 0xf8]
    rax = v4160;

    // 0x181190f24: mov rcx, qword ptr [rbp - 8]
    rcx = v6218;

    // 0x181190f2c: setne cl
    rcx = t334;

    // 0x181190f39: mov rdx, r10
    rdx = v6384;

    // 0x181190f3f: mov bl, byte ptr [rbp - 0x98]
    rbx = t335;

    // 0x181190f45: or cl, bl
    rcx = t336;

    // 0x181190f54: movzx r10d, cl
    r10 = t337;

    // 0x181190f58: and r10d, edx
    r10 = t338;

    // 0x181190f5b: or r10, r9
    r10 = v6682;

    // 0x181190f62: mov rcx, rsi
    rcx = v6587;

    // 0x181190f65: imul rcx, r10
    rcx = t339;

    // 0x181190f69: add rcx, rdi
    rcx = t340;

    // 0x181190f6c: mov rdx, rcx
    rdx = v6713;

    // 0x181190f6f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3500;

    // 0x181190f8c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2853;

    // 0x181190f93: sub rcx, rdi
    rcx = t341;

    // 0x181190fa0: add r8, rcx
    r8 = t342;

    // 0x181190fa3: mov r15, qword ptr [rbp - 0x28]
    r15 = v3284;

    // 0x181190faa: mov r12, qword ptr [rbp - 0x90]
    r12 = v3954;

    // 0x181190fb1: sub r12, r15
    r12 = t343;

    // 0x181190fb4: mov rbx, r15
    rbx = v6775;

    // 0x181190fc1: lea rdx, [r12 + r14]
    rdx = t344;

    // 0x181190fc5: imul rdx, qword ptr [rbp - 0x70]
    rdx = t345;

    // 0x181190fca: mov r10, r11
    r10 = v6628;

    // 0x181190fcd: sub r11, rdi
    r11 = t346;

    // 0x181190fd0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4039;

    // 0x181190fd7: imul r8, r9
    r8 = t347;

    // 0x181190fdb: mov r15, r11
    r15 = v6805;

    // 0x181190fde: sub r11, r8
    r11 = t348;

    // 0x181190fe5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5766;

    // 0x181190ff4: lea rcx, [r8 + rdi]
    rcx = t349;

    // 0x181190ffc: add r8, r11
    r8 = v6815;

    // 0x181190fff: neg r8
    r8 = t350;

    // 0x181191002: mov rcx, r8
    rcx = v6878;

    // 0x181191005: sub rcx, rdi
    rcx = t351;

    // 0x181191008: mov r11, qword ptr [rbp - 0x60]
    r11 = v4115;

    // 0x18119100c: add rcx, r11
    rcx = v6888;

    // 0x181191019: sub r11, rdx
    r11 = t352;

    // 0x18119101c: add r11, r14
    r11 = t353;

    // 0x18119101f: imul r11, r9
    r11 = t354;

    // 0x181191023: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4025;

    // 0x18119102e: mov r9, rbx
    r9 = v6793;

    // 0x181191035: lea rdi, [rdx + r11]
    rdi = t355;

    // 0x181191039: mov rbx, rcx
    rbx = v6947;

    // 0x18119103c: sub rbx, rdi
    rbx = t356;

    // 0x18119103f: sub r12, rdi
    r12 = t357;

    // 0x181191045: mov r9, r10
    r9 = v6999;

    // 0x181191048: sub r9, rdi
    r9 = t358;

    // 0x18119104b: mov rdi, r14
    rdi = v6795;

    // 0x18119104e: mov r13, r14
    r13 = v6795;

    // 0x181191054: lea rax, [rbx + r14]
    rax = t359;

    // 0x18119105c: mov r14, r12
    r14 = v6991;

    // 0x18119105f: sub r14, rax
    r14 = v7035;

    // 0x181191062: lea r12, [r14 + rdi]
    r12 = t360;

    // 0x18119106b: mov rcx, r13
    rcx = v7021;

    // 0x18119106e: imul rcx, qword ptr [rbp - 0x70]
    rcx = t361;

    // 0x181191077: sub r10, rcx
    r10 = t362;

    // 0x18119107a: add r10, rdi
    r10 = t363;

    // 0x18119107d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4039;

    // 0x181191084: imul r10, rdi
    r10 = t364;

    // 0x18119108c: add rcx, r10
    rcx = t365;

    // 0x181191096: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6947;

    // 0x18119109a: sub rsi, rcx
    rsi = t366;

    // 0x1811910a7: add rsi, rcx
    rsi = t367;

    // 0x1811910ae: mov rsi, rcx
    rsi = v7130;

    // 0x1811910b1: sub rsi, r12
    rsi = v7151;

    // 0x1811910b4: add rbx, rsi
    rbx = t368;

    // 0x1811910b7: add r14, rsi
    r14 = t369;

    // 0x1811910ba: sub r9, rax
    r9 = v7009;

    // 0x1811910bd: add r9, rsi
    r9 = t370;

    // 0x1811910ce: add rdx, r10
    rdx = t371;

    // 0x1811910d1: add rdx, r11
    rdx = t372;

    // 0x1811910d4: sub rbx, rax
    rbx = v7161;

    // 0x1811910d7: add rdx, rax
    rdx = v7211;

    // 0x1811910da: add rdx, r12
    rdx = v7227;

    // 0x1811910dd: mov r11, qword ptr [rbp - 0x48]
    r11 = v6235;

    // 0x1811910e5: sub r14, rbx
    r14 = v7169;

    // 0x1811910e8: sub r9, rbx
    r9 = v7185;

    // 0x1811910eb: add rdx, rbx
    rdx = v7235;

    // 0x1811910f3: sub r9, r14
    r9 = v7257;

    // 0x1811910f6: add rdx, r14
    rdx = v7265;

    // 0x1811910fe: add rdx, r9
    rdx = v7285;

    // 0x181191101: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3500;

    // 0x18119111d: add rax, qword ptr [rbp - 0xe8]
    rax = t373;

    // 0x181191124: imul rax, rdi
    rax = t374;

    // 0x181191128: mov rsi, rdi
    rsi = v7084;

    // 0x181191139: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3191;

    // 0x18119113d: imul rdi, rdx
    rdi = t375;

    // 0x18119114b: add r12, rdi
    r12 = t376;

    // 0x18119114e: mov rax, rsi
    rax = v7340;

    // 0x181191151: imul r12, rsi
    r12 = t377;

    // 0x181191155: or rax, rdx
    rax = t378;

    // 0x181191158: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3967;

    // 0x18119115f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2853;

    // 0x181191166: sub rdx, rsi
    rdx = t379;

    // 0x181191169: imul rax, rdx
    rax = t380;

    // 0x18119116d: add rsi, rax
    rsi = t381;

    // 0x181191170: sub r15, rax
    r15 = t382;

    // 0x181191173: sub rdx, rax
    rdx = t383;

    // 0x181191176: mov rax, r15
    rax = v7408;

    // 0x181191179: mov r14, qword ptr [rbp - 0x50]
    r14 = v5766;

    // 0x181191181: add rsi, rax
    rsi = v7400;

    // 0x181191184: sub rdx, rax
    rdx = v7416;

    // 0x181191187: sub r15, rax
    r15 = v7408;

    // 0x18119118a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5893;

    // 0x18119118e: mov rax, r9
    rax = v7456;

    // 0x181191195: add rsi, rax
    rsi = v7432;

    // 0x181191198: sub r15, rax
    r15 = v7448;

    // 0x18119119b: sub rdx, rax
    rdx = v7440;

    // 0x1811911a2: add rsi, r15
    rsi = v7464;

    // 0x1811911a5: sub rdx, r15
    rdx = v7480;

    // 0x1811911ad: add rdx, rsi
    rdx = v7492;

    // 0x1811911b0: mov rsi, rcx
    rsi = v7305;

    // 0x1811911ba: mov rax, qword ptr [rbp - 0x110]
    rax = v3993;

    // 0x1811911c1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4006;

    // 0x1811911c8: sub rcx, rax
    rcx = t384;

    // 0x1811911cb: imul rcx, qword ptr [rbp - 0x38]
    rcx = t385;

    // 0x1811911d0: add rcx, rax
    rcx = t386;

    // 0x1811911e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3928;

    // 0x1811911ee: sub rcx, qword ptr [rbp - 0x28]
    rcx = t387;

    // 0x1811911fc: add rdx, rcx
    rdx = t388;

    // 0x1811911ff: add rdx, qword ptr [rbp - 0x58]
    rdx = t389;

    // 0x181191203: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6898;

    // 0x181191212: mov rax, r9
    rax = v7456;

    // 0x181191215: sub rdi, r12
    rdi = t390;

    // 0x181191222: add r11, rdi
    r11 = t391;

    // 0x181191229: sub rdi, r11
    rdi = v7618;

    // 0x181191236: add r9, rdi
    r9 = t392;

    // 0x18119123d: or rax, r14
    rax = v7426;

    // 0x181191240: sub r13, qword ptr [rbp - 0x80]
    r13 = t393;

    // 0x181191244: sub r13, qword ptr [rbp - 0x60]
    r13 = t394;

    // 0x181191248: add r10, qword ptr [rbp - 0x88]
    r10 = t395;

    // 0x18119124f: or rax, qword ptr [rbp - 0x48]
    rax = v6235;

    // 0x181191253: mov r15, qword ptr [rbp - 0x10]
    r15 = v7132;

    // 0x18119125b: sub r13, rax
    r13 = v7677;

    // 0x18119125e: sub r15, rax
    r15 = v7700;

    // 0x181191261: add r10, rax
    r10 = v7685;

    // 0x181191269: sub r15, r13
    r15 = v7714;

    // 0x18119126c: add r10, r13
    r10 = v7722;

    // 0x18119126f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6429;

    // 0x181191277: add r10, r15
    r10 = v7742;

    // 0x18119127a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3500;

    // 0x181191288: mov r15, qword ptr [rbp - 0x98]
    r15 = v6842;

    // 0x18119128f: add r15, rsi
    r15 = v7608;

    // 0x181191292: mov rax, qword ptr [rbp - 0x68]
    rax = v6857;

    // 0x181191296: add rax, r15
    rax = v7787;

    // 0x181191299: mov r10, qword ptr [rbp - 8]
    r10 = v6821;

    // 0x18119129d: sub r10, r15
    r10 = v7797;

    // 0x1811912a0: sub r8, rsi
    r8 = v6878;

    // 0x1811912a3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6235;

    // 0x1811912ab: add rax, r10
    rax = v7789;

    // 0x1811912ae: sub r8, r10
    r8 = v7807;

    // 0x1811912b6: add r8, rax
    r8 = v7821;

    // 0x1811912c0: add rcx, qword ptr [rbp - 0xe0]
    rcx = t396;

    // 0x1811912c7: add rcx, qword ptr [rbp - 0xf0]
    rcx = t397;

    // 0x1811912ce: sub rcx, rdx
    rcx = v7868;

    // 0x1811912db: add rax, rcx
    rax = t398;

    // 0x1811912de: add rdx, qword ptr [rbp - 0x28]
    rdx = v7336;

    // 0x1811912ec: add rcx, rdx
    rcx = t399;

    // 0x1811912f3: add rcx, rax
    rcx = v7904;

    // 0x1811912fd: add rbx, qword ptr [rbp - 0x78]
    rbx = t400;

    // 0x181191308: sub rdi, r9
    rdi = v7640;

    // 0x181191315: add rax, rdi
    rax = t401;

    // 0x18119131c: sub rdi, rax
    rdi = v7954;

    // 0x181191329: add rcx, rdi
    rcx = t402;

    // 0x181191331: sub rdi, rcx
    rdi = v7976;

    // 0x18119133e: add rdx, rdi
    rdx = t403;

    // 0x181191345: add r12, qword ptr [rbp - 0x118]
    r12 = t404;

    // 0x18119134c: add r12, r11
    r12 = v8020;

    // 0x18119134f: add r12, r9
    r12 = v8028;

    // 0x181191352: add r12, rax
    r12 = v8036;

    // 0x181191355: add r12, rcx
    r12 = v8044;

    // 0x181191358: add r12, rdx
    r12 = v8052;

    // 0x18119135b: add r12, qword ptr [rbp - 0xd8]
    r12 = t405;

    // 0x18119136c: add rax, r12
    rax = t406;

    // 0x18119136f: mov r12, r13
    r12 = v7764;

    // 0x181191379: pop rbp
    rbp = v2057;

    // 0x18040c892: mov rsp, r12
    rsp = v8086;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6721;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7297;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7512;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7549;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7756;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7841;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001895f: mov rdi, rdx
    rdi = v8130;

    // 0x180018962: mov rsi, rcx
    rsi = v8128;

    // 0x18001896f: imul rdx, rax
    rdx = t407;

    // 0x180018973: mov r14, rdx
    r14 = v8266;

    // 0x180018976: shr r14, 0x20
    r14 = t408;

    // 0x18001897a: mov rcx, rdx
    rcx = v8266;

    // 0x18001897d: shr rcx, 0x3c
    rcx = t409;

    // 0x180018981: shr r14, cl
    r14 = t410;

    // 0x180018984: xor r14, rdx
    r14 = t411;

    // 0x180018987: imul r14, rax
    r14 = t412;

    // 0x18001898b: xor r14, rdi
    r14 = t413;

    // 0x18001898e: lea rcx, [rsi + 0xb0]
    rcx = t414;

    // 0x18001899f: imul rax, r14
    rax = t415;

    // 0x1800189ad: xor rdx, rdi
    rdx = t416;

    // 0x1800189b0: xor rdx, rax
    rdx = t417;

    // 0x1800189bd: imul rax, r14
    rax = t418;

    // 0x1800189c8: sub r8, rax
    r8 = t419;

    // 0x1800189cb: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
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
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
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
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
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
    *(uint8_t*)0x7fff001feeff = t462;
    *(uint8_t*)0x7fff001feefe = t463;
    *(uint8_t*)0x7fff001feefd = t464;
    *(uint8_t*)0x7fff001feefc = t465;
    *(uint8_t*)0x7fff001feefb = t466;
    *(uint8_t*)0x7fff001feefa = t467;
    *(uint8_t*)0x7fff001feef9 = t468;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t469;
    *(uint8_t*)0x7fff001fef0e = t470;
    *(uint8_t*)0x7fff001fef0d = t471;
    *(uint8_t*)0x7fff001fef0c = t472;
    *(uint8_t*)0x7fff001fef0b = t473;
    *(uint8_t*)0x7fff001fef0a = t474;
    *(uint8_t*)0x7fff001fef09 = t475;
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
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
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
    *(uint8_t*)0x7fff001fef7f = t490;
    *(uint8_t*)0x7fff001fef7e = t491;
    *(uint8_t*)0x7fff001fef7d = t492;
    *(uint8_t*)0x7fff001fef7c = t493;
    *(uint8_t*)0x7fff001fef7b = t494;
    *(uint8_t*)0x7fff001fef7a = t495;
    *(uint8_t*)0x7fff001fef79 = t496;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040c8be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180076c4d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180076c5e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18119039e: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811903c0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8de9f365acd86157;

    // 0x1811903d6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8de9f365acd86158;

    // 0x1811903d9: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1811903e3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x1811903ef: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v2853;

    // 0x18119042c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x1811904a2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t511;
    *(uint8_t*)0x7fff001fedf6 = t512;
    *(uint8_t*)0x7fff001fedf5 = t513;
    *(uint8_t*)0x7fff001fedf4 = t514;
    *(uint8_t*)0x7fff001fedf3 = t515;
    *(uint8_t*)0x7fff001fedf2 = t516;
    *(uint8_t*)0x7fff001fedf1 = t517;
    *(uint64_t*)0x7fff001fedf0 = v2940;

    // 0x1811904f4: cmp r8, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x1811904ff: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3173;

    // 0x18119050b: and eax, edx
    *(bytes<0>*)<sym> = t519;

    // 0x181190510: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t520;
    *(uint8_t*)0x7fff001fedc6 = t521;
    *(uint8_t*)0x7fff001fedc5 = t522;
    *(uint8_t*)0x7fff001fedc4 = t523;
    *(uint8_t*)0x7fff001fedc3 = t524;
    *(uint8_t*)0x7fff001fedc2 = t525;
    *(uint8_t*)0x7fff001fedc1 = t526;
    *(uint64_t*)0x7fff001fedc0 = v3191;

    // 0x18119052b: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3222;

    // 0x181190552: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t527;
    *(uint8_t*)0x7fff001fed1e = t528;
    *(uint8_t*)0x7fff001fed1d = t529;
    *(uint8_t*)0x7fff001fed1c = t530;
    *(uint8_t*)0x7fff001fed1b = t531;
    *(uint8_t*)0x7fff001fed1a = t532;
    *(uint8_t*)0x7fff001fed19 = t533;
    *(uint64_t*)0x7fff001fed18 = v3265;

    // 0x18119056e: sub ecx, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x181190571: mov r11d, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x181190577: neg r11d
    *(bytes<0>*)<sym> = t536;

    // 0x18119057a: and ecx, esi
    *(bytes<0>*)<sym> = t537;

    // 0x18119057f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3284;

    // 0x181190593: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v3311;

    // 0x18119059d: cmp r10d, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x1811905a6: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t546;

    // 0x1811905b1: add r14d, r13d
    *(bytes<0>*)<sym> = t547;

    // 0x1811905b4: mov r11d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1811905b7: sub r11d, r14d
    *(bytes<0>*)<sym> = t549;

    // 0x1811905ba: add edx, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x1811905bd: and esi, edx
    *(bytes<0>*)<sym> = t551;

    // 0x1811905c6: neg r14d
    *(bytes<0>*)<sym> = t552;

    // 0x1811905df: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t553;

    // 0x1811905ed: and r12d, r13d
    *(bytes<0>*)<sym> = t554;

    // 0x1811905f0: or r12d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x1811905f5: cmp r9d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x1811905fd: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t557;

    // 0x181190608: and esi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x18119060a: or esi, eax
    *(bytes<0>*)<sym> = t559;

    // 0x18119060c: add r12d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x18119060f: sub r10d, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x181190612: add r10d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1811906c3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v3686;

    // 0x181190717: cmp rsi, rax
    *(bytes<0>*)<sym> = t570;

    // 0x18119071a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3500;

    // 0x181190724: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xfc;
    *(uint8_t*)0x7fff001fed86 = 0x55;
    *(uint8_t*)0x7fff001fed85 = 0xf4;
    *(uint8_t*)0x7fff001fed84 = 0xb3;
    *(uint8_t*)0x7fff001fed83 = 0xdd;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xa6;
    *(uint64_t*)0x7fff001fed80 = v3928;

    // 0x18119072f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t571;
    *(uint8_t*)0x7fff001fedae = t572;
    *(uint8_t*)0x7fff001fedad = t573;
    *(uint8_t*)0x7fff001fedac = t574;
    *(uint8_t*)0x7fff001fedab = t575;
    *(uint8_t*)0x7fff001fedaa = t576;
    *(uint8_t*)0x7fff001feda9 = t577;
    *(uint64_t*)0x7fff001feda8 = v3941;

    // 0x18119073a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t578;
    *(uint8_t*)0x7fff001feda6 = t579;
    *(uint8_t*)0x7fff001feda5 = t580;
    *(uint8_t*)0x7fff001feda4 = t581;
    *(uint8_t*)0x7fff001feda3 = t582;
    *(uint8_t*)0x7fff001feda2 = t583;
    *(uint8_t*)0x7fff001feda1 = t584;
    *(uint64_t*)0x7fff001feda0 = v3954;

    // 0x181190748: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t585;
    *(uint8_t*)0x7fff001fed36 = t586;
    *(uint8_t*)0x7fff001fed35 = t587;
    *(uint8_t*)0x7fff001fed34 = t588;
    *(uint8_t*)0x7fff001fed33 = t589;
    *(uint8_t*)0x7fff001fed32 = t590;
    *(uint8_t*)0x7fff001fed31 = t591;
    *(uint64_t*)0x7fff001fed30 = v3967;

    // 0x181190756: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t592;
    *(uint8_t*)0x7fff001fedb6 = t593;
    *(uint8_t*)0x7fff001fedb5 = t594;
    *(uint8_t*)0x7fff001fedb4 = t595;
    *(uint8_t*)0x7fff001fedb3 = t596;
    *(uint8_t*)0x7fff001fedb2 = t597;
    *(uint8_t*)0x7fff001fedb1 = t598;
    *(uint64_t*)0x7fff001fedb0 = v3980;

    // 0x181190761: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t599;
    *(uint8_t*)0x7fff001fed26 = t600;
    *(uint8_t*)0x7fff001fed25 = t601;
    *(uint8_t*)0x7fff001fed24 = t602;
    *(uint8_t*)0x7fff001fed23 = t603;
    *(uint8_t*)0x7fff001fed22 = t604;
    *(uint8_t*)0x7fff001fed21 = t605;
    *(uint64_t*)0x7fff001fed20 = v3993;

    // 0x18119076f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t606;
    *(uint8_t*)0x7fff001fed2e = t607;
    *(uint8_t*)0x7fff001fed2d = t608;
    *(uint8_t*)0x7fff001fed2c = t609;
    *(uint8_t*)0x7fff001fed2b = t610;
    *(uint8_t*)0x7fff001fed2a = t611;
    *(uint8_t*)0x7fff001fed29 = t612;
    *(uint64_t*)0x7fff001fed28 = v4006;

    // 0x181190794: and eax, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x1811907bc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t614;
    *(uint8_t*)0x7fff001fed8e = t615;
    *(uint8_t*)0x7fff001fed8d = t616;
    *(uint8_t*)0x7fff001fed8c = t617;
    *(uint8_t*)0x7fff001fed8b = t618;
    *(uint8_t*)0x7fff001fed8a = t619;
    *(uint8_t*)0x7fff001fed89 = t620;
    *(uint64_t*)0x7fff001fed88 = v4039;

    // 0x1811907df: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4115;

    // 0x1811907ea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t621;
    *(uint8_t*)0x7fff001fedde = t622;
    *(uint8_t*)0x7fff001feddd = t623;
    *(uint8_t*)0x7fff001feddc = t624;
    *(uint8_t*)0x7fff001feddb = t625;
    *(uint8_t*)0x7fff001fedda = t626;
    *(uint8_t*)0x7fff001fedd9 = t627;
    *(uint64_t*)0x7fff001fedd8 = v4136;

    // 0x1811907fe: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t628;
    *(uint8_t*)0x7fff001fed3e = t629;
    *(uint8_t*)0x7fff001fed3d = t630;
    *(uint8_t*)0x7fff001fed3c = t631;
    *(uint8_t*)0x7fff001fed3b = t632;
    *(uint8_t*)0x7fff001fed3a = t633;
    *(uint8_t*)0x7fff001fed39 = t634;
    *(uint64_t*)0x7fff001fed38 = v4160;

    // 0x18119083d: mov esi, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x18119083f: and esi, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x181190842: lea r14d, [rdx + rcx]
    *(bytes<0>*)<sym> = t635;

    // 0x181190846: and r14d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x18119084f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4025;

    // 0x18119085e: mov edx, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x181190860: and edx, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x181190865: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18119086e: add ebx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x181190884: add ecx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x181190886: and esi, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x18119088b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181190892: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181190999: cmp rdi, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x1811909a4: and ecx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1811909a6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v4729;

    // 0x1811909ae: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t651;
    *(uint8_t*)0x7fff001fedbe = t652;
    *(uint8_t*)0x7fff001fedbd = t653;
    *(uint8_t*)0x7fff001fedbc = t654;
    *(uint8_t*)0x7fff001fedbb = t655;
    *(uint8_t*)0x7fff001fedba = t656;
    *(uint8_t*)0x7fff001fedb9 = t657;
    *(uint64_t*)0x7fff001fedb8 = v4747;

    // 0x1811909b2: mov r11d, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x1811909c4: and r11d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x1811909da: cmp esi, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x1811909e3: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811909e9: add ebx, eax
    *(bytes<0>*)<sym> = t661;

    // 0x1811909fb: and edi, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x181190a0b: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t662;

    // 0x181190a14: and edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x181190a20: cmp ecx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x181190a25: or eax, edx
    *(bytes<0>*)<sym> = t665;

    // 0x181190a2b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181190a3b: add eax, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x181190abf: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t667;
    *(uint8_t*)0x7fff001fed6e = t668;
    *(uint8_t*)0x7fff001fed6d = t669;
    *(uint8_t*)0x7fff001fed6c = t670;
    *(uint8_t*)0x7fff001fed6b = t671;
    *(uint8_t*)0x7fff001fed6a = t672;
    *(uint8_t*)0x7fff001fed69 = t673;
    *(uint64_t*)0x7fff001fed68 = v5190;

    // 0x181190b02: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t674;
    *(uint8_t*)0x7fff001fed66 = t675;
    *(uint8_t*)0x7fff001fed65 = t676;
    *(uint8_t*)0x7fff001fed64 = t677;
    *(uint8_t*)0x7fff001fed63 = t678;
    *(uint8_t*)0x7fff001fed62 = t679;
    *(uint8_t*)0x7fff001fed61 = t680;
    *(uint64_t*)0x7fff001fed60 = v5270;

    // 0x181190b4d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t681;
    *(uint8_t*)0x7fff001fed76 = t682;
    *(uint8_t*)0x7fff001fed75 = t683;
    *(uint8_t*)0x7fff001fed74 = t684;
    *(uint8_t*)0x7fff001fed73 = t685;
    *(uint8_t*)0x7fff001fed72 = t686;
    *(uint8_t*)0x7fff001fed71 = t687;
    *(uint64_t*)0x7fff001fed70 = v5364;

    // 0x181190b5e: and r9d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x181190b61: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t689;
    *(uint8_t*)0x7fff001fedee = t690;
    *(uint8_t*)0x7fff001feded = t691;
    *(uint8_t*)0x7fff001fedec = t692;
    *(uint8_t*)0x7fff001fedeb = t693;
    *(uint8_t*)0x7fff001fedea = t694;
    *(uint8_t*)0x7fff001fede9 = t695;
    *(uint64_t*)0x7fff001fede8 = v5387;

    // 0x181190bd7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2e = t697;
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2c = t699;
    *(uint8_t*)0x7fff001fee2b = t700;
    *(uint8_t*)0x7fff001fee2a = t701;
    *(uint8_t*)0x7fff001fee29 = t702;
    *(uint64_t*)0x7fff001fee28 = v5526;

    // 0x181190be6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t703;
    *(uint8_t*)0x7fff001fedbe = t704;
    *(uint8_t*)0x7fff001fedbd = t705;
    *(uint8_t*)0x7fff001fedbc = t706;
    *(uint8_t*)0x7fff001fedbb = t707;
    *(uint8_t*)0x7fff001fedba = t708;
    *(uint8_t*)0x7fff001fedb9 = t709;
    *(uint64_t*)0x7fff001fedb8 = v5556;

    // 0x181190c17: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t710;
    *(uint8_t*)0x7fff001fed4e = t711;
    *(uint8_t*)0x7fff001fed4d = t712;
    *(uint8_t*)0x7fff001fed4c = t713;
    *(uint8_t*)0x7fff001fed4b = t714;
    *(uint8_t*)0x7fff001fed4a = t715;
    *(uint8_t*)0x7fff001fed49 = t716;
    *(uint64_t*)0x7fff001fed48 = v5623;

    // 0x181190c84: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t717;
    *(uint8_t*)0x7fff001fedde = t718;
    *(uint8_t*)0x7fff001feddd = t719;
    *(uint8_t*)0x7fff001feddc = t720;
    *(uint8_t*)0x7fff001feddb = t721;
    *(uint8_t*)0x7fff001fedda = t722;
    *(uint8_t*)0x7fff001fedd9 = t723;
    *(uint64_t*)0x7fff001fedd8 = v5744;

    // 0x181190c91: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5766;

    // 0x181190cde: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t724;
    *(uint8_t*)0x7fff001fed46 = t725;
    *(uint8_t*)0x7fff001fed45 = t726;
    *(uint8_t*)0x7fff001fed44 = t727;
    *(uint8_t*)0x7fff001fed43 = t728;
    *(uint8_t*)0x7fff001fed42 = t729;
    *(uint8_t*)0x7fff001fed41 = t730;
    *(uint64_t*)0x7fff001fed40 = v5873;

    // 0x181190cec: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5893;

    // 0x181190e02: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6218;

    // 0x181190e17: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6235;

    // 0x181190e87: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t731;
    *(uint8_t*)0x7fff001fed56 = t732;
    *(uint8_t*)0x7fff001fed55 = t733;
    *(uint8_t*)0x7fff001fed54 = t734;
    *(uint8_t*)0x7fff001fed53 = t735;
    *(uint8_t*)0x7fff001fed52 = t736;
    *(uint8_t*)0x7fff001fed51 = t737;
    *(uint64_t*)0x7fff001fed50 = v6405;

    // 0x181190e97: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6317;

    // 0x181190ed8: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6429;

    // 0x181190ee6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t738;
    *(uint8_t*)0x7fff001fed5e = t739;
    *(uint8_t*)0x7fff001fed5d = t740;
    *(uint8_t*)0x7fff001fed5c = t741;
    *(uint8_t*)0x7fff001fed5b = t742;
    *(uint8_t*)0x7fff001fed5a = t743;
    *(uint8_t*)0x7fff001fed59 = t744;
    *(uint64_t*)0x7fff001fed58 = v6553;

    // 0x181190f12: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6597;

    // 0x181190f54: movzx r10d, cl
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x181190f58: and r10d, edx
    *(bytes<0>*)<sym> = t747;

    // 0x181190f5e: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t748;
    *(uint8_t*)0x7fff001fedfe = t749;
    *(uint8_t*)0x7fff001fedfd = t750;
    *(uint8_t*)0x7fff001fedfc = t751;
    *(uint8_t*)0x7fff001fedfb = t752;
    *(uint8_t*)0x7fff001fedfa = t753;
    *(uint8_t*)0x7fff001fedf9 = t754;
    *(uint64_t*)0x7fff001fedf8 = v6689;

    // 0x181190f76: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t755;
    *(uint8_t*)0x7fff001fee46 = t756;
    *(uint8_t*)0x7fff001fee45 = t757;
    *(uint8_t*)0x7fff001fee44 = t758;
    *(uint8_t*)0x7fff001fee43 = t759;
    *(uint8_t*)0x7fff001fee42 = t760;
    *(uint8_t*)0x7fff001fee41 = t761;
    *(uint64_t*)0x7fff001fee40 = v6561;

    // 0x181190f79: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t762;
    *(uint8_t*)0x7fff001fee7e = t763;
    *(uint8_t*)0x7fff001fee7d = t764;
    *(uint8_t*)0x7fff001fee7c = t765;
    *(uint8_t*)0x7fff001fee7b = t766;
    *(uint8_t*)0x7fff001fee7a = t767;
    *(uint8_t*)0x7fff001fee79 = t768;
    *(uint64_t*)0x7fff001fee78 = v6721;

    // 0x181190fe1: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t769;
    *(uint8_t*)0x7fff001fee2e = t770;
    *(uint8_t*)0x7fff001fee2d = t771;
    *(uint8_t*)0x7fff001fee2c = t772;
    *(uint8_t*)0x7fff001fee2b = t773;
    *(uint8_t*)0x7fff001fee2a = t774;
    *(uint8_t*)0x7fff001fee29 = t775;
    *(uint64_t*)0x7fff001fee28 = v6821;

    // 0x181190fed: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6842;

    // 0x181190ff8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t776;
    *(uint8_t*)0x7fff001fedce = t777;
    *(uint8_t*)0x7fff001fedcd = t778;
    *(uint8_t*)0x7fff001fedcc = t779;
    *(uint8_t*)0x7fff001fedcb = t780;
    *(uint8_t*)0x7fff001fedca = t781;
    *(uint8_t*)0x7fff001fedc9 = t782;
    *(uint64_t*)0x7fff001fedc8 = v6857;

    // 0x18119100f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t783;
    *(uint8_t*)0x7fff001feda6 = t784;
    *(uint8_t*)0x7fff001feda5 = t785;
    *(uint8_t*)0x7fff001feda4 = t786;
    *(uint8_t*)0x7fff001feda3 = t787;
    *(uint8_t*)0x7fff001feda2 = t788;
    *(uint8_t*)0x7fff001feda1 = t789;
    *(uint64_t*)0x7fff001feda0 = v6898;

    // 0x18119102a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6947;

    // 0x181191031: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6793;

    // 0x181191073: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t790;
    *(uint8_t*)0x7fff001fedb6 = t791;
    *(uint8_t*)0x7fff001fedb5 = t792;
    *(uint8_t*)0x7fff001fedb4 = t793;
    *(uint8_t*)0x7fff001fedb3 = t794;
    *(uint8_t*)0x7fff001fedb2 = t795;
    *(uint8_t*)0x7fff001fedb1 = t796;
    *(uint64_t*)0x7fff001fedb0 = v7053;

    // 0x181191088: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t797;
    *(uint8_t*)0x7fff001fedd6 = t798;
    *(uint8_t*)0x7fff001fedd5 = t799;
    *(uint8_t*)0x7fff001fedd4 = t800;
    *(uint8_t*)0x7fff001fedd3 = t801;
    *(uint8_t*)0x7fff001fedd2 = t802;
    *(uint8_t*)0x7fff001fedd1 = t803;
    *(uint64_t*)0x7fff001fedd0 = v7086;

    // 0x18119108f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t804;
    *(uint8_t*)0x7fff001fedae = t805;
    *(uint8_t*)0x7fff001fedad = t806;
    *(uint8_t*)0x7fff001fedac = t807;
    *(uint8_t*)0x7fff001fedab = t808;
    *(uint8_t*)0x7fff001fedaa = t809;
    *(uint8_t*)0x7fff001feda9 = t810;
    *(uint64_t*)0x7fff001feda8 = v7101;

    // 0x1811910aa: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t811;
    *(uint8_t*)0x7fff001fee26 = t812;
    *(uint8_t*)0x7fff001fee25 = t813;
    *(uint8_t*)0x7fff001fee24 = t814;
    *(uint8_t*)0x7fff001fee23 = t815;
    *(uint8_t*)0x7fff001fee22 = t816;
    *(uint8_t*)0x7fff001fee21 = t817;
    *(uint64_t*)0x7fff001fee20 = v7132;

    // 0x181191108: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t818;
    *(uint8_t*)0x7fff001feebe = t819;
    *(uint8_t*)0x7fff001feebd = t820;
    *(uint8_t*)0x7fff001feebc = t821;
    *(uint8_t*)0x7fff001feebb = t822;
    *(uint8_t*)0x7fff001feeba = t823;
    *(uint8_t*)0x7fff001feeb9 = t824;
    *(uint64_t*)0x7fff001feeb8 = v7297;

    // 0x18119112b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t825;
    *(uint8_t*)0x7fff001fee0e = t826;
    *(uint8_t*)0x7fff001fee0d = t827;
    *(uint8_t*)0x7fff001fee0c = t828;
    *(uint8_t*)0x7fff001fee0b = t829;
    *(uint8_t*)0x7fff001fee0a = t830;
    *(uint8_t*)0x7fff001fee09 = t831;
    *(uint64_t*)0x7fff001fee08 = v7336;

    // 0x1811911b3: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t832;
    *(uint8_t*)0x7fff001feec6 = t833;
    *(uint8_t*)0x7fff001feec5 = t834;
    *(uint8_t*)0x7fff001feec4 = t835;
    *(uint8_t*)0x7fff001feec3 = t836;
    *(uint8_t*)0x7fff001feec2 = t837;
    *(uint8_t*)0x7fff001feec1 = t838;
    *(uint64_t*)0x7fff001feec0 = v7512;

    // 0x1811911d3: mov qword ptr [rsi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t839;
    *(uint8_t*)0x7fff001fef0e = t840;
    *(uint8_t*)0x7fff001fef0d = t841;
    *(uint8_t*)0x7fff001fef0c = t842;
    *(uint8_t*)0x7fff001fef0b = t843;
    *(uint8_t*)0x7fff001fef0a = t844;
    *(uint8_t*)0x7fff001fef09 = t845;
    *(uint64_t*)0x7fff001fef08 = v7549;

    // 0x181191281: mov qword ptr [r13 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t846;
    *(uint8_t*)0x7fff001fef3e = t847;
    *(uint8_t*)0x7fff001fef3d = t848;
    *(uint8_t*)0x7fff001fef3c = t849;
    *(uint8_t*)0x7fff001fef3b = t850;
    *(uint8_t*)0x7fff001fef3a = t851;
    *(uint8_t*)0x7fff001fef39 = t852;
    *(uint64_t*)0x7fff001fef38 = v7756;

    // 0x1811912b9: mov qword ptr [r13 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t853;
    *(uint8_t*)0x7fff001fef7e = t854;
    *(uint8_t*)0x7fff001fef7d = t855;
    *(uint8_t*)0x7fff001fef7c = t856;
    *(uint8_t*)0x7fff001fef7b = t857;
    *(uint8_t*)0x7fff001fef7a = t858;
    *(uint8_t*)0x7fff001fef79 = t859;
    *(uint64_t*)0x7fff001fef78 = v7841;

    // 0x1811912f6: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint8_t*)0x7fff001fefdc = t863;
    *(uint8_t*)0x7fff001fefdb = t864;
    *(uint8_t*)0x7fff001fefda = t865;
    *(uint8_t*)0x7fff001fefd9 = t866;
    *(uint64_t*)0x7fff001fefd8 = v7916;

    // 0x181191301: mov qword ptr [r13 + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = t867;
    *(uint8_t*)0x7fff001fefe6 = t868;
    *(uint8_t*)0x7fff001fefe5 = t869;
    *(uint8_t*)0x7fff001fefe4 = t870;
    *(uint8_t*)0x7fff001fefe3 = t871;
    *(uint8_t*)0x7fff001fefe2 = t872;
    *(uint8_t*)0x7fff001fefe1 = t873;
    *(uint64_t*)0x7fff001fefe0 = v7935;

    // 0x18040c895: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x18040c89a;

    // 0x18040c8a2: call 0x180018954
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x18040c8a7;

    // 0x180018954: push r15
    *(uint8_t*)0x7fff001feff7 = t874;
    *(uint8_t*)0x7fff001feff6 = t875;
    *(uint8_t*)0x7fff001feff5 = t876;
    *(uint8_t*)0x7fff001feff4 = t877;
    *(uint8_t*)0x7fff001feff3 = t878;
    *(uint8_t*)0x7fff001feff2 = t879;
    *(uint8_t*)0x7fff001feff1 = t880;
    *(uint64_t*)0x7fff001feff0 = v8136;

    // 0x180018956: push r14
    *(uint8_t*)0x7fff001fefef = t881;
    *(uint8_t*)0x7fff001fefee = t882;
    *(uint8_t*)0x7fff001fefed = t883;
    *(uint8_t*)0x7fff001fefec = t884;
    *(uint8_t*)0x7fff001fefeb = t885;
    *(uint8_t*)0x7fff001fefea = t886;
    *(uint8_t*)0x7fff001fefe9 = t887;
    *(uint64_t*)0x7fff001fefe8 = v8140;

    // 0x180018958: push rsi
    *(uint8_t*)0x7fff001fefe7 = t888;
    *(uint8_t*)0x7fff001fefe6 = t889;
    *(uint8_t*)0x7fff001fefe5 = t890;
    *(uint8_t*)0x7fff001fefe4 = t891;
    *(uint8_t*)0x7fff001fefe3 = t892;
    *(uint8_t*)0x7fff001fefe2 = t893;
    *(uint8_t*)0x7fff001fefe1 = t894;
    *(uint64_t*)0x7fff001fefe0 = v8156;

    // 0x180018959: push rdi
    *(uint8_t*)0x7fff001fefdf = t895;
    *(uint8_t*)0x7fff001fefde = t896;
    *(uint8_t*)0x7fff001fefdd = t897;
    *(uint8_t*)0x7fff001fefdc = t898;
    *(uint8_t*)0x7fff001fefdb = t899;
    *(uint8_t*)0x7fff001fefda = t900;
    *(uint8_t*)0x7fff001fefd9 = t901;
    *(uint64_t*)0x7fff001fefd8 = v8114;

    // 0x18001895a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t902;
    *(uint8_t*)0x7fff001fefd6 = t903;
    *(uint8_t*)0x7fff001fefd5 = t904;
    *(uint8_t*)0x7fff001fefd4 = t905;
    *(uint8_t*)0x7fff001fefd3 = t906;
    *(uint8_t*)0x7fff001fefd2 = t907;
    *(uint8_t*)0x7fff001fefd1 = t908;
    *(uint64_t*)0x7fff001fefd0 = v8148;

    // 0x1800189cb: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x89;
    *(uint64_t*)0x7fff001fefa8 = 0x1800189ce;

    // 0x56288e07fc889273: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x56288e07fc889275: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x56288e07fc889277: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x56288e07fc889279: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x56288e07fc88927b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x56288e07fc88927d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x56288e07fc88927f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x56288e07fc889281: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x56288e07fc889283: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x56288e07fc889285: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x56288e07fc889287: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x56288e07fc889289: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x56288e07fc88928b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x56288e07fc88928d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x56288e07fc88928f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x56288e07fc889291: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x56288e07fc889293: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x56288e07fc889295: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x56288e07fc889297: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x56288e07fc889299: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x56288e07fc88929b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x56288e07fc88929d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x56288e07fc88929f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x56288e07fc8892a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x56288e07fc8892a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x56288e07fc8892a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x56288e07fc8892a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x56288e07fc8892a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x56288e07fc8892ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x56288e07fc8892ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x56288e07fc8892af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x56288e07fc8892b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x56288e07fc8892b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x56288e07fc8892b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x56288e07fc8892b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x56288e07fc8892b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x56288e07fc8892bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x56288e07fc8892bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x56288e07fc8892bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x56288e07fc8892c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x56288e07fc8892c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x56288e07fc8892c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x56288e07fc8892c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;
```
