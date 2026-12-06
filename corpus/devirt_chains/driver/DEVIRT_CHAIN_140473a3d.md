# Devirtualized pseudocode — chain driver_140473a3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140473a3d` |
| seed | `0xfada45ea93db53c9` |
| insns_emulated | `1549` |
| expected_insns | `1488` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e9292` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1324 |
| raw mem_writes | 2028 |
| stmts after lifting | 3352 |
| constant-only writes before fold | 1726 |
| constant-only writes after fold  | 1726 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1187 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2987 - v2818)
    t2 = (v3000 + v2978)
    t3 = (v3016 + v3008)
    t4 = (v3170 - v2818)
    t5 = (v3246 >> 0x22)
    t6 = (0x30 + v3244)
    t7 = (v3255 & v3259)
    t8 = zext<?>(v3276)
    t9 = zext<?>(v3279)
   t10 = (v3280 << 0x22)
   t11 = (v3288 | v3261)
   t12 = (0x8 + v3257)
   t13 = (v3313 & v3259)
   t14 = (v3333 - v3295)
   t15 = zext<?>(v3375)
   t16 = (v3376 << 0x22)
   t17 = (v3326 + v3393)
   t18 = (v3401 - v2850)
   t19 = (v3409 + v3384)
   t20 = (v3168 - v3257)
   t21 = (v3956 ^ v3954)
   t22 = (v3958 * v3954)
   t23 = (v3969 >> 0x3c)
   t24 = (v3978 >> 0x20)
   t25 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t26 = (v3987 ^ v3965)
   t27 = (v4005 * v3954)
   t28 = (v4018 ^ v4016)
   t29 = (v4020 * v4016)
   t30 = (v4031 >> 0x3c)
   t31 = (v4040 >> 0x20)
   t32 = (v4042 >> (zext<64>(extract<7:0>(v4033)) & 0x3f))
   t33 = (v4049 ^ v4027)
   t34 = (v4056 * v4016)
   t35 = (v4063 ^ v4012)
   t36 = (v4076 ^ v4074)
   t37 = (v4080 * v4074)
   t38 = (v4091 >> 0x3c)
   t39 = (v4100 >> 0x20)
   t40 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t41 = (v4116 ^ v4067)
   t42 = (v4109 ^ v4087)
   t43 = (v4125 * v4074)
   t44 = (v4132 ^ v4012)
   t45 = (v4143 ^ v4136)
   t46 = (v4145 | v4118)
   t47 = concat(0x0, ((v4210 == 1) ? 0x1 : 0x0))
   t48 = (v4227 ^ v4225)
   t49 = (v4240 * v4225)
   t50 = (v4251 >> 0x3c)
   t51 = (v4260 >> 0x20)
   t52 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t53 = (v4269 ^ v4247)
   t54 = (v4332 * v4225)
   t55 = (v4339 ^ v4012)
   t56 = (v4357 ^ v4350)
   t57 = concat(0x0, ((v4364 == 1) ? 0x1 : 0x0))
   t58 = (v4405 ^ v4403)
   t59 = (v4407 * v4403)
   t60 = (v4418 >> 0x3c)
   t61 = (v4427 >> 0x20)
   t62 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t63 = (v4436 ^ v4414)
   t64 = (v4443 * v4403)
   t65 = (v4450 ^ v4012)
   t66 = (v4477 + v4469)
   t67 = (v4503 ^ v4501)
   t68 = (v4505 * v4501)
   t69 = (v4516 >> 0x3c)
   t70 = (v4525 >> 0x20)
   t71 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t72 = (v4543 ^ v4541)
   t73 = (v4545 * v4541)
   t74 = (v4556 >> 0x3c)
   t75 = (v4565 >> 0x20)
   t76 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t77 = (v4534 ^ v4512)
   t78 = (v4581 * v4501)
   t79 = (v4574 ^ v4552)
   t80 = (v4592 * v4541)
   t81 = (v4588 ^ v4599)
   t82 = (v4610 ^ v4603)
   t83 = (v4623 ^ v4619)
   t84 = (v4625 * v4619)
   t85 = (v4636 >> 0x3c)
   t86 = (v4645 >> 0x20)
   t87 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t88 = (v4654 ^ v4632)
   t89 = (v4661 * v4619)
   t90 = (v4668 ^ v4599)
   t91 = (v4679 ^ v4672)
   t92 = (v4681 | v4612)
   t93 = concat(0x0, ((v4735 == 1) ? 0x1 : 0x0))
   t94 = (v4741 ^ v4739)
   t95 = (v4756 * v4739)
   t96 = (v4767 >> 0x3c)
   t97 = (v4776 >> 0x20)
   t98 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t99 = (v4785 ^ v4763)
  t100 = (v4816 * v4739)
  t101 = (v4823 ^ v4599)
  t102 = concat(0x0, ((v4842 == 1) ? 0x1 : 0x0))
  t103 = (v4872 ^ v4870)
  t104 = (v4874 * v4870)
  t105 = (v4885 >> 0x3c)
  t106 = (v4894 >> 0x20)
  t107 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
  t108 = (v4903 ^ v4881)
  t109 = (v4910 * v4870)
  t110 = (v4917 ^ v4599)
  t111 = (v4970 + v4949)
  t112 = concat(extract<63:8>(v4743), 0x0)
  t113 = (v5295 - v5299)
  t114 = (v5598 | v4205)
  t115 = concat(0x1c508481e67417, ((v5605 == 0) ? 0x1 : 0x0))
  t116 = (v5640 + v4921)
  t117 = (v5680 + v5672)
  t118 = concat(0x1c508481e67417, (((v5605 == 0) ? 0x1 : 0x0) | 0x1))
  t119 = concat(0x1c508481e67417, ((((v5605 == 0) ? 0x1 : 0x0) | 0x1) & 0xc3))
  t120 = zext<?>(v5736)
  t121 = (v5746 * v5739)
  t122 = (v5748 + v5299)
  t123 = (v5784 - v5786)
  t124 = (v5788 * v5739)
  t125 = (v5796 + v5786)
  t126 = (v5810 - v5812)
  t127 = (v5814 * v5739)
  t128 = (v5822 + v5812)
  t129 = (v5855 + v5847)
  t130 = (v5865 * v5857)
  t131 = (v5876 - v5872)
  t132 = (v5872 + v3068)
  t133 = -(v5936)
  t134 = (v5938 * v5739)
  t135 = (v5946 + v5936)
  t136 = (v5971 * v5739)
  t137 = zext<?>(v6309)
  t138 = zext<?>(v6370)
  t139 = zext<?>(v6461)
  t140 = zext<?>(v6522)
  t141 = zext<?>(v6553)
  t142 = zext<?>(v6584)
  t143 = zext<?>(v6765)
  t144 = zext<?>(v6856)
  t145 = zext<?>(v6917)
  t146 = zext<?>(v7008)
  t147 = (v7327 - v7158)
  t148 = (v7340 + v7318)
  t149 = (v7356 + v7348)
  t150 = (v7510 - v7158)
  t151 = (v7523 - v7504)
  t152 = (v7504 + v7158)
  t153 = (v7586 >> 0x22)
  t154 = (0x30 + v7584)
  t155 = (v7595 & v7599)
  t156 = zext<?>(v7616)
  t157 = zext<?>(v7619)
  t158 = (v7620 << 0x22)
  t159 = (v7628 | v7601)
  t160 = (0x8 + v7597)
  t161 = (v7653 & v7599)
  t162 = (v7673 - v7635)
  t163 = zext<?>(v7715)
  t164 = (v7716 << 0x22)
  t165 = (v7666 + v7733)
  t166 = (v7741 - v7190)
  t167 = (v7749 + v7724)
  t168 = (v7769 - v7765)
  t169 = (v7785 + v7765)
  t170 = (v7804 + v7812)
  t171 = (v7508 - v7597)
  t172 = (v7933 ^ v7931)
  t173 = (v7937 * v7931)
  t174 = (v7948 >> 0x3c)
  t175 = (v7957 >> 0x20)
  t176 = (v7959 >> (zext<64>(extract<7:0>(v7950)) & 0x3f))
  t177 = (v7975 ^ v7973)
  t178 = (v7977 * v7973)
  t179 = (v7988 >> 0x3c)
  t180 = (v7997 >> 0x20)
  t181 = (v7999 >> (zext<64>(extract<7:0>(v7990)) & 0x3f))
  t182 = (v7966 ^ v7944)
  t183 = (v8013 * v7931)
  t184 = (v8006 ^ v7984)
  t185 = (v8024 * v7973)
  t186 = (v8031 ^ v8020)
  t187 = (v8042 + v8035)
  t188 = (v8054 ^ v8052)
  t189 = (v8056 * v8052)
  t190 = (v8067 >> 0x3c)
  t191 = (v8076 >> 0x20)
  t192 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t193 = (v8085 ^ v8063)
  t194 = (v8092 * v8052)
  t195 = (v8099 ^ v8020)
  t196 = (v8110 ^ v8103)
  t197 = (v8121 ^ v8119)
  t198 = (v8136 * v8119)
  t199 = (v8147 >> 0x3c)
  t200 = (v8156 >> 0x20)
  t201 = (v8158 >> (zext<64>(extract<7:0>(v8149)) & 0x3f))
  t202 = (v8165 ^ v8143)
  t203 = (v8172 * v8119)
  t204 = (v8179 ^ v8020)
  t205 = (v8190 ^ v8183)
  t206 = (v8192 | v8112)
  t207 = concat(0x0, ((v8211 == 1) ? 0x1 : 0x0))
  t208 = (v8217 ^ v8215)
  t209 = (v8219 * v8215)
  t210 = (v8230 >> 0x3c)
  t211 = (v8239 >> 0x20)
  t212 = (v8241 >> (zext<64>(extract<7:0>(v8232)) & 0x3f))
  t213 = (v8248 ^ v8226)
  t214 = (v8255 * v8215)
  t215 = (v8262 ^ v8020)
  t216 = concat(0x0, ((v8288 == 1) ? 0x1 : 0x0))
  t217 = (v8296 ^ v8294)
  t218 = (v8298 * v8294)
  t219 = (v8309 >> 0x3c)
  t220 = (v8318 >> 0x20)
  t221 = (v8320 >> (zext<64>(extract<7:0>(v8311)) & 0x3f))
  t222 = zext<?>(v8334)
  t223 = (v8335 * v8044)
  t224 = (v8327 ^ v8305)
  t225 = (v8346 * v8294)
  t226 = (v8359 ^ v8357)
  t227 = (v8361 * v8357)
  t228 = (v8372 >> 0x3c)
  t229 = (v8381 >> 0x20)
  t230 = (v8383 >> (zext<64>(extract<7:0>(v8374)) & 0x3f))
  t231 = (v8390 ^ v8368)
  t232 = (v8397 * v8357)
  t233 = (v8404 ^ v8353)
  t234 = (v8417 ^ v8415)
  t235 = (v8421 * v8415)
  t236 = (v8432 >> 0x3c)
  t237 = (v8441 >> 0x20)
  t238 = (v8443 >> (zext<64>(extract<7:0>(v8434)) & 0x3f))
  t239 = (v8457 ^ v8408)
  t240 = (v8450 ^ v8428)
  t241 = (v8466 * v8415)
  t242 = (v8473 ^ v8353)
  t243 = (v8484 ^ v8477)
  t244 = (v8513 - v8342)
  t245 = (v8515 + 0xe63e6)
  t246 = (v8486 | v8459)
  t247 = concat(0x0, ((v8551 == 1) ? 0x1 : 0x0))
  t248 = (v8568 ^ v8566)
  t249 = (v8581 * v8566)
  t250 = (v8592 >> 0x3c)
  t251 = (v8601 >> 0x20)
  t252 = (v8603 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
  t253 = (v8610 ^ v8588)
  t254 = (v8673 * v8566)
  t255 = concat(0x0, (0x1 & ((v8551 == 1) ? 0x1 : 0x0)))
  t256 = (v8680 ^ v8353)
  t257 = (v8698 ^ v8691)
  t258 = concat(0x0, ((v8705 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8723)
  t260 = zext<?>(v8726)
  t261 = (v8749 ^ v8747)
  t262 = (v8751 * v8747)
  t263 = (v8762 >> 0x3c)
  t264 = (v8771 >> 0x20)
  t265 = (v8773 >> (zext<64>(extract<7:0>(v8764)) & 0x3f))
  t266 = (v8780 ^ v8758)
  t267 = (v8787 * v8747)
  t268 = (v8794 ^ v8353)
  t269 = (v8542 + v8342)
  t270 = (v8798 - v8805)
  t271 = (v8821 + v8813)
  t272 = (v8823 * v8734)
  t273 = (v8831 + v8805)
  t274 = (v8847 ^ v8845)
  t275 = (v8849 * v8845)
  t276 = (v8860 >> 0x3c)
  t277 = (v8869 >> 0x20)
  t278 = (v8871 >> (zext<64>(extract<7:0>(v8862)) & 0x3f))
  t279 = (v8887 ^ v8885)
  t280 = (v8889 * v8885)
  t281 = (v8900 >> 0x3c)
  t282 = (v8909 >> 0x20)
  t283 = (v8911 >> (zext<64>(extract<7:0>(v8902)) & 0x3f))
  t284 = (v8878 ^ v8856)
  t285 = (v8925 * v8845)
  t286 = (v8918 ^ v8896)
  t287 = (v8936 * v8885)
  t288 = (v8932 ^ v8943)
  t289 = (v8954 ^ v8947)
  t290 = (v8967 ^ v8963)
  t291 = (v8969 * v8963)
  t292 = (v8980 >> 0x3c)
  t293 = (v8989 >> 0x20)
  t294 = (v8991 >> (zext<64>(extract<7:0>(v8982)) & 0x3f))
  t295 = (v8998 ^ v8976)
  t296 = (v9005 * v8963)
  t297 = (v9012 ^ v8943)
  t298 = (v9023 ^ v9016)
  t299 = (v9045 - v8843)
  t300 = (v9025 | v8956)
  t301 = concat(0x0, ((v9079 == 1) ? 0x1 : 0x0))
  t302 = (v9085 ^ v9083)
  t303 = (v9100 * v9083)
  t304 = (v9111 >> 0x3c)
  t305 = (v9120 >> 0x20)
  t306 = (v9122 >> (zext<64>(extract<7:0>(v9113)) & 0x3f))
  t307 = concat(0x0, (((v9079 == 1) ? 0x1 : 0x0) & 0x1))
  t308 = (v9129 ^ v9107)
  t309 = (v9160 * v9083)
  t310 = (v9167 ^ v8943)
  t311 = concat(0x0, ((v9186 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v9193)
  t313 = zext<?>(v9196)
  t314 = (v9219 ^ v9217)
  t315 = (v9221 * v9217)
  t316 = (v9232 >> 0x3c)
  t317 = (v9241 >> 0x20)
  t318 = (v9243 >> (zext<64>(extract<7:0>(v9234)) & 0x3f))
  t319 = (v9250 ^ v9228)
  t320 = (v9257 * v9217)
  t321 = (v9264 ^ v8943)
  t322 = (v9275 - v8843)
  t323 = (v9288 - v9072)
  t324 = (v9317 + v9296)
  t325 = (v9319 * v9204)
  t326 = concat(extract<63:8>(v9087), 0x1)
  t327 = (v9304 + v9327)
  t328 = (v9564 + v8843)
  t329 = (v9574 - v9566)
  t330 = concat(extract<63:8>(v9087), 0x0)
  t331 = (v9824 - v8843)
  t332 = (v9831 - v9072)
  t333 = (v9839 - v9327)
  t334 = (v9847 - v9597)
  t335 = (v9863 + v9855)
  t336 = (v9566 + v9873)
  t337 = (v9875 + v9597)
  t338 = (v9891 + v9883)
  t339 = (v9642 - v9646)
  t340 = (v9945 | v8546)
  t341 = concat(0x81df091a5bdc0e, ((v9952 == 0) ? 0x1 : 0x0))
  t342 = (v9987 + v9268)
  t343 = (v10005 - v10015)
  t344 = (v10027 + v10019)
  t345 = (v10029 * v10037)
  t346 = (v10037 | v10013)
  t347 = concat(0x81df091a5bdc0e, (((v9952 == 0) ? 0x1 : 0x0) & 0xb0))
  t348 = (v10073 | v10052)
  t349 = zext<?>(v10083)
  t350 = (v10075 | v10084)
  t351 = (v10093 * v10086)
  t352 = (v10095 + v9646)
  t353 = (v10131 - v10133)
  t354 = (v10135 * v10086)
  t355 = (v10143 + v10133)
  t356 = (v10157 - v10159)
  t357 = (v10161 * v10086)
  t358 = (v10169 + v10159)
  t359 = (v10202 + v10194)
  t360 = (v10084 | v10043)
  t361 = (v10212 * v10204)
  t362 = (v10223 - v10219)
  t363 = (v10219 + v7408)
  t364 = (v10239 + v10247)
  t365 = (v10281 - v10283)
  t366 = (v10285 * v10086)
  t367 = (v10293 + v10283)
  t368 = (v10283 - v10316)
  t369 = (v10318 * v10086)
  t370 = (v10326 + v10316)
  t371 = (v10370 * v10043)
  t372 = (v10378 + v10366)
  t373 = (v10411 + v10039)
  t374 = (v9979 + v8342)
  t375 = (v10457 | v8495)
  t376 = (v10466 * v10459)
  t377 = (v10459 * v10472)
  t378 = (v10478 + v10474)
  t379 = (v10480 * v10043)
  t380 = (v10474 - v10488)
  t381 = (v10502 + v10500)
  t382 = (v10468 + v9965)
  t383 = (v10516 + v10488)
  t384 = (v10524 + v10512)
  t385 = (v10540 + v10532)
  t386 = (v10542 + v9905)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2050)
  t395 = extract<55:48>(v2050)
  t396 = extract<47:40>(v2050)
  t397 = extract<39:32>(v2050)
  t398 = extract<31:24>(v2050)
  t399 = extract<23:16>(v2050)
  t400 = extract<15:8>(v2050)
  t401 = extract<63:56>(v2054)
  t402 = extract<55:48>(v2054)
  t403 = extract<47:40>(v2054)
  t404 = extract<39:32>(v2054)
  t405 = extract<31:24>(v2054)
  t406 = extract<23:16>(v2054)
  t407 = extract<15:8>(v2054)
  t408 = extract<63:56>(v2058)
  t409 = extract<55:48>(v2058)
  t410 = extract<47:40>(v2058)
  t411 = extract<39:32>(v2058)
  t412 = extract<31:24>(v2058)
  t413 = extract<23:16>(v2058)
  t414 = extract<15:8>(v2058)
  t415 = extract<63:56>(v2056)
  t416 = extract<55:48>(v2056)
  t417 = extract<47:40>(v2056)
  t418 = extract<39:32>(v2056)
  t419 = extract<31:24>(v2056)
  t420 = extract<23:16>(v2056)
  t421 = extract<15:8>(v2056)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2053)
  t430 = extract<55:48>(v2053)
  t431 = extract<47:40>(v2053)
  t432 = extract<39:32>(v2053)
  t433 = extract<31:24>(v2053)
  t434 = extract<23:16>(v2053)
  t435 = extract<15:8>(v2053)
  t436 = extract<63:56>(v2055)
  t437 = extract<55:48>(v2055)
  t438 = extract<47:40>(v2055)
  t439 = extract<39:32>(v2055)
  t440 = extract<31:24>(v2055)
  t441 = extract<23:16>(v2055)
  t442 = extract<15:8>(v2055)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v2403)
  t451 = extract<55:48>(v2403)
  t452 = extract<47:40>(v2403)
  t453 = extract<39:32>(v2403)
  t454 = extract<31:24>(v2403)
  t455 = extract<23:16>(v2403)
  t456 = extract<15:8>(v2403)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2818)
  t472 = extract<55:48>(v2818)
  t473 = extract<47:40>(v2818)
  t474 = extract<39:32>(v2818)
  t475 = extract<31:24>(v2818)
  t476 = extract<23:16>(v2818)
  t477 = extract<15:8>(v2818)
  t478 = extract<63:56>(v3199)
  t479 = extract<55:48>(v3199)
  t480 = extract<47:40>(v3199)
  t481 = extract<39:32>(v3199)
  t482 = extract<31:24>(v3199)
  t483 = extract<23:16>(v3199)
  t484 = extract<15:8>(v3199)
  t485 = (v3261 - 0x30)
  t486 = extract<31:0>(v3248)
  t487 = (v3276 + zext<?>(v3270))
  t488 = extract<63:56>(v3295)
  t489 = extract<55:48>(v3295)
  t490 = extract<47:40>(v3295)
  t491 = extract<39:32>(v3295)
  t492 = extract<31:24>(v3295)
  t493 = extract<23:16>(v3295)
  t494 = extract<15:8>(v3295)
  t495 = extract<63:56>(v3257)
  t496 = extract<55:48>(v3257)
  t497 = extract<47:40>(v3257)
  t498 = extract<39:32>(v3257)
  t499 = extract<31:24>(v3257)
  t500 = extract<23:16>(v3257)
  t501 = extract<15:8>(v3257)
  t502 = extract<63:56>(v3343)
  t503 = extract<55:48>(v3343)
  t504 = extract<47:40>(v3343)
  t505 = extract<39:32>(v3343)
  t506 = extract<31:24>(v3343)
  t507 = extract<23:16>(v3343)
  t508 = extract<15:8>(v3343)
  t509 = (v3326 - 0x8)
  t510 = (extract<31:0>(v3248) + zext<?>(v3369))
  t511 = extract<63:56>(v3543)
  t512 = extract<55:48>(v3543)
  t513 = extract<47:40>(v3543)
  t514 = extract<39:32>(v3543)
  t515 = extract<31:24>(v3543)
  t516 = extract<23:16>(v3543)
  t517 = extract<15:8>(v3543)
  t518 = extract<63:56>(v4205)
  t519 = extract<55:48>(v4205)
  t520 = extract<47:40>(v4205)
  t521 = extract<39:32>(v4205)
  t522 = extract<31:24>(v4205)
  t523 = extract<23:16>(v4205)
  t524 = extract<15:8>(v4205)
  t525 = extract<63:56>(v4078)
  t526 = extract<55:48>(v4078)
  t527 = extract<47:40>(v4078)
  t528 = extract<39:32>(v4078)
  t529 = extract<31:24>(v4078)
  t530 = extract<23:16>(v4078)
  t531 = extract<15:8>(v4078)
  t532 = extract<63:56>(v4289)
  t533 = extract<55:48>(v4289)
  t534 = extract<47:40>(v4289)
  t535 = extract<39:32>(v4289)
  t536 = extract<31:24>(v4289)
  t537 = extract<23:16>(v4289)
  t538 = extract<15:8>(v4289)
  t539 = extract<63:56>(v4319)
  t540 = extract<55:48>(v4319)
  t541 = extract<47:40>(v4319)
  t542 = extract<39:32>(v4319)
  t543 = extract<31:24>(v4319)
  t544 = extract<23:16>(v4319)
  t545 = extract<15:8>(v4319)
  t546 = extract<63:56>(v4359)
  t547 = extract<55:48>(v4359)
  t548 = extract<47:40>(v4359)
  t549 = extract<39:32>(v4359)
  t550 = extract<31:24>(v4359)
  t551 = extract<23:16>(v4359)
  t552 = extract<15:8>(v4359)
  t553 = extract<63:56>(v4621)
  t554 = extract<55:48>(v4621)
  t555 = extract<47:40>(v4621)
  t556 = extract<39:32>(v4621)
  t557 = extract<31:24>(v4621)
  t558 = extract<23:16>(v4621)
  t559 = extract<15:8>(v4621)
  t560 = (v4827 - v4834)
  t561 = extract<63:56>(v5360)
  t562 = extract<55:48>(v5360)
  t563 = extract<47:40>(v5360)
  t564 = extract<39:32>(v5360)
  t565 = extract<31:24>(v5360)
  t566 = extract<23:16>(v5360)
  t567 = extract<15:8>(v5360)
  t568 = extract<63:56>(v5572)
  t569 = extract<55:48>(v5572)
  t570 = extract<47:40>(v5572)
  t571 = extract<39:32>(v5572)
  t572 = extract<31:24>(v5572)
  t573 = extract<23:16>(v5572)
  t574 = extract<15:8>(v5572)
  t575 = ((((v5605 == 0) ? 0x1 : 0x0) | 0x1) & 0xc3)
  t576 = zext<?>(v5735)
  t577 = extract<63:56>(v5752)
  t578 = extract<55:48>(v5752)
  t579 = extract<47:40>(v5752)
  t580 = extract<39:32>(v5752)
  t581 = extract<31:24>(v5752)
  t582 = extract<23:16>(v5752)
  t583 = extract<15:8>(v5752)
  t584 = extract<63:56>(v5826)
  t585 = extract<55:48>(v5826)
  t586 = extract<47:40>(v5826)
  t587 = extract<39:32>(v5826)
  t588 = extract<31:24>(v5826)
  t589 = extract<23:16>(v5826)
  t590 = extract<15:8>(v5826)
  t591 = extract<63:56>(v5904)
  t592 = extract<55:48>(v5904)
  t593 = extract<47:40>(v5904)
  t594 = extract<39:32>(v5904)
  t595 = extract<31:24>(v5904)
  t596 = extract<23:16>(v5904)
  t597 = extract<15:8>(v5904)
  t598 = extract<63:56>(v5808)
  t599 = extract<55:48>(v5808)
  t600 = extract<47:40>(v5808)
  t601 = extract<39:32>(v5808)
  t602 = extract<31:24>(v5808)
  t603 = extract<23:16>(v5808)
  t604 = extract<15:8>(v5808)
  t605 = extract<63:56>(v5950)
  t606 = extract<55:48>(v5950)
  t607 = extract<47:40>(v5950)
  t608 = extract<39:32>(v5950)
  t609 = extract<31:24>(v5950)
  t610 = extract<23:16>(v5950)
  t611 = extract<15:8>(v5950)
  t612 = extract<63:56>(v5983)
  t613 = extract<55:48>(v5983)
  t614 = extract<47:40>(v5983)
  t615 = extract<39:32>(v5983)
  t616 = extract<31:24>(v5983)
  t617 = extract<23:16>(v5983)
  t618 = extract<15:8>(v5983)
  t619 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5992, v5993, v5994, v5995, v5996, v5997, v5998, v5999)
  t620 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t621 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t622 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t623 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5959, v5960, v5961, v5962, v5963, v5964, v5965, v5966)
  t624 = concat(v5924, v5925, v5926, v5927, v5928, v5929, v5930, v5931, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t625 = concat(v5913, v5914, v5915, v5916, v5917, v5918, v5919, v5920, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t626 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t627 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5835, v5836, v5837, v5838, v5839, v5840, v5841, v5842)
  t628 = concat(v5774, v5775, v5776, v5777, v5778, v5779, v5780, v5781, v5763, v5764, v5765, v5766, v5767, v5768, v5769, v5770)
  t629 = extract<63:56>(v6219)
  t630 = extract<55:48>(v6219)
  t631 = extract<47:40>(v6219)
  t632 = extract<39:32>(v6219)
  t633 = extract<31:24>(v6219)
  t634 = extract<23:16>(v6219)
  t635 = extract<15:8>(v6219)
  t636 = extract<63:56>(v7158)
  t637 = extract<55:48>(v7158)
  t638 = extract<47:40>(v7158)
  t639 = extract<39:32>(v7158)
  t640 = extract<31:24>(v7158)
  t641 = extract<23:16>(v7158)
  t642 = extract<15:8>(v7158)
  t643 = extract<63:56>(v7539)
  t644 = extract<55:48>(v7539)
  t645 = extract<47:40>(v7539)
  t646 = extract<39:32>(v7539)
  t647 = extract<31:24>(v7539)
  t648 = extract<23:16>(v7539)
  t649 = extract<15:8>(v7539)
  t650 = extract<63:56>(v7569)
  t651 = extract<55:48>(v7569)
  t652 = extract<47:40>(v7569)
  t653 = extract<39:32>(v7569)
  t654 = extract<31:24>(v7569)
  t655 = extract<23:16>(v7569)
  t656 = extract<15:8>(v7569)
  t657 = (v7601 - 0x30)
  t658 = extract<31:0>(v7588)
  t659 = (v7616 + zext<?>(v7610))
  t660 = extract<63:56>(v7635)
  t661 = extract<55:48>(v7635)
  t662 = extract<47:40>(v7635)
  t663 = extract<39:32>(v7635)
  t664 = extract<31:24>(v7635)
  t665 = extract<23:16>(v7635)
  t666 = extract<15:8>(v7635)
  t667 = extract<63:56>(v7597)
  t668 = extract<55:48>(v7597)
  t669 = extract<47:40>(v7597)
  t670 = extract<39:32>(v7597)
  t671 = extract<31:24>(v7597)
  t672 = extract<23:16>(v7597)
  t673 = extract<15:8>(v7597)
  t674 = extract<63:56>(v7683)
  t675 = extract<55:48>(v7683)
  t676 = extract<47:40>(v7683)
  t677 = extract<39:32>(v7683)
  t678 = extract<31:24>(v7683)
  t679 = extract<23:16>(v7683)
  t680 = extract<15:8>(v7683)
  t681 = (v7666 - 0x8)
  t682 = (extract<31:0>(v7588) + zext<?>(v7709))
  t683 = extract<63:56>(v7816)
  t684 = extract<55:48>(v7816)
  t685 = extract<47:40>(v7816)
  t686 = extract<39:32>(v7816)
  t687 = extract<31:24>(v7816)
  t688 = extract<23:16>(v7816)
  t689 = extract<15:8>(v7816)
  t690 = extract<63:56>(v7883)
  t691 = extract<55:48>(v7883)
  t692 = extract<47:40>(v7883)
  t693 = extract<39:32>(v7883)
  t694 = extract<31:24>(v7883)
  t695 = extract<23:16>(v7883)
  t696 = extract<15:8>(v7883)
  t697 = extract<63:56>(v7935)
  t698 = extract<55:48>(v7935)
  t699 = extract<47:40>(v7935)
  t700 = extract<39:32>(v7935)
  t701 = extract<31:24>(v7935)
  t702 = extract<23:16>(v7935)
  t703 = extract<15:8>(v7935)
  t704 = (v8266 - v8273)
  t705 = (extract<31:0>(v8290) & extract<31:0>(v8213))
  t706 = extract<63:56>(v8342)
  t707 = extract<55:48>(v8342)
  t708 = extract<47:40>(v8342)
  t709 = extract<39:32>(v8342)
  t710 = extract<31:24>(v8342)
  t711 = extract<23:16>(v8342)
  t712 = extract<15:8>(v8342)
  t713 = extract<63:56>(v8546)
  t714 = extract<55:48>(v8546)
  t715 = extract<47:40>(v8546)
  t716 = extract<39:32>(v8546)
  t717 = extract<31:24>(v8546)
  t718 = extract<23:16>(v8546)
  t719 = extract<15:8>(v8546)
  t720 = extract<63:56>(v8419)
  t721 = extract<55:48>(v8419)
  t722 = extract<47:40>(v8419)
  t723 = extract<39:32>(v8419)
  t724 = extract<31:24>(v8419)
  t725 = extract<23:16>(v8419)
  t726 = extract<15:8>(v8419)
  t727 = extract<63:56>(v8630)
  t728 = extract<55:48>(v8630)
  t729 = extract<47:40>(v8630)
  t730 = extract<39:32>(v8630)
  t731 = extract<31:24>(v8630)
  t732 = extract<23:16>(v8630)
  t733 = extract<15:8>(v8630)
  t734 = extract<63:56>(v8660)
  t735 = extract<55:48>(v8660)
  t736 = extract<47:40>(v8660)
  t737 = extract<39:32>(v8660)
  t738 = extract<31:24>(v8660)
  t739 = extract<23:16>(v8660)
  t740 = extract<15:8>(v8660)
  t741 = extract<63:56>(v8700)
  t742 = extract<55:48>(v8700)
  t743 = extract<47:40>(v8700)
  t744 = extract<39:32>(v8700)
  t745 = extract<31:24>(v8700)
  t746 = extract<23:16>(v8700)
  t747 = extract<15:8>(v8700)
  t748 = (0x1 & ((v8551 == 1) ? 0x1 : 0x0))
  t749 = zext<?>(v8722)
  t750 = (extract<31:0>(v8720) & v8723)
  t751 = extract<63:56>(v8727)
  t752 = extract<55:48>(v8727)
  t753 = extract<47:40>(v8727)
  t754 = extract<39:32>(v8727)
  t755 = extract<31:24>(v8726)
  t756 = extract<23:16>(v8726)
  t757 = extract<15:8>(v8726)
  t758 = extract<63:56>(v8965)
  t759 = extract<55:48>(v8965)
  t760 = extract<47:40>(v8965)
  t761 = extract<39:32>(v8965)
  t762 = extract<31:24>(v8965)
  t763 = extract<23:16>(v8965)
  t764 = extract<15:8>(v8965)
  t765 = (v9171 - v9178)
  t766 = (((v9079 == 1) ? 0x1 : 0x0) & 0x1)
  t767 = zext<?>(v9192)
  t768 = (extract<31:0>(v9190) & v9193)
  t769 = extract<63:56>(v9197)
  t770 = extract<55:48>(v9197)
  t771 = extract<47:40>(v9197)
  t772 = extract<39:32>(v9197)
  t773 = extract<31:24>(v9196)
  t774 = extract<23:16>(v9196)
  t775 = extract<15:8>(v9196)
  t776 = extract<63:56>(v8843)
  t777 = extract<55:48>(v8843)
  t778 = extract<47:40>(v8843)
  t779 = extract<39:32>(v8843)
  t780 = extract<31:24>(v8843)
  t781 = extract<23:16>(v8843)
  t782 = extract<15:8>(v8843)
  t783 = extract<63:56>(v9072)
  t784 = extract<55:48>(v9072)
  t785 = extract<47:40>(v9072)
  t786 = extract<39:32>(v9072)
  t787 = extract<31:24>(v9072)
  t788 = extract<23:16>(v9072)
  t789 = extract<15:8>(v9072)
  t790 = extract<63:56>(v9707)
  t791 = extract<55:48>(v9707)
  t792 = extract<47:40>(v9707)
  t793 = extract<39:32>(v9707)
  t794 = extract<31:24>(v9707)
  t795 = extract<23:16>(v9707)
  t796 = extract<15:8>(v9707)
  t797 = extract<63:56>(v9919)
  t798 = extract<55:48>(v9919)
  t799 = extract<47:40>(v9919)
  t800 = extract<39:32>(v9919)
  t801 = extract<31:24>(v9919)
  t802 = extract<23:16>(v9919)
  t803 = extract<15:8>(v9919)
  t804 = (((v9952 == 0) ? 0x1 : 0x0) & 0xb0)
  t805 = zext<?>(v10082)
  t806 = extract<63:56>(v9905)
  t807 = extract<55:48>(v9905)
  t808 = extract<47:40>(v9905)
  t809 = extract<39:32>(v9905)
  t810 = extract<31:24>(v9905)
  t811 = extract<23:16>(v9905)
  t812 = extract<15:8>(v9905)
  t813 = extract<63:56>(v10099)
  t814 = extract<55:48>(v10099)
  t815 = extract<47:40>(v10099)
  t816 = extract<39:32>(v10099)
  t817 = extract<31:24>(v10099)
  t818 = extract<23:16>(v10099)
  t819 = extract<15:8>(v10099)
  t820 = extract<63:56>(v10173)
  t821 = extract<55:48>(v10173)
  t822 = extract<47:40>(v10173)
  t823 = extract<39:32>(v10173)
  t824 = extract<31:24>(v10173)
  t825 = extract<23:16>(v10173)
  t826 = extract<15:8>(v10173)
  t827 = extract<63:56>(v10251)
  t828 = extract<55:48>(v10251)
  t829 = extract<47:40>(v10251)
  t830 = extract<39:32>(v10251)
  t831 = extract<31:24>(v10251)
  t832 = extract<23:16>(v10251)
  t833 = extract<15:8>(v10251)
  t834 = extract<63:56>(v10155)
  t835 = extract<55:48>(v10155)
  t836 = extract<47:40>(v10155)
  t837 = extract<39:32>(v10155)
  t838 = extract<31:24>(v10155)
  t839 = extract<23:16>(v10155)
  t840 = extract<15:8>(v10155)
  t841 = extract<63:56>(v10297)
  t842 = extract<55:48>(v10297)
  t843 = extract<47:40>(v10297)
  t844 = extract<39:32>(v10297)
  t845 = extract<31:24>(v10297)
  t846 = extract<23:16>(v10297)
  t847 = extract<15:8>(v10297)
  t848 = extract<63:56>(v10330)
  t849 = extract<55:48>(v10330)
  t850 = extract<47:40>(v10330)
  t851 = extract<39:32>(v10330)
  t852 = extract<31:24>(v10330)
  t853 = extract<23:16>(v10330)
  t854 = extract<15:8>(v10330)
  t855 = extract<63:56>(v10382)
  t856 = extract<55:48>(v10382)
  t857 = extract<47:40>(v10382)
  t858 = extract<39:32>(v10382)
  t859 = extract<31:24>(v10382)
  t860 = extract<23:16>(v10382)
  t861 = extract<15:8>(v10382)
  t862 = extract<63:56>(v10419)
  t863 = extract<55:48>(v10419)
  t864 = extract<47:40>(v10419)
  t865 = extract<39:32>(v10419)
  t866 = extract<31:24>(v10419)
  t867 = extract<23:16>(v10419)
  t868 = extract<15:8>(v10419)
  t869 = extract<63:56>(v10438)
  t870 = extract<55:48>(v10438)
  t871 = extract<47:40>(v10438)
  t872 = extract<39:32>(v10438)
  t873 = extract<31:24>(v10438)
  t874 = extract<23:16>(v10438)
  t875 = extract<15:8>(v10438)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14110686b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b540cf: mov rbp, rsp
    rbp = v2783;

    // 0x140b540d9: mov r13, r12
    r13 = v2673;

    // 0x140b540e3: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140b540eb: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x140b54114: mov r11, qword ptr [r13 + 0xa8]
    r11 = v2315;

    // 0x140b54150: mov rdi, rsi
    rdi = v2898;

    // 0x140b54163: imul r8, rcx
    r8 = v2918;

    // 0x140b54198: mov rbx, r9
    rbx = v2820;

    // 0x140b5419b: mov r8, qword ptr [r13 + 0xc0]
    r8 = v2390;

    // 0x140b541a9: sub r8, r10
    r8 = t1;

    // 0x140b541ac: add r8, rdi
    r8 = t2;

    // 0x140b541b9: add r15, r8
    r15 = t3;

    // 0x140b541d6: mov r14, r8
    r14 = v3037;

    // 0x140b54222: add rdi, r9
    rdi = v3124;

    // 0x140b5422d: imul rdi, rcx
    rdi = v3147;

    // 0x140b54240: mov rdi, r14
    rdi = v3168;

    // 0x140b54247: sub rdi, r10
    rdi = t4;

    // 0x140b5424a: sub rdi, r15
    rdi = v3183;

    // 0x140b5424d: add r15, r10
    r15 = v2818;

    // 0x140b54266: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x140b5426a: mov rdi, r9
    rdi = v3244;

    // 0x140b5426d: shr rdi, 0x22
    rdi = t5;

    // 0x140b54271: lea r8, [r9 + 0x30]
    r8 = t6;

    // 0x140b54275: mov r10, r9
    r10 = v3244;

    // 0x140b54282: and r8, r9
    r8 = t7;

    // 0x140b54289: mov r15d, edi
    r15 = t8;

    // 0x140b5428c: adc r15d, 0
    r15 = t9;

    // 0x140b54290: shl r15, 0x22
    r15 = t10;

    // 0x140b54294: or r15, r8
    r15 = t11;

    // 0x140b5429b: lea r8, [r10 + 8]
    r8 = t12;

    // 0x140b542a3: and r8, r9
    r8 = t13;

    // 0x140b542a6: mov r9, r14
    r9 = v3168;

    // 0x140b542a9: sub r9, r15
    r9 = t14;

    // 0x140b542ac: imul r9, rcx
    r9 = v3335;

    // 0x140b542c5: adc edi, 0
    rdi = t15;

    // 0x140b542c8: shl rdi, 0x22
    rdi = t16;

    // 0x140b542d9: add r8, r9
    r8 = t17;

    // 0x140b542dc: sub r8, r11
    r8 = t18;

    // 0x140b542df: add r8, rdi
    r8 = t19;

    // 0x140b542e9: sub r9, r8
    r9 = v3429;

    // 0x140b542f6: add r15, r8
    r15 = v3445;

    // 0x140b542fd: add r15, r9
    r15 = v3464;

    // 0x140b54314: mov r15, rbx
    r15 = v2985;

    // 0x140b5432b: sub r14, r10
    r14 = t20;

    // 0x140b5432e: imul r14, rcx
    r14 = v3535;

    // 0x140b54339: imul rdi, rcx
    rdi = v3527;

    // 0x140b5434a: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x140b5435b: mov r8, rcx
    r8 = v3589;

    // 0x140b5435e: mov rbx, rcx
    rbx = v3589;

    // 0x140b54361: xor r8, rdi
    r8 = v3591;

    // 0x140b54368: mov rcx, r8
    rcx = v3604;

    // 0x140b5436f: mov rsi, r8
    rsi = v3604;

    // 0x140b54376: shr rsi, cl
    rsi = v3619;

    // 0x140b54383: mov r10, rbx
    r10 = v3595;

    // 0x140b54386: xor r10, r9
    r10 = v3633;

    // 0x140b5438d: mov rcx, r10
    rcx = v3644;

    // 0x140b54394: mov r11, r10
    r11 = v3644;

    // 0x140b543c6: mov r9, rbx
    r9 = v3595;

    // 0x140b543c9: xor r9, r8
    r9 = v3712;

    // 0x140b543d0: mov rcx, r9
    rcx = v3723;

    // 0x140b543d7: mov r10, r9
    r10 = v3723;

    // 0x140b54402: mov r10, rbx
    r10 = v3595;

    // 0x140b54405: mov r12, rbx
    r12 = v3595;

    // 0x140b5440f: xor r10, r9
    r10 = v3779;

    // 0x140b54416: mov rcx, r10
    rcx = v3803;

    // 0x140b5441d: mov r11, r10
    r11 = v3803;

    // 0x140b54450: mov r9, r12
    r9 = v3783;

    // 0x140b54453: xor r9, r8
    r9 = v3875;

    // 0x140b5445a: mov rcx, r9
    rcx = v3886;

    // 0x140b54461: mov r10, r9
    r10 = v3886;

    // 0x140b54489: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x140b5449a: mov r9, r10
    r9 = v3952;

    // 0x140b5449d: xor r9, r8
    r9 = t21;

    // 0x140b544a0: imul r9, r8
    r9 = t22;

    // 0x140b544a4: mov rcx, r9
    rcx = v3965;

    // 0x140b544a7: shr rcx, 0x3c
    rcx = t23;

    // 0x140b544ab: mov rsi, r9
    rsi = v3965;

    // 0x140b544ae: shr rsi, 0x20
    rsi = t24;

    // 0x140b544b2: shr rsi, cl
    rsi = t25;

    // 0x140b544bc: xor rsi, r9
    rsi = t26;

    // 0x140b544bf: imul rsi, r8
    rsi = t27;

    // 0x140b544cd: mov r9, r10
    r9 = v3952;

    // 0x140b544d0: xor r9, r8
    r9 = t28;

    // 0x140b544d3: imul r9, r8
    r9 = t29;

    // 0x140b544d7: mov rcx, r9
    rcx = v4027;

    // 0x140b544da: shr rcx, 0x3c
    rcx = t30;

    // 0x140b544de: mov rdi, r9
    rdi = v4027;

    // 0x140b544e1: shr rdi, 0x20
    rdi = t31;

    // 0x140b544e5: shr rdi, cl
    rdi = t32;

    // 0x140b544e8: xor rdi, r9
    rdi = t33;

    // 0x140b544eb: imul rdi, r8
    rdi = t34;

    // 0x140b544ef: xor rdi, rsi
    rdi = t35;

    // 0x140b544fc: mov r9, r10
    r9 = v3952;

    // 0x140b544ff: mov r12, r10
    r12 = v3952;

    // 0x140b54502: xor r9, r8
    r9 = t36;

    // 0x140b54505: imul r9, r8
    r9 = t37;

    // 0x140b54509: mov rcx, r9
    rcx = v4087;

    // 0x140b5450c: shr rcx, 0x3c
    rcx = t38;

    // 0x140b54510: mov r10, r9
    r10 = v4087;

    // 0x140b54513: shr r10, 0x20
    r10 = t39;

    // 0x140b54517: shr r10, cl
    r10 = t40;

    // 0x140b54524: xor rcx, rdi
    rcx = t41;

    // 0x140b54527: xor r10, r9
    r10 = t42;

    // 0x140b5452a: imul r10, r8
    r10 = t43;

    // 0x140b5452e: xor r10, rsi
    r10 = t44;

    // 0x140b5453b: xor r9, r10
    r9 = t45;

    // 0x140b54555: sub rdi, r11
    rdi = v4172;

    // 0x140b5456a: or r9, rcx
    r9 = t46;

    // 0x140b54574: sete bl
    rbx = t47;

    // 0x140b54581: mov r9, r12
    r9 = v4078;

    // 0x140b54588: xor r9, r8
    r9 = t48;

    // 0x140b5458b: imul r9, r8
    r9 = t49;

    // 0x140b5458f: mov rcx, r9
    rcx = v4247;

    // 0x140b54592: shr rcx, 0x3c
    rcx = t50;

    // 0x140b54596: mov r10, r9
    r10 = v4247;

    // 0x140b54599: shr r10, 0x20
    r10 = t51;

    // 0x140b5459d: shr r10, cl
    r10 = t52;

    // 0x140b545a0: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140b545ab: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x140b545b6: mov r14, qword ptr [r13 + 0xe8]
    r14 = v2051;

    // 0x140b545bd: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x140b545d2: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x140b545da: xor r10, r9
    r10 = t53;

    // 0x140b545dd: imul r10, r8
    r10 = t54;

    // 0x140b545e3: xor r10, rsi
    r10 = t55;

    // 0x140b545f0: xor rcx, r10
    rcx = t56;

    // 0x140b545ff: sete cl
    rcx = t57;

    // 0x140b54607: mov r9, rcx
    r9 = v4383;

    // 0x140b5461b: mov rdx, r12
    rdx = v4078;

    // 0x140b5461e: xor rdx, rax
    rdx = t58;

    // 0x140b54621: imul rdx, rax
    rdx = t59;

    // 0x140b54625: mov rcx, rdx
    rcx = v4414;

    // 0x140b54628: shr rcx, 0x3c
    rcx = t60;

    // 0x140b5462c: mov r8, rdx
    r8 = v4414;

    // 0x140b5462f: shr r8, 0x20
    r8 = t61;

    // 0x140b54633: shr r8, cl
    r8 = t62;

    // 0x140b54636: xor r8, rdx
    r8 = t63;

    // 0x140b54639: imul r8, rax
    r8 = t64;

    // 0x140b5463d: xor r8, rsi
    r8 = t65;

    // 0x140b54640: add rdi, r11
    rdi = v4001;

    // 0x140b54643: sub r8, rdi
    r8 = v4454;

    // 0x140b54650: add rax, r8
    rax = t66;

    // 0x140b54657: add rax, rdi
    rax = v4461;

    // 0x140b5465a: mov r13, rax
    r13 = v4491;

    // 0x140b54667: mov rdi, r14
    rdi = v4302;

    // 0x140b5466a: xor rdi, rsi
    rdi = t67;

    // 0x140b5466d: imul rdi, rsi
    rdi = t68;

    // 0x140b54671: mov rcx, rdi
    rcx = v4512;

    // 0x140b54674: shr rcx, 0x3c
    rcx = t69;

    // 0x140b54678: mov rdx, rdi
    rdx = v4512;

    // 0x140b5467b: shr rdx, 0x20
    rdx = t70;

    // 0x140b5467f: shr rdx, cl
    rdx = t71;

    // 0x140b5468c: mov r10, r14
    r10 = v4302;

    // 0x140b5468f: xor r10, r8
    r10 = t72;

    // 0x140b54692: imul r10, r8
    r10 = t73;

    // 0x140b54696: mov rcx, r10
    rcx = v4552;

    // 0x140b54699: shr rcx, 0x3c
    rcx = t74;

    // 0x140b5469d: mov rax, r10
    rax = v4552;

    // 0x140b546a0: shr rax, 0x20
    rax = t75;

    // 0x140b546a4: shr rax, cl
    rax = t76;

    // 0x140b546a7: xor rdx, rdi
    rdx = t77;

    // 0x140b546aa: imul rdx, rsi
    rdx = t78;

    // 0x140b546ae: xor rax, r10
    rax = t79;

    // 0x140b546b1: imul rax, r8
    rax = t80;

    // 0x140b546b5: xor rdx, rax
    rdx = t81;

    // 0x140b546c2: xor rsi, rdx
    rsi = t82;

    // 0x140b546cf: mov r10, r14
    r10 = v4302;

    // 0x140b546d2: mov rdi, r14
    rdi = v4302;

    // 0x140b546d5: xor rdi, rdx
    rdi = t83;

    // 0x140b546d8: imul rdi, rdx
    rdi = t84;

    // 0x140b546dc: mov rcx, rdi
    rcx = v4632;

    // 0x140b546df: shr rcx, 0x3c
    rcx = t85;

    // 0x140b546e3: mov r8, rdi
    r8 = v4632;

    // 0x140b546e6: shr r8, 0x20
    r8 = t86;

    // 0x140b546ea: shr r8, cl
    r8 = t87;

    // 0x140b546ed: xor r8, rdi
    r8 = t88;

    // 0x140b546f0: imul r8, rdx
    r8 = t89;

    // 0x140b546f4: xor r8, rax
    r8 = t90;

    // 0x140b54701: xor rcx, r8
    rcx = t91;

    // 0x140b54704: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2848;

    // 0x140b5470e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2985;

    // 0x140b5471f: sub rdi, r13
    rdi = v4701;

    // 0x140b54730: mov r14, rdi
    r14 = v4724;

    // 0x140b54733: or rcx, rsi
    rcx = t92;

    // 0x140b54736: sete dl
    rdx = t93;

    // 0x140b54743: mov rdi, r10
    rdi = v4621;

    // 0x140b54746: mov rbx, r10
    rbx = v4621;

    // 0x140b5474d: xor rdi, rsi
    rdi = t94;

    // 0x140b54750: imul rdi, rsi
    rdi = t95;

    // 0x140b54754: mov rcx, rdi
    rcx = v4763;

    // 0x140b54757: shr rcx, 0x3c
    rcx = t96;

    // 0x140b5475b: mov r8, rdi
    r8 = v4763;

    // 0x140b5475e: shr r8, 0x20
    r8 = t97;

    // 0x140b54762: shr r8, cl
    r8 = t98;

    // 0x140b54765: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3068;

    // 0x140b54769: mov r10, qword ptr [rbp - 0x20]
    r10 = v2957;

    // 0x140b5476d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3149;

    // 0x140b54778: xor r8, rdi
    r8 = t99;

    // 0x140b5477b: imul r8, rsi
    r8 = t100;

    // 0x140b5477f: xor r8, rax
    r8 = t101;

    // 0x140b54794: sete sil
    rsi = t102;

    // 0x140b5479d: mov rdi, rsi
    rdi = v4850;

    // 0x140b547ae: mov rsi, rbx
    rsi = v4743;

    // 0x140b547b1: xor rsi, rdx
    rsi = t103;

    // 0x140b547b4: imul rsi, rdx
    rsi = t104;

    // 0x140b547b8: mov rcx, rsi
    rcx = v4881;

    // 0x140b547bb: shr rcx, 0x3c
    rcx = t105;

    // 0x140b547bf: mov r12, rsi
    r12 = v4881;

    // 0x140b547c2: shr r12, 0x20
    r12 = t106;

    // 0x140b547c6: shr r12, cl
    r12 = t107;

    // 0x140b547c9: xor r12, rsi
    r12 = t108;

    // 0x140b547cc: imul r12, rdx
    r12 = t109;

    // 0x140b547d0: xor r12, rax
    r12 = t110;

    // 0x140b547d3: mov rax, r12
    rax = v4921;

    // 0x140b547da: sub rax, r13
    rax = v4928;

    // 0x140b547dd: sub rax, r14
    rax = v4941;

    // 0x140b547e0: mov r11, r14
    r11 = v4728;

    // 0x140b547f1: add r14, rax
    r14 = t111;

    // 0x140b54805: mov r10, r15
    r10 = v4692;

    // 0x140b54808: seta bl
    rbx = t112;

    // 0x140b54818: mov r9, qword ptr [rbp - 0x50]
    r9 = v4304;

    // 0x140b5481c: mov rsi, r9
    rsi = v5004;

    // 0x140b54826: mov rcx, rsi
    rcx = v5015;

    // 0x140b5482d: mov rdx, rsi
    rdx = v5015;

    // 0x140b54837: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3128;

    // 0x140b5483b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3199;

    // 0x140b5483f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3229;

    // 0x140b5485b: mov rdi, r9
    rdi = v5004;

    // 0x140b54865: mov rcx, rdi
    rcx = v5083;

    // 0x140b5486c: mov rsi, rdi
    rsi = v5083;

    // 0x140b54897: mov rax, r9
    rax = v5004;

    // 0x140b5489a: mov r15, r9
    r15 = v5004;

    // 0x140b548a4: mov rcx, rax
    rcx = v5152;

    // 0x140b548ab: mov rdi, rax
    rdi = v5152;

    // 0x140b548d5: add rdi, r13
    rdi = v4499;

    // 0x140b548e2: sub r9, rdi
    r9 = v5227;

    // 0x140b548f3: mov rax, qword ptr [rbp - 0x10]
    rax = v3295;

    // 0x140b548f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3343;

    // 0x140b5490c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3476;

    // 0x140b5491b: mov r10, qword ptr [rbp - 0x48]
    r10 = v3257;

    // 0x140b5491f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3543;

    // 0x140b5492e: sete bl
    rbx = t112;

    // 0x140b5493b: mov rdx, r15
    rdx = v5143;

    // 0x140b5493e: mov r8, r15
    r8 = v5143;

    // 0x140b54948: mov rcx, rdx
    rcx = v5327;

    // 0x140b5494f: mov rax, rdx
    rax = v5327;

    // 0x140b54963: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3570;

    // 0x140b5496a: mov r13, qword ptr [rbp - 0x58]
    r13 = v4078;

    // 0x140b54979: and bl, byte ptr [rbp - 0x18]
    rbx = t112;

    // 0x140b549a3: mov rdx, r8
    rdx = v5318;

    // 0x140b549ad: mov rcx, rdx
    rcx = v5437;

    // 0x140b549b4: mov r8, rdx
    r8 = v5437;

    // 0x140b549c8: sub r8, qword ptr [rbp - 0x70]
    r8 = v5477;

    // 0x140b549cc: sub r8, qword ptr [rbp - 0x78]
    r8 = v5484;

    // 0x140b549d0: sub r8, r14
    r8 = v5492;

    // 0x140b549d3: sub r8, r9
    r8 = v5500;

    // 0x140b549e3: mov r8, qword ptr [rbp - 0x88]
    r8 = v4276;

    // 0x140b549ea: add rdi, r8
    rdi = v5526;

    // 0x140b549ed: add rdi, r9
    rdi = v5528;

    // 0x140b54a01: add rbx, rax
    rbx = v5546;

    // 0x140b54a04: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2985;

    // 0x140b54a0c: sub r10, qword ptr [rbp - 0x10]
    r10 = t113;

    // 0x140b54a17: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4359;

    // 0x140b54a1e: or rdx, qword ptr [rbp - 0xb0]
    rdx = t114;

    // 0x140b54a25: setne sil
    rsi = t115;

    // 0x140b54a36: mov r13, qword ptr [rbp - 0x108]
    r13 = v2987;

    // 0x140b54a3d: mov r10, r8
    r10 = v5526;

    // 0x140b54a60: add r10, r12
    r10 = t116;

    // 0x140b54a63: mov r11, qword ptr [rbp - 0x98]
    r11 = v4711;

    // 0x140b54a6e: sub r10, r9
    r10 = v5658;

    // 0x140b54a7b: add r8, r10
    r8 = t117;

    // 0x140b54a7e: mov r14, qword ptr [rbp - 0x20]
    r14 = v4850;

    // 0x140b54a86: or r14, r11
    r14 = v5666;

    // 0x140b54a89: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5237;

    // 0x140b54a8d: or rcx, r15
    rcx = v5419;

    // 0x140b54a90: or sil, byte ptr [rbp - 1]
    rsi = t118;

    // 0x140b54a94: and sil, al
    rsi = t119;

    // 0x140b54a97: mov rax, r14
    rax = v5696;

    // 0x140b54a9a: or rax, rcx
    rax = v5705;

    // 0x140b54a9d: movzx esi, sil
    rsi = t120;

    // 0x140b54aa1: or rax, rsi
    rax = v5737;

    // 0x140b54aa4: mov r10, qword ptr [rbp - 0x48]
    r10 = v5572;

    // 0x140b54aa8: imul r10, rax
    r10 = t121;

    // 0x140b54aac: add r10, qword ptr [rbp - 0x10]
    r10 = t122;

    // 0x140b54ab0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x140b54ac0: mov r10, qword ptr [rbp - 0x80]
    r10 = v4621;

    // 0x140b54ac4: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4289;

    // 0x140b54acb: sub r10, r11
    r10 = t123;

    // 0x140b54ace: imul r10, rax
    r10 = t124;

    // 0x140b54ad2: add r10, r11
    r10 = t125;

    // 0x140b54ad5: mov r15, r10
    r15 = v5800;

    // 0x140b54ad8: mov r10, r11
    r10 = v5786;

    // 0x140b54adb: mov r11, qword ptr [rbp - 0x30]
    r11 = v5265;

    // 0x140b54adf: sub r10, r11
    r10 = t126;

    // 0x140b54ae2: imul r10, rax
    r10 = t127;

    // 0x140b54ae6: add r10, r11
    r10 = t128;

    // 0x140b54aee: mov r10, qword ptr [rbp - 0x110]
    r10 = v3037;

    // 0x140b54afc: mov r11, qword ptr [rbp - 0x60]
    r11 = v2818;

    // 0x140b54b00: add r11, r10
    r11 = t129;

    // 0x140b54b03: or rsi, r14
    rsi = v5737;

    // 0x140b54b06: imul rsi, r11
    rsi = t130;

    // 0x140b54b0e: sub r10, rsi
    r10 = t131;

    // 0x140b54b11: add rsi, qword ptr [rbp - 0x68]
    rsi = t132;

    // 0x140b54b19: add rsi, r10
    rsi = v5892;

    // 0x140b54b2c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3595;

    // 0x140b54b33: mov r10, qword ptr [rbp - 0x58]
    r10 = v4078;

    // 0x140b54b37: sub rsi, r10
    rsi = t133;

    // 0x140b54b3a: imul rsi, rax
    rsi = t134;

    // 0x140b54b3e: add rsi, r10
    rsi = t135;

    // 0x140b54b49: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5282;

    // 0x140b54b4d: sub r10, rsi
    r10 = v5936;

    // 0x140b54b50: imul r10, rax
    r10 = t136;

    // 0x140b54b54: add r10, rsi
    r10 = v5979;

    // 0x140b54b6d: sub rax, rsi
    rax = v6004;

    // 0x140b54b70: mov r10, rsi
    r10 = v5969;

    // 0x140b54b84: add rsi, r10
    rsi = v6019;

    // 0x140b54b8f: add r9, rdx
    r9 = v5611;

    // 0x140b54b9f: add rax, r8
    rax = v6064;

    // 0x140b54baa: add rdi, qword ptr [rbp - 0xc0]
    rdi = v5632;

    // 0x140b54bb9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4383;

    // 0x140b54bc0: or rsi, qword ptr [rbp - 0xf0]
    rsi = v4154;

    // 0x140b54bed: add rdx, rsi
    rdx = v6131;

    // 0x140b54bf4: sub rsi, rdx
    rsi = v6127;

    // 0x140b54bf7: mov rdi, rsi
    rdi = v6145;

    // 0x140b54c04: add rsi, rdi
    rsi = v6155;

    // 0x140b54c0b: add rax, r13
    rax = v5618;

    // 0x140b54c0e: add rax, rdx
    rax = v6169;

    // 0x140b54c11: add rax, rsi
    rax = v6177;

    // 0x140b54c2b: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6072;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6091;

    // 0x14038d65a: mov rsp, r12
    rsp = v5760;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t137;
    zmm0 = t138;
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;

    // 0x14038d691: mov r12, rsp
    r12 = v7031;

    // 0x140b540cf: mov rbp, rsp
    rbp = v7123;

    // 0x140b540d9: mov r13, r12
    r13 = v7040;

    // 0x140b540e3: mov r10, qword ptr [r12 + 0x88]
    r10 = v5904;

    // 0x140b540eb: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v7084;

    // 0x140b54150: mov rdi, rsi
    rdi = v7238;

    // 0x140b54163: imul r8, rcx
    r8 = v7258;

    // 0x140b54198: mov rbx, r9
    rbx = v7160;

    // 0x140b541a9: sub r8, r10
    r8 = t147;

    // 0x140b541ac: add r8, rdi
    r8 = t148;

    // 0x140b541b9: add r15, r8
    r15 = t149;

    // 0x140b541d6: mov r14, r8
    r14 = v7377;

    // 0x140b5421e: imul r9, rax
    r9 = v7446;

    // 0x140b5422d: imul rdi, rcx
    rdi = v7487;

    // 0x140b54235: imul r15, rax
    r15 = v7358;

    // 0x140b54240: mov rdi, r14
    rdi = v7508;

    // 0x140b54247: sub rdi, r10
    rdi = t150;

    // 0x140b5424a: sub rdi, r15
    rdi = t151;

    // 0x140b5424d: add r15, r10
    r15 = t152;

    // 0x140b5425b: imul rdi, r12
    rdi = v7531;

    // 0x140b54266: mov r9, qword ptr [r13 + 8]
    r9 = v5752;

    // 0x140b5426a: mov rdi, r9
    rdi = v7584;

    // 0x140b5426d: shr rdi, 0x22
    rdi = t153;

    // 0x140b54271: lea r8, [r9 + 0x30]
    r8 = t154;

    // 0x140b54275: mov r10, r9
    r10 = v7584;

    // 0x140b54282: and r8, r9
    r8 = t155;

    // 0x140b54289: mov r15d, edi
    r15 = t156;

    // 0x140b5428c: adc r15d, 0
    r15 = t157;

    // 0x140b54290: shl r15, 0x22
    r15 = t158;

    // 0x140b54294: or r15, r8
    r15 = t159;

    // 0x140b5429b: lea r8, [r10 + 8]
    r8 = t160;

    // 0x140b542a3: and r8, r9
    r8 = t161;

    // 0x140b542a6: mov r9, r14
    r9 = v7508;

    // 0x140b542a9: sub r9, r15
    r9 = t162;

    // 0x140b542ac: imul r9, rcx
    r9 = v7675;

    // 0x140b542c5: adc edi, 0
    rdi = t163;

    // 0x140b542c8: shl rdi, 0x22
    rdi = t164;

    // 0x140b542d9: add r8, r9
    r8 = t165;

    // 0x140b542dc: sub r8, r11
    r8 = t166;

    // 0x140b542df: add r8, rdi
    r8 = t167;

    // 0x140b542e2: imul r8, rax
    r8 = v7757;

    // 0x140b542e9: sub r9, r8
    r9 = t168;

    // 0x140b542f6: add r15, r8
    r15 = t169;

    // 0x140b542f9: imul r9, r12
    r9 = v7777;

    // 0x140b542fd: add r15, r9
    r15 = t170;

    // 0x140b54314: mov r15, rbx
    r15 = v7325;

    // 0x140b5432b: sub r14, r10
    r14 = t171;

    // 0x140b5432e: imul r14, rcx
    r14 = v7875;

    // 0x140b54339: imul rdi, rcx
    rdi = v7867;

    // 0x140b5434a: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v5950;

    // 0x140b5435b: mov r8, rcx
    r8 = v7929;

    // 0x140b5435e: mov rbx, rcx
    rbx = v7929;

    // 0x140b54361: xor r8, rdi
    r8 = t172;

    // 0x140b54364: imul r8, rdi
    r8 = t173;

    // 0x140b54368: mov rcx, r8
    rcx = v7944;

    // 0x140b5436b: shr rcx, 0x3c
    rcx = t174;

    // 0x140b5436f: mov rsi, r8
    rsi = v7944;

    // 0x140b54372: shr rsi, 0x20
    rsi = t175;

    // 0x140b54376: shr rsi, cl
    rsi = t176;

    // 0x140b54383: mov r10, rbx
    r10 = v7935;

    // 0x140b54386: xor r10, r9
    r10 = t177;

    // 0x140b54389: imul r10, r9
    r10 = t178;

    // 0x140b5438d: mov rcx, r10
    rcx = v7984;

    // 0x140b54390: shr rcx, 0x3c
    rcx = t179;

    // 0x140b54394: mov r11, r10
    r11 = v7984;

    // 0x140b54397: shr r11, 0x20
    r11 = t180;

    // 0x140b5439b: shr r11, cl
    r11 = t181;

    // 0x140b5439e: xor rsi, r8
    rsi = t182;

    // 0x140b543a1: imul rsi, rdi
    rsi = t183;

    // 0x140b543a5: xor r11, r10
    r11 = t184;

    // 0x140b543a8: imul r11, r9
    r11 = t185;

    // 0x140b543ac: xor r11, rsi
    r11 = t186;

    // 0x140b543b9: add rdi, r11
    rdi = t187;

    // 0x140b543c6: mov r9, rbx
    r9 = v7935;

    // 0x140b543c9: xor r9, r8
    r9 = t188;

    // 0x140b543cc: imul r9, r8
    r9 = t189;

    // 0x140b543d0: mov rcx, r9
    rcx = v8063;

    // 0x140b543d3: shr rcx, 0x3c
    rcx = t190;

    // 0x140b543d7: mov r10, r9
    r10 = v8063;

    // 0x140b543da: shr r10, 0x20
    r10 = t191;

    // 0x140b543de: shr r10, cl
    r10 = t192;

    // 0x140b543e1: xor r10, r9
    r10 = t193;

    // 0x140b543e4: imul r10, r8
    r10 = t194;

    // 0x140b543e8: xor r10, rsi
    r10 = t195;

    // 0x140b543f5: xor r8, r10
    r8 = t196;

    // 0x140b54402: mov r10, rbx
    r10 = v7935;

    // 0x140b54405: mov r12, rbx
    r12 = v7935;

    // 0x140b5440f: xor r10, r9
    r10 = t197;

    // 0x140b54412: imul r10, r9
    r10 = t198;

    // 0x140b54416: mov rcx, r10
    rcx = v8143;

    // 0x140b54419: shr rcx, 0x3c
    rcx = t199;

    // 0x140b5441d: mov r11, r10
    r11 = v8143;

    // 0x140b54420: shr r11, 0x20
    r11 = t200;

    // 0x140b54424: shr r11, cl
    r11 = t201;

    // 0x140b54427: xor r11, r10
    r11 = t202;

    // 0x140b5442a: imul r11, r9
    r11 = t203;

    // 0x140b5442e: xor r11, rsi
    r11 = t204;

    // 0x140b5443b: xor rcx, r11
    rcx = t205;

    // 0x140b54440: or rcx, r8
    rcx = t206;

    // 0x140b54443: sete bl
    rbx = t207;

    // 0x140b54450: mov r9, r12
    r9 = v8123;

    // 0x140b54453: xor r9, r8
    r9 = t208;

    // 0x140b54456: imul r9, r8
    r9 = t209;

    // 0x140b5445a: mov rcx, r9
    rcx = v8226;

    // 0x140b5445d: shr rcx, 0x3c
    rcx = t210;

    // 0x140b54461: mov r10, r9
    r10 = v8226;

    // 0x140b54464: shr r10, 0x20
    r10 = t211;

    // 0x140b54468: shr r10, cl
    r10 = t212;

    // 0x140b5446b: xor r10, r9
    r10 = t213;

    // 0x140b5446e: imul r10, r8
    r10 = t214;

    // 0x140b54472: xor r10, rsi
    r10 = t215;

    // 0x140b54485: sete r11b
    r11 = t216;

    // 0x140b54489: mov r10, qword ptr [r13 + 0x170]
    r10 = v5983;

    // 0x140b5449a: mov r9, r10
    r9 = v8292;

    // 0x140b5449d: xor r9, r8
    r9 = t217;

    // 0x140b544a0: imul r9, r8
    r9 = t218;

    // 0x140b544a4: mov rcx, r9
    rcx = v8305;

    // 0x140b544a7: shr rcx, 0x3c
    rcx = t219;

    // 0x140b544ab: mov rsi, r9
    rsi = v8305;

    // 0x140b544ae: shr rsi, 0x20
    rsi = t220;

    // 0x140b544b2: shr rsi, cl
    rsi = t221;

    // 0x140b544b5: and r11d, ebx
    r11 = t222;

    // 0x140b544b8: imul r11, rdi
    r11 = t223;

    // 0x140b544bc: xor rsi, r9
    rsi = t224;

    // 0x140b544bf: imul rsi, r8
    rsi = t225;

    // 0x140b544cd: mov r9, r10
    r9 = v8292;

    // 0x140b544d0: xor r9, r8
    r9 = t226;

    // 0x140b544d3: imul r9, r8
    r9 = t227;

    // 0x140b544d7: mov rcx, r9
    rcx = v8368;

    // 0x140b544da: shr rcx, 0x3c
    rcx = t228;

    // 0x140b544de: mov rdi, r9
    rdi = v8368;

    // 0x140b544e1: shr rdi, 0x20
    rdi = t229;

    // 0x140b544e5: shr rdi, cl
    rdi = t230;

    // 0x140b544e8: xor rdi, r9
    rdi = t231;

    // 0x140b544eb: imul rdi, r8
    rdi = t232;

    // 0x140b544ef: xor rdi, rsi
    rdi = t233;

    // 0x140b544fc: mov r9, r10
    r9 = v8292;

    // 0x140b544ff: mov r12, r10
    r12 = v8292;

    // 0x140b54502: xor r9, r8
    r9 = t234;

    // 0x140b54505: imul r9, r8
    r9 = t235;

    // 0x140b54509: mov rcx, r9
    rcx = v8428;

    // 0x140b5450c: shr rcx, 0x3c
    rcx = t236;

    // 0x140b54510: mov r10, r9
    r10 = v8428;

    // 0x140b54513: shr r10, 0x20
    r10 = t237;

    // 0x140b54517: shr r10, cl
    r10 = t238;

    // 0x140b54524: xor rcx, rdi
    rcx = t239;

    // 0x140b54527: xor r10, r9
    r10 = t240;

    // 0x140b5452a: imul r10, r8
    r10 = t241;

    // 0x140b5452e: xor r10, rsi
    r10 = t242;

    // 0x140b5453b: xor r9, r10
    r9 = t243;

    // 0x140b54555: sub rdi, r11
    rdi = t244;

    // 0x140b5455f: add rdi, 0xe63e6
    rdi = t245;

    // 0x140b54566: imul rdi, r8
    rdi = v8534;

    // 0x140b5456a: or r9, rcx
    r9 = t246;

    // 0x140b54574: sete bl
    rbx = t247;

    // 0x140b54581: mov r9, r12
    r9 = v8419;

    // 0x140b54588: xor r9, r8
    r9 = t248;

    // 0x140b5458b: imul r9, r8
    r9 = t249;

    // 0x140b5458f: mov rcx, r9
    rcx = v8588;

    // 0x140b54592: shr rcx, 0x3c
    rcx = t250;

    // 0x140b54596: mov r10, r9
    r10 = v8588;

    // 0x140b54599: shr r10, 0x20
    r10 = t251;

    // 0x140b5459d: shr r10, cl
    r10 = t252;

    // 0x140b545a0: mov rcx, qword ptr [r13]
    rcx = v7063;

    // 0x140b545ab: mov rcx, qword ptr [r13 + 0x30]
    rcx = v5826;

    // 0x140b545b6: mov r14, qword ptr [r13 + 0xe8]
    r14 = v5808;

    // 0x140b545d2: mov r15, qword ptr [rbp - 0x60]
    r15 = v7158;

    // 0x140b545da: xor r10, r9
    r10 = t253;

    // 0x140b545dd: imul r10, r8
    r10 = t254;

    // 0x140b545e1: and al, bl
    rax = t255;

    // 0x140b545e3: xor r10, rsi
    r10 = t256;

    // 0x140b545f0: xor rcx, r10
    rcx = t257;

    // 0x140b545ff: sete cl
    rcx = t258;

    // 0x140b54602: movzx eax, al
    rax = t259;

    // 0x140b54605: and ecx, eax
    rcx = t260;

    // 0x140b54607: mov r9, rcx
    r9 = v8727;

    // 0x140b5461b: mov rdx, r12
    rdx = v8419;

    // 0x140b5461e: xor rdx, rax
    rdx = t261;

    // 0x140b54621: imul rdx, rax
    rdx = t262;

    // 0x140b54625: mov rcx, rdx
    rcx = v8758;

    // 0x140b54628: shr rcx, 0x3c
    rcx = t263;

    // 0x140b5462c: mov r8, rdx
    r8 = v8758;

    // 0x140b5462f: shr r8, 0x20
    r8 = t264;

    // 0x140b54633: shr r8, cl
    r8 = t265;

    // 0x140b54636: xor r8, rdx
    r8 = t266;

    // 0x140b54639: imul r8, rax
    r8 = t267;

    // 0x140b5463d: xor r8, rsi
    r8 = t268;

    // 0x140b54640: add rdi, r11
    rdi = t269;

    // 0x140b54643: sub r8, rdi
    r8 = t270;

    // 0x140b54650: add rax, r8
    rax = t271;

    // 0x140b54653: imul rax, r9
    rax = t272;

    // 0x140b54657: add rax, rdi
    rax = t273;

    // 0x140b5465a: mov r13, rax
    r13 = v8835;

    // 0x140b54667: mov rdi, r14
    rdi = v8643;

    // 0x140b5466a: xor rdi, rsi
    rdi = t274;

    // 0x140b5466d: imul rdi, rsi
    rdi = t275;

    // 0x140b54671: mov rcx, rdi
    rcx = v8856;

    // 0x140b54674: shr rcx, 0x3c
    rcx = t276;

    // 0x140b54678: mov rdx, rdi
    rdx = v8856;

    // 0x140b5467b: shr rdx, 0x20
    rdx = t277;

    // 0x140b5467f: shr rdx, cl
    rdx = t278;

    // 0x140b5468c: mov r10, r14
    r10 = v8643;

    // 0x140b5468f: xor r10, r8
    r10 = t279;

    // 0x140b54692: imul r10, r8
    r10 = t280;

    // 0x140b54696: mov rcx, r10
    rcx = v8896;

    // 0x140b54699: shr rcx, 0x3c
    rcx = t281;

    // 0x140b5469d: mov rax, r10
    rax = v8896;

    // 0x140b546a0: shr rax, 0x20
    rax = t282;

    // 0x140b546a4: shr rax, cl
    rax = t283;

    // 0x140b546a7: xor rdx, rdi
    rdx = t284;

    // 0x140b546aa: imul rdx, rsi
    rdx = t285;

    // 0x140b546ae: xor rax, r10
    rax = t286;

    // 0x140b546b1: imul rax, r8
    rax = t287;

    // 0x140b546b5: xor rdx, rax
    rdx = t288;

    // 0x140b546c2: xor rsi, rdx
    rsi = t289;

    // 0x140b546cf: mov r10, r14
    r10 = v8643;

    // 0x140b546d2: mov rdi, r14
    rdi = v8643;

    // 0x140b546d5: xor rdi, rdx
    rdi = t290;

    // 0x140b546d8: imul rdi, rdx
    rdi = t291;

    // 0x140b546dc: mov rcx, rdi
    rcx = v8976;

    // 0x140b546df: shr rcx, 0x3c
    rcx = t292;

    // 0x140b546e3: mov r8, rdi
    r8 = v8976;

    // 0x140b546e6: shr r8, 0x20
    r8 = t293;

    // 0x140b546ea: shr r8, cl
    r8 = t294;

    // 0x140b546ed: xor r8, rdi
    r8 = t295;

    // 0x140b546f0: imul r8, rdx
    r8 = t296;

    // 0x140b546f4: xor r8, rax
    r8 = t297;

    // 0x140b54701: xor rcx, r8
    rcx = t298;

    // 0x140b54704: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7188;

    // 0x140b5470e: mov r15, qword ptr [rbp - 0x40]
    r15 = v7325;

    // 0x140b5471f: sub rdi, r13
    rdi = t299;

    // 0x140b5472c: imul rdi, rdx
    rdi = v9047;

    // 0x140b54730: mov r14, rdi
    r14 = v9068;

    // 0x140b54733: or rcx, rsi
    rcx = t300;

    // 0x140b54736: sete dl
    rdx = t301;

    // 0x140b54743: mov rdi, r10
    rdi = v8965;

    // 0x140b54746: mov rbx, r10
    rbx = v8965;

    // 0x140b5474d: xor rdi, rsi
    rdi = t302;

    // 0x140b54750: imul rdi, rsi
    rdi = t303;

    // 0x140b54754: mov rcx, rdi
    rcx = v9107;

    // 0x140b54757: shr rcx, 0x3c
    rcx = t304;

    // 0x140b5475b: mov r8, rdi
    r8 = v9107;

    // 0x140b5475e: shr r8, 0x20
    r8 = t305;

    // 0x140b54762: shr r8, cl
    r8 = t306;

    // 0x140b54765: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7408;

    // 0x140b54769: mov r10, qword ptr [rbp - 0x20]
    r10 = v7297;

    // 0x140b5476d: mov r11, qword ptr [rbp - 0x18]
    r11 = v7489;

    // 0x140b54775: and dl, r9b
    rdx = t307;

    // 0x140b54778: xor r8, rdi
    r8 = t308;

    // 0x140b5477b: imul r8, rsi
    r8 = t309;

    // 0x140b5477f: xor r8, rax
    r8 = t310;

    // 0x140b54794: sete sil
    rsi = t311;

    // 0x140b54798: movzx ecx, dl
    rcx = t312;

    // 0x140b5479b: and esi, ecx
    rsi = t313;

    // 0x140b5479d: mov rdi, rsi
    rdi = v9197;

    // 0x140b547ae: mov rsi, rbx
    rsi = v9087;

    // 0x140b547b1: xor rsi, rdx
    rsi = t314;

    // 0x140b547b4: imul rsi, rdx
    rsi = t315;

    // 0x140b547b8: mov rcx, rsi
    rcx = v9228;

    // 0x140b547bb: shr rcx, 0x3c
    rcx = t316;

    // 0x140b547bf: mov r12, rsi
    r12 = v9228;

    // 0x140b547c2: shr r12, 0x20
    r12 = t317;

    // 0x140b547c6: shr r12, cl
    r12 = t318;

    // 0x140b547c9: xor r12, rsi
    r12 = t319;

    // 0x140b547cc: imul r12, rdx
    r12 = t320;

    // 0x140b547d0: xor r12, rax
    r12 = t321;

    // 0x140b547d3: mov rax, r12
    rax = v9268;

    // 0x140b547da: sub rax, r13
    rax = t322;

    // 0x140b547dd: sub rax, r14
    rax = t323;

    // 0x140b547e0: mov r11, r14
    r11 = v9072;

    // 0x140b547f1: add r14, rax
    r14 = t324;

    // 0x140b547f4: imul r14, rdi
    r14 = t325;

    // 0x140b54805: mov r10, r15
    r10 = v9036;

    // 0x140b54808: seta bl
    rbx = t326;

    // 0x140b54818: mov r9, qword ptr [rbp - 0x50]
    r9 = v8645;

    // 0x140b5481c: mov rsi, r9
    rsi = v9351;

    // 0x140b5481f: xor rsi, rax
    rsi = v9349;

    // 0x140b54826: mov rcx, rsi
    rcx = v9362;

    // 0x140b5482d: mov rdx, rsi
    rdx = v9362;

    // 0x140b54837: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7468;

    // 0x140b5483b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7539;

    // 0x140b5483f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7569;

    // 0x140b5485b: mov rdi, r9
    rdi = v9351;

    // 0x140b5485e: xor rdi, rax
    rdi = v9419;

    // 0x140b54865: mov rcx, rdi
    rcx = v9430;

    // 0x140b5486c: mov rsi, rdi
    rsi = v9430;

    // 0x140b54897: mov rax, r9
    rax = v9351;

    // 0x140b5489a: mov r15, r9
    r15 = v9351;

    // 0x140b5489d: xor rax, rdx
    rax = v9486;

    // 0x140b548a4: mov rcx, rax
    rcx = v9499;

    // 0x140b548ab: mov rdi, rax
    rdi = v9499;

    // 0x140b548d1: lea rdi, [r11 + r14]
    rdi = t327;

    // 0x140b548d5: add rdi, r13
    rdi = t328;

    // 0x140b548e2: sub r9, rdi
    r9 = t329;

    // 0x140b548ec: imul r9, rcx
    r9 = v9576;

    // 0x140b548f3: mov rax, qword ptr [rbp - 0x10]
    rax = v7635;

    // 0x140b548f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7683;

    // 0x140b5490c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7816;

    // 0x140b54913: mov rax, qword ptr [rax + rcx]
    rax = v9391;

    // 0x140b5491b: mov r10, qword ptr [rbp - 0x48]
    r10 = v7597;

    // 0x140b5491f: mov rax, qword ptr [rbp - 0xd0]
    rax = v7883;

    // 0x140b5492e: sete bl
    rbx = t330;

    // 0x140b5493b: mov rdx, r15
    rdx = v9490;

    // 0x140b5493e: mov r8, r15
    r8 = v9490;

    // 0x140b54941: xor rdx, r11
    rdx = v9661;

    // 0x140b54948: mov rcx, rdx
    rcx = v9674;

    // 0x140b5494f: mov rax, rdx
    rax = v9674;

    // 0x140b54963: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7910;

    // 0x140b5496a: mov r13, qword ptr [rbp - 0x58]
    r13 = v8419;

    // 0x140b54979: and bl, byte ptr [rbp - 0x18]
    rbx = t330;

    // 0x140b549a3: mov rdx, r8
    rdx = v9665;

    // 0x140b549a6: xor rdx, rax
    rdx = v9773;

    // 0x140b549ad: mov rcx, rdx
    rcx = v9784;

    // 0x140b549b4: mov r8, rdx
    r8 = v9784;

    // 0x140b549c8: sub r8, qword ptr [rbp - 0x70]
    r8 = t331;

    // 0x140b549cc: sub r8, qword ptr [rbp - 0x78]
    r8 = t332;

    // 0x140b549d0: sub r8, r14
    r8 = t333;

    // 0x140b549d3: sub r8, r9
    r8 = t334;

    // 0x140b549e0: add rax, r8
    rax = t335;

    // 0x140b549e3: mov r8, qword ptr [rbp - 0x88]
    r8 = v8617;

    // 0x140b549ea: add rdi, r8
    rdi = t336;

    // 0x140b549ed: add rdi, r9
    rdi = t337;

    // 0x140b549fa: add rbx, rdi
    rbx = t338;

    // 0x140b54a01: add rbx, rax
    rbx = v9893;

    // 0x140b54a04: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7325;

    // 0x140b54a0c: sub r10, qword ptr [rbp - 0x10]
    r10 = t339;

    // 0x140b54a17: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8700;

    // 0x140b54a1e: or rdx, qword ptr [rbp - 0xb0]
    rdx = t340;

    // 0x140b54a25: setne sil
    rsi = t341;

    // 0x140b54a36: mov r13, qword ptr [rbp - 0x108]
    r13 = v7327;

    // 0x140b54a3d: mov r10, r8
    r10 = v9873;

    // 0x140b54a60: add r10, r12
    r10 = t342;

    // 0x140b54a63: mov r11, qword ptr [rbp - 0x98]
    r11 = v9055;

    // 0x140b54a6a: imul r9, r11
    r9 = v9997;

    // 0x140b54a6e: sub r10, r9
    r10 = t343;

    // 0x140b54a7b: add r8, r10
    r8 = t344;

    // 0x140b54a7e: mov r14, qword ptr [rbp - 0x20]
    r14 = v9197;

    // 0x140b54a82: imul r8, r14
    r8 = t345;

    // 0x140b54a86: or r14, r11
    r14 = t346;

    // 0x140b54a89: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9584;

    // 0x140b54a8d: or rcx, r15
    rcx = v10050;

    // 0x140b54a90: or sil, byte ptr [rbp - 1]
    rsi = t341;

    // 0x140b54a94: and sil, al
    rsi = t347;

    // 0x140b54a97: mov rax, r14
    rax = v10043;

    // 0x140b54a9a: or rax, rcx
    rax = t348;

    // 0x140b54a9d: movzx esi, sil
    rsi = t349;

    // 0x140b54aa1: or rax, rsi
    rax = t350;

    // 0x140b54aa4: mov r10, qword ptr [rbp - 0x48]
    r10 = v9919;

    // 0x140b54aa8: imul r10, rax
    r10 = t351;

    // 0x140b54aac: add r10, qword ptr [rbp - 0x10]
    r10 = t352;

    // 0x140b54ab0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7040;

    // 0x140b54ac0: mov r10, qword ptr [rbp - 0x80]
    r10 = v8965;

    // 0x140b54ac4: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8630;

    // 0x140b54acb: sub r10, r11
    r10 = t353;

    // 0x140b54ace: imul r10, rax
    r10 = t354;

    // 0x140b54ad2: add r10, r11
    r10 = t355;

    // 0x140b54ad5: mov r15, r10
    r15 = v10147;

    // 0x140b54ad8: mov r10, r11
    r10 = v10133;

    // 0x140b54adb: mov r11, qword ptr [rbp - 0x30]
    r11 = v9612;

    // 0x140b54adf: sub r10, r11
    r10 = t356;

    // 0x140b54ae2: imul r10, rax
    r10 = t357;

    // 0x140b54ae6: add r10, r11
    r10 = t358;

    // 0x140b54aee: mov r10, qword ptr [rbp - 0x110]
    r10 = v7377;

    // 0x140b54afc: mov r11, qword ptr [rbp - 0x60]
    r11 = v7158;

    // 0x140b54b00: add r11, r10
    r11 = t359;

    // 0x140b54b03: or rsi, r14
    rsi = t360;

    // 0x140b54b06: imul rsi, r11
    rsi = t361;

    // 0x140b54b0a: add r10, qword ptr [rbp - 0x50]
    r10 = v10194;

    // 0x140b54b0e: sub r10, rsi
    r10 = t362;

    // 0x140b54b11: add rsi, qword ptr [rbp - 0x68]
    rsi = t363;

    // 0x140b54b15: imul r10, rcx
    r10 = v10231;

    // 0x140b54b19: add rsi, r10
    rsi = t364;

    // 0x140b54b2c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7935;

    // 0x140b54b33: mov r10, qword ptr [rbp - 0x58]
    r10 = v8419;

    // 0x140b54b37: sub rsi, r10
    rsi = t365;

    // 0x140b54b3a: imul rsi, rax
    rsi = t366;

    // 0x140b54b3e: add rsi, r10
    rsi = t367;

    // 0x140b54b49: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9629;

    // 0x140b54b4d: sub r10, rsi
    r10 = t368;

    // 0x140b54b50: imul r10, rax
    r10 = t369;

    // 0x140b54b54: add r10, rsi
    r10 = t370;

    // 0x140b54b70: mov r10, rsi
    r10 = v10316;

    // 0x140b54b80: imul rsi, r14
    rsi = t371;

    // 0x140b54b84: add rsi, r10
    rsi = t372;

    // 0x140b54b9f: add rax, r8
    rax = t373;

    // 0x140b54baa: add rdi, qword ptr [rbp - 0xc0]
    rdi = t374;

    // 0x140b54bb9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8727;

    // 0x140b54bc0: or rsi, qword ptr [rbp - 0xf0]
    rsi = t375;

    // 0x140b54bd1: imul rax, rsi
    rax = t376;

    // 0x140b54bdf: imul rsi, rdx
    rsi = t377;

    // 0x140b54bed: add rdx, rsi
    rdx = t378;

    // 0x140b54bf0: imul rdx, r14
    rdx = t379;

    // 0x140b54bf4: sub rsi, rdx
    rsi = t380;

    // 0x140b54bf7: mov rdi, rsi
    rdi = v10492;

    // 0x140b54c04: add rsi, rdi
    rsi = t381;

    // 0x140b54c07: imul rsi, rcx
    rsi = v10504;

    // 0x140b54c0b: add rax, r13
    rax = t382;

    // 0x140b54c0e: add rax, rdx
    rax = t383;

    // 0x140b54c11: add rax, rsi
    rax = t384;

    // 0x140b54c1e: add rdx, rax
    rdx = t385;

    // 0x140b54c21: add rdx, rbx
    rdx = t386;

    // 0x140b54c2b: pop rbp
    rbp = v6219;

    // 0x1403e9282: mov rsp, r12
    rsp = v10107;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10099;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10173;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10251;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10155;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10297;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e9292: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t401;
    *(uint8_t*)0x7fff001fee96 = t402;
    *(uint8_t*)0x7fff001fee95 = t403;
    *(uint8_t*)0x7fff001fee94 = t404;
    *(uint8_t*)0x7fff001fee93 = t405;
    *(uint8_t*)0x7fff001fee92 = t406;
    *(uint8_t*)0x7fff001fee91 = t407;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t408;
    *(uint8_t*)0x7fff001feece = t409;
    *(uint8_t*)0x7fff001feecd = t410;
    *(uint8_t*)0x7fff001feecc = t411;
    *(uint8_t*)0x7fff001feecb = t412;
    *(uint8_t*)0x7fff001feeca = t413;
    *(uint8_t*)0x7fff001feec9 = t414;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t436;
    *(uint8_t*)0x7fff001fef46 = t437;
    *(uint8_t*)0x7fff001fef45 = t438;
    *(uint8_t*)0x7fff001fef44 = t439;
    *(uint8_t*)0x7fff001fef43 = t440;
    *(uint8_t*)0x7fff001fef42 = t441;
    *(uint8_t*)0x7fff001fef41 = t442;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140473a54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14110687c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14110688a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14110689f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b540ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b540dc: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140b5410d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7263637733b57b06;

    // 0x140b54127: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf9a752b12d5198a;

    // 0x140b54137: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf9a752b12d51989;

    // 0x140b54187: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2957;

    // 0x140b541a2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2987;

    // 0x140b541d9: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x7b;
    *(uint8_t*)0x7fff001fed26 = 0x41;
    *(uint8_t*)0x7fff001fed25 = 0xe;
    *(uint8_t*)0x7fff001fed24 = 0xd3;
    *(uint8_t*)0x7fff001fed23 = 0x78;
    *(uint8_t*)0x7fff001fed22 = 0xa7;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x140b541f0: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3068;

    // 0x140b54225: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3128;

    // 0x140b54231: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3149;

    // 0x140b54243: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140b54250: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t478;
    *(uint8_t*)0x7fff001fee0e = t479;
    *(uint8_t*)0x7fff001fee0d = t480;
    *(uint8_t*)0x7fff001fee0c = t481;
    *(uint8_t*)0x7fff001fee0b = t482;
    *(uint8_t*)0x7fff001fee0a = t483;
    *(uint8_t*)0x7fff001fee09 = t484;
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x140b54254: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x140b5425f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3229;

    // 0x140b54285: cmp r8, 0x30
    *(bytes<0>*)<sym> = t485;

    // 0x140b54289: mov r15d, edi
    *(bytes<0>*)<sym> = t486;

    // 0x140b5428c: adc r15d, 0
    *(bytes<0>*)<sym> = t487;

    // 0x140b54297: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v3295;

    // 0x140b5429f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v3257;

    // 0x140b542b0: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
    *(uint64_t*)0x7fff001fedf8 = v3343;

    // 0x140b542c1: cmp r8, 8
    *(bytes<0>*)<sym> = t509;

    // 0x140b542c5: adc edi, 0
    *(bytes<0>*)<sym> = t510;

    // 0x140b542ef: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2850;

    // 0x140b54300: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x7a;
    *(uint8_t*)0x7fff001fed56 = 0xa;
    *(uint8_t*)0x7fff001fed55 = 0x9f;
    *(uint8_t*)0x7fff001fed54 = 0x33;
    *(uint8_t*)0x7fff001fed53 = 0x44;
    *(uint8_t*)0x7fff001fed52 = 0xb7;
    *(uint8_t*)0x7fff001fed51 = 0x8f;
    *(uint64_t*)0x7fff001fed50 = v3476;

    // 0x140b54317: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2985;

    // 0x140b54332: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v3543;

    // 0x140b54343: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x82;
    *(uint8_t*)0x7fff001fed5e = 0xdc;
    *(uint8_t*)0x7fff001fed5d = 0xd3;
    *(uint8_t*)0x7fff001fed5c = 0x72;
    *(uint8_t*)0x7fff001fed5b = 0xf8;
    *(uint8_t*)0x7fff001fed5a = 0x76;
    *(uint8_t*)0x7fff001fed59 = 0xf8;
    *(uint64_t*)0x7fff001fed58 = v3570;

    // 0x140b54408: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3595;

    // 0x140b54482: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9986fd4ea362f3ed;

    // 0x140b54544: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4154;

    // 0x140b54558: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4001;

    // 0x140b5456d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t518;
    *(uint8_t*)0x7fff001fed86 = t519;
    *(uint8_t*)0x7fff001fed85 = t520;
    *(uint8_t*)0x7fff001fed84 = t521;
    *(uint8_t*)0x7fff001fed83 = t522;
    *(uint8_t*)0x7fff001fed82 = t523;
    *(uint8_t*)0x7fff001fed81 = t524;
    *(uint64_t*)0x7fff001fed80 = v4205;

    // 0x140b54584: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t525;
    *(uint8_t*)0x7fff001fedde = t526;
    *(uint8_t*)0x7fff001feddd = t527;
    *(uint8_t*)0x7fff001feddc = t528;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v4078;

    // 0x140b545a4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4276;

    // 0x140b545af: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint64_t*)0x7fff001fed68 = v4289;

    // 0x140b545c4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4304;

    // 0x140b545d6: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fed1f = t539;
    *(uint8_t*)0x7fff001fed1e = t540;
    *(uint8_t*)0x7fff001fed1d = t541;
    *(uint8_t*)0x7fff001fed1c = t542;
    *(uint8_t*)0x7fff001fed1b = t543;
    *(uint8_t*)0x7fff001fed1a = t544;
    *(uint8_t*)0x7fff001fed19 = t545;
    *(uint64_t*)0x7fff001fed18 = v4319;

    // 0x140b545f3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t546;
    *(uint8_t*)0x7fff001feda6 = t547;
    *(uint8_t*)0x7fff001feda5 = t548;
    *(uint8_t*)0x7fff001feda4 = t549;
    *(uint8_t*)0x7fff001feda3 = t550;
    *(uint8_t*)0x7fff001feda2 = t551;
    *(uint8_t*)0x7fff001feda1 = t552;
    *(uint64_t*)0x7fff001feda0 = v4359;

    // 0x140b5460a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4383;

    // 0x140b54725: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4711;

    // 0x140b54749: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t553;
    *(uint8_t*)0x7fff001fedb6 = t554;
    *(uint8_t*)0x7fff001fedb5 = t555;
    *(uint8_t*)0x7fff001fedb4 = t556;
    *(uint8_t*)0x7fff001fedb3 = t557;
    *(uint8_t*)0x7fff001fedb2 = t558;
    *(uint8_t*)0x7fff001fedb1 = t559;
    *(uint64_t*)0x7fff001fedb0 = v4621;

    // 0x140b54771: mov qword ptr [r11 + rcx], r10
    *(uint64_t*)0x7fff001fed18 = v4794;

    // 0x140b5478c: cmp r8, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x140b547a0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4850;

    // 0x140b547d6: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4499;

    // 0x140b547e3: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x140b54802: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5514303b0dce50a8;

    // 0x140b54846: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5044;

    // 0x140b548e8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5237;

    // 0x140b548fe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5265;

    // 0x140b54917: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5282;

    // 0x140b5492a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5299;

    // 0x140b5496e: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001fed1f = t561;
    *(uint8_t*)0x7fff001fed1e = t562;
    *(uint8_t*)0x7fff001fed1d = t563;
    *(uint8_t*)0x7fff001fed1c = t564;
    *(uint8_t*)0x7fff001fed1b = t565;
    *(uint8_t*)0x7fff001fed1a = t566;
    *(uint8_t*)0x7fff001fed19 = t567;
    *(uint64_t*)0x7fff001fed18 = v5360;

    // 0x140b5498c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7b8d75b86b1fe1c6;

    // 0x140b54a10: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v5572;

    // 0x140b54a9d: movzx esi, sil
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x140b54ab7: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v5558;

    // 0x140b54abb: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t577;
    *(uint8_t*)0x7fff001fee4e = t578;
    *(uint8_t*)0x7fff001fee4d = t579;
    *(uint8_t*)0x7fff001fee4c = t580;
    *(uint8_t*)0x7fff001fee4b = t581;
    *(uint8_t*)0x7fff001fee4a = t582;
    *(uint8_t*)0x7fff001fee49 = t583;
    *(uint64_t*)0x7fff001fee48 = v5752;

    // 0x140b54ae9: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t584;
    *(uint8_t*)0x7fff001fee76 = t585;
    *(uint8_t*)0x7fff001fee75 = t586;
    *(uint8_t*)0x7fff001fee74 = t587;
    *(uint8_t*)0x7fff001fee73 = t588;
    *(uint8_t*)0x7fff001fee72 = t589;
    *(uint8_t*)0x7fff001fee71 = t590;
    *(uint64_t*)0x7fff001fee70 = v5826;

    // 0x140b54b1c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t591;
    *(uint8_t*)0x7fff001feece = t592;
    *(uint8_t*)0x7fff001feecd = t593;
    *(uint8_t*)0x7fff001feecc = t594;
    *(uint8_t*)0x7fff001feecb = t595;
    *(uint8_t*)0x7fff001feeca = t596;
    *(uint8_t*)0x7fff001feec9 = t597;
    *(uint64_t*)0x7fff001feec8 = v5904;

    // 0x140b54b24: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t598;
    *(uint8_t*)0x7fff001fef2e = t599;
    *(uint8_t*)0x7fff001fef2d = t600;
    *(uint8_t*)0x7fff001fef2c = t601;
    *(uint8_t*)0x7fff001fef2b = t602;
    *(uint8_t*)0x7fff001fef2a = t603;
    *(uint8_t*)0x7fff001fef29 = t604;
    *(uint64_t*)0x7fff001fef28 = v5808;

    // 0x140b54b41: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t605;
    *(uint8_t*)0x7fff001fef36 = t606;
    *(uint8_t*)0x7fff001fef35 = t607;
    *(uint8_t*)0x7fff001fef34 = t608;
    *(uint8_t*)0x7fff001fef33 = t609;
    *(uint8_t*)0x7fff001fef32 = t610;
    *(uint8_t*)0x7fff001fef31 = t611;
    *(uint64_t*)0x7fff001fef30 = v5950;

    // 0x140b54b57: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
    *(uint64_t*)0x7fff001fefb0 = v5983;

    // 0x140b54b87: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6035;

    // 0x140b54ba2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6072;

    // 0x140b54bb1: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v6091;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6223;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t619;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5992;
    *(uint8_t*)0x7fff001ff00e = v5993;
    *(uint8_t*)0x7fff001ff00d = v5994;
    *(uint8_t*)0x7fff001ff00c = v5995;
    *(uint8_t*)0x7fff001ff00b = v5996;
    *(uint8_t*)0x7fff001ff00a = v5997;
    *(uint8_t*)0x7fff001ff009 = v5998;
    *(uint128_t*)0x7fff001ff008 = v6309;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t620;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6370;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6461;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6522;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5959;
    *(uint8_t*)0x7fff001fef8e = v5960;
    *(uint8_t*)0x7fff001fef8d = v5961;
    *(uint8_t*)0x7fff001fef8c = v5962;
    *(uint8_t*)0x7fff001fef8b = v5963;
    *(uint8_t*)0x7fff001fef8a = v5964;
    *(uint8_t*)0x7fff001fef89 = v5965;
    *(uint128_t*)0x7fff001fef88 = v6553;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v5924;
    *(uint8_t*)0x7fff001fef86 = v5925;
    *(uint8_t*)0x7fff001fef85 = v5926;
    *(uint8_t*)0x7fff001fef84 = v5927;
    *(uint8_t*)0x7fff001fef83 = v5928;
    *(uint8_t*)0x7fff001fef82 = v5929;
    *(uint8_t*)0x7fff001fef81 = v5930;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6584;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t625;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5913;
    *(uint8_t*)0x7fff001fef26 = v5914;
    *(uint8_t*)0x7fff001fef25 = v5915;
    *(uint8_t*)0x7fff001fef24 = v5916;
    *(uint8_t*)0x7fff001fef23 = v5917;
    *(uint8_t*)0x7fff001fef22 = v5918;
    *(uint8_t*)0x7fff001fef21 = v5919;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6765;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t626;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6856;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t627;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v5835;
    *(uint8_t*)0x7fff001feece = v5836;
    *(uint8_t*)0x7fff001feecd = v5837;
    *(uint8_t*)0x7fff001feecc = v5838;
    *(uint8_t*)0x7fff001feecb = v5839;
    *(uint8_t*)0x7fff001feeca = v5840;
    *(uint8_t*)0x7fff001feec9 = v5841;
    *(uint128_t*)0x7fff001feec8 = v6917;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5774;
    *(uint8_t*)0x7fff001feea6 = v5775;
    *(uint8_t*)0x7fff001feea5 = v5776;
    *(uint8_t*)0x7fff001feea4 = v5777;
    *(uint8_t*)0x7fff001feea3 = v5778;
    *(uint8_t*)0x7fff001feea2 = v5779;
    *(uint8_t*)0x7fff001feea1 = v5780;
    *(uint8_t*)0x7fff001fee9f = v5763;
    *(uint8_t*)0x7fff001fee9e = v5764;
    *(uint8_t*)0x7fff001fee9d = v5765;
    *(uint8_t*)0x7fff001fee9c = v5766;
    *(uint8_t*)0x7fff001fee9b = v5767;
    *(uint8_t*)0x7fff001fee9a = v5768;
    *(uint8_t*)0x7fff001fee99 = v5769;
    *(uint128_t*)0x7fff001fee98 = v7008;

    // 0x14017a548: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v7063;

    // 0x14017a559: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v7084;

    // 0x140b540ce: push rbp
    *(uint8_t*)0x7fff001fee87 = t629;
    *(uint8_t*)0x7fff001fee86 = t630;
    *(uint8_t*)0x7fff001fee85 = t631;
    *(uint8_t*)0x7fff001fee84 = t632;
    *(uint8_t*)0x7fff001fee83 = t633;
    *(uint8_t*)0x7fff001fee82 = t634;
    *(uint8_t*)0x7fff001fee81 = t635;
    *(uint64_t*)0x7fff001fee80 = v6219;

    // 0x140b540dc: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v7040;

    // 0x140b5410d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24ab2043803e3018;

    // 0x140b54127: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91e231f75f5dce9c;

    // 0x140b54137: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x91e231f75f5dce9b;

    // 0x140b5413d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee7f = 0x0;

    // 0x140b54187: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee60 = v7297;

    // 0x140b541a2: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v7327;

    // 0x140b541d9: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed77 = 0x2d;
    *(uint8_t*)0x7fff001fed76 = 0x88;
    *(uint8_t*)0x7fff001fed75 = 0xd3;
    *(uint8_t*)0x7fff001fed74 = 0x10;
    *(uint8_t*)0x7fff001fed73 = 0x49;
    *(uint8_t*)0x7fff001fed72 = 0x3d;
    *(uint8_t*)0x7fff001fed71 = 0xbf;
    *(uint64_t*)0x7fff001fed70 = v7377;

    // 0x140b541f0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fee1f = 0xd2;
    *(uint8_t*)0x7fff001fee1e = 0x77;
    *(uint8_t*)0x7fff001fee1d = 0xac;
    *(uint8_t*)0x7fff001fee1c = 0xee;
    *(uint8_t*)0x7fff001fee1b = 0xb6;
    *(uint8_t*)0x7fff001fee1a = 0xe2;
    *(uint8_t*)0x7fff001fee19 = 0x30;
    *(uint64_t*)0x7fff001fee18 = v7408;

    // 0x140b54225: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee50 = v7468;

    // 0x140b54231: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee6f = 0x2d;
    *(uint8_t*)0x7fff001fee6e = 0x88;
    *(uint8_t*)0x7fff001fee6d = 0xd3;
    *(uint8_t*)0x7fff001fee6c = 0x10;
    *(uint8_t*)0x7fff001fee6b = 0x49;
    *(uint8_t*)0x7fff001fee6a = 0x3d;
    *(uint8_t*)0x7fff001fee69 = 0xbc;
    *(uint64_t*)0x7fff001fee68 = v7489;

    // 0x140b54243: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v7158;

    // 0x140b54250: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee5f = t643;
    *(uint8_t*)0x7fff001fee5e = t644;
    *(uint8_t*)0x7fff001fee5d = t645;
    *(uint8_t*)0x7fff001fee5c = t646;
    *(uint8_t*)0x7fff001fee5b = t647;
    *(uint8_t*)0x7fff001fee5a = t648;
    *(uint8_t*)0x7fff001fee59 = t649;
    *(uint64_t*)0x7fff001fee58 = v7539;

    // 0x140b54254: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7188;

    // 0x140b5425f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed9f = t650;
    *(uint8_t*)0x7fff001fed9e = t651;
    *(uint8_t*)0x7fff001fed9d = t652;
    *(uint8_t*)0x7fff001fed9c = t653;
    *(uint8_t*)0x7fff001fed9b = t654;
    *(uint8_t*)0x7fff001fed9a = t655;
    *(uint8_t*)0x7fff001fed99 = t656;
    *(uint64_t*)0x7fff001fed98 = v7569;

    // 0x140b54285: cmp r8, 0x30
    *(bytes<0>*)<sym> = t657;

    // 0x140b54289: mov r15d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x140b5428c: adc r15d, 0
    *(bytes<0>*)<sym> = t659;

    // 0x140b54297: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee77 = t660;
    *(uint8_t*)0x7fff001fee76 = t661;
    *(uint8_t*)0x7fff001fee75 = t662;
    *(uint8_t*)0x7fff001fee74 = t663;
    *(uint8_t*)0x7fff001fee73 = t664;
    *(uint8_t*)0x7fff001fee72 = t665;
    *(uint8_t*)0x7fff001fee71 = t666;
    *(uint64_t*)0x7fff001fee70 = v7635;

    // 0x140b5429f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee3f = t667;
    *(uint8_t*)0x7fff001fee3e = t668;
    *(uint8_t*)0x7fff001fee3d = t669;
    *(uint8_t*)0x7fff001fee3c = t670;
    *(uint8_t*)0x7fff001fee3b = t671;
    *(uint8_t*)0x7fff001fee3a = t672;
    *(uint8_t*)0x7fff001fee39 = t673;
    *(uint64_t*)0x7fff001fee38 = v7597;

    // 0x140b542b0: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee4f = t674;
    *(uint8_t*)0x7fff001fee4e = t675;
    *(uint8_t*)0x7fff001fee4d = t676;
    *(uint8_t*)0x7fff001fee4c = t677;
    *(uint8_t*)0x7fff001fee4b = t678;
    *(uint8_t*)0x7fff001fee4a = t679;
    *(uint8_t*)0x7fff001fee49 = t680;
    *(uint64_t*)0x7fff001fee48 = v7683;

    // 0x140b542c1: cmp r8, 8
    *(bytes<0>*)<sym> = t681;

    // 0x140b542c5: adc edi, 0
    *(bytes<0>*)<sym> = t682;

    // 0x140b542ef: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7190;

    // 0x140b54300: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001feda7 = t683;
    *(uint8_t*)0x7fff001feda6 = t684;
    *(uint8_t*)0x7fff001feda5 = t685;
    *(uint8_t*)0x7fff001feda4 = t686;
    *(uint8_t*)0x7fff001feda3 = t687;
    *(uint8_t*)0x7fff001feda2 = t688;
    *(uint8_t*)0x7fff001feda1 = t689;
    *(uint64_t*)0x7fff001feda0 = v7816;

    // 0x140b54317: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fee47 = 0xdf;
    *(uint8_t*)0x7fff001fee46 = 0xf9;
    *(uint8_t*)0x7fff001fee45 = 0x8;
    *(uint8_t*)0x7fff001fee44 = 0xcf;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0x13;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v7325;

    // 0x140b54332: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fedb7 = t690;
    *(uint8_t*)0x7fff001fedb6 = t691;
    *(uint8_t*)0x7fff001fedb5 = t692;
    *(uint8_t*)0x7fff001fedb4 = t693;
    *(uint8_t*)0x7fff001fedb3 = t694;
    *(uint8_t*)0x7fff001fedb2 = t695;
    *(uint8_t*)0x7fff001fedb1 = t696;
    *(uint64_t*)0x7fff001fedb0 = v7883;

    // 0x140b54343: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fedaf = 0x82;
    *(uint8_t*)0x7fff001fedae = 0xdc;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0xf8;
    *(uint8_t*)0x7fff001fedaa = 0x76;
    *(uint8_t*)0x7fff001feda9 = 0xf8;
    *(uint64_t*)0x7fff001feda8 = v7910;

    // 0x140b54408: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed8f = t697;
    *(uint8_t*)0x7fff001fed8e = t698;
    *(uint8_t*)0x7fff001fed8d = t699;
    *(uint8_t*)0x7fff001fed8c = t700;
    *(uint8_t*)0x7fff001fed8b = t701;
    *(uint8_t*)0x7fff001fed8a = t702;
    *(uint8_t*)0x7fff001fed89 = t703;
    *(uint64_t*)0x7fff001fed88 = v7935;

    // 0x140b54482: cmp r10, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x140b544b5: and r11d, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x140b54544: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8495;

    // 0x140b54558: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fedc7 = t706;
    *(uint8_t*)0x7fff001fedc6 = t707;
    *(uint8_t*)0x7fff001fedc5 = t708;
    *(uint8_t*)0x7fff001fedc4 = t709;
    *(uint8_t*)0x7fff001fedc3 = t710;
    *(uint8_t*)0x7fff001fedc2 = t711;
    *(uint8_t*)0x7fff001fedc1 = t712;
    *(uint64_t*)0x7fff001fedc0 = v8342;

    // 0x140b5456d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fedd7 = t713;
    *(uint8_t*)0x7fff001fedd6 = t714;
    *(uint8_t*)0x7fff001fedd5 = t715;
    *(uint8_t*)0x7fff001fedd4 = t716;
    *(uint8_t*)0x7fff001fedd3 = t717;
    *(uint8_t*)0x7fff001fedd2 = t718;
    *(uint8_t*)0x7fff001fedd1 = t719;
    *(uint64_t*)0x7fff001fedd0 = v8546;

    // 0x140b54584: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee2f = t720;
    *(uint8_t*)0x7fff001fee2e = t721;
    *(uint8_t*)0x7fff001fee2d = t722;
    *(uint8_t*)0x7fff001fee2c = t723;
    *(uint8_t*)0x7fff001fee2b = t724;
    *(uint8_t*)0x7fff001fee2a = t725;
    *(uint8_t*)0x7fff001fee29 = t726;
    *(uint64_t*)0x7fff001fee28 = v8419;

    // 0x140b545a4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedff = 0x6d;
    *(uint8_t*)0x7fff001fedfe = 0x8c;
    *(uint8_t*)0x7fff001fedfd = 0x27;
    *(uint8_t*)0x7fff001fedfc = 0xb1;
    *(uint8_t*)0x7fff001fedfb = 0x75;
    *(uint8_t*)0x7fff001fedfa = 0xfa;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v8617;

    // 0x140b545af: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fedbf = t727;
    *(uint8_t*)0x7fff001fedbe = t728;
    *(uint8_t*)0x7fff001fedbd = t729;
    *(uint8_t*)0x7fff001fedbc = t730;
    *(uint8_t*)0x7fff001fedbb = t731;
    *(uint8_t*)0x7fff001fedba = t732;
    *(uint8_t*)0x7fff001fedb9 = t733;
    *(uint64_t*)0x7fff001fedb8 = v8630;

    // 0x140b545c4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v8645;

    // 0x140b545d6: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fed6f = t734;
    *(uint8_t*)0x7fff001fed6e = t735;
    *(uint8_t*)0x7fff001fed6d = t736;
    *(uint8_t*)0x7fff001fed6c = t737;
    *(uint8_t*)0x7fff001fed6b = t738;
    *(uint8_t*)0x7fff001fed6a = t739;
    *(uint8_t*)0x7fff001fed69 = t740;
    *(uint64_t*)0x7fff001fed68 = v8660;

    // 0x140b545f3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v8700;

    // 0x140b54602: movzx eax, al
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x140b54605: and ecx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x140b5460a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedcf = t751;
    *(uint8_t*)0x7fff001fedce = t752;
    *(uint8_t*)0x7fff001fedcd = t753;
    *(uint8_t*)0x7fff001fedcc = t754;
    *(uint8_t*)0x7fff001fedcb = t755;
    *(uint8_t*)0x7fff001fedca = t756;
    *(uint8_t*)0x7fff001fedc9 = t757;
    *(uint64_t*)0x7fff001fedc8 = v8727;

    // 0x140b54725: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9055;

    // 0x140b54749: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fee07 = t758;
    *(uint8_t*)0x7fff001fee06 = t759;
    *(uint8_t*)0x7fff001fee05 = t760;
    *(uint8_t*)0x7fff001fee04 = t761;
    *(uint8_t*)0x7fff001fee03 = t762;
    *(uint8_t*)0x7fff001fee02 = t763;
    *(uint8_t*)0x7fff001fee01 = t764;
    *(uint64_t*)0x7fff001fee00 = v8965;

    // 0x140b54771: mov qword ptr [r11 + rcx], r10
    *(uint64_t*)0x7fff001fed68 = v9138;

    // 0x140b5478c: cmp r8, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x140b54798: movzx ecx, dl
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x140b5479b: and esi, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x140b547a0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t769;
    *(uint8_t*)0x7fff001fee66 = t770;
    *(uint8_t*)0x7fff001fee65 = t771;
    *(uint8_t*)0x7fff001fee64 = t772;
    *(uint8_t*)0x7fff001fee63 = t773;
    *(uint8_t*)0x7fff001fee62 = t774;
    *(uint8_t*)0x7fff001fee61 = t775;
    *(uint64_t*)0x7fff001fee60 = v9197;

    // 0x140b547d6: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fee17 = t776;
    *(uint8_t*)0x7fff001fee16 = t777;
    *(uint8_t*)0x7fff001fee15 = t778;
    *(uint8_t*)0x7fff001fee14 = t779;
    *(uint8_t*)0x7fff001fee13 = t780;
    *(uint8_t*)0x7fff001fee12 = t781;
    *(uint8_t*)0x7fff001fee11 = t782;
    *(uint64_t*)0x7fff001fee10 = v8843;

    // 0x140b547e3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fee0f = t783;
    *(uint8_t*)0x7fff001fee0e = t784;
    *(uint8_t*)0x7fff001fee0d = t785;
    *(uint8_t*)0x7fff001fee0c = t786;
    *(uint8_t*)0x7fff001fee0b = t787;
    *(uint8_t*)0x7fff001fee0a = t788;
    *(uint8_t*)0x7fff001fee09 = t789;
    *(uint64_t*)0x7fff001fee08 = v9072;

    // 0x140b54802: cmp r15, rax
    *(bytes<0>*)<sym> = 0x75bed075a5705ba;

    // 0x140b54846: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed68 = v9391;

    // 0x140b548e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9584;

    // 0x140b548fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0xb6;
    *(uint8_t*)0x7fff001fee52 = 0xe2;
    *(uint8_t*)0x7fff001fee51 = 0x30;
    *(uint64_t*)0x7fff001fee50 = v9612;

    // 0x140b54917: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = 0xd2;
    *(uint8_t*)0x7fff001fee4e = 0x77;
    *(uint8_t*)0x7fff001fee4d = 0xac;
    *(uint8_t*)0x7fff001fee4c = 0xee;
    *(uint8_t*)0x7fff001fee4b = 0xb6;
    *(uint8_t*)0x7fff001fee4a = 0xe2;
    *(uint8_t*)0x7fff001fee49 = 0x30;
    *(uint64_t*)0x7fff001fee48 = v9629;

    // 0x140b5492a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0xb6;
    *(uint8_t*)0x7fff001fee72 = 0xe2;
    *(uint8_t*)0x7fff001fee71 = 0x30;
    *(uint64_t*)0x7fff001fee70 = v9646;

    // 0x140b5496e: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001fed6f = t790;
    *(uint8_t*)0x7fff001fed6e = t791;
    *(uint8_t*)0x7fff001fed6d = t792;
    *(uint8_t*)0x7fff001fed6c = t793;
    *(uint8_t*)0x7fff001fed6b = t794;
    *(uint8_t*)0x7fff001fed6a = t795;
    *(uint8_t*)0x7fff001fed69 = t796;
    *(uint64_t*)0x7fff001fed68 = v9707;

    // 0x140b5498c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc1a08aee80c382b9;

    // 0x140b54a10: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee3f = t797;
    *(uint8_t*)0x7fff001fee3e = t798;
    *(uint8_t*)0x7fff001fee3d = t799;
    *(uint8_t*)0x7fff001fee3c = t800;
    *(uint8_t*)0x7fff001fee3b = t801;
    *(uint8_t*)0x7fff001fee3a = t802;
    *(uint8_t*)0x7fff001fee39 = t803;
    *(uint64_t*)0x7fff001fee38 = v9919;

    // 0x140b54a9d: movzx esi, sil
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x140b54ab7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee9f = t806;
    *(uint8_t*)0x7fff001fee9e = t807;
    *(uint8_t*)0x7fff001fee9d = t808;
    *(uint8_t*)0x7fff001fee9c = t809;
    *(uint8_t*)0x7fff001fee9b = t810;
    *(uint8_t*)0x7fff001fee9a = t811;
    *(uint8_t*)0x7fff001fee99 = t812;
    *(uint64_t*)0x7fff001fee98 = v9905;

    // 0x140b54abb: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001feea7 = t813;
    *(uint8_t*)0x7fff001feea6 = t814;
    *(uint8_t*)0x7fff001feea5 = t815;
    *(uint8_t*)0x7fff001feea4 = t816;
    *(uint8_t*)0x7fff001feea3 = t817;
    *(uint8_t*)0x7fff001feea2 = t818;
    *(uint8_t*)0x7fff001feea1 = t819;
    *(uint64_t*)0x7fff001feea0 = v10099;

    // 0x140b54ae9: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001feecf = t820;
    *(uint8_t*)0x7fff001feece = t821;
    *(uint8_t*)0x7fff001feecd = t822;
    *(uint8_t*)0x7fff001feecc = t823;
    *(uint8_t*)0x7fff001feecb = t824;
    *(uint8_t*)0x7fff001feeca = t825;
    *(uint8_t*)0x7fff001feec9 = t826;
    *(uint64_t*)0x7fff001feec8 = v10173;

    // 0x140b54b1c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001fef27 = t827;
    *(uint8_t*)0x7fff001fef26 = t828;
    *(uint8_t*)0x7fff001fef25 = t829;
    *(uint8_t*)0x7fff001fef24 = t830;
    *(uint8_t*)0x7fff001fef23 = t831;
    *(uint8_t*)0x7fff001fef22 = t832;
    *(uint8_t*)0x7fff001fef21 = t833;
    *(uint64_t*)0x7fff001fef20 = v10251;

    // 0x140b54b24: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef87 = t834;
    *(uint8_t*)0x7fff001fef86 = t835;
    *(uint8_t*)0x7fff001fef85 = t836;
    *(uint8_t*)0x7fff001fef84 = t837;
    *(uint8_t*)0x7fff001fef83 = t838;
    *(uint8_t*)0x7fff001fef82 = t839;
    *(uint8_t*)0x7fff001fef81 = t840;
    *(uint64_t*)0x7fff001fef80 = v10155;

    // 0x140b54b41: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef8f = t841;
    *(uint8_t*)0x7fff001fef8e = t842;
    *(uint8_t*)0x7fff001fef8d = t843;
    *(uint8_t*)0x7fff001fef8c = t844;
    *(uint8_t*)0x7fff001fef8b = t845;
    *(uint8_t*)0x7fff001fef8a = t846;
    *(uint8_t*)0x7fff001fef89 = t847;
    *(uint64_t*)0x7fff001fef88 = v10297;

    // 0x140b54b57: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001ff00f = t848;
    *(uint8_t*)0x7fff001ff00e = t849;
    *(uint8_t*)0x7fff001ff00d = t850;
    *(uint8_t*)0x7fff001ff00c = t851;
    *(uint8_t*)0x7fff001ff00b = t852;
    *(uint8_t*)0x7fff001ff00a = t853;
    *(uint8_t*)0x7fff001ff009 = t854;
    *(uint64_t*)0x7fff001ff008 = v10330;

    // 0x140b54b87: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t855;
    *(uint8_t*)0x7fff001ff036 = t856;
    *(uint8_t*)0x7fff001ff035 = t857;
    *(uint8_t*)0x7fff001ff034 = t858;
    *(uint8_t*)0x7fff001ff033 = t859;
    *(uint8_t*)0x7fff001ff032 = t860;
    *(uint8_t*)0x7fff001ff031 = t861;
    *(uint64_t*)0x7fff001ff030 = v10382;

    // 0x140b54ba2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = t862;
    *(uint8_t*)0x7fff001ff03e = t863;
    *(uint8_t*)0x7fff001ff03d = t864;
    *(uint8_t*)0x7fff001ff03c = t865;
    *(uint8_t*)0x7fff001ff03b = t866;
    *(uint8_t*)0x7fff001ff03a = t867;
    *(uint8_t*)0x7fff001ff039 = t868;
    *(uint64_t*)0x7fff001ff038 = v10419;

    // 0x140b54bb1: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001ff047 = t869;
    *(uint8_t*)0x7fff001ff046 = t870;
    *(uint8_t*)0x7fff001ff045 = t871;
    *(uint8_t*)0x7fff001ff044 = t872;
    *(uint8_t*)0x7fff001ff043 = t873;
    *(uint8_t*)0x7fff001ff042 = t874;
    *(uint8_t*)0x7fff001ff041 = t875;
    *(uint64_t*)0x7fff001ff040 = v10438;

    // 0x1403e9285: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3e;
    *(uint8_t*)0x7fff001fee91 = 0x92;
    *(uint64_t*)0x7fff001fee90 = 0x1403e928a;
```
