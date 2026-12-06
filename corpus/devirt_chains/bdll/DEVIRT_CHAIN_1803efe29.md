# Devirtualized pseudocode — chain bdll_1803efe29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803efe29` |
| seed | `0xc01037521dd0505b` |
| insns_emulated | `4000` |
| expected_insns | `695` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802315d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2800 |
| raw mem_writes | 3485 |
| stmts after lifting | 6285 |
| constant-only writes before fold | 4091 |
| constant-only writes after fold  | 4091 |
| byte-stores coalesced | 351 |
| stmts killed by DCE | 3242 |
| CSE duplicate RHS avoided | 111 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1802ac361
   rcx = 0x0
   rdx = 0x4
   r12 = 0x0
   r13 = 0x18029e523
   rsp = 0x7fff001febd0
   rip = 0x1802315d6
```

## CSE common sub-expressions

```
    t1 = (v2807 ^ v2805)
    t2 = (v2811 * v2805)
    t3 = (v2822 >> 0x3c)
    t4 = (v2831 >> 0x20)
    t5 = (v2833 >> (zext<64>(extract<7:0>(v2824)) & 0x3f))
    t6 = (v2849 ^ v2847)
    t7 = (v2851 * v2847)
    t8 = (v2862 >> 0x3c)
    t9 = (v2871 >> 0x20)
   t10 = (v2873 >> (zext<64>(extract<7:0>(v2864)) & 0x3f))
   t11 = (v2840 ^ v2818)
   t12 = (v2887 * v2805)
   t13 = (v2880 ^ v2858)
   t14 = (v2898 * v2847)
   t15 = (v2894 ^ v2905)
   t16 = (v2916 + v2909)
   t17 = (v2928 ^ v2926)
   t18 = (v2930 * v2926)
   t19 = (v2941 >> 0x3c)
   t20 = (v2950 >> 0x20)
   t21 = (v2952 >> (zext<64>(extract<7:0>(v2943)) & 0x3f))
   t22 = (v2959 ^ v2937)
   t23 = (v2966 * v2926)
   t24 = (v2973 ^ v2905)
   t25 = (v2984 ^ v2977)
   t26 = (v2995 ^ v2993)
   t27 = (v3008 * v2993)
   t28 = (v3019 >> 0x3c)
   t29 = (v3028 >> 0x20)
   t30 = (v3030 >> (zext<64>(extract<7:0>(v3021)) & 0x3f))
   t31 = (v3037 ^ v3015)
   t32 = (v3044 * v2993)
   t33 = (v3051 ^ v2905)
   t34 = (v3062 ^ v3055)
   t35 = (v3064 | v2986)
   t36 = concat(0x0, ((v3083 == 1) ? 0x1 : 0x0))
   t37 = (v3089 ^ v3087)
   t38 = (v3091 * v3087)
   t39 = (v3102 >> 0x3c)
   t40 = (v3111 >> 0x20)
   t41 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t42 = (v3120 ^ v3098)
   t43 = (v3129 * v3087)
   t44 = (v3136 ^ v2905)
   t45 = concat(0x0, ((v3162 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3166)
   t47 = (v3167 * v2918)
   t48 = (v3236 - v3174)
   t49 = (v3248 ^ v3246)
   t50 = (v3252 * v3246)
   t51 = (v3263 >> 0x3c)
   t52 = (v3272 >> 0x20)
   t53 = (v3274 >> (zext<64>(extract<7:0>(v3265)) & 0x3f))
   t54 = (v3238 + 0x59ce6)
   t55 = (v3281 ^ v3259)
   t56 = (v3296 * v3246)
   t57 = (v3309 ^ v3307)
   t58 = (v3311 * v3307)
   t59 = (v3322 >> 0x3c)
   t60 = (v3331 >> 0x20)
   t61 = (v3333 >> (zext<64>(extract<7:0>(v3324)) & 0x3f))
   t62 = (v3340 ^ v3318)
   t63 = (v3347 * v3307)
   t64 = (v3303 ^ v3354)
   t65 = (v3365 ^ v3358)
   t66 = (v3376 ^ v3374)
   t67 = (v3380 * v3374)
   t68 = (v3391 >> 0x3c)
   t69 = (v3400 >> 0x20)
   t70 = (v3402 >> (zext<64>(extract<7:0>(v3393)) & 0x3f))
   t71 = (v3409 ^ v3387)
   t72 = (v3420 * v3374)
   t73 = (v3427 ^ v3354)
   t74 = (v3438 ^ v3431)
   t75 = (v3440 | v3367)
   t76 = (v3456 ^ v3454)
   t77 = (v3469 * v3454)
   t78 = (v3480 >> 0x3c)
   t79 = (v3489 >> 0x20)
   t80 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t81 = (v3498 ^ v3476)
   t82 = (v3505 * v3454)
   t83 = (v3512 ^ v3354)
   t84 = (v3523 ^ v3516)
   t85 = (v3525 | v3447)
   t86 = concat(0x0, ((v3537 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3543)
   t88 = (v3566 ^ v3564)
   t89 = (v3568 * v3564)
   t90 = (v3579 >> 0x3c)
   t91 = (v3588 >> 0x20)
   t92 = (v3590 >> (zext<64>(extract<7:0>(v3581)) & 0x3f))
   t93 = (v3597 ^ v3575)
   t94 = (v3608 * v3564)
   t95 = (v3615 ^ v3354)
   t96 = (v3416 + v3174)
   t97 = (v3645 - v3637)
   t98 = (v3655 + v3647)
   t99 = (v3657 * v3551)
  t100 = (v3665 + v3637)
  t101 = (v3986 - v3688)
  t102 = (v4357 - v3688)
  t103 = (v4391 + v4383)
  t104 = (v4432 ^ v4430)
  t105 = (v4434 * v4430)
  t106 = (v4445 >> 0x3c)
  t107 = (v4454 >> 0x20)
  t108 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
  t109 = (v4463 ^ v4441)
  t110 = (v4470 * v4430)
  t111 = (v4483 ^ v4481)
  t112 = (v4485 * v4481)
  t113 = (v4496 >> 0x3c)
  t114 = (v4505 >> 0x20)
  t115 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
  t116 = (v4514 ^ v4492)
  t117 = (v4521 * v4481)
  t118 = (v4477 ^ v4528)
  t119 = (v4539 ^ v4532)
  t120 = (v4550 ^ v4548)
  t121 = (v4552 * v4548)
  t122 = (v4563 >> 0x3c)
  t123 = (v4572 >> 0x20)
  t124 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
  t125 = (v4581 ^ v4559)
  t126 = (v4588 * v4548)
  t127 = (v4595 ^ v4528)
  t128 = (v4606 ^ v4599)
  t129 = (v4642 - v4634)
  t130 = (v4608 | v4541)
  t131 = concat(extract<63:8>(v4541), ((v4663 == 1) ? 0x1 : 0x0))
  t132 = (v4680 ^ v4667)
  t133 = (v4682 * v4667)
  t134 = (v4693 >> 0x3c)
  t135 = (v4702 >> 0x20)
  t136 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
  t137 = (v4711 ^ v4689)
  t138 = (v4718 * v4667)
  t139 = concat(extract<63:8>(v4541), 0x0)
  t140 = (v4725 ^ v4528)
  t141 = concat(0x0, ((v4758 == 1) ? 0x1 : 0x0))
  t142 = (v4764 ^ v4762)
  t143 = (v4766 * v4762)
  t144 = (v4777 >> 0x3c)
  t145 = (v4786 >> 0x20)
  t146 = (v4788 >> (zext<64>(extract<7:0>(v4779)) & 0x3f))
  t147 = (v4795 ^ v4773)
  t148 = (v4811 * v4762)
  t149 = (v4818 ^ v4528)
  t150 = (v4829 + v4822)
  t151 = (v4822 - v3688)
  t152 = (v4882 + v4874)
  t153 = (v4634 + v4894)
  t154 = (v4923 + v4915)
  t155 = (v5007 - v3937)
  t156 = (v5049 | v3216)
  t157 = (v5083 * v5013)
  t158 = (v5090 + v5021)
  t159 = (v5009 - v5180)
  t160 = (v5182 + v5173)
  t161 = (v5190 + v5192)
  t162 = (v5215 + v5223)
  t163 = (v5225 + v5208)
  t164 = (v5326 - v5333)
  t165 = (v5343 + v5335)
  t166 = (v5345 * v5051)
  t167 = (v5333 + v5353)
  t168 = (v5359 - v5366)
  t169 = (v5382 + v5374)
  t170 = (v5398 - v5405)
  t171 = (v5421 + v5413)
  t172 = -(v5445)
  t173 = (v5011 - v5501)
  t174 = (v5494 + v5503)
  t175 = (v5519 + v5511)
  t176 = (v5521 * v5051)
  t177 = (v5173 + v5503)
  t178 = (v5535 - v5529)
  t179 = (v5543 + v5551)
  t180 = (v5503 + v5208)
  t181 = (v5561 - v5529)
  t182 = (v5581 + v5589)
  t183 = (v5621 + v5613)
  t184 = -(v5613)
  t185 = (v5664 - v5298)
  t186 = (v5679 + v5671)
  t187 = (v5681 * v5533)
  t188 = (v5298 + v5689)
  t189 = (v5695 - v5702)
  t190 = (v5718 + v5710)
  t191 = (v5730 - v5741)
  t192 = (v5757 + v5749)
  t193 = -(v5779)
  t194 = (v5848 + v5850)
  t195 = (v5841 - v5852)
  t196 = (v5870 + v5860)
  t197 = (v5880 + v5868)
  t198 = (v5976 * v3544)
  t199 = (v5970 - v5984)
  t200 = (v6003 + v5995)
  t201 = (v6027 + v6025)
  t202 = (v6041 + v5984)
  t203 = (v6073 + v6065)
  t204 = (v6075 + v4937)
  t205 = zext<?>(v6205)
  t206 = zext<?>(v6288)
  t207 = (v8024 + v8042)
  t208 = (v8044 - v8015)
  t209 = (v8060 + v8052)
  t210 = (v8078 + v8072)
  t211 = (v8119 + v8042)
  t212 = (v7118 - v8175)
  t213 = (v8191 + v8183)
  t214 = (v8214 - v8175)
  t215 = (v8207 + v8216)
  t216 = (v8224 - v8201)
  t217 = (v8240 + v8232)
  t218 = (v8252 + v8216)
  t219 = (v8259 - v8201)
  t220 = (v8271 - v8267)
  t221 = (v8287 + v8279)
  t222 = (v8201 + v8175)
  t223 = (v8297 + v8267)
  t224 = (v8305 + v8313)
  t225 = (v8393 ^ v7580)
  t226 = (v8423 & v8363)
  t227 = (v8425 - v8327)
  t228 = (v8443 - v8401)
  t229 = (v8459 + v8451)
  t230 = (v8479 + v8487)
  t231 = (v8934 ^ v8930)
  t232 = (v8936 * v8930)
  t233 = (v8947 >> 0x3c)
  t234 = (v8956 >> 0x20)
  t235 = (v8958 >> (zext<64>(extract<7:0>(v8949)) & 0x3f))
  t236 = (v8965 ^ v8943)
  t237 = (v8981 ^ v8979)
  t238 = (v8983 * v8979)
  t239 = (v8994 >> 0x3c)
  t240 = (v9003 >> 0x20)
  t241 = (v9005 >> (zext<64>(extract<7:0>(v8996)) & 0x3f))
  t242 = (v8972 * v8930)
  t243 = (v9012 ^ v8990)
  t244 = (v9023 * v8979)
  t245 = (v9019 ^ v9030)
  t246 = (v9043 ^ v9041)
  t247 = (v9045 * v9041)
  t248 = (v9056 >> 0x3c)
  t249 = (v9065 >> 0x20)
  t250 = (v9067 >> (zext<64>(extract<7:0>(v9058)) & 0x3f))
  t251 = (v9081 + v9034)
  t252 = (v9074 ^ v9052)
  t253 = (v9091 * v9041)
  t254 = (v9098 ^ v9030)
  t255 = (v9109 ^ v9102)
  t256 = (v9120 ^ v9118)
  t257 = (v9122 * v9118)
  t258 = (v9133 >> 0x3c)
  t259 = (v9142 >> 0x20)
  t260 = (v9144 >> (zext<64>(extract<7:0>(v9135)) & 0x3f))
  t261 = (v9151 ^ v9129)
  t262 = (v9158 * v9118)
  t263 = (v9165 ^ v9030)
  t264 = (v9176 ^ v9169)
  t265 = (v9178 | v9111)
  t266 = concat(0x0, ((v9197 == 1) ? 0x1 : 0x0))
  t267 = (v9203 ^ v9201)
  t268 = (v9205 * v9201)
  t269 = (v9216 >> 0x3c)
  t270 = (v9225 >> 0x20)
  t271 = (v9227 >> (zext<64>(extract<7:0>(v9218)) & 0x3f))
  t272 = (v9234 ^ v9212)
  t273 = (v9241 * v9201)
  t274 = (v9248 ^ v9030)
  t275 = concat(0x0, ((v9267 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v9273)
  t277 = (v9274 * v9083)
  t278 = (v9509 - v9285)
  t279 = (v9522 + 0x4c6a0)
  t280 = (v9538 + v9285)
  t281 = (v9708 - v9715)
  t282 = (v9731 + v9723)
  t283 = (v9745 ^ v9741)
  t284 = (v9747 * v9741)
  t285 = (v9758 >> 0x3c)
  t286 = (v9767 >> 0x20)
  t287 = (v9769 >> (zext<64>(extract<7:0>(v9760)) & 0x3f))
  t288 = (v9776 ^ v9754)
  t289 = (v9795 * v9741)
  t290 = (v9808 ^ v9806)
  t291 = (v9810 * v9806)
  t292 = (v9821 >> 0x3c)
  t293 = (v9830 >> 0x20)
  t294 = (v9832 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t295 = (v9839 ^ v9817)
  t296 = (v9846 * v9806)
  t297 = (v9853 ^ v9802)
  t298 = (v9866 ^ v9864)
  t299 = (v9870 * v9864)
  t300 = (v9881 >> 0x3c)
  t301 = (v9890 >> 0x20)
  t302 = (v9892 >> (zext<64>(extract<7:0>(v9883)) & 0x3f))
  t303 = (v9906 ^ v9857)
  t304 = (v9899 ^ v9877)
  t305 = (v9928 * v9864)
  t306 = (v9935 ^ v9802)
  t307 = (v9948 ^ v9946)
  t308 = (v9952 * v9946)
  t309 = (v9963 >> 0x3c)
  t310 = (v9972 >> 0x20)
  t311 = (v9974 >> (zext<64>(extract<7:0>(v9965)) & 0x3f))
  t312 = (v9988 ^ v9939)
  t313 = (v9981 ^ v9959)
  t314 = (v10010 * v9946)
  t315 = (v10017 ^ v9802)
  t316 = (v10028 ^ v10021)
  t317 = (v10074 - v9787)
  t318 = (v10101 | v9915)
  t319 = (v10103 | v10037)
  t320 = concat(0x0, ((v10115 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v10121)
  t322 = (v10131 ^ v10129)
  t323 = (v10133 * v10129)
  t324 = (v10144 >> 0x3c)
  t325 = (v10153 >> 0x20)
  t326 = (v10155 >> (zext<64>(extract<7:0>(v10146)) & 0x3f))
  t327 = (v10162 ^ v10140)
  t328 = (v10169 * v10129)
  t329 = (v10176 ^ v9802)
  t330 = (v10198 - v9787)
  t331 = (v10200 - v10097)
  t332 = (v10216 + v10208)
  t333 = (v10218 * v10122)
  t334 = (v10097 + v10422)
  t335 = (v10437 + v9787)
  t336 = (v10447 - v10439)
  t337 = (v10711 - v9787)
  t338 = (v10718 - v10097)
  t339 = (v10726 - v10422)
  t340 = (v10734 - v10470)
  t341 = (v10750 + v10742)
  t342 = (v10439 + v6994)
  t343 = (v10760 + v10470)
  t344 = (v10776 + v10768)
  t345 = (v10824 - v10577)
  t346 = (v10122 | v10084)
  t347 = (v10863 | v10845)
  t348 = (v10826 * v10865)
  t349 = (v10822 >> 0x5)
  t350 = (v10932 + v10924)
  t351 = (v10924 + v10906)
  t352 = (v10906 - v10577)
  t353 = (v10950 - v10883)
  t354 = (v10973 + v10883)
  t355 = (v10977 + v10577)
  t356 = (v11056 * v11038)
  t357 = (v10942 - v11058)
  t358 = (v11058 + v10915)
  t359 = (v11078 + v11070)
  t360 = (v11080 + v11088)
  t361 = (v11139 + v11141)
  t362 = (v11143 + v11132)
  t363 = (v11159 * v11161)
  t364 = (v11169 * v11167)
  t365 = (v11141 + v11122)
  t366 = (v11175 + v11171)
  t367 = (v11163 + v11191)
  t368 = (v11203 * v11161)
  t369 = (v11210 - v11191)
  t370 = (v11171 + v11151)
  t371 = (v11222 - v11191)
  t372 = (v11214 * v11238)
  t373 = (v11195 + v11245)
  t374 = (v11230 - v11245)
  t375 = (v11265 + v11249)
  t376 = (v11306 + v11298)
  t377 = (v11308 * v11038)
  t378 = (v11337 >> 0x3b)
  t379 = (v11339 + v11298)
  t380 = (v11346 - v11316)
  t381 = (v11316 + v11356)
  t382 = (v11376 + v11372)
  t383 = (v11403 - v11405)
  t384 = (v11407 * v11415)
  t385 = (v11151 - v11405)
  t386 = (v11405 + v11417)
  t387 = (v11421 - v11417)
  t388 = (v11445 + v11429)
  t389 = (v11457 - v11459)
  t390 = (v11461 * v11415)
  t391 = (v11459 + v11469)
  t392 = (v11475 - v11469)
  t393 = (v11499 + v11483)
  t394 = zext<?>(v11522)
  t395 = (v11525 | 0x1f)
  t396 = -(v11527)
  t397 = (v11534 + v11523)
  t398 = (v11542 + 0x1f)
  t399 = (v11523 + 0x1f)
  t400 = concat(0x0, ((v11575 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v11591)
  t402 = (v11600 & v11550)
  t403 = (v11592 << 0x26)
  t404 = (v11602 - v11616)
  t405 = (v11618 + v11609)
  t406 = (v11634 + v11616)
  t407 = (v11648 - v11650)
  t408 = (v11122 + v11652)
  t409 = (v11674 - v11650)
  t410 = (v11676 - v11670)
  t411 = (v11684 * v11238)
  t412 = (v11652 + v8024)
  t413 = (v11650 + v11670)
  t414 = (v11696 - v11670)
  t415 = (v11704 + v11692)
  t416 = (v11712 - v11692)
  t417 = (v11736 + v11728)
  t418 = (v11746 + v11720)
  t419 = (v11798 | v10966)
  t420 = (v11809 * v11788)
  t421 = (v11816 + v11780)
  t422 = (v11828 - v11830)
  t423 = (v11846 - v11830)
  t424 = (v11830 + v11842)
  t425 = (v11848 - v11842)
  t426 = (v11832 - v11842)
  t427 = (v11864 * v11796)
  t428 = (v11856 + v11880)
  t429 = (v11872 - v11880)
  t430 = (v11900 + v11884)
  t431 = (v11944 * v11938)
  t432 = (v11952 * v11946)
  t433 = (v11954 + v11940)
  t434 = (v11966 + v8425)
  t435 = (v11946 * v11934)
  t436 = (v11978 + v11970)
  t437 = (v11990 + v11958)
  t438 = (v12011 - v12013)
  t439 = (v12015 - v12004)
  t440 = (v12033 + v12031)
  t441 = (v12043 | v9908)
  t442 = concat(extract<63:8>(v11958), 0x0)
  t443 = (v12045 | v9990)
  t444 = concat(extract<63:8>(v12198), ((v12068 == 0) ? 0x1 : 0x0))
  t445 = concat(extract<63:8>(v12198), (((v12068 == 0) ? 0x1 : 0x0) & 0x20))
  t446 = zext<?>(v12239)
  t447 = (v12240 | v11800)
  t448 = (v12242 * v12035)
  t449 = (v12263 + v12249)
  t450 = (v12292 * v10834)
  t451 = (v12300 + v12074)
  t452 = (v12366 + v12332)
  t453 = (v12368 - v12325)
  t454 = (v12382 - v12378)
  t455 = (v12400 + v12398)
  t456 = (v12402 * v12428)
  t457 = (v12420 + v12430)
  t458 = (v12340 + v9285)
  t459 = (v12532 * v12428)
  t460 = (v12522 - v12540)
  t461 = (v12552 + v12544)
  t462 = (v12544 - v12562)
  t463 = (v12576 + v12574)
  t464 = (v12606 + v12540)
  t465 = (v12614 + v12562)
  t466 = (v12638 + v12630)
  t467 = (v12640 + v10803)
  t468 = (v12866 << 0x5)
  t469 = (v12700 << 0x3b)
  t470 = (v12879 | v8491)
  t471 = (v12872 | v12712)
  t472 = (v12902 * v12900)
  t473 = (v12908 >> 0x20)
  t474 = (v12917 >> 0x3c)
  t475 = (v12910 >> (zext<64>(extract<7:0>(v12919)) & 0x3f))
  t476 = (v12926 ^ v12904)
  t477 = (v12933 * v12900)
  t478 = (v12940 ^ v12886)
  t479 = (v12893 + 0x1c0)
  t480 = (v12959 * v12944)
  t481 = (v12965 ^ v12961)
  t482 = concat(extract<63:8>(v13025), 0x0)
  t483 = concat(extract<63:8>(v21427), 0x0)
  t484 = (v12870 + 0x1)
  t485 = extract<63:56>(v2059)
  t486 = extract<55:48>(v2059)
  t487 = extract<47:40>(v2059)
  t488 = extract<39:32>(v2059)
  t489 = extract<31:24>(v2059)
  t490 = extract<23:16>(v2059)
  t491 = extract<15:8>(v2059)
  t492 = extract<63:56>(v2050)
  t493 = extract<55:48>(v2050)
  t494 = extract<47:40>(v2050)
  t495 = extract<39:32>(v2050)
  t496 = extract<31:24>(v2050)
  t497 = extract<23:16>(v2050)
  t498 = extract<15:8>(v2050)
  t499 = extract<63:56>(v2056)
  t500 = extract<55:48>(v2056)
  t501 = extract<47:40>(v2056)
  t502 = extract<39:32>(v2056)
  t503 = extract<31:24>(v2056)
  t504 = extract<23:16>(v2056)
  t505 = extract<15:8>(v2056)
  t506 = extract<63:56>(v2048)
  t507 = extract<55:48>(v2048)
  t508 = extract<47:40>(v2048)
  t509 = extract<39:32>(v2048)
  t510 = extract<31:24>(v2048)
  t511 = extract<23:16>(v2048)
  t512 = extract<15:8>(v2048)
  t513 = extract<63:56>(v2049)
  t514 = extract<55:48>(v2049)
  t515 = extract<47:40>(v2049)
  t516 = extract<39:32>(v2049)
  t517 = extract<31:24>(v2049)
  t518 = extract<23:16>(v2049)
  t519 = extract<15:8>(v2049)
  t520 = extract<63:56>(v2055)
  t521 = extract<55:48>(v2055)
  t522 = extract<47:40>(v2055)
  t523 = extract<39:32>(v2055)
  t524 = extract<31:24>(v2055)
  t525 = extract<23:16>(v2055)
  t526 = extract<15:8>(v2055)
  t527 = extract<63:56>(v2054)
  t528 = extract<55:48>(v2054)
  t529 = extract<47:40>(v2054)
  t530 = extract<39:32>(v2054)
  t531 = extract<31:24>(v2054)
  t532 = extract<23:16>(v2054)
  t533 = extract<15:8>(v2054)
  t534 = extract<63:56>(v2051)
  t535 = extract<55:48>(v2051)
  t536 = extract<47:40>(v2051)
  t537 = extract<39:32>(v2051)
  t538 = extract<31:24>(v2051)
  t539 = extract<23:16>(v2051)
  t540 = extract<15:8>(v2051)
  t541 = extract<63:56>(v2247)
  t542 = extract<55:48>(v2247)
  t543 = extract<47:40>(v2247)
  t544 = extract<39:32>(v2247)
  t545 = extract<31:24>(v2247)
  t546 = extract<23:16>(v2247)
  t547 = extract<15:8>(v2247)
  t548 = extract<63:56>(v2058)
  t549 = extract<55:48>(v2058)
  t550 = extract<47:40>(v2058)
  t551 = extract<39:32>(v2058)
  t552 = extract<31:24>(v2058)
  t553 = extract<23:16>(v2058)
  t554 = extract<15:8>(v2058)
  t555 = extract<63:56>(v2053)
  t556 = extract<55:48>(v2053)
  t557 = extract<47:40>(v2053)
  t558 = extract<39:32>(v2053)
  t559 = extract<31:24>(v2053)
  t560 = extract<23:16>(v2053)
  t561 = extract<15:8>(v2053)
  t562 = extract<63:56>(v2057)
  t563 = extract<55:48>(v2057)
  t564 = extract<47:40>(v2057)
  t565 = extract<39:32>(v2057)
  t566 = extract<31:24>(v2057)
  t567 = extract<23:16>(v2057)
  t568 = extract<15:8>(v2057)
  t569 = extract<63:56>(v2809)
  t570 = extract<55:48>(v2809)
  t571 = extract<47:40>(v2809)
  t572 = extract<39:32>(v2809)
  t573 = extract<31:24>(v2809)
  t574 = extract<23:16>(v2809)
  t575 = extract<15:8>(v2809)
  t576 = (v3140 - v3147)
  t577 = (extract<31:0>(v3164) & extract<31:0>(v3085))
  t578 = extract<63:56>(v3378)
  t579 = extract<55:48>(v3378)
  t580 = extract<47:40>(v3378)
  t581 = extract<39:32>(v3378)
  t582 = extract<31:24>(v3378)
  t583 = extract<23:16>(v3378)
  t584 = extract<15:8>(v3378)
  t585 = (extract<31:0>(v3541) & 0x1)
  t586 = extract<63:56>(v3544)
  t587 = extract<55:48>(v3544)
  t588 = extract<47:40>(v3544)
  t589 = extract<39:32>(v3544)
  t590 = extract<31:24>(v3543)
  t591 = extract<23:16>(v3543)
  t592 = extract<15:8>(v3543)
  t593 = extract<63:56>(v3619)
  t594 = extract<55:48>(v3619)
  t595 = extract<47:40>(v3619)
  t596 = extract<39:32>(v3619)
  t597 = extract<31:24>(v3619)
  t598 = extract<23:16>(v3619)
  t599 = extract<15:8>(v3619)
  t600 = extract<63:56>(v4426)
  t601 = extract<55:48>(v4426)
  t602 = extract<47:40>(v4426)
  t603 = extract<39:32>(v4426)
  t604 = extract<31:24>(v4426)
  t605 = extract<23:16>(v4426)
  t606 = extract<15:8>(v4426)
  t607 = (v4736 - v4743)
  t608 = extract<63:56>(v4831)
  t609 = extract<55:48>(v4831)
  t610 = extract<47:40>(v4831)
  t611 = extract<39:32>(v4831)
  t612 = extract<31:24>(v4831)
  t613 = extract<23:16>(v4831)
  t614 = extract<15:8>(v4831)
  t615 = extract<63:56>(v4937)
  t616 = extract<55:48>(v4937)
  t617 = extract<47:40>(v4937)
  t618 = extract<39:32>(v4937)
  t619 = extract<31:24>(v4937)
  t620 = extract<23:16>(v4937)
  t621 = extract<15:8>(v4937)
  t622 = extract<63:56>(v5094)
  t623 = extract<55:48>(v5094)
  t624 = extract<47:40>(v5094)
  t625 = extract<39:32>(v5094)
  t626 = extract<31:24>(v5094)
  t627 = extract<23:16>(v5094)
  t628 = extract<15:8>(v5094)
  t629 = extract<63:56>(v5300)
  t630 = extract<55:48>(v5300)
  t631 = extract<47:40>(v5300)
  t632 = extract<39:32>(v5300)
  t633 = extract<31:24>(v5300)
  t634 = extract<23:16>(v5300)
  t635 = extract<15:8>(v5300)
  t636 = extract<63:56>(v5275)
  t637 = extract<55:48>(v5275)
  t638 = extract<47:40>(v5275)
  t639 = extract<39:32>(v5275)
  t640 = extract<31:24>(v5275)
  t641 = extract<23:16>(v5275)
  t642 = extract<15:8>(v5275)
  t643 = extract<63:56>(v5473)
  t644 = extract<55:48>(v5473)
  t645 = extract<47:40>(v5473)
  t646 = extract<39:32>(v5473)
  t647 = extract<31:24>(v5473)
  t648 = extract<23:16>(v5473)
  t649 = extract<15:8>(v5473)
  t650 = extract<63:56>(v5643)
  t651 = extract<55:48>(v5643)
  t652 = extract<47:40>(v5643)
  t653 = extract<39:32>(v5643)
  t654 = extract<31:24>(v5643)
  t655 = extract<23:16>(v5643)
  t656 = extract<15:8>(v5643)
  t657 = extract<63:56>(v5807)
  t658 = extract<55:48>(v5807)
  t659 = extract<47:40>(v5807)
  t660 = extract<39:32>(v5807)
  t661 = extract<31:24>(v5807)
  t662 = extract<23:16>(v5807)
  t663 = extract<15:8>(v5807)
  t664 = extract<63:56>(v5826)
  t665 = extract<55:48>(v5826)
  t666 = extract<47:40>(v5826)
  t667 = extract<39:32>(v5826)
  t668 = extract<31:24>(v5826)
  t669 = extract<23:16>(v5826)
  t670 = extract<15:8>(v5826)
  t671 = extract<63:56>(v5896)
  t672 = extract<55:48>(v5896)
  t673 = extract<47:40>(v5896)
  t674 = extract<39:32>(v5896)
  t675 = extract<31:24>(v5896)
  t676 = extract<23:16>(v5896)
  t677 = extract<15:8>(v5896)
  t678 = extract<31:0>(v6135)
  t679 = (extract<31:0>(v6125) - 0x2)
  t680 = extract<31:24>(v6135)
  t681 = extract<23:16>(v6135)
  t682 = extract<15:8>(v6135)
  t683 = extract<7:0>(v6135)
  t684 = extract<31:24>(v6125)
  t685 = extract<23:16>(v6125)
  t686 = extract<15:8>(v6125)
  t687 = extract<7:0>(v6125)
  t688 = extract<31:0>(v6125)
  t689 = extract<63:56>(v6119)
  t690 = extract<55:48>(v6119)
  t691 = extract<47:40>(v6119)
  t692 = extract<39:32>(v6119)
  t693 = extract<31:24>(v6119)
  t694 = extract<23:16>(v6119)
  t695 = extract<15:8>(v6119)
  t696 = extract<63:56>(zext<?>(v6288))
  t697 = extract<55:48>(zext<?>(v6288))
  t698 = extract<47:40>(zext<?>(v6288))
  t699 = extract<39:32>(zext<?>(v6288))
  t700 = extract<31:24>(zext<?>(v6288))
  t701 = extract<23:16>(zext<?>(v6288))
  t702 = extract<15:8>(v6288)
  t703 = extract<63:56>(v6300)
  t704 = extract<55:48>(v6300)
  t705 = extract<47:40>(v6300)
  t706 = extract<39:32>(v6300)
  t707 = extract<31:24>(v6300)
  t708 = extract<23:16>(v6300)
  t709 = extract<63:56>(v6125)
  t710 = extract<55:48>(v6125)
  t711 = extract<47:40>(v6125)
  t712 = extract<39:32>(v6125)
  t713 = extract<63:56>(v6153)
  t714 = extract<55:48>(v6153)
  t715 = extract<47:40>(v6153)
  t716 = extract<39:32>(v6153)
  t717 = extract<31:24>(v6153)
  t718 = extract<23:16>(v6153)
  t719 = extract<15:8>(v6153)
  t720 = extract<63:56>(v6133)
  t721 = extract<55:48>(v6133)
  t722 = extract<47:40>(v6133)
  t723 = extract<39:32>(v6133)
  t724 = extract<31:24>(v6133)
  t725 = extract<23:16>(v6133)
  t726 = extract<15:8>(v6133)
  t727 = extract<63:56>(v6135)
  t728 = extract<55:48>(v6135)
  t729 = extract<47:40>(v6135)
  t730 = extract<39:32>(v6135)
  t731 = extract<63:56>(v6141)
  t732 = extract<55:48>(v6141)
  t733 = extract<47:40>(v6141)
  t734 = extract<39:32>(v6141)
  t735 = extract<31:24>(v6141)
  t736 = extract<23:16>(v6141)
  t737 = extract<15:8>(v6141)
  t738 = extract<63:56>(v6145)
  t739 = extract<55:48>(v6145)
  t740 = extract<47:40>(v6145)
  t741 = extract<39:32>(v6145)
  t742 = extract<31:24>(v6145)
  t743 = extract<23:16>(v6145)
  t744 = extract<15:8>(v6145)
  t745 = extract<63:56>(v6206)
  t746 = extract<55:48>(v6206)
  t747 = extract<47:40>(v6206)
  t748 = extract<39:32>(v6206)
  t749 = extract<63:56>(v6438)
  t750 = extract<55:48>(v6438)
  t751 = extract<47:40>(v6438)
  t752 = extract<39:32>(v6438)
  t753 = extract<31:24>(v6438)
  t754 = extract<23:16>(v6438)
  t755 = extract<15:8>(v6438)
  t756 = extract<63:56>(v6161)
  t757 = extract<55:48>(v6161)
  t758 = extract<47:40>(v6161)
  t759 = extract<39:32>(v6161)
  t760 = extract<31:24>(v6161)
  t761 = extract<23:16>(v6161)
  t762 = extract<15:8>(v6161)
  t763 = extract<63:56>(v6165)
  t764 = extract<55:48>(v6165)
  t765 = extract<47:40>(v6165)
  t766 = extract<39:32>(v6165)
  t767 = extract<31:24>(v6165)
  t768 = extract<23:16>(v6165)
  t769 = extract<15:8>(v6165)
  t770 = extract<63:56>(v6175)
  t771 = extract<55:48>(v6175)
  t772 = extract<47:40>(v6175)
  t773 = extract<39:32>(v6175)
  t774 = extract<31:24>(v6175)
  t775 = extract<23:16>(v6175)
  t776 = extract<15:8>(v6175)
  t777 = extract<63:56>(v7007)
  t778 = extract<55:48>(v7007)
  t779 = extract<47:40>(v7007)
  t780 = extract<39:32>(v7007)
  t781 = extract<31:24>(v7007)
  t782 = extract<23:16>(v7007)
  t783 = extract<15:8>(v7007)
  t784 = extract<63:56>(v7174)
  t785 = extract<55:48>(v7174)
  t786 = extract<47:40>(v7174)
  t787 = extract<39:32>(v7174)
  t788 = extract<31:24>(v7174)
  t789 = extract<23:16>(v7174)
  t790 = extract<15:8>(v7174)
  t791 = extract<63:56>(v7200)
  t792 = extract<55:48>(v7200)
  t793 = extract<47:40>(v7200)
  t794 = extract<39:32>(v7200)
  t795 = extract<31:24>(v7200)
  t796 = extract<23:16>(v7200)
  t797 = extract<15:8>(v7200)
  t798 = extract<63:56>(v7213)
  t799 = extract<55:48>(v7213)
  t800 = extract<47:40>(v7213)
  t801 = extract<39:32>(v7213)
  t802 = extract<31:24>(v7213)
  t803 = extract<23:16>(v7213)
  t804 = extract<15:8>(v7213)
  t805 = extract<63:56>(v7226)
  t806 = extract<55:48>(v7226)
  t807 = extract<47:40>(v7226)
  t808 = extract<39:32>(v7226)
  t809 = extract<31:24>(v7226)
  t810 = extract<23:16>(v7226)
  t811 = extract<15:8>(v7226)
  t812 = extract<63:56>(v7239)
  t813 = extract<55:48>(v7239)
  t814 = extract<47:40>(v7239)
  t815 = extract<39:32>(v7239)
  t816 = extract<31:24>(v7239)
  t817 = extract<23:16>(v7239)
  t818 = extract<15:8>(v7239)
  t819 = extract<63:56>(v7252)
  t820 = extract<55:48>(v7252)
  t821 = extract<47:40>(v7252)
  t822 = extract<39:32>(v7252)
  t823 = extract<63:56>(v7265)
  t824 = extract<55:48>(v7265)
  t825 = extract<47:40>(v7265)
  t826 = extract<39:32>(v7265)
  t827 = extract<31:24>(v7265)
  t828 = extract<23:16>(v7265)
  t829 = extract<15:8>(v7265)
  t830 = extract<63:56>(v7306)
  t831 = extract<55:48>(v7306)
  t832 = extract<47:40>(v7306)
  t833 = extract<39:32>(v7306)
  t834 = extract<31:24>(v7306)
  t835 = extract<23:16>(v7306)
  t836 = extract<15:8>(v7306)
  t837 = extract<63:56>(v7291)
  t838 = extract<55:48>(v7291)
  t839 = extract<47:40>(v7291)
  t840 = extract<39:32>(v7291)
  t841 = extract<31:24>(v7291)
  t842 = extract<23:16>(v7291)
  t843 = extract<15:8>(v7291)
  t844 = extract<63:56>(v7644)
  t845 = extract<55:48>(v7644)
  t846 = extract<47:40>(v7644)
  t847 = extract<39:32>(v7644)
  t848 = extract<31:24>(v7644)
  t849 = extract<23:16>(v7644)
  t850 = extract<15:8>(v7644)
  t851 = extract<63:56>(v8086)
  t852 = extract<55:48>(v8086)
  t853 = extract<47:40>(v8086)
  t854 = extract<39:32>(v8086)
  t855 = extract<31:24>(v8086)
  t856 = extract<23:16>(v8086)
  t857 = extract<15:8>(v8086)
  t858 = extract<63:56>(v8405)
  t859 = extract<55:48>(v8405)
  t860 = extract<47:40>(v8405)
  t861 = extract<39:32>(v8405)
  t862 = extract<31:24>(v8405)
  t863 = extract<23:16>(v8405)
  t864 = extract<15:8>(v8405)
  t865 = extract<63:56>(v8425)
  t866 = extract<55:48>(v8425)
  t867 = extract<47:40>(v8425)
  t868 = extract<39:32>(v8425)
  t869 = extract<31:24>(v8425)
  t870 = extract<23:16>(v8425)
  t871 = extract<15:8>(v8425)
  t872 = extract<63:56>(v8491)
  t873 = extract<55:48>(v8491)
  t874 = extract<47:40>(v8491)
  t875 = extract<39:32>(v8491)
  t876 = extract<31:24>(v8491)
  t877 = extract<23:16>(v8491)
  t878 = extract<15:8>(v8491)
  t879 = (v9252 - v9259)
  t880 = (extract<31:0>(v9271) & extract<31:0>(v9199))
  t881 = extract<63:56>(v9285)
  t882 = extract<55:48>(v9285)
  t883 = extract<47:40>(v9285)
  t884 = extract<39:32>(v9285)
  t885 = extract<31:24>(v9285)
  t886 = extract<23:16>(v9285)
  t887 = extract<15:8>(v9285)
  t888 = extract<63:56>(v9908)
  t889 = extract<55:48>(v9908)
  t890 = extract<47:40>(v9908)
  t891 = extract<39:32>(v9908)
  t892 = extract<31:24>(v9908)
  t893 = extract<23:16>(v9908)
  t894 = extract<15:8>(v9908)
  t895 = extract<63:56>(v9990)
  t896 = extract<55:48>(v9990)
  t897 = extract<47:40>(v9990)
  t898 = extract<39:32>(v9990)
  t899 = extract<31:24>(v9990)
  t900 = extract<23:16>(v9990)
  t901 = extract<15:8>(v9990)
  t902 = extract<63:56>(v10030)
  t903 = extract<55:48>(v10030)
  t904 = extract<47:40>(v10030)
  t905 = extract<39:32>(v10030)
  t906 = extract<31:24>(v10030)
  t907 = extract<23:16>(v10030)
  t908 = extract<15:8>(v10030)
  t909 = (extract<31:0>(v10119) & 0x1)
  t910 = extract<63:56>(v10180)
  t911 = extract<55:48>(v10180)
  t912 = extract<47:40>(v10180)
  t913 = extract<39:32>(v10180)
  t914 = extract<31:24>(v10180)
  t915 = extract<23:16>(v10180)
  t916 = extract<15:8>(v10180)
  t917 = extract<63:56>(v10122)
  t918 = extract<55:48>(v10122)
  t919 = extract<47:40>(v10122)
  t920 = extract<39:32>(v10122)
  t921 = extract<31:24>(v10121)
  t922 = extract<23:16>(v10121)
  t923 = extract<15:8>(v10121)
  t924 = extract<63:56>(v10803)
  t925 = extract<55:48>(v10803)
  t926 = extract<47:40>(v10803)
  t927 = extract<39:32>(v10803)
  t928 = extract<31:24>(v10803)
  t929 = extract<23:16>(v10803)
  t930 = extract<15:8>(v10803)
  t931 = extract<63:56>(v10865)
  t932 = extract<55:48>(v10865)
  t933 = extract<47:40>(v10865)
  t934 = extract<39:32>(v10865)
  t935 = extract<31:24>(v10865)
  t936 = extract<23:16>(v10865)
  t937 = extract<15:8>(v10865)
  t938 = extract<63:56>(v10985)
  t939 = extract<55:48>(v10985)
  t940 = extract<47:40>(v10985)
  t941 = extract<39:32>(v10985)
  t942 = extract<31:24>(v10985)
  t943 = extract<23:16>(v10985)
  t944 = extract<15:8>(v10985)
  t945 = extract<63:56>(v10834)
  t946 = extract<55:48>(v10834)
  t947 = extract<47:40>(v10834)
  t948 = extract<39:32>(v10834)
  t949 = extract<31:24>(v10834)
  t950 = extract<23:16>(v10834)
  t951 = extract<15:8>(v10834)
  t952 = extract<63:56>(v11092)
  t953 = extract<55:48>(v11092)
  t954 = extract<47:40>(v11092)
  t955 = extract<39:32>(v11092)
  t956 = extract<31:24>(v11092)
  t957 = extract<23:16>(v11092)
  t958 = extract<15:8>(v11092)
  t959 = extract<63:56>(v11384)
  t960 = extract<55:48>(v11384)
  t961 = extract<47:40>(v11384)
  t962 = extract<39:32>(v11384)
  t963 = extract<31:24>(v11384)
  t964 = extract<23:16>(v11384)
  t965 = extract<15:8>(v11384)
  t966 = extract<63:56>(v11503)
  t967 = extract<55:48>(v11503)
  t968 = extract<47:40>(v11503)
  t969 = extract<39:32>(v11503)
  t970 = extract<31:24>(v11503)
  t971 = extract<23:16>(v11503)
  t972 = extract<15:8>(v11503)
  t973 = extract<31:0>(v7007)
  t974 = (v11558 - 0x1f)
  t975 = (v11558 - v11550)
  t976 = (extract<31:0>(v11581) - zext<?>(v11585))
  t977 = extract<63:56>(v11915)
  t978 = extract<55:48>(v11915)
  t979 = extract<47:40>(v11915)
  t980 = extract<39:32>(v11915)
  t981 = extract<31:24>(v11915)
  t982 = extract<23:16>(v11915)
  t983 = extract<15:8>(v11915)
  t984 = extract<63:56>(v12078)
  t985 = extract<55:48>(v12078)
  t986 = extract<47:40>(v12078)
  t987 = extract<39:32>(v12078)
  t988 = extract<31:24>(v12078)
  t989 = extract<23:16>(v12078)
  t990 = extract<15:8>(v12078)
  t991 = extract<63:56>(v12091)
  t992 = extract<55:48>(v12091)
  t993 = extract<47:40>(v12091)
  t994 = extract<39:32>(v12091)
  t995 = extract<31:24>(v12091)
  t996 = extract<23:16>(v12091)
  t997 = extract<15:8>(v12091)
  t998 = extract<63:56>(v12104)
  t999 = extract<55:48>(v12104)
  t1000 = extract<47:40>(v12104)
  t1001 = extract<39:32>(v12104)
  t1002 = extract<31:24>(v12104)
  t1003 = extract<23:16>(v12104)
  t1004 = extract<15:8>(v12104)
  t1005 = extract<63:56>(v11269)
  t1006 = extract<55:48>(v11269)
  t1007 = extract<47:40>(v11269)
  t1008 = extract<39:32>(v11269)
  t1009 = extract<31:24>(v11269)
  t1010 = extract<23:16>(v11269)
  t1011 = extract<15:8>(v11269)
  t1012 = extract<63:56>(v12128)
  t1013 = extract<55:48>(v12128)
  t1014 = extract<47:40>(v12128)
  t1015 = extract<39:32>(v12128)
  t1016 = extract<31:24>(v12128)
  t1017 = extract<23:16>(v12128)
  t1018 = extract<15:8>(v12128)
  t1019 = extract<63:56>(v11449)
  t1020 = extract<55:48>(v11449)
  t1021 = extract<47:40>(v11449)
  t1022 = extract<39:32>(v11449)
  t1023 = extract<31:24>(v11449)
  t1024 = extract<23:16>(v11449)
  t1025 = extract<15:8>(v11449)
  t1026 = extract<63:56>(v12152)
  t1027 = extract<55:48>(v12152)
  t1028 = extract<47:40>(v12152)
  t1029 = extract<39:32>(v12152)
  t1030 = extract<31:24>(v12152)
  t1031 = extract<23:16>(v12152)
  t1032 = extract<15:8>(v12152)
  t1033 = extract<63:56>(v11638)
  t1034 = extract<55:48>(v11638)
  t1035 = extract<47:40>(v11638)
  t1036 = extract<39:32>(v11638)
  t1037 = extract<31:24>(v11638)
  t1038 = extract<23:16>(v11638)
  t1039 = extract<15:8>(v11638)
  t1040 = extract<63:56>(v11750)
  t1041 = extract<55:48>(v11750)
  t1042 = extract<47:40>(v11750)
  t1043 = extract<39:32>(v11750)
  t1044 = extract<31:24>(v11750)
  t1045 = extract<23:16>(v11750)
  t1046 = extract<15:8>(v11750)
  t1047 = extract<63:56>(v11820)
  t1048 = extract<55:48>(v11820)
  t1049 = extract<47:40>(v11820)
  t1050 = extract<39:32>(v11820)
  t1051 = extract<31:24>(v11820)
  t1052 = extract<23:16>(v11820)
  t1053 = extract<15:8>(v11820)
  t1054 = extract<63:56>(v12198)
  t1055 = extract<55:48>(v12198)
  t1056 = extract<47:40>(v12198)
  t1057 = extract<39:32>(v12198)
  t1058 = extract<31:24>(v12198)
  t1059 = extract<23:16>(v12198)
  t1060 = extract<15:8>(v12198)
  t1061 = extract<63:56>(v11994)
  t1062 = extract<55:48>(v11994)
  t1063 = extract<47:40>(v11994)
  t1064 = extract<39:32>(v11994)
  t1065 = extract<31:24>(v11994)
  t1066 = extract<23:16>(v11994)
  t1067 = extract<15:8>(v11994)
  t1068 = (((v12068 == 0) ? 0x1 : 0x0) & 0x20)
  t1069 = zext<?>(v12238)
  t1070 = extract<63:56>(v12271)
  t1071 = extract<55:48>(v12271)
  t1072 = extract<47:40>(v12271)
  t1073 = extract<39:32>(v12271)
  t1074 = extract<31:24>(v12271)
  t1075 = extract<23:16>(v12271)
  t1076 = extract<15:8>(v12271)
  t1077 = extract<63:56>(v12304)
  t1078 = extract<55:48>(v12304)
  t1079 = extract<47:40>(v12304)
  t1080 = extract<39:32>(v12304)
  t1081 = extract<31:24>(v12304)
  t1082 = extract<23:16>(v12304)
  t1083 = extract<15:8>(v12304)
  t1084 = extract<63:56>(v12434)
  t1085 = extract<55:48>(v12434)
  t1086 = extract<47:40>(v12434)
  t1087 = extract<39:32>(v12434)
  t1088 = extract<31:24>(v12434)
  t1089 = extract<23:16>(v12434)
  t1090 = extract<15:8>(v12434)
  t1091 = extract<63:56>(v12453)
  t1092 = extract<55:48>(v12453)
  t1093 = extract<47:40>(v12453)
  t1094 = extract<39:32>(v12453)
  t1095 = extract<31:24>(v12453)
  t1096 = extract<23:16>(v12453)
  t1097 = extract<15:8>(v12453)
  t1098 = extract<63:56>(v12706)
  t1099 = extract<55:48>(v12706)
  t1100 = extract<47:40>(v12706)
  t1101 = extract<39:32>(v12706)
  t1102 = extract<31:24>(v12706)
  t1103 = extract<23:16>(v12706)
  t1104 = extract<15:8>(v12706)
  t1105 = extract<63:56>(v12710)
  t1106 = extract<55:48>(v12710)
  t1107 = extract<47:40>(v12710)
  t1108 = extract<39:32>(v12710)
  t1109 = extract<31:24>(v12710)
  t1110 = extract<23:16>(v12710)
  t1111 = extract<15:8>(v12710)
  t1112 = extract<63:56>(v12730)
  t1113 = extract<55:48>(v12730)
  t1114 = extract<47:40>(v12730)
  t1115 = extract<39:32>(v12730)
  t1116 = extract<31:24>(v12730)
  t1117 = extract<23:16>(v12730)
  t1118 = extract<15:8>(v12730)
  t1119 = extract<63:56>(v12720)
  t1120 = extract<55:48>(v12720)
  t1121 = extract<47:40>(v12720)
  t1122 = extract<39:32>(v12720)
  t1123 = extract<31:24>(v12720)
  t1124 = extract<23:16>(v12720)
  t1125 = extract<15:8>(v12720)
  t1126 = extract<63:56>(v12726)
  t1127 = extract<55:48>(v12726)
  t1128 = extract<47:40>(v12726)
  t1129 = extract<39:32>(v12726)
  t1130 = extract<31:24>(v12726)
  t1131 = extract<23:16>(v12726)
  t1132 = extract<15:8>(v12726)
  t1133 = extract<63:56>(v12684)
  t1134 = extract<55:48>(v12684)
  t1135 = extract<47:40>(v12684)
  t1136 = extract<39:32>(v12684)
  t1137 = extract<31:24>(v12684)
  t1138 = extract<23:16>(v12684)
  t1139 = extract<15:8>(v12684)
  t1140 = extract<63:56>(v12740)
  t1141 = extract<55:48>(v12740)
  t1142 = extract<47:40>(v12740)
  t1143 = extract<39:32>(v12740)
  t1144 = extract<31:24>(v12740)
  t1145 = extract<23:16>(v12740)
  t1146 = extract<15:8>(v12740)
  t1147 = extract<63:56>(v12718)
  t1148 = extract<55:48>(v12718)
  t1149 = extract<47:40>(v12718)
  t1150 = extract<39:32>(v12718)
  t1151 = extract<31:24>(v12718)
  t1152 = extract<23:16>(v12718)
  t1153 = extract<15:8>(v12718)
  t1154 = extract<63:56>(v13025)
  t1155 = extract<55:48>(v13025)
  t1156 = extract<47:40>(v13025)
  t1157 = extract<39:32>(v13025)
  t1158 = extract<31:24>(v13025)
  t1159 = extract<23:16>(v13025)
  t1160 = extract<15:8>(v13025)
  t1161 = extract<63:56>(v12870)
  t1162 = extract<55:48>(v12870)
  t1163 = extract<47:40>(v12870)
  t1164 = extract<39:32>(v12870)
  t1165 = extract<31:24>(v12870)
  t1166 = extract<23:16>(v12870)
  t1167 = extract<15:8>(v12870)
  t1168 = extract<63:56>(v12967)
  t1169 = extract<55:48>(v12967)
  t1170 = extract<47:40>(v12967)
  t1171 = extract<39:32>(v12967)
  t1172 = extract<31:24>(v12967)
  t1173 = extract<23:16>(v12967)
  t1174 = extract<15:8>(v12967)
  t1175 = extract<63:56>(v21494)
  t1176 = extract<55:48>(v21494)
  t1177 = extract<47:40>(v21494)
  t1178 = extract<39:32>(v21494)
  t1179 = extract<31:24>(v21494)
  t1180 = extract<23:16>(v21494)
  t1181 = extract<15:8>(v21494)
  t1182 = extract<63:56>(v12868)
  t1183 = extract<55:48>(v12868)
  t1184 = extract<47:40>(v12868)
  t1185 = extract<39:32>(v12868)
  t1186 = extract<31:24>(v12868)
  t1187 = extract<23:16>(v12868)
  t1188 = extract<15:8>(v12868)
  t1189 = extract<63:56>(v12951)
  t1190 = extract<55:48>(v12951)
  t1191 = extract<47:40>(v12951)
  t1192 = extract<39:32>(v12951)
  t1193 = extract<31:24>(v12951)
  t1194 = extract<23:16>(v12951)
  t1195 = extract<15:8>(v12951)
  t1196 = extract<63:56>(v21496)
  t1197 = extract<55:48>(v21496)
  t1198 = extract<47:40>(v21496)
  t1199 = extract<39:32>(v21496)
  t1200 = extract<31:24>(v21496)
  t1201 = extract<23:16>(v21496)
  t1202 = extract<15:8>(v21496)
  t1203 = extract<63:56>(v12944)
  t1204 = extract<55:48>(v12944)
  t1205 = extract<47:40>(v12944)
  t1206 = extract<39:32>(v12944)
  t1207 = extract<31:24>(v12944)
  t1208 = extract<23:16>(v12944)
  t1209 = extract<15:8>(v12944)
  t1210 = extract<63:56>((v12870 + 0x1))
  t1211 = extract<55:48>((v12870 + 0x1))
  t1212 = extract<47:40>((v12870 + 0x1))
  t1213 = extract<39:32>((v12870 + 0x1))
  t1214 = extract<31:24>((v12870 + 0x1))
  t1215 = extract<23:16>((v12870 + 0x1))
  t1216 = extract<15:8>((v12870 + 0x1))
  t1217 = extract<63:56>((v12967 - 0x1))
  t1218 = extract<55:48>((v12967 - 0x1))
  t1219 = extract<47:40>((v12967 - 0x1))
  t1220 = extract<39:32>((v12967 - 0x1))
  t1221 = extract<31:24>((v12967 - 0x1))
  t1222 = extract<23:16>((v12967 - 0x1))
  t1223 = extract<15:8>((v12967 - 0x1))
  t1224 = (v12967 - 0x1)
  t1225 = extract<63:56>(((v12870 + 0x1) + 0x1))
  t1226 = extract<55:48>(((v12870 + 0x1) + 0x1))
  t1227 = extract<47:40>(((v12870 + 0x1) + 0x1))
  t1228 = extract<39:32>(((v12870 + 0x1) + 0x1))
  t1229 = extract<31:24>(((v12870 + 0x1) + 0x1))
  t1230 = extract<23:16>(((v12870 + 0x1) + 0x1))
  t1231 = extract<15:8>(((v12870 + 0x1) + 0x1))
  t1232 = ((v12870 + 0x1) + 0x1)
  t1233 = extract<63:56>(((v12967 - 0x1) - 0x1))
  t1234 = extract<55:48>(((v12967 - 0x1) - 0x1))
  t1235 = extract<47:40>(((v12967 - 0x1) - 0x1))
  t1236 = extract<39:32>(((v12967 - 0x1) - 0x1))
  t1237 = extract<31:24>(((v12967 - 0x1) - 0x1))
  t1238 = extract<23:16>(((v12967 - 0x1) - 0x1))
  t1239 = extract<15:8>(((v12967 - 0x1) - 0x1))
  t1240 = ((v12967 - 0x1) - 0x1)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a506c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18089efe0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18089efef: mov rdi, rax
    rdi = v2803;

    // 0x18089eff2: mov r10, rax
    r10 = v2803;

    // 0x18089eff5: xor rdi, rdx
    rdi = t1;

    // 0x18089eff8: imul rdi, rdx
    rdi = t2;

    // 0x18089effc: mov rcx, rdi
    rcx = v2818;

    // 0x18089efff: shr rcx, 0x3c
    rcx = t3;

    // 0x18089f003: mov rsi, rdi
    rsi = v2818;

    // 0x18089f006: shr rsi, 0x20
    rsi = t4;

    // 0x18089f00a: shr rsi, cl
    rsi = t5;

    // 0x18089f017: mov r9, rax
    r9 = v2803;

    // 0x18089f01a: xor r9, r8
    r9 = t6;

    // 0x18089f01d: imul r9, r8
    r9 = t7;

    // 0x18089f021: mov rcx, r9
    rcx = v2858;

    // 0x18089f024: shr rcx, 0x3c
    rcx = t8;

    // 0x18089f028: mov rax, r9
    rax = v2858;

    // 0x18089f02b: shr rax, 0x20
    rax = t9;

    // 0x18089f02f: shr rax, cl
    rax = t10;

    // 0x18089f032: xor rsi, rdi
    rsi = t11;

    // 0x18089f035: imul rsi, rdx
    rsi = t12;

    // 0x18089f039: xor rax, r9
    rax = t13;

    // 0x18089f03c: imul rax, r8
    rax = t14;

    // 0x18089f040: xor rsi, rax
    rsi = t15;

    // 0x18089f04d: add rdx, rsi
    rdx = t16;

    // 0x18089f05a: mov rdi, r10
    rdi = v2809;

    // 0x18089f05d: xor rdi, rsi
    rdi = t17;

    // 0x18089f060: imul rdi, rsi
    rdi = t18;

    // 0x18089f064: mov rcx, rdi
    rcx = v2937;

    // 0x18089f067: shr rcx, 0x3c
    rcx = t19;

    // 0x18089f06b: mov r8, rdi
    r8 = v2937;

    // 0x18089f06e: shr r8, 0x20
    r8 = t20;

    // 0x18089f072: shr r8, cl
    r8 = t21;

    // 0x18089f075: xor r8, rdi
    r8 = t22;

    // 0x18089f078: imul r8, rsi
    r8 = t23;

    // 0x18089f07c: xor r8, rax
    r8 = t24;

    // 0x18089f089: xor rdi, r8
    rdi = t25;

    // 0x18089f096: mov r8, r10
    r8 = v2809;

    // 0x18089f09e: xor r8, rsi
    r8 = t26;

    // 0x18089f0a1: imul r8, rsi
    r8 = t27;

    // 0x18089f0a5: mov rcx, r8
    rcx = v3015;

    // 0x18089f0a8: shr rcx, 0x3c
    rcx = t28;

    // 0x18089f0ac: mov r9, r8
    r9 = v3015;

    // 0x18089f0af: shr r9, 0x20
    r9 = t29;

    // 0x18089f0b3: shr r9, cl
    r9 = t30;

    // 0x18089f0b6: xor r9, r8
    r9 = t31;

    // 0x18089f0b9: imul r9, rsi
    r9 = t32;

    // 0x18089f0bd: xor r9, rax
    r9 = t33;

    // 0x18089f0ca: xor rcx, r9
    rcx = t34;

    // 0x18089f0cf: or rcx, rdi
    rcx = t35;

    // 0x18089f0d2: sete sil
    rsi = t36;

    // 0x18089f0e0: mov r8, r10
    r8 = v2809;

    // 0x18089f0e3: xor r8, rdi
    r8 = t37;

    // 0x18089f0e6: imul r8, rdi
    r8 = t38;

    // 0x18089f0ea: mov rcx, r8
    rcx = v3098;

    // 0x18089f0ed: shr rcx, 0x3c
    rcx = t39;

    // 0x18089f0f1: mov r9, r8
    r9 = v3098;

    // 0x18089f0f4: shr r9, 0x20
    r9 = t40;

    // 0x18089f0f8: shr r9, cl
    r9 = t41;

    // 0x18089f0fb: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x18089f103: xor r9, r8
    r9 = t42;

    // 0x18089f106: imul r9, rdi
    r9 = t43;

    // 0x18089f10a: xor r9, rax
    r9 = t44;

    // 0x18089f11c: sete al
    rax = t45;

    // 0x18089f11f: and eax, esi
    rax = t46;

    // 0x18089f121: imul rax, rdx
    rax = t47;

    // 0x18089f131: mov rdx, r10
    rdx = v3127;

    // 0x18089f13b: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x18089f142: mov r15, r10
    r15 = v3127;

    // 0x18089f14d: mov r14, rcx
    r14 = v3205;

    // 0x18089f152: mov rbx, rdx
    rbx = v3216;

    // 0x18089f164: sub rdx, rax
    rdx = t48;

    // 0x18089f171: mov r9, r8
    r9 = v3199;

    // 0x18089f174: mov r11, r8
    r11 = v3199;

    // 0x18089f177: xor r9, rdi
    r9 = t49;

    // 0x18089f17a: imul r9, rdi
    r9 = t50;

    // 0x18089f17e: mov rcx, r9
    rcx = v3259;

    // 0x18089f181: shr rcx, 0x3c
    rcx = t51;

    // 0x18089f185: mov r8, r9
    r8 = v3259;

    // 0x18089f188: shr r8, 0x20
    r8 = t52;

    // 0x18089f18c: shr r8, cl
    r8 = t53;

    // 0x18089f18f: add rdx, 0x59ce6
    rdx = t54;

    // 0x18089f196: xor r8, r9
    r8 = t55;

    // 0x18089f199: imul r8, rdi
    r8 = t56;

    // 0x18089f1a7: mov r10, r11
    r10 = v3250;

    // 0x18089f1aa: xor r10, r9
    r10 = t57;

    // 0x18089f1ad: imul r10, r9
    r10 = t58;

    // 0x18089f1b1: mov rcx, r10
    rcx = v3318;

    // 0x18089f1b4: shr rcx, 0x3c
    rcx = t59;

    // 0x18089f1b8: mov rdi, r10
    rdi = v3318;

    // 0x18089f1bb: shr rdi, 0x20
    rdi = t60;

    // 0x18089f1bf: shr rdi, cl
    rdi = t61;

    // 0x18089f1c2: xor rdi, r10
    rdi = t62;

    // 0x18089f1c5: imul rdi, r9
    rdi = t63;

    // 0x18089f1c9: xor r8, rdi
    r8 = t64;

    // 0x18089f1d6: xor r9, r8
    r9 = t65;

    // 0x18089f1e3: mov r10, r11
    r10 = v3250;

    // 0x18089f1e6: mov r13, r11
    r13 = v3250;

    // 0x18089f1e9: xor r10, r8
    r10 = t66;

    // 0x18089f1ec: imul r10, r8
    r10 = t67;

    // 0x18089f1f0: mov rcx, r10
    rcx = v3387;

    // 0x18089f1f3: shr rcx, 0x3c
    rcx = t68;

    // 0x18089f1f7: mov r11, r10
    r11 = v3387;

    // 0x18089f1fa: shr r11, 0x20
    r11 = t69;

    // 0x18089f1fe: shr r11, cl
    r11 = t70;

    // 0x18089f201: imul rdx, rbx
    rdx = v3288;

    // 0x18089f205: xor r11, r10
    r11 = t71;

    // 0x18089f208: imul r11, r8
    r11 = t72;

    // 0x18089f20c: xor r11, rdi
    r11 = t73;

    // 0x18089f219: xor r8, r11
    r8 = t74;

    // 0x18089f21c: or r8, r9
    r8 = t75;

    // 0x18089f229: mov r10, r13
    r10 = v3378;

    // 0x18089f231: xor r10, r9
    r10 = t76;

    // 0x18089f234: imul r10, r9
    r10 = t77;

    // 0x18089f238: mov rcx, r10
    rcx = v3476;

    // 0x18089f23b: shr rcx, 0x3c
    rcx = t78;

    // 0x18089f23f: mov r11, r10
    r11 = v3476;

    // 0x18089f242: shr r11, 0x20
    r11 = t79;

    // 0x18089f246: shr r11, cl
    r11 = t80;

    // 0x18089f249: xor r11, r10
    r11 = t81;

    // 0x18089f24c: imul r11, r9
    r11 = t82;

    // 0x18089f250: xor r11, rdi
    r11 = t83;

    // 0x18089f25d: xor rcx, r11
    rcx = t84;

    // 0x18089f260: or rcx, r8
    rcx = t85;

    // 0x18089f268: sete cl
    rcx = t86;

    // 0x18089f26b: and ecx, esi
    rcx = t87;

    // 0x18089f26d: mov r11, rcx
    r11 = v3544;

    // 0x18089f27f: mov r9, r13
    r9 = v3378;

    // 0x18089f282: xor r9, r8
    r9 = t88;

    // 0x18089f285: imul r9, r8
    r9 = t89;

    // 0x18089f289: mov rcx, r9
    rcx = v3575;

    // 0x18089f28c: shr rcx, 0x3c
    rcx = t90;

    // 0x18089f290: mov r10, r9
    r10 = v3575;

    // 0x18089f293: shr r10, 0x20
    r10 = t91;

    // 0x18089f297: shr r10, cl
    r10 = t92;

    // 0x18089f29a: mov r13, r12
    r13 = v2673;

    // 0x18089f29d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18089f2a5: xor r10, r9
    r10 = t93;

    // 0x18089f2a8: imul r10, r8
    r10 = t94;

    // 0x18089f2ac: xor r10, rdi
    r10 = t95;

    // 0x18089f2b4: add rdx, rax
    rdx = t96;

    // 0x18089f2b7: mov rax, r10
    rax = v3619;

    // 0x18089f2ba: sub rax, rdx
    rax = t97;

    // 0x18089f2c7: add r12, rax
    r12 = t98;

    // 0x18089f2ca: imul r12, r11
    r12 = t99;

    // 0x18089f2e0: add r12, rdx
    r12 = t100;

    // 0x18089f2ed: mov r9, rsi
    r9 = v3606;

    // 0x18089f2f0: xor r9, r8
    r9 = v3696;

    // 0x18089f2f7: mov rcx, r9
    rcx = v3707;

    // 0x18089f2fe: mov rdi, r9
    rdi = v3707;

    // 0x18089f312: mov rbx, rsi
    rbx = v3606;

    // 0x18089f315: xor rbx, r11
    rbx = v3736;

    // 0x18089f31c: mov rcx, rbx
    rcx = v3747;

    // 0x18089f323: mov rdx, rbx
    rdx = v3747;

    // 0x18089f355: mov r9, rsi
    r9 = v3606;

    // 0x18089f358: xor r9, rdi
    r9 = v3814;

    // 0x18089f35f: mov rcx, r9
    rcx = v3825;

    // 0x18089f366: mov r11, r9
    r11 = v3825;

    // 0x18089f394: xor rsi, r8
    rsi = v3888;

    // 0x18089f39b: mov rcx, rsi
    rcx = v3897;

    // 0x18089f3a2: mov r9, rsi
    r9 = v3897;

    // 0x18089f3b3: mov r10, qword ptr [r13 + 0x198]
    r10 = v2729;

    // 0x18089f3ba: mov rbx, r13
    rbx = v3604;

    // 0x18089f3e4: sub rbp, r12
    rbp = t101;

    // 0x18089f3fb: mov r9, r10
    r9 = v3937;

    // 0x18089f405: mov rcx, r9
    rcx = v4020;

    // 0x18089f40c: mov r8, r9
    r8 = v4020;

    // 0x18089f420: mov r14, r10
    r14 = v3937;

    // 0x18089f42a: mov rcx, r14
    rcx = v4060;

    // 0x18089f431: mov rsi, r14
    rsi = v4060;

    // 0x18089f463: mov r9, r10
    r9 = v3937;

    // 0x18089f46d: mov rcx, r9
    rcx = v4138;

    // 0x18089f474: mov r11, r9
    r11 = v4138;

    // 0x18089f47b: shr r11, cl
    r11 = v4153;

    // 0x18089f49f: mov r11, r10
    r11 = v3937;

    // 0x18089f4a9: mov rcx, r11
    rcx = v4205;

    // 0x18089f4b0: mov r14, r11
    r14 = v4205;

    // 0x18089f4e1: mov r8, rcx
    r8 = v4286;

    // 0x18089f4f3: mov rdx, r10
    rdx = v3937;

    // 0x18089f4fd: mov rcx, rdx
    rcx = v4317;

    // 0x18089f504: mov rdi, rdx
    rdi = v4317;

    // 0x18089f518: sub rdi, r12
    rdi = t102;

    // 0x18089f51f: sub rdi, rbp
    rdi = v4364;

    // 0x18089f52c: add r13, rdi
    r13 = t103;

    // 0x18089f545: mov rax, qword ptr [rbx + 0x38]
    rax = v2050;

    // 0x18089f556: mov rsi, rax
    rsi = v4426;

    // 0x18089f559: xor rsi, rdx
    rsi = t104;

    // 0x18089f55c: imul rsi, rdx
    rsi = t105;

    // 0x18089f560: mov rcx, rsi
    rcx = v4441;

    // 0x18089f563: shr rcx, 0x3c
    rcx = t106;

    // 0x18089f567: mov rdi, rsi
    rdi = v4441;

    // 0x18089f56a: shr rdi, 0x20
    rdi = t107;

    // 0x18089f56e: shr rdi, cl
    rdi = t108;

    // 0x18089f571: xor rdi, rsi
    rdi = t109;

    // 0x18089f574: imul rdi, rdx
    rdi = t110;

    // 0x18089f582: mov r8, rax
    r8 = v4426;

    // 0x18089f585: xor r8, rdx
    r8 = t111;

    // 0x18089f588: imul r8, rdx
    r8 = t112;

    // 0x18089f58c: mov rcx, r8
    rcx = v4492;

    // 0x18089f58f: shr rcx, 0x3c
    rcx = t113;

    // 0x18089f593: mov rsi, r8
    rsi = v4492;

    // 0x18089f596: shr rsi, 0x20
    rsi = t114;

    // 0x18089f59a: shr rsi, cl
    rsi = t115;

    // 0x18089f59d: xor rsi, r8
    rsi = t116;

    // 0x18089f5a0: imul rsi, rdx
    rsi = t117;

    // 0x18089f5a4: xor rdi, rsi
    rdi = t118;

    // 0x18089f5b1: xor rdx, rdi
    rdx = t119;

    // 0x18089f5be: mov r8, rax
    r8 = v4426;

    // 0x18089f5c1: xor r8, rdi
    r8 = t120;

    // 0x18089f5c4: imul r8, rdi
    r8 = t121;

    // 0x18089f5c8: mov rcx, r8
    rcx = v4559;

    // 0x18089f5cb: shr rcx, 0x3c
    rcx = t122;

    // 0x18089f5cf: mov r9, r8
    r9 = v4559;

    // 0x18089f5d2: shr r9, 0x20
    r9 = t123;

    // 0x18089f5d6: shr r9, cl
    r9 = t124;

    // 0x18089f5d9: xor r9, r8
    r9 = t125;

    // 0x18089f5dc: imul r9, rdi
    r9 = t126;

    // 0x18089f5e0: xor r9, rsi
    r9 = t127;

    // 0x18089f5ed: xor rcx, r9
    rcx = t128;

    // 0x18089f5f6: mov rdi, rbp
    rdi = v3996;

    // 0x18089f5f9: add rdi, r13
    rdi = v4401;

    // 0x18089f5fc: add rdi, r12
    rdi = v3688;

    // 0x18089f609: sub r8, rdi
    r8 = t129;

    // 0x18089f614: or rcx, rdx
    rcx = t130;

    // 0x18089f617: sete dl
    rdx = t131;

    // 0x18089f629: mov r14, rax
    r14 = v4426;

    // 0x18089f62c: xor r14, r11
    r14 = t132;

    // 0x18089f62f: imul r14, r11
    r14 = t133;

    // 0x18089f633: mov rcx, r14
    rcx = v4689;

    // 0x18089f636: shr rcx, 0x3c
    rcx = t134;

    // 0x18089f63a: mov r15, r14
    r15 = v4689;

    // 0x18089f63d: shr r15, 0x20
    r15 = t135;

    // 0x18089f641: shr r15, cl
    r15 = t136;

    // 0x18089f644: xor r15, r14
    r15 = t137;

    // 0x18089f647: imul r15, r11
    r15 = t138;

    // 0x18089f64b: and dl, bl
    rdx = t139;

    // 0x18089f64d: xor r15, rsi
    r15 = t140;

    // 0x18089f660: sete r9b
    r9 = t141;

    // 0x18089f66e: mov r14, rax
    r14 = v4426;

    // 0x18089f671: xor r14, r11
    r14 = t142;

    // 0x18089f674: imul r14, r11
    r14 = t143;

    // 0x18089f678: mov rcx, r14
    rcx = v4773;

    // 0x18089f67b: shr rcx, 0x3c
    rcx = t144;

    // 0x18089f67f: mov rax, r14
    rax = v4773;

    // 0x18089f682: shr rax, 0x20
    rax = t145;

    // 0x18089f686: shr rax, cl
    rax = t146;

    // 0x18089f68f: xor rax, r14
    rax = t147;

    // 0x18089f692: imul rax, r11
    rax = t148;

    // 0x18089f696: xor rax, rsi
    rax = t149;

    // 0x18089f6a3: add rcx, rax
    rcx = t150;

    // 0x18089f6ab: sub rax, r12
    rax = t151;

    // 0x18089f6ae: sub rax, qword ptr [rsp]
    rax = v4850;

    // 0x18089f6b2: sub rax, r13
    rax = v4858;

    // 0x18089f6b5: sub rax, r8
    rax = v4866;

    // 0x18089f6c2: add rcx, rax
    rcx = t152;

    // 0x18089f6c5: mov r11, qword ptr [rsp + 0x58]
    r11 = v3604;

    // 0x18089f6ca: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x18089f6d2: add rdi, rax
    rdi = t153;

    // 0x18089f6d5: add rdi, r8
    rdi = v4907;

    // 0x18089f6e2: add rax, rdi
    rax = t154;

    // 0x18089f6e9: add rax, rcx
    rax = v4925;

    // 0x18089f6fa: mov rdx, r10
    rdx = v3937;

    // 0x18089f704: mov rcx, rdx
    rcx = v4967;

    // 0x18089f70b: mov rsi, rdx
    rsi = v4967;

    // 0x18089f71c: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x18089f723: mov rax, rcx
    rax = v5007;

    // 0x18089f726: mov r8, rcx
    r8 = v5007;

    // 0x18089f729: sub rcx, r10
    rcx = t155;

    // 0x18089f72c: mov r15, r10
    r15 = v3937;

    // 0x18089f72f: mov rdx, r9
    rdx = v4804;

    // 0x18089f737: mov rdi, r9
    rdi = v4804;

    // 0x18089f73a: mov r9, rbp
    r9 = v4652;

    // 0x18089f73d: or rdi, rbp
    rdi = v4652;

    // 0x18089f740: mov r13, rdi
    r13 = v5040;

    // 0x18089f743: mov r10, qword ptr [rsp + 0x18]
    r10 = v3544;

    // 0x18089f748: or r10, qword ptr [rsp + 0x20]
    r10 = t156;

    // 0x18089f74d: mov rbp, qword ptr [rsp + 0x60]
    rbp = v3952;

    // 0x18089f752: or r9, rbp
    r9 = v5058;

    // 0x18089f755: or r9, rdx
    r9 = v5023;

    // 0x18089f758: or r9, r10
    r9 = v5051;

    // 0x18089f75b: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4286;

    // 0x18089f760: or r9, rdi
    r9 = v5074;

    // 0x18089f763: imul r9, rcx
    r9 = t157;

    // 0x18089f767: add r9, r15
    r9 = t158;

    // 0x18089f780: mov rcx, r15
    rcx = v5122;

    // 0x18089f787: mov rbx, r15
    rbx = v5122;

    // 0x18089f7a5: mov r14, qword ptr [rsp + 0x50]
    r14 = v3203;

    // 0x18089f7ad: mov rcx, qword ptr [rsp + 8]
    rcx = v3378;

    // 0x18089f7b2: sub rax, rcx
    rax = t159;

    // 0x18089f7b5: lea r15, [rax + rdx]
    r15 = t160;

    // 0x18089f7c3: add r15, rsi
    r15 = t161;

    // 0x18089f7d7: sub rax, r15
    rax = v5182;

    // 0x18089f7e4: add rax, rsi
    rax = t162;

    // 0x18089f7e7: add rax, r12
    rax = t163;

    // 0x18089f7ee: add rax, r15
    rax = v5202;

    // 0x18089f7f1: add rcx, rax
    rcx = v5180;

    // 0x18089f7f7: mov r9, r13
    r9 = v5047;

    // 0x18089f7fe: add rax, rcx
    rax = v5253;

    // 0x18089f801: mov r15, r11
    r15 = v4892;

    // 0x18089f804: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2234;

    // 0x18089f80d: mov r13, qword ptr [r11 + 0x80]
    r13 = v2049;

    // 0x18089f814: mov rcx, qword ptr [rsp]
    rcx = v4937;

    // 0x18089f82c: mov r11, qword ptr [rsp + 0x48]
    r11 = v4426;

    // 0x18089f831: sub rax, r11
    rax = t164;

    // 0x18089f83e: add rdi, rax
    rdi = t165;

    // 0x18089f841: imul rdi, r10
    rdi = t166;

    // 0x18089f852: add r11, rdi
    r11 = t167;

    // 0x18089f855: sub rsi, r11
    rsi = t168;

    // 0x18089f862: add rax, rsi
    rax = t169;

    // 0x18089f876: add r11, rax
    r11 = v5366;

    // 0x18089f879: sub rsi, r11
    rsi = t170;

    // 0x18089f886: add rcx, rsi
    rcx = t171;

    // 0x18089f889: add rax, rdi
    rax = v5353;

    // 0x18089f88c: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4286;

    // 0x18089f895: add rax, rcx
    rax = v5431;

    // 0x18089f898: add rcx, r11
    rcx = v5405;

    // 0x18089f89b: neg rax
    rax = t172;

    // 0x18089f8a2: add rcx, rax
    rcx = v5453;

    // 0x18089f8b6: mov rsi, qword ptr [rsp + 0x70]
    rsi = v2809;

    // 0x18089f8bb: sub r8, rsi
    r8 = t173;

    // 0x18089f8be: add rax, r8
    rax = t174;

    // 0x18089f8cb: add rcx, rax
    rcx = t175;

    // 0x18089f8ce: imul rcx, r10
    rcx = t176;

    // 0x18089f8d2: mov r11, r10
    r11 = v5051;

    // 0x18089f8d5: add rdx, r8
    rdx = t177;

    // 0x18089f8d8: sub rdx, rcx
    rdx = t178;

    // 0x18089f8e5: add rdx, rax
    rdx = t179;

    // 0x18089f8e8: add r8, r12
    r8 = t180;

    // 0x18089f8ef: sub r8, rcx
    r8 = t181;

    // 0x18089f8f2: sub r8, rdx
    r8 = v5573;

    // 0x18089f8ff: add r8, rax
    r8 = t182;

    // 0x18089f902: add rdx, rcx
    rdx = v5529;

    // 0x18089f909: mov r10, rdi
    r10 = v5439;

    // 0x18089f90c: add rdx, r8
    rdx = v5599;

    // 0x18089f90f: mov rax, rsi
    rax = v5501;

    // 0x18089f912: add rax, rdx
    rax = t183;

    // 0x18089f915: neg rdx
    rdx = t184;

    // 0x18089f91c: add rdx, rax
    rdx = v5623;

    // 0x18089f930: sub rax, r13
    rax = t185;

    // 0x18089f93d: add rcx, rax
    rcx = t186;

    // 0x18089f940: imul rcx, r11
    rcx = t187;

    // 0x18089f951: add r13, rcx
    r13 = t188;

    // 0x18089f954: sub rax, r13
    rax = t189;

    // 0x18089f961: add rdx, rax
    rdx = t190;

    // 0x18089f975: add r13, rdx
    r13 = v5702;

    // 0x18089f978: sub rax, r13
    rax = t191;

    // 0x18089f985: add rsi, rax
    rsi = t192;

    // 0x18089f988: add rdx, rcx
    rdx = v5689;

    // 0x18089f98f: add rdx, rsi
    rdx = v5767;

    // 0x18089f992: add rsi, r13
    rsi = v5741;

    // 0x18089f995: neg rdx
    rdx = t193;

    // 0x18089f99c: add rsi, rdx
    rsi = v5787;

    // 0x18089f9a6: mov rax, qword ptr [rsp + 0x28]
    rax = v5094;

    // 0x18089f9bf: mov rcx, qword ptr [rsp + 0x68]
    rcx = v3619;

    // 0x18089f9c4: mov rsi, qword ptr [rsp + 0x38]
    rsi = v4894;

    // 0x18089f9c9: add rcx, rsi
    rcx = t194;

    // 0x18089f9cc: sub rax, rcx
    rax = t195;

    // 0x18089f9cf: mov rdx, rcx
    rdx = v5852;

    // 0x18089f9dc: add rcx, rax
    rcx = t196;

    // 0x18089f9e9: add rax, rdx
    rax = t197;

    // 0x18089f9f0: mov r8, r9
    r8 = v5269;

    // 0x18089f9f3: add rax, rcx
    rax = v5882;

    // 0x18089f9fd: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4831;

    // 0x18089fa08: mov r9, qword ptr [rsp + 8]
    r9 = v5285;

    // 0x18089fa1d: add rax, rcx
    rax = v5933;

    // 0x18089fa31: mov rsi, qword ptr [rsp + 0x20]
    rsi = v3216;

    // 0x18089fa36: imul rax, rsi
    rax = v5960;

    // 0x18089fa44: imul rsi, rcx
    rsi = v5968;

    // 0x18089fa55: imul rcx, qword ptr [rsp + 0x18]
    rcx = t198;

    // 0x18089fa5b: or r10, rbp
    r10 = v5058;

    // 0x18089fa5e: sub rsi, rcx
    rsi = t199;

    // 0x18089fa6b: add rdx, rsi
    rdx = t200;

    // 0x18089fa72: sub rsi, rdx
    rsi = v5995;

    // 0x18089fa75: mov rdi, rsi
    rdi = v6017;

    // 0x18089fa82: add rsi, rdi
    rsi = t201;

    // 0x18089fa8c: add rax, rcx
    rax = t202;

    // 0x18089fa8f: add rax, rdx
    rax = v6049;

    // 0x18089fa92: add rax, rsi
    rax = v6057;

    // 0x18089fa9f: add rcx, rax
    rcx = t203;

    // 0x18089faa2: add rcx, qword ptr [rsp]
    rcx = t204;

    // 0x18089faa6: mov r12, r15
    r12 = v5283;

    // 0x18089faad: pop rbp
    rbp = v2057;

    // 0x180401489: mov rsp, r12
    rsp = v6091;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5275;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5473;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5643;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5807;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5826;

    // 0x18022df7d: mov r9d, edx
    r9 = t205;

    // 0x18039013d: pop rax
    rax = t206;

    // 0x180390143: pop rax
    rax = v6232;

    // 0x18039025e: pop rbx
    rbx = v6153;

    // 0x18039025f: pop rax
    rax = v6314;

    // 0x1803901b4: pop rax
    rax = v6441;

    // 0x180e630fc: mov rax, qword ptr [r12]
    rax = v6868;

    // 0x180f1d50d: mov rbp, rsp
    rbp = v6961;

    // 0x180f1d51e: mov rax, qword ptr [r12]
    rax = v6901;

    // 0x180f1d529: mov rax, qword ptr [r12 + 8]
    rax = v6119;

    // 0x180f1d535: mov r10, qword ptr [r12 + 0x198]
    r10 = v6922;

    // 0x180f1d55c: mov rdx, rcx
    rdx = v7048;

    // 0x180f1d563: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v6589;

    // 0x180f1d59d: mov rcx, rdx
    rcx = v7118;

    // 0x180f1d5a3: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d5b9: imul r8, rax
    r8 = v7142;

    // 0x180f1d5c3: mov r8, r12
    r8 = v6864;

    // 0x180f1d5c6: mov r11, qword ptr [r12 + 0x38]
    r11 = v6125;

    // 0x180f1d5cf: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6425;

    // 0x180f1d5db: mov rdi, qword ptr [r12 + 0x78]
    rdi = v6133;

    // 0x180f1d5e7: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6135;

    // 0x180f1d5f3: mov r13, qword ptr [r12 + 0xa0]
    r13 = v6141;

    // 0x180f1d602: mov r12, qword ptr [r12 + 0xb8]
    r12 = v6145;

    // 0x180f1d611: mov rdi, qword ptr [r8 + 0xc8]
    rdi = v6206;

    // 0x180f1d61f: mov r15, qword ptr [r8 + 0xf0]
    r15 = v6438;

    // 0x180f1d62d: mov r14, qword ptr [r8 + 0xf8]
    r14 = v6155;

    // 0x180f1d63b: mov r9, qword ptr [r8 + 0x120]
    r9 = v6161;

    // 0x180f1d642: mov rdi, qword ptr [r8 + 0x170]
    rdi = v6602;

    // 0x180f1d650: mov r8, qword ptr [r8 + 0x178]
    r8 = v6175;

    // 0x180f1d676: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d689: imul r8, rax
    r8 = v7353;

    // 0x180f1d6ae: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d6c1: imul r8, rax
    r8 = v7415;

    // 0x180f1d6e6: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d6f9: imul r8, rax
    r8 = v7477;

    // 0x180f1d71e: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d731: imul r8, rax
    r8 = v7539;

    // 0x180f1d749: mov r12, r9
    r12 = v7291;

    // 0x180f1d760: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d773: imul r8, rax
    r8 = v7614;

    // 0x180f1d787: mov r8, qword ptr [rbp - 0x90]
    r8 = v7007;

    // 0x180f1d79f: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d7b2: imul r8, rax
    r8 = v7678;

    // 0x180f1d7d7: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d801: imul r8, rax
    r8 = v7740;

    // 0x180f1d816: mov rdi, rcx
    rdi = v7122;

    // 0x180f1d853: imul r8, rax
    r8 = v7813;

    // 0x180f1d86f: mov r8, rdx
    r8 = v7118;

    // 0x180f1d882: imul r9, rax
    r9 = v7902;

    // 0x180f1d8a4: mov rdi, rbx
    rdi = v7063;

    // 0x180f1d8ca: mov r14, qword ptr [rbp - 0x10]
    r14 = v7082;

    // 0x180f1d8ce: imul rax, r14
    rax = v7964;

    // 0x180f1d903: mov r11, qword ptr [rbp - 0x78]
    r11 = v7306;

    // 0x180f1d907: add r8, r11
    r8 = t207;

    // 0x180f1d90a: sub r8, rsi
    r8 = t208;

    // 0x180f1d917: add r9, r8
    r9 = t209;

    // 0x180f1d91a: mov r13, qword ptr [rbp - 0x18]
    r13 = v7048;

    // 0x180f1d91e: imul r9, r13
    r9 = v8062;

    // 0x180f1d92f: add r8, r9
    r8 = t210;

    // 0x180f1d935: imul rdi, r13
    rdi = v8005;

    // 0x180f1d973: add r8, r11
    r8 = t211;

    // 0x180f1d976: sub rdx, r8
    rdx = t212;

    // 0x180f1d983: add rdi, rdx
    rdi = t213;

    // 0x180f1d986: imul rdi, rax
    rdi = v8193;

    // 0x180f1d997: mov r9, rbx
    r9 = v7063;

    // 0x180f1d99a: sub r9, r8
    r9 = t214;

    // 0x180f1d99d: add rdx, r9
    rdx = t215;

    // 0x180f1d9a0: sub rdx, rdi
    rdx = t216;

    // 0x180f1d9ad: add r11, rdx
    r11 = t217;

    // 0x180f1d9bd: add rdx, r9
    rdx = t218;

    // 0x180f1d9c0: imul r11, r14
    r11 = v8242;

    // 0x180f1d9c4: sub rdx, rdi
    rdx = t219;

    // 0x180f1d9c7: sub rdx, r11
    rdx = t220;

    // 0x180f1d9d4: add r9, rdx
    r9 = t221;

    // 0x180f1d9d7: add rdi, r8
    rdi = t222;

    // 0x180f1d9da: add rdi, r11
    rdi = t223;

    // 0x180f1d9dd: imul r9, r13
    r9 = v8289;

    // 0x180f1d9e1: add rdi, r9
    rdi = t224;

    // 0x180f1da39: imul r8, r14
    r8 = v8344;

    // 0x180f1da3d: xor r11, r12
    r11 = t225;

    // 0x180f1da47: mov rsi, r11
    rsi = v8405;

    // 0x180f1da4a: and rsi, r9
    rsi = t226;

    // 0x180f1da54: sub rsi, rdx
    rsi = t227;

    // 0x180f1da57: sub rsi, r8
    rsi = t228;

    // 0x180f1da64: add r9, rsi
    r9 = t229;

    // 0x180f1da77: imul r9, r13
    r9 = v8461;

    // 0x180f1da7b: add rdx, r9
    rdx = t230;

    // 0x180f1da99: mov rdx, rcx
    rdx = v7122;

    // 0x180f1daac: imul rsi, rax
    rsi = v8533;

    // 0x180f1dac7: mov rdx, rcx
    rdx = v7122;

    // 0x180f1dada: imul rsi, rax
    rsi = v8593;

    // 0x180f1daf1: mov rdx, rcx
    rdx = v7122;

    // 0x180f1db04: imul rsi, rax
    rsi = v8642;

    // 0x180f1db1f: mov rdx, rcx
    rdx = v7122;

    // 0x180f1db32: imul rsi, rax
    rsi = v8702;

    // 0x180f1db4d: mov rdx, rcx
    rdx = v7122;

    // 0x180f1db60: imul rsi, rax
    rsi = v8762;

    // 0x180f1db7b: mov rdx, rcx
    rdx = v7122;

    // 0x180f1db8e: imul rsi, rax
    rsi = v8822;

    // 0x180f1dbc0: imul rdx, rax
    rdx = v8891;

    // 0x180f1dbdb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7239;

    // 0x180f1dbe2: mov rsi, rdi
    rsi = v8932;

    // 0x180f1dbe5: xor rsi, rdx
    rsi = t231;

    // 0x180f1dbe8: imul rsi, rdx
    rsi = t232;

    // 0x180f1dbec: mov rcx, rsi
    rcx = v8943;

    // 0x180f1dbef: shr rcx, 0x3c
    rcx = t233;

    // 0x180f1dbf3: mov rbx, rsi
    rbx = v8943;

    // 0x180f1dbf6: shr rbx, 0x20
    rbx = t234;

    // 0x180f1dbfa: shr rbx, cl
    rbx = t235;

    // 0x180f1dbfd: xor rbx, rsi
    rbx = t236;

    // 0x180f1dc0a: mov r14, rdi
    r14 = v8932;

    // 0x180f1dc0d: xor r14, r9
    r14 = t237;

    // 0x180f1dc10: imul r14, r9
    r14 = t238;

    // 0x180f1dc14: mov rcx, r14
    rcx = v8990;

    // 0x180f1dc17: shr rcx, 0x3c
    rcx = t239;

    // 0x180f1dc1b: mov rsi, r14
    rsi = v8990;

    // 0x180f1dc1e: shr rsi, 0x20
    rsi = t240;

    // 0x180f1dc22: shr rsi, cl
    rsi = t241;

    // 0x180f1dc25: imul rbx, rdx
    rbx = t242;

    // 0x180f1dc29: xor rsi, r14
    rsi = t243;

    // 0x180f1dc2c: imul rsi, r9
    rsi = t244;

    // 0x180f1dc30: xor rbx, rsi
    rbx = t245;

    // 0x180f1dc3d: mov r14, rdi
    r14 = v8932;

    // 0x180f1dc40: xor r14, rdx
    r14 = t246;

    // 0x180f1dc43: imul r14, rdx
    r14 = t247;

    // 0x180f1dc47: mov rcx, r14
    rcx = v9052;

    // 0x180f1dc4a: shr rcx, 0x3c
    rcx = t248;

    // 0x180f1dc4e: mov r15, r14
    r15 = v9052;

    // 0x180f1dc51: shr r15, 0x20
    r15 = t249;

    // 0x180f1dc55: shr r15, cl
    r15 = t250;

    // 0x180f1dc62: add r9, rbx
    r9 = t251;

    // 0x180f1dc65: xor r15, r14
    r15 = t252;

    // 0x180f1dc68: imul r15, rdx
    r15 = t253;

    // 0x180f1dc6c: xor r15, rsi
    r15 = t254;

    // 0x180f1dc79: xor rbx, r15
    rbx = t255;

    // 0x180f1dc86: mov r14, rdi
    r14 = v8932;

    // 0x180f1dc89: xor r14, rdx
    r14 = t256;

    // 0x180f1dc8c: imul r14, rdx
    r14 = t257;

    // 0x180f1dc90: mov rcx, r14
    rcx = v9129;

    // 0x180f1dc93: shr rcx, 0x3c
    rcx = t258;

    // 0x180f1dc97: mov r15, r14
    r15 = v9129;

    // 0x180f1dc9a: shr r15, 0x20
    r15 = t259;

    // 0x180f1dc9e: shr r15, cl
    r15 = t260;

    // 0x180f1dca1: xor r15, r14
    r15 = t261;

    // 0x180f1dca4: imul r15, rdx
    r15 = t262;

    // 0x180f1dca8: xor r15, rsi
    r15 = t263;

    // 0x180f1dcb5: xor rcx, r15
    rcx = t264;

    // 0x180f1dcba: or rcx, rbx
    rcx = t265;

    // 0x180f1dcbd: sete dl
    rdx = t266;

    // 0x180f1dcca: mov r14, rdi
    r14 = v8932;

    // 0x180f1dccd: xor r14, rbx
    r14 = t267;

    // 0x180f1dcd0: imul r14, rbx
    r14 = t268;

    // 0x180f1dcd4: mov rcx, r14
    rcx = v9212;

    // 0x180f1dcd7: shr rcx, 0x3c
    rcx = t269;

    // 0x180f1dcdb: mov r15, r14
    r15 = v9212;

    // 0x180f1dcde: shr r15, 0x20
    r15 = t270;

    // 0x180f1dce2: shr r15, cl
    r15 = t271;

    // 0x180f1dce5: xor r15, r14
    r15 = t272;

    // 0x180f1dce8: imul r15, rbx
    r15 = t273;

    // 0x180f1dcec: xor r15, rsi
    r15 = t274;

    // 0x180f1dd01: sete cl
    rcx = t275;

    // 0x180f1dd04: and ecx, edx
    rcx = t276;

    // 0x180f1dd06: imul rcx, r9
    rcx = t277;

    // 0x180f1dd0a: mov rdi, rcx
    rdi = v9281;

    // 0x180f1dd17: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7293;

    // 0x180f1dd1e: mov rbx, r11
    rbx = v9289;

    // 0x180f1dd28: mov rcx, rbx
    rcx = v9300;

    // 0x180f1dd2f: mov r9, rbx
    r9 = v9300;

    // 0x180f1dd36: shr r9, cl
    r9 = v9315;

    // 0x180f1dd43: mov r15, r11
    r15 = v9289;

    // 0x180f1dd4d: mov rcx, r15
    rcx = v9340;

    // 0x180f1dd54: mov rsi, r15
    rsi = v9340;

    // 0x180f1dd86: mov rbx, r11
    rbx = v9289;

    // 0x180f1dd90: mov rcx, rbx
    rcx = v9418;

    // 0x180f1dd97: mov r14, rbx
    r14 = v9418;

    // 0x180f1ddc4: mov r12, r10
    r12 = v7020;

    // 0x180f1dddf: sub r9, rdi
    r9 = t278;

    // 0x180f1dde2: add r9, 0x4c6a0
    r9 = t279;

    // 0x180f1dde9: imul r9, r8
    r9 = v9530;

    // 0x180f1ddfd: mov r14, r11
    r14 = v9289;

    // 0x180f1de07: mov rcx, r14
    rcx = v9562;

    // 0x180f1de0e: mov r15, r14
    r15 = v9562;

    // 0x180f1de36: mov r8, rdx
    r8 = v9633;

    // 0x180f1de46: mov rbx, r11
    rbx = v9289;

    // 0x180f1de50: mov rcx, rbx
    rcx = v9650;

    // 0x180f1de57: mov r14, rbx
    r14 = v9650;

    // 0x180f1de72: add r9, rdi
    r9 = t280;

    // 0x180f1de75: sub r14, r9
    r14 = t281;

    // 0x180f1de82: add r10, r14
    r10 = t282;

    // 0x180f1de8f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7213;

    // 0x180f1de93: mov rbx, rdx
    rbx = v9743;

    // 0x180f1de96: xor rbx, rax
    rbx = t283;

    // 0x180f1de99: imul rbx, rax
    rbx = t284;

    // 0x180f1de9d: mov rcx, rbx
    rcx = v9754;

    // 0x180f1dea0: shr rcx, 0x3c
    rcx = t285;

    // 0x180f1dea4: mov rsi, rbx
    rsi = v9754;

    // 0x180f1dea7: shr rsi, 0x20
    rsi = t286;

    // 0x180f1deab: shr rsi, cl
    rsi = t287;

    // 0x180f1deb2: add r10, r9
    r10 = v9715;

    // 0x180f1deb5: xor rsi, rbx
    rsi = t288;

    // 0x180f1deb8: imul rsi, rax
    rsi = t289;

    // 0x180f1dec6: mov rbx, rdx
    rbx = v9743;

    // 0x180f1dec9: xor rbx, rax
    rbx = t290;

    // 0x180f1decc: imul rbx, rax
    rbx = t291;

    // 0x180f1ded0: mov rcx, rbx
    rcx = v9817;

    // 0x180f1ded3: shr rcx, 0x3c
    rcx = t292;

    // 0x180f1ded7: mov r9, rbx
    r9 = v9817;

    // 0x180f1deda: shr r9, 0x20
    r9 = t293;

    // 0x180f1dede: shr r9, cl
    r9 = t294;

    // 0x180f1dee1: xor r9, rbx
    r9 = t295;

    // 0x180f1dee4: imul r9, rax
    r9 = t296;

    // 0x180f1dee8: xor r9, rsi
    r9 = t297;

    // 0x180f1def5: mov r14, rdx
    r14 = v9743;

    // 0x180f1def8: mov rdi, rdx
    rdi = v9743;

    // 0x180f1defb: xor r14, rbx
    r14 = t298;

    // 0x180f1defe: imul r14, rbx
    r14 = t299;

    // 0x180f1df02: mov rcx, r14
    rcx = v9877;

    // 0x180f1df05: shr rcx, 0x3c
    rcx = t300;

    // 0x180f1df09: mov rax, r14
    rax = v9877;

    // 0x180f1df0c: shr rax, 0x20
    rax = t301;

    // 0x180f1df10: shr rax, cl
    rax = t302;

    // 0x180f1df1d: xor rcx, r9
    rcx = t303;

    // 0x180f1df20: mov rdx, rcx
    rdx = v9908;

    // 0x180f1df2a: xor rax, r14
    rax = t304;

    // 0x180f1df2d: imul rax, rbx
    rax = t305;

    // 0x180f1df31: xor rax, rsi
    rax = t306;

    // 0x180f1df3e: mov rbx, rdi
    rbx = v9868;

    // 0x180f1df41: mov r15, rdi
    r15 = v9868;

    // 0x180f1df44: xor rbx, r9
    rbx = t307;

    // 0x180f1df47: imul rbx, r9
    rbx = t308;

    // 0x180f1df4b: mov rcx, rbx
    rcx = v9959;

    // 0x180f1df4e: shr rcx, 0x3c
    rcx = t309;

    // 0x180f1df52: mov r14, rbx
    r14 = v9959;

    // 0x180f1df55: shr r14, 0x20
    r14 = t310;

    // 0x180f1df59: shr r14, cl
    r14 = t311;

    // 0x180f1df66: xor rcx, rax
    rcx = t312;

    // 0x180f1df69: mov rdi, rcx
    rdi = v9990;

    // 0x180f1df73: xor r14, rbx
    r14 = t313;

    // 0x180f1df76: imul r14, r9
    r14 = t314;

    // 0x180f1df7a: xor r14, rsi
    r14 = t315;

    // 0x180f1df87: xor rax, r14
    rax = t316;

    // 0x180f1df8a: mov r9, rax
    r9 = v10030;

    // 0x180f1df94: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7082;

    // 0x180f1df9d: mov rbx, r12
    rbx = v9489;

    // 0x180f1dfae: sub r8, r10
    r8 = t317;

    // 0x180f1dfbb: imul r8, rax
    r8 = v10076;

    // 0x180f1dfbf: mov rax, rdi
    rax = v9997;

    // 0x180f1dfc2: or rax, rdx
    rax = t318;

    // 0x180f1dfc5: or rax, r9
    rax = t319;

    // 0x180f1dfce: sete r14b
    r14 = t320;

    // 0x180f1dfd2: and r14d, ecx
    r14 = t321;

    // 0x180f1dfdf: mov r9, r15
    r9 = v9950;

    // 0x180f1dfe2: xor r9, rax
    r9 = t322;

    // 0x180f1dfe5: imul r9, rax
    r9 = t323;

    // 0x180f1dfe9: mov rcx, r9
    rcx = v10140;

    // 0x180f1dfec: shr rcx, 0x3c
    rcx = t324;

    // 0x180f1dff0: mov rdx, r9
    rdx = v10140;

    // 0x180f1dff3: shr rdx, 0x20
    rdx = t325;

    // 0x180f1dff7: shr rdx, cl
    rdx = t326;

    // 0x180f1dffa: xor rdx, r9
    rdx = t327;

    // 0x180f1dffd: imul rdx, rax
    rdx = t328;

    // 0x180f1e001: xor rdx, rsi
    rdx = t329;

    // 0x180f1e00b: mov rax, rdx
    rax = v10180;

    // 0x180f1e00e: sub rax, r10
    rax = t330;

    // 0x180f1e011: sub rax, r8
    rax = t331;

    // 0x180f1e01e: add rdi, rax
    rdi = t332;

    // 0x180f1e02b: mov r9, r11
    r9 = v9289;

    // 0x180f1e035: mov rcx, r9
    rcx = v10237;

    // 0x180f1e03c: mov r15, r9
    r15 = v10237;

    // 0x180f1e053: mov rax, r11
    rax = v9289;

    // 0x180f1e05d: mov rcx, rax
    rcx = v10284;

    // 0x180f1e064: mov r9, rax
    r9 = v10284;

    // 0x180f1e086: mov rdx, r11
    rdx = v9289;

    // 0x180f1e090: mov rcx, rdx
    rcx = v10346;

    // 0x180f1e097: mov r12, rdx
    r12 = v10346;

    // 0x180f1e0cc: imul rdi, r14
    rdi = t333;

    // 0x180f1e0d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7048;

    // 0x180f1e0d9: lea r9, [r8 + rdi]
    r9 = t334;

    // 0x180f1e0dd: add r9, r10
    r9 = t335;

    // 0x180f1e0ea: sub r12, r9
    r12 = t336;

    // 0x180f1e0f4: imul r12, rdx
    r12 = v10449;

    // 0x180f1e10b: mov rdx, r11
    rdx = v9289;

    // 0x180f1e115: mov rcx, rdx
    rcx = v10501;

    // 0x180f1e11c: mov rax, rdx
    rax = v10501;

    // 0x180f1e147: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8553;

    // 0x180f1e14b: mov rax, qword ptr [rax + rcx]
    rax = v7831;

    // 0x180f1e160: mov r13, qword ptr [rax + r13]
    r13 = v7831;

    // 0x180f1e16e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8662;

    // 0x180f1e172: mov rax, qword ptr [rax + rcx]
    rax = v7831;

    // 0x180f1e187: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8722;

    // 0x180f1e18b: mov rax, qword ptr [rax + rcx]
    rax = v7831;

    // 0x180f1e19d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8782;

    // 0x180f1e1a1: mov rax, qword ptr [rax + rcx]
    rax = v7831;

    // 0x180f1e1b6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8853;

    // 0x180f1e1ba: mov rax, qword ptr [rax + rcx]
    rax = v7831;

    // 0x180f1e1cf: mov rbx, rcx
    rbx = v10653;

    // 0x180f1e1e3: mov rcx, r11
    rcx = v10671;

    // 0x180f1e1ea: mov rsi, r11
    rsi = v10671;

    // 0x180f1e1fe: sub rsi, r10
    rsi = t337;

    // 0x180f1e201: sub rsi, r8
    rsi = t338;

    // 0x180f1e204: sub rsi, rdi
    rsi = t339;

    // 0x180f1e207: sub rsi, r12
    rsi = t340;

    // 0x180f1e214: add rax, rsi
    rax = t341;

    // 0x180f1e217: add r9, qword ptr [rbp - 0xc0]
    r9 = t342;

    // 0x180f1e21e: add r9, r12
    r9 = t343;

    // 0x180f1e22b: add rcx, r9
    rcx = t344;

    // 0x180f1e232: mov r15, rbx
    r15 = v10660;

    // 0x180f1e239: add rcx, rax
    rcx = v10778;

    // 0x180f1e240: mov r9, qword ptr [rbp - 0x90]
    r9 = v7007;

    // 0x180f1e247: mov rax, r9
    rax = v10822;

    // 0x180f1e24a: sub rax, r13
    rax = t345;

    // 0x180f1e24d: or r14, qword ptr [rbp - 0x98]
    r14 = t346;

    // 0x180f1e254: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9491;

    // 0x180f1e258: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9679;

    // 0x180f1e25c: or rdi, rbx
    rdi = v10841;

    // 0x180f1e266: mov rdx, r14
    rdx = v10834;

    // 0x180f1e269: or rdx, rdi
    rdx = t347;

    // 0x180f1e273: imul rax, rdx
    rax = t348;

    // 0x180f1e277: mov r12, qword ptr [rbp - 0x68]
    r12 = v9489;

    // 0x180f1e284: shr r9, cl
    r9 = t349;

    // 0x180f1e2a1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7174;

    // 0x180f1e2a5: add rdi, rcx
    rdi = t350;

    // 0x180f1e2a8: add rcx, r9
    rcx = t351;

    // 0x180f1e2ab: sub r9, r13
    r9 = t352;

    // 0x180f1e2ae: sub r9, rax
    r9 = t353;

    // 0x180f1e2b1: or r15, qword ptr [rbp - 0x10]
    r15 = v10457;

    // 0x180f1e2b5: imul r9, r15
    r9 = v10958;

    // 0x180f1e2b9: add r9, rax
    r9 = t354;

    // 0x180f1e2bc: add r9, r13
    r9 = t355;

    // 0x180f1e2ce: or rax, qword ptr [rbp - 0x58]
    rax = v8143;

    // 0x180f1e2d2: or rax, rbx
    rax = v10843;

    // 0x180f1e2d5: or rax, r14
    rax = v10834;

    // 0x180f1e2dc: mov rsi, rdi
    rsi = v10934;

    // 0x180f1e2df: imul rsi, rax
    rsi = t356;

    // 0x180f1e2e3: sub rcx, rsi
    rcx = t357;

    // 0x180f1e2e6: add rsi, rdx
    rsi = t358;

    // 0x180f1e2f3: add rdx, rsi
    rdx = t359;

    // 0x180f1e2f6: imul rcx, r15
    rcx = v11062;

    // 0x180f1e2fa: add rdx, rcx
    rdx = t360;

    // 0x180f1e332: mov r8, qword ptr [rbp - 0x78]
    r8 = v7306;

    // 0x180f1e336: add r11, r8
    r11 = t361;

    // 0x180f1e339: add r11, rcx
    r11 = t362;

    // 0x180f1e346: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7200;

    // 0x180f1e34d: imul rcx, rsi
    rcx = t363;

    // 0x180f1e35b: mov rdi, rsi
    rdi = v11161;

    // 0x180f1e35e: imul rdi, rdx
    rdi = t364;

    // 0x180f1e362: add r8, r9
    r8 = t365;

    // 0x180f1e365: add r8, rdi
    r8 = t366;

    // 0x180f1e368: imul r8, qword ptr [rbp - 0x28]
    r8 = v11183;

    // 0x180f1e36d: add rcx, r8
    rcx = t367;

    // 0x180f1e373: imul rdx, rsi
    rdx = t368;

    // 0x180f1e377: sub rdx, r8
    rdx = t369;

    // 0x180f1e37a: add rdi, r11
    rdi = t370;

    // 0x180f1e37d: sub rdi, r8
    rdi = t371;

    // 0x180f1e380: or rbx, r14
    rbx = v10834;

    // 0x180f1e383: imul rdx, rbx
    rdx = t372;

    // 0x180f1e387: add rcx, rdx
    rcx = t373;

    // 0x180f1e38a: sub rdi, rdx
    rdi = t374;

    // 0x180f1e38d: imul rdi, r15
    rdi = v11257;

    // 0x180f1e391: add rdi, rcx
    rdi = t375;

    // 0x180f1e3a1: mov r13, qword ptr [rbp - 0x158]
    r13 = v7278;

    // 0x180f1e3b8: mov r8, qword ptr [rbp - 0x30]
    r8 = v7213;

    // 0x180f1e3bc: add r8, r10
    r8 = t376;

    // 0x180f1e3bf: imul r8, rax
    r8 = t377;

    // 0x180f1e3cc: mov r14, qword ptr [rbp - 0x130]
    r14 = v8405;

    // 0x180f1e3d3: shr r14, cl
    r14 = t378;

    // 0x180f1e3d6: add r14, r10
    r14 = t379;

    // 0x180f1e3e6: sub r14, r8
    r14 = t380;

    // 0x180f1e3e9: imul r14, r15
    r14 = v11364;

    // 0x180f1e3ed: add r8, rax
    r8 = t381;

    // 0x180f1e3f0: add r8, r14
    r8 = t382;

    // 0x180f1e3f7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v7226;

    // 0x180f1e3fe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10634;

    // 0x180f1e402: sub rdx, rcx
    rdx = t383;

    // 0x180f1e405: mov r12, qword ptr [rbp - 0xd0]
    r12 = v10865;

    // 0x180f1e40c: imul rdx, r12
    rdx = t384;

    // 0x180f1e410: sub r11, rcx
    r11 = t385;

    // 0x180f1e413: add rcx, rdx
    rcx = t386;

    // 0x180f1e416: sub r11, rdx
    r11 = t387;

    // 0x180f1e419: imul r11, r15
    r11 = v11437;

    // 0x180f1e41d: add r11, rcx
    r11 = t388;

    // 0x180f1e420: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7239;

    // 0x180f1e427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10617;

    // 0x180f1e42e: sub rdx, rcx
    rdx = t389;

    // 0x180f1e431: imul rdx, r12
    rdx = t390;

    // 0x180f1e435: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8363;

    // 0x180f1e43c: add rcx, rdx
    rcx = t391;

    // 0x180f1e43f: sub rsi, rdx
    rsi = t392;

    // 0x180f1e442: imul rsi, r15
    rsi = v11491;

    // 0x180f1e446: add rsi, rcx
    rsi = t393;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    rcx = t394;

    // 0x180f1e453: mov rdx, rcx
    rdx = v11523;

    // 0x180f1e456: or rdx, 0x1f
    rdx = t395;

    // 0x180f1e45a: neg rdx
    rdx = t396;

    // 0x180f1e45d: add rdx, rcx
    rdx = t397;

    // 0x180f1e460: add rdx, 0x1f
    rdx = t398;

    // 0x180f1e464: add rcx, 0x1f
    rcx = t399;

    // 0x180f1e46f: setb r10b
    r10 = t400;

    // 0x180f1e476: sbb r10d, 0
    r10 = t401;

    // 0x180f1e484: and rsi, rdx
    rsi = t402;

    // 0x180f1e487: shl r10, 0x26
    r10 = t403;

    // 0x180f1e48b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7252;

    // 0x180f1e492: sub rsi, rdx
    rsi = t404;

    // 0x180f1e495: add rsi, r10
    rsi = t405;

    // 0x180f1e498: imul rsi, r15
    rsi = v11626;

    // 0x180f1e49c: add rsi, rdx
    rsi = t406;

    // 0x180f1e49f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7306;

    // 0x180f1e4a3: mov rdx, rcx
    rdx = v11646;

    // 0x180f1e4a6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10562;

    // 0x180f1e4ad: sub rdx, r8
    rdx = t407;

    // 0x180f1e4b0: add r9, rdx
    r9 = t408;

    // 0x180f1e4b3: mov r14, qword ptr [rbp - 0x28]
    r14 = v9491;

    // 0x180f1e4b7: imul r9, r14
    r9 = v11660;

    // 0x180f1e4bb: mov r10, qword ptr [rbp - 0x160]
    r10 = v7265;

    // 0x180f1e4c2: sub r10, r8
    r10 = t409;

    // 0x180f1e4c5: sub r10, r9
    r10 = t410;

    // 0x180f1e4c8: imul r10, rbx
    r10 = t411;

    // 0x180f1e4cc: add rdx, qword ptr [rbp - 0x150]
    rdx = t412;

    // 0x180f1e4d3: add r8, r9
    r8 = t413;

    // 0x180f1e4d6: sub rdx, r9
    rdx = t414;

    // 0x180f1e4d9: add r8, r10
    r8 = t415;

    // 0x180f1e4dc: sub rdx, r10
    rdx = t416;

    // 0x180f1e4e9: add r9, rdx
    r9 = t417;

    // 0x180f1e4ec: imul r9, r15
    r9 = v11738;

    // 0x180f1e4f0: add r9, r8
    r9 = t418;

    // 0x180f1e4f3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10600;

    // 0x180f1e4fa: imul rax, r14
    rax = v11760;

    // 0x180f1e507: mov r10, qword ptr [rbp - 0x20]
    r10 = v10834;

    // 0x180f1e50b: mov rax, r10
    rax = v11796;

    // 0x180f1e50e: mov r14, r15
    r14 = v10966;

    // 0x180f1e511: or rax, r15
    rax = t419;

    // 0x180f1e514: or rax, qword ptr [rbp - 0x70]
    rax = v11802;

    // 0x180f1e518: imul rax, r13
    rax = t420;

    // 0x180f1e51c: add rax, rdx
    rax = t421;

    // 0x180f1e51f: mov r15, qword ptr [rbp - 0x88]
    r15 = v7291;

    // 0x180f1e526: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10583;

    // 0x180f1e52d: sub r15, rdx
    r15 = t422;

    // 0x180f1e530: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v10845;

    // 0x180f1e537: imul rbx, r15
    rbx = v11832;

    // 0x180f1e53b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7200;

    // 0x180f1e542: sub r8, rdx
    r8 = t423;

    // 0x180f1e545: add rdx, rbx
    rdx = t424;

    // 0x180f1e548: sub r8, rbx
    r8 = t425;

    // 0x180f1e54b: sub r15, rbx
    r15 = t426;

    // 0x180f1e54e: imul r8, r10
    r8 = t427;

    // 0x180f1e552: add rdx, r8
    rdx = t428;

    // 0x180f1e555: sub r15, r8
    r15 = t429;

    // 0x180f1e558: imul r15, r14
    r15 = v11892;

    // 0x180f1e563: add r15, rdx
    r15 = t430;

    // 0x180f1e57b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7293;

    // 0x180f1e586: mov r15, r12
    r15 = v11415;

    // 0x180f1e589: imul r15, r10
    r15 = t431;

    // 0x180f1e59b: imul r12, r15
    r12 = t432;

    // 0x180f1e59f: add r12, r8
    r12 = t433;

    // 0x180f1e5a6: add r10, qword ptr [rbp - 0x148]
    r10 = t434;

    // 0x180f1e5ad: imul r15, rbx
    r15 = t435;

    // 0x180f1e5b1: add r15, r10
    r15 = t436;

    // 0x180f1e5b4: imul r15, r14
    r15 = v11982;

    // 0x180f1e5b8: add r15, r12
    r15 = t437;

    // 0x180f1e5c9: mov rdx, rcx
    rdx = v11646;

    // 0x180f1e5cc: mov rbx, qword ptr [rbp - 0x138]
    rbx = v7063;

    // 0x180f1e5d3: sub rdx, rbx
    rdx = t438;

    // 0x180f1e5d6: sub rdx, r8
    rdx = t439;

    // 0x180f1e5d9: mov r10, rdx
    r10 = v12023;

    // 0x180f1e5e6: add rdx, r10
    rdx = t440;

    // 0x180f1e5e9: mov r10, qword ptr [rbp - 0x108]
    r10 = v10030;

    // 0x180f1e5f0: or r10, qword ptr [rbp - 0x110]
    r10 = t441;

    // 0x180f1e5f7: mov r12b, byte ptr [rbp - 2]
    r12 = t442;

    // 0x180f1e5fb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11004;

    // 0x180f1e602: or r10, qword ptr [rbp - 0x118]
    r10 = t443;

    // 0x180f1e613: mov r14, qword ptr [rbp - 0x140]
    r14 = v8911;

    // 0x180f1e61a: mov r10, qword ptr [r10 + r14]
    r10 = v7831;

    // 0x180f1e61e: mov r14, qword ptr [rbp - 0x100]
    r14 = v6864;

    // 0x180f1e625: mov r13, qword ptr [rbp - 0x18]
    r13 = v10803;

    // 0x180f1e62c: mov r13, qword ptr [rbp - 0x60]
    r13 = v10985;

    // 0x180f1e634: mov r13, qword ptr [rbp - 0x58]
    r13 = v11092;

    // 0x180f1e640: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11384;

    // 0x180f1e652: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11503;

    // 0x180f1e672: mov rax, qword ptr [rbp - 0x88]
    rax = v11915;

    // 0x180f1e687: setne al
    rax = t444;

    // 0x180f1e68a: or al, r12b
    rax = t444;

    // 0x180f1e68d: and al, cl
    rax = t445;

    // 0x180f1e68f: movzx eax, al
    rax = t446;

    // 0x180f1e692: or rax, qword ptr [rbp - 0xc8]
    rax = t447;

    // 0x180f1e699: imul rax, rdx
    rax = t448;

    // 0x180f1e6ad: add rcx, rax
    rcx = t449;

    // 0x180f1e6b7: mov rax, qword ptr [rbp - 0x178]
    rax = v7758;

    // 0x180f1e6c1: imul rax, qword ptr [rbp - 0x20]
    rax = t450;

    // 0x180f1e6c6: add rax, r10
    rax = t451;

    // 0x180f1e6de: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6994;

    // 0x180f1e6e5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7187;

    // 0x180f1e70d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10180;

    // 0x180f1e714: add rcx, rdi
    rcx = t452;

    // 0x180f1e717: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10084;

    // 0x180f1e71e: imul rsi, rdi
    rsi = v12358;

    // 0x180f1e722: sub rcx, rax
    rcx = t453;

    // 0x180f1e725: sub rcx, rsi
    rcx = t454;

    // 0x180f1e728: mov r8, rcx
    r8 = v12390;

    // 0x180f1e735: add rcx, r8
    rcx = t455;

    // 0x180f1e748: mov r10, qword ptr [rbp - 0xf8]
    r10 = v10122;

    // 0x180f1e74f: imul rcx, r10
    rcx = t456;

    // 0x180f1e753: add rax, rcx
    rax = t457;

    // 0x180f1e75d: add rdx, qword ptr [rbp - 0x128]
    rdx = t458;

    // 0x180f1e775: mov r8, qword ptr [rbp - 0x28]
    r8 = v9491;

    // 0x180f1e779: imul rax, r8
    rax = v12472;

    // 0x180f1e787: imul r8, rcx
    r8 = v12480;

    // 0x180f1e79d: sub r8, rcx
    r8 = v12482;

    // 0x180f1e7ad: imul rdx, rdi
    rdx = v12510;

    // 0x180f1e7c1: imul rsi, r10
    rsi = t459;

    // 0x180f1e7c5: sub r8, rsi
    r8 = t460;

    // 0x180f1e7d2: add rdi, r8
    rdi = t461;

    // 0x180f1e7d5: imul rdi, qword ptr [rbp - 0x10]
    rdi = v12554;

    // 0x180f1e7da: sub r8, rdi
    r8 = t462;

    // 0x180f1e7dd: mov r10, r8
    r10 = v12566;

    // 0x180f1e7ea: add r8, r10
    r8 = t463;

    // 0x180f1e7f5: add rax, rcx
    rax = v12590;

    // 0x180f1e7fb: add rax, rsi
    rax = t464;

    // 0x180f1e7fe: add rax, rdi
    rax = t465;

    // 0x180f1e801: add rax, r8
    rax = v12622;

    // 0x180f1e80e: add rcx, rax
    rcx = t466;

    // 0x180f1e811: add rcx, qword ptr [rbp - 0x18]
    rcx = t467;

    // 0x180f1e815: mov r12, r14
    r12 = v12076;

    // 0x180f1e81f: pop rbp
    rbp = v6175;

    // 0x1803e0e95: mov rsp, r12
    rsp = v12656;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12091;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12104;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11269;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12128;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6137;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11449;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12152;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11638;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11750;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11820;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12198;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6165;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11994;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12271;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6179;

    // 0x1801b1d37: mov rdi, r8
    rdi = v12690;

    // 0x1801b1d3a: mov rsi, rcx
    rsi = v12698;

    // 0x1801b1d3d: mov r8, qword ptr [rsp + 0x368]
    r8 = v8086;

    // 0x1801b1d45: shl rdi, 5
    rdi = t468;

    // 0x1801b1d49: shl rdx, 0x3b
    rdx = t469;

    // 0x1801b1d4d: or rdx, qword ptr [rsp + 0x360]
    rdx = t470;

    // 0x1801b1d55: or rdi, r9
    rdi = t471;

    // 0x1801b1d62: mov r9, rdx
    r9 = v12886;

    // 0x1801b1d65: imul r9, rax
    r9 = t472;

    // 0x1801b1d69: mov r15, r9
    r15 = v12904;

    // 0x1801b1d6c: shr r15, 0x20
    r15 = t473;

    // 0x1801b1d70: mov rcx, r9
    rcx = v12904;

    // 0x1801b1d73: shr rcx, 0x3c
    rcx = t474;

    // 0x1801b1d77: shr r15, cl
    r15 = t475;

    // 0x1801b1d7a: xor r15, r9
    r15 = t476;

    // 0x1801b1d7d: imul r15, rax
    r15 = t477;

    // 0x1801b1d81: xor r15, rdx
    r15 = t478;

    // 0x1801b1d84: add rdi, 0x1c0
    rdi = t479;

    // 0x1801b1d95: imul rax, r15
    rax = t480;

    // 0x1801b1da3: xor r9, rax
    r9 = t481;

    // 0x1801b1dbb: mov rcx, rdi
    rcx = v12951;

    // 0x18022e0a6: mov r11, rdx
    r11 = v12987;

    // 0x18022e0a9: mov r10, rcx
    r10 = v12989;

    // 0x18022e0b5: mov rbx, qword ptr [rsp + 0xa0]
    rbx = v12974;

    // 0x18022e106: cmovne rdx, r11
    rdx = v13023;

    // 0x18022e10f: mov rcx, rdx
    rcx = v14056;

    // 0x18022e132: mov rcx, rbx
    rcx = v13035;

    // 0x18022e144: mov rdx, rbx
    rdx = v13035;

    // 0x1802302f5: mov r9, rdx
    r9 = v21294;

    // 0x1802302f8: xor r10b, r10b
    r10 = t482;

    // 0x1802302fb: mov r8, rcx
    r8 = v21314;

    // 0x180230328: mov rax, qword ptr [r8 + 0x10]
    rax = v12870;

    // 0x1802303a4: mov rax, qword ptr [r8]
    rax = v13025;

    // 0x1802303b0: mov al, cl
    rax = t483;

    // 0x1802303b2: and al, 0xf0
    rax = t483;

    // 0x1802304dd: mov rax, qword ptr [r8]
    rax = v13025;

    // 0x180230507: mov rbp, qword ptr [rsp + 8]
    rbp = v12740;

    // 0x18023050c: mov r14, qword ptr [rsp + 0x10]
    r14 = v12710;

    // 0x18022e165: mov rdx, rbx
    rdx = v13035;

    // 0x180230fcc: mov rbp, rsp
    rbp = v21607;

    // 0x180230fd3: xor r12d, r12d
    r12 = 0x0;

    // 0x180230fe0: mov rbx, rdx
    rbx = v21508;

    // 0x180230fe3: mov rsi, rcx
    rsi = v21510;

    // 0x1802310a2: mov rdx, rbx
    rdx = v21640;

    // 0x1802310a5: mov rcx, rsi
    rcx = v21642;

    // 0x180230764: mov rbp, rsp
    rbp = v21804;

    // 0x18023076b: mov rdi, rcx
    rdi = v21733;

    // 0x180230774: mov r14, r8
    r14 = v21729;

    // 0x180230777: mov rbx, rdx
    rbx = v21731;

    // 0x1802307ab: mov rcx, rdi
    rcx = v21826;

    // 0x1802307ae: mov r8, rsi
    r8 = v21849;

    // 0x18022e208: mov r9, rcx
    r9 = v21851;

    // 0x18022e21a: mov rax, qword ptr [rcx + 0x10]
    rax = v12870;

    // 0x180230a3c: mov rbx, qword ptr [rsp + 0x40]
    rbx = v21640;

    // 0x180230a41: mov rsi, qword ptr [rsp + 0x50]
    rsi = v21642;

    // 0x180230a46: mov rdi, qword ptr [rsp + 0x58]
    rdi = v21656;

    // 0x180230a4f: pop r15
    r15 = v21638;

    // 0x180230a51: pop r14
    r14 = v21654;

    // 0x180230a53: pop rbp
    rbp = v21619;

    // 0x180231509: mov rcx, r13
    rcx = v21636;

    // 0x180239954: add rcx, rax
    rcx = v22136;

    // 0x180239b8c: add rax, rcx
    rax = v22148;

    // 0x180231511: mov r13, rax
    r13 = v22151;

    // 0x1802313be: mov rdx, rbx
    rdx = v22016;

    // 0x1802313c1: mov rcx, rsi
    rcx = v22018;

    // 0x180230a63: mov r10, r8
    r10 = v22222;

    // 0x18022e208: mov r9, rcx
    r9 = v22226;

    // 0x18022e21a: mov rax, qword ptr [rcx + 0x10]
    rax = t484;

    // 0x180231509: mov rcx, r13
    rcx = v22161;

    // 0x1802399c8: lea rcx, [rax + rcx*2]
    rcx = v22515;

    // 0x180231511: mov r13, rax
    r13 = v22524;

    // 0x180230fe6: mov r11d, 3
    r11 = 0x3;

    // 0x180230ffe: movzx r14d, byte ptr [r13]
    r14 = 0x81;

    // 0x180231003: movzx edi, r12w
    rdi = 0x0;

    // 0x180239c1e: ret
    rsp = 0x7fff001febd0;

    // 0x18023153f: mov r9, qword ptr [rbp + 0x50]
    r9 = v22673;

    // 0x180231543: mov r8, qword ptr [rsi + 8]
    r8 = v14056;

    // 0x180231572: lea r10, [rip - 0x231579]
    r10 = 0x180000000;

    // 0x1802315a9: mov r8, qword ptr [rsi + 8]
    r8 = v14056;

    // 0x1802315c2: add dl, 4
    rdx = 0x4;

    // 0x1802315ca: mov rax, qword ptr [rbp + 0x50]
    rax = v22673;

    // 0x1802315d2: shr rcx, 3
    rcx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t492;
    *(uint8_t*)0x7fff001fee7e = t493;
    *(uint8_t*)0x7fff001fee7d = t494;
    *(uint8_t*)0x7fff001fee7c = t495;
    *(uint8_t*)0x7fff001fee7b = t496;
    *(uint8_t*)0x7fff001fee7a = t497;
    *(uint8_t*)0x7fff001fee79 = t498;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t520;
    *(uint8_t*)0x7fff001feee6 = t521;
    *(uint8_t*)0x7fff001feee5 = t522;
    *(uint8_t*)0x7fff001feee4 = t523;
    *(uint8_t*)0x7fff001feee3 = t524;
    *(uint8_t*)0x7fff001feee2 = t525;
    *(uint8_t*)0x7fff001feee1 = t526;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t527;
    *(uint8_t*)0x7fff001feefe = t528;
    *(uint8_t*)0x7fff001feefd = t529;
    *(uint8_t*)0x7fff001feefc = t530;
    *(uint8_t*)0x7fff001feefb = t531;
    *(uint8_t*)0x7fff001feefa = t532;
    *(uint8_t*)0x7fff001feef9 = t533;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t548;
    *(uint8_t*)0x7fff001fef66 = t549;
    *(uint8_t*)0x7fff001fef65 = t550;
    *(uint8_t*)0x7fff001fef64 = t551;
    *(uint8_t*)0x7fff001fef63 = t552;
    *(uint8_t*)0x7fff001fef62 = t553;
    *(uint8_t*)0x7fff001fef61 = t554;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t555;
    *(uint8_t*)0x7fff001fef7e = t556;
    *(uint8_t*)0x7fff001fef7d = t557;
    *(uint8_t*)0x7fff001fef7c = t558;
    *(uint8_t*)0x7fff001fef7b = t559;
    *(uint8_t*)0x7fff001fef7a = t560;
    *(uint8_t*)0x7fff001fef79 = t561;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t562;
    *(uint8_t*)0x7fff001fefbe = t563;
    *(uint8_t*)0x7fff001fefbd = t564;
    *(uint8_t*)0x7fff001fefbc = t565;
    *(uint8_t*)0x7fff001fefbb = t566;
    *(uint8_t*)0x7fff001fefba = t567;
    *(uint8_t*)0x7fff001fefb9 = t568;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803efe40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a507d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a508b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801a50a0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18089efdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t562;
    *(uint8_t*)0x7fff001fee36 = t563;
    *(uint8_t*)0x7fff001fee35 = t564;
    *(uint8_t*)0x7fff001fee34 = t565;
    *(uint8_t*)0x7fff001fee33 = t566;
    *(uint8_t*)0x7fff001fee32 = t567;
    *(uint8_t*)0x7fff001fee31 = t568;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18089f099: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fee2f = t569;
    *(uint8_t*)0x7fff001fee2e = t570;
    *(uint8_t*)0x7fff001fee2d = t571;
    *(uint8_t*)0x7fff001fee2c = t572;
    *(uint8_t*)0x7fff001fee2b = t573;
    *(uint8_t*)0x7fff001fee2a = t574;
    *(uint8_t*)0x7fff001fee29 = t575;
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x18089f119: cmp r9, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x18089f11f: and eax, esi
    *(bytes<0>*)<sym> = t577;

    // 0x18089f134: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5d3becfcc64e215e;

    // 0x18089f155: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fedd8 = v3216;

    // 0x18089f22c: mov qword ptr [rsp + 8], r13
    *(uint8_t*)0x7fff001fedc7 = t578;
    *(uint8_t*)0x7fff001fedc6 = t579;
    *(uint8_t*)0x7fff001fedc5 = t580;
    *(uint8_t*)0x7fff001fedc4 = t581;
    *(uint8_t*)0x7fff001fedc3 = t582;
    *(uint8_t*)0x7fff001fedc2 = t583;
    *(uint8_t*)0x7fff001fedc1 = t584;
    *(uint64_t*)0x7fff001fedc0 = v3378;

    // 0x18089f26b: and ecx, esi
    *(bytes<0>*)<sym> = t585;

    // 0x18089f270: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedd7 = t586;
    *(uint8_t*)0x7fff001fedd6 = t587;
    *(uint8_t*)0x7fff001fedd5 = t588;
    *(uint8_t*)0x7fff001fedd4 = t589;
    *(uint8_t*)0x7fff001fedd3 = t590;
    *(uint8_t*)0x7fff001fedd2 = t591;
    *(uint8_t*)0x7fff001fedd1 = t592;
    *(uint64_t*)0x7fff001fedd0 = v3544;

    // 0x18089f2af: mov qword ptr [rsp + 0x68], r10
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v3619;

    // 0x18089f2da: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfa46c896a86c7906;

    // 0x18089f3bd: mov qword ptr [rsp + 0x58], r13
    *(uint64_t*)0x7fff001fee10 = v3604;

    // 0x18089f3c5: mov qword ptr [rsp + 0x60], r14
    *(uint64_t*)0x7fff001fee18 = v3952;

    // 0x18089f4e4: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedc8 = v4286;

    // 0x18089f51b: mov qword ptr [rsp], rbp
    *(uint64_t*)0x7fff001fedb8 = v3996;

    // 0x18089f53d: mov qword ptr [rsp + 0x50], r15
    *(uint64_t*)0x7fff001fee08 = v3203;

    // 0x18089f542: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcfa893328cc522f4;

    // 0x18089f624: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fee07 = t600;
    *(uint8_t*)0x7fff001fee06 = t601;
    *(uint8_t*)0x7fff001fee05 = t602;
    *(uint8_t*)0x7fff001fee04 = t603;
    *(uint8_t*)0x7fff001fee03 = t604;
    *(uint8_t*)0x7fff001fee02 = t605;
    *(uint8_t*)0x7fff001fee01 = t606;
    *(uint64_t*)0x7fff001fee00 = v4426;

    // 0x18089f65d: cmp r15, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x18089f6a6: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedff = t608;
    *(uint8_t*)0x7fff001fedfe = t609;
    *(uint8_t*)0x7fff001fedfd = t610;
    *(uint8_t*)0x7fff001fedfc = t611;
    *(uint8_t*)0x7fff001fedfb = t612;
    *(uint8_t*)0x7fff001fedfa = t613;
    *(uint8_t*)0x7fff001fedf9 = t614;
    *(uint64_t*)0x7fff001fedf8 = v4831;

    // 0x18089f6cd: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fedf0 = v4894;

    // 0x18089f6ec: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedbf = t615;
    *(uint8_t*)0x7fff001fedbe = t616;
    *(uint8_t*)0x7fff001fedbd = t617;
    *(uint8_t*)0x7fff001fedbc = t618;
    *(uint8_t*)0x7fff001fedbb = t619;
    *(uint8_t*)0x7fff001fedba = t620;
    *(uint8_t*)0x7fff001fedb9 = t621;
    *(uint64_t*)0x7fff001fedb8 = v4937;

    // 0x18089f732: mov qword ptr [rsp + 0x30], r9
    *(uint64_t*)0x7fff001fede8 = v4804;

    // 0x18089f76a: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fede7 = t622;
    *(uint8_t*)0x7fff001fede6 = t623;
    *(uint8_t*)0x7fff001fede5 = t624;
    *(uint8_t*)0x7fff001fede4 = t625;
    *(uint8_t*)0x7fff001fede3 = t626;
    *(uint8_t*)0x7fff001fede2 = t627;
    *(uint8_t*)0x7fff001fede1 = t628;
    *(uint64_t*)0x7fff001fede0 = v5094;

    // 0x18089f808: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedc0 = v5285;

    // 0x18089f818: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v5300;

    // 0x18089f81b: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v5275;

    // 0x18089f8a5: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t643;
    *(uint8_t*)0x7fff001fee7e = t644;
    *(uint8_t*)0x7fff001fee7d = t645;
    *(uint8_t*)0x7fff001fee7c = t646;
    *(uint8_t*)0x7fff001fee7b = t647;
    *(uint8_t*)0x7fff001fee7a = t648;
    *(uint8_t*)0x7fff001fee79 = t649;
    *(uint64_t*)0x7fff001fee78 = v5473;

    // 0x18089f91f: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t650;
    *(uint8_t*)0x7fff001feebe = t651;
    *(uint8_t*)0x7fff001feebd = t652;
    *(uint8_t*)0x7fff001feebc = t653;
    *(uint8_t*)0x7fff001feebb = t654;
    *(uint8_t*)0x7fff001feeba = t655;
    *(uint8_t*)0x7fff001feeb9 = t656;
    *(uint64_t*)0x7fff001feeb8 = v5643;

    // 0x18089f99f: mov qword ptr [r15 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t657;
    *(uint8_t*)0x7fff001feec6 = t658;
    *(uint8_t*)0x7fff001feec5 = t659;
    *(uint8_t*)0x7fff001feec4 = t660;
    *(uint8_t*)0x7fff001feec3 = t661;
    *(uint8_t*)0x7fff001feec2 = t662;
    *(uint8_t*)0x7fff001feec1 = t663;
    *(uint64_t*)0x7fff001feec0 = v5807;

    // 0x18089f9ab: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t664;
    *(uint8_t*)0x7fff001fefbe = t665;
    *(uint8_t*)0x7fff001fefbd = t666;
    *(uint8_t*)0x7fff001fefbc = t667;
    *(uint8_t*)0x7fff001fefbb = t668;
    *(uint8_t*)0x7fff001fefba = t669;
    *(uint8_t*)0x7fff001fefb9 = t670;
    *(uint64_t*)0x7fff001fefb8 = v5826;

    // 0x18089f9f6: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v5896;

    // 0x18089fa20: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5941;

    // 0x18022df78: test rcx, rcx
    *(bytes<0>*)<sym> = v6133;

    // 0x18022df7d: mov r9d, edx
    *(bytes<0>*)<sym> = t678;

    // 0x18022df80: test edx, edx
    *(bytes<0>*)<sym> = t678;

    // 0x18022dfae: cmp r8d, 2
    *(bytes<0>*)<sym> = t679;

    // 0x18022dfb4: mov dword ptr [rcx], edx
    *(uint8_t*)0x173 = t680;
    *(uint8_t*)0x172 = t681;
    *(uint8_t*)0x171 = t682;
    *(uint8_t*)0x170 = t683;
    *(uint32_t*)0x170 = t678;

    // 0x18022dfbb: mov dword ptr [rcx + 4], r8d
    *(uint8_t*)0x177 = t684;
    *(uint8_t*)0x176 = t685;
    *(uint8_t*)0x175 = t686;
    *(uint8_t*)0x174 = t687;
    *(uint32_t*)0x174 = t688;

    // 0x18022dfbf: mov dword ptr [rcx + 8], 0x378
    *(uint8_t*)0x17b = 0x0;
    *(uint8_t*)0x17a = 0x0;
    *(uint8_t*)0x179 = 0x3;
    *(uint8_t*)0x178 = 0x78;
    *(uint32_t*)0x178 = 0x378;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t689;
    *(uint8_t*)0x7fff001fee4e = t690;
    *(uint8_t*)0x7fff001fee4d = t691;
    *(uint8_t*)0x7fff001fee4c = t692;
    *(uint8_t*)0x7fff001fee4b = t693;
    *(uint8_t*)0x7fff001fee4a = t694;
    *(uint8_t*)0x7fff001fee49 = t695;
    *(uint64_t*)0x7fff001fee48 = v6119;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6232;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2e = t697;
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2c = t699;
    *(uint8_t*)0x7fff001fee2b = t700;
    *(uint8_t*)0x7fff001fee2a = t701;
    *(uint8_t*)0x7fff001fee29 = t702;
    *(uint64_t*)0x7fff001fee28 = t206;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t703;
    *(uint8_t*)0x7fff001fee56 = t704;
    *(uint8_t*)0x7fff001fee55 = t705;
    *(uint8_t*)0x7fff001fee54 = t706;
    *(uint8_t*)0x7fff001fee53 = t707;
    *(uint8_t*)0x7fff001fee52 = t708;
    *(uint8_t*)0x7fff001fee51 = t702;
    *(uint64_t*)0x7fff001fee50 = v6300;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t709;
    *(uint8_t*)0x7fff001fee7e = t710;
    *(uint8_t*)0x7fff001fee7d = t711;
    *(uint8_t*)0x7fff001fee7c = t712;
    *(uint8_t*)0x7fff001fee7b = t684;
    *(uint8_t*)0x7fff001fee7a = t685;
    *(uint8_t*)0x7fff001fee79 = t686;
    *(uint64_t*)0x7fff001fee78 = v6125;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v6314;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v6153;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v6425;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t720;
    *(uint8_t*)0x7fff001feebe = t721;
    *(uint8_t*)0x7fff001feebd = t722;
    *(uint8_t*)0x7fff001feebc = t723;
    *(uint8_t*)0x7fff001feebb = t724;
    *(uint8_t*)0x7fff001feeba = t725;
    *(uint8_t*)0x7fff001feeb9 = t726;
    *(uint64_t*)0x7fff001feeb8 = v6133;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t727;
    *(uint8_t*)0x7fff001feec6 = t728;
    *(uint8_t*)0x7fff001feec5 = t729;
    *(uint8_t*)0x7fff001feec4 = t730;
    *(uint8_t*)0x7fff001feec3 = t680;
    *(uint8_t*)0x7fff001feec2 = t681;
    *(uint8_t*)0x7fff001feec1 = t682;
    *(uint64_t*)0x7fff001feec0 = v6135;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6137;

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
    *(uint8_t*)0x7fff001feee7 = t731;
    *(uint8_t*)0x7fff001feee6 = t732;
    *(uint8_t*)0x7fff001feee5 = t733;
    *(uint8_t*)0x7fff001feee4 = t734;
    *(uint8_t*)0x7fff001feee3 = t735;
    *(uint8_t*)0x7fff001feee2 = t736;
    *(uint8_t*)0x7fff001feee1 = t737;
    *(uint64_t*)0x7fff001feee0 = v6141;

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
    *(uint8_t*)0x7fff001feeff = t738;
    *(uint8_t*)0x7fff001feefe = t739;
    *(uint8_t*)0x7fff001feefd = t740;
    *(uint8_t*)0x7fff001feefc = t741;
    *(uint8_t*)0x7fff001feefb = t742;
    *(uint8_t*)0x7fff001feefa = t743;
    *(uint8_t*)0x7fff001feef9 = t744;
    *(uint64_t*)0x7fff001feef8 = v6145;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6441;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6589;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t745;
    *(uint8_t*)0x7fff001fef0e = t746;
    *(uint8_t*)0x7fff001fef0d = t747;
    *(uint8_t*)0x7fff001fef0c = t748;
    *(uint8_t*)0x7fff001fef0b = t680;
    *(uint8_t*)0x7fff001fef0a = t681;
    *(uint8_t*)0x7fff001fef09 = t682;
    *(uint64_t*)0x7fff001fef08 = v6206;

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
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v6438;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6155;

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
    *(uint8_t*)0x7fff001fef67 = t756;
    *(uint8_t*)0x7fff001fef66 = t757;
    *(uint8_t*)0x7fff001fef65 = t758;
    *(uint8_t*)0x7fff001fef64 = t759;
    *(uint8_t*)0x7fff001fef63 = t760;
    *(uint8_t*)0x7fff001fef62 = t761;
    *(uint8_t*)0x7fff001fef61 = t762;
    *(uint64_t*)0x7fff001fef60 = v6161;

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
    *(uint8_t*)0x7fff001fef7f = t763;
    *(uint8_t*)0x7fff001fef7e = t764;
    *(uint8_t*)0x7fff001fef7d = t765;
    *(uint8_t*)0x7fff001fef7c = t766;
    *(uint8_t*)0x7fff001fef7b = t767;
    *(uint8_t*)0x7fff001fef7a = t768;
    *(uint8_t*)0x7fff001fef79 = t769;
    *(uint64_t*)0x7fff001fef78 = v6165;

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
    *(uint64_t*)0x7fff001fefb0 = v6602;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t770;
    *(uint8_t*)0x7fff001fefbe = t771;
    *(uint8_t*)0x7fff001fefbd = t772;
    *(uint8_t*)0x7fff001fefbc = t773;
    *(uint8_t*)0x7fff001fefbb = t774;
    *(uint8_t*)0x7fff001fefba = t775;
    *(uint8_t*)0x7fff001fefb9 = t776;
    *(uint64_t*)0x7fff001fefb8 = v6175;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6179;

    // 0x1804014b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6868;

    // 0x180e6310d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6901;

    // 0x180e6311e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6922;

    // 0x180f1d50c: push rbp
    *(uint8_t*)0x7fff001fee37 = t770;
    *(uint8_t*)0x7fff001fee36 = t771;
    *(uint8_t*)0x7fff001fee35 = t772;
    *(uint8_t*)0x7fff001fee34 = t773;
    *(uint8_t*)0x7fff001fee33 = t774;
    *(uint8_t*)0x7fff001fee32 = t775;
    *(uint8_t*)0x7fff001fee31 = t776;
    *(uint64_t*)0x7fff001fee30 = v6175;

    // 0x180f1d517: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v6864;

    // 0x180f1d522: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6994;

    // 0x180f1d52e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t777;
    *(uint8_t*)0x7fff001feda6 = t778;
    *(uint8_t*)0x7fff001feda5 = t779;
    *(uint8_t*)0x7fff001feda4 = t780;
    *(uint8_t*)0x7fff001feda3 = t781;
    *(uint8_t*)0x7fff001feda2 = t782;
    *(uint8_t*)0x7fff001feda1 = t783;
    *(uint64_t*)0x7fff001feda0 = v7007;

    // 0x180f1d556: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e902178845efce4;

    // 0x180f1d55f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7048;

    // 0x180f1d577: cmp r10, rax
    *(bytes<0>*)<sym> = 0x575a85e160f9145a;

    // 0x180f1d57d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7082;

    // 0x180f1d58b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x575a85e160f91459;

    // 0x180f1d5cb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t784;
    *(uint8_t*)0x7fff001fedd6 = t785;
    *(uint8_t*)0x7fff001fedd5 = t786;
    *(uint8_t*)0x7fff001fedd4 = t787;
    *(uint8_t*)0x7fff001fedd3 = t788;
    *(uint8_t*)0x7fff001fedd2 = t789;
    *(uint8_t*)0x7fff001fedd1 = t790;
    *(uint64_t*)0x7fff001fedd0 = v7174;

    // 0x180f1d5d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v7187;

    // 0x180f1d5e0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t791;
    *(uint8_t*)0x7fff001fed86 = t792;
    *(uint8_t*)0x7fff001fed85 = t793;
    *(uint8_t*)0x7fff001fed84 = t794;
    *(uint8_t*)0x7fff001fed83 = t795;
    *(uint8_t*)0x7fff001fed82 = t796;
    *(uint8_t*)0x7fff001fed81 = t797;
    *(uint64_t*)0x7fff001fed80 = v7200;

    // 0x180f1d5ef: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t798;
    *(uint8_t*)0x7fff001fee06 = t799;
    *(uint8_t*)0x7fff001fee05 = t800;
    *(uint8_t*)0x7fff001fee04 = t801;
    *(uint8_t*)0x7fff001fee03 = t802;
    *(uint8_t*)0x7fff001fee02 = t803;
    *(uint8_t*)0x7fff001fee01 = t804;
    *(uint64_t*)0x7fff001fee00 = v7213;

    // 0x180f1d5fb: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t805;
    *(uint8_t*)0x7fff001fecce = t806;
    *(uint8_t*)0x7fff001feccd = t807;
    *(uint8_t*)0x7fff001feccc = t808;
    *(uint8_t*)0x7fff001feccb = t809;
    *(uint8_t*)0x7fff001fecca = t810;
    *(uint8_t*)0x7fff001fecc9 = t811;
    *(uint64_t*)0x7fff001fecc8 = v7226;

    // 0x180f1d60a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t812;
    *(uint8_t*)0x7fff001fed8e = t813;
    *(uint8_t*)0x7fff001fed8d = t814;
    *(uint8_t*)0x7fff001fed8c = t815;
    *(uint8_t*)0x7fff001fed8b = t816;
    *(uint8_t*)0x7fff001fed8a = t817;
    *(uint8_t*)0x7fff001fed89 = t818;
    *(uint64_t*)0x7fff001fed88 = v7239;

    // 0x180f1d618: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t819;
    *(uint8_t*)0x7fff001fecc6 = t820;
    *(uint8_t*)0x7fff001fecc5 = t821;
    *(uint8_t*)0x7fff001fecc4 = t822;
    *(uint8_t*)0x7fff001fecc3 = t680;
    *(uint8_t*)0x7fff001fecc2 = t681;
    *(uint8_t*)0x7fff001fecc1 = t682;
    *(uint64_t*)0x7fff001fecc0 = v7252;

    // 0x180f1d626: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t823;
    *(uint8_t*)0x7fff001fecd6 = t824;
    *(uint8_t*)0x7fff001fecd5 = t825;
    *(uint8_t*)0x7fff001fecd4 = t826;
    *(uint8_t*)0x7fff001fecd3 = t827;
    *(uint8_t*)0x7fff001fecd2 = t828;
    *(uint8_t*)0x7fff001fecd1 = t829;
    *(uint64_t*)0x7fff001fecd0 = v7265;

    // 0x180f1d634: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v7278;

    // 0x180f1d649: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7293;

    // 0x180f1d657: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t830;
    *(uint8_t*)0x7fff001fedbe = t831;
    *(uint8_t*)0x7fff001fedbd = t832;
    *(uint8_t*)0x7fff001fedbc = t833;
    *(uint8_t*)0x7fff001fedbb = t834;
    *(uint8_t*)0x7fff001fedba = t835;
    *(uint8_t*)0x7fff001fedb9 = t836;
    *(uint64_t*)0x7fff001fedb8 = v7306;

    // 0x180f1d665: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t830;
    *(uint8_t*)0x7fff001fecb6 = t831;
    *(uint8_t*)0x7fff001fecb5 = t832;
    *(uint8_t*)0x7fff001fecb4 = t833;
    *(uint8_t*)0x7fff001fecb3 = t834;
    *(uint8_t*)0x7fff001fecb2 = t835;
    *(uint8_t*)0x7fff001fecb1 = t836;
    *(uint64_t*)0x7fff001fecb0 = v7306;

    // 0x180f1d69d: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecb7 = t805;
    *(uint8_t*)0x7fff001fecb6 = t806;
    *(uint8_t*)0x7fff001fecb5 = t807;
    *(uint8_t*)0x7fff001fecb4 = t808;
    *(uint8_t*)0x7fff001fecb3 = t809;
    *(uint8_t*)0x7fff001fecb2 = t810;
    *(uint8_t*)0x7fff001fecb1 = t811;
    *(uint64_t*)0x7fff001fecb0 = v7226;

    // 0x180f1d6d5: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fecb7 = t812;
    *(uint8_t*)0x7fff001fecb6 = t813;
    *(uint8_t*)0x7fff001fecb5 = t814;
    *(uint8_t*)0x7fff001fecb4 = t815;
    *(uint8_t*)0x7fff001fecb3 = t816;
    *(uint8_t*)0x7fff001fecb2 = t817;
    *(uint8_t*)0x7fff001fecb1 = t818;
    *(uint64_t*)0x7fff001fecb0 = v7239;

    // 0x180f1d70d: mov qword ptr [rdi + rsi], r14
    *(uint64_t*)0x7fff001fecb0 = v7278;

    // 0x180f1d745: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecb7 = t837;
    *(uint8_t*)0x7fff001fecb6 = t838;
    *(uint8_t*)0x7fff001fecb5 = t839;
    *(uint8_t*)0x7fff001fecb4 = t840;
    *(uint8_t*)0x7fff001fecb3 = t841;
    *(uint8_t*)0x7fff001fecb2 = t842;
    *(uint8_t*)0x7fff001fecb1 = t843;
    *(uint64_t*)0x7fff001fecb0 = v7291;

    // 0x180f1d74c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t837;
    *(uint8_t*)0x7fff001fedae = t838;
    *(uint8_t*)0x7fff001fedad = t839;
    *(uint8_t*)0x7fff001fedac = t840;
    *(uint8_t*)0x7fff001fedab = t841;
    *(uint8_t*)0x7fff001fedaa = t842;
    *(uint8_t*)0x7fff001feda9 = t843;
    *(uint64_t*)0x7fff001feda8 = v7291;

    // 0x180f1d78e: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t844;
    *(uint8_t*)0x7fff001fecb6 = t845;
    *(uint8_t*)0x7fff001fecb5 = t846;
    *(uint8_t*)0x7fff001fecb4 = t847;
    *(uint8_t*)0x7fff001fecb3 = t848;
    *(uint8_t*)0x7fff001fecb2 = t849;
    *(uint8_t*)0x7fff001fecb1 = t850;
    *(uint64_t*)0x7fff001fecb0 = v7644;

    // 0x180f1d7c6: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecb7 = t823;
    *(uint8_t*)0x7fff001fecb6 = t824;
    *(uint8_t*)0x7fff001fecb5 = t825;
    *(uint8_t*)0x7fff001fecb4 = t826;
    *(uint8_t*)0x7fff001fecb3 = t827;
    *(uint8_t*)0x7fff001fecb2 = t828;
    *(uint8_t*)0x7fff001fecb1 = t829;
    *(uint64_t*)0x7fff001fecb0 = v7265;

    // 0x180f1d7fa: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v7758;

    // 0x180f1d805: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fecb7 = t784;
    *(uint8_t*)0x7fff001fecb6 = t785;
    *(uint8_t*)0x7fff001fecb5 = t786;
    *(uint8_t*)0x7fff001fecb4 = t787;
    *(uint8_t*)0x7fff001fecb3 = t788;
    *(uint8_t*)0x7fff001fecb2 = t789;
    *(uint8_t*)0x7fff001fecb1 = t790;
    *(uint64_t*)0x7fff001fecb0 = v7174;

    // 0x180f1d857: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fecb0 = v7850;

    // 0x180f1d893: mov qword ptr [rax + r9], rdi
    *(uint64_t*)0x7fff001fecb0 = v7831;

    // 0x180f1d8fc: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v8024;

    // 0x180f1d939: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001ff02f = t851;
    *(uint8_t*)0x7fff001ff02e = t852;
    *(uint8_t*)0x7fff001ff02d = t853;
    *(uint8_t*)0x7fff001ff02c = t854;
    *(uint8_t*)0x7fff001ff02b = t855;
    *(uint8_t*)0x7fff001ff02a = t856;
    *(uint8_t*)0x7fff001ff029 = t857;
    *(uint64_t*)0x7fff001ff028 = v8086;

    // 0x180f1d956: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa7b257e78f6cd781;

    // 0x180f1d95d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8143;

    // 0x180f1d96d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xa7b257e78f6cd782;

    // 0x180f1da1b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8363;

    // 0x180f1da40: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t858;
    *(uint8_t*)0x7fff001fed06 = t859;
    *(uint8_t*)0x7fff001fed05 = t860;
    *(uint8_t*)0x7fff001fed04 = t861;
    *(uint8_t*)0x7fff001fed03 = t862;
    *(uint8_t*)0x7fff001fed02 = t863;
    *(uint8_t*)0x7fff001fed01 = t864;
    *(uint64_t*)0x7fff001fed00 = v8405;

    // 0x180f1da4d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t865;
    *(uint8_t*)0x7fff001fecee = t866;
    *(uint8_t*)0x7fff001feced = t867;
    *(uint8_t*)0x7fff001fecec = t868;
    *(uint8_t*)0x7fff001feceb = t869;
    *(uint8_t*)0x7fff001fecea = t870;
    *(uint8_t*)0x7fff001fece9 = t871;
    *(uint64_t*)0x7fff001fece8 = v8425;

    // 0x180f1da88: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff027 = t872;
    *(uint8_t*)0x7fff001ff026 = t873;
    *(uint8_t*)0x7fff001ff025 = t874;
    *(uint8_t*)0x7fff001ff024 = t875;
    *(uint8_t*)0x7fff001ff023 = t876;
    *(uint8_t*)0x7fff001ff022 = t877;
    *(uint8_t*)0x7fff001ff021 = t878;
    *(uint64_t*)0x7fff001ff020 = v8491;

    // 0x180f1dab6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8553;

    // 0x180f1db0e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8662;

    // 0x180f1db3c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8722;

    // 0x180f1db6a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8782;

    // 0x180f1db95: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v7063;

    // 0x180f1db9f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8853;

    // 0x180f1dbca: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x12;
    *(uint8_t*)0x7fff001fecf6 = 0x59;
    *(uint8_t*)0x7fff001fecf5 = 0x62;
    *(uint8_t*)0x7fff001fecf4 = 0x5;
    *(uint8_t*)0x7fff001fecf3 = 0x6;
    *(uint8_t*)0x7fff001fecf2 = 0x5b;
    *(uint8_t*)0x7fff001fecf1 = 0xb7;
    *(uint64_t*)0x7fff001fecf0 = v8911;

    // 0x180f1dcf9: cmp r15, rcx
    *(bytes<0>*)<sym> = t879;

    // 0x180f1dd04: and ecx, edx
    *(bytes<0>*)<sym> = t880;

    // 0x180f1ddca: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9491;

    // 0x180f1ddd8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t881;
    *(uint8_t*)0x7fff001fed0e = t882;
    *(uint8_t*)0x7fff001fed0d = t883;
    *(uint8_t*)0x7fff001fed0c = t884;
    *(uint8_t*)0x7fff001fed0b = t885;
    *(uint8_t*)0x7fff001fed0a = t886;
    *(uint8_t*)0x7fff001fed09 = t887;
    *(uint64_t*)0x7fff001fed08 = v9285;

    // 0x180f1de30: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x530c3edd81808877;

    // 0x180f1de64: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9679;

    // 0x180f1df23: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t888;
    *(uint8_t*)0x7fff001fed26 = t889;
    *(uint8_t*)0x7fff001fed25 = t890;
    *(uint8_t*)0x7fff001fed24 = t891;
    *(uint8_t*)0x7fff001fed23 = t892;
    *(uint8_t*)0x7fff001fed22 = t893;
    *(uint8_t*)0x7fff001fed21 = t894;
    *(uint64_t*)0x7fff001fed20 = v9908;

    // 0x180f1df6c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t895;
    *(uint8_t*)0x7fff001fed1e = t896;
    *(uint8_t*)0x7fff001fed1d = t897;
    *(uint8_t*)0x7fff001fed1c = t898;
    *(uint8_t*)0x7fff001fed1b = t899;
    *(uint8_t*)0x7fff001fed1a = t900;
    *(uint8_t*)0x7fff001fed19 = t901;
    *(uint64_t*)0x7fff001fed18 = v9990;

    // 0x180f1df8d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t902;
    *(uint8_t*)0x7fff001fed2e = t903;
    *(uint8_t*)0x7fff001fed2d = t904;
    *(uint8_t*)0x7fff001fed2c = t905;
    *(uint8_t*)0x7fff001fed2b = t906;
    *(uint8_t*)0x7fff001fed2a = t907;
    *(uint8_t*)0x7fff001fed29 = t908;
    *(uint64_t*)0x7fff001fed28 = v10030;

    // 0x180f1dfa0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9489;

    // 0x180f1dfb4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10084;

    // 0x180f1dfd2: and r14d, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x180f1e004: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t910;
    *(uint8_t*)0x7fff001fed16 = t911;
    *(uint8_t*)0x7fff001fed15 = t912;
    *(uint8_t*)0x7fff001fed14 = t913;
    *(uint8_t*)0x7fff001fed13 = t914;
    *(uint8_t*)0x7fff001fed12 = t915;
    *(uint8_t*)0x7fff001fed11 = t916;
    *(uint64_t*)0x7fff001fed10 = v10180;

    // 0x180f1e0c5: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t917;
    *(uint8_t*)0x7fff001fed3e = t918;
    *(uint8_t*)0x7fff001fed3d = t919;
    *(uint8_t*)0x7fff001fed3c = t920;
    *(uint8_t*)0x7fff001fed3b = t921;
    *(uint8_t*)0x7fff001fed3a = t922;
    *(uint8_t*)0x7fff001fed39 = t923;
    *(uint64_t*)0x7fff001fed38 = v10122;

    // 0x180f1e0f0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10457;

    // 0x180f1e13a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe3c57dc9f724a4ff;

    // 0x180f1e14f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x44;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x41;
    *(uint8_t*)0x7fff001fed4b = 0x52;
    *(uint8_t*)0x7fff001fed4a = 0xf8;
    *(uint8_t*)0x7fff001fed49 = 0x22;
    *(uint64_t*)0x7fff001fed48 = v10562;

    // 0x180f1e176: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x44;
    *(uint8_t*)0x7fff001fed46 = 0xe1;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x41;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0xf8;
    *(uint8_t*)0x7fff001fed41 = 0x22;
    *(uint64_t*)0x7fff001fed40 = v10583;

    // 0x180f1e18f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10600;

    // 0x180f1e1a5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0xe1;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x41;
    *(uint8_t*)0x7fff001fed53 = 0x52;
    *(uint8_t*)0x7fff001fed52 = 0xf8;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v10617;

    // 0x180f1e1be: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10634;

    // 0x180f1e235: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v10660;

    // 0x180f1e23c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t924;
    *(uint8_t*)0x7fff001fee1e = t925;
    *(uint8_t*)0x7fff001fee1d = t926;
    *(uint8_t*)0x7fff001fee1c = t927;
    *(uint8_t*)0x7fff001fee1b = t928;
    *(uint8_t*)0x7fff001fee1a = t929;
    *(uint8_t*)0x7fff001fee19 = t930;
    *(uint64_t*)0x7fff001fee18 = v10803;

    // 0x180f1e25f: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v10845;

    // 0x180f1e26c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t931;
    *(uint8_t*)0x7fff001fed66 = t932;
    *(uint8_t*)0x7fff001fed65 = t933;
    *(uint8_t*)0x7fff001fed64 = t934;
    *(uint8_t*)0x7fff001fed63 = t935;
    *(uint8_t*)0x7fff001fed62 = t936;
    *(uint8_t*)0x7fff001fed61 = t937;
    *(uint64_t*)0x7fff001fed60 = v10865;

    // 0x180f1e2bf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t938;
    *(uint8_t*)0x7fff001fedd6 = t939;
    *(uint8_t*)0x7fff001fedd5 = t940;
    *(uint8_t*)0x7fff001fedd4 = t941;
    *(uint8_t*)0x7fff001fedd3 = t942;
    *(uint8_t*)0x7fff001fedd2 = t943;
    *(uint8_t*)0x7fff001fedd1 = t944;
    *(uint64_t*)0x7fff001fedd0 = v10985;

    // 0x180f1e2c7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11004;

    // 0x180f1e2d8: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t945;
    *(uint8_t*)0x7fff001fee16 = t946;
    *(uint8_t*)0x7fff001fee15 = t947;
    *(uint8_t*)0x7fff001fee14 = t948;
    *(uint8_t*)0x7fff001fee13 = t949;
    *(uint8_t*)0x7fff001fee12 = t950;
    *(uint8_t*)0x7fff001fee11 = t951;
    *(uint64_t*)0x7fff001fee10 = v10834;

    // 0x180f1e2fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t952;
    *(uint8_t*)0x7fff001fedde = t953;
    *(uint8_t*)0x7fff001feddd = t954;
    *(uint8_t*)0x7fff001feddc = t955;
    *(uint8_t*)0x7fff001feddb = t956;
    *(uint8_t*)0x7fff001fedda = t957;
    *(uint8_t*)0x7fff001fedd9 = t958;
    *(uint64_t*)0x7fff001fedd8 = v11092;

    // 0x180f1e3f3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t959;
    *(uint8_t*)0x7fff001fee06 = t960;
    *(uint8_t*)0x7fff001fee05 = t961;
    *(uint8_t*)0x7fff001fee04 = t962;
    *(uint8_t*)0x7fff001fee03 = t963;
    *(uint8_t*)0x7fff001fee02 = t964;
    *(uint8_t*)0x7fff001fee01 = t965;
    *(uint64_t*)0x7fff001fee00 = v11384;

    // 0x180f1e449: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t966;
    *(uint8_t*)0x7fff001fedb6 = t967;
    *(uint8_t*)0x7fff001fedb5 = t968;
    *(uint8_t*)0x7fff001fedb4 = t969;
    *(uint8_t*)0x7fff001fedb3 = t970;
    *(uint8_t*)0x7fff001fedb2 = t971;
    *(uint8_t*)0x7fff001fedb1 = t972;
    *(uint64_t*)0x7fff001fedb0 = v11503;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t973;

    // 0x180f1e46b: cmp rcx, 0x1f
    *(bytes<0>*)<sym> = t974;

    // 0x180f1e473: cmp rcx, rdx
    *(bytes<0>*)<sym> = t975;

    // 0x180f1e476: sbb r10d, 0
    *(bytes<0>*)<sym> = t976;

    // 0x180f1e55c: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v11800;

    // 0x180f1e566: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t977;
    *(uint8_t*)0x7fff001fedae = t978;
    *(uint8_t*)0x7fff001fedad = t979;
    *(uint8_t*)0x7fff001fedac = t980;
    *(uint8_t*)0x7fff001fedab = t981;
    *(uint8_t*)0x7fff001fedaa = t982;
    *(uint8_t*)0x7fff001feda9 = t983;
    *(uint64_t*)0x7fff001feda8 = v11915;

    // 0x180f1e629: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t984;
    *(uint8_t*)0x7fff001fee46 = t985;
    *(uint8_t*)0x7fff001fee45 = t986;
    *(uint8_t*)0x7fff001fee44 = t987;
    *(uint8_t*)0x7fff001fee43 = t988;
    *(uint8_t*)0x7fff001fee42 = t989;
    *(uint8_t*)0x7fff001fee41 = t990;
    *(uint64_t*)0x7fff001fee40 = v12078;

    // 0x180f1e630: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t991;
    *(uint8_t*)0x7fff001fee4e = t992;
    *(uint8_t*)0x7fff001fee4d = t993;
    *(uint8_t*)0x7fff001fee4c = t994;
    *(uint8_t*)0x7fff001fee4b = t995;
    *(uint8_t*)0x7fff001fee4a = t996;
    *(uint8_t*)0x7fff001fee49 = t997;
    *(uint64_t*)0x7fff001fee48 = v12091;

    // 0x180f1e638: mov qword ptr [r14 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t998;
    *(uint8_t*)0x7fff001fee7e = t999;
    *(uint8_t*)0x7fff001fee7d = t1000;
    *(uint8_t*)0x7fff001fee7c = t1001;
    *(uint8_t*)0x7fff001fee7b = t1002;
    *(uint8_t*)0x7fff001fee7a = t1003;
    *(uint8_t*)0x7fff001fee79 = t1004;
    *(uint64_t*)0x7fff001fee78 = v12104;

    // 0x180f1e63c: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1005;
    *(uint8_t*)0x7fff001feebe = t1006;
    *(uint8_t*)0x7fff001feebd = t1007;
    *(uint8_t*)0x7fff001feebc = t1008;
    *(uint8_t*)0x7fff001feebb = t1009;
    *(uint8_t*)0x7fff001feeba = t1010;
    *(uint8_t*)0x7fff001feeb9 = t1011;
    *(uint64_t*)0x7fff001feeb8 = v11269;

    // 0x180f1e644: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t1012;
    *(uint8_t*)0x7fff001feec6 = t1013;
    *(uint8_t*)0x7fff001feec5 = t1014;
    *(uint8_t*)0x7fff001feec4 = t1015;
    *(uint8_t*)0x7fff001feec3 = t1016;
    *(uint8_t*)0x7fff001feec2 = t1017;
    *(uint8_t*)0x7fff001feec1 = t1018;
    *(uint64_t*)0x7fff001feec0 = v12128;

    // 0x180f1e64b: mov qword ptr [r14 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t1019;
    *(uint8_t*)0x7fff001feee6 = t1020;
    *(uint8_t*)0x7fff001feee5 = t1021;
    *(uint8_t*)0x7fff001feee4 = t1022;
    *(uint8_t*)0x7fff001feee3 = t1023;
    *(uint8_t*)0x7fff001feee2 = t1024;
    *(uint8_t*)0x7fff001feee1 = t1025;
    *(uint64_t*)0x7fff001feee0 = v11449;

    // 0x180f1e656: mov qword ptr [r14 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t1026;
    *(uint8_t*)0x7fff001feefe = t1027;
    *(uint8_t*)0x7fff001feefd = t1028;
    *(uint8_t*)0x7fff001feefc = t1029;
    *(uint8_t*)0x7fff001feefb = t1030;
    *(uint8_t*)0x7fff001feefa = t1031;
    *(uint8_t*)0x7fff001feef9 = t1032;
    *(uint64_t*)0x7fff001feef8 = v12152;

    // 0x180f1e65d: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1033;
    *(uint8_t*)0x7fff001fef0e = t1034;
    *(uint8_t*)0x7fff001fef0d = t1035;
    *(uint8_t*)0x7fff001fef0c = t1036;
    *(uint8_t*)0x7fff001fef0b = t1037;
    *(uint8_t*)0x7fff001fef0a = t1038;
    *(uint8_t*)0x7fff001fef09 = t1039;
    *(uint64_t*)0x7fff001fef08 = v11638;

    // 0x180f1e664: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1040;
    *(uint8_t*)0x7fff001fef36 = t1041;
    *(uint8_t*)0x7fff001fef35 = t1042;
    *(uint8_t*)0x7fff001fef34 = t1043;
    *(uint8_t*)0x7fff001fef33 = t1044;
    *(uint8_t*)0x7fff001fef32 = t1045;
    *(uint8_t*)0x7fff001fef31 = t1046;
    *(uint64_t*)0x7fff001fef30 = v11750;

    // 0x180f1e66b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1047;
    *(uint8_t*)0x7fff001fef3e = t1048;
    *(uint8_t*)0x7fff001fef3d = t1049;
    *(uint8_t*)0x7fff001fef3c = t1050;
    *(uint8_t*)0x7fff001fef3b = t1051;
    *(uint8_t*)0x7fff001fef3a = t1052;
    *(uint8_t*)0x7fff001fef39 = t1053;
    *(uint64_t*)0x7fff001fef38 = v11820;

    // 0x180f1e679: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1054;
    *(uint8_t*)0x7fff001fef66 = t1055;
    *(uint8_t*)0x7fff001fef65 = t1056;
    *(uint8_t*)0x7fff001fef64 = t1057;
    *(uint8_t*)0x7fff001fef63 = t1058;
    *(uint8_t*)0x7fff001fef62 = t1059;
    *(uint8_t*)0x7fff001fef61 = t1060;
    *(uint64_t*)0x7fff001fef60 = v12198;

    // 0x180f1e680: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t1061;
    *(uint8_t*)0x7fff001fefb6 = t1062;
    *(uint8_t*)0x7fff001fefb5 = t1063;
    *(uint8_t*)0x7fff001fefb4 = t1064;
    *(uint8_t*)0x7fff001fefb3 = t1065;
    *(uint8_t*)0x7fff001fefb2 = t1066;
    *(uint8_t*)0x7fff001fefb1 = t1067;
    *(uint64_t*)0x7fff001fefb0 = v11994;

    // 0x180f1e68f: movzx eax, al
    *(bytes<0>*)<sym> = t1068;
    *(bytes<0>*)<sym> = t1069;

    // 0x180f1e6b0: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1070;
    *(uint8_t*)0x7fff001fefbe = t1071;
    *(uint8_t*)0x7fff001fefbd = t1072;
    *(uint8_t*)0x7fff001fefbc = t1073;
    *(uint8_t*)0x7fff001fefbb = t1074;
    *(uint8_t*)0x7fff001fefba = t1075;
    *(uint8_t*)0x7fff001fefb9 = t1076;
    *(uint64_t*)0x7fff001fefb8 = v12271;

    // 0x180f1e6c9: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1077;
    *(uint8_t*)0x7fff001fefde = t1078;
    *(uint8_t*)0x7fff001fefdd = t1079;
    *(uint8_t*)0x7fff001fefdc = t1080;
    *(uint8_t*)0x7fff001fefdb = t1081;
    *(uint8_t*)0x7fff001fefda = t1082;
    *(uint8_t*)0x7fff001fefd9 = t1083;
    *(uint64_t*)0x7fff001fefd8 = v12304;

    // 0x180f1e756: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1084;
    *(uint8_t*)0x7fff001fefe6 = t1085;
    *(uint8_t*)0x7fff001fefe5 = t1086;
    *(uint8_t*)0x7fff001fefe4 = t1087;
    *(uint8_t*)0x7fff001fefe3 = t1088;
    *(uint8_t*)0x7fff001fefe2 = t1089;
    *(uint8_t*)0x7fff001fefe1 = t1090;
    *(uint64_t*)0x7fff001fefe0 = v12434;

    // 0x180f1e764: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1091;
    *(uint8_t*)0x7fff001fefee = t1092;
    *(uint8_t*)0x7fff001fefed = t1093;
    *(uint8_t*)0x7fff001fefec = t1094;
    *(uint8_t*)0x7fff001fefeb = t1095;
    *(uint8_t*)0x7fff001fefea = t1096;
    *(uint8_t*)0x7fff001fefe9 = t1097;
    *(uint64_t*)0x7fff001fefe8 = v12453;

    // 0x1803e0e98: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803e0e9d;

    // 0x1803e0ea5: call 0x1801b1d24
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0eaa;

    // 0x1801b1d24: push r15
    *(uint8_t*)0x7fff001feff7 = t1098;
    *(uint8_t*)0x7fff001feff6 = t1099;
    *(uint8_t*)0x7fff001feff5 = t1100;
    *(uint8_t*)0x7fff001feff4 = t1101;
    *(uint8_t*)0x7fff001feff3 = t1102;
    *(uint8_t*)0x7fff001feff2 = t1103;
    *(uint8_t*)0x7fff001feff1 = t1104;
    *(uint64_t*)0x7fff001feff0 = v12706;

    // 0x1801b1d26: push r14
    *(uint8_t*)0x7fff001fefef = t1105;
    *(uint8_t*)0x7fff001fefee = t1106;
    *(uint8_t*)0x7fff001fefed = t1107;
    *(uint8_t*)0x7fff001fefec = t1108;
    *(uint8_t*)0x7fff001fefeb = t1109;
    *(uint8_t*)0x7fff001fefea = t1110;
    *(uint8_t*)0x7fff001fefe9 = t1111;
    *(uint64_t*)0x7fff001fefe8 = v12710;

    // 0x1801b1d28: push r13
    *(uint8_t*)0x7fff001fefe7 = t1112;
    *(uint8_t*)0x7fff001fefe6 = t1113;
    *(uint8_t*)0x7fff001fefe5 = t1114;
    *(uint8_t*)0x7fff001fefe4 = t1115;
    *(uint8_t*)0x7fff001fefe3 = t1116;
    *(uint8_t*)0x7fff001fefe2 = t1117;
    *(uint8_t*)0x7fff001fefe1 = t1118;
    *(uint64_t*)0x7fff001fefe0 = v12730;

    // 0x1801b1d2a: push r12
    *(uint8_t*)0x7fff001fefdf = t1119;
    *(uint8_t*)0x7fff001fefde = t1120;
    *(uint8_t*)0x7fff001fefdd = t1121;
    *(uint8_t*)0x7fff001fefdc = t1122;
    *(uint8_t*)0x7fff001fefdb = t1123;
    *(uint8_t*)0x7fff001fefda = t1124;
    *(uint8_t*)0x7fff001fefd9 = t1125;
    *(uint64_t*)0x7fff001fefd8 = v12720;

    // 0x1801b1d2c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1126;
    *(uint8_t*)0x7fff001fefd6 = t1127;
    *(uint8_t*)0x7fff001fefd5 = t1128;
    *(uint8_t*)0x7fff001fefd4 = t1129;
    *(uint8_t*)0x7fff001fefd3 = t1130;
    *(uint8_t*)0x7fff001fefd2 = t1131;
    *(uint8_t*)0x7fff001fefd1 = t1132;
    *(uint64_t*)0x7fff001fefd0 = v12726;

    // 0x1801b1d2d: push rdi
    *(uint8_t*)0x7fff001fefcf = t1133;
    *(uint8_t*)0x7fff001fefce = t1134;
    *(uint8_t*)0x7fff001fefcd = t1135;
    *(uint8_t*)0x7fff001fefcc = t1136;
    *(uint8_t*)0x7fff001fefcb = t1137;
    *(uint8_t*)0x7fff001fefca = t1138;
    *(uint8_t*)0x7fff001fefc9 = t1139;
    *(uint64_t*)0x7fff001fefc8 = v12684;

    // 0x1801b1d2e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1140;
    *(uint8_t*)0x7fff001fefc6 = t1141;
    *(uint8_t*)0x7fff001fefc5 = t1142;
    *(uint8_t*)0x7fff001fefc4 = t1143;
    *(uint8_t*)0x7fff001fefc3 = t1144;
    *(uint8_t*)0x7fff001fefc2 = t1145;
    *(uint8_t*)0x7fff001fefc1 = t1146;
    *(uint64_t*)0x7fff001fefc0 = v12740;

    // 0x1801b1d2f: push rbx
    *(uint8_t*)0x7fff001fefbf = t1147;
    *(uint8_t*)0x7fff001fefbe = t1148;
    *(uint8_t*)0x7fff001fefbd = t1149;
    *(uint8_t*)0x7fff001fefbc = t1150;
    *(uint8_t*)0x7fff001fefbb = t1151;
    *(uint8_t*)0x7fff001fefba = t1152;
    *(uint8_t*)0x7fff001fefb9 = t1153;
    *(uint64_t*)0x7fff001fefb8 = v12718;

    // 0x1801b1dae: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v12974;

    // 0x1801b1dbe: call 0x18022e0a0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0x1b;
    *(uint8_t*)0x7fff001fecb9 = 0x1d;
    *(uint64_t*)0x7fff001fecb8 = 0x1801b1dc3;

    // 0x18022e0a0: push rbx
    *(uint8_t*)0x7fff001fecb7 = t1147;
    *(uint8_t*)0x7fff001fecb6 = t1148;
    *(uint8_t*)0x7fff001fecb5 = t1149;
    *(uint8_t*)0x7fff001fecb4 = t1150;
    *(uint8_t*)0x7fff001fecb3 = t1151;
    *(uint8_t*)0x7fff001fecb2 = t1152;
    *(uint8_t*)0x7fff001fecb1 = t1153;
    *(uint64_t*)0x7fff001fecb0 = v12718;

    // 0x18022e0ac: test rcx, rcx
    *(bytes<0>*)<sym> = v12989;

    // 0x18022e0bd: test rbx, rbx
    *(bytes<0>*)<sym> = v13035;

    // 0x18022e0c6: test r8, r8
    *(bytes<0>*)<sym> = v12870;

    // 0x18022e0cf: test r9, r9
    *(bytes<0>*)<sym> = v12967;

    // 0x18022e0e8: mov byte ptr [rcx], 0
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecaf = 0x0;

    // 0x18022e0f4: test r11, r11
    *(bytes<0>*)<sym> = v13023;

    // 0x18022e0f7: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fec87 = t1154;
    *(uint8_t*)0x7fff001fec86 = t1155;
    *(uint8_t*)0x7fff001fec85 = t1156;
    *(uint8_t*)0x7fff001fec84 = t1157;
    *(uint8_t*)0x7fff001fec83 = t1158;
    *(uint8_t*)0x7fff001fec82 = t1159;
    *(uint8_t*)0x7fff001fec81 = t1160;
    *(uint64_t*)0x7fff001fec80 = v13025;

    // 0x18022e101: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fec97 = t1161;
    *(uint8_t*)0x7fff001fec96 = t1162;
    *(uint8_t*)0x7fff001fec95 = t1163;
    *(uint8_t*)0x7fff001fec94 = t1164;
    *(uint8_t*)0x7fff001fec93 = t1165;
    *(uint8_t*)0x7fff001fec92 = t1166;
    *(uint8_t*)0x7fff001fec91 = t1167;
    *(uint64_t*)0x7fff001fec90 = v12870;

    // 0x18022e10a: mov qword ptr [rsp + 0x58], r9
    *(uint8_t*)0x7fff001fec9f = t1168;
    *(uint8_t*)0x7fff001fec9e = t1169;
    *(uint8_t*)0x7fff001fec9d = t1170;
    *(uint8_t*)0x7fff001fec9c = t1171;
    *(uint8_t*)0x7fff001fec9b = t1172;
    *(uint8_t*)0x7fff001fec9a = t1173;
    *(uint8_t*)0x7fff001fec99 = t1174;
    *(uint64_t*)0x7fff001fec98 = v12967;

    // 0x18022e112: mov byte ptr [rsp + 0x6c], 0xff
    *(uint8_t*)0x7fff001fecac = 0xff;

    // 0x18022e11c: mov byte ptr [rcx], 0
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;

    // 0x18022e128: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xed;
    *(uint64_t*)0x7fff001fec88 = v14056;

    // 0x18022e135: mov byte ptr [rcx], 0
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;

    // 0x18022e147: mov dword ptr [rbx], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18022e159: mov byte ptr [rbx + 0x15], al
    *(uint8_t*)0x7fff001fed8d = 0x10;

    // 0x1802302e8: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001fec47 = t1140;
    *(uint8_t*)0x7fff001fec46 = t1141;
    *(uint8_t*)0x7fff001fec45 = t1142;
    *(uint8_t*)0x7fff001fec44 = t1143;
    *(uint8_t*)0x7fff001fec43 = t1144;
    *(uint8_t*)0x7fff001fec42 = t1145;
    *(uint8_t*)0x7fff001fec41 = t1146;
    *(uint64_t*)0x7fff001fec40 = v12740;

    // 0x1802302ed: mov qword ptr [rsp + 0x10], r14
    *(uint8_t*)0x7fff001fec4f = t1105;
    *(uint8_t*)0x7fff001fec4e = t1106;
    *(uint8_t*)0x7fff001fec4d = t1107;
    *(uint8_t*)0x7fff001fec4c = t1108;
    *(uint8_t*)0x7fff001fec4b = t1109;
    *(uint8_t*)0x7fff001fec4a = t1110;
    *(uint8_t*)0x7fff001fec49 = t1111;
    *(uint64_t*)0x7fff001fec48 = v12710;

    // 0x180230312: cmp byte ptr [r9 + 8], 0xf
    *(bytes<0>*)<sym> = 0xf1;

    // 0x18023031d: cmp qword ptr [r8 + 0x18], 0
    *(bytes<0>*)<sym> = v12967;

    // 0x18023032f: cmp cl, 0x65
    *(bytes<0>*)<sym> = 0x9b;

    // 0x180230339: test al, 0xe7
    *(bytes<0>*)<sym> = 0xc2;

    // 0x18023033d: cmp cl, 0x64
    *(bytes<0>*)<sym> = 0x9c;

    // 0x1802303a7: cmp dword ptr [rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802303b4: cmp al, 0x40
    *(bytes<0>*)<sym> = 0xc0;

    // 0x18023043d: test qword ptr [r9 + 0x20], rbp
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230451: test qword ptr [r9 + 0x20], r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230465: test r11b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802304e0: cmp dword ptr [rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18022e161: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x18022e16d: call 0x180230fbc
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x80;
    *(uint8_t*)0x7fff001fec3a = 0x22;
    *(uint8_t*)0x7fff001fec39 = 0xe1;
    *(uint64_t*)0x7fff001fec38 = 0x18022e172;

    // 0x180230fbc: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xed;
    *(uint64_t*)0x7fff001fec40 = v13035;

    // 0x180230fc1: push rbp
    *(uint8_t*)0x7fff001fec37 = t1175;
    *(uint8_t*)0x7fff001fec36 = t1176;
    *(uint8_t*)0x7fff001fec35 = t1177;
    *(uint8_t*)0x7fff001fec34 = t1178;
    *(uint8_t*)0x7fff001fec33 = t1179;
    *(uint8_t*)0x7fff001fec32 = t1180;
    *(uint8_t*)0x7fff001fec31 = t1181;
    *(uint64_t*)0x7fff001fec30 = v21494;

    // 0x180230fc2: push rsi
    *(uint8_t*)0x7fff001fec2f = t1182;
    *(uint8_t*)0x7fff001fec2e = t1183;
    *(uint8_t*)0x7fff001fec2d = t1184;
    *(uint8_t*)0x7fff001fec2c = t1185;
    *(uint8_t*)0x7fff001fec2b = t1186;
    *(uint8_t*)0x7fff001fec2a = t1187;
    *(uint8_t*)0x7fff001fec29 = t1188;
    *(uint64_t*)0x7fff001fec28 = v12868;

    // 0x180230fc3: push rdi
    *(uint8_t*)0x7fff001fec27 = t1189;
    *(uint8_t*)0x7fff001fec26 = t1190;
    *(uint8_t*)0x7fff001fec25 = t1191;
    *(uint8_t*)0x7fff001fec24 = t1192;
    *(uint8_t*)0x7fff001fec23 = t1193;
    *(uint8_t*)0x7fff001fec22 = t1194;
    *(uint8_t*)0x7fff001fec21 = t1195;
    *(uint64_t*)0x7fff001fec20 = v12951;

    // 0x180230fc4: push r12
    *(uint8_t*)0x7fff001fec1f = t1119;
    *(uint8_t*)0x7fff001fec1e = t1120;
    *(uint8_t*)0x7fff001fec1d = t1121;
    *(uint8_t*)0x7fff001fec1c = t1122;
    *(uint8_t*)0x7fff001fec1b = t1123;
    *(uint8_t*)0x7fff001fec1a = t1124;
    *(uint8_t*)0x7fff001fec19 = t1125;
    *(uint64_t*)0x7fff001fec18 = v12720;

    // 0x180230fc6: push r13
    *(uint8_t*)0x7fff001fec17 = t1112;
    *(uint8_t*)0x7fff001fec16 = t1113;
    *(uint8_t*)0x7fff001fec15 = t1114;
    *(uint8_t*)0x7fff001fec14 = t1115;
    *(uint8_t*)0x7fff001fec13 = t1116;
    *(uint8_t*)0x7fff001fec12 = t1117;
    *(uint8_t*)0x7fff001fec11 = t1118;
    *(uint64_t*)0x7fff001fec10 = v12730;

    // 0x180230fc8: push r14
    *(uint8_t*)0x7fff001fec0f = t1196;
    *(uint8_t*)0x7fff001fec0e = t1197;
    *(uint8_t*)0x7fff001fec0d = t1198;
    *(uint8_t*)0x7fff001fec0c = t1199;
    *(uint8_t*)0x7fff001fec0b = t1200;
    *(uint8_t*)0x7fff001fec0a = t1201;
    *(uint8_t*)0x7fff001fec09 = t1202;
    *(uint64_t*)0x7fff001fec08 = v21496;

    // 0x180230fca: push r15
    *(uint8_t*)0x7fff001fec07 = t1203;
    *(uint8_t*)0x7fff001fec06 = t1204;
    *(uint8_t*)0x7fff001fec05 = t1205;
    *(uint8_t*)0x7fff001fec04 = t1206;
    *(uint8_t*)0x7fff001fec03 = t1207;
    *(uint8_t*)0x7fff001fec02 = t1208;
    *(uint8_t*)0x7fff001fec01 = t1209;
    *(uint64_t*)0x7fff001fec00 = v12944;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x18023101c: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x18023102e: test r14d, r14d
    *(bytes<0>*)<sym> = 0x4;

    // 0x180230750: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xed;
    *(uint64_t*)0x7fff001febd0 = v21640;

    // 0x180230755: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xec;
    *(uint64_t*)0x7fff001febe0 = v21642;

    // 0x18023075a: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v21656;

    // 0x18023075f: push rbp
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xec;
    *(uint64_t*)0x7fff001febc0 = v21619;

    // 0x180230760: push r14
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21654;

    // 0x180230762: push r15
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21638;

    // 0x18023077a: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802307b1: call 0x18022e204
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x80;
    *(uint8_t*)0x7fff001feb8a = 0x23;
    *(uint8_t*)0x7fff001feb89 = 0x7;
    *(uint64_t*)0x7fff001feb88 = 0x1802307b6;

    // 0x18022e204: cmp byte ptr [rdx + 8], 0xf
    *(bytes<0>*)<sym> = 0xf1;

    // 0x18022e213: cmp qword ptr [rcx + 0x18], 0
    *(bytes<0>*)<sym> = v12967;

    // 0x18022e225: mov byte ptr [r8], cl
    *(uint8_t*)0x7fff001fed8c = 0x0;

    // 0x18022e228: inc qword ptr [r9 + 0x10]
    *(uint8_t*)0x7fff001fec97 = t1210;
    *(uint8_t*)0x7fff001fec96 = t1211;
    *(uint8_t*)0x7fff001fec95 = t1212;
    *(uint8_t*)0x7fff001fec94 = t1213;
    *(uint8_t*)0x7fff001fec93 = t1214;
    *(uint8_t*)0x7fff001fec92 = t1215;
    *(uint8_t*)0x7fff001fec91 = t1216;
    *(uint64_t*)0x7fff001fec90 = t484;

    // 0x18022e22f: dec qword ptr [r9 + 0x18]
    *(uint8_t*)0x7fff001fec9f = t1217;
    *(uint8_t*)0x7fff001fec9e = t1218;
    *(uint8_t*)0x7fff001fec9d = t1219;
    *(uint8_t*)0x7fff001fec9c = t1220;
    *(uint8_t*)0x7fff001fec9b = t1221;
    *(uint8_t*)0x7fff001fec9a = t1222;
    *(uint8_t*)0x7fff001fec99 = t1223;
    *(uint64_t*)0x7fff001fec98 = t1224;

    // 0x1802307b6: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802307c1: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230832: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffff3b;

    // 0x1802313fe: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802398b0: cmp r8d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x1802398c0: cmp r8d, 8
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180231514: test r14b, r14b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x18023101c: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180230a5c: cmp byte ptr [rdx + 0x102], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180230a70: mov byte ptr [rdx + 0x102], al
    *(uint8_t*)0x7fff001fee7a = 0x1;

    // 0x180230a76: call 0x18022e204
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x80;
    *(uint8_t*)0x7fff001feb9a = 0x23;
    *(uint8_t*)0x7fff001feb99 = 0xa;
    *(uint64_t*)0x7fff001feb98 = 0x180230a7b;

    // 0x18022e204: cmp byte ptr [rdx + 8], 0xf
    *(bytes<0>*)<sym> = 0xf2;

    // 0x18022e213: cmp qword ptr [rcx + 0x18], 0
    *(bytes<0>*)<sym> = t1224;

    // 0x18022e225: mov byte ptr [r8], cl
    *(uint8_t*)0x7fff001febd8 = 0x0;

    // 0x18022e228: inc qword ptr [r9 + 0x10]
    *(uint8_t*)0x7fff001fec97 = t1225;
    *(uint8_t*)0x7fff001fec96 = t1226;
    *(uint8_t*)0x7fff001fec95 = t1227;
    *(uint8_t*)0x7fff001fec94 = t1228;
    *(uint8_t*)0x7fff001fec93 = t1229;
    *(uint8_t*)0x7fff001fec92 = t1230;
    *(uint8_t*)0x7fff001fec91 = t1231;
    *(uint64_t*)0x7fff001fec90 = t1232;

    // 0x18022e22f: dec qword ptr [r9 + 0x18]
    *(uint8_t*)0x7fff001fec9f = t1233;
    *(uint8_t*)0x7fff001fec9e = t1234;
    *(uint8_t*)0x7fff001fec9d = t1235;
    *(uint8_t*)0x7fff001fec9c = t1236;
    *(uint8_t*)0x7fff001fec9b = t1237;
    *(uint8_t*)0x7fff001fec9a = t1238;
    *(uint8_t*)0x7fff001fec99 = t1239;
    *(uint64_t*)0x7fff001fec98 = t1240;

    // 0x180230a7b: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x180230a83: or qword ptr [rdx + 0x20], 1
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = 0x1;

    // 0x180230a8d: mov byte ptr [rdx + 0xff], al
    *(uint8_t*)0x7fff001fee77 = 0x0;

    // 0x180230aa3: mov byte ptr [rdx + 0x101], cl
    *(uint8_t*)0x7fff001fee79 = 0x0;

    // 0x1802313c9: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802313d1: cmp word ptr [rbp - 0x10], r11w
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x1802313fe: test eax, eax
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1802398b0: cmp r8d, 0xf
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x1802398c0: cmp r8d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180231514: test r14b, r14b
    *(bytes<0>*)<sym> = 0x8;

    // 0x180231007: mov word ptr [rbp - 0x10], r12w
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint16_t*)0x7fff001febf0 = 0x0;

    // 0x18023100c: cmp r14d, 0xf
    *(bytes<0>*)<sym> = 0x72;

    // 0x18023140b: cmp r14d, 0x17
    *(bytes<0>*)<sym> = 0x6a;

    // 0x1802314bd: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x64;

    // 0x180231534: call 0x180239ba8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x80;
    *(uint8_t*)0x7fff001febca = 0x23;
    *(uint8_t*)0x7fff001febc9 = 0x15;
    *(uint64_t*)0x7fff001febc8 = 0x180231539;

    // 0x180239bab: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180239c1b: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x80;
    *(uint8_t*)0x7fff001fec52 = 0x2a;
    *(uint8_t*)0x7fff001fec51 = 0xc3;
    *(uint64_t*)0x7fff001fec50 = v22673;

    // 0x18023154e: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180231553: cmp eax, 3
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x180231558: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023159b: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18023159f: mov byte ptr [rbx + 0x16], 8
    *(uint8_t*)0x7fff001fed8e = 0x8;

    // 0x1802315b4: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1802315b9: cmp eax, 3
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x1802315be: test eax, eax
    *(bytes<0>*)<sym> = 0x0;
```
