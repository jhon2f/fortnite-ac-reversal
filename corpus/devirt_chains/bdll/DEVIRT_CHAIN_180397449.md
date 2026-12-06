# Devirtualized pseudocode — chain bdll_180397449

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397449` |
| seed | `0x7a2ff2f5ae5ffd78` |
| insns_emulated | `10000` |
| expected_insns | `1585` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7b87f669ce256da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1461 |
| raw mem_writes | 18346 |
| stmts after lifting | 19807 |
| constant-only writes before fold | 18388 |
| constant-only writes after fold  | 18388 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 17734 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0xc7b87f669ce21598
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc7b87f669ce256dc
```

## CSE common sub-expressions

```
    t1 = (v2830 * v2815)
    t2 = (v2843 & v2841)
    t3 = (v2837 + v2813)
    t4 = (v2863 & v2841)
    t5 = (v2813 >> 0x27)
    t6 = (v2879 >> 0x27)
    t7 = zext<?>(v2896)
    t8 = (v2897 << 0x27)
    t9 = (v2905 | v2865)
   t10 = concat(extract<63:8>(v2247), 0x0)
   t11 = concat(extract<63:8>(v2247), 0x1)
   t12 = (v3014 - v2912)
   t13 = (v3043 & v2841)
   t14 = (v2837 + v3030)
   t15 = (v3052 & v2841)
   t16 = (v3069 + v3076)
   t17 = (v3097 >> 0x27)
   t18 = zext<?>(v3114)
   t19 = (v3115 << 0x27)
   t20 = (v3353 - v3089)
   t21 = (v3060 + v3355)
   t22 = (v3363 + v3346)
   t23 = (v3379 + v3089)
   t24 = (v3355 + v3415)
   t25 = (v3417 - v3411)
   t26 = (v3411 + v3381)
   t27 = (v3796 ^ v3792)
   t28 = (v3798 * v3792)
   t29 = (v3826 >> 0x22)
   t30 = (v3854 >> 0x16)
   t31 = zext<?>(v3865)
   t32 = (v3858 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t33 = (v3868 ^ v3805)
   t34 = (v3875 * v3792)
   t35 = (v3888 ^ v3886)
   t36 = (v3890 * v3886)
   t37 = (v3901 >> 0x22)
   t38 = (v3912 >> 0x16)
   t39 = zext<?>(v3923)
   t40 = (v3916 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t41 = (v3926 ^ v3897)
   t42 = (v3933 * v3886)
   t43 = (v3946 ^ v3944)
   t44 = (v3948 * v3944)
   t45 = (v3959 >> 0x22)
   t46 = (v3981 >> 0x16)
   t47 = zext<?>(v3992)
   t48 = (v3985 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t49 = (v3995 ^ v3955)
   t50 = (v4002 * v3944)
   t51 = (v3882 ^ v3940)
   t52 = (v4046 + v4028)
   t53 = (v4009 ^ v3940)
   t54 = (v4074 ^ v4067)
   t55 = concat(0x0, ((v4088 == 0) ? 0x1 : 0x0))
   t56 = (v4105 ^ v4103)
   t57 = (v4107 * v4103)
   t58 = (v4118 >> 0x22)
   t59 = (v4137 >> 0x16)
   t60 = zext<?>(v4148)
   t61 = (v4141 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t62 = (v4151 ^ v4114)
   t63 = (v4158 * v4103)
   t64 = (v4165 ^ v3940)
   t65 = (v4176 ^ v4169)
   t66 = concat(0x0, ((v4190 == 0) ? 0x1 : 0x0))
   t67 = (v3794 ^ v4205)
   t68 = (v4207 * v4205)
   t69 = (v4218 >> 0x22)
   t70 = (v4229 >> 0x16)
   t71 = zext<?>(v4240)
   t72 = (v4233 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t73 = (v4243 ^ v4214)
   t74 = (v4250 * v4205)
   t75 = (v4257 ^ v3940)
   t76 = concat(0x0, ((v4290 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, ((v4290 == 1) ? 0x1 : 0x0))
   t78 = (v4185 | v4083)
   t79 = concat(0x0, ((v4319 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4338)
   t81 = (v4363 ^ v4359)
   t82 = (v4365 * v4359)
   t83 = (v4393 >> 0x26)
   t84 = (v4421 >> 0x6)
   t85 = zext<?>(v4432)
   t86 = (v4425 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t87 = (v4444 ^ v4442)
   t88 = (v4448 * v4442)
   t89 = (v4459 >> 0x26)
   t90 = (v4435 ^ v4372)
   t91 = (v4470 * v4359)
   t92 = (v4481 >> 0x6)
   t93 = zext<?>(v4492)
   t94 = (v4485 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t95 = (v4495 ^ v4455)
   t96 = (v4502 * v4442)
   t97 = (v4513 * v4346)
   t98 = (v4576 - v4515)
   t99 = (v4477 ^ v4509)
  t100 = (v4597 ^ v4590)
  t101 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4626)
  t103 = (v4638 ^ v4636)
  t104 = (v4640 * v4636)
  t105 = (v4651 >> 0x26)
  t106 = (v4664 >> 0x6)
  t107 = zext<?>(v4675)
  t108 = (v4668 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
  t109 = (v4678 ^ v4647)
  t110 = (v4691 * v4636)
  t111 = zext<?>(v4704)
  t112 = (v4698 ^ v4509)
  t113 = (v4719 ^ v4712)
  t114 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4748)
  t116 = (v4760 ^ v4758)
  t117 = (v4764 * v4758)
  t118 = (v4775 >> 0x26)
  t119 = (v4790 >> 0x6)
  t120 = zext<?>(v4805)
  t121 = (v4798 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
  t122 = (v4808 ^ v4771)
  t123 = (v4819 * v4758)
  t124 = (v4826 ^ v4509)
  t125 = (v4837 ^ v4830)
  t126 = concat(0x0, ((v4844 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4870)
  t128 = (v4882 ^ v4880)
  t129 = (v4884 * v4880)
  t130 = (v4895 >> 0x26)
  t131 = (v4906 >> 0x6)
  t132 = zext<?>(v4917)
  t133 = (v4910 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t134 = zext<?>(v4927)
  t135 = (v4920 ^ v4891)
  t136 = (v4948 * v4880)
  t137 = (v4955 ^ v4509)
  t138 = (v4586 + v4515)
  t139 = (v4959 - v4966)
  t140 = (v4982 + v4974)
  t141 = (v4984 * v4935)
  t142 = (v5074 + v4966)
  t143 = (v5265 - v5267)
  t144 = (v5483 - v5267)
  t145 = (v5492 - v5294)
  t146 = (v5508 + v5500)
  t147 = (v5522 ^ v5518)
  t148 = (v5524 * v5518)
  t149 = (v5554 >> 0x1c)
  t150 = zext<?>(v5593)
  t151 = (v5586 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
  t152 = (v5627 ^ v5625)
  t153 = (v5629 * v5625)
  t154 = (v5640 >> 0x1c)
  t155 = zext<?>(v5662)
  t156 = (v5655 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
  t157 = (v5596 ^ v5531)
  t158 = (v5672 * v5679)
  t159 = (v5665 ^ v5636)
  t160 = (v5685 * v5625)
  t161 = (v5724 + v5490)
  t162 = (v5734 - v5726)
  t163 = (v5692 ^ v5681)
  t164 = concat(0x0, ((v5783 == 1) ? 0x1 : 0x0))
  t165 = (v5796 ^ v5794)
  t166 = (v5798 * v5794)
  t167 = (v5809 >> 0x1c)
  t168 = zext<?>(v5831)
  t169 = (v5824 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t170 = (v5834 ^ v5805)
  t171 = (v5841 * v5794)
  t172 = zext<?>(v5852)
  t173 = (v5848 ^ v5681)
  t174 = concat(0x0, ((v5884 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5888)
  t176 = (v5900 ^ v5898)
  t177 = (v5904 * v5898)
  t178 = (v5915 >> 0x1c)
  t179 = zext<?>(v5937)
  t180 = (v5930 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t181 = (v5940 ^ v5911)
  t182 = (v5947 * v5898)
  t183 = (v5954 ^ v5681)
  t184 = concat(0x0, ((v5980 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v5984)
  t186 = (v5996 ^ v5994)
  t187 = (v5998 * v5994)
  t188 = (v6009 >> 0x1c)
  t189 = zext<?>(v6022)
  t190 = zext<?>(v6061)
  t191 = (v6054 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
  t192 = (v6064 ^ v6005)
  t193 = (v6071 * v5994)
  t194 = (v6078 ^ v5681)
  t195 = (v6100 - v5078)
  t196 = (v6102 - v5290)
  t197 = (v6134 + v6126)
  t198 = (v5726 + v3123)
  t199 = (v6160 + v6152)
  t200 = (v6193 * v6195)
  t201 = (v6201 * v6197)
  t202 = (v6207 * v6197)
  t203 = (v6203 + v6195)
  t204 = (v6209 - v6195)
  t205 = concat(extract<63:8>(v5985), 0x46)
  t206 = zext<?>(v6470)
  t207 = zext<?>(v6528)
  t208 = zext<?>(v6602)
  t209 = zext<?>(v6683)
  t210 = zext<?>(v7309)
  t211 = zext<?>(v7312)
  t212 = concat(extract<63:8>(v7310), 0x0)
  t213 = (v7971 + v7967)
  t214 = (v7981 - v7967)
  t215 = (v8043 | v8019)
  t216 = (v8068 * v8050)
  t217 = (v8070 + v7973)
  t218 = (v8120 - v3203)
  t219 = (v8157 | v4192)
  t220 = (v8179 * v8181)
  t221 = (v8187 | v4292)
  t222 = (v8189 | v8159)
  t223 = (v8196 | v8041)
  t224 = (v8203 * v8181)
  t225 = (v8216 * v8214)
  t226 = (v8218 + v8183)
  t227 = (v8210 * v8177)
  t228 = (v8234 * v8181)
  t229 = (v8181 * v8214)
  t230 = (v8244 + v8230)
  t231 = (v8240 + v8230)
  t232 = (v8222 + v8268)
  t233 = (v8282 - v8268)
  t234 = (v8326 * v8328)
  t235 = (v8334 * v8328)
  t236 = (v8340 * v8336)
  t237 = (v8342 + v8330)
  t238 = (v8354 * v8336)
  t239 = (v8362 * v8328)
  t240 = (v8328 * v8360)
  t241 = (v8368 + v8374)
  t242 = (v8364 + v8356)
  t243 = (v8381 + v8356)
  t244 = (v8405 | v8407)
  t245 = (v8416 * v8409)
  t246 = (v8397 - v8418)
  t247 = (v8430 + v8422)
  t248 = (v8346 + v8418)
  t249 = (v8389 - v8418)
  t250 = (v8440 + v8456)
  t251 = (v8448 - v8456)
  t252 = (v8488 | v4606)
  t253 = (v8490 | v4728)
  t254 = concat(extract<63:8>(v8499), ((v8532 == 0) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v8499), (((v8532 == 0) ? 0x1 : 0x0) & 0xdc))
  t256 = zext<?>(v8636)
  t257 = (v8637 | v8509)
  t258 = (v8646 * v8639)
  t259 = (v8652 + v8648)
  t260 = (v8704 | v4292)
  t261 = (v8706 | v8041)
  t262 = (v8713 | v8686)
  t263 = (v8727 * v8720)
  t264 = (v8733 + v8729)
  t265 = (v8735 * v3076)
  t266 = (v8758 * v8720)
  t267 = (v8764 + v8760)
  t268 = (v8766 * v8774)
  t269 = (v8791 * v8793)
  t270 = (v8799 * v8795)
  t271 = (v8801 + v8793)
  t272 = (v8774 - v8793)
  t273 = (v8823 * v8795)
  t274 = (v8829 + v8825)
  t275 = (v8813 + v8839)
  t276 = (v8825 - v8839)
  t277 = (v8882 * v8720)
  t278 = (v8888 + v8884)
  t279 = (v8890 * v8497)
  t280 = (v8915 * v8917)
  t281 = (v8923 * v8919)
  t282 = (v8925 + v8917)
  t283 = (v8937 * v8917)
  t284 = (v8943 * v8919)
  t285 = (v8939 + v8945)
  t286 = (v8949 * v8409)
  t287 = (v8929 + v8957)
  t288 = (v8945 - v8957)
  t289 = (v8977 + v8961)
  t290 = (v9002 * v9004)
  t291 = (v9010 * v9004)
  t292 = (v9016 * v9012)
  t293 = (v9018 + v9006)
  t294 = (v9032 * v9030)
  t295 = (v9038 * v9004)
  t296 = (v9004 & 0xffffffffffffff00)
  t297 = (v9049 + v9034)
  t298 = (v9064 * v9012)
  t299 = (v9056 + v9066)
  t300 = (v9070 + v7226)
  t301 = (v9045 + v9066)
  t302 = (v9022 + v9094)
  t303 = (v9086 - v9094)
  t304 = (v9106 * v8050)
  t305 = (v9114 + v9098)
  t306 = (v8913 | v4928)
  t307 = (v9564 | v8686)
  t308 = (v9578 * v9571)
  t309 = (v9584 + v9580)
  t310 = (v9586 * v3255)
  t311 = zext<?>(v9651)
  t312 = concat(extract<63:8>(v9652), 0x0)
  t313 = zext<?>(v9661)
  t314 = concat(extract<63:8>(v9662), 0x0)
  t315 = zext<?>(v9680)
  t316 = concat(extract<63:8>(v9681), (((v4733 == 1) ? 0x1 : 0x0) & v4633))
  t317 = concat(0x0, (0x1 & (((v4733 == 1) ? 0x1 : 0x0) & v4633)))
  t318 = zext<?>(v9702)
  t319 = zext<?>(v9705)
  t320 = (v9756 | v9706)
  t321 = (v9770 * v9633)
  t322 = extract<127:64>((zext<?>(v9770) * 0x529df1397fcfda56))
  t323 = (v9781 + v9602)
  t324 = ((v9786 + v9802) + zext<?>(v9796))
  t325 = (v9823 + v9794)
  t326 = ((v9833 + v9804) + zext<?>(v9827))
  t327 = (v9869 + v4028)
  t328 = zext<?>(v9912)
  t329 = zext<?>(v9917)
  t330 = zext<?>(v9922)
  t331 = zext<?>(v9958)
  t332 = zext<?>(v9967)
  t333 = zext<?>(v9987)
  t334 = (v9996 >> 0x20)
  t335 = zext<?>(v10007)
  t336 = zext<?>(v10016)
  t337 = zext<?>(v10032)
  t338 = zext<?>(v10077)
  t339 = (v10193 + v6082)
  t340 = (v10209 * v9915)
  t341 = (v10211 + v10052)
  t342 = (v10195 + v10225)
  t343 = (v10241 * v9915)
  t344 = (v10247 + v10243)
  t345 = (v10243 - v10257)
  t346 = (v10269 + v10261)
  t347 = (v10271 * v4928)
  t348 = (v10261 - v10279)
  t349 = (v10300 + v10292)
  t350 = (v10292 - v10310)
  t351 = (v10322 + v10314)
  t352 = (v10344 + v10336)
  t353 = zext<?>(v10429)
  t354 = zext<?>(v10462)
  t355 = zext<?>(v10471)
  t356 = zext<?>(v10484)
  t357 = zext<?>(v10495)
  t358 = (v10217 + v10257)
  t359 = (v10650 + v10279)
  t360 = (v10658 + v10310)
  t361 = (v10666 + v8536)
  t362 = (v10690 + v10682)
  t363 = zext<?>(v10794)
  t364 = extract<63:56>(v2059)
  t365 = extract<55:48>(v2059)
  t366 = extract<47:40>(v2059)
  t367 = extract<39:32>(v2059)
  t368 = extract<31:24>(v2059)
  t369 = extract<23:16>(v2059)
  t370 = extract<15:8>(v2059)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2056)
  t379 = extract<55:48>(v2056)
  t380 = extract<47:40>(v2056)
  t381 = extract<39:32>(v2056)
  t382 = extract<31:24>(v2056)
  t383 = extract<23:16>(v2056)
  t384 = extract<15:8>(v2056)
  t385 = extract<63:56>(v2048)
  t386 = extract<55:48>(v2048)
  t387 = extract<47:40>(v2048)
  t388 = extract<39:32>(v2048)
  t389 = extract<31:24>(v2048)
  t390 = extract<23:16>(v2048)
  t391 = extract<15:8>(v2048)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v2055)
  t400 = extract<55:48>(v2055)
  t401 = extract<47:40>(v2055)
  t402 = extract<39:32>(v2055)
  t403 = extract<31:24>(v2055)
  t404 = extract<23:16>(v2055)
  t405 = extract<15:8>(v2055)
  t406 = extract<63:56>(v2054)
  t407 = extract<55:48>(v2054)
  t408 = extract<47:40>(v2054)
  t409 = extract<39:32>(v2054)
  t410 = extract<31:24>(v2054)
  t411 = extract<23:16>(v2054)
  t412 = extract<15:8>(v2054)
  t413 = extract<63:56>(v2051)
  t414 = extract<55:48>(v2051)
  t415 = extract<47:40>(v2051)
  t416 = extract<39:32>(v2051)
  t417 = extract<31:24>(v2051)
  t418 = extract<23:16>(v2051)
  t419 = extract<15:8>(v2051)
  t420 = extract<63:56>(v2247)
  t421 = extract<55:48>(v2247)
  t422 = extract<47:40>(v2247)
  t423 = extract<39:32>(v2247)
  t424 = extract<31:24>(v2247)
  t425 = extract<23:16>(v2247)
  t426 = extract<15:8>(v2247)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2053)
  t435 = extract<55:48>(v2053)
  t436 = extract<47:40>(v2053)
  t437 = extract<39:32>(v2053)
  t438 = extract<31:24>(v2053)
  t439 = extract<23:16>(v2053)
  t440 = extract<15:8>(v2053)
  t441 = extract<63:56>(v2057)
  t442 = extract<55:48>(v2057)
  t443 = extract<47:40>(v2057)
  t444 = extract<39:32>(v2057)
  t445 = extract<31:24>(v2057)
  t446 = extract<23:16>(v2057)
  t447 = extract<15:8>(v2057)
  t448 = extract<63:56>(v2815)
  t449 = extract<55:48>(v2815)
  t450 = extract<47:40>(v2815)
  t451 = extract<39:32>(v2815)
  t452 = extract<31:24>(v2815)
  t453 = extract<23:16>(v2815)
  t454 = extract<15:8>(v2815)
  t455 = extract<63:56>(v2813)
  t456 = extract<55:48>(v2813)
  t457 = extract<47:40>(v2813)
  t458 = extract<39:32>(v2813)
  t459 = extract<31:24>(v2813)
  t460 = extract<23:16>(v2813)
  t461 = extract<15:8>(v2813)
  t462 = (v2865 - v2845)
  t463 = ((extract<31:0>(v2872) + extract<31:0>(v2881)) + zext<?>(v2890))
  t464 = extract<63:56>(v3030)
  t465 = extract<55:48>(v3030)
  t466 = extract<47:40>(v3030)
  t467 = extract<39:32>(v3030)
  t468 = extract<31:24>(v3030)
  t469 = extract<23:16>(v3030)
  t470 = extract<15:8>(v3030)
  t471 = extract<63:56>(v3076)
  t472 = extract<55:48>(v3076)
  t473 = extract<47:40>(v3076)
  t474 = extract<39:32>(v3076)
  t475 = extract<31:24>(v3076)
  t476 = extract<23:16>(v3076)
  t477 = extract<15:8>(v3076)
  t478 = (v3060 - v3045)
  t479 = ((extract<31:0>(v3099) + extract<31:0>(v2881)) + zext<?>(v3108))
  t480 = extract<63:56>(v3136)
  t481 = extract<55:48>(v3136)
  t482 = extract<47:40>(v3136)
  t483 = extract<39:32>(v3136)
  t484 = extract<31:24>(v3136)
  t485 = extract<23:16>(v3136)
  t486 = extract<15:8>(v3136)
  t487 = extract<63:56>(v3162)
  t488 = extract<55:48>(v3162)
  t489 = extract<47:40>(v3162)
  t490 = extract<39:32>(v3162)
  t491 = extract<31:24>(v3162)
  t492 = extract<23:16>(v3162)
  t493 = extract<15:8>(v3162)
  t494 = extract<63:56>(v3188)
  t495 = extract<55:48>(v3188)
  t496 = extract<47:40>(v3188)
  t497 = extract<39:32>(v3188)
  t498 = extract<31:24>(v3188)
  t499 = extract<23:16>(v3188)
  t500 = extract<15:8>(v3188)
  t501 = extract<63:56>(v3203)
  t502 = extract<55:48>(v3203)
  t503 = extract<47:40>(v3203)
  t504 = extract<39:32>(v3203)
  t505 = extract<31:24>(v3203)
  t506 = extract<23:16>(v3203)
  t507 = extract<15:8>(v3203)
  t508 = extract<63:56>(v3216)
  t509 = extract<55:48>(v3216)
  t510 = extract<47:40>(v3216)
  t511 = extract<39:32>(v3216)
  t512 = extract<31:24>(v3216)
  t513 = extract<23:16>(v3216)
  t514 = extract<15:8>(v3216)
  t515 = extract<63:56>(v3229)
  t516 = extract<55:48>(v3229)
  t517 = extract<47:40>(v3229)
  t518 = extract<39:32>(v3229)
  t519 = extract<31:24>(v3229)
  t520 = extract<23:16>(v3229)
  t521 = extract<15:8>(v3229)
  t522 = extract<63:56>(v3255)
  t523 = extract<55:48>(v3255)
  t524 = extract<47:40>(v3255)
  t525 = extract<39:32>(v3255)
  t526 = extract<31:24>(v3255)
  t527 = extract<23:16>(v3255)
  t528 = extract<15:8>(v3255)
  t529 = extract<63:56>(v3381)
  t530 = extract<55:48>(v3381)
  t531 = extract<47:40>(v3381)
  t532 = extract<39:32>(v3381)
  t533 = extract<31:24>(v3381)
  t534 = extract<23:16>(v3381)
  t535 = extract<15:8>(v3381)
  t536 = extract<63:56>(v3425)
  t537 = extract<55:48>(v3425)
  t538 = extract<47:40>(v3425)
  t539 = extract<39:32>(v3425)
  t540 = extract<31:24>(v3425)
  t541 = extract<23:16>(v3425)
  t542 = extract<15:8>(v3425)
  t543 = extract<31:0>(v3830)
  t544 = extract<31:0>(v3905)
  t545 = extract<31:0>(v3963)
  t546 = extract<63:56>(v4028)
  t547 = extract<55:48>(v4028)
  t548 = extract<47:40>(v4028)
  t549 = extract<39:32>(v4028)
  t550 = extract<31:24>(v4028)
  t551 = extract<23:16>(v4028)
  t552 = extract<15:8>(v4028)
  t553 = extract<63:56>(v4048)
  t554 = extract<55:48>(v4048)
  t555 = extract<47:40>(v4048)
  t556 = extract<39:32>(v4048)
  t557 = extract<31:24>(v4048)
  t558 = extract<23:16>(v4048)
  t559 = extract<15:8>(v4048)
  t560 = extract<31:0>(v4122)
  t561 = extract<31:0>(v4222)
  t562 = (v4261 - v4268)
  t563 = (extract<31:0>(v4305) & extract<31:0>(v4336))
  t564 = extract<63:56>(v4339)
  t565 = extract<55:48>(v4339)
  t566 = extract<47:40>(v4339)
  t567 = extract<39:32>(v4339)
  t568 = extract<31:24>(v4338)
  t569 = extract<23:16>(v4338)
  t570 = extract<15:8>(v4338)
  t571 = extract<31:0>(v4397)
  t572 = extract<31:0>(v4463)
  t573 = extract<63:56>(v4515)
  t574 = extract<55:48>(v4515)
  t575 = extract<47:40>(v4515)
  t576 = extract<39:32>(v4515)
  t577 = extract<31:24>(v4515)
  t578 = extract<23:16>(v4515)
  t579 = extract<15:8>(v4515)
  t580 = extract<63:56>(v4606)
  t581 = extract<55:48>(v4606)
  t582 = extract<47:40>(v4606)
  t583 = extract<39:32>(v4606)
  t584 = extract<31:24>(v4606)
  t585 = extract<23:16>(v4606)
  t586 = extract<15:8>(v4606)
  t587 = extract<31:0>(v4624)
  t588 = ((v4611 == 1) ? 0x1 : 0x0)
  t589 = extract<31:0>(v4657)
  t590 = (v4626 & 0x1)
  t591 = extract<63:56>(v4728)
  t592 = extract<55:48>(v4728)
  t593 = extract<47:40>(v4728)
  t594 = extract<39:32>(v4728)
  t595 = extract<31:24>(v4728)
  t596 = extract<23:16>(v4728)
  t597 = extract<15:8>(v4728)
  t598 = extract<31:0>(v4746)
  t599 = ((v4733 == 1) ? 0x1 : 0x0)
  t600 = extract<31:0>(v4783)
  t601 = extract<63:56>(v4839)
  t602 = extract<55:48>(v4839)
  t603 = extract<47:40>(v4839)
  t604 = extract<39:32>(v4839)
  t605 = extract<31:24>(v4839)
  t606 = extract<23:16>(v4839)
  t607 = extract<15:8>(v4839)
  t608 = ((v4844 == 1) ? 0x1 : 0x0)
  t609 = extract<31:0>(v4859)
  t610 = (v4748 & extract<31:0>(v4859))
  t611 = extract<31:0>(v4899)
  t612 = (v4870 & v4704)
  t613 = extract<63:56>(v4928)
  t614 = extract<55:48>(v4928)
  t615 = extract<47:40>(v4928)
  t616 = extract<39:32>(v4928)
  t617 = extract<31:24>(v4927)
  t618 = extract<23:16>(v4927)
  t619 = extract<15:8>(v4927)
  t620 = extract<63:56>(v5078)
  t621 = extract<55:48>(v5078)
  t622 = extract<47:40>(v5078)
  t623 = extract<39:32>(v5078)
  t624 = extract<31:24>(v5078)
  t625 = extract<23:16>(v5078)
  t626 = extract<15:8>(v5078)
  t627 = extract<63:56>(v5290)
  t628 = extract<55:48>(v5290)
  t629 = extract<47:40>(v5290)
  t630 = extract<39:32>(v5290)
  t631 = extract<31:24>(v5290)
  t632 = extract<23:16>(v5290)
  t633 = extract<15:8>(v5290)
  t634 = extract<31:0>(v5558)
  t635 = extract<31:0>(v5644)
  t636 = (v5761 - v5768)
  t637 = ((v5783 == 1) ? 0x1 : 0x0)
  t638 = extract<31:0>(v5785)
  t639 = extract<31:0>(v5813)
  t640 = (v5862 - v5869)
  t641 = extract<31:0>(v5886)
  t642 = ((v5884 == 1) ? 0x1 : 0x0)
  t643 = extract<31:0>(v5919)
  t644 = (v5958 - v5965)
  t645 = extract<31:0>(v5982)
  t646 = ((v5980 == 1) ? 0x1 : 0x0)
  t647 = (v5888 & v5984)
  t648 = extract<31:0>(v6013)
  t649 = extract<63:56>(v6082)
  t650 = extract<55:48>(v6082)
  t651 = extract<47:40>(v6082)
  t652 = extract<39:32>(v6082)
  t653 = extract<31:24>(v6082)
  t654 = extract<23:16>(v6082)
  t655 = extract<15:8>(v6082)
  t656 = extract<63:56>(v6174)
  t657 = extract<55:48>(v6174)
  t658 = extract<47:40>(v6174)
  t659 = extract<39:32>(v6174)
  t660 = extract<31:24>(v6174)
  t661 = extract<23:16>(v6174)
  t662 = extract<15:8>(v6174)
  t663 = extract<63:56>(v6209)
  t664 = extract<55:48>(v6209)
  t665 = extract<47:40>(v6209)
  t666 = extract<39:32>(v6209)
  t667 = extract<31:24>(v6209)
  t668 = extract<23:16>(v6209)
  t669 = extract<15:8>(v6209)
  t670 = extract<63:56>(v6224)
  t671 = extract<55:48>(v6224)
  t672 = extract<47:40>(v6224)
  t673 = extract<39:32>(v6224)
  t674 = extract<31:24>(v6224)
  t675 = extract<23:16>(v6224)
  t676 = extract<15:8>(v6224)
  t677 = extract<63:56>(v6243)
  t678 = extract<55:48>(v6243)
  t679 = extract<47:40>(v6243)
  t680 = extract<39:32>(v6243)
  t681 = extract<31:24>(v6243)
  t682 = extract<23:16>(v6243)
  t683 = extract<15:8>(v6243)
  t684 = extract<31:0>(v6468)
  t685 = extract<63:56>(v8050)
  t686 = extract<55:48>(v8050)
  t687 = extract<47:40>(v8050)
  t688 = extract<39:32>(v8050)
  t689 = extract<31:24>(v8050)
  t690 = extract<23:16>(v8050)
  t691 = extract<15:8>(v8050)
  t692 = extract<63:56>(v8074)
  t693 = extract<55:48>(v8074)
  t694 = extract<47:40>(v8074)
  t695 = extract<39:32>(v8074)
  t696 = extract<31:24>(v8074)
  t697 = extract<23:16>(v8074)
  t698 = extract<15:8>(v8074)
  t699 = extract<63:56>(v8159)
  t700 = extract<55:48>(v8159)
  t701 = extract<47:40>(v8159)
  t702 = extract<39:32>(v8159)
  t703 = extract<31:24>(v8159)
  t704 = extract<23:16>(v8159)
  t705 = extract<15:8>(v8159)
  t706 = extract<63:56>(v8536)
  t707 = extract<55:48>(v8536)
  t708 = extract<47:40>(v8536)
  t709 = extract<39:32>(v8536)
  t710 = extract<31:24>(v8536)
  t711 = extract<23:16>(v8536)
  t712 = extract<15:8>(v8536)
  t713 = extract<63:56>(v8549)
  t714 = extract<55:48>(v8549)
  t715 = extract<47:40>(v8549)
  t716 = extract<39:32>(v8549)
  t717 = extract<31:24>(v8549)
  t718 = extract<23:16>(v8549)
  t719 = extract<15:8>(v8549)
  t720 = extract<63:56>(v8499)
  t721 = extract<55:48>(v8499)
  t722 = extract<47:40>(v8499)
  t723 = extract<39:32>(v8499)
  t724 = extract<31:24>(v8499)
  t725 = extract<23:16>(v8499)
  t726 = extract<15:8>(v8499)
  t727 = extract<63:56>(v8318)
  t728 = extract<55:48>(v8318)
  t729 = extract<47:40>(v8318)
  t730 = extract<39:32>(v8318)
  t731 = extract<31:24>(v8318)
  t732 = extract<23:16>(v8318)
  t733 = extract<15:8>(v8318)
  t734 = extract<63:56>(v8480)
  t735 = extract<55:48>(v8480)
  t736 = extract<47:40>(v8480)
  t737 = extract<39:32>(v8480)
  t738 = extract<31:24>(v8480)
  t739 = extract<23:16>(v8480)
  t740 = extract<15:8>(v8480)
  t741 = (((v8532 == 0) ? 0x1 : 0x0) & 0xdc)
  t742 = zext<?>(v8635)
  t743 = extract<63:56>(v8743)
  t744 = extract<55:48>(v8743)
  t745 = extract<47:40>(v8743)
  t746 = extract<39:32>(v8743)
  t747 = extract<31:24>(v8743)
  t748 = extract<23:16>(v8743)
  t749 = extract<15:8>(v8743)
  t750 = extract<63:56>(v8776)
  t751 = extract<55:48>(v8776)
  t752 = extract<47:40>(v8776)
  t753 = extract<39:32>(v8776)
  t754 = extract<31:24>(v8776)
  t755 = extract<23:16>(v8776)
  t756 = extract<15:8>(v8776)
  t757 = extract<63:56>(v8863)
  t758 = extract<55:48>(v8863)
  t759 = extract<47:40>(v8863)
  t760 = extract<39:32>(v8863)
  t761 = extract<31:24>(v8863)
  t762 = extract<23:16>(v8863)
  t763 = extract<15:8>(v8863)
  t764 = extract<63:56>(v8898)
  t765 = extract<55:48>(v8898)
  t766 = extract<47:40>(v8898)
  t767 = extract<39:32>(v8898)
  t768 = extract<31:24>(v8898)
  t769 = extract<23:16>(v8898)
  t770 = extract<15:8>(v8898)
  t771 = extract<63:56>(v8981)
  t772 = extract<55:48>(v8981)
  t773 = extract<47:40>(v8981)
  t774 = extract<39:32>(v8981)
  t775 = extract<31:24>(v8981)
  t776 = extract<23:16>(v8981)
  t777 = extract<15:8>(v8981)
  t778 = extract<63:56>(v9118)
  t779 = extract<55:48>(v9118)
  t780 = extract<47:40>(v9118)
  t781 = extract<39:32>(v9118)
  t782 = extract<31:24>(v9118)
  t783 = extract<23:16>(v9118)
  t784 = extract<15:8>(v9118)
  t785 = (0x1 & (((v4733 == 1) ? 0x1 : 0x0) & v4633))
  t786 = zext<?>(v9701)
  t787 = (v9702 & extract<31:0>(v4859))
  t788 = extract<63:56>(v9594)
  t789 = extract<55:48>(v9594)
  t790 = extract<47:40>(v9594)
  t791 = extract<39:32>(v9594)
  t792 = extract<31:24>(v9594)
  t793 = extract<23:16>(v9594)
  t794 = extract<15:8>(v9594)
  t795 = extract<63:56>(v9825)
  t796 = extract<55:48>(v9825)
  t797 = extract<47:40>(v9825)
  t798 = extract<39:32>(v9825)
  t799 = extract<31:24>(v9825)
  t800 = extract<23:16>(v9825)
  t801 = extract<15:8>(v9825)
  t802 = extract<63:56>(v9835)
  t803 = extract<55:48>(v9835)
  t804 = extract<47:40>(v9835)
  t805 = extract<39:32>(v9835)
  t806 = extract<31:24>(v9835)
  t807 = extract<23:16>(v9835)
  t808 = extract<15:8>(v9835)
  t809 = extract<31:0>((v9877 + v9910))
  t810 = (v9912 * v4338)
  t811 = (0xc3b03c20 - v9917)
  t812 = (v9922 + 0xabc869c)
  t813 = (v9958 - v9922)
  t814 = extract<63:56>(v9968)
  t815 = extract<55:48>(v9968)
  t816 = extract<47:40>(v9968)
  t817 = extract<39:32>(v9968)
  t818 = extract<31:24>(v9967)
  t819 = extract<23:16>(v9967)
  t820 = extract<15:8>(v9967)
  t821 = (v9922 + v9917)
  t822 = (extract<31:0>(v9998) + 0x8bb2e3e0)
  t823 = (v10007 * v4338)
  t824 = extract<63:56>(v10017)
  t825 = extract<55:48>(v10017)
  t826 = extract<47:40>(v10017)
  t827 = extract<39:32>(v10017)
  t828 = extract<31:24>(v10016)
  t829 = extract<23:16>(v10016)
  t830 = extract<15:8>(v10016)
  t831 = (0x8bb2e3e0 - v10016)
  t832 = extract<63:56>(v10033)
  t833 = extract<55:48>(v10033)
  t834 = extract<47:40>(v10033)
  t835 = extract<39:32>(v10033)
  t836 = extract<31:24>(v10032)
  t837 = extract<23:16>(v10032)
  t838 = extract<15:8>(v10032)
  t839 = extract<31:0>((v10033 + v10069))
  t840 = extract<63:56>(v10078)
  t841 = extract<55:48>(v10078)
  t842 = extract<47:40>(v10078)
  t843 = extract<39:32>(v10078)
  t844 = extract<31:24>((v10033 + v10069))
  t845 = extract<23:16>((v10033 + v10069))
  t846 = extract<15:8>((v10033 + v10069))
  t847 = (v9987 + 0x3c4fc3e0)
  t848 = extract<31:24>(v10429)
  t849 = extract<23:16>(v10429)
  t850 = extract<15:8>(v10429)
  t851 = (0xd9e919b0 + v10032)
  t852 = (v10462 - v10077)
  t853 = (v10077 + v10016)
  t854 = (v10484 + 0x744d1c20)
  t855 = extract<31:24>(v10495)
  t856 = extract<23:16>(v10495)
  t857 = extract<15:8>(v10495)
  t858 = extract<7:0>(v10495)
  t859 = concat(v9855, v9856, v9857, v9858, v9859, v9860, v9861, v9862, v9844, v9845, v9846, v9847, v9848, v9849, v9850, v9851)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812fd2fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d7fc0b: mov rbp, rsp
    rbp = v2791;

    // 0x180d7fc15: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180d7fc1a: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d7fc36: imul rax, rcx
    rax = t1;

    // 0x180d7fc44: mov rdi, rax
    rdi = v2837;

    // 0x180d7fc47: and rdi, rsi
    rdi = t2;

    // 0x180d7fc51: lea r8, [rax + rdx]
    r8 = t3;

    // 0x180d7fc55: and r8, rsi
    r8 = t4;

    // 0x180d7fc58: shr rdx, 0x27
    rdx = t5;

    // 0x180d7fc5c: mov rcx, rax
    rcx = v2837;

    // 0x180d7fc5f: shr rcx, 0x27
    rcx = t6;

    // 0x180d7fc66: adc edx, ecx
    rdx = t7;

    // 0x180d7fc68: shl rdx, 0x27
    rdx = t8;

    // 0x180d7fc6c: or rdx, r8
    rdx = t9;

    // 0x180d7fc6f: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x180d7fcc4: setb bl
    rbx = t10;

    // 0x180d7fcca: or bl, r9b
    rbx = t11;

    // 0x180d7fccd: mov r14, r9
    r14 = v2968;

    // 0x180d7fcd7: sub rdi, rdx
    rdi = t12;

    // 0x180d7fcde: imul rdi, r8
    rdi = v3016;

    // 0x180d7fce2: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x180d7fcee: mov r9, r11
    r9 = v3030;

    // 0x180d7fcf1: and r9, rsi
    r9 = t13;

    // 0x180d7fcf4: add rax, r11
    rax = t14;

    // 0x180d7fcf7: and rax, rsi
    rax = t15;

    // 0x180d7fd07: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180d7fd16: add rsi, r8
    rsi = t16;

    // 0x180d7fd19: mov r8, r11
    r8 = v3030;

    // 0x180d7fd1c: shr r8, 0x27
    r8 = t17;

    // 0x180d7fd23: adc r8d, ecx
    r8 = t18;

    // 0x180d7fd26: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d7fd31: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180d7fd3a: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180d7fd46: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d7fd64: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d7fd73: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d7fd7b: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180d7fd8a: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180d7fd99: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180d7fda8: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180d7fdb7: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x180d7fe19: shl r8, 0x27
    r8 = t19;

    // 0x180d7fe27: sub rdx, rsi
    rdx = t20;

    // 0x180d7fe2a: add rax, rdx
    rax = t21;

    // 0x180d7fe2d: add rax, r8
    rax = t22;

    // 0x180d7fe3a: add rdi, rsi
    rdi = t23;

    // 0x180d7fe45: imul rax, r10
    rax = v3371;

    // 0x180d7fe50: add rdx, r8
    rdx = t24;

    // 0x180d7fe53: imul r10, rdx
    r10 = v3417;

    // 0x180d7fe5b: sub rdx, rax
    rdx = t25;

    // 0x180d7fe5e: mov r9, r14
    r9 = v3012;

    // 0x180d7fe68: imul rdx, r14
    rdx = v3440;

    // 0x180d7fe6c: add rax, rdi
    rax = t26;

    // 0x180d7febd: mov rdi, r8
    rdi = v3415;

    // 0x180d7fec0: mov rsi, r8
    rsi = v3415;

    // 0x180d7fef4: mov r14, qword ptr [rbp - 0x48]
    r14 = v2938;

    // 0x180d7fef8: or r14, rsi
    r14 = v3663;

    // 0x180d7feff: add r14, rax
    r14 = v3595;

    // 0x180d7ff2f: mov rdx, r15
    rdx = v3149;

    // 0x180d7ff38: imul rax, r9
    rax = v3724;

    // 0x180d7ff5a: mov rax, qword ptr [rbp - 0x10]
    rax = v3136;

    // 0x180d7ff5e: mov r9, rax
    r9 = v3794;

    // 0x180d7ff61: xor r9, r8
    r9 = t27;

    // 0x180d7ff64: imul r9, r8
    r9 = t28;

    // 0x180d7ff71: mov rsi, r9
    rsi = v3805;

    // 0x180d7ff76: shr rsi, cl
    rsi = t29;

    // 0x180d7ff82: mov r10, r9
    r10 = v3805;

    // 0x180d7ff87: shr r10, cl
    r10 = t30;

    // 0x180d7ff8a: mov ecx, esi
    rcx = t31;

    // 0x180d7ff8c: shr r10, cl
    r10 = t32;

    // 0x180d7ff8f: xor r10, r9
    r10 = t33;

    // 0x180d7ff92: imul r10, r8
    r10 = t34;

    // 0x180d7ffa0: mov r15, rax
    r15 = v3794;

    // 0x180d7ffa3: xor r15, r8
    r15 = t35;

    // 0x180d7ffa6: imul r15, r8
    r15 = t36;

    // 0x180d7ffaa: mov rsi, r15
    rsi = v3897;

    // 0x180d7ffaf: shr rsi, cl
    rsi = t37;

    // 0x180d7ffb2: mov r9, r15
    r9 = v3897;

    // 0x180d7ffb7: shr r9, cl
    r9 = t38;

    // 0x180d7ffba: mov ecx, esi
    rcx = t39;

    // 0x180d7ffbc: shr r9, cl
    r9 = t40;

    // 0x180d7ffbf: xor r9, r15
    r9 = t41;

    // 0x180d7ffc2: imul r9, r8
    r9 = t42;

    // 0x180d7ffd0: mov r15, rax
    r15 = v3794;

    // 0x180d7ffd3: xor r15, r8
    r15 = t43;

    // 0x180d7ffd6: imul r15, r8
    r15 = t44;

    // 0x180d7ffda: mov rsi, r15
    rsi = v3955;

    // 0x180d7ffdf: shr rsi, cl
    rsi = t45;

    // 0x180d7ffe9: mov r12, r15
    r12 = v3955;

    // 0x180d7ffee: shr r12, cl
    r12 = t46;

    // 0x180d7fff1: mov ecx, esi
    rcx = t47;

    // 0x180d7fff3: shr r12, cl
    r12 = t48;

    // 0x180d7fff6: xor r12, r15
    r12 = t49;

    // 0x180d7fff9: imul r12, r8
    r12 = t50;

    // 0x180d80006: xor r10, r9
    r10 = t51;

    // 0x180d8001a: add rcx, r10
    rcx = t52;

    // 0x180d80021: xor r12, r9
    r12 = t53;

    // 0x180d80030: xor r8, r12
    r8 = t54;

    // 0x180d80033: setne cl
    rcx = t55;

    // 0x180d80044: mov rsi, rax
    rsi = v3794;

    // 0x180d80047: xor rsi, r12
    rsi = t56;

    // 0x180d8004a: imul rsi, r12
    rsi = t57;

    // 0x180d8004e: mov r10, rsi
    r10 = v4114;

    // 0x180d80053: shr r10, cl
    r10 = t58;

    // 0x180d80056: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3425;

    // 0x180d8005a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3381;

    // 0x180d80062: mov r11, rsi
    r11 = v4114;

    // 0x180d80067: shr r11, cl
    r11 = t59;

    // 0x180d8006a: mov ecx, r10d
    rcx = t60;

    // 0x180d8006d: shr r11, cl
    r11 = t61;

    // 0x180d80070: xor r11, rsi
    r11 = t62;

    // 0x180d80073: imul r11, r12
    r11 = t63;

    // 0x180d80077: xor r11, r9
    r11 = t64;

    // 0x180d80086: xor rdi, r11
    rdi = t65;

    // 0x180d80089: setne cl
    rcx = t66;

    // 0x180d8009d: xor rax, r10
    rax = t67;

    // 0x180d800a0: imul rax, r10
    rax = t68;

    // 0x180d800a4: mov rsi, rax
    rsi = v4214;

    // 0x180d800a9: shr rsi, cl
    rsi = t69;

    // 0x180d800ac: mov rdx, rax
    rdx = v4214;

    // 0x180d800b1: shr rdx, cl
    rdx = t70;

    // 0x180d800b4: mov ecx, esi
    rcx = t71;

    // 0x180d800b6: shr rdx, cl
    rdx = t72;

    // 0x180d800b9: xor rdx, rax
    rdx = t73;

    // 0x180d800bc: imul rdx, r10
    rdx = t74;

    // 0x180d800c0: xor rdx, r9
    rdx = t75;

    // 0x180d800d5: setne r9b
    r9 = t76;

    // 0x180d800e0: sete sil
    rsi = t77;

    // 0x180d800e6: or rdi, r8
    rdi = t78;

    // 0x180d800fe: sete cl
    rcx = t79;

    // 0x180d80101: and esi, ecx
    rsi = t80;

    // 0x180d80103: mov rbx, rsi
    rbx = v4339;

    // 0x180d80114: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2813;

    // 0x180d8011b: mov r9, r11
    r9 = v4361;

    // 0x180d8011e: xor r9, rdi
    r9 = t81;

    // 0x180d80121: imul r9, rdi
    r9 = t82;

    // 0x180d8012c: mov rsi, r9
    rsi = v4372;

    // 0x180d80131: shr rsi, cl
    rsi = t83;

    // 0x180d8013f: mov r8, r9
    r8 = v4372;

    // 0x180d80145: shr r8, cl
    r8 = t84;

    // 0x180d80148: mov ecx, esi
    rcx = t85;

    // 0x180d8014a: shr r8, cl
    r8 = t86;

    // 0x180d80157: mov r10, r11
    r10 = v4361;

    // 0x180d8015a: mov r12, r11
    r12 = v4361;

    // 0x180d8015d: xor r10, rdx
    r10 = t87;

    // 0x180d80160: imul r10, rdx
    r10 = t88;

    // 0x180d80164: mov rsi, r10
    rsi = v4455;

    // 0x180d80169: shr rsi, cl
    rsi = t89;

    // 0x180d8016c: xor r8, r9
    r8 = t90;

    // 0x180d8016f: imul r8, rdi
    r8 = t91;

    // 0x180d80173: mov rdi, r10
    rdi = v4455;

    // 0x180d80179: shr rdi, cl
    rdi = t92;

    // 0x180d8017c: mov ecx, esi
    rcx = t93;

    // 0x180d8017e: shr rdi, cl
    rdi = t94;

    // 0x180d80181: xor rdi, r10
    rdi = t95;

    // 0x180d80184: imul rdi, rdx
    rdi = t96;

    // 0x180d80188: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4048;

    // 0x180d8018c: imul rdx, rbx
    rdx = t97;

    // 0x180d801a4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2987;

    // 0x180d801b8: sub r11, rdx
    r11 = t98;

    // 0x180d801bb: imul r11, rcx
    r11 = v4578;

    // 0x180d801bf: xor r8, rdi
    r8 = t99;

    // 0x180d801ce: xor rdx, r8
    rdx = t100;

    // 0x180d801d8: sete cl
    rcx = t101;

    // 0x180d801db: mov r14d, ecx
    r14 = t102;

    // 0x180d801ee: mov r9, r12
    r9 = v4446;

    // 0x180d801f1: xor r9, r8
    r9 = t103;

    // 0x180d801f4: imul r9, r8
    r9 = t104;

    // 0x180d801f8: mov rsi, r9
    rsi = v4647;

    // 0x180d80200: shr rsi, cl
    rsi = t105;

    // 0x180d80203: mov r10, r9
    r10 = v4647;

    // 0x180d80209: shr r10, cl
    r10 = t106;

    // 0x180d8020c: mov ecx, esi
    rcx = t107;

    // 0x180d8020e: shr r10, cl
    r10 = t108;

    // 0x180d80218: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3759;

    // 0x180d80220: xor r10, r9
    r10 = t109;

    // 0x180d80223: imul r10, r8
    r10 = t110;

    // 0x180d80227: mov eax, r14d
    rax = t102;

    // 0x180d8022a: and eax, ebx
    rax = t111;

    // 0x180d8022c: xor r10, rdi
    r10 = t112;

    // 0x180d8023b: xor rsi, r10
    rsi = t113;

    // 0x180d80245: sete cl
    rcx = t114;

    // 0x180d80248: mov ebx, ecx
    rbx = t115;

    // 0x180d8025a: mov r9, r12
    r9 = v4446;

    // 0x180d8025d: mov r14, r12
    r14 = v4446;

    // 0x180d80260: xor r9, r8
    r9 = t116;

    // 0x180d80263: imul r9, r8
    r9 = t117;

    // 0x180d80267: mov rsi, r9
    rsi = v4771;

    // 0x180d80271: shr rsi, cl
    rsi = t118;

    // 0x180d80274: mov r10, r9
    r10 = v4771;

    // 0x180d8027e: shr r10, cl
    r10 = t119;

    // 0x180d80281: mov ecx, esi
    rcx = t120;

    // 0x180d80283: shr r10, cl
    r10 = t121;

    // 0x180d80286: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4013;

    // 0x180d8028e: xor r10, r9
    r10 = t122;

    // 0x180d80291: imul r10, r8
    r10 = t123;

    // 0x180d80295: xor r10, rdi
    r10 = t124;

    // 0x180d802a2: xor rcx, r10
    rcx = t125;

    // 0x180d802b1: sete dl
    rdx = t126;

    // 0x180d802ba: mov ecx, ebx
    rcx = t115;

    // 0x180d802bc: and ecx, edx
    rcx = t127;

    // 0x180d802be: mov r10, rcx
    r10 = v4871;

    // 0x180d802cb: mov r8, r14
    r8 = v4762;

    // 0x180d802ce: xor r8, rdx
    r8 = t128;

    // 0x180d802d1: imul r8, rdx
    r8 = t129;

    // 0x180d802d5: mov rsi, r8
    rsi = v4891;

    // 0x180d802db: shr rsi, cl
    rsi = t130;

    // 0x180d802de: mov r9, r8
    r9 = v4891;

    // 0x180d802e4: shr r9, cl
    r9 = t131;

    // 0x180d802e7: mov ecx, esi
    rcx = t132;

    // 0x180d802e9: shr r9, cl
    r9 = t133;

    // 0x180d802ec: and r10d, eax
    r10 = t134;

    // 0x180d802ef: mov rbx, r10
    rbx = v4928;

    // 0x180d802f6: xor r9, r8
    r9 = t135;

    // 0x180d802f9: imul r9, rdx
    r9 = t136;

    // 0x180d802fd: xor r9, rdi
    r9 = t137;

    // 0x180d80300: add r11, qword ptr [rbp - 0x18]
    r11 = t138;

    // 0x180d80304: sub r9, r11
    r9 = t139;

    // 0x180d80311: add rdx, r9
    rdx = t140;

    // 0x180d8031e: mov r14, r12
    r14 = v4817;

    // 0x180d80321: xor r14, r10
    r14 = v4992;

    // 0x180d80328: mov r13, qword ptr [rbp - 0x40]
    r13 = v2919;

    // 0x180d80337: mov r8, r14
    r8 = v5003;

    // 0x180d8034a: mov rax, r14
    rax = v5003;

    // 0x180d80358: imul rdx, rbx
    rdx = t141;

    // 0x180d8035c: add rdx, r11
    rdx = t142;

    // 0x180d8036d: mov rdx, r12
    rdx = v4817;

    // 0x180d80370: xor rdx, r11
    rdx = v5097;

    // 0x180d80377: mov r8, rdx
    r8 = v5108;

    // 0x180d8037f: mov r9, rdx
    r9 = v5108;

    // 0x180d803a1: mov r10, r12
    r10 = v4817;

    // 0x180d803a4: xor r10, rdx
    r10 = v5161;

    // 0x180d803ab: mov r8, r10
    r8 = v5172;

    // 0x180d803ba: mov r11, r10
    r11 = v5172;

    // 0x180d803ec: mov r15, qword ptr [rbp - 0x100]
    r15 = v3012;

    // 0x180d80403: mov r13, qword ptr [rbp - 0x78]
    r13 = v5078;

    // 0x180d80407: sub r8, r13
    r8 = t143;

    // 0x180d80411: imul r8, rax
    r8 = v5269;

    // 0x180d80415: mov rbx, r8
    rbx = v5290;

    // 0x180d80434: mov r10, r12
    r10 = v4817;

    // 0x180d80437: xor r10, rdx
    r10 = v5316;

    // 0x180d8043e: mov r8, r10
    r8 = v5338;

    // 0x180d80446: mov r11, r10
    r11 = v5338;

    // 0x180d80481: xor r12, rdx
    r12 = v5428;

    // 0x180d80488: mov r8, r12
    r8 = v5437;

    // 0x180d80490: mov rsi, r12
    rsi = v5437;

    // 0x180d804a8: mov r15, r13
    r15 = v5267;

    // 0x180d804ab: sub rsi, r13
    rsi = t144;

    // 0x180d804ae: sub rsi, rbx
    rsi = t145;

    // 0x180d804bb: add r9, rsi
    r9 = t146;

    // 0x180d804c8: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3076;

    // 0x180d804cf: mov r10, r13
    r10 = v5520;

    // 0x180d804d2: xor r10, rax
    r10 = t147;

    // 0x180d804d5: imul r10, rax
    r10 = t148;

    // 0x180d804d9: mov rax, qword ptr [rbp - 0x40]
    rax = v2919;

    // 0x180d804e7: mov r8, r10
    r8 = v5531;

    // 0x180d804ec: shr r8, cl
    r8 = t149;

    // 0x180d804f9: mov r11, r10
    r11 = v5531;

    // 0x180d804fe: shr r11, cl
    r11 = v5582;

    // 0x180d80501: mov ecx, r8d
    rcx = t150;

    // 0x180d80504: shr r11, cl
    r11 = t151;

    // 0x180d8050b: mov r14, qword ptr [rbp - 0x18]
    r14 = v5415;

    // 0x180d80520: mov rbx, r13
    rbx = v5520;

    // 0x180d80523: xor rbx, rdx
    rbx = t152;

    // 0x180d80526: imul rbx, rdx
    rbx = t153;

    // 0x180d8052a: mov r8, rbx
    r8 = v5636;

    // 0x180d8052f: shr r8, cl
    r8 = t154;

    // 0x180d80532: mov r12, rbx
    r12 = v5636;

    // 0x180d80537: shr r12, cl
    r12 = v5651;

    // 0x180d8053a: mov ecx, r8d
    rcx = t155;

    // 0x180d8053d: shr r12, cl
    r12 = t156;

    // 0x180d80540: xor r11, r10
    r11 = t157;

    // 0x180d8054d: imul r11, rcx
    r11 = t158;

    // 0x180d80551: xor r12, rbx
    r12 = t159;

    // 0x180d80554: imul r12, rdx
    r12 = t160;

    // 0x180d80565: mov rax, qword ptr [rbp - 0x68]
    rax = v3663;

    // 0x180d8056b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5290;

    // 0x180d8056f: lea r14, [rdx + r9]
    r14 = v5722;

    // 0x180d80573: add r14, r15
    r14 = t161;

    // 0x180d80580: sub r9, r14
    r9 = t162;

    // 0x180d80591: xor r12, r11
    r12 = t163;

    // 0x180d805a3: sete dl
    rdx = t164;

    // 0x180d805b6: mov r10, r13
    r10 = v5520;

    // 0x180d805b9: xor r10, r15
    r10 = t165;

    // 0x180d805bc: imul r10, r15
    r10 = t166;

    // 0x180d805c0: mov r8, r10
    r8 = v5805;

    // 0x180d805c5: shr r8, cl
    r8 = t167;

    // 0x180d805c8: mov rbx, r10
    rbx = v5805;

    // 0x180d805cd: shr rbx, cl
    rbx = v5820;

    // 0x180d805d0: mov ecx, r8d
    rcx = t168;

    // 0x180d805d3: shr rbx, cl
    rbx = t169;

    // 0x180d805d6: xor rbx, r10
    rbx = t170;

    // 0x180d805d9: imul rbx, r15
    rbx = t171;

    // 0x180d805dd: mov r10d, edx
    r10 = t172;

    // 0x180d805e3: xor rbx, r11
    rbx = t173;

    // 0x180d805f5: sete al
    rax = t174;

    // 0x180d805f8: mov r15d, eax
    r15 = t175;

    // 0x180d8060b: mov rbx, r13
    rbx = v5520;

    // 0x180d8060e: mov rdx, r13
    rdx = v5520;

    // 0x180d80611: xor rbx, rax
    rbx = t176;

    // 0x180d80614: imul rbx, rax
    rbx = t177;

    // 0x180d80618: mov r8, rbx
    r8 = v5911;

    // 0x180d8061d: shr r8, cl
    r8 = t178;

    // 0x180d80620: mov r12, rbx
    r12 = v5911;

    // 0x180d80625: shr r12, cl
    r12 = v5926;

    // 0x180d80628: mov ecx, r8d
    rcx = t179;

    // 0x180d8062b: shr r12, cl
    r12 = t180;

    // 0x180d8062e: xor r12, rbx
    r12 = t181;

    // 0x180d80631: imul r12, rax
    r12 = t182;

    // 0x180d80635: xor r12, r11
    r12 = t183;

    // 0x180d80647: sete al
    rax = t184;

    // 0x180d8064a: mov r12d, eax
    r12 = t185;

    // 0x180d8065d: mov rbx, rdx
    rbx = v5902;

    // 0x180d80660: xor rbx, r13
    rbx = t186;

    // 0x180d80663: imul rbx, r13
    rbx = t187;

    // 0x180d80667: mov r8, rbx
    r8 = v6005;

    // 0x180d8066c: shr r8, cl
    r8 = t188;

    // 0x180d8066f: mov eax, r15d
    rax = t175;

    // 0x180d80672: and eax, r12d
    rax = t189;

    // 0x180d80678: mov rdx, rax
    rdx = v6030;

    // 0x180d80682: mov rax, rbx
    rax = v6005;

    // 0x180d80687: shr rax, cl
    rax = v6050;

    // 0x180d8068a: mov ecx, r8d
    rcx = t190;

    // 0x180d8068d: shr rax, cl
    rax = t191;

    // 0x180d80690: xor rax, rbx
    rax = t192;

    // 0x180d80693: imul rax, r13
    rax = t193;

    // 0x180d80697: xor rax, r11
    rax = t194;

    // 0x180d806a1: mov rcx, rax
    rcx = v6082;

    // 0x180d806a4: sub rcx, qword ptr [rbp - 0x78]
    rcx = t195;

    // 0x180d806a8: sub rcx, qword ptr [rbp - 0x30]
    rcx = t196;

    // 0x180d806ac: sub rcx, qword ptr [rbp - 0x88]
    rcx = v6110;

    // 0x180d806b3: sub rcx, r9
    rcx = v6118;

    // 0x180d806c0: add rax, rcx
    rax = t197;

    // 0x180d806c3: add r14, qword ptr [rbp - 0xb0]
    r14 = t198;

    // 0x180d806ca: add r14, r9
    r14 = v6144;

    // 0x180d806d7: add rcx, r14
    rcx = t199;

    // 0x180d806de: add rcx, rax
    rcx = v6162;

    // 0x180d806e5: mov rax, qword ptr [rbp - 0x38]
    rax = v4339;

    // 0x180d806e9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3136;

    // 0x180d806ed: imul rax, rcx
    rax = t200;

    // 0x180d806fb: imul rdx, rax
    rdx = t201;

    // 0x180d80709: imul rsi, rax
    rsi = t202;

    // 0x180d80711: add rdx, rcx
    rdx = t203;

    // 0x180d8071b: sub rsi, rcx
    rsi = t204;

    // 0x180d8072a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3294;

    // 0x180d80733: mov r13, qword ptr [rbp - 0x90]
    r13 = v3333;

    // 0x180d807a1: mov r10, r13
    r10 = v6280;

    // 0x180d807a4: xor r10, rdx
    r10 = v6438;

    // 0x180d807ab: mov rsi, r10
    rsi = v6449;

    // 0x180d807b6: mov r9, r10
    r9 = v6449;

    // 0x180d807b9: mov r12b, byte ptr [rbp - 1]
    r12 = t205;

    // 0x180d807bd: mov ecx, r12d
    rcx = t206;

    // 0x180d807d9: mov r10, r13
    r10 = v6280;

    // 0x180d807dc: xor r10, rdx
    r10 = v6500;

    // 0x180d807e3: mov rsi, r10
    rsi = v6511;

    // 0x180d807eb: mov r11, r10
    r11 = v6511;

    // 0x180d807ee: mov ecx, r12d
    rcx = t207;

    // 0x180d8080d: mov rbx, r13
    rbx = v6280;

    // 0x180d80810: xor rbx, r10
    rbx = v6565;

    // 0x180d80817: mov rsi, rbx
    rsi = v6576;

    // 0x180d8082c: mov r11, rbx
    r11 = v6576;

    // 0x180d8082f: mov ecx, r12d
    rcx = t208;

    // 0x180d80851: xor r13, rbx
    r13 = v6641;

    // 0x180d80858: mov rsi, r13
    rsi = v6650;

    // 0x180d80870: mov rdx, r13
    rdx = v6650;

    // 0x180d80873: mov ecx, r12d
    rcx = t209;

    // 0x180d808cb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3294;

    // 0x180d808d4: mov r14, rdx
    r14 = v6828;

    // 0x180d80958: mov rax, qword ptr [rbp - 0x98]
    rax = v3473;

    // 0x180d80976: mov rdx, r10
    rdx = v7059;

    // 0x180d809e4: mov rsi, rax
    rsi = v7066;

    // 0x180d809e7: xor rsi, r8
    rsi = v7279;

    // 0x180d809ee: mov r9, rsi
    r9 = v7290;

    // 0x180d809fb: mov rdi, rsi
    rdi = v7290;

    // 0x180d809fe: mov ebx, r12d
    rbx = t210;

    // 0x180d80a01: mov ecx, r12d
    rcx = t211;

    // 0x180d80a17: mov r13, rax
    r13 = v7066;

    // 0x180d80a1a: xor r13, rdx
    r13 = v7331;

    // 0x180d80a21: mov r12, r13
    r12 = v7342;

    // 0x180d80a2a: mov r9, r13
    r9 = v7342;

    // 0x180d80a2d: mov ecx, ebx
    rcx = t210;

    // 0x180d80a4c: mov r12, rax
    r12 = v7066;

    // 0x180d80a4f: xor r12, r8
    r12 = v7395;

    // 0x180d80a56: mov rsi, r12
    rsi = v7406;

    // 0x180d80a66: mov r13, r12
    r13 = v7406;

    // 0x180d80a69: mov ecx, ebx
    rcx = t210;

    // 0x180d80aa3: xor rax, r8
    rax = v7490;

    // 0x180d80aaa: mov rsi, rax
    rsi = v7499;

    // 0x180d80ab3: mov r13, rax
    r13 = v7499;

    // 0x180d80ab6: mov ecx, ebx
    rcx = t210;

    // 0x180d80ae6: mov r13, qword ptr [rbp - 0x40]
    r13 = v2919;

    // 0x180d80b21: mov rax, qword ptr [rbp - 0x20]
    rax = v3294;

    // 0x180d80b62: seta bl
    rbx = t212;

    // 0x180d80ba6: mov rcx, rax
    rcx = v7902;

    // 0x180d80bbb: add r11, rax
    r11 = v7917;

    // 0x180d80bc2: add r11, rcx
    r11 = v7906;

    // 0x180d80bc8: add rax, qword ptr [rbp - 0x138]
    rax = v6243;

    // 0x180d80bcf: mov r14, qword ptr [rbp - 0x60]
    r14 = v4558;

    // 0x180d80bd3: imul rax, r14
    rax = v7957;

    // 0x180d80bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6224;

    // 0x180d80bde: add rcx, rax
    rcx = t213;

    // 0x180d80be1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6209;

    // 0x180d80be5: sub rsi, rax
    rsi = t214;

    // 0x180d80be8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5744;

    // 0x180d80bef: mov rdi, r9
    rdi = v7991;

    // 0x180d80bf2: mov r15, qword ptr [rbp - 0x50]
    r15 = v5277;

    // 0x180d80bf6: or rdi, r15
    rdi = v7995;

    // 0x180d80bfd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5607;

    // 0x180d80c01: mov rax, rdx
    rax = v8015;

    // 0x180d80c04: or rax, rdi
    rax = v7997;

    // 0x180d80c0b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6030;

    // 0x180d80c12: mov r8, r10
    r8 = v8037;

    // 0x180d80c15: mov r12, qword ptr [rbp - 0x58]
    r12 = v4928;

    // 0x180d80c19: or r8, r12
    r8 = v8041;

    // 0x180d80c1c: or r8, rax
    r8 = t215;

    // 0x180d80c26: mov rax, rsi
    rax = v7983;

    // 0x180d80c29: imul rax, r8
    rax = t216;

    // 0x180d80c2d: add rax, rcx
    rax = t217;

    // 0x180d80c3f: or rsi, qword ptr [rbp - 0x48]
    rsi = v2938;

    // 0x180d80c43: mov rax, qword ptr [rbp - 0xf8]
    rax = v2813;

    // 0x180d80c4a: sub rax, qword ptr [rbp - 0x110]
    rax = t218;

    // 0x180d80c51: or rdx, r10
    rdx = v8037;

    // 0x180d80c54: or rsi, r9
    rsi = v7991;

    // 0x180d80c57: mov rcx, r9
    rcx = v7991;

    // 0x180d80c5a: or rsi, rdx
    rsi = v8130;

    // 0x180d80c61: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4090;

    // 0x180d80c65: or rbx, qword ptr [rbp - 0x150]
    rbx = t219;

    // 0x180d80c7e: mov rax, qword ptr [rbp - 0x168]
    rax = v3030;

    // 0x180d80c85: imul r10, rax
    r10 = t220;

    // 0x180d80c89: mov r8, r14
    r8 = v7965;

    // 0x180d80c8c: or r8, qword ptr [rbp - 0x108]
    r8 = t221;

    // 0x180d80c93: or r8, rbx
    r8 = t222;

    // 0x180d80c96: or r8, r12
    r8 = t223;

    // 0x180d80c99: imul r8, rax
    r8 = t224;

    // 0x180d80ca7: mov rdi, r8
    rdi = v8210;

    // 0x180d80caa: imul rdi, r14
    rdi = t225;

    // 0x180d80cae: add rdi, r10
    rdi = t226;

    // 0x180d80cb1: imul r8, r9
    r8 = t227;

    // 0x180d80cb9: imul r9, rax
    r9 = t228;

    // 0x180d80cbd: imul rax, r14
    rax = t229;

    // 0x180d80cc1: add r9, qword ptr [rbp - 0x118]
    r9 = v8236;

    // 0x180d80cc8: add r9, r8
    r9 = t230;

    // 0x180d80ccb: add rax, r8
    rax = t231;

    // 0x180d80cce: imul r9, r15
    r9 = v8252;

    // 0x180d80cd2: mov rbx, r15
    rbx = v7995;

    // 0x180d80cd5: add rdi, r9
    rdi = t232;

    // 0x180d80cd8: mov r15, rax
    r15 = v8260;

    // 0x180d80cdb: sub r15, r9
    r15 = t233;

    // 0x180d80cde: mov rax, rdx
    rax = v8130;

    // 0x180d80ce1: or rax, rcx
    rax = v8144;

    // 0x180d80ce8: mov rcx, rax
    rcx = v8294;

    // 0x180d80cef: add r15, rdi
    r15 = v8274;

    // 0x180d80cfc: mov rax, qword ptr [rbp - 0x178]
    rax = v3162;

    // 0x180d80d03: imul r8, rax
    r8 = t234;

    // 0x180d80d07: mov r9, qword ptr [rbp - 0x38]
    r9 = v4339;

    // 0x180d80d0b: imul r9, rax
    r9 = t235;

    // 0x180d80d19: imul rdi, r9
    rdi = t236;

    // 0x180d80d1d: add rdi, r8
    rdi = t237;

    // 0x180d80d2a: imul r10, r9
    r10 = t238;

    // 0x180d80d3c: imul r8, rax
    r8 = t239;

    // 0x180d80d40: imul rax, r9
    rax = t240;

    // 0x180d80d51: add rax, r9
    rax = t241;

    // 0x180d80d54: add r8, r10
    r8 = t242;

    // 0x180d80d57: add rax, r10
    rax = t243;

    // 0x180d80d5a: mov r13, r12
    r13 = v8041;

    // 0x180d80d5d: mov r14, qword ptr [rbp - 0x60]
    r14 = v4558;

    // 0x180d80d61: or r13, r14
    r13 = t244;

    // 0x180d80d64: mov r9, r8
    r9 = v8389;

    // 0x180d80d67: imul r9, r13
    r9 = t245;

    // 0x180d80d6b: sub rax, r9
    rax = t246;

    // 0x180d80d78: add r10, rax
    r10 = t247;

    // 0x180d80d7b: add rdi, r9
    rdi = t248;

    // 0x180d80d7e: sub r8, r9
    r8 = t249;

    // 0x180d80d81: imul r10, rbx
    r10 = v8432;

    // 0x180d80d85: add rdi, r10
    rdi = t250;

    // 0x180d80d88: sub r8, r10
    r8 = t251;

    // 0x180d80d8f: add r8, rdi
    r8 = v8460;

    // 0x180d80d92: mov rax, qword ptr [rbp - 0x140]
    rax = v4839;

    // 0x180d80d99: or rax, qword ptr [rbp - 0x158]
    rax = t252;

    // 0x180d80da0: mov r9, qword ptr [rbp - 0x110]
    r9 = v3203;

    // 0x180d80da7: add rsi, r9
    rsi = v8497;

    // 0x180d80daa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8019;

    // 0x180d80dae: or rcx, qword ptr [rbp - 0xa0]
    rcx = v8507;

    // 0x180d80db9: or rax, qword ptr [rbp - 0x148]
    rax = t253;

    // 0x180d80dc0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x180d80dc7: mov rax, qword ptr [rbp - 0x78]
    rax = v6174;

    // 0x180d80dce: mov rax, qword ptr [rbp - 0x30]
    rax = v8074;

    // 0x180d80de5: mov r15, rdi
    r15 = v8534;

    // 0x180d80de8: setne sil
    rsi = t254;

    // 0x180d80df0: or sil, dil
    rsi = t254;

    // 0x180d80df3: mov rax, qword ptr [rbp - 0x20]
    rax = v8093;

    // 0x180d80dfe: and sil, al
    rsi = t255;

    // 0x180d80e01: movzx esi, sil
    rsi = t256;

    // 0x180d80e05: or rsi, rcx
    rsi = t257;

    // 0x180d80e12: imul rdi, rsi
    rdi = t258;

    // 0x180d80e20: add rsi, rdi
    rsi = t259;

    // 0x180d80e32: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7997;

    // 0x180d80e39: or rcx, rdx
    rcx = v8679;

    // 0x180d80e40: mov rax, qword ptr [rbp - 0x70]
    rax = v8159;

    // 0x180d80e44: or rax, qword ptr [rbp - 0x108]
    rax = t260;

    // 0x180d80e4b: or rax, r12
    rax = t261;

    // 0x180d80e4e: or rax, rcx
    rax = t262;

    // 0x180d80e5b: imul rdx, rax
    rdx = t263;

    // 0x180d80e69: add rsi, rdx
    rsi = t264;

    // 0x180d80e6c: imul rsi, qword ptr [rbp - 0xf0]
    rsi = t265;

    // 0x180d80e85: imul rdx, rax
    rdx = t266;

    // 0x180d80e93: add rsi, rdx
    rsi = t267;

    // 0x180d80e96: mov r10, qword ptr [rbp - 0x188]
    r10 = v3188;

    // 0x180d80e9d: imul rsi, r10
    rsi = t268;

    // 0x180d80ea8: mov rdx, r13
    rdx = v8409;

    // 0x180d80eab: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v2815;

    // 0x180d80eb2: imul rdx, r8
    rdx = t269;

    // 0x180d80ec0: imul rsi, rdx
    rsi = t270;

    // 0x180d80ec4: add rsi, r8
    rsi = t271;

    // 0x180d80ec7: mov rdi, rsi
    rdi = v8805;

    // 0x180d80eca: sub r10, r8
    r10 = t272;

    // 0x180d80ed7: imul rsi, rdx
    rsi = t273;

    // 0x180d80edb: mov rdx, r10
    rdx = v8815;

    // 0x180d80ede: add rdx, rsi
    rdx = t274;

    // 0x180d80ee1: imul rdx, rbx
    rdx = v8831;

    // 0x180d80ee5: add rdi, rdx
    rdi = t275;

    // 0x180d80ee8: sub rsi, rdx
    rsi = t276;

    // 0x180d80ef0: add rsi, rdi
    rsi = v8843;

    // 0x180d80f04: imul rdx, rax
    rdx = t277;

    // 0x180d80f12: add rsi, rdx
    rsi = t278;

    // 0x180d80f15: imul rsi, r9
    rsi = t279;

    // 0x180d80f20: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4339;

    // 0x180d80f24: mov rdx, rbx
    rdx = v8913;

    // 0x180d80f27: mov r8, qword ptr [rbp - 0x190]
    r8 = v3216;

    // 0x180d80f2e: imul rdx, r8
    rdx = t280;

    // 0x180d80f3c: imul rsi, rdx
    rsi = t281;

    // 0x180d80f40: add rsi, r8
    rsi = t282;

    // 0x180d80f4d: imul rdi, r8
    rdi = t283;

    // 0x180d80f5b: imul r8, rdx
    r8 = t284;

    // 0x180d80f5f: add rdi, r8
    rdi = t285;

    // 0x180d80f62: imul rdi, r13
    rdi = t286;

    // 0x180d80f66: add rsi, rdi
    rsi = t287;

    // 0x180d80f69: sub r8, rdi
    r8 = t288;

    // 0x180d80f6c: imul r8, qword ptr [rbp - 0x28]
    r8 = v8969;

    // 0x180d80f71: add r8, rsi
    r8 = t289;

    // 0x180d80f7b: mov r12, r15
    r12 = v8595;

    // 0x180d80f88: mov r8, qword ptr [rbp - 0x198]
    r8 = v3229;

    // 0x180d80f8f: imul rax, r8
    rax = t290;

    // 0x180d80f93: mov rsi, rbx
    rsi = v8913;

    // 0x180d80f96: imul rsi, r8
    rsi = t291;

    // 0x180d80fa4: imul rdx, rsi
    rdx = t292;

    // 0x180d80fa8: add rdx, rax
    rdx = t293;

    // 0x180d80fb5: mov rdi, r8
    rdi = v9004;

    // 0x180d80fb8: imul rdi, rax
    rdi = t294;

    // 0x180d80fbf: imul rax, r8
    rax = t295;

    // 0x180d80fc3: and r8, 0xffffffffffffff00
    r8 = t296;

    // 0x180d80fca: add r8, rdi
    r8 = t297;

    // 0x180d80fd7: imul rdi, rsi
    rdi = t298;

    // 0x180d80fdb: add r8, rdi
    r8 = t299;

    // 0x180d80fde: add r8, qword ptr [rbp - 0x90]
    r8 = t300;

    // 0x180d80fe5: add rax, rdi
    rax = t301;

    // 0x180d80fe8: imul r8, r14
    r8 = v9078;

    // 0x180d80fec: add rdx, r8
    rdx = t302;

    // 0x180d80fef: sub rax, r8
    rax = t303;

    // 0x180d80ff2: imul rax, qword ptr [rbp - 0x98]
    rax = t304;

    // 0x180d80ffa: add rax, rdx
    rax = t305;

    // 0x180d81007: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3242;

    // 0x180d81012: mov rdx, rbx
    rdx = v8913;

    // 0x180d81027: add r9, rcx
    r9 = v9130;

    // 0x180d8104a: add r10, r8
    r10 = v9156;

    // 0x180d81051: add r9, r13
    r9 = v9176;

    // 0x180d81058: mov rcx, rsi
    rcx = v9128;

    // 0x180d8106c: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4323;

    // 0x180d81073: add rcx, rdi
    rcx = v9210;

    // 0x180d81097: mov rax, rsi
    rax = v9251;

    // 0x180d8109e: or rax, rcx
    rax = v9222;

    // 0x180d810c6: mov rsi, rax
    rsi = v9308;

    // 0x180d810c9: mov rdi, rdx
    rdi = v9309;

    // 0x180d810d9: mov rax, rcx
    rax = v9288;

    // 0x180d810df: add rax, rsi
    rax = v9313;

    // 0x180d810f1: add rsi, rsi
    rsi = v9352;

    // 0x180d810fe: lea rcx, [rax + rdi]
    rcx = v9367;

    // 0x180d81102: mov r12, rcx
    r12 = v9369;

    // 0x180d81105: sub rcx, rsi
    rcx = v9369;

    // 0x180d8110b: mov rsi, rax
    rsi = v9334;

    // 0x180d8112e: add r15, r8
    r15 = v9156;

    // 0x180d81131: sub r15, r13
    r15 = v9464;

    // 0x180d81134: add r15, rcx
    r15 = v9441;

    // 0x180d81144: sub r10, r13
    r10 = v9168;

    // 0x180d81147: imul r15, qword ptr [rbp - 0x50]
    r15 = v9503;

    // 0x180d8114c: add r9, r15
    r9 = v9519;

    // 0x180d81157: add r10, r9
    r10 = v9523;

    // 0x180d8115a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x180d81168: or rbx, qword ptr [rbp - 0x58]
    rbx = t306;

    // 0x180d8116c: or rbx, qword ptr [rbp - 0x10]
    rbx = t307;

    // 0x180d8117a: imul rdx, rbx
    rdx = t308;

    // 0x180d81188: add rcx, rdx
    rcx = t309;

    // 0x180d8118b: imul rcx, qword ptr [rbp - 0x1b8]
    rcx = t310;

    // 0x180d8119d: mov r12, qword ptr [rbp - 0x40]
    r12 = v2919;

    // 0x180d811a4: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3281;

    // 0x180d811b8: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v3268;

    // 0x180d811d2: mov r14, qword ptr [rbp - 0x68]
    r14 = v3663;

    // 0x180d811d6: mov eax, dword ptr [rbp - 0xd0]
    rax = t311;

    // 0x180d811dc: and al, r14b
    rax = t312;

    // 0x180d811df: mov r8d, dword ptr [rbp - 0xc8]
    r8 = t313;

    // 0x180d811e6: and r8b, al
    r8 = t314;

    // 0x180d811f4: mov r9d, dword ptr [rbp - 0xd4]
    r9 = t315;

    // 0x180d811fb: and r9b, byte ptr [rbp - 0xdc]
    r9 = t316;

    // 0x180d81202: mov r15, qword ptr [rbp - 0x80]
    r15 = v2987;

    // 0x180d81209: and al, r9b
    rax = t317;

    // 0x180d8120c: movzx r9d, al
    r9 = t318;

    // 0x180d81210: and r9d, dword ptr [rbp - 0xd8]
    r9 = t319;

    // 0x180d81217: mov r10, qword ptr [rbp - 0x100]
    r10 = v3012;

    // 0x180d81228: or rax, r10
    rax = v9715;

    // 0x180d8122e: mov rdi, r12
    rdi = v9600;

    // 0x180d81234: or rax, r10
    rax = v9731;

    // 0x180d81237: or rax, r8
    rax = v9749;

    // 0x180d8123a: or rax, r9
    rax = t320;

    // 0x180d8123d: or rax, qword ptr [rbp - 0x18]
    rax = v9763;

    // 0x180d81245: mul rdx
    rax = t321;
    rdx = t322;

    // 0x180d81248: add rdx, rbx
    rdx = v9782;

    // 0x180d8124b: add rax, rsi
    rax = t323;

    // 0x180d81258: adc rdx, rsi
    rdx = t324;

    // 0x180d8126c: add rcx, rax
    rcx = t325;

    // 0x180d81279: adc rax, rdx
    rax = t326;

    // 0x180d81294: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3123;

    // 0x180d8129e: add r10, qword ptr [rbp - 0x1b0]
    r10 = t327;

    // 0x180d812a8: mov rsi, r15
    rsi = v9690;

    // 0x180d812b0: mov r9, rdi
    r9 = v9901;

    // 0x180d812b8: lea ecx, [r10 + rax]
    rcx = t328;

    // 0x180d812bc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4339;

    // 0x180d812c0: imul ecx, edi
    rcx = t329;

    // 0x180d812c3: sub eax, ecx
    rax = t330;

    // 0x180d812c5: add r11d, eax
    r11 = t330;

    // 0x180d812c8: imul r11d, esi
    r11 = t330;

    // 0x180d812cc: mov r8, rsi
    r8 = v9894;

    // 0x180d812d3: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3320;

    // 0x180d812da: add eax, esi
    rax = t331;

    // 0x180d812dc: sub eax, r11d
    rax = t332;

    // 0x180d812e3: add r11d, ecx
    r11 = t333;

    // 0x180d812e6: mov rax, r10
    rax = v9877;

    // 0x180d812e9: shr rax, 0x20
    rax = t334;

    // 0x180d812f3: add eax, r10d
    rax = t335;

    // 0x180d812f6: imul eax, edi
    rax = t336;

    // 0x180d812fd: sub r10d, eax
    r10 = t337;

    // 0x180d81304: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3149;

    // 0x180d81320: lea ecx, [r10 + rax]
    rcx = t338;

    // 0x180d8133d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3307;

    // 0x180d81362: mov rax, qword ptr [rbp - 0x118]
    rax = v4817;

    // 0x180d81383: add r12, qword ptr [rbp - 0x160]
    r12 = t339;

    // 0x180d8138a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5744;

    // 0x180d8139f: imul r13, rdi
    r13 = t340;

    // 0x180d813a3: mov rax, rsi
    rax = v10052;

    // 0x180d813a6: add r13, rsi
    r13 = t341;

    // 0x180d813a9: sub rax, r15
    rax = v10215;

    // 0x180d813ac: add r12, rax
    r12 = t342;

    // 0x180d813b9: imul rax, rdi
    rax = t343;

    // 0x180d813c7: add rdi, rax
    rdi = t344;

    // 0x180d813ca: imul rdi, qword ptr [rbp - 0x60]
    rdi = v10249;

    // 0x180d813cf: sub rax, rdi
    rax = t345;

    // 0x180d813dc: add rsi, rax
    rsi = t346;

    // 0x180d813df: imul rsi, qword ptr [rbp - 0x58]
    rsi = t347;

    // 0x180d813e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5607;

    // 0x180d813e8: or rcx, qword ptr [rbp - 0x50]
    rcx = v5277;

    // 0x180d813ec: sub rax, rsi
    rax = t348;

    // 0x180d813f9: add rdx, rax
    rdx = t349;

    // 0x180d813fc: imul rdx, rcx
    rdx = v10302;

    // 0x180d81400: sub rax, rdx
    rax = t350;

    // 0x180d8140d: add rcx, rax
    rcx = t351;

    // 0x180d81414: sub rax, rcx
    rax = v10314;

    // 0x180d81421: add r14, rax
    r14 = t352;

    // 0x180d8142f: mov rax, qword ptr [rbp - 0xa0]
    rax = v6030;

    // 0x180d8143e: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10154;

    // 0x180d81454: mov r9, qword ptr [rbp - 0x70]
    r9 = v9968;

    // 0x180d8145c: add r11d, r9d
    r11 = t333;

    // 0x180d8145f: add r11d, 0x3c4fc3e0
    r11 = t353;

    // 0x180d81466: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x180d81474: mov r10, qword ptr [rbp - 0x10]
    r10 = v10078;

    // 0x180d81478: imul r10d, dword ptr [rbp - 0x80]
    r10 = t338;

    // 0x180d8147d: mov r11, qword ptr [rbp - 0x120]
    r11 = v3320;

    // 0x180d81488: add r11d, dword ptr [rbp - 0x20]
    r11 = t354;

    // 0x180d8148c: sub r11d, r10d
    r11 = t355;

    // 0x180d81493: add r10d, dword ptr [rbp - 0x28]
    r10 = t356;

    // 0x180d81497: lea eax, [r11 + r10]
    rax = t356;

    // 0x180d8149b: add eax, 0x744d1c20
    rax = t357;

    // 0x180d814aa: mov rax, qword ptr [rbp - 0x18]
    rax = v10379;

    // 0x180d814d2: add r15, qword ptr [rbp - 0xb0]
    r15 = v3123;

    // 0x180d814e6: add rax, r12
    rax = v10581;

    // 0x180d814fa: mov r10, qword ptr [rbp - 0x68]
    r10 = v10054;

    // 0x180d81519: add r13, rdi
    r13 = t358;

    // 0x180d8151c: add r13, rsi
    r13 = t359;

    // 0x180d8151f: add r13, rdx
    r13 = t360;

    // 0x180d81522: add r13, qword ptr [r9]
    r13 = t361;

    // 0x180d81525: add r13, rcx
    r13 = v10674;

    // 0x180d81532: add rax, r13
    rax = t362;

    // 0x180d81535: add rax, r14
    rax = v10692;

    // 0x180d81538: mov r12, r9
    r12 = v10438;

    // 0x180d81542: pop rbp
    rbp = v2057;

    // 0x1803dc4e1: mov rsp, r12
    rsp = v10708;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8549;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8499;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8318;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8480;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8662;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8743;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8776;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8863;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8898;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8981;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9118;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9543;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9594;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t363;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dc4f1: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee7f = t371;
    *(uint8_t*)0x7fff001fee7e = t372;
    *(uint8_t*)0x7fff001fee7d = t373;
    *(uint8_t*)0x7fff001fee7c = t374;
    *(uint8_t*)0x7fff001fee7b = t375;
    *(uint8_t*)0x7fff001fee7a = t376;
    *(uint8_t*)0x7fff001fee79 = t377;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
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
    *(uint8_t*)0x7fff001feebf = t385;
    *(uint8_t*)0x7fff001feebe = t386;
    *(uint8_t*)0x7fff001feebd = t387;
    *(uint8_t*)0x7fff001feebc = t388;
    *(uint8_t*)0x7fff001feebb = t389;
    *(uint8_t*)0x7fff001feeba = t390;
    *(uint8_t*)0x7fff001feeb9 = t391;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t392;
    *(uint8_t*)0x7fff001feec6 = t393;
    *(uint8_t*)0x7fff001feec5 = t394;
    *(uint8_t*)0x7fff001feec4 = t395;
    *(uint8_t*)0x7fff001feec3 = t396;
    *(uint8_t*)0x7fff001feec2 = t397;
    *(uint8_t*)0x7fff001feec1 = t398;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t399;
    *(uint8_t*)0x7fff001feee6 = t400;
    *(uint8_t*)0x7fff001feee5 = t401;
    *(uint8_t*)0x7fff001feee4 = t402;
    *(uint8_t*)0x7fff001feee3 = t403;
    *(uint8_t*)0x7fff001feee2 = t404;
    *(uint8_t*)0x7fff001feee1 = t405;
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
    *(uint8_t*)0x7fff001feeff = t406;
    *(uint8_t*)0x7fff001feefe = t407;
    *(uint8_t*)0x7fff001feefd = t408;
    *(uint8_t*)0x7fff001feefc = t409;
    *(uint8_t*)0x7fff001feefb = t410;
    *(uint8_t*)0x7fff001feefa = t411;
    *(uint8_t*)0x7fff001feef9 = t412;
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
    *(uint8_t*)0x7fff001fef0f = t413;
    *(uint8_t*)0x7fff001fef0e = t414;
    *(uint8_t*)0x7fff001fef0d = t415;
    *(uint8_t*)0x7fff001fef0c = t416;
    *(uint8_t*)0x7fff001fef0b = t417;
    *(uint8_t*)0x7fff001fef0a = t418;
    *(uint8_t*)0x7fff001fef09 = t419;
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
    *(uint8_t*)0x7fff001fef37 = t420;
    *(uint8_t*)0x7fff001fef36 = t421;
    *(uint8_t*)0x7fff001fef35 = t422;
    *(uint8_t*)0x7fff001fef34 = t423;
    *(uint8_t*)0x7fff001fef33 = t424;
    *(uint8_t*)0x7fff001fef32 = t425;
    *(uint8_t*)0x7fff001fef31 = t426;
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
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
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
    *(uint8_t*)0x7fff001fef7f = t434;
    *(uint8_t*)0x7fff001fef7e = t435;
    *(uint8_t*)0x7fff001fef7d = t436;
    *(uint8_t*)0x7fff001fef7c = t437;
    *(uint8_t*)0x7fff001fef7b = t438;
    *(uint8_t*)0x7fff001fef7a = t439;
    *(uint8_t*)0x7fff001fef79 = t440;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t441;
    *(uint8_t*)0x7fff001fefbe = t442;
    *(uint8_t*)0x7fff001fefbd = t443;
    *(uint8_t*)0x7fff001fefbc = t444;
    *(uint8_t*)0x7fff001fefbb = t445;
    *(uint8_t*)0x7fff001fefba = t446;
    *(uint8_t*)0x7fff001fefb9 = t447;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180397460: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812fd30f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812fd31a: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x5fd450f29ba6af4bd9e919b00abc869c;

    // 0x1812fd330: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180d7fc0a: push rbp
    *(uint8_t*)0x7fff001fee37 = t441;
    *(uint8_t*)0x7fff001fee36 = t442;
    *(uint8_t*)0x7fff001fee35 = t443;
    *(uint8_t*)0x7fff001fee34 = t444;
    *(uint8_t*)0x7fff001fee33 = t445;
    *(uint8_t*)0x7fff001fee32 = t446;
    *(uint8_t*)0x7fff001fee31 = t447;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d7fc22: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t448;
    *(uint8_t*)0x7fff001fec96 = t449;
    *(uint8_t*)0x7fff001fec95 = t450;
    *(uint8_t*)0x7fff001fec94 = t451;
    *(uint8_t*)0x7fff001fec93 = t452;
    *(uint8_t*)0x7fff001fec92 = t453;
    *(uint8_t*)0x7fff001fec91 = t454;
    *(uint64_t*)0x7fff001fec90 = v2815;

    // 0x180d7fc4a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t455;
    *(uint8_t*)0x7fff001fed3e = t456;
    *(uint8_t*)0x7fff001fed3d = t457;
    *(uint8_t*)0x7fff001fed3c = t458;
    *(uint8_t*)0x7fff001fed3b = t459;
    *(uint8_t*)0x7fff001fed3a = t460;
    *(uint8_t*)0x7fff001fed39 = t461;
    *(uint64_t*)0x7fff001fed38 = v2813;

    // 0x180d7fc63: cmp r8, rdi
    *(bytes<0>*)<sym> = t462;

    // 0x180d7fc66: adc edx, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x180d7fc84: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1ab16ba68c94db39;

    // 0x180d7fc8b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2938;

    // 0x180d7fc9c: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1ab16ba68c94db3a;

    // 0x180d7fcb0: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x4e4eed072dd1fe2c;

    // 0x180d7fcc1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x4e4eed072dd1fe2b;

    // 0x180d7fcc7: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180d7fce7: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t464;
    *(uint8_t*)0x7fff001fecce = t465;
    *(uint8_t*)0x7fff001feccd = t466;
    *(uint8_t*)0x7fff001feccc = t467;
    *(uint8_t*)0x7fff001feccb = t468;
    *(uint8_t*)0x7fff001fecca = t469;
    *(uint8_t*)0x7fff001fecc9 = t470;
    *(uint64_t*)0x7fff001fecc8 = v3030;

    // 0x180d7fd0f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t471;
    *(uint8_t*)0x7fff001fed46 = t472;
    *(uint8_t*)0x7fff001fed45 = t473;
    *(uint8_t*)0x7fff001fed44 = t474;
    *(uint8_t*)0x7fff001fed43 = t475;
    *(uint8_t*)0x7fff001fed42 = t476;
    *(uint8_t*)0x7fff001fed41 = t477;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x180d7fd20: cmp rax, r9
    *(bytes<0>*)<sym> = t478;

    // 0x180d7fd23: adc r8d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x180d7fd2a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x17;
    *(uint8_t*)0x7fff001fed86 = 0x82;
    *(uint8_t*)0x7fff001fed85 = 0xc9;
    *(uint8_t*)0x7fff001fed84 = 0x29;
    *(uint8_t*)0x7fff001fed83 = 0xaf;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0xef;
    *(uint64_t*)0x7fff001fed80 = v3123;

    // 0x180d7fd36: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v3136;

    // 0x180d7fd3f: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x7f;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v3149;

    // 0x180d7fd4e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t487;
    *(uint8_t*)0x7fff001fecbe = t488;
    *(uint8_t*)0x7fff001fecbd = t489;
    *(uint8_t*)0x7fff001fecbc = t490;
    *(uint8_t*)0x7fff001fecbb = t491;
    *(uint8_t*)0x7fff001fecba = t492;
    *(uint8_t*)0x7fff001fecb9 = t493;
    *(uint64_t*)0x7fff001fecb8 = v3162;

    // 0x180d7fd5d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3175;

    // 0x180d7fd6c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t494;
    *(uint8_t*)0x7fff001fecae = t495;
    *(uint8_t*)0x7fff001fecad = t496;
    *(uint8_t*)0x7fff001fecac = t497;
    *(uint8_t*)0x7fff001fecab = t498;
    *(uint8_t*)0x7fff001fecaa = t499;
    *(uint8_t*)0x7fff001feca9 = t500;
    *(uint64_t*)0x7fff001feca8 = v3188;

    // 0x180d7fd83: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t501;
    *(uint8_t*)0x7fff001fed26 = t502;
    *(uint8_t*)0x7fff001fed25 = t503;
    *(uint8_t*)0x7fff001fed24 = t504;
    *(uint8_t*)0x7fff001fed23 = t505;
    *(uint8_t*)0x7fff001fed22 = t506;
    *(uint8_t*)0x7fff001fed21 = t507;
    *(uint64_t*)0x7fff001fed20 = v3203;

    // 0x180d7fd92: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t508;
    *(uint8_t*)0x7fff001feca6 = t509;
    *(uint8_t*)0x7fff001feca5 = t510;
    *(uint8_t*)0x7fff001feca4 = t511;
    *(uint8_t*)0x7fff001feca3 = t512;
    *(uint8_t*)0x7fff001feca2 = t513;
    *(uint8_t*)0x7fff001feca1 = t514;
    *(uint64_t*)0x7fff001feca0 = v3216;

    // 0x180d7fda1: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t515;
    *(uint8_t*)0x7fff001fec9e = t516;
    *(uint8_t*)0x7fff001fec9d = t517;
    *(uint8_t*)0x7fff001fec9c = t518;
    *(uint8_t*)0x7fff001fec9b = t519;
    *(uint8_t*)0x7fff001fec9a = t520;
    *(uint8_t*)0x7fff001fec99 = t521;
    *(uint64_t*)0x7fff001fec98 = v3229;

    // 0x180d7fdb0: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3242;

    // 0x180d7fdbf: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t522;
    *(uint8_t*)0x7fff001fec7e = t523;
    *(uint8_t*)0x7fff001fec7d = t524;
    *(uint8_t*)0x7fff001fec7c = t525;
    *(uint8_t*)0x7fff001fec7b = t526;
    *(uint8_t*)0x7fff001fec7a = t527;
    *(uint8_t*)0x7fff001fec79 = t528;
    *(uint64_t*)0x7fff001fec78 = v3255;

    // 0x180d7fdce: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3268;

    // 0x180d7fddd: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3281;

    // 0x180d7fdec: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x180d7fdf8: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3307;

    // 0x180d7fe07: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xd9;
    *(uint8_t*)0x7fff001fed16 = 0xe9;
    *(uint8_t*)0x7fff001fed15 = 0x19;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0xa;
    *(uint8_t*)0x7fff001fed12 = 0xbc;
    *(uint8_t*)0x7fff001fed11 = 0x86;
    *(uint64_t*)0x7fff001fed10 = v3320;

    // 0x180d7fe12: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3333;

    // 0x180d7fe3d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v3381;

    // 0x180d7fe41: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2987;

    // 0x180d7fe57: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t536;
    *(uint8_t*)0x7fff001fedfe = t537;
    *(uint8_t*)0x7fff001fedfd = t538;
    *(uint8_t*)0x7fff001fedfc = t539;
    *(uint8_t*)0x7fff001fedfb = t540;
    *(uint8_t*)0x7fff001fedfa = t541;
    *(uint8_t*)0x7fff001fedf9 = t542;
    *(uint64_t*)0x7fff001fedf8 = v3425;

    // 0x180d7fe61: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3012;

    // 0x180d7fe80: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x180d7fe91: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d7fea8: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d7fee9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xecb490b7206f7bec;

    // 0x180d7fef0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3663;

    // 0x180d7ff3c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3759;

    // 0x180d7ff8a: mov ecx, esi
    *(bytes<0>*)<sym> = t543;

    // 0x180d7ffba: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x180d7ffe2: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180d7fff1: mov ecx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x180d80002: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4013;

    // 0x180d80009: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t546;
    *(uint8_t*)0x7fff001fec86 = t547;
    *(uint8_t*)0x7fff001fec85 = t548;
    *(uint8_t*)0x7fff001fec84 = t549;
    *(uint8_t*)0x7fff001fec83 = t550;
    *(uint8_t*)0x7fff001fec82 = t551;
    *(uint8_t*)0x7fff001fec81 = t552;
    *(uint64_t*)0x7fff001fec80 = v4028;

    // 0x180d8001d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v4048;

    // 0x180d80036: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4090;

    // 0x180d8005e: mov byte ptr [rcx + rdi], r11b
    *(uint8_t*)0x7fff001fed08 = 0x1;

    // 0x180d8006a: mov ecx, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x180d8008c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4192;

    // 0x180d800b4: mov ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x180d800d2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x180d800d9: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4292;

    // 0x180d800f7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4323;

    // 0x180d80101: and esi, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x180d80106: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v4339;

    // 0x180d80148: mov ecx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x180d8017c: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x180d80190: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v4515;

    // 0x180d80194: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2919;

    // 0x180d8019e: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xdc;

    // 0x180d801aa: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4558;

    // 0x180d801d1: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t580;
    *(uint8_t*)0x7fff001fecde = t581;
    *(uint8_t*)0x7fff001fecdd = t582;
    *(uint8_t*)0x7fff001fecdc = t583;
    *(uint8_t*)0x7fff001fecdb = t584;
    *(uint8_t*)0x7fff001fecda = t585;
    *(uint8_t*)0x7fff001fecd9 = t586;
    *(uint64_t*)0x7fff001fecd8 = v4606;

    // 0x180d801db: mov r14d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x180d801de: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint32_t*)0x7fff001fed54 = t587;

    // 0x180d8020c: mov ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x180d8022a: and eax, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x180d8023e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t591;
    *(uint8_t*)0x7fff001fecee = t592;
    *(uint8_t*)0x7fff001feced = t593;
    *(uint8_t*)0x7fff001fecec = t594;
    *(uint8_t*)0x7fff001feceb = t595;
    *(uint8_t*)0x7fff001fecea = t596;
    *(uint8_t*)0x7fff001fece9 = t597;
    *(uint64_t*)0x7fff001fece8 = v4728;

    // 0x180d80248: mov ebx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x180d8024a: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t599;
    *(uint32_t*)0x7fff001fed5c = t598;

    // 0x180d80277: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x180d80281: mov ecx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x180d802a5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t601;
    *(uint8_t*)0x7fff001fecf6 = t602;
    *(uint8_t*)0x7fff001fecf5 = t603;
    *(uint8_t*)0x7fff001fecf4 = t604;
    *(uint8_t*)0x7fff001fecf3 = t605;
    *(uint8_t*)0x7fff001fecf2 = t606;
    *(uint8_t*)0x7fff001fecf1 = t607;
    *(uint64_t*)0x7fff001fecf0 = v4839;

    // 0x180d802b4: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t608;
    *(uint32_t*)0x7fff001fed58 = t609;

    // 0x180d802bc: and ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180d802e7: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x180d802ec: and r10d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x180d802f2: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t613;
    *(uint8_t*)0x7fff001fedde = t614;
    *(uint8_t*)0x7fff001feddd = t615;
    *(uint8_t*)0x7fff001feddc = t616;
    *(uint8_t*)0x7fff001feddb = t617;
    *(uint8_t*)0x7fff001fedda = t618;
    *(uint8_t*)0x7fff001fedd9 = t619;
    *(uint64_t*)0x7fff001fedd8 = v4928;

    // 0x180d8035f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t620;
    *(uint8_t*)0x7fff001fedbe = t621;
    *(uint8_t*)0x7fff001fedbd = t622;
    *(uint8_t*)0x7fff001fedbc = t623;
    *(uint8_t*)0x7fff001fedbb = t624;
    *(uint8_t*)0x7fff001fedba = t625;
    *(uint8_t*)0x7fff001fedb9 = t626;
    *(uint64_t*)0x7fff001fedb8 = v5078;

    // 0x180d8040d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5277;

    // 0x180d80418: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t627;
    *(uint8_t*)0x7fff001fee06 = t628;
    *(uint8_t*)0x7fff001fee05 = t629;
    *(uint8_t*)0x7fff001fee04 = t630;
    *(uint8_t*)0x7fff001fee03 = t631;
    *(uint8_t*)0x7fff001fee02 = t632;
    *(uint8_t*)0x7fff001fee01 = t633;
    *(uint64_t*)0x7fff001fee00 = v5290;

    // 0x180d8042d: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4817;

    // 0x180d8046d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xace1d17d92e22145;

    // 0x180d80473: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5415;

    // 0x180d80501: mov ecx, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x180d80512: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5607;

    // 0x180d8053a: mov ecx, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x180d8055c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5696;

    // 0x180d80586: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5744;

    // 0x180d805a0: cmp r12, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x180d805a6: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t637;
    *(uint32_t*)0x7fff001fed60 = t638;

    // 0x180d805d0: mov ecx, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x180d805dd: mov r10d, edx
    *(bytes<0>*)<sym> = t638;

    // 0x180d805f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x180d805f8: mov r15d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x180d805fb: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t642;
    *(uint32_t*)0x7fff001fed68 = t641;

    // 0x180d80628: mov ecx, r8d
    *(bytes<0>*)<sym> = t643;

    // 0x180d80644: cmp r12, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x180d8064a: mov r12d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x180d8064d: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t646;
    *(uint32_t*)0x7fff001fed64 = t645;

    // 0x180d80672: and eax, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x180d8067b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6030;

    // 0x180d8068a: mov ecx, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x180d8069a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t649;
    *(uint8_t*)0x7fff001fecd6 = t650;
    *(uint8_t*)0x7fff001fecd5 = t651;
    *(uint8_t*)0x7fff001fecd4 = t652;
    *(uint8_t*)0x7fff001fecd3 = t653;
    *(uint8_t*)0x7fff001fecd2 = t654;
    *(uint8_t*)0x7fff001fecd1 = t655;
    *(uint64_t*)0x7fff001fecd0 = v6082;

    // 0x180d806e1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t656;
    *(uint8_t*)0x7fff001fedbe = t657;
    *(uint8_t*)0x7fff001fedbd = t658;
    *(uint8_t*)0x7fff001fedbc = t659;
    *(uint8_t*)0x7fff001fedbb = t660;
    *(uint8_t*)0x7fff001fedba = t661;
    *(uint8_t*)0x7fff001fedb9 = t662;
    *(uint64_t*)0x7fff001fedb8 = v6174;

    // 0x180d8070d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t663;
    *(uint8_t*)0x7fff001fee06 = t664;
    *(uint8_t*)0x7fff001fee05 = t665;
    *(uint8_t*)0x7fff001fee04 = t666;
    *(uint8_t*)0x7fff001fee03 = t667;
    *(uint8_t*)0x7fff001fee02 = t668;
    *(uint8_t*)0x7fff001fee01 = t669;
    *(uint64_t*)0x7fff001fee00 = v6209;

    // 0x180d80714: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t670;
    *(uint8_t*)0x7fff001fedae = t671;
    *(uint8_t*)0x7fff001fedad = t672;
    *(uint8_t*)0x7fff001fedac = t673;
    *(uint8_t*)0x7fff001fedab = t674;
    *(uint8_t*)0x7fff001fedaa = t675;
    *(uint8_t*)0x7fff001feda9 = t676;
    *(uint64_t*)0x7fff001feda8 = v6224;

    // 0x180d8071e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t677;
    *(uint8_t*)0x7fff001fecfe = t678;
    *(uint8_t*)0x7fff001fecfd = t679;
    *(uint8_t*)0x7fff001fecfc = t680;
    *(uint8_t*)0x7fff001fecfb = t681;
    *(uint8_t*)0x7fff001fecfa = t682;
    *(uint8_t*)0x7fff001fecf9 = t683;
    *(uint64_t*)0x7fff001fecf8 = v6243;

    // 0x180d80730: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d80763: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x180d8076f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180d80791: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d807bd: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d807ee: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d8082f: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d80873: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d808eb: cmp word ptr [rbp - 0x10], dx
    *(bytes<0>*)<sym> = 0xff61;

    // 0x180d808f4: cmp ax, dx
    *(bytes<0>*)<sym> = 0xff61;

    // 0x180d80916: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180d80921: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8092d: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8093c: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8096b: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x77;
    *(uint32_t*)0x7fff001fed70 = 0x77;

    // 0x180d8097c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7092;

    // 0x180d8099a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x180d809a7: cmp bl, dl
    *(bytes<0>*)<sym> = 0x7;

    // 0x180d809bf: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7226;

    // 0x180d809c8: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x10;
    *(uint32_t*)0x7fff001fed74 = 0x10;

    // 0x180d809d4: cmp dl, cl
    *(bytes<0>*)<sym> = 0x19;

    // 0x180d809fe: mov ebx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d80a01: mov ecx, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x180d80b39: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xff89;

    // 0x180d80b42: cmp si, di
    *(bytes<0>*)<sym> = 0xff89;

    // 0x180d80b5f: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d80b6b: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d80b79: cmp dx, word ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d80bf9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7997;

    // 0x180d80c07: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8019;

    // 0x180d80c1f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t685;
    *(uint8_t*)0x7fff001fed9e = t686;
    *(uint8_t*)0x7fff001fed9d = t687;
    *(uint8_t*)0x7fff001fed9c = t688;
    *(uint8_t*)0x7fff001fed9b = t689;
    *(uint8_t*)0x7fff001fed9a = t690;
    *(uint8_t*)0x7fff001fed99 = t691;
    *(uint64_t*)0x7fff001fed98 = v8050;

    // 0x180d80c30: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t692;
    *(uint8_t*)0x7fff001fee06 = t693;
    *(uint8_t*)0x7fff001fee05 = t694;
    *(uint8_t*)0x7fff001fee04 = t695;
    *(uint8_t*)0x7fff001fee03 = t696;
    *(uint8_t*)0x7fff001fee02 = t697;
    *(uint8_t*)0x7fff001fee01 = t698;
    *(uint64_t*)0x7fff001fee00 = v8074;

    // 0x180d80c38: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8093;

    // 0x180d80c6c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t699;
    *(uint8_t*)0x7fff001fedc6 = t700;
    *(uint8_t*)0x7fff001fedc5 = t701;
    *(uint8_t*)0x7fff001fedc4 = t702;
    *(uint8_t*)0x7fff001fedc3 = t703;
    *(uint8_t*)0x7fff001fedc2 = t704;
    *(uint8_t*)0x7fff001fedc1 = t705;
    *(uint64_t*)0x7fff001fedc0 = v8159;

    // 0x180d80ceb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8294;

    // 0x180d80db5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8509;

    // 0x180d80dcb: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t706;
    *(uint8_t*)0x7fff001fee46 = t707;
    *(uint8_t*)0x7fff001fee45 = t708;
    *(uint8_t*)0x7fff001fee44 = t709;
    *(uint8_t*)0x7fff001fee43 = t710;
    *(uint8_t*)0x7fff001fee42 = t711;
    *(uint8_t*)0x7fff001fee41 = t712;
    *(uint64_t*)0x7fff001fee40 = v8536;

    // 0x180d80dd2: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t713;
    *(uint8_t*)0x7fff001fee4e = t714;
    *(uint8_t*)0x7fff001fee4d = t715;
    *(uint8_t*)0x7fff001fee4c = t716;
    *(uint8_t*)0x7fff001fee4b = t717;
    *(uint8_t*)0x7fff001fee4a = t718;
    *(uint8_t*)0x7fff001fee49 = t719;
    *(uint64_t*)0x7fff001fee48 = v8549;

    // 0x180d80dd6: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t720;
    *(uint8_t*)0x7fff001fee7e = t721;
    *(uint8_t*)0x7fff001fee7d = t722;
    *(uint8_t*)0x7fff001fee7c = t723;
    *(uint8_t*)0x7fff001fee7b = t724;
    *(uint8_t*)0x7fff001fee7a = t725;
    *(uint8_t*)0x7fff001fee79 = t726;
    *(uint64_t*)0x7fff001fee78 = v8499;

    // 0x180d80dda: mov qword ptr [rdi + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t727;
    *(uint8_t*)0x7fff001feebe = t728;
    *(uint8_t*)0x7fff001feebd = t729;
    *(uint8_t*)0x7fff001feebc = t730;
    *(uint8_t*)0x7fff001feebb = t731;
    *(uint8_t*)0x7fff001feeba = t732;
    *(uint8_t*)0x7fff001feeb9 = t733;
    *(uint64_t*)0x7fff001feeb8 = v8318;

    // 0x180d80dde: mov qword ptr [rdi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t734;
    *(uint8_t*)0x7fff001feec6 = t735;
    *(uint8_t*)0x7fff001feec5 = t736;
    *(uint8_t*)0x7fff001feec4 = t737;
    *(uint8_t*)0x7fff001feec3 = t738;
    *(uint8_t*)0x7fff001feec2 = t739;
    *(uint8_t*)0x7fff001feec1 = t740;
    *(uint64_t*)0x7fff001feec0 = v8480;

    // 0x180d80dfa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8610;

    // 0x180d80e01: movzx esi, sil
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x180d80e2b: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8662;

    // 0x180d80e3c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8686;

    // 0x180d80e74: mov qword ptr [r15 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t743;
    *(uint8_t*)0x7fff001feee6 = t744;
    *(uint8_t*)0x7fff001feee5 = t745;
    *(uint8_t*)0x7fff001feee4 = t746;
    *(uint8_t*)0x7fff001feee3 = t747;
    *(uint8_t*)0x7fff001feee2 = t748;
    *(uint8_t*)0x7fff001feee1 = t749;
    *(uint64_t*)0x7fff001feee0 = v8743;

    // 0x180d80ea1: mov qword ptr [r15 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t750;
    *(uint8_t*)0x7fff001feefe = t751;
    *(uint8_t*)0x7fff001feefd = t752;
    *(uint8_t*)0x7fff001feefc = t753;
    *(uint8_t*)0x7fff001feefb = t754;
    *(uint8_t*)0x7fff001feefa = t755;
    *(uint8_t*)0x7fff001feef9 = t756;
    *(uint64_t*)0x7fff001feef8 = v8776;

    // 0x180d80ef3: mov qword ptr [r15 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t757;
    *(uint8_t*)0x7fff001fef0e = t758;
    *(uint8_t*)0x7fff001fef0d = t759;
    *(uint8_t*)0x7fff001fef0c = t760;
    *(uint8_t*)0x7fff001fef0b = t761;
    *(uint8_t*)0x7fff001fef0a = t762;
    *(uint8_t*)0x7fff001fef09 = t763;
    *(uint64_t*)0x7fff001fef08 = v8863;

    // 0x180d80f19: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v8898;

    // 0x180d80f74: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t771;
    *(uint8_t*)0x7fff001fef66 = t772;
    *(uint8_t*)0x7fff001fef65 = t773;
    *(uint8_t*)0x7fff001fef64 = t774;
    *(uint8_t*)0x7fff001fef63 = t775;
    *(uint8_t*)0x7fff001fef62 = t776;
    *(uint8_t*)0x7fff001fef61 = t777;
    *(uint64_t*)0x7fff001fef60 = v8981;

    // 0x180d8108a: cmp rcx, rdx
    *(bytes<0>*)<sym> = v9222;

    // 0x180d8108f: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t778;
    *(uint8_t*)0x7fff001fef7e = t779;
    *(uint8_t*)0x7fff001fef7d = t780;
    *(uint8_t*)0x7fff001fef7c = t781;
    *(uint8_t*)0x7fff001fef7b = t782;
    *(uint8_t*)0x7fff001fef7a = t783;
    *(uint8_t*)0x7fff001fef79 = t784;
    *(uint64_t*)0x7fff001fef78 = v9118;

    // 0x180d81120: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d81129: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d81161: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0xc7;
    *(uint8_t*)0x7fff001fefb6 = 0xb8;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0x66;
    *(uint8_t*)0x7fff001fefb3 = 0x9c;
    *(uint8_t*)0x7fff001fefb2 = 0xe2;
    *(uint8_t*)0x7fff001fefb1 = 0x15;
    *(uint64_t*)0x7fff001fefb0 = v9543;

    // 0x180d811d6: mov eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t638;

    // 0x180d811df: mov r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t641;

    // 0x180d811f4: mov r9d, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t598;

    // 0x180d8120c: movzx r9d, al
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x180d81210: and r9d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t787;

    // 0x180d8125b: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t788;
    *(uint8_t*)0x7fff001fefbe = t789;
    *(uint8_t*)0x7fff001fefbd = t790;
    *(uint8_t*)0x7fff001fefbc = t791;
    *(uint8_t*)0x7fff001fefbb = t792;
    *(uint8_t*)0x7fff001fefba = t793;
    *(uint8_t*)0x7fff001fefb9 = t794;
    *(uint64_t*)0x7fff001fefb8 = v9594;

    // 0x180d8127c: mov qword ptr [r13 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t795;
    *(uint8_t*)0x7fff001fefc6 = t796;
    *(uint8_t*)0x7fff001fefc5 = t797;
    *(uint8_t*)0x7fff001fefc4 = t798;
    *(uint8_t*)0x7fff001fefc3 = t799;
    *(uint8_t*)0x7fff001fefc2 = t800;
    *(uint8_t*)0x7fff001fefc1 = t801;
    *(uint64_t*)0x7fff001fefc0 = v9825;

    // 0x180d81283: mov qword ptr [r13 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t802;
    *(uint8_t*)0x7fff001fefce = t803;
    *(uint8_t*)0x7fff001fefcd = t804;
    *(uint8_t*)0x7fff001fefcc = t805;
    *(uint8_t*)0x7fff001fefcb = t806;
    *(uint8_t*)0x7fff001fefca = t807;
    *(uint8_t*)0x7fff001fefc9 = t808;
    *(uint64_t*)0x7fff001fefc8 = v9835;

    // 0x180d812b8: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t809;

    // 0x180d812c0: imul ecx, edi
    *(bytes<0>*)<sym> = t810;

    // 0x180d812c3: sub eax, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x180d812cf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9894;

    // 0x180d812da: add eax, esi
    *(bytes<0>*)<sym> = t812;

    // 0x180d812dc: sub eax, r11d
    *(bytes<0>*)<sym> = t813;

    // 0x180d812df: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t814;
    *(uint8_t*)0x7fff001fedc6 = t815;
    *(uint8_t*)0x7fff001fedc5 = t816;
    *(uint8_t*)0x7fff001fedc4 = t817;
    *(uint8_t*)0x7fff001fedc3 = t818;
    *(uint8_t*)0x7fff001fedc2 = t819;
    *(uint8_t*)0x7fff001fedc1 = t820;
    *(uint64_t*)0x7fff001fedc0 = v9968;

    // 0x180d812e3: add r11d, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x180d812f3: add eax, r10d
    *(bytes<0>*)<sym> = t822;

    // 0x180d812f6: imul eax, edi
    *(bytes<0>*)<sym> = t823;

    // 0x180d812f9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t824;
    *(uint8_t*)0x7fff001fee0e = t825;
    *(uint8_t*)0x7fff001fee0d = t826;
    *(uint8_t*)0x7fff001fee0c = t827;
    *(uint8_t*)0x7fff001fee0b = t828;
    *(uint8_t*)0x7fff001fee0a = t829;
    *(uint8_t*)0x7fff001fee09 = t830;
    *(uint64_t*)0x7fff001fee08 = v10017;

    // 0x180d812fd: sub r10d, eax
    *(bytes<0>*)<sym> = t831;

    // 0x180d81300: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t832;
    *(uint8_t*)0x7fff001fee16 = t833;
    *(uint8_t*)0x7fff001fee15 = t834;
    *(uint8_t*)0x7fff001fee14 = t835;
    *(uint8_t*)0x7fff001fee13 = t836;
    *(uint8_t*)0x7fff001fee12 = t837;
    *(uint8_t*)0x7fff001fee11 = t838;
    *(uint64_t*)0x7fff001fee10 = v10033;

    // 0x180d8130f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x17;
    *(uint8_t*)0x7fff001fedce = 0x82;
    *(uint8_t*)0x7fff001fedcd = 0xc9;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0x2f;
    *(uint8_t*)0x7fff001fedca = 0x51;
    *(uint8_t*)0x7fff001fedc9 = 0xa6;
    *(uint64_t*)0x7fff001fedc8 = v10054;

    // 0x180d81320: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t839;

    // 0x180d81324: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t840;
    *(uint8_t*)0x7fff001fee26 = t841;
    *(uint8_t*)0x7fff001fee25 = t842;
    *(uint8_t*)0x7fff001fee24 = t843;
    *(uint8_t*)0x7fff001fee23 = t844;
    *(uint8_t*)0x7fff001fee22 = t845;
    *(uint8_t*)0x7fff001fee21 = t846;
    *(uint64_t*)0x7fff001fee20 = v10078;

    // 0x180d81337: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0x70;
    *(uint8_t*)0x7fff001fee01 = 0x76;
    *(uint64_t*)0x7fff001fee00 = v10108;

    // 0x180d8135b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xd9;
    *(uint8_t*)0x7fff001fed7a = 0xf8;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint64_t*)0x7fff001fed78 = v10154;

    // 0x180d81424: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9908;

    // 0x180d8143a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10379;

    // 0x180d8145f: add r11d, 0x3c4fc3e0
    *(bytes<0>*)<sym> = t847;

    // 0x180d8146d: mov dword ptr [r9 + 0x198], r11d
    *(uint8_t*)0x7fff001fefdb = t848;
    *(uint8_t*)0x7fff001fefda = t849;
    *(uint8_t*)0x7fff001fefd9 = t850;
    *(uint32_t*)0x7fff001fefd8 = v10429;

    // 0x180d81488: add r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t851;

    // 0x180d8148c: sub r11d, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x180d81493: add r10d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t853;

    // 0x180d8149b: add eax, 0x744d1c20
    *(bytes<0>*)<sym> = t854;

    // 0x180d814a0: mov dword ptr [r9 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t855;
    *(uint8_t*)0x7fff001fefde = t856;
    *(uint8_t*)0x7fff001fefdd = t857;
    *(uint8_t*)0x7fff001fefdc = t858;
    *(uint32_t*)0x7fff001fefdc = v10495;

    // 0x180d814b5: mov dword ptr [r9 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x180d814cb: mov dword ptr [r9 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x85;
    *(uint8_t*)0x7fff001fefe6 = 0xdb;
    *(uint8_t*)0x7fff001fefe5 = 0xfa;
    *(uint8_t*)0x7fff001fefe4 = 0xeb;
    *(uint32_t*)0x7fff001fefe4 = 0x85dbfaeb;

    // 0x180d814e9: mov qword ptr [r9 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x62;
    *(uint8_t*)0x7fff001fefee = 0x92;
    *(uint8_t*)0x7fff001fefed = 0x2c;
    *(uint8_t*)0x7fff001fefec = 0xc2;
    *(uint8_t*)0x7fff001fefeb = 0x95;
    *(uint8_t*)0x7fff001fefea = 0xe3;
    *(uint8_t*)0x7fff001fefe9 = 0xeb;
    *(uint64_t*)0x7fff001fefe8 = v10589;

    // 0x180d81507: mov qword ptr [r9 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180d81512: mov qword ptr [r9 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v10620;

    // 0x1803dc4e4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc4e9;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t859;

    // 0x1803dc4f1: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc4f3;

    // 0xc7b87f669ce256da: add byte ptr [rax], al
    *(uint8_t*)0xc7b87f669ce21598 = 0x30;
```
