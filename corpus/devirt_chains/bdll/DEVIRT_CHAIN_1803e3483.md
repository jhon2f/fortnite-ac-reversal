# Devirtualized pseudocode — chain bdll_1803e3483

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e3483` |
| seed | `0x7515d0dc79dc9d85` |
| insns_emulated | `4000` |
| expected_insns | `1165` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1815bd88a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3408 |
| raw mem_writes | 3815 |
| stmts after lifting | 7223 |
| constant-only writes before fold | 5173 |
| constant-only writes after fold  | 5173 |
| byte-stores coalesced | 470 |
| stmts killed by DCE | 3393 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xe9
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe720
   rip = 0x1815bd88e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v2948 ^ v2946)
    t4 = (v2950 * v2946)
    t5 = (v2980 >> 0x22)
    t6 = concat(extract<63:8>(v2247), 0x1)
    t7 = (v2998 >> 0x20)
    t8 = zext<?>(v3007)
    t9 = (v3000 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
   t10 = (v3010 ^ v2957)
   t11 = (v3051 ^ v3049)
   t12 = (v3053 * v3049)
   t13 = (v3064 >> 0x22)
   t14 = (v3042 * v2946)
   t15 = (v3079 >> 0x20)
   t16 = zext<?>(v3088)
   t17 = (v3081 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t18 = (v3091 ^ v3060)
   t19 = (v3098 * v3049)
   t20 = (v3105 ^ v3075)
   t21 = (v3118 ^ v3116)
   t22 = (v3131 * v3116)
   t23 = (v3142 >> 0x22)
   t24 = (v3157 ^ v3109)
   t25 = (v3166 >> 0x20)
   t26 = zext<?>(v3175)
   t27 = (v3168 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t28 = (v3178 ^ v3138)
   t29 = (v3185 * v3116)
   t30 = (v3192 ^ v3075)
   t31 = (v3214 ^ v3207)
   t32 = (v3216 | v3159)
   t33 = concat(0x0, ((v3235 == 1) ? 0x1 : 0x0))
   t34 = (v3241 ^ v3239)
   t35 = (v3243 * v3239)
   t36 = (v3254 >> 0x22)
   t37 = (v3265 >> 0x20)
   t38 = zext<?>(v3274)
   t39 = (v3267 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t40 = (v3277 ^ v3250)
   t41 = (v3284 * v3239)
   t42 = (v3291 ^ v3075)
   t43 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3316)
   t45 = (v3337 * v3335)
   t46 = (v3354 * v3339)
   t47 = (v3356 - v3335)
   t48 = (v3381 + v3360)
   t49 = (v3402 + v3360)
   t50 = (v3425 - v3379)
   t51 = zext<?>(v3495)
   t52 = zext<?>(v3498)
   t53 = zext<?>(v3515)
   t54 = zext<?>(v3518)
   t55 = (v3526 >> 0x1b)
   t56 = zext<?>(v3559)
   t57 = zext<?>(v3562)
   t58 = zext<?>(v3589)
   t59 = zext<?>(v3592)
   t60 = (v3593 << 0x1b)
   t61 = (v3519 | v3603)
   t62 = zext<?>(v3617)
   t63 = (v3625 >> 0x36)
   t64 = concat(extract<63:16>(v3627), (extract<15:0>(v3627) + zext<?>(v3647)))
   t65 = zext<?>(v3662)
   t66 = (v3663 << 0x36)
   t67 = (v3610 & v3672)
   t68 = (v3674 | v3665)
   t69 = (v3688 - v3681)
   t70 = zext<?>(v3715)
   t71 = zext<?>(v3718)
   t72 = (v3726 >> 0x1b)
   t73 = concat(0x0, ((v3757 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v3765)
   t75 = (v3774 << 0x1b)
   t76 = (v3719 | v3776)
   t77 = (v3790 >> 0x36)
   t78 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v3815)
   t80 = zext<?>(v3823)
   t81 = (v3824 << 0x36)
   t82 = (v3783 & v3672)
   t83 = (v3839 - v3423)
   t84 = (v3846 + v3832)
   t85 = (v4495 - v4178)
   t86 = (v4511 + v4503)
   t87 = (v4681 - v4683)
   t88 = (v4697 - v4693)
   t89 = (v4713 + v4705)
   t90 = (v4178 + v4683)
   t91 = (v4693 + v4683)
   t92 = zext<?>(v4915)
   t93 = zext<?>(v4920)
   t94 = zext<?>(v4938)
   t95 = zext<?>(v4947)
   t96 = (v4939 << 0x1b)
   t97 = (v4921 | v4955)
   t98 = concat(extract<63:16>(v4977), (extract<15:0>(v4977) + zext<?>(v4971)))
   t99 = (v4962 & v4987)
  t100 = zext<?>(v4997)
  t101 = (v4998 << 0x36)
  t102 = (v4989 - v4749)
  t103 = (v5007 + v5000)
  t104 = (v5015 - v4911)
  t105 = (v5033 + v4911)
  t106 = (v5037 + v2782)
  t107 = (v5045 + 0xffffffffffffff00)
  t108 = -(v5037)
  t109 = (v5067 ^ v5204)
  t110 = (v5206 * v5204)
  t111 = (v5217 >> 0x22)
  t112 = (v5236 >> 0x20)
  t113 = zext<?>(v5247)
  t114 = (v5240 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
  t115 = (v5250 ^ v5238)
  t116 = (v5298 * v5204)
  t117 = (v5323 ^ v3075)
  t118 = (v5524 + v5327)
  t119 = (v5526 * v3317)
  t120 = (v5560 - v5534)
  t121 = (v5570 + v5534)
  t122 = (v5803 - v5795)
  t123 = (v5817 ^ v5813)
  t124 = (v5819 * v5813)
  t125 = (v5849 >> 0x3c)
  t126 = (v5860 + v5805)
  t127 = (v5870 >> 0x20)
  t128 = zext<?>(v5879)
  t129 = (v5872 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
  t130 = (v5891 ^ v5889)
  t131 = (v5893 * v5889)
  t132 = (v5904 >> 0x3c)
  t133 = (v5927 >> 0x20)
  t134 = zext<?>(v5936)
  t135 = (v5929 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
  t136 = (v5882 ^ v5826)
  t137 = (v5946 * v5813)
  t138 = (v5939 ^ v5900)
  t139 = (v5966 ^ v5964)
  t140 = (v5968 * v5964)
  t141 = (v5979 >> 0x3c)
  t142 = (v5957 * v5889)
  t143 = (v5953 ^ v5990)
  t144 = (v6001 >> 0x20)
  t145 = zext<?>(v6010)
  t146 = (v6003 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
  t147 = (v6020 ^ v5994)
  t148 = (v6013 ^ v5975)
  t149 = (v6029 * v5964)
  t150 = (v6036 ^ v5990)
  t151 = (v6047 ^ v6040)
  t152 = (v6065 - v5919)
  t153 = (v6049 | v6022)
  t154 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
  t155 = (v6103 ^ v6101)
  t156 = (v6105 * v6101)
  t157 = (v6116 >> 0x3c)
  t158 = concat(0x0, (((v6097 == 1) ? 0x1 : 0x0) & 0x1))
  t159 = (v6134 >> 0x20)
  t160 = zext<?>(v6143)
  t161 = (v6136 >> (zext<64>(extract<7:0>(v6120)) & 0x3f))
  t162 = (v6146 ^ v6112)
  t163 = (v6153 * v6101)
  t164 = (v6160 ^ v5990)
  t165 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
  t166 = (v6194 ^ v6192)
  t167 = (v6196 * v6192)
  t168 = (v6207 >> 0x3c)
  t169 = (v6218 >> 0x20)
  t170 = zext<?>(v6227)
  t171 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t172 = (v6230 ^ v6203)
  t173 = (v6237 * v6192)
  t174 = (v6244 ^ v5990)
  t175 = (v6266 - v5919)
  t176 = (v6268 - v6088)
  t177 = (v6314 + v6276)
  t178 = zext<?>(v6343)
  t179 = zext<?>(v6346)
  t180 = (v6316 * v6354)
  t181 = (v5919 + v6088)
  t182 = (v6611 + v6589)
  t183 = (v6621 - v6613)
  t184 = (v6663 - v6655)
  t185 = (v5919 + v4307)
  t186 = (v6673 + v6088)
  t187 = (v6681 + v6589)
  t188 = (v6705 + v6697)
  t189 = (v6760 * v6762)
  t190 = (v6922 * v6924)
  t191 = (v6938 - v6955)
  t192 = (v6988 - v6981)
  t193 = (v6990 + v6998)
  t194 = (v6888 * v7000)
  t195 = (v6981 + v7008)
  t196 = (v7016 - v7023)
  t197 = (v7039 + v7031)
  t198 = (v7064 - v7023)
  t199 = (v7066 - v7060)
  t200 = (v7074 + v6998)
  t201 = (v7012 - v7008)
  t202 = (v7090 - v7060)
  t203 = (v7122 - v7118)
  t204 = (v7130 * v7109)
  t205 = (v7109 | v7116)
  t206 = (v6969 * v7142)
  t207 = (v7160 + v6961)
  t208 = (v7172 * v3339)
  t209 = (v7178 + v3713)
  t210 = (v7174 + v7192)
  t211 = (v7194 + v7202)
  t212 = (v7214 - v7202)
  t213 = (v7224 - v7202)
  t214 = (v7184 - v7202)
  t215 = (v7206 + v7242)
  t216 = (v7226 - v7242)
  t217 = (v7234 - v7242)
  t218 = (v7270 * v6593)
  t219 = (v7246 + v7272)
  t220 = (v7262 - v7272)
  t221 = (v7254 - v7272)
  t222 = (v7060 + v7023)
  t223 = (v7347 + v7118)
  t224 = (v7363 + v7355)
  t225 = (v7365 + v7138)
  t226 = concat(extract<63:8>(v7023), 0x0)
  t227 = zext<?>(v7403)
  t228 = concat(extract<63:8>(v7404), 0x50)
  t229 = concat(extract<63:8>(v7345), 0x1)
  t230 = concat(extract<63:8>(v7345), 0x0)
  t231 = (v7516 * v7509)
  t232 = (v7522 + v7518)
  t233 = (v7572 * v7574)
  t234 = (v7590 * v7580)
  t235 = (v7596 - v7592)
  t236 = (v7580 - v7592)
  t237 = (v7616 + v7612)
  t238 = (v7624 - v7612)
  t239 = (v7640 * v7507)
  t240 = (v7648 + v7632)
  t241 = (v7901 & v7897)
  t242 = (0x58 + v7899)
  t243 = (v7910 & v7897)
  t244 = (v7899 >> 0x24)
  t245 = zext<?>(v7934)
  t246 = (v7935 << 0x24)
  t247 = (v7954 | v7912)
  t248 = (v7970 * v7961)
  t249 = (v7968 - v7422)
  t250 = (v7972 - v7422)
  t251 = (v7990 - v7984)
  t252 = (v7422 + v8010)
  t253 = -(v8010)
  t254 = (v8026 * v7507)
  t255 = (v8034 + v8018)
  t256 = (v8137 * v7509)
  t257 = (v8143 + v8139)
  t258 = (v8170 - v8168)
  t259 = (v8180 + v8172)
  t260 = (v8196 - v8194)
  t261 = (v8206 + v8198)
  t262 = (v8208 * v8216)
  t263 = (v8194 + v8218)
  t264 = (v8230 - v8222)
  t265 = (v8240 + v4307)
  t266 = (v8250 + v8218)
  t267 = (v8266 + v8258)
  t268 = (v8301 * v7588)
  t269 = (v8307 * v7588)
  t270 = (v8313 + v8309)
  t271 = (v8309 - v8323)
  t272 = (v8335 + v8327)
  t273 = (v8357 + v8349)
  t274 = (v8349 - v8367)
  t275 = (v8379 + v8371)
  t276 = (v8381 * v8216)
  t277 = (v8371 - v8389)
  t278 = (v8401 + v8393)
  t279 = (v8423 + v8415)
  t280 = (v8303 + v2794)
  t281 = (v8437 + v8323)
  t282 = (v8453 + v8367)
  t283 = (v8461 + v8389)
  t284 = (v8485 + v6741)
  t285 = (v8501 + v8493)
  t286 = (v8655 * v8653)
  t287 = (v8661 >> 0x20)
  t288 = (v8670 >> 0x3c)
  t289 = (v8663 >> (zext<64>(extract<7:0>(v8672)) & 0x3f))
  t290 = (v8679 ^ v8657)
  t291 = (v8686 * v8653)
  t292 = (v8693 ^ v8651)
  t293 = (v8706 * v8697)
  t294 = (v8712 ^ v8708)
  t295 = (v9568 - v9504)
  t296 = (v9578 - v9512)
  t297 = (v9590 ^ v9588)
  t298 = (v9592 * v9588)
  t299 = (v9620 >> 0x3c)
  t300 = (v9631 + v9580)
  t301 = (v9645 >> 0x20)
  t302 = zext<?>(v9654)
  t303 = (v9647 >> (zext<64>(extract<7:0>(v9624)) & 0x3f))
  t304 = (v9512 + v9504)
  t305 = (v9657 ^ v9599)
  t306 = (v9702 ^ v9700)
  t307 = (v9704 * v9700)
  t308 = (v9715 >> 0x3c)
  t309 = (v9698 * v9588)
  t310 = (v9732 >> 0x20)
  t311 = zext<?>(v9741)
  t312 = (v9734 >> (zext<64>(extract<7:0>(v9721)) & 0x3f))
  t313 = (v9744 ^ v9711)
  t314 = (v9751 * v9700)
  t315 = (v9758 ^ v9728)
  t316 = (v9773 ^ v9771)
  t317 = (v9775 * v9771)
  t318 = (v9786 >> 0x3c)
  t319 = (v9801 ^ v9762)
  t320 = (v9810 >> 0x20)
  t321 = zext<?>(v9819)
  t322 = (v9812 >> (zext<64>(extract<7:0>(v9794)) & 0x3f))
  t323 = (v9822 ^ v9782)
  t324 = (v9829 * v9771)
  t325 = (v9836 ^ v9769)
  t326 = (v9858 ^ v9840)
  t327 = (v9860 | v9803)
  t328 = concat(0x0, ((v9879 == 1) ? 0x1 : 0x0))
  t329 = (v9885 ^ v9883)
  t330 = (v9887 * v9883)
  t331 = (v9898 >> 0x3c)
  t332 = (v9909 >> 0x20)
  t333 = zext<?>(v9918)
  t334 = (v9911 >> (zext<64>(extract<7:0>(v9902)) & 0x3f))
  t335 = (v9921 ^ v9894)
  t336 = (v9928 * v9883)
  t337 = (v9935 ^ v9769)
  t338 = concat(0x0, ((v9954 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v9960)
  t340 = (v9981 * v9506)
  t341 = (v9987 & v9983)
  t342 = (v9983 + v9996)
  t343 = (v10000 + 0x1c)
  t344 = (v9996 >> 0x2a)
  t345 = (v9983 >> 0x2a)
  t346 = zext<?>(v10024)
  t347 = (v10033 * v9968)
  t348 = (v10035 + v8946)
  t349 = (v9998 & v10067)
  t350 = concat(0x0, (((~(v10085) & ~(v10089)) == 1) ? 0x1 : 0x0))
  t351 = (v10002 & v10067)
  t352 = zext<?>(v10108)
  t353 = (v10127 - v9504)
  t354 = (v10131 + v10093)
  t355 = (v10109 << 0x2a)
  t356 = (v10139 + v10147)
  t357 = (v10060 + v9504)
  t358 = (v10202 * v9506)
  t359 = (v10208 - v10185)
  t360 = (v10221 + v10204)
  t361 = (v10229 + v10239)
  t362 = (v10262 + v10254)
  t363 = (v10272 + v10185)
  t364 = (v10508 - v10397)
  t365 = (v10521 - v10499)
  t366 = (v10554 + v10546)
  t367 = (v10499 + v10397)
  t368 = (v10129 + v9570)
  t369 = (v9570 - v10605)
  t370 = (v10620 + v10612)
  t371 = (v10605 + v9504)
  t372 = (v10736 * v9506)
  t373 = (v10833 + v10754)
  t374 = (v10855 * v9506)
  t375 = (v10907 + v10862)
  t376 = (v10923 + v10950)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2247)
  t434 = extract<55:48>(v2247)
  t435 = extract<47:40>(v2247)
  t436 = extract<39:32>(v2247)
  t437 = extract<31:24>(v2247)
  t438 = extract<23:16>(v2247)
  t439 = extract<15:8>(v2247)
  t440 = extract<63:56>(v2058)
  t441 = extract<55:48>(v2058)
  t442 = extract<47:40>(v2058)
  t443 = extract<39:32>(v2058)
  t444 = extract<31:24>(v2058)
  t445 = extract<23:16>(v2058)
  t446 = extract<15:8>(v2058)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<31:0>(v2984)
  t462 = extract<31:0>(v3068)
  t463 = extract<63:56>(v2807)
  t464 = extract<55:48>(v2807)
  t465 = extract<47:40>(v2807)
  t466 = extract<39:32>(v2807)
  t467 = extract<31:24>(v2807)
  t468 = extract<23:16>(v2807)
  t469 = extract<15:8>(v2807)
  t470 = extract<31:0>(v3150)
  t471 = extract<63:56>(v3075)
  t472 = extract<55:48>(v3075)
  t473 = extract<47:40>(v3075)
  t474 = extract<39:32>(v3075)
  t475 = extract<31:24>(v3075)
  t476 = extract<23:16>(v3075)
  t477 = extract<15:8>(v3075)
  t478 = extract<31:0>(v3258)
  t479 = (v3295 - v3302)
  t480 = (extract<31:0>(v3314) & extract<31:0>(v3237))
  t481 = extract<63:56>(v3317)
  t482 = extract<55:48>(v3317)
  t483 = extract<47:40>(v3317)
  t484 = extract<39:32>(v3317)
  t485 = extract<31:24>(v3316)
  t486 = extract<23:16>(v3316)
  t487 = extract<15:8>(v3316)
  t488 = extract<63:56>(v3339)
  t489 = extract<55:48>(v3339)
  t490 = extract<47:40>(v3339)
  t491 = extract<39:32>(v3339)
  t492 = extract<31:24>(v3339)
  t493 = extract<23:16>(v3339)
  t494 = extract<15:8>(v3339)
  t495 = extract<63:56>(v3360)
  t496 = extract<55:48>(v3360)
  t497 = extract<47:40>(v3360)
  t498 = extract<39:32>(v3360)
  t499 = extract<31:24>(v3360)
  t500 = extract<23:16>(v3360)
  t501 = extract<15:8>(v3360)
  t502 = extract<63:56>(v3383)
  t503 = extract<55:48>(v3383)
  t504 = extract<47:40>(v3383)
  t505 = extract<39:32>(v3383)
  t506 = extract<31:24>(v3383)
  t507 = extract<23:16>(v3383)
  t508 = extract<15:8>(v3383)
  t509 = extract<63:56>(v3404)
  t510 = extract<55:48>(v3404)
  t511 = extract<47:40>(v3404)
  t512 = extract<39:32>(v3404)
  t513 = extract<31:24>(v3404)
  t514 = extract<23:16>(v3404)
  t515 = extract<15:8>(v3404)
  t516 = extract<31:0>(v3379)
  t517 = (v3495 & 0x7ffffff)
  t518 = extract<31:24>(v3498)
  t519 = extract<23:16>(v3498)
  t520 = extract<15:8>(v3498)
  t521 = extract<31:0>((0x10 + v3379))
  t522 = (v3515 & 0x7ffffff)
  t523 = extract<63:56>(v3379)
  t524 = extract<55:48>(v3379)
  t525 = extract<47:40>(v3379)
  t526 = extract<39:32>(v3379)
  t527 = extract<31:24>(v3379)
  t528 = extract<23:16>(v3379)
  t529 = extract<15:8>(v3379)
  t530 = extract<63:56>(v3541)
  t531 = extract<55:48>(v3541)
  t532 = extract<47:40>(v3541)
  t533 = extract<39:32>(v3541)
  t534 = extract<31:24>(v3541)
  t535 = extract<23:16>(v3541)
  t536 = extract<15:8>(v3541)
  t537 = extract<31:0>(v3541)
  t538 = (v3559 & 0x7ffffff)
  t539 = extract<31:24>(v3562)
  t540 = extract<23:16>(v3562)
  t541 = extract<15:8>(v3562)
  t542 = (v3518 - v3498)
  t543 = (v3589 + zext<?>(v3583))
  t544 = (v3592 & 0x7ffffff)
  t545 = extract<63:56>(v3627)
  t546 = extract<55:48>(v3627)
  t547 = extract<47:40>(v3627)
  t548 = extract<39:32>(v3627)
  t549 = extract<31:24>(v3627)
  t550 = extract<23:16>(v3627)
  t551 = extract<15:8>(v3627)
  t552 = (v3617 - v3562)
  t553 = (extract<15:0>(v3627) + zext<?>(v3647))
  t554 = zext<?>(v3661)
  t555 = extract<31:0>((0x10 + v3713))
  t556 = (v3715 & 0x7ffffff)
  t557 = extract<63:56>(v3713)
  t558 = extract<55:48>(v3713)
  t559 = extract<47:40>(v3713)
  t560 = extract<39:32>(v3713)
  t561 = extract<31:24>(v3713)
  t562 = extract<23:16>(v3713)
  t563 = extract<15:8>(v3713)
  t564 = (v3718 - 0x10)
  t565 = (extract<31:0>(v3741) + extract<31:0>(v3763))
  t566 = (v3765 & 0x7ffffff)
  t567 = (extract<31:0>(v3813) & extract<31:0>(v3763))
  t568 = (v3815 + extract<31:0>(v3792))
  t569 = extract<63:56>(v4320)
  t570 = extract<55:48>(v4320)
  t571 = extract<47:40>(v4320)
  t572 = extract<39:32>(v4320)
  t573 = extract<31:24>(v4320)
  t574 = extract<23:16>(v4320)
  t575 = extract<15:8>(v4320)
  t576 = extract<63:56>(v4333)
  t577 = extract<55:48>(v4333)
  t578 = extract<47:40>(v4333)
  t579 = extract<39:32>(v4333)
  t580 = extract<31:24>(v4333)
  t581 = extract<23:16>(v4333)
  t582 = extract<15:8>(v4333)
  t583 = extract<63:56>(v4359)
  t584 = extract<55:48>(v4359)
  t585 = extract<47:40>(v4359)
  t586 = extract<39:32>(v4359)
  t587 = extract<31:24>(v4359)
  t588 = extract<23:16>(v4359)
  t589 = extract<15:8>(v4359)
  t590 = extract<63:56>(v4372)
  t591 = extract<55:48>(v4372)
  t592 = extract<47:40>(v4372)
  t593 = extract<39:32>(v4372)
  t594 = extract<31:24>(v4372)
  t595 = extract<23:16>(v4372)
  t596 = extract<15:8>(v4372)
  t597 = extract<63:56>(v4415)
  t598 = extract<55:48>(v4415)
  t599 = extract<47:40>(v4415)
  t600 = extract<39:32>(v4415)
  t601 = extract<31:24>(v4415)
  t602 = extract<23:16>(v4415)
  t603 = extract<15:8>(v4415)
  t604 = extract<63:56>(v4869)
  t605 = extract<55:48>(v4869)
  t606 = extract<47:40>(v4869)
  t607 = extract<39:32>(v4869)
  t608 = extract<31:24>(v4869)
  t609 = extract<23:16>(v4869)
  t610 = extract<15:8>(v4869)
  t611 = extract<31:0>((0x18 + v4560))
  t612 = (v4915 & 0x7ffffff)
  t613 = (v4920 - v3498)
  t614 = (extract<31:0>(v4936) + zext<?>(v4930))
  t615 = (0x7ffffff & v4938)
  t616 = (v4947 - v3562)
  t617 = (extract<15:0>(v4977) + zext<?>(v4971))
  t618 = zext<?>(v4996)
  t619 = extract<63:56>(v5085)
  t620 = extract<55:48>(v5085)
  t621 = extract<47:40>(v5085)
  t622 = extract<39:32>(v5085)
  t623 = extract<31:24>(v5085)
  t624 = extract<23:16>(v5085)
  t625 = extract<15:8>(v5085)
  t626 = extract<31:0>(v5221)
  t627 = extract<63:56>(v5327)
  t628 = extract<55:48>(v5327)
  t629 = extract<47:40>(v5327)
  t630 = extract<39:32>(v5327)
  t631 = extract<31:24>(v5327)
  t632 = extract<23:16>(v5327)
  t633 = extract<15:8>(v5327)
  t634 = extract<31:0>(v5853)
  t635 = extract<31:0>(v5908)
  t636 = extract<31:0>(v5983)
  t637 = extract<31:0>(v6120)
  t638 = (v6164 - v6171)
  t639 = extract<31:0>(v6211)
  t640 = extract<63:56>(v6248)
  t641 = extract<55:48>(v6248)
  t642 = extract<47:40>(v6248)
  t643 = extract<39:32>(v6248)
  t644 = extract<31:24>(v6248)
  t645 = extract<23:16>(v6248)
  t646 = extract<15:8>(v6248)
  t647 = (((v6097 == 1) ? 0x1 : 0x0) & 0x1)
  t648 = zext<?>(v6342)
  t649 = (extract<31:0>(v6190) & v6343)
  t650 = extract<63:56>(v6741)
  t651 = extract<55:48>(v6741)
  t652 = extract<47:40>(v6741)
  t653 = extract<39:32>(v6741)
  t654 = extract<31:24>(v6741)
  t655 = extract<23:16>(v6741)
  t656 = extract<15:8>(v6741)
  t657 = extract<63:56>(v6772)
  t658 = extract<55:48>(v6772)
  t659 = extract<47:40>(v6772)
  t660 = extract<39:32>(v6772)
  t661 = extract<31:24>(v6772)
  t662 = extract<23:16>(v6772)
  t663 = extract<15:8>(v6772)
  t664 = extract<63:56>(v7142)
  t665 = extract<55:48>(v7142)
  t666 = extract<47:40>(v7142)
  t667 = extract<39:32>(v7142)
  t668 = extract<31:24>(v7142)
  t669 = extract<23:16>(v7142)
  t670 = extract<15:8>(v7142)
  t671 = extract<63:56>(v6593)
  t672 = extract<55:48>(v6593)
  t673 = extract<47:40>(v6593)
  t674 = extract<39:32>(v6593)
  t675 = extract<31:24>(v6346)
  t676 = extract<23:16>(v6346)
  t677 = extract<15:8>(v6346)
  t678 = extract<31:0>(v7401)
  t679 = extract<63:56>(v7430)
  t680 = extract<55:48>(v7430)
  t681 = extract<47:40>(v7430)
  t682 = extract<39:32>(v7430)
  t683 = extract<31:24>(v7430)
  t684 = extract<23:16>(v7430)
  t685 = extract<15:8>(v7430)
  t686 = extract<63:56>(v7443)
  t687 = extract<55:48>(v7443)
  t688 = extract<47:40>(v7443)
  t689 = extract<39:32>(v7443)
  t690 = extract<31:24>(v7443)
  t691 = extract<23:16>(v7443)
  t692 = extract<15:8>(v7443)
  t693 = extract<63:56>(v7164)
  t694 = extract<55:48>(v7164)
  t695 = extract<47:40>(v7164)
  t696 = extract<39:32>(v7164)
  t697 = extract<31:24>(v7164)
  t698 = extract<23:16>(v7164)
  t699 = extract<15:8>(v7164)
  t700 = extract<63:56>(v7345)
  t701 = extract<55:48>(v7345)
  t702 = extract<47:40>(v7345)
  t703 = extract<39:32>(v7345)
  t704 = extract<31:24>(v7345)
  t705 = extract<23:16>(v7345)
  t706 = extract<15:8>(v7345)
  t707 = extract<63:56>(v7373)
  t708 = extract<55:48>(v7373)
  t709 = extract<47:40>(v7373)
  t710 = extract<39:32>(v7373)
  t711 = extract<31:24>(v7373)
  t712 = extract<23:16>(v7373)
  t713 = extract<15:8>(v7373)
  t714 = extract<63:56>(v7652)
  t715 = extract<55:48>(v7652)
  t716 = extract<47:40>(v7652)
  t717 = extract<39:32>(v7652)
  t718 = extract<31:24>(v7652)
  t719 = extract<23:16>(v7652)
  t720 = extract<15:8>(v7652)
  t721 = (v7912 - v7903)
  t722 = (extract<31:0>(v7919) + zext<?>(v7928))
  t723 = extract<63:56>(v8038)
  t724 = extract<55:48>(v8038)
  t725 = extract<47:40>(v8038)
  t726 = extract<39:32>(v8038)
  t727 = extract<31:24>(v8038)
  t728 = extract<23:16>(v8038)
  t729 = extract<15:8>(v8038)
  t730 = extract<63:56>(v8282)
  t731 = extract<55:48>(v8282)
  t732 = extract<47:40>(v8282)
  t733 = extract<39:32>(v8282)
  t734 = extract<31:24>(v8282)
  t735 = extract<23:16>(v8282)
  t736 = extract<15:8>(v8282)
  t737 = extract<63:56>(v8581)
  t738 = extract<55:48>(v8581)
  t739 = extract<47:40>(v8581)
  t740 = extract<39:32>(v8581)
  t741 = extract<31:24>(v8581)
  t742 = extract<23:16>(v8581)
  t743 = extract<15:8>(v8581)
  t744 = extract<63:56>(v8539)
  t745 = extract<55:48>(v8539)
  t746 = extract<47:40>(v8539)
  t747 = extract<39:32>(v8539)
  t748 = extract<31:24>(v8539)
  t749 = extract<23:16>(v8539)
  t750 = extract<15:8>(v8539)
  t751 = (v8704 - v8714)
  t752 = extract<63:56>(v8714)
  t753 = extract<55:48>(v8714)
  t754 = extract<47:40>(v8714)
  t755 = extract<39:32>(v8714)
  t756 = extract<31:24>(v8714)
  t757 = extract<23:16>(v8714)
  t758 = extract<15:8>(v8714)
  t759 = extract<63:56>(v8764)
  t760 = extract<55:48>(v8764)
  t761 = extract<47:40>(v8764)
  t762 = extract<39:32>(v8764)
  t763 = extract<31:24>(v8764)
  t764 = extract<23:16>(v8764)
  t765 = extract<15:8>(v8764)
  t766 = extract<63:56>(v8651)
  t767 = extract<55:48>(v8651)
  t768 = extract<47:40>(v8651)
  t769 = extract<39:32>(v8651)
  t770 = extract<31:24>(v8651)
  t771 = extract<23:16>(v8651)
  t772 = extract<15:8>(v8651)
  t773 = extract<63:56>(v8657)
  t774 = extract<55:48>(v8657)
  t775 = extract<47:40>(v8657)
  t776 = extract<39:32>(v8657)
  t777 = extract<31:24>(v8657)
  t778 = extract<23:16>(v8657)
  t779 = extract<15:8>(v8657)
  t780 = extract<63:56>(v8835)
  t781 = extract<55:48>(v8835)
  t782 = extract<47:40>(v8835)
  t783 = extract<39:32>(v8835)
  t784 = extract<31:24>(v8835)
  t785 = extract<23:16>(v8835)
  t786 = extract<15:8>(v8835)
  t787 = extract<63:56>(v8573)
  t788 = extract<55:48>(v8573)
  t789 = extract<47:40>(v8573)
  t790 = extract<39:32>(v8573)
  t791 = extract<31:24>(v8573)
  t792 = extract<23:16>(v8573)
  t793 = extract<15:8>(v8573)
  t794 = extract<63:56>(v8704)
  t795 = extract<55:48>(v8704)
  t796 = extract<47:40>(v8704)
  t797 = extract<39:32>(v8704)
  t798 = extract<31:24>(v8704)
  t799 = extract<23:16>(v8704)
  t800 = extract<15:8>(v8704)
  t801 = extract<63:56>(v8708)
  t802 = extract<55:48>(v8708)
  t803 = extract<47:40>(v8708)
  t804 = extract<39:32>(v8708)
  t805 = extract<31:24>(v8708)
  t806 = extract<23:16>(v8708)
  t807 = extract<15:8>(v8708)
  t808 = extract<63:56>(v8561)
  t809 = extract<55:48>(v8561)
  t810 = extract<47:40>(v8561)
  t811 = extract<39:32>(v8561)
  t812 = extract<31:24>(v8561)
  t813 = extract<23:16>(v8561)
  t814 = extract<15:8>(v8561)
  t815 = extract<63:56>(v8565)
  t816 = extract<55:48>(v8565)
  t817 = extract<47:40>(v8565)
  t818 = extract<39:32>(v8565)
  t819 = extract<31:24>(v8565)
  t820 = extract<23:16>(v8565)
  t821 = extract<15:8>(v8565)
  t822 = extract<63:56>(v8962)
  t823 = extract<55:48>(v8962)
  t824 = extract<47:40>(v8962)
  t825 = extract<39:32>(v8962)
  t826 = extract<31:24>(v8962)
  t827 = extract<23:16>(v8962)
  t828 = extract<15:8>(v8962)
  t829 = extract<63:56>(v8567)
  t830 = extract<55:48>(v8567)
  t831 = extract<47:40>(v8567)
  t832 = extract<39:32>(v8567)
  t833 = extract<31:24>(v8567)
  t834 = extract<23:16>(v8567)
  t835 = extract<15:8>(v8567)
  t836 = extract<63:56>(v8959)
  t837 = extract<55:48>(v8959)
  t838 = extract<47:40>(v8959)
  t839 = extract<39:32>(v8959)
  t840 = extract<31:24>(v8959)
  t841 = extract<23:16>(v8959)
  t842 = extract<15:8>(v8959)
  t843 = extract<63:56>(v8767)
  t844 = extract<55:48>(v8767)
  t845 = extract<47:40>(v8767)
  t846 = extract<39:32>(v8767)
  t847 = extract<31:24>(v8767)
  t848 = extract<23:16>(v8767)
  t849 = extract<15:8>(v8767)
  t850 = extract<63:56>(v8585)
  t851 = extract<55:48>(v8585)
  t852 = extract<47:40>(v8585)
  t853 = extract<39:32>(v8585)
  t854 = extract<31:24>(v8585)
  t855 = extract<23:16>(v8585)
  t856 = extract<15:8>(v8585)
  t857 = extract<63:56>(v9123)
  t858 = extract<55:48>(v9123)
  t859 = extract<47:40>(v9123)
  t860 = extract<39:32>(v9123)
  t861 = extract<31:24>(v9123)
  t862 = extract<23:16>(v9123)
  t863 = extract<15:8>(v9123)
  t864 = extract<63:56>(v8595)
  t865 = extract<55:48>(v8595)
  t866 = extract<47:40>(v8595)
  t867 = extract<39:32>(v8595)
  t868 = extract<31:24>(v8595)
  t869 = extract<23:16>(v8595)
  t870 = extract<15:8>(v8595)
  t871 = extract<63:56>(v8697)
  t872 = extract<55:48>(v8697)
  t873 = extract<47:40>(v8697)
  t874 = extract<39:32>(v8697)
  t875 = extract<31:24>(v8697)
  t876 = extract<23:16>(v8697)
  t877 = extract<15:8>(v8697)
  t878 = extract<31:0>(v9624)
  t879 = extract<63:56>(v9672)
  t880 = extract<55:48>(v9672)
  t881 = extract<47:40>(v9672)
  t882 = extract<39:32>(v9672)
  t883 = extract<31:24>(v9672)
  t884 = extract<23:16>(v9672)
  t885 = extract<15:8>(v9672)
  t886 = extract<31:0>(v9721)
  t887 = extract<31:0>(v9794)
  t888 = extract<63:56>(v9769)
  t889 = extract<55:48>(v9769)
  t890 = extract<47:40>(v9769)
  t891 = extract<39:32>(v9769)
  t892 = extract<31:24>(v9769)
  t893 = extract<23:16>(v9769)
  t894 = extract<15:8>(v9769)
  t895 = extract<31:0>(v9902)
  t896 = (v9939 - v9946)
  t897 = (extract<31:0>(v9958) & extract<31:0>(v9881))
  t898 = extract<63:56>(v9961)
  t899 = extract<55:48>(v9961)
  t900 = extract<47:40>(v9961)
  t901 = extract<39:32>(v9961)
  t902 = extract<31:24>(v9960)
  t903 = extract<23:16>(v9960)
  t904 = extract<15:8>(v9960)
  t905 = (extract<31:0>(v10017) + extract<31:0>(v10010))
  t906 = extract<63:56>(v10039)
  t907 = extract<55:48>(v10039)
  t908 = extract<47:40>(v10039)
  t909 = extract<39:32>(v10039)
  t910 = extract<31:24>(v10039)
  t911 = extract<23:16>(v10039)
  t912 = extract<15:8>(v10039)
  t913 = (v9989 - v10069)
  t914 = (v10093 - 0x1c)
  t915 = ((extract<31:0>(v10091) + v10024) + zext<?>(v10102))
  t916 = extract<63:56>(v10208)
  t917 = extract<55:48>(v10208)
  t918 = extract<47:40>(v10208)
  t919 = extract<39:32>(v10208)
  t920 = extract<31:24>(v10208)
  t921 = extract<23:16>(v10208)
  t922 = extract<15:8>(v10208)
  t923 = extract<63:56>(v10274)
  t924 = extract<55:48>(v10274)
  t925 = extract<47:40>(v10274)
  t926 = extract<39:32>(v10274)
  t927 = extract<31:24>(v10274)
  t928 = extract<23:16>(v10274)
  t929 = extract<15:8>(v10274)
  t930 = extract<63:56>(v10317)
  t931 = extract<55:48>(v10317)
  t932 = extract<47:40>(v10317)
  t933 = extract<39:32>(v10317)
  t934 = extract<31:24>(v10317)
  t935 = extract<23:16>(v10317)
  t936 = extract<15:8>(v10317)
  t937 = extract<63:56>(v10371)
  t938 = extract<55:48>(v10371)
  t939 = extract<47:40>(v10371)
  t940 = extract<39:32>(v10371)
  t941 = extract<31:24>(v10371)
  t942 = extract<23:16>(v10371)
  t943 = extract<15:8>(v10371)
  t944 = extract<63:56>(v10384)
  t945 = extract<55:48>(v10384)
  t946 = extract<47:40>(v10384)
  t947 = extract<39:32>(v10384)
  t948 = extract<31:24>(v10384)
  t949 = extract<23:16>(v10384)
  t950 = extract<15:8>(v10384)
  t951 = extract<63:56>(v10412)
  t952 = extract<55:48>(v10412)
  t953 = extract<47:40>(v10412)
  t954 = extract<39:32>(v10412)
  t955 = extract<31:24>(v10412)
  t956 = extract<23:16>(v10412)
  t957 = extract<15:8>(v10412)
  t958 = extract<63:56>(v10425)
  t959 = extract<55:48>(v10425)
  t960 = extract<47:40>(v10425)
  t961 = extract<39:32>(v10425)
  t962 = extract<31:24>(v10425)
  t963 = extract<23:16>(v10425)
  t964 = extract<15:8>(v10425)
  t965 = extract<63:56>(v10397)
  t966 = extract<55:48>(v10397)
  t967 = extract<47:40>(v10397)
  t968 = extract<39:32>(v10397)
  t969 = extract<31:24>(v10397)
  t970 = extract<23:16>(v10397)
  t971 = extract<15:8>(v10397)
  t972 = extract<63:56>(v10576)
  t973 = extract<55:48>(v10576)
  t974 = extract<47:40>(v10576)
  t975 = extract<39:32>(v10576)
  t976 = extract<31:24>(v10576)
  t977 = extract<23:16>(v10576)
  t978 = extract<15:8>(v10576)
  t979 = extract<63:56>(v10653)
  t980 = extract<55:48>(v10653)
  t981 = extract<47:40>(v10653)
  t982 = extract<39:32>(v10653)
  t983 = extract<31:24>(v10653)
  t984 = extract<23:16>(v10653)
  t985 = extract<15:8>(v10653)
  t986 = extract<63:56>(v9506)
  t987 = extract<55:48>(v9506)
  t988 = extract<47:40>(v9506)
  t989 = extract<39:32>(v9506)
  t990 = extract<31:24>(v9506)
  t991 = extract<23:16>(v9506)
  t992 = extract<15:8>(v9506)
  t993 = extract<63:56>(v10754)
  t994 = extract<55:48>(v10754)
  t995 = extract<47:40>(v10754)
  t996 = extract<39:32>(v10754)
  t997 = extract<31:24>(v10754)
  t998 = extract<23:16>(v10754)
  t999 = extract<15:8>(v10754)
  t1000 = extract<63:56>(v10862)
  t1001 = extract<55:48>(v10862)
  t1002 = extract<47:40>(v10862)
  t1003 = extract<39:32>(v10862)
  t1004 = extract<31:24>(v10862)
  t1005 = extract<23:16>(v10862)
  t1006 = extract<15:8>(v10862)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181283464: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e0d24e: mov rbp, rsp
    rbp = v2770;

    // 0x180e0d258: mov r10, r12
    r10 = v2673;

    // 0x180e0d25b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e0d267: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180e0d26f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180e0d28e: mov rcx, rsi
    rcx = v2828;

    // 0x180e0d291: mov r12, rsi
    r12 = v2828;

    // 0x180e0d2b1: setb r9b
    r9 = t1;

    // 0x180e0d2cc: mov r14, rdi
    r14 = v2885;

    // 0x180e0d2f7: setb bl
    rbx = t2;

    // 0x180e0d307: mov r8, r11
    r8 = v2807;

    // 0x180e0d30a: xor r8, rdi
    r8 = t3;

    // 0x180e0d30d: imul r8, rdi
    r8 = t4;

    // 0x180e0d313: mov r13, rdx
    r13 = v2809;

    // 0x180e0d31c: mov rdx, r8
    rdx = v2957;

    // 0x180e0d322: shr rdx, cl
    rdx = t5;

    // 0x180e0d325: or bl, r14b
    rbx = t6;

    // 0x180e0d328: mov r14, r8
    r14 = v2957;

    // 0x180e0d32b: shr r14, 0x20
    r14 = t7;

    // 0x180e0d32f: mov ecx, edx
    rcx = t8;

    // 0x180e0d331: shr r14, cl
    r14 = t9;

    // 0x180e0d337: imul rcx, rsi
    rcx = v2844;

    // 0x180e0d342: xor r14, r8
    r14 = t10;

    // 0x180e0d34f: mov rsi, r11
    rsi = v2807;

    // 0x180e0d352: xor rsi, rax
    rsi = t11;

    // 0x180e0d355: imul rsi, rax
    rsi = t12;

    // 0x180e0d359: mov rdx, rsi
    rdx = v3060;

    // 0x180e0d35f: shr rdx, cl
    rdx = t13;

    // 0x180e0d362: imul r14, rdi
    r14 = t14;

    // 0x180e0d366: mov rdi, rsi
    rdi = v3060;

    // 0x180e0d369: shr rdi, 0x20
    rdi = t15;

    // 0x180e0d36d: mov ecx, edx
    rcx = t16;

    // 0x180e0d36f: shr rdi, cl
    rdi = t17;

    // 0x180e0d372: xor rdi, rsi
    rdi = t18;

    // 0x180e0d375: imul rdi, rax
    rdi = t19;

    // 0x180e0d379: xor rdi, r14
    rdi = t20;

    // 0x180e0d386: mov rsi, r11
    rsi = v2807;

    // 0x180e0d38d: xor rsi, rax
    rsi = t21;

    // 0x180e0d390: imul rsi, rax
    rsi = t22;

    // 0x180e0d394: mov rdx, rsi
    rdx = v3138;

    // 0x180e0d3a1: shr rdx, cl
    rdx = t23;

    // 0x180e0d3ae: xor r8, rdi
    r8 = t24;

    // 0x180e0d3b1: mov rdi, rsi
    rdi = v3138;

    // 0x180e0d3b4: shr rdi, 0x20
    rdi = t25;

    // 0x180e0d3b8: mov ecx, edx
    rcx = t26;

    // 0x180e0d3ba: shr rdi, cl
    rdi = t27;

    // 0x180e0d3bd: xor rdi, rsi
    rdi = t28;

    // 0x180e0d3c0: imul rdi, rax
    rdi = t29;

    // 0x180e0d3c8: xor rdi, r14
    rdi = t30;

    // 0x180e0d3d5: xor rcx, rdi
    rcx = t31;

    // 0x180e0d3da: or rcx, r8
    rcx = t32;

    // 0x180e0d3dd: sete al
    rax = t33;

    // 0x180e0d3ea: mov rdi, r11
    rdi = v2807;

    // 0x180e0d3ed: xor rdi, rsi
    rdi = t34;

    // 0x180e0d3f0: imul rdi, rsi
    rdi = t35;

    // 0x180e0d3f4: mov rdx, rdi
    rdx = v3250;

    // 0x180e0d3fa: shr rdx, cl
    rdx = t36;

    // 0x180e0d3fd: mov r8, rdi
    r8 = v3250;

    // 0x180e0d400: shr r8, 0x20
    r8 = t37;

    // 0x180e0d404: mov ecx, edx
    rcx = t38;

    // 0x180e0d406: shr r8, cl
    r8 = t39;

    // 0x180e0d409: xor r8, rdi
    r8 = t40;

    // 0x180e0d40c: imul r8, rsi
    r8 = t41;

    // 0x180e0d410: xor r8, r14
    r8 = t42;

    // 0x180e0d425: sete cl
    rcx = t43;

    // 0x180e0d428: and ecx, eax
    rcx = t44;

    // 0x180e0d431: mov rax, qword ptr [r10 + 0x120]
    rax = v2058;

    // 0x180e0d438: mov rdx, rcx
    rdx = v3317;

    // 0x180e0d43b: imul rdx, rax
    rdx = t45;

    // 0x180e0d450: imul rsi, rdx
    rsi = t46;

    // 0x180e0d454: sub rsi, rax
    rsi = t47;

    // 0x180e0d45e: mov rcx, rax
    rcx = v3335;

    // 0x180e0d461: mov rax, qword ptr [r10 + 0xb8]
    rax = v2054;

    // 0x180e0d468: add rax, rsi
    rax = t48;

    // 0x180e0d472: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x180e0d476: add rax, rsi
    rax = t49;

    // 0x180e0d480: mov rdi, r12
    rdi = v2832;

    // 0x180e0d483: mov rax, r12
    rax = v2832;

    // 0x180e0d486: sub rax, rcx
    rax = t50;

    // 0x180e0d489: mov rdx, rax
    rdx = v3427;

    // 0x180e0d4bb: mov esi, ecx
    rsi = t51;

    // 0x180e0d4bd: and esi, edx
    rsi = t52;

    // 0x180e0d4bf: mov r9d, esi
    r9 = t52;

    // 0x180e0d4c5: lea r12d, [rcx + 0x10]
    r12 = t53;

    // 0x180e0d4c9: and r12d, edx
    r12 = t54;

    // 0x180e0d4cc: mov r11, rcx
    r11 = v3379;

    // 0x180e0d4cf: mov rsi, rcx
    rsi = v3379;

    // 0x180e0d4d6: shr r11, 0x1b
    r11 = t55;

    // 0x180e0d4de: mov ecx, r11d
    rcx = t56;

    // 0x180e0d4e1: and ecx, edx
    rcx = t57;

    // 0x180e0d4e3: mov ebx, ecx
    rbx = t57;

    // 0x180e0d4f1: mov ecx, r11d
    rcx = t58;

    // 0x180e0d4f4: adc ecx, 0
    rcx = t59;

    // 0x180e0d4f7: mov edx, ecx
    rdx = t59;

    // 0x180e0d4f9: shl rcx, 0x1b
    rcx = t60;

    // 0x180e0d4fd: or r12, rcx
    r12 = t61;

    // 0x180e0d500: and edx, r8d
    rdx = t62;

    // 0x180e0d503: mov rcx, rsi
    rcx = v3528;

    // 0x180e0d506: shr rcx, 0x36
    rcx = t63;

    // 0x180e0d510: adc cx, 0
    rcx = t64;

    // 0x180e0d514: movzx ecx, cx
    rcx = t65;

    // 0x180e0d517: shl rcx, 0x36
    rcx = t66;

    // 0x180e0d525: and r12, r9
    r12 = t67;

    // 0x180e0d528: or r12, rcx
    r12 = t68;

    // 0x180e0d52b: mov rcx, rdi
    rcx = v3423;

    // 0x180e0d52e: sub rcx, r12
    rcx = t69;

    // 0x180e0d539: mov rcx, qword ptr [r10 + 8]
    rcx = v2059;

    // 0x180e0d53d: lea r11d, [rcx + 0x10]
    r11 = t70;

    // 0x180e0d541: and r11d, r8d
    r11 = t71;

    // 0x180e0d544: mov rax, rcx
    rax = v3713;

    // 0x180e0d547: mov rsi, rcx
    rsi = v3713;

    // 0x180e0d551: shr rax, 0x1b
    rax = t72;

    // 0x180e0d55b: setb cl
    rcx = t73;

    // 0x180e0d55e: add eax, ecx
    rax = t74;

    // 0x180e0d560: mov rdx, rax
    rdx = v3766;

    // 0x180e0d563: shl rdx, 0x1b
    rdx = t75;

    // 0x180e0d567: or r11, rdx
    r11 = t76;

    // 0x180e0d56a: mov rdx, rsi
    rdx = v3728;

    // 0x180e0d56d: shr rdx, 0x36
    rdx = t77;

    // 0x180e0d578: sete sil
    rsi = t78;

    // 0x180e0d57c: and esi, ecx
    rsi = t79;

    // 0x180e0d57e: add esi, edx
    rsi = t80;

    // 0x180e0d580: shl rsi, 0x36
    rsi = t81;

    // 0x180e0d584: and r11, r9
    r11 = t82;

    // 0x180e0d587: sub r11, rdi
    r11 = t83;

    // 0x180e0d58a: add r11, rsi
    r11 = t84;

    // 0x180e0d5a1: mov rax, qword ptr [r10 + 0xc0]
    rax = v2398;

    // 0x180e0d5c4: mov rax, qword ptr [r10 + 0x170]
    rax = v2411;

    // 0x180e0d5de: mov rsi, rdx
    rsi = v3940;

    // 0x180e0d5e1: xor rsi, rax
    rsi = v3942;

    // 0x180e0d5f3: mov r15, rsi
    r15 = v3953;

    // 0x180e0d5ff: mov r8, rsi
    r8 = v3953;

    // 0x180e0d619: xor r8, rsi
    r8 = v3953;

    // 0x180e0d626: mov rsi, rdx
    rsi = v3940;

    // 0x180e0d629: xor rsi, r9
    rsi = v4028;

    // 0x180e0d630: mov r14, rsi
    r14 = v4039;

    // 0x180e0d63d: mov rax, rsi
    rax = v4039;

    // 0x180e0d65e: mov r14, rdx
    r14 = v3940;

    // 0x180e0d661: xor r14, rbx
    r14 = v4094;

    // 0x180e0d668: mov rsi, r14
    rsi = v4105;

    // 0x180e0d682: mov r8, r14
    r8 = v4105;

    // 0x180e0d68e: xor r8, r14
    r8 = v4105;

    // 0x180e0d6a5: imul r11, qword ptr [rbp - 0x20]
    r11 = v3854;

    // 0x180e0d6aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v3882;

    // 0x180e0d6b8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3927;

    // 0x180e0d6e5: xor rdx, r9
    rdx = v4235;

    // 0x180e0d6ec: mov rsi, rdx
    rsi = v4244;

    // 0x180e0d6f5: mov r10, rdx
    r10 = v4244;

    // 0x180e0d701: xor r10, rdx
    r10 = v4244;

    // 0x180e0d718: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x180e0d71f: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180e0d729: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180e0d731: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180e0d74d: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180e0d75b: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180e0d793: mov rsi, qword ptr [rax + 0x178]
    rsi = v2057;

    // 0x180e0d7d5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3023;

    // 0x180e0d7f8: sub rdi, r11
    rdi = t85;

    // 0x180e0d805: add rsi, rdi
    rsi = t86;

    // 0x180e0d816: add rsi, r15
    rsi = v4513;

    // 0x180e0d819: mov rax, qword ptr [rbp - 0xe8]
    rax = v3478;

    // 0x180e0d820: mov r15, qword ptr [rbp - 0x48]
    r15 = v3379;

    // 0x180e0d82a: mov rax, qword ptr [rbp - 0x28]
    rax = v3698;

    // 0x180e0d839: mov r9, qword ptr [rbp - 0x50]
    r9 = v3454;

    // 0x180e0d84d: mov rax, rdx
    rax = v4413;

    // 0x180e0d850: sub rax, r8
    rax = v4589;

    // 0x180e0d85f: mov rdi, rcx
    rdi = v4411;

    // 0x180e0d862: sbb rdi, r10
    rdi = v4612;

    // 0x180e0d86d: add rax, r8
    rax = v4576;

    // 0x180e0d887: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2963;

    // 0x180e0d891: mov rax, qword ptr [rbp - 0x98]
    rax = v3908;

    // 0x180e0d8a8: mov rax, qword ptr [rbp - 0xb0]
    rax = v3713;

    // 0x180e0d8b6: sub rax, r8
    rax = t87;

    // 0x180e0d8b9: imul rax, qword ptr [rbp - 0x20]
    rax = v4685;

    // 0x180e0d8c1: sub r9, rax
    r9 = t88;

    // 0x180e0d8ce: add rdi, r9
    rdi = t89;

    // 0x180e0d8d5: add rdi, r10
    rdi = v4715;

    // 0x180e0d8e1: lea r9, [r11 + r8]
    r9 = t90;

    // 0x180e0d8e5: add rax, r8
    rax = t91;

    // 0x180e0d8e8: mov r11, r8
    r11 = v4683;

    // 0x180e0d8eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3454;

    // 0x180e0d8ff: sub rdx, r8
    rdx = v4413;

    // 0x180e0d90e: sbb rcx, r10
    rcx = v4411;

    // 0x180e0d91f: add rdx, r8
    rdx = v4757;

    // 0x180e0d938: mov rax, qword ptr [rbp - 0x28]
    rax = v3698;

    // 0x180e0d93c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4415;

    // 0x180e0d964: mov r9, qword ptr [rbp - 0x38]
    r9 = v2917;

    // 0x180e0d968: imul rcx, r9
    rcx = v4901;

    // 0x180e0d96c: lea eax, [r15 + 0x18]
    rax = t92;

    // 0x180e0d975: and eax, esi
    rax = t93;

    // 0x180e0d97a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3541;

    // 0x180e0d97e: adc edx, 0
    rdx = t94;

    // 0x180e0d981: and esi, edx
    rsi = t95;

    // 0x180e0d983: shl rdx, 0x1b
    rdx = t96;

    // 0x180e0d987: or rax, rdx
    rax = t97;

    // 0x180e0d98d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3627;

    // 0x180e0d991: adc dx, 0
    rdx = t98;

    // 0x180e0d99f: and rax, rsi
    rax = t99;

    // 0x180e0d9a2: movzx edx, dx
    rdx = t100;

    // 0x180e0d9a5: shl rdx, 0x36
    rdx = t101;

    // 0x180e0d9a9: sub rax, r11
    rax = t102;

    // 0x180e0d9ac: add rax, rdx
    rax = t103;

    // 0x180e0d9af: sub rax, rcx
    rax = t104;

    // 0x180e0d9b2: mov r13, qword ptr [rbp - 0x20]
    r13 = v2885;

    // 0x180e0d9b6: imul rax, r13
    rax = v5023;

    // 0x180e0d9ba: add rax, rcx
    rax = t105;

    // 0x180e0d9bd: lea rcx, [rax + rbp]
    rcx = t106;

    // 0x180e0d9c1: add rcx, -0x100
    rcx = t107;

    // 0x180e0d9c8: neg rax
    rax = t108;

    // 0x180e0d9cf: mov r10, qword ptr [rbp - 0x78]
    r10 = v2807;

    // 0x180e0d9d3: mov rdx, r10
    rdx = v5067;

    // 0x180e0d9d6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4471;

    // 0x180e0d9dd: sub rdx, rsi
    rdx = v5069;

    // 0x180e0d9e0: imul rdx, r13
    rdx = v5073;

    // 0x180e0d9e4: add rdx, rsi
    rdx = v5081;

    // 0x180e0da05: mov r12, r14
    r12 = v4652;

    // 0x180e0da18: imul rcx, r9
    rcx = v5134;

    // 0x180e0da1c: mov rax, r11
    rax = v4749;

    // 0x180e0da1f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3882;

    // 0x180e0da3f: imul rdi, r13
    rdi = v5176;

    // 0x180e0da4d: xor r10, rax
    r10 = t109;

    // 0x180e0da50: imul r10, rax
    r10 = t110;

    // 0x180e0da54: mov rsi, r10
    rsi = v5213;

    // 0x180e0da5d: shr rsi, cl
    rsi = t111;

    // 0x180e0da63: mov r8, r10
    r8 = v5213;

    // 0x180e0da66: mov rdi, r10
    rdi = v5213;

    // 0x180e0da69: shr r8, 0x20
    r8 = t112;

    // 0x180e0da6d: mov ecx, esi
    rcx = t113;

    // 0x180e0da6f: shr r8, cl
    r8 = t114;

    // 0x180e0da8a: mov r10, rcx
    r10 = v5259;

    // 0x180e0da8d: mov r11, rcx
    r11 = v5259;

    // 0x180e0da90: xor r10, rdx
    r10 = v5261;

    // 0x180e0da9d: mov rsi, r10
    rsi = v5274;

    // 0x180e0daa5: xor r8, rdi
    r8 = t115;

    // 0x180e0daa8: mov rdi, r10
    rdi = v5274;

    // 0x180e0dab4: imul r8, rax
    r8 = t116;

    // 0x180e0dab8: xor r8, qword ptr [rbp - 0x40]
    r8 = t117;

    // 0x180e0dac3: xor rdi, r10
    rdi = v5274;

    // 0x180e0dad0: mov r10, r11
    r10 = v5265;

    // 0x180e0dad3: xor r10, rax
    r10 = v5352;

    // 0x180e0dada: mov rsi, r10
    rsi = v5363;

    // 0x180e0dae6: mov rdx, r10
    rdx = v5363;

    // 0x180e0daf2: xor rdx, r10
    rdx = v5363;

    // 0x180e0db06: mov r10, r11
    r10 = v5265;

    // 0x180e0db09: mov r15, r11
    r15 = v5265;

    // 0x180e0db0c: xor r10, rax
    r10 = v5418;

    // 0x180e0db13: mov rsi, r10
    rsi = v5431;

    // 0x180e0db28: mov r11, rcx
    r11 = v5448;

    // 0x180e0db2f: mov rdi, r10
    rdi = v5431;

    // 0x180e0db3b: xor rdi, r10
    rdi = v5431;

    // 0x180e0db60: add rdi, r8
    rdi = t118;

    // 0x180e0db63: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t119;

    // 0x180e0db6e: mov r8, r9
    r8 = v4909;

    // 0x180e0db82: sub rax, rdi
    rax = t120;

    // 0x180e0db85: imul rax, rcx
    rax = v5562;

    // 0x180e0db89: mov rcx, r11
    rcx = v5455;

    // 0x180e0db9d: mov r14, r15
    r14 = v5422;

    // 0x180e0dba0: mov r9, r15
    r9 = v5422;

    // 0x180e0dba7: xor r14, r11
    r14 = v5585;

    // 0x180e0dbae: mov rsi, r14
    rsi = v5609;

    // 0x180e0dbb6: mov r15, r14
    r15 = v5609;

    // 0x180e0dbcc: mov r14, r8
    r14 = v5653;

    // 0x180e0dbe8: mov r8, rcx
    r8 = v5696;

    // 0x180e0dbf5: mov r11, r9
    r11 = v5589;

    // 0x180e0dbf8: xor r11, r10
    r11 = v5700;

    // 0x180e0dbff: mov rsi, r11
    rsi = v5711;

    // 0x180e0dc0b: mov r9, r11
    r9 = v5711;

    // 0x180e0dc1a: mov r14, r8
    r14 = v5746;

    // 0x180e0dc21: xor r9, r11
    r9 = v5711;

    // 0x180e0dc2f: add rax, rdi
    rax = t121;

    // 0x180e0dc32: mov rdi, r9
    rdi = v5777;

    // 0x180e0dc35: sub rdi, rax
    rdi = t122;

    // 0x180e0dc42: mov r8, qword ptr [rbp - 0x48]
    r8 = v3379;

    // 0x180e0dc46: mov r11, r8
    r11 = v5815;

    // 0x180e0dc49: xor r11, r10
    r11 = t123;

    // 0x180e0dc4c: imul r11, r10
    r11 = t124;

    // 0x180e0dc50: mov r9, r12
    r9 = v5122;

    // 0x180e0dc5c: mov rsi, r11
    rsi = v5826;

    // 0x180e0dc61: shr rsi, cl
    rsi = t125;

    // 0x180e0dc6e: add rdx, rdi
    rdx = t126;

    // 0x180e0dc71: mov rdi, r11
    rdi = v5826;

    // 0x180e0dc74: shr rdi, 0x20
    rdi = t127;

    // 0x180e0dc78: mov ecx, esi
    rcx = t128;

    // 0x180e0dc7a: shr rdi, cl
    rdi = t129;

    // 0x180e0dc87: mov r12, r8
    r12 = v5815;

    // 0x180e0dc8a: xor r12, r15
    r12 = t130;

    // 0x180e0dc8d: imul r12, r15
    r12 = t131;

    // 0x180e0dc91: mov rsi, r12
    rsi = v5900;

    // 0x180e0dc96: shr rsi, cl
    rsi = t132;

    // 0x180e0dc9d: add rdx, rax
    rdx = v5795;

    // 0x180e0dca0: mov rax, r12
    rax = v5900;

    // 0x180e0dca3: shr rax, 0x20
    rax = t133;

    // 0x180e0dca7: mov ecx, esi
    rcx = t134;

    // 0x180e0dca9: shr rax, cl
    rax = t135;

    // 0x180e0dcac: xor rdi, r11
    rdi = t136;

    // 0x180e0dcaf: imul rdi, r10
    rdi = t137;

    // 0x180e0dcb3: xor rax, r12
    rax = t138;

    // 0x180e0dcc0: mov r11, r8
    r11 = v5815;

    // 0x180e0dcc3: xor r11, r10
    r11 = t139;

    // 0x180e0dcc6: imul r11, r10
    r11 = t140;

    // 0x180e0dcca: mov rsi, r11
    rsi = v5975;

    // 0x180e0dccf: shr rsi, cl
    rsi = t141;

    // 0x180e0dcd2: imul rax, r15
    rax = t142;

    // 0x180e0dcd6: xor rdi, rax
    rdi = t143;

    // 0x180e0dcd9: mov r15, r11
    r15 = v5975;

    // 0x180e0dcdc: shr r15, 0x20
    r15 = t144;

    // 0x180e0dce0: mov ecx, esi
    rcx = t145;

    // 0x180e0dce2: shr r15, cl
    r15 = t146;

    // 0x180e0dcef: xor rcx, rdi
    rcx = t147;

    // 0x180e0dcf2: xor r15, r11
    r15 = t148;

    // 0x180e0dcf5: imul r15, r10
    r15 = t149;

    // 0x180e0dcf9: xor r15, rax
    r15 = t150;

    // 0x180e0dd06: xor rsi, r15
    rsi = t151;

    // 0x180e0dd19: sub r9, rdx
    r9 = t152;

    // 0x180e0dd24: imul r9, rdi
    r9 = v6067;

    // 0x180e0dd28: or rsi, rcx
    rsi = t153;

    // 0x180e0dd2b: sete r10b
    r10 = t154;

    // 0x180e0dd39: mov r15, r8
    r15 = v5815;

    // 0x180e0dd3c: xor r15, r11
    r15 = t155;

    // 0x180e0dd3f: imul r15, r11
    r15 = t156;

    // 0x180e0dd43: mov rsi, r15
    rsi = v6112;

    // 0x180e0dd48: shr rsi, cl
    rsi = t157;

    // 0x180e0dd4b: and r10b, r13b
    r10 = t158;

    // 0x180e0dd4e: mov r12, r15
    r12 = v6112;

    // 0x180e0dd51: shr r12, 0x20
    r12 = t159;

    // 0x180e0dd55: mov ecx, esi
    rcx = t160;

    // 0x180e0dd57: shr r12, cl
    r12 = t161;

    // 0x180e0dd5a: xor r12, r15
    r12 = t162;

    // 0x180e0dd5d: imul r12, r11
    r12 = t163;

    // 0x180e0dd61: xor r12, rax
    r12 = t164;

    // 0x180e0dd73: sete sil
    rsi = t165;

    // 0x180e0dd77: mov r14, rsi
    r14 = v6188;

    // 0x180e0dd84: mov r12, r8
    r12 = v5815;

    // 0x180e0dd87: xor r12, r11
    r12 = t166;

    // 0x180e0dd8a: imul r12, r11
    r12 = t167;

    // 0x180e0dd8e: mov rsi, r12
    rsi = v6203;

    // 0x180e0dd93: shr rsi, cl
    rsi = t168;

    // 0x180e0dd96: mov rdi, r12
    rdi = v6203;

    // 0x180e0dd99: shr rdi, 0x20
    rdi = t169;

    // 0x180e0dd9d: mov ecx, esi
    rcx = t170;

    // 0x180e0dd9f: shr rdi, cl
    rdi = t171;

    // 0x180e0dda2: xor rdi, r12
    rdi = t172;

    // 0x180e0dda5: imul rdi, r11
    rdi = t173;

    // 0x180e0dda9: xor rdi, rax
    rdi = t174;

    // 0x180e0ddb0: mov r11, rdi
    r11 = v6248;

    // 0x180e0ddb3: sub r11, rdx
    r11 = t175;

    // 0x180e0ddb6: sub r11, r9
    r11 = t176;

    // 0x180e0ddc3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3927;

    // 0x180e0ddca: mov r12, r8
    r12 = v6286;

    // 0x180e0ddcd: xor r12, r13
    r12 = v6284;

    // 0x180e0ddd4: mov rsi, r12
    rsi = v6297;

    // 0x180e0dde9: add rax, r11
    rax = t177;

    // 0x180e0ddec: mov r11, r12
    r11 = v6297;

    // 0x180e0ddf8: movzx ecx, r10b
    rcx = t178;

    // 0x180e0ddfc: and r14d, ecx
    r14 = t179;

    // 0x180e0ddff: mov r15, r14
    r15 = v6347;

    // 0x180e0de02: xor r11, r12
    r11 = v6297;

    // 0x180e0de0f: mov rsi, r8
    rsi = v6286;

    // 0x180e0de12: xor rsi, rdi
    rsi = v6363;

    // 0x180e0de19: mov r12, rsi
    r12 = v6374;

    // 0x180e0de25: mov r10, rsi
    r10 = v6374;

    // 0x180e0de32: xor r10, rsi
    r10 = v6374;

    // 0x180e0de46: mov r12, r8
    r12 = v6286;

    // 0x180e0de49: mov r14, r8
    r14 = v6286;

    // 0x180e0de4c: xor r12, rdi
    r12 = v6429;

    // 0x180e0de53: mov rsi, r12
    rsi = v6442;

    // 0x180e0de68: mov r11, r12
    r11 = v6442;

    // 0x180e0de74: xor r11, r12
    r11 = v6442;

    // 0x180e0de88: mov r12, r14
    r12 = v6433;

    // 0x180e0de8b: xor r12, r8
    r12 = v6502;

    // 0x180e0de92: mov rsi, r12
    rsi = v6513;

    // 0x180e0deaa: mov r11, r12
    r11 = v6513;

    // 0x180e0decd: imul rax, r15
    rax = t180;

    // 0x180e0ded1: mov rbx, r15
    rbx = v6354;

    // 0x180e0dede: lea rcx, [rdx + r9]
    rcx = t181;

    // 0x180e0dee2: add rcx, rax
    rcx = t182;

    // 0x180e0deef: sub rdi, rcx
    rdi = t183;

    // 0x180e0def2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3454;

    // 0x180e0df01: add rcx, rdi
    rcx = v6613;

    // 0x180e0df0e: sub r8, rcx
    r8 = t184;

    // 0x180e0df11: add rdx, qword ptr [rbp - 0xf0]
    rdx = t185;

    // 0x180e0df18: add rdx, r9
    rdx = t186;

    // 0x180e0df1b: add rdx, rax
    rdx = t187;

    // 0x180e0df1e: add rdx, rdi
    rdx = v6689;

    // 0x180e0df2b: add rcx, rdx
    rcx = t188;

    // 0x180e0df2e: mov rax, qword ptr [rbp - 0x10]
    rax = v4528;

    // 0x180e0df38: mov rdx, rax
    rdx = v6717;

    // 0x180e0df3f: add rcx, r8
    rcx = v6707;

    // 0x180e0df50: mov rax, qword ptr [rbp - 0xb0]
    rax = v3713;

    // 0x180e0df57: imul rcx, rax
    rcx = t189;

    // 0x180e0df5f: add rcx, rax
    rcx = v6762;

    // 0x180e0df71: mov rdx, rax
    rdx = v6791;

    // 0x180e0df74: or rdx, rdi
    rdx = v6793;

    // 0x180e0df77: add rdi, rax
    rdi = v6793;

    // 0x180e0df7d: lea r8, [rax + rdx]
    r8 = v6812;

    // 0x180e0dfa7: or rdx, rax
    rdx = v6849;

    // 0x180e0dfaa: mov rdi, rdx
    rdi = v6879;

    // 0x180e0dfad: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3317;

    // 0x180e0dfd4: add rax, rdx
    rax = v6879;

    // 0x180e0dfd7: sub r10, rdx
    r10 = v6902;

    // 0x180e0dfe4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4320;

    // 0x180e0dfe8: imul rdi, rcx
    rdi = t190;

    // 0x180e0dfec: add rdi, r10
    rdi = v6926;

    // 0x180e0dfef: add r10, rcx
    r10 = v6924;

    // 0x180e0dff2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5746;

    // 0x180e0dff6: or rcx, qword ptr [rbp - 0x28]
    rcx = v5542;

    // 0x180e0dffa: imul rdi, rcx
    rdi = v6930;

    // 0x180e0dffe: mov rdx, rcx
    rdx = v6948;

    // 0x180e0e001: add rax, rdi
    rax = v6955;

    // 0x180e0e004: sub r10, rdi
    r10 = t191;

    // 0x180e0e011: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2963;

    // 0x180e0e01b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4333;

    // 0x180e0e022: sub rcx, r11
    rcx = t192;

    // 0x180e0e02f: add rcx, rdi
    rcx = t193;

    // 0x180e0e032: imul r8, rcx
    r8 = t194;

    // 0x180e0e036: mov r12, rcx
    r12 = v7000;

    // 0x180e0e046: add r11, r8
    r11 = t195;

    // 0x180e0e049: sub r9, r11
    r9 = t196;

    // 0x180e0e056: add r13, r9
    r13 = t197;

    // 0x180e0e05d: imul r13, rdx
    r13 = v7041;

    // 0x180e0e061: mov r14, qword ptr [rbp - 0x90]
    r14 = v4359;

    // 0x180e0e068: sub r14, r11
    r14 = t198;

    // 0x180e0e06b: sub r14, r13
    r14 = t199;

    // 0x180e0e06e: add r14, rdi
    r14 = t200;

    // 0x180e0e071: sub r12, r8
    r12 = t201;

    // 0x180e0e074: mov r15, qword ptr [rbp - 0x30]
    r15 = v6633;

    // 0x180e0e078: mov rdi, r15
    rdi = v7098;

    // 0x180e0e07b: or rdi, rbx
    rdi = v6593;

    // 0x180e0e07e: or rdi, qword ptr [rbp - 0x10]
    rdi = v7102;

    // 0x180e0e082: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6075;

    // 0x180e0e086: imul r14, rsi
    r14 = v7082;

    // 0x180e0e08a: sub r12, r13
    r12 = t202;

    // 0x180e0e08d: sub r12, r14
    r12 = t203;

    // 0x180e0e090: imul r12, rdi
    r12 = t204;

    // 0x180e0e094: or rdi, rsi
    rdi = t205;

    // 0x180e0e09e: imul r10, rdi
    r10 = t206;

    // 0x180e0e0a2: add r10, rax
    r10 = t207;

    // 0x180e0e0af: imul rax, qword ptr [rbp - 0x180]
    rax = t208;

    // 0x180e0e0b7: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3360;

    // 0x180e0e0be: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5422;

    // 0x180e0e0c2: lea r8, [rcx + rdi]
    r8 = v7178;

    // 0x180e0e0c6: add rcx, qword ptr [rbp - 0xb0]
    rcx = t209;

    // 0x180e0e0cd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3379;

    // 0x180e0e0d1: add rax, rdi
    rax = t210;

    // 0x180e0e0d4: imul r8, rdx
    r8 = v7182;

    // 0x180e0e0d8: add rax, r8
    rax = t211;

    // 0x180e0e0db: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3383;

    // 0x180e0e0e2: sub rdx, r8
    rdx = t212;

    // 0x180e0e0e5: mov r9, qword ptr [rbp - 0x178]
    r9 = v3404;

    // 0x180e0e0ec: sub r9, r8
    r9 = t213;

    // 0x180e0e0ef: sub rcx, r8
    rcx = t214;

    // 0x180e0e0f2: imul rdx, rsi
    rdx = v7216;

    // 0x180e0e0f6: add rax, rdx
    rax = t215;

    // 0x180e0e0f9: sub r9, rdx
    r9 = t216;

    // 0x180e0e0fc: sub rcx, rdx
    rcx = t217;

    // 0x180e0e0ff: mov r8, r9
    r8 = v7254;

    // 0x180e0e102: imul r8, rbx
    r8 = t218;

    // 0x180e0e10d: add rax, r8
    rax = t219;

    // 0x180e0e110: sub rcx, r8
    rcx = t220;

    // 0x180e0e113: sub r9, r8
    r9 = t221;

    // 0x180e0e11a: mov rsi, r15
    rsi = v7098;

    // 0x180e0e11d: add rax, rcx
    rax = v7287;

    // 0x180e0e120: sub r9, rcx
    r9 = v7303;

    // 0x180e0e128: add r9, rax
    r9 = v7317;

    // 0x180e0e12b: mov rcx, r9
    rcx = v7337;

    // 0x180e0e12e: add r13, r11
    r13 = t222;

    // 0x180e0e131: add r13, r14
    r13 = t223;

    // 0x180e0e13e: add r8, r13
    r8 = t224;

    // 0x180e0e141: add r8, r12
    r8 = t225;

    // 0x180e0e144: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5678;

    // 0x180e0e14c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2963;

    // 0x180e0e158: mov r11b, byte ptr [rbp - 2]
    r11 = t226;

    // 0x180e0e15c: mov r9d, r11d
    r9 = t227;

    // 0x180e0e15f: or r9b, al
    r9 = t228;

    // 0x180e0e166: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3478;

    // 0x180e0e16d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4415;

    // 0x180e0e179: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2792;

    // 0x180e0e180: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6741;

    // 0x180e0e188: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6772;

    // 0x180e0e1a2: setne cl
    rcx = t229;

    // 0x180e0e1a5: or cl, r11b
    rcx = t229;

    // 0x180e0e1a8: and cl, r9b
    rcx = t230;

    // 0x180e0e1af: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7142;

    // 0x180e0e1b6: or r10, rdi
    r10 = v7507;

    // 0x180e0e1c3: imul rcx, r10
    rcx = t231;

    // 0x180e0e1d1: add r8, rcx
    r8 = t232;

    // 0x180e0e1dc: mov rcx, r14
    rcx = v7390;

    // 0x180e0e1e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5422;

    // 0x180e0e1fc: mov r8, qword ptr [rbp - 0x138]
    r8 = v4372;

    // 0x180e0e203: imul rcx, r8
    rcx = t233;

    // 0x180e0e207: sub r8, rdx
    r8 = v7574;

    // 0x180e0e20a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3317;

    // 0x180e0e211: mov r9, r15
    r9 = v7588;

    // 0x180e0e214: imul r9, r8
    r9 = t234;

    // 0x180e0e218: sub rcx, rdx
    rcx = v7576;

    // 0x180e0e21b: sub rcx, r9
    rcx = t235;

    // 0x180e0e21e: imul rcx, qword ptr [rbp - 0x80]
    rcx = v7604;

    // 0x180e0e223: add rdx, r9
    rdx = v7592;

    // 0x180e0e226: sub r8, r9
    r8 = t236;

    // 0x180e0e229: add rdx, rcx
    rdx = t237;

    // 0x180e0e22c: sub r8, rcx
    r8 = t238;

    // 0x180e0e22f: imul r8, rdi
    r8 = t239;

    // 0x180e0e233: add r8, rdx
    r8 = t240;

    // 0x180e0e23d: mov r8, qword ptr [rbp - 0x140]
    r8 = v4398;

    // 0x180e0e244: mov r9, qword ptr [rbp - 0x128]
    r9 = v4576;

    // 0x180e0e24b: sub r8, r9
    r8 = v7671;

    // 0x180e0e24e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4385;

    // 0x180e0e255: mov r11, qword ptr [rbp - 0x120]
    r11 = v4599;

    // 0x180e0e25c: sbb rdx, r11
    rdx = v7683;

    // 0x180e0e280: or rax, rbx
    rax = v6593;

    // 0x180e0e283: or rax, rsi
    rax = v7736;

    // 0x180e0e286: or rcx, rax
    rcx = v7743;

    // 0x180e0e28d: mov rsi, rdx
    rsi = v7757;

    // 0x180e0e290: mov rax, rcx
    rax = v7750;

    // 0x180e0e296: or rdx, rsi
    rdx = v7761;

    // 0x180e0e299: add rax, r9
    rax = v7673;

    // 0x180e0e2b7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4471;

    // 0x180e0e2c2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3927;

    // 0x180e0e2c9: sub rdx, r8
    rdx = v7817;

    // 0x180e0e2cc: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5542;

    // 0x180e0e2d4: sub rax, r8
    rax = v7819;

    // 0x180e0e2d7: sub rax, rdx
    rax = v7839;

    // 0x180e0e2da: mov r14, qword ptr [rbp - 0x40]
    r14 = v5746;

    // 0x180e0e2e2: add rax, rdx
    rax = v7835;

    // 0x180e0e2e5: add r8, rax
    r8 = v7861;

    // 0x180e0e2ef: add rax, r8
    rax = v7869;

    // 0x180e0e2fc: mov r11, qword ptr [rbp - 0x48]
    r11 = v3379;

    // 0x180e0e300: mov r8, r11
    r8 = v7899;

    // 0x180e0e303: and r8, rdx
    r8 = t241;

    // 0x180e0e306: lea r9, [r11 + 0x58]
    r9 = t242;

    // 0x180e0e30a: and r9, rdx
    r9 = t243;

    // 0x180e0e30d: shr r11, 0x24
    r11 = t244;

    // 0x180e0e314: adc r11d, 0
    r11 = t245;

    // 0x180e0e31f: shl r11, 0x24
    r11 = t246;

    // 0x180e0e323: or r11, r9
    r11 = t247;

    // 0x180e0e326: mov rdx, r11
    rdx = v7961;

    // 0x180e0e333: imul rax, r11
    rax = t248;

    // 0x180e0e337: sub rdx, r12
    rdx = t249;

    // 0x180e0e33a: imul rdx, rbx
    rdx = v7976;

    // 0x180e0e33e: mov r9, rbx
    r9 = v7833;

    // 0x180e0e341: sub rax, r12
    rax = t250;

    // 0x180e0e344: sub rax, rdx
    rax = t251;

    // 0x180e0e34b: add rax, rdx
    rax = v7984;

    // 0x180e0e34e: add r12, rax
    r12 = t252;

    // 0x180e0e351: neg rax
    rax = t253;

    // 0x180e0e354: imul rax, rdi
    rax = t254;

    // 0x180e0e358: add rax, r12
    rax = t255;

    // 0x180e0e362: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4441;

    // 0x180e0e369: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4757;

    // 0x180e0e370: sub rdx, rdi
    rdx = v8057;

    // 0x180e0e373: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4428;

    // 0x180e0e37a: mov r8, qword ptr [rbp - 0x150]
    r8 = v4778;

    // 0x180e0e381: sbb rsi, r8
    rsi = v8069;

    // 0x180e0e388: mov rax, rcx
    rax = v7750;

    // 0x180e0e38e: or rsi, rdx
    rsi = v8088;

    // 0x180e0e391: add rax, rdi
    rax = v8059;

    // 0x180e0e3af: imul rax, r10
    rax = t256;

    // 0x180e0e3bd: add rcx, rax
    rcx = t257;

    // 0x180e0e3cf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5327;

    // 0x180e0e3d6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5777;

    // 0x180e0e3da: sub rcx, rsi
    rcx = t258;

    // 0x180e0e3e7: add rax, rcx
    rax = t259;

    // 0x180e0e3ee: lea rcx, [rsi + rax]
    rcx = v8168;

    // 0x180e0e3f2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6248;

    // 0x180e0e3f6: sub rdi, rcx
    rdi = t260;

    // 0x180e0e403: add rdx, rdi
    rdx = t261;

    // 0x180e0e406: mov r10, qword ptr [rbp - 0x108]
    r10 = v6593;

    // 0x180e0e40d: imul rdx, r10
    rdx = t262;

    // 0x180e0e411: add rcx, rdx
    rcx = t263;

    // 0x180e0e41e: sub rdi, rcx
    rdi = t264;

    // 0x180e0e421: mov rcx, rsi
    rcx = v8168;

    // 0x180e0e424: add rcx, qword ptr [rbp - 0xf0]
    rcx = t265;

    // 0x180e0e42b: add rcx, rax
    rcx = v8242;

    // 0x180e0e42e: add rcx, rdx
    rcx = t266;

    // 0x180e0e43b: add rax, rcx
    rax = t267;

    // 0x180e0e43e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6717;

    // 0x180e0e446: add rax, rdi
    rax = v8268;

    // 0x180e0e45a: imul rax, r15
    rax = t268;

    // 0x180e0e468: imul rdx, r15
    rdx = t269;

    // 0x180e0e476: add rcx, rdx
    rcx = t270;

    // 0x180e0e479: imul rcx, r9
    rcx = v8315;

    // 0x180e0e47d: sub rdx, rcx
    rdx = t271;

    // 0x180e0e48a: add rdi, rdx
    rdi = t272;

    // 0x180e0e491: sub rdx, rdi
    rdx = v8327;

    // 0x180e0e49e: add r8, rdx
    r8 = t273;

    // 0x180e0e4a1: imul r8, qword ptr [rbp - 0x38]
    r8 = v8359;

    // 0x180e0e4a6: sub rdx, r8
    rdx = t274;

    // 0x180e0e4b3: add r9, rdx
    r9 = t275;

    // 0x180e0e4b6: imul r9, r10
    r9 = t276;

    // 0x180e0e4ba: sub rdx, r9
    rdx = t277;

    // 0x180e0e4c7: add r10, rdx
    r10 = t278;

    // 0x180e0e4cf: sub rdx, r10
    rdx = v8393;

    // 0x180e0e4dc: add rsi, rdx
    rsi = t279;

    // 0x180e0e4e3: add rax, qword ptr [rbp - 0x190]
    rax = t280;

    // 0x180e0e4ea: add rax, rcx
    rax = t281;

    // 0x180e0e4ed: add rax, rdi
    rax = v8445;

    // 0x180e0e4f0: add rax, r8
    rax = t282;

    // 0x180e0e4f3: add rax, r9
    rax = t283;

    // 0x180e0e4f6: add rax, r10
    rax = v8469;

    // 0x180e0e4f9: add rax, rsi
    rax = v8477;

    // 0x180e0e4fc: add rax, qword ptr [rbp - 0x20]
    rax = t284;

    // 0x180e0e50a: add rcx, rax
    rcx = t285;

    // 0x180e0e50d: mov r12, r13
    r12 = v7428;

    // 0x180e0e517: pop rbp
    rbp = v2057;

    // 0x180400942: mov rsp, r12
    rsp = v8511;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7443;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7164;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7345;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7373;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7532;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7652;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7889;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8038;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8153;

    // 0x1800014bc: mov rsi, rdx
    rsi = v8555;

    // 0x1800014bf: mov rax, rcx
    rax = v8553;

    // 0x1800014cc: mov r8, rcx
    r8 = v8553;

    // 0x1800014cf: imul r8, rdx
    r8 = t286;

    // 0x1800014d3: mov r10, r8
    r10 = v8657;

    // 0x1800014d6: shr r10, 0x20
    r10 = t287;

    // 0x1800014da: mov rcx, r8
    rcx = v8657;

    // 0x1800014dd: shr rcx, 0x3c
    rcx = t288;

    // 0x1800014e1: shr r10, cl
    r10 = t289;

    // 0x1800014e4: xor r10, r8
    r10 = t290;

    // 0x1800014e7: imul r10, rdx
    r10 = t291;

    // 0x1800014eb: xor r10, rax
    r10 = t292;

    // 0x1800014ee: mov rcx, qword ptr [rsi + 0x18]
    rcx = v5085;

    // 0x1800014fc: imul rdx, r10
    rdx = t293;

    // 0x18000150a: xor rdi, rdx
    rdi = t294;

    // 0x1800015d9: pop rdi
    rdi = v8539;

    // 0x1800015da: pop rsi
    rsi = v8581;

    // 0x180390143: pop rax
    rax = v8651;

    // 0x18039025e: pop rbx
    rbx = v8573;

    // 0x18039025f: pop rax
    rax = v8835;

    // 0x1803901b4: pop rax
    rax = v8962;

    // 0x18156afef: mov rax, qword ptr [r12]
    rax = v9389;

    // 0x1815bb0ef: mov rbp, rsp
    rbp = v9482;

    // 0x1815bb0f2: sub rsp, 0x710
    rsp = 0x7fff001fe720;

    // 0x1815bb0f9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8767;

    // 0x1815bb101: mov rbx, qword ptr [r12 + 0x170]
    rbx = v9123;

    // 0x1815bb109: mov r14, qword ptr [r12 + 0x198]
    r14 = v9443;

    // 0x1815bb153: sub rsi, rdx
    rsi = t295;

    // 0x1815bb156: mov r8, rsi
    r8 = v9570;

    // 0x1815bb159: sub r8, r13
    r8 = t296;

    // 0x1815bb166: mov r9, rbx
    r9 = v9506;

    // 0x1815bb169: xor r9, rdi
    r9 = t297;

    // 0x1815bb16c: imul r9, rdi
    r9 = t298;

    // 0x1815bb17b: mov rax, r9
    rax = v9599;

    // 0x1815bb181: shr rax, cl
    rax = t299;

    // 0x1815bb18e: add r10, r8
    r10 = t300;

    // 0x1815bb195: mov r8, r9
    r8 = v9599;

    // 0x1815bb198: shr r8, 0x20
    r8 = t301;

    // 0x1815bb19c: mov ecx, eax
    rcx = t302;

    // 0x1815bb19e: shr r8, cl
    r8 = t303;

    // 0x1815bb1a1: add r13, rdx
    r13 = t304;

    // 0x1815bb1a4: add r13, r10
    r13 = v9664;

    // 0x1815bb1ae: xor r8, r9
    r8 = t305;

    // 0x1815bb1b1: mov r10, r8
    r10 = v9691;

    // 0x1815bb1be: mov r9, rbx
    r9 = v9506;

    // 0x1815bb1c1: xor r9, r8
    r9 = t306;

    // 0x1815bb1c4: imul r9, r8
    r9 = t307;

    // 0x1815bb1c8: mov rax, r9
    rax = v9711;

    // 0x1815bb1d1: shr rax, cl
    rax = t308;

    // 0x1815bb1d4: imul r10, rdi
    r10 = t309;

    // 0x1815bb1d8: mov rdi, r9
    rdi = v9711;

    // 0x1815bb1db: shr rdi, 0x20
    rdi = t310;

    // 0x1815bb1df: mov ecx, eax
    rcx = t311;

    // 0x1815bb1e1: shr rdi, cl
    rdi = t312;

    // 0x1815bb1e4: xor rdi, r9
    rdi = t313;

    // 0x1815bb1e7: imul rdi, r8
    rdi = t314;

    // 0x1815bb1eb: xor rdi, r10
    rdi = t315;

    // 0x1815bb1ee: mov r11, r10
    r11 = v9728;

    // 0x1815bb1fb: mov r9, rbx
    r9 = v9506;

    // 0x1815bb1fe: xor r9, r8
    r9 = t316;

    // 0x1815bb201: imul r9, r8
    r9 = t317;

    // 0x1815bb205: mov rax, r9
    rax = v9782;

    // 0x1815bb212: shr rax, cl
    rax = t318;

    // 0x1815bb21f: xor r10, rdi
    r10 = t319;

    // 0x1815bb222: mov rdi, r9
    rdi = v9782;

    // 0x1815bb225: shr rdi, 0x20
    rdi = t320;

    // 0x1815bb229: mov ecx, eax
    rcx = t321;

    // 0x1815bb22b: shr rdi, cl
    rdi = t322;

    // 0x1815bb22e: xor rdi, r9
    rdi = t323;

    // 0x1815bb231: imul rdi, r8
    rdi = t324;

    // 0x1815bb235: xor rdi, r11
    rdi = t325;

    // 0x1815bb249: xor rax, rdi
    rax = t326;

    // 0x1815bb24e: or rax, r10
    rax = t327;

    // 0x1815bb251: sete dil
    rdi = t328;

    // 0x1815bb25f: mov r9, rbx
    r9 = v9506;

    // 0x1815bb262: xor r9, r8
    r9 = t329;

    // 0x1815bb265: imul r9, r8
    r9 = t330;

    // 0x1815bb269: mov rax, r9
    rax = v9894;

    // 0x1815bb26f: shr rax, cl
    rax = t331;

    // 0x1815bb272: mov r10, r9
    r10 = v9894;

    // 0x1815bb275: shr r10, 0x20
    r10 = t332;

    // 0x1815bb279: mov ecx, eax
    rcx = t333;

    // 0x1815bb27b: shr r10, cl
    r10 = t334;

    // 0x1815bb27e: xor r10, r9
    r10 = t335;

    // 0x1815bb281: imul r10, r8
    r10 = t336;

    // 0x1815bb285: xor r10, r11
    r10 = t337;

    // 0x1815bb29a: sete al
    rax = t338;

    // 0x1815bb29d: and eax, edi
    rax = t339;

    // 0x1815bb29f: mov r10, rax
    r10 = v9961;

    // 0x1815bb2b3: imul rax, rbx
    rax = t340;

    // 0x1815bb2c1: and r8, rax
    r8 = t341;

    // 0x1815bb2c4: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v8565;

    // 0x1815bb2cc: lea r9, [rax + rdi]
    r9 = t342;

    // 0x1815bb2d0: lea rcx, [rax + rdi]
    rcx = t342;

    // 0x1815bb2d4: add rcx, 0x1c
    rcx = t343;

    // 0x1815bb2d8: shr rdi, 0x2a
    rdi = t344;

    // 0x1815bb2dc: shr rax, 0x2a
    rax = t345;

    // 0x1815bb2e0: add eax, edi
    rax = t346;

    // 0x1815bb2ec: imul rdi, r10
    rdi = t347;

    // 0x1815bb2f0: add rdi, qword ptr [r12 + 0x50]
    rdi = t348;

    // 0x1815bb313: and r9, r11
    r9 = t349;

    // 0x1815bb31c: seta r10b
    r10 = t350;

    // 0x1815bb320: and rcx, r11
    rcx = t351;

    // 0x1815bb327: adc r10d, eax
    r10 = t352;

    // 0x1815bb337: mov rax, r8
    rax = v10119;

    // 0x1815bb33a: mov r11, r8
    r11 = v10119;

    // 0x1815bb33d: sub rax, rdx
    rax = t353;

    // 0x1815bb340: add rax, rcx
    rax = t354;

    // 0x1815bb343: shl r10, 0x2a
    r10 = t355;

    // 0x1815bb347: add rax, r10
    rax = t356;

    // 0x1815bb35b: mov r13, r14
    r13 = v9508;

    // 0x1815bb361: lea rcx, [rdi + rdx]
    rcx = t357;

    // 0x1815bb369: mov r9, r8
    r9 = v10187;

    // 0x1815bb37d: imul rdi, rbx
    rdi = t358;

    // 0x1815bb381: mov r8, qword ptr [r12 + 0x178]
    r8 = v8595;

    // 0x1815bb390: sub r8, rcx
    r8 = t359;

    // 0x1815bb393: add r8, rdi
    r8 = t360;

    // 0x1815bb3a3: add r8, rdi
    r8 = t361;

    // 0x1815bb3a6: sub r8, rax
    r8 = v10246;

    // 0x1815bb3b3: add rdi, r8
    rdi = t362;

    // 0x1815bb3c0: add r8, rcx
    r8 = t363;

    // 0x1815bb3d1: mov rcx, qword ptr [r12]
    rcx = v9422;

    // 0x1815bb3dc: mov rcx, qword ptr [r12 + 0x38]
    rcx = v8657;

    // 0x1815bb40e: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8704;

    // 0x1815bb41a: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8708;

    // 0x1815bb429: mov r10, qword ptr [r12 + 0xa0]
    r10 = v8561;

    // 0x1815bb431: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v9110;

    // 0x1815bb440: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8567;

    // 0x1815bb44f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8959;

    // 0x1815bb45e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8575;

    // 0x1815bb495: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v9672;

    // 0x1815bb49c: movups xmm0, xmmword ptr [rcx + r12]
    zmm0 = 0x0;

    // 0x1815bb4a5: add rax, r8
    rax = v10274;

    // 0x1815bb4a8: movdqu xmm1, xmmword ptr [rdi + rax]
    zmm1 = 0x0;

    // 0x1815bb4c1: mov rax, r12
    rax = v10506;

    // 0x1815bb4cb: sub rax, r10
    rax = t364;

    // 0x1815bb4ce: mov rcx, r15
    rcx = v9566;

    // 0x1815bb4dc: sub rax, rdi
    rax = t365;

    // 0x1815bb4e9: add rcx, rax
    rcx = t366;

    // 0x1815bb4f0: add rdi, r10
    rdi = t367;

    // 0x1815bb4f3: add rdi, rcx
    rdi = v10568;

    // 0x1815bb4fd: add r11, rsi
    r11 = t368;

    // 0x1815bb50d: sub rsi, rcx
    rsi = t369;

    // 0x1815bb51a: add rax, rsi
    rax = t370;

    // 0x1815bb51d: add rcx, rdx
    rcx = t371;

    // 0x1815bb52b: add rcx, rax
    rcx = v10630;

    // 0x1815bb543: mov r10, rcx
    r10 = v10672;

    // 0x1815bb55c: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1815bb580: imul rax, rbx
    rax = t372;

    // 0x1815bb595: mov rdi, r13
    rdi = v10175;

    // 0x1815bb5b0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v10399;

    // 0x1815bb5c7: add rcx, rax
    rcx = t373;

    // 0x1815bb5db: imul rax, rbx
    rax = t374;

    // 0x1815bb5fa: mov rdx, r13
    rdx = v10804;

    // 0x1815bb603: add rdx, rax
    rdx = t375;

    // 0x1815bb606: sub rdx, rcx
    rdx = v10915;

    // 0x1815bb609: add rcx, r12
    rcx = v10506;

    // 0x1815bb61d: add rdx, rax
    rdx = t376;

    // 0x1815bb634: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v10343;

    // 0x1815bb643: mov r15, r14
    r15 = v10369;

    // 0x1815bb74e: mov rsi, rcx
    rsi = v11393;

    // 0x1815bb797: mov r12, qword ptr [rbp - 0x60]
    r12 = v10175;

    // 0x1815bb7aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11048;

    // 0x1815bb7b6: mov r9, qword ptr [rbp - 0x40]
    r9 = v10685;

    // 0x1815bb7d1: mov rbx, r12
    rbx = v11532;

    // 0x1815bb819: mov rax, r9
    rax = v11585;

    // 0x1815bb8ba: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10698;

    // 0x1815bb9c7: mov r11, rsi
    r11 = v12419;

    // 0x1815bb9ca: xor r11, rax
    r11 = v12426;

    // 0x1815bb9d1: mov rax, qword ptr [rbp - 0x60]
    rax = v10175;

    // 0x1815bb9dd: mov rax, r11
    rax = v12437;

    // 0x1815bb9e5: mov rdi, r11
    rdi = v12437;

    // 0x1815bb9fb: mov r15, rsi
    r15 = v12419;

    // 0x1815bb9fe: xor r15, rax
    r15 = v12489;

    // 0x1815bba05: mov rax, r15
    rax = v12500;

    // 0x1815bba0d: mov r12, r15
    r12 = v12500;

    // 0x1815bba23: mov r9, rsi
    r9 = v12419;

    // 0x1815bba26: xor r9, rax
    r9 = v12533;

    // 0x1815bba2d: mov rax, r9
    rax = v12544;

    // 0x1815bba47: mov r8, r9
    r8 = v12544;

    // 0x1815bba5d: xor rsi, r13
    rsi = v12599;

    // 0x1815bba64: mov rax, rsi
    rax = v12608;

    // 0x1815bba7e: mov rbx, rsi
    rbx = v12608;

    // 0x1815bba87: shr rbx, cl
    rbx = v12659;

    // 0x1815bba9b: xor r12, r15
    r12 = v12500;

    // 0x1815bbb25: mov rax, qword ptr [rbp - 0x60]
    rax = v10175;

    // 0x1815bbb2f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v11514;

    // 0x1815bbb46: mov r14, qword ptr [rbp - 0x40]
    r14 = v10685;

    // 0x1815bbb51: mov r9, qword ptr [rbp - 0x28]
    r9 = v10993;

    // 0x1815bbb9e: mov rax, qword ptr [rbp - 0x10]
    rax = v11048;

    // 0x1815bbbba: mov r11, r9
    r11 = v12920;

    // 0x1815bbbc2: mov r13, rax
    r13 = v13025;

    // 0x1815bbc2c: mov r9, r8
    r9 = v13219;

    // 0x1815bbc7e: mov rsi, rcx
    rsi = v13346;

    // 0x1815bbcd5: mov rcx, r11
    rcx = v13065;

    // 0x1815bbce3: mov rax, r13
    rax = v13076;

    // 0x1815bbcf1: mov rdx, r14
    rdx = v12909;

    // 0x1815bbd1c: mov rcx, r13
    rcx = v13076;

    // 0x1815bbd2a: mov r12, r14
    r12 = v12909;

    // 0x1815bbd31: mov r8, r11
    r8 = v13065;

    // 0x1815bbd5d: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v12924;

    // 0x1815bbd8f: mov r11, qword ptr [rbp - 0x80]
    r11 = v11818;

    // 0x1815bbf41: mov r8, rdx
    r8 = v14439;

    // 0x1815bbf44: xor r8, rax
    r8 = v14446;

    // 0x1815bbf4b: mov rax, r8
    rax = v14457;

    // 0x1815bbf57: mov r9, r8
    r9 = v14457;

    // 0x1815bbf6d: mov rdi, rdx
    rdi = v14439;

    // 0x1815bbf70: xor rdi, rax
    rdi = v14492;

    // 0x1815bbf77: mov rax, rdi
    rax = v14503;

    // 0x1815bbf7f: mov r10, rdi
    r10 = v14503;

    // 0x1815bbf95: mov r15, rdx
    r15 = v14439;

    // 0x1815bbf98: xor r15, r14
    r15 = v14536;

    // 0x1815bbf9f: mov rax, r15
    rax = v14547;

    // 0x1815bbfaa: mov r12, r15
    r12 = v14547;

    // 0x1815bbfc0: xor rdx, r11
    rdx = v14587;

    // 0x1815bbfc7: mov rax, rdx
    rax = v14596;

    // 0x1815bbfd5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13517;

    // 0x1815bbfef: mov rbx, rdx
    rbx = v14596;

    // 0x1815bbffb: xor r9, r8
    r9 = v14457;

    // 0x1815bc00c: xor r10, rdi
    r10 = v14503;

    // 0x1815bc096: mov rax, qword ptr [rbp - 0x68]
    rax = v12857;

    // 0x1815bc0a3: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v13470;

    // 0x1815bc0e0: mov rdi, r10
    rdi = v14939;

    // 0x1815bc0e3: xor rdi, rax
    rdi = v14946;

    // 0x1815bc0ea: mov rax, rdi
    rax = v14957;

    // 0x1815bc0f6: mov r8, rdi
    r8 = v14957;

    // 0x1815bc10c: mov rbx, r10
    rbx = v14939;

    // 0x1815bc10f: xor rbx, r11
    rbx = v14992;

    // 0x1815bc116: mov rax, rbx
    rax = v15003;

    // 0x1815bc11e: mov r15, rbx
    r15 = v15003;

    // 0x1815bc134: mov rdx, r10
    rdx = v14939;

    // 0x1815bc137: xor rdx, r12
    rdx = v15036;

    // 0x1815bc13e: mov rax, rdx
    rax = v15047;

    // 0x1815bc146: mov r13, rdx
    r13 = v15047;

    // 0x1815bc15c: xor r10, r9
    r10 = v15080;

    // 0x1815bc163: mov rax, r10
    rax = v15089;

    // 0x1815bc16b: mov rsi, r10
    rsi = v15089;

    // 0x1815bc177: xor r8, rdi
    r8 = v14957;

    // 0x1815bc188: xor r15, rbx
    r15 = v15003;

    // 0x1815bc19f: xor r13, rdx
    r13 = v15047;

    // 0x1815bc1b9: xor rsi, r10
    rsi = v15089;

    // 0x1815bc1e2: mov r12, qword ptr [rbp - 0x60]
    r12 = v10175;

    // 0x1815bc20e: mov r11, qword ptr [rbp - 0x88]
    r11 = v14620;

    // 0x1815bc224: mov rax, qword ptr [rbp - 0x208]
    rax = v11456;

    // 0x1815bc231: mov rdx, rax
    rdx = v15338;

    // 0x1815bc25b: mov rsi, qword ptr [rbp - 0x318]
    rsi = v14080;

    // 0x1815bc2a3: mov rax, qword ptr [rbp - 0x80]
    rax = v11818;

    // 0x1815bc2e9: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v13183;

    // 0x1815bc2f4: mov rax, qword ptr [rbp - 0x230]
    rax = v13433;

    // 0x1815bc339: mov r9, qword ptr [rbp - 0x28]
    r9 = v10993;

    // 0x1815bc340: mov r8, qword ptr [rbp - 0x40]
    r8 = v10685;

    // 0x1815bc3b7: mov r13, r9
    r13 = v15792;

    // 0x1815bc3ba: mov r10, r9
    r10 = v15792;

    // 0x1815bc3c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11048;

    // 0x1815bc3cb: mov rax, rsi
    rax = v16017;

    // 0x1815bc3d9: mov r12, r8
    r12 = v15796;

    // 0x1815bc3dc: mov rax, r8
    rax = v15796;

    // 0x1815bc409: mov rdi, r9
    rdi = v16099;

    // 0x1815bc413: mov rax, rsi
    rax = v16017;

    // 0x1815bc416: mov r11, rsi
    r11 = v16017;

    // 0x1815bc424: mov rsi, r8
    rsi = v15796;

    // 0x1815bc42b: mov rax, r10
    rax = v15999;

    // 0x1815bc42e: mov r14, r10
    r14 = v15999;

    // 0x1815bc46f: mov r15, r12
    r15 = v16039;

    // 0x1815bc479: mov rdi, r15
    rdi = v16269;

    // 0x1815bc486: mov r15, r14
    r15 = v16242;

    // 0x1815bc490: mov r14, r11
    r14 = v16291;

    // 0x1815bc526: mov r8, qword ptr [rbp - 0x10]
    r8 = v11048;

    // 0x1815bc52a: mov rax, r8
    rax = v16567;

    // 0x1815bc538: mov rsi, r12
    rsi = v16039;

    // 0x1815bc546: mov rax, qword ptr [rbp - 0x28]
    rax = v10993;

    // 0x1815bc54a: mov rdi, rax
    rdi = v16609;

    // 0x1815bc569: mov r14, rax
    r14 = v16609;

    // 0x1815bc56c: mov r15, rax
    r15 = v16609;

    // 0x1815bc57a: mov rax, r8
    rax = v16567;

    // 0x1815bc588: mov r9, r12
    r9 = v16039;

    // 0x1815bc598: mov rdx, r8
    rdx = v16567;

    // 0x1815bc5a6: mov r10, r12
    r10 = v16039;

    // 0x1815bc5df: mov rax, qword ptr [rbp - 0x80]
    rax = v11818;

    // 0x1815bc64e: mov rax, qword ptr [rbp - 0x2b0]
    rax = v16780;

    // 0x1815bc661: mov rax, qword ptr [rbp - 0xf0]
    rax = v16099;

    // 0x1815bc6dc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v16099;

    // 0x1815bc6eb: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17055;

    // 0x1815bc77b: mov r8, rsi
    r8 = v17448;

    // 0x1815bc77e: xor r8, rax
    r8 = v17455;

    // 0x1815bc785: mov rax, r8
    rax = v17466;

    // 0x1815bc790: mov r11, r8
    r11 = v17466;

    // 0x1815bc7a6: mov r15, rsi
    r15 = v17448;

    // 0x1815bc7a9: xor r15, rax
    r15 = v17501;

    // 0x1815bc7b0: mov rax, r15
    rax = v17512;

    // 0x1815bc7b8: mov r14, r15
    r14 = v17512;

    // 0x1815bc7ce: mov r12, rsi
    r12 = v17448;

    // 0x1815bc7d1: xor r12, rdx
    r12 = v17545;

    // 0x1815bc7d8: mov rax, r12
    rax = v17556;

    // 0x1815bc7e0: mov r13, r12
    r13 = v17556;

    // 0x1815bc7f6: xor rsi, rdi
    rsi = v17589;

    // 0x1815bc7fd: mov rax, rsi
    rax = v17598;

    // 0x1815bc80c: mov r10, rsi
    r10 = v17598;

    // 0x1815bc85d: xor r13, r12
    r13 = v17556;

    // 0x1815bc877: xor r10, rsi
    r10 = v17598;

    // 0x1815bc8a5: mov r14, qword ptr [rbp - 0x40]
    r14 = v10685;

    // 0x1815bc8a9: mov r12, r14
    r12 = v17827;

    // 0x1815bc8b0: mov r13, qword ptr [rbp - 0x28]
    r13 = v10993;

    // 0x1815bc8b4: mov rcx, r13
    rcx = v17838;

    // 0x1815bc8c4: mov r8, rcx
    r8 = v17842;

    // 0x1815bc8da: mov r10, rcx
    r10 = v17884;

    // 0x1815bc8fb: mov rax, qword ptr [rbp - 0x68]
    rax = v12857;

    // 0x1815bc8ff: mov rsi, qword ptr [rbp - 0x190]
    rsi = v16535;

    // 0x1815bc92f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11048;

    // 0x1815bc933: mov rax, rdx
    rax = v18020;

    // 0x1815bc95e: mov rax, r13
    rax = v17838;

    // 0x1815bc967: mov rsi, rax
    rsi = v18081;

    // 0x1815bc974: mov rax, rdx
    rax = v18020;

    // 0x1815bc982: mov rdx, r14
    rdx = v17827;

    // 0x1815bc9eb: mov r9, r13
    r9 = v17838;

    // 0x1815bc9f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v11048;

    // 0x1815bc9fd: mov r8, r13
    r8 = v18295;

    // 0x1815bca0b: mov r10, r14
    r10 = v17827;

    // 0x1815bca92: mov rax, r14
    rax = v17827;

    // 0x1815bca99: mov r8, r13
    r8 = v18295;

    // 0x1815bcaa4: mov r15, qword ptr [rbp - 0x30]
    r15 = v10356;

    // 0x1815bcaae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10993;

    // 0x1815bcab2: mov r9, rsi
    r9 = v18580;

    // 0x1815bcac5: mov r10, r13
    r10 = v18295;

    // 0x1815bcad9: mov rax, r13
    rax = v18295;

    // 0x1815bcb10: mov rax, r13
    rax = v18295;

    // 0x1815bcb25: mov rax, r13
    rax = v18295;

    // 0x1815bcb33: mov rcx, r14
    rcx = v17827;

    // 0x1815bcb77: mov r14, qword ptr [rbp - 0x80]
    r14 = v11818;

    // 0x1815bcbed: mov rax, qword ptr [rbp - 0x250]
    rax = v18812;

    // 0x1815bcc00: mov rax, qword ptr [rbp - 0x58]
    rax = v17884;

    // 0x1815bcc7e: mov rax, qword ptr [rbp - 0x58]
    rax = v17884;

    // 0x1815bccbb: mov r9, qword ptr [rbp - 0x2d8]
    r9 = v18611;

    // 0x1815bcd2f: mov r14, rdi
    r14 = v19494;

    // 0x1815bcd32: xor r14, rax
    r14 = v19501;

    // 0x1815bcd39: mov rax, r14
    rax = v19512;

    // 0x1815bcd46: mov rdx, r14
    rdx = v19512;

    // 0x1815bcd5c: mov r10, rdi
    r10 = v19494;

    // 0x1815bcd5f: xor r10, rax
    r10 = v19547;

    // 0x1815bcd66: mov rax, r10
    rax = v19558;

    // 0x1815bcd6f: mov r12, r10
    r12 = v19558;

    // 0x1815bcd85: mov r8, rdi
    r8 = v19494;

    // 0x1815bcd88: xor r8, r13
    r8 = v19591;

    // 0x1815bcd8f: mov rax, r8
    rax = v19602;

    // 0x1815bcd98: mov rbx, r8
    rbx = v19602;

    // 0x1815bcdae: xor rdi, r11
    rdi = v19635;

    // 0x1815bcdb5: mov rax, rdi
    rax = v19644;

    // 0x1815bcdcc: mov r15, rdi
    r15 = v19644;

    // 0x1815bce8f: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v18524;

    // 0x1815bcecc: mov rdx, r8
    rdx = v19970;

    // 0x1815bcecf: xor rdx, rax
    rdx = v19977;

    // 0x1815bced6: mov rax, rdx
    rax = v19988;

    // 0x1815bcee2: mov r9, rdx
    r9 = v19988;

    // 0x1815bcef8: mov r14, r8
    r14 = v19970;

    // 0x1815bcefb: xor r14, r11
    r14 = v20023;

    // 0x1815bcf02: mov rax, r14
    rax = v20034;

    // 0x1815bcf0a: mov r10, r14
    r10 = v20034;

    // 0x1815bcf20: mov rdi, r8
    rdi = v19970;

    // 0x1815bcf23: xor rdi, r12
    rdi = v20067;

    // 0x1815bcf2a: mov rax, rdi
    rax = v20078;

    // 0x1815bcf32: mov r13, rdi
    r13 = v20078;

    // 0x1815bcf48: xor r8, rbx
    r8 = v20111;

    // 0x1815bcf4f: mov rax, r8
    rax = v20120;

    // 0x1815bcf57: mov rsi, r8
    rsi = v20120;

    // 0x1815bcf63: xor r9, rdx
    r9 = v19988;

    // 0x1815bcf74: xor r10, r14
    r10 = v20034;

    // 0x1815bcf8b: xor r13, rdi
    r13 = v20078;

    // 0x1815bcfd4: mov r13, qword ptr [rbp - 0x60]
    r13 = v10175;

    // 0x1815bd00a: mov rcx, qword ptr [rbp - 0x388]
    rcx = v16498;

    // 0x1815bd031: mov rdx, rcx
    rdx = v20358;

    // 0x1815bd054: mov r8, qword ptr [rbp - 0x268]
    r8 = v19394;

    // 0x1815bd089: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v16445;

    // 0x1815bd0ec: mov rdx, qword ptr [rbp - 0x210]
    rdx = v18238;

    // 0x1815bd13c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10993;

    // 0x1815bd14f: mov r8, r13
    r8 = v20278;

    // 0x1815bd1bd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11048;

    // 0x1815bd1c3: mov rax, qword ptr [rbp - 0x30]
    rax = v10356;

    // 0x1815bd1dd: mov rcx, rdi
    rcx = v21047;

    // 0x1815bd1ed: mov rdx, rax
    rdx = v21051;

    // 0x1815bd232: mov rcx, rdx
    rcx = v21115;

    // 0x1815bd28f: mov rcx, qword ptr [rbp - 0x228]
    rcx = v11714;

    // 0x1815bd2ae: mov rax, qword ptr [rbp - 0x80]
    rax = v11818;

    // 0x1815bd2ca: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11656;

    // 0x1815bd300: mov rdx, rsi
    rdx = v21406;

    // 0x1815bd30d: mov r8, rcx
    r8 = v21324;

    // 0x1815bd322: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v21064;

    // 0x1815bd441: mov r9, rsi
    r9 = v21951;

    // 0x1815bd444: xor r9, rax
    r9 = v21958;

    // 0x1815bd44b: mov rax, r9
    rax = v21969;

    // 0x1815bd456: mov r11, r9
    r11 = v21969;

    // 0x1815bd46c: mov r12, rsi
    r12 = v21951;

    // 0x1815bd46f: xor r12, rax
    r12 = v22004;

    // 0x1815bd476: mov rax, r12
    rax = v22015;

    // 0x1815bd47e: mov r14, r12
    r14 = v22015;

    // 0x1815bd494: mov rdx, rsi
    rdx = v21951;

    // 0x1815bd497: xor rdx, r13
    rdx = v22048;

    // 0x1815bd49e: mov rax, rdx
    rax = v22059;

    // 0x1815bd4b0: mov r10, rdx
    r10 = v22059;

    // 0x1815bd4c6: xor rsi, r15
    rsi = v22106;

    // 0x1815bd4cd: mov rax, rsi
    rax = v22115;

    // 0x1815bd4ea: mov r8, rsi
    r8 = v22115;

    // 0x1815bd542: xor r8, rsi
    r8 = v22115;

    // 0x1815bd5b3: mov r13, qword ptr [rbp - 0x30]
    r13 = v10356;

    // 0x1815bd5c4: mov r15, qword ptr [rbp - 0x270]
    r15 = v13029;

    // 0x1815bd5fb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v13078;

    // 0x1815bd65c: mov r8, rdi
    r8 = v22625;

    // 0x1815bd66d: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v13250;

    // 0x1815bd699: mov rbx, rax
    rbx = v22714;

    // 0x1815bd6f5: mov rdx, r13
    rdx = v22422;

    // 0x1815bd705: mov rax, qword ptr [rbp - 0x118]
    rax = v13537;

    // 0x1815bd71c: or bl, al
    rbx = 0x0;

    // 0x1815bd728: mov rax, r13
    rax = v22422;

    // 0x1815bd72b: mov rdx, r13
    rdx = v22422;

    // 0x1815bd732: mov r13, qword ptr [rbp - 0x198]
    r13 = v13619;

    // 0x1815bd740: mov rsi, qword ptr [rbp - 0x220]
    rsi = v13684;

    // 0x1815bd776: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11818;

    // 0x1815bd7cb: or r14b, r10b
    r14 = 0x0;

    // 0x1815bd7d8: mov rax, qword ptr [rbp - 0x220]
    rax = v13684;

    // 0x1815bd7ee: mov r13, r9
    r13 = v23205;

    // 0x1815bd7f4: mov rdx, rax
    rdx = v23189;

    // 0x1815bd801: and r10b, 0x1f
    r10 = 0x0;

    // 0x1815bd808: seta dil
    rdi = 0x0;

    // 0x1815bd80c: sub r15b, dil
    r15 = 0x0;

    // 0x1815bd81b: mov r9b, byte ptr [rbp - 0x38]
    r9 = 0xe9;

    // 0x1815bd831: or al, sil
    rax = 0x0;

    // 0x1815bd834: sub r12b, al
    r12 = 0x0;

    // 0x1815bd844: movzx r8d, byte ptr [rbp - 0x1c0]
    r8 = 0x0;

    // 0x1815bd869: or cl, dl
    rcx = 0x0;

    // 0x1815bd875: sete sil
    rsi = 0x0;

    // 0x1815bd880: sub r11b, dil
    r11 = 0xe9;

    // 0x1815bd88a: lea edx, [r11 + rsi]
    rdx = 0xe9;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t384;
    *(uint8_t*)0x7fff001fee7e = t385;
    *(uint8_t*)0x7fff001fee7d = t386;
    *(uint8_t*)0x7fff001fee7c = t387;
    *(uint8_t*)0x7fff001fee7b = t388;
    *(uint8_t*)0x7fff001fee7a = t389;
    *(uint8_t*)0x7fff001fee79 = t390;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t426;
    *(uint8_t*)0x7fff001fef0e = t427;
    *(uint8_t*)0x7fff001fef0d = t428;
    *(uint8_t*)0x7fff001fef0c = t429;
    *(uint8_t*)0x7fff001fef0b = t430;
    *(uint8_t*)0x7fff001fef0a = t431;
    *(uint8_t*)0x7fff001fef09 = t432;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t447;
    *(uint8_t*)0x7fff001fef7e = t448;
    *(uint8_t*)0x7fff001fef7d = t449;
    *(uint8_t*)0x7fff001fef7c = t450;
    *(uint8_t*)0x7fff001fef7b = t451;
    *(uint8_t*)0x7fff001fef7a = t452;
    *(uint8_t*)0x7fff001fef79 = t453;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t454;
    *(uint8_t*)0x7fff001fefbe = t455;
    *(uint8_t*)0x7fff001fefbd = t456;
    *(uint8_t*)0x7fff001fefbc = t457;
    *(uint8_t*)0x7fff001fefbb = t458;
    *(uint8_t*)0x7fff001fefba = t459;
    *(uint8_t*)0x7fff001fefb9 = t460;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e349a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181283475: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181283486: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e0d24d: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e0d260: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v2794;

    // 0x180e0d2ae: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x589664f206601b61;

    // 0x180e0d2c5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x589664f206601b62;

    // 0x180e0d2cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x180e0d2df: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x821caae0a2c57b90;

    // 0x180e0d2e6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2917;

    // 0x180e0d2f4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x821caae0a2c57b8f;

    // 0x180e0d32f: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x180e0d33e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3023;

    // 0x180e0d36d: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180e0d389: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x180e0d3b8: mov ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x180e0d3c4: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t471;
    *(uint8_t*)0x7fff001fedf6 = t472;
    *(uint8_t*)0x7fff001fedf5 = t473;
    *(uint8_t*)0x7fff001fedf4 = t474;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v3075;

    // 0x180e0d404: mov ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x180e0d41d: cmp r8, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x180e0d428: and ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x180e0d42a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x180e0d43f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t488;
    *(uint8_t*)0x7fff001fecb6 = t489;
    *(uint8_t*)0x7fff001fecb5 = t490;
    *(uint8_t*)0x7fff001fecb4 = t491;
    *(uint8_t*)0x7fff001fecb3 = t492;
    *(uint8_t*)0x7fff001fecb2 = t493;
    *(uint8_t*)0x7fff001fecb1 = t494;
    *(uint64_t*)0x7fff001fecb0 = v3339;

    // 0x180e0d457: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t495;
    *(uint8_t*)0x7fff001fecc6 = t496;
    *(uint8_t*)0x7fff001fecc5 = t497;
    *(uint8_t*)0x7fff001fecc4 = t498;
    *(uint8_t*)0x7fff001fecc3 = t499;
    *(uint8_t*)0x7fff001fecc2 = t500;
    *(uint8_t*)0x7fff001fecc1 = t501;
    *(uint64_t*)0x7fff001fecc0 = v3360;

    // 0x180e0d46b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t502;
    *(uint8_t*)0x7fff001fecae = t503;
    *(uint8_t*)0x7fff001fecad = t504;
    *(uint8_t*)0x7fff001fecac = t505;
    *(uint8_t*)0x7fff001fecab = t506;
    *(uint8_t*)0x7fff001fecaa = t507;
    *(uint8_t*)0x7fff001feca9 = t508;
    *(uint64_t*)0x7fff001feca8 = v3383;

    // 0x180e0d479: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t509;
    *(uint8_t*)0x7fff001fecbe = t510;
    *(uint8_t*)0x7fff001fecbd = t511;
    *(uint8_t*)0x7fff001fecbc = t512;
    *(uint8_t*)0x7fff001fecbb = t513;
    *(uint8_t*)0x7fff001fecba = t514;
    *(uint8_t*)0x7fff001fecb9 = t515;
    *(uint64_t*)0x7fff001fecb8 = v3404;

    // 0x180e0d498: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe7024a5c06fffba;

    // 0x180e0d49f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3454;

    // 0x180e0d4af: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3478;

    // 0x180e0d4bb: mov esi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180e0d4bd: and esi, edx
    *(bytes<0>*)<sym> = t517;

    // 0x180e0d4c2: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = t518;
    *(uint8_t*)0x7fff001fedca = t519;
    *(uint8_t*)0x7fff001fedc9 = t520;
    *(uint32_t*)0x7fff001fedc8 = v3498;

    // 0x180e0d4c5: lea r12d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t521;

    // 0x180e0d4c9: and r12d, edx
    *(bytes<0>*)<sym> = t522;

    // 0x180e0d4d2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t523;
    *(uint8_t*)0x7fff001fedee = t524;
    *(uint8_t*)0x7fff001feded = t525;
    *(uint8_t*)0x7fff001fedec = t526;
    *(uint8_t*)0x7fff001fedeb = t527;
    *(uint8_t*)0x7fff001fedea = t528;
    *(uint8_t*)0x7fff001fede9 = t529;
    *(uint64_t*)0x7fff001fede8 = v3379;

    // 0x180e0d4da: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t530;
    *(uint8_t*)0x7fff001fedc6 = t531;
    *(uint8_t*)0x7fff001fedc5 = t532;
    *(uint8_t*)0x7fff001fedc4 = t533;
    *(uint8_t*)0x7fff001fedc3 = t534;
    *(uint8_t*)0x7fff001fedc2 = t535;
    *(uint8_t*)0x7fff001fedc1 = t536;
    *(uint64_t*)0x7fff001fedc0 = v3541;

    // 0x180e0d4de: mov ecx, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x180e0d4e1: and ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x180e0d4e5: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t539;
    *(uint8_t*)0x7fff001fedda = t540;
    *(uint8_t*)0x7fff001fedd9 = t541;
    *(uint32_t*)0x7fff001fedd8 = v3562;

    // 0x180e0d4ee: cmp r12d, r9d
    *(bytes<0>*)<sym> = t542;

    // 0x180e0d4f1: mov ecx, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x180e0d4f4: adc ecx, 0
    *(bytes<0>*)<sym> = t543;

    // 0x180e0d500: and edx, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x180e0d50a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t545;
    *(uint8_t*)0x7fff001fedd6 = t546;
    *(uint8_t*)0x7fff001fedd5 = t547;
    *(uint8_t*)0x7fff001fedd4 = t548;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v3627;

    // 0x180e0d50e: cmp edx, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x180e0d514: movzx ecx, cx
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x180e0d535: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3698;

    // 0x180e0d53d: lea r11d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t555;

    // 0x180e0d541: and r11d, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x180e0d54a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t557;
    *(uint8_t*)0x7fff001fed86 = t558;
    *(uint8_t*)0x7fff001fed85 = t559;
    *(uint8_t*)0x7fff001fed84 = t560;
    *(uint8_t*)0x7fff001fed83 = t561;
    *(uint8_t*)0x7fff001fed82 = t562;
    *(uint8_t*)0x7fff001fed81 = t563;
    *(uint64_t*)0x7fff001fed80 = v3713;

    // 0x180e0d557: cmp r11d, 0x10
    *(bytes<0>*)<sym> = t564;

    // 0x180e0d55e: add eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x180e0d573: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t566;

    // 0x180e0d57c: and esi, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x180e0d57e: add esi, edx
    *(bytes<0>*)<sym> = t568;

    // 0x180e0d597: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2963;

    // 0x180e0d5a8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3882;

    // 0x180e0d5ac: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x180e0d5bd: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3908;

    // 0x180e0d5cb: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3927;

    // 0x180e0d6c6: mov dword ptr [rbp - 0xc4], r8d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180e0d6d5: mov dword ptr [rbp - 0xc0], ebx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180e0d715: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9e0c4c14df581c1e;

    // 0x180e0d722: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4307;

    // 0x180e0d72d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t569;
    *(uint8_t*)0x7fff001fedb6 = t570;
    *(uint8_t*)0x7fff001fedb5 = t571;
    *(uint8_t*)0x7fff001fedb4 = t572;
    *(uint8_t*)0x7fff001fedb3 = t573;
    *(uint8_t*)0x7fff001fedb2 = t574;
    *(uint8_t*)0x7fff001fedb1 = t575;
    *(uint64_t*)0x7fff001fedb0 = v4320;

    // 0x180e0d738: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t576;
    *(uint8_t*)0x7fff001fed1e = t577;
    *(uint8_t*)0x7fff001fed1d = t578;
    *(uint8_t*)0x7fff001fed1c = t579;
    *(uint8_t*)0x7fff001fed1b = t580;
    *(uint8_t*)0x7fff001fed1a = t581;
    *(uint8_t*)0x7fff001fed19 = t582;
    *(uint64_t*)0x7fff001fed18 = v4333;

    // 0x180e0d746: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4346;

    // 0x180e0d754: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t583;
    *(uint8_t*)0x7fff001feda6 = t584;
    *(uint8_t*)0x7fff001feda5 = t585;
    *(uint8_t*)0x7fff001feda4 = t586;
    *(uint8_t*)0x7fff001feda3 = t587;
    *(uint8_t*)0x7fff001feda2 = t588;
    *(uint8_t*)0x7fff001feda1 = t589;
    *(uint64_t*)0x7fff001feda0 = v4359;

    // 0x180e0d762: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t590;
    *(uint8_t*)0x7fff001fecfe = t591;
    *(uint8_t*)0x7fff001fecfd = t592;
    *(uint8_t*)0x7fff001fecfc = t593;
    *(uint8_t*)0x7fff001fecfb = t594;
    *(uint8_t*)0x7fff001fecfa = t595;
    *(uint8_t*)0x7fff001fecf9 = t596;
    *(uint64_t*)0x7fff001fecf8 = v4372;

    // 0x180e0d770: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4385;

    // 0x180e0d77e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4398;

    // 0x180e0d79a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t597;
    *(uint8_t*)0x7fff001fed66 = t598;
    *(uint8_t*)0x7fff001fed65 = t599;
    *(uint8_t*)0x7fff001fed64 = t600;
    *(uint8_t*)0x7fff001fed63 = t601;
    *(uint8_t*)0x7fff001fed62 = t602;
    *(uint8_t*)0x7fff001fed61 = t603;
    *(uint64_t*)0x7fff001fed60 = v4415;

    // 0x180e0d7a8: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4428;

    // 0x180e0d7b6: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4441;

    // 0x180e0d7c4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4454;

    // 0x180e0d7dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4471;

    // 0x180e0d7ee: mov dword ptr [rbp - 0xbc], r9d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180e0d812: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4528;

    // 0x180e0d846: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4576;

    // 0x180e0d858: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4599;

    // 0x180e0d8f8: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4757;

    // 0x180e0d907: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4778;

    // 0x180e0d911: movdqu xmmword ptr [rsi + r9], xmm1
    *(uint128_t*)0x10 = 0x0;

    // 0x180e0d933: movdqu xmmword ptr [rdi + rax], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x180e0d943: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x17 = t604;
    *(uint8_t*)0x16 = t605;
    *(uint8_t*)0x15 = t606;
    *(uint8_t*)0x14 = t607;
    *(uint8_t*)0x13 = t608;
    *(uint8_t*)0x12 = t609;
    *(uint8_t*)0x11 = t610;
    *(uint64_t*)0x10 = v4869;

    // 0x180e0d96c: lea eax, [r15 + 0x18]
    *(bytes<0>*)<sym> = t611;

    // 0x180e0d975: and eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x180e0d977: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t613;

    // 0x180e0d97e: adc edx, 0
    *(bytes<0>*)<sym> = t614;

    // 0x180e0d981: and esi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x180e0d98a: cmp esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t616;

    // 0x180e0d9a2: movzx edx, dx
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x180e0d9e7: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x1f = t619;
    *(uint8_t*)0x1e = t620;
    *(uint8_t*)0x1d = t621;
    *(uint8_t*)0x1c = t622;
    *(uint8_t*)0x1b = t623;
    *(uint8_t*)0x1a = t624;
    *(uint8_t*)0x19 = t625;
    *(uint64_t*)0x18 = v5085;

    // 0x180e0da6d: mov ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x180e0dabc: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t627;
    *(uint8_t*)0x7fff001fedae = t628;
    *(uint8_t*)0x7fff001fedad = t629;
    *(uint8_t*)0x7fff001fedac = t630;
    *(uint8_t*)0x7fff001fedab = t631;
    *(uint8_t*)0x7fff001fedaa = t632;
    *(uint8_t*)0x7fff001feda9 = t633;
    *(uint64_t*)0x7fff001feda8 = v5327;

    // 0x180e0db2b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5448;

    // 0x180e0db52: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5506;

    // 0x180e0db74: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5542;

    // 0x180e0dba3: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5422;

    // 0x180e0dbe1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5678;

    // 0x180e0dc1d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5746;

    // 0x180e0dc2b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x16;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0xa;
    *(uint64_t*)0x7fff001fedb8 = v5777;

    // 0x180e0dc78: mov ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x180e0dca7: mov ecx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x180e0dce0: mov ecx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x180e0dd20: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6075;

    // 0x180e0dd55: mov ecx, esi
    *(bytes<0>*)<sym> = t637;

    // 0x180e0dd70: cmp r12, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x180e0dd9d: mov ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x180e0ddac: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t640;
    *(uint8_t*)0x7fff001fedc6 = t641;
    *(uint8_t*)0x7fff001fedc5 = t642;
    *(uint8_t*)0x7fff001fedc4 = t643;
    *(uint8_t*)0x7fff001fedc3 = t644;
    *(uint8_t*)0x7fff001fedc2 = t645;
    *(uint8_t*)0x7fff001fedc1 = t646;
    *(uint64_t*)0x7fff001fedc0 = v6248;

    // 0x180e0ddf8: movzx ecx, r10b
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x180e0ddfc: and r14d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x180e0def9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6633;

    // 0x180e0df3b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6717;

    // 0x180e0df42: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t650;
    *(uint8_t*)0x7fff001fee16 = t651;
    *(uint8_t*)0x7fff001fee15 = t652;
    *(uint8_t*)0x7fff001fee14 = t653;
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint64_t*)0x7fff001fee10 = v6741;

    // 0x180e0df62: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t657;
    *(uint8_t*)0x7fff001fed26 = t658;
    *(uint8_t*)0x7fff001fed25 = t659;
    *(uint8_t*)0x7fff001fed24 = t660;
    *(uint8_t*)0x7fff001fed23 = t661;
    *(uint8_t*)0x7fff001fed22 = t662;
    *(uint8_t*)0x7fff001fed21 = t663;
    *(uint64_t*)0x7fff001fed20 = v6772;

    // 0x180e0df8a: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e0df9d: cmp rdi, rax
    *(bytes<0>*)<sym> = v6804;

    // 0x180e0e059: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6959;

    // 0x180e0e097: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t664;
    *(uint8_t*)0x7fff001feda6 = t665;
    *(uint8_t*)0x7fff001feda5 = t666;
    *(uint8_t*)0x7fff001feda4 = t667;
    *(uint8_t*)0x7fff001feda3 = t668;
    *(uint8_t*)0x7fff001feda2 = t669;
    *(uint8_t*)0x7fff001feda1 = t670;
    *(uint64_t*)0x7fff001feda0 = v7142;

    // 0x180e0e106: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t671;
    *(uint8_t*)0x7fff001fed2e = t672;
    *(uint8_t*)0x7fff001fed2d = t673;
    *(uint8_t*)0x7fff001fed2c = t674;
    *(uint8_t*)0x7fff001fed2b = t675;
    *(uint8_t*)0x7fff001fed2a = t676;
    *(uint8_t*)0x7fff001fed29 = t677;
    *(uint64_t*)0x7fff001fed28 = v6593;

    // 0x180e0e15c: mov r9d, r11d
    *(bytes<0>*)<sym> = t678;

    // 0x180e0e184: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t679;
    *(uint8_t*)0x7fff001fee46 = t680;
    *(uint8_t*)0x7fff001fee45 = t681;
    *(uint8_t*)0x7fff001fee44 = t682;
    *(uint8_t*)0x7fff001fee43 = t683;
    *(uint8_t*)0x7fff001fee42 = t684;
    *(uint8_t*)0x7fff001fee41 = t685;
    *(uint64_t*)0x7fff001fee40 = v7430;

    // 0x180e0e18f: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t686;
    *(uint8_t*)0x7fff001fee4e = t687;
    *(uint8_t*)0x7fff001fee4d = t688;
    *(uint8_t*)0x7fff001fee4c = t689;
    *(uint8_t*)0x7fff001fee4b = t690;
    *(uint8_t*)0x7fff001fee4a = t691;
    *(uint8_t*)0x7fff001fee49 = t692;
    *(uint64_t*)0x7fff001fee48 = v7443;

    // 0x180e0e193: mov qword ptr [r13 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t693;
    *(uint8_t*)0x7fff001fee7e = t694;
    *(uint8_t*)0x7fff001fee7d = t695;
    *(uint8_t*)0x7fff001fee7c = t696;
    *(uint8_t*)0x7fff001fee7b = t697;
    *(uint8_t*)0x7fff001fee7a = t698;
    *(uint8_t*)0x7fff001fee79 = t699;
    *(uint64_t*)0x7fff001fee78 = v7164;

    // 0x180e0e197: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t700;
    *(uint8_t*)0x7fff001feebe = t701;
    *(uint8_t*)0x7fff001feebd = t702;
    *(uint8_t*)0x7fff001feebc = t703;
    *(uint8_t*)0x7fff001feebb = t704;
    *(uint8_t*)0x7fff001feeba = t705;
    *(uint8_t*)0x7fff001feeb9 = t706;
    *(uint64_t*)0x7fff001feeb8 = v7345;

    // 0x180e0e19b: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t707;
    *(uint8_t*)0x7fff001feec6 = t708;
    *(uint8_t*)0x7fff001feec5 = t709;
    *(uint8_t*)0x7fff001feec4 = t710;
    *(uint8_t*)0x7fff001feec3 = t711;
    *(uint8_t*)0x7fff001feec2 = t712;
    *(uint8_t*)0x7fff001feec1 = t713;
    *(uint64_t*)0x7fff001feec0 = v7373;

    // 0x180e0e1eb: mov qword ptr [r13 + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v7532;

    // 0x180e0e236: mov qword ptr [r13 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t714;
    *(uint8_t*)0x7fff001fef0e = t715;
    *(uint8_t*)0x7fff001fef0d = t716;
    *(uint8_t*)0x7fff001fef0c = t717;
    *(uint8_t*)0x7fff001fef0b = t718;
    *(uint8_t*)0x7fff001fef0a = t719;
    *(uint8_t*)0x7fff001fef09 = t720;
    *(uint64_t*)0x7fff001fef08 = v7652;

    // 0x180e0e29f: mov qword ptr [r13 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v7785;

    // 0x180e0e2a6: mov qword ptr [r13 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v7777;

    // 0x180e0e311: cmp r9, r8
    *(bytes<0>*)<sym> = t721;

    // 0x180e0e314: adc r11d, 0
    *(bytes<0>*)<sym> = t722;

    // 0x180e0e318: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7889;

    // 0x180e0e35b: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t723;
    *(uint8_t*)0x7fff001fefbe = t724;
    *(uint8_t*)0x7fff001fefbd = t725;
    *(uint8_t*)0x7fff001fefbc = t726;
    *(uint8_t*)0x7fff001fefbb = t727;
    *(uint8_t*)0x7fff001fefba = t728;
    *(uint8_t*)0x7fff001fefb9 = t729;
    *(uint64_t*)0x7fff001fefb8 = v8038;

    // 0x180e0e397: mov qword ptr [r13 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v8107;

    // 0x180e0e39e: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8099;

    // 0x180e0e3c8: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8153;

    // 0x180e0e449: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v8282;

    // 0x180400952: call 0x1800014b6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x180400957;

    // 0x1800014b6: push rsi
    *(uint8_t*)0x7fff001feff7 = t737;
    *(uint8_t*)0x7fff001feff6 = t738;
    *(uint8_t*)0x7fff001feff5 = t739;
    *(uint8_t*)0x7fff001feff4 = t740;
    *(uint8_t*)0x7fff001feff3 = t741;
    *(uint8_t*)0x7fff001feff2 = t742;
    *(uint8_t*)0x7fff001feff1 = t743;
    *(uint64_t*)0x7fff001feff0 = v8581;

    // 0x1800014b7: push rdi
    *(uint8_t*)0x7fff001fefef = t744;
    *(uint8_t*)0x7fff001fefee = t745;
    *(uint8_t*)0x7fff001fefed = t746;
    *(uint8_t*)0x7fff001fefec = t747;
    *(uint8_t*)0x7fff001fefeb = t748;
    *(uint8_t*)0x7fff001fefea = t749;
    *(uint8_t*)0x7fff001fefe9 = t750;
    *(uint64_t*)0x7fff001fefe8 = v8539;

    // 0x18000150d: cmp rcx, rdi
    *(bytes<0>*)<sym> = t751;

    // 0x1800015c6: mov qword ptr [rsi + 0x10], 0
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = 0x0;

    // 0x1800015ce: mov qword ptr [rsi + 0x18], rdi
    *(uint8_t*)0x1f = t752;
    *(uint8_t*)0x1e = t753;
    *(uint8_t*)0x1d = t754;
    *(uint8_t*)0x1c = t755;
    *(uint8_t*)0x1b = t756;
    *(uint8_t*)0x1a = t757;
    *(uint8_t*)0x19 = t758;
    *(uint64_t*)0x18 = v8714;

    // 0x18040095f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x180400964;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t759;
    *(uint8_t*)0x7fff001fee4e = t760;
    *(uint8_t*)0x7fff001fee4d = t761;
    *(uint8_t*)0x7fff001fee4c = t762;
    *(uint8_t*)0x7fff001fee4b = t763;
    *(uint8_t*)0x7fff001fee4a = t764;
    *(uint8_t*)0x7fff001fee49 = t765;
    *(uint64_t*)0x7fff001fee48 = v8764;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t766;
    *(uint8_t*)0x7fff001fee36 = t767;
    *(uint8_t*)0x7fff001fee35 = t768;
    *(uint8_t*)0x7fff001fee34 = t769;
    *(uint8_t*)0x7fff001fee33 = t770;
    *(uint8_t*)0x7fff001fee32 = t771;
    *(uint8_t*)0x7fff001fee31 = t772;
    *(uint64_t*)0x7fff001fee30 = v8651;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8821;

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
    *(uint8_t*)0x7fff001fee7f = t773;
    *(uint8_t*)0x7fff001fee7e = t774;
    *(uint8_t*)0x7fff001fee7d = t775;
    *(uint8_t*)0x7fff001fee7c = t776;
    *(uint8_t*)0x7fff001fee7b = t777;
    *(uint8_t*)0x7fff001fee7a = t778;
    *(uint8_t*)0x7fff001fee79 = t779;
    *(uint64_t*)0x7fff001fee78 = v8657;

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
    *(uint8_t*)0x7fff001fee2f = t780;
    *(uint8_t*)0x7fff001fee2e = t781;
    *(uint8_t*)0x7fff001fee2d = t782;
    *(uint8_t*)0x7fff001fee2c = t783;
    *(uint8_t*)0x7fff001fee2b = t784;
    *(uint8_t*)0x7fff001fee2a = t785;
    *(uint8_t*)0x7fff001fee29 = t786;
    *(uint64_t*)0x7fff001fee28 = v8835;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t787;
    *(uint8_t*)0x7fff001fee26 = t788;
    *(uint8_t*)0x7fff001fee25 = t789;
    *(uint8_t*)0x7fff001fee24 = t790;
    *(uint8_t*)0x7fff001fee23 = t791;
    *(uint8_t*)0x7fff001fee22 = t792;
    *(uint8_t*)0x7fff001fee21 = t793;
    *(uint64_t*)0x7fff001fee20 = v8573;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8946;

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
    *(uint8_t*)0x7fff001feebf = t794;
    *(uint8_t*)0x7fff001feebe = t795;
    *(uint8_t*)0x7fff001feebd = t796;
    *(uint8_t*)0x7fff001feebc = t797;
    *(uint8_t*)0x7fff001feebb = t798;
    *(uint8_t*)0x7fff001feeba = t799;
    *(uint8_t*)0x7fff001feeb9 = t800;
    *(uint64_t*)0x7fff001feeb8 = v8704;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t801;
    *(uint8_t*)0x7fff001feec6 = t802;
    *(uint8_t*)0x7fff001feec5 = t803;
    *(uint8_t*)0x7fff001feec4 = t804;
    *(uint8_t*)0x7fff001feec3 = t805;
    *(uint8_t*)0x7fff001feec2 = t806;
    *(uint8_t*)0x7fff001feec1 = t807;
    *(uint64_t*)0x7fff001feec0 = v8708;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8557;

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
    *(uint8_t*)0x7fff001feee7 = t808;
    *(uint8_t*)0x7fff001feee6 = t809;
    *(uint8_t*)0x7fff001feee5 = t810;
    *(uint8_t*)0x7fff001feee4 = t811;
    *(uint8_t*)0x7fff001feee3 = t812;
    *(uint8_t*)0x7fff001feee2 = t813;
    *(uint8_t*)0x7fff001feee1 = t814;
    *(uint64_t*)0x7fff001feee0 = v8561;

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
    *(uint8_t*)0x7fff001feeff = t815;
    *(uint8_t*)0x7fff001feefe = t816;
    *(uint8_t*)0x7fff001feefd = t817;
    *(uint8_t*)0x7fff001feefc = t818;
    *(uint8_t*)0x7fff001feefb = t819;
    *(uint8_t*)0x7fff001feefa = t820;
    *(uint8_t*)0x7fff001feef9 = t821;
    *(uint64_t*)0x7fff001feef8 = v8565;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t822;
    *(uint8_t*)0x7fff001fee36 = t823;
    *(uint8_t*)0x7fff001fee35 = t824;
    *(uint8_t*)0x7fff001fee34 = t825;
    *(uint8_t*)0x7fff001fee33 = t826;
    *(uint8_t*)0x7fff001fee32 = t827;
    *(uint8_t*)0x7fff001fee31 = t828;
    *(uint64_t*)0x7fff001fee30 = v8962;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9110;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t829;
    *(uint8_t*)0x7fff001fef0e = t830;
    *(uint8_t*)0x7fff001fef0d = t831;
    *(uint8_t*)0x7fff001fef0c = t832;
    *(uint8_t*)0x7fff001fef0b = t833;
    *(uint8_t*)0x7fff001fef0a = t834;
    *(uint8_t*)0x7fff001fef09 = t835;
    *(uint64_t*)0x7fff001fef08 = v8567;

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
    *(uint8_t*)0x7fff001fef37 = t836;
    *(uint8_t*)0x7fff001fef36 = t837;
    *(uint8_t*)0x7fff001fef35 = t838;
    *(uint8_t*)0x7fff001fef34 = t839;
    *(uint8_t*)0x7fff001fef33 = t840;
    *(uint8_t*)0x7fff001fef32 = t841;
    *(uint8_t*)0x7fff001fef31 = t842;
    *(uint64_t*)0x7fff001fef30 = v8959;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8575;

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
    *(uint8_t*)0x7fff001fef67 = t843;
    *(uint8_t*)0x7fff001fef66 = t844;
    *(uint8_t*)0x7fff001fef65 = t845;
    *(uint8_t*)0x7fff001fef64 = t846;
    *(uint8_t*)0x7fff001fef63 = t847;
    *(uint8_t*)0x7fff001fef62 = t848;
    *(uint8_t*)0x7fff001fef61 = t849;
    *(uint64_t*)0x7fff001fef60 = v8767;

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
    *(uint8_t*)0x7fff001fef7f = t850;
    *(uint8_t*)0x7fff001fef7e = t851;
    *(uint8_t*)0x7fff001fef7d = t852;
    *(uint8_t*)0x7fff001fef7c = t853;
    *(uint8_t*)0x7fff001fef7b = t854;
    *(uint8_t*)0x7fff001fef7a = t855;
    *(uint8_t*)0x7fff001fef79 = t856;
    *(uint64_t*)0x7fff001fef78 = v8585;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = t857;
    *(uint8_t*)0x7fff001fefb6 = t858;
    *(uint8_t*)0x7fff001fefb5 = t859;
    *(uint8_t*)0x7fff001fefb4 = t860;
    *(uint8_t*)0x7fff001fefb3 = t861;
    *(uint8_t*)0x7fff001fefb2 = t862;
    *(uint8_t*)0x7fff001fefb1 = t863;
    *(uint64_t*)0x7fff001fefb0 = v9123;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t864;
    *(uint8_t*)0x7fff001fefbe = t865;
    *(uint8_t*)0x7fff001fefbd = t866;
    *(uint8_t*)0x7fff001fefbc = t867;
    *(uint8_t*)0x7fff001fefbb = t868;
    *(uint8_t*)0x7fff001fefba = t869;
    *(uint8_t*)0x7fff001fefb9 = t870;
    *(uint64_t*)0x7fff001fefb8 = v8595;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t871;
    *(uint8_t*)0x7fff001fefd6 = t872;
    *(uint8_t*)0x7fff001fefd5 = t873;
    *(uint8_t*)0x7fff001fefd4 = t874;
    *(uint8_t*)0x7fff001fefd3 = t875;
    *(uint8_t*)0x7fff001fefd2 = t876;
    *(uint8_t*)0x7fff001fefd1 = t877;
    *(uint64_t*)0x7fff001fefd0 = v8697;

    // 0x18040096e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9389;

    // 0x18156b000: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9c;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x60;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x6;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v9422;

    // 0x18156b011: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x46;
    *(uint8_t*)0x7fff001fefde = 0x77;
    *(uint8_t*)0x7fff001fefdd = 0x6f;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0x24;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v9443;

    // 0x1815bb0ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t864;
    *(uint8_t*)0x7fff001fee36 = t865;
    *(uint8_t*)0x7fff001fee35 = t866;
    *(uint8_t*)0x7fff001fee34 = t867;
    *(uint8_t*)0x7fff001fee33 = t868;
    *(uint8_t*)0x7fff001fee32 = t869;
    *(uint8_t*)0x7fff001fee31 = t870;
    *(uint64_t*)0x7fff001fee30 = v8595;

    // 0x1815bb12a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe74e92dd08fa37bf;

    // 0x1815bb131: mov qword ptr [rbp - 0x538], rsi
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v9536;

    // 0x1815bb145: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe74e92dd08fa37c0;

    // 0x1815bb19c: mov ecx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x1815bb1a7: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = t879;
    *(uint8_t*)0x7fff001fec7e = t880;
    *(uint8_t*)0x7fff001fec7d = t881;
    *(uint8_t*)0x7fff001fec7c = t882;
    *(uint8_t*)0x7fff001fec7b = t883;
    *(uint8_t*)0x7fff001fec7a = t884;
    *(uint8_t*)0x7fff001fec79 = t885;
    *(uint64_t*)0x7fff001fec78 = v9672;

    // 0x1815bb1df: mov ecx, eax
    *(bytes<0>*)<sym> = t886;

    // 0x1815bb20b: mov byte ptr [rbp - 0x4e8], r13b
    *(uint8_t*)0x7fff001fe948 = 0x3c;

    // 0x1815bb229: mov ecx, eax
    *(bytes<0>*)<sym> = t887;

    // 0x1815bb238: mov qword ptr [rbp - 0x500], r11
    *(uint8_t*)0x7fff001fe937 = t888;
    *(uint8_t*)0x7fff001fe936 = t889;
    *(uint8_t*)0x7fff001fe935 = t890;
    *(uint8_t*)0x7fff001fe934 = t891;
    *(uint8_t*)0x7fff001fe933 = t892;
    *(uint8_t*)0x7fff001fe932 = t893;
    *(uint8_t*)0x7fff001fe931 = t894;
    *(uint64_t*)0x7fff001fe930 = v9769;

    // 0x1815bb279: mov ecx, eax
    *(bytes<0>*)<sym> = t895;

    // 0x1815bb292: cmp r10, rax
    *(bytes<0>*)<sym> = t896;

    // 0x1815bb29d: and eax, edi
    *(bytes<0>*)<sym> = t897;

    // 0x1815bb2a2: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe857 = t898;
    *(uint8_t*)0x7fff001fe856 = t899;
    *(uint8_t*)0x7fff001fe855 = t900;
    *(uint8_t*)0x7fff001fe854 = t901;
    *(uint8_t*)0x7fff001fe853 = t902;
    *(uint8_t*)0x7fff001fe852 = t903;
    *(uint8_t*)0x7fff001fe851 = t904;
    *(uint64_t*)0x7fff001fe850 = v9961;

    // 0x1815bb2e0: add eax, edi
    *(bytes<0>*)<sym> = t905;

    // 0x1815bb2f5: mov qword ptr [rbp - 0x708], rdi
    *(uint8_t*)0x7fff001fe72f = t906;
    *(uint8_t*)0x7fff001fe72e = t907;
    *(uint8_t*)0x7fff001fe72d = t908;
    *(uint8_t*)0x7fff001fe72c = t909;
    *(uint8_t*)0x7fff001fe72b = t910;
    *(uint8_t*)0x7fff001fe72a = t911;
    *(uint8_t*)0x7fff001fe729 = t912;
    *(uint64_t*)0x7fff001fe728 = v10039;

    // 0x1815bb319: cmp r8, r9
    *(bytes<0>*)<sym> = t913;

    // 0x1815bb323: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = t914;

    // 0x1815bb327: adc r10d, eax
    *(bytes<0>*)<sym> = t915;

    // 0x1815bb35e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x711af00a17164ad4;

    // 0x1815bb36c: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10187;

    // 0x1815bb389: mov qword ptr [rbp - 0x4d8], r8
    *(uint8_t*)0x7fff001fe95f = t916;
    *(uint8_t*)0x7fff001fe95e = t917;
    *(uint8_t*)0x7fff001fe95d = t918;
    *(uint8_t*)0x7fff001fe95c = t919;
    *(uint8_t*)0x7fff001fe95b = t920;
    *(uint8_t*)0x7fff001fe95a = t921;
    *(uint8_t*)0x7fff001fe959 = t922;
    *(uint64_t*)0x7fff001fe958 = v10208;

    // 0x1815bb3c3: mov qword ptr [rbp - 0x4c8], r8
    *(uint8_t*)0x7fff001fe96f = t923;
    *(uint8_t*)0x7fff001fe96e = t924;
    *(uint8_t*)0x7fff001fe96d = t925;
    *(uint8_t*)0x7fff001fe96c = t926;
    *(uint8_t*)0x7fff001fe96b = t927;
    *(uint8_t*)0x7fff001fe96a = t928;
    *(uint8_t*)0x7fff001fe969 = t929;
    *(uint64_t*)0x7fff001fe968 = v10274;

    // 0x1815bb3ca: mov qword ptr [rbp - 0x700], r12
    *(uint8_t*)0x7fff001fe737 = 0x0;
    *(uint8_t*)0x7fff001fe736 = 0x0;
    *(uint8_t*)0x7fff001fe735 = 0x7f;
    *(uint8_t*)0x7fff001fe734 = 0xff;
    *(uint8_t*)0x7fff001fe733 = 0x0;
    *(uint8_t*)0x7fff001fe732 = 0x1f;
    *(uint8_t*)0x7fff001fe731 = 0xee;
    *(uint64_t*)0x7fff001fe730 = v9385;

    // 0x1815bb3d5: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe85f = 0x9c;
    *(uint8_t*)0x7fff001fe85e = 0x80;
    *(uint8_t*)0x7fff001fe85d = 0x54;
    *(uint8_t*)0x7fff001fe85c = 0x60;
    *(uint8_t*)0x7fff001fe85b = 0x95;
    *(uint8_t*)0x7fff001fe85a = 0x6;
    *(uint8_t*)0x7fff001fe859 = 0x78;
    *(uint64_t*)0x7fff001fe858 = v10304;

    // 0x1815bb3e1: mov qword ptr [rbp - 0x508], rcx
    *(uint8_t*)0x7fff001fe92f = t930;
    *(uint8_t*)0x7fff001fe92e = t931;
    *(uint8_t*)0x7fff001fe92d = t932;
    *(uint8_t*)0x7fff001fe92c = t933;
    *(uint8_t*)0x7fff001fe92b = t934;
    *(uint8_t*)0x7fff001fe92a = t935;
    *(uint8_t*)0x7fff001fe929 = t936;
    *(uint64_t*)0x7fff001fe928 = v10317;

    // 0x1815bb3ed: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v10330;

    // 0x1815bb3f9: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10343;

    // 0x1815bb405: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10356;

    // 0x1815bb413: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = t937;
    *(uint8_t*)0x7fff001fea86 = t938;
    *(uint8_t*)0x7fff001fea85 = t939;
    *(uint8_t*)0x7fff001fea84 = t940;
    *(uint8_t*)0x7fff001fea83 = t941;
    *(uint8_t*)0x7fff001fea82 = t942;
    *(uint8_t*)0x7fff001fea81 = t943;
    *(uint64_t*)0x7fff001fea80 = v10371;

    // 0x1815bb422: mov qword ptr [rbp - 0x510], rcx
    *(uint8_t*)0x7fff001fe927 = t944;
    *(uint8_t*)0x7fff001fe926 = t945;
    *(uint8_t*)0x7fff001fe925 = t946;
    *(uint8_t*)0x7fff001fe924 = t947;
    *(uint8_t*)0x7fff001fe923 = t948;
    *(uint8_t*)0x7fff001fe922 = t949;
    *(uint8_t*)0x7fff001fe921 = t950;
    *(uint64_t*)0x7fff001fe920 = v10384;

    // 0x1815bb439: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v10399;

    // 0x1815bb448: mov qword ptr [rbp - 0x520], rcx
    *(uint8_t*)0x7fff001fe917 = t951;
    *(uint8_t*)0x7fff001fe916 = t952;
    *(uint8_t*)0x7fff001fe915 = t953;
    *(uint8_t*)0x7fff001fe914 = t954;
    *(uint8_t*)0x7fff001fe913 = t955;
    *(uint8_t*)0x7fff001fe912 = t956;
    *(uint8_t*)0x7fff001fe911 = t957;
    *(uint64_t*)0x7fff001fe910 = v10412;

    // 0x1815bb457: mov qword ptr [rbp - 0x4d0], rcx
    *(uint8_t*)0x7fff001fe967 = t958;
    *(uint8_t*)0x7fff001fe966 = t959;
    *(uint8_t*)0x7fff001fe965 = t960;
    *(uint8_t*)0x7fff001fe964 = t961;
    *(uint8_t*)0x7fff001fe963 = t962;
    *(uint8_t*)0x7fff001fe962 = t963;
    *(uint8_t*)0x7fff001fe961 = t964;
    *(uint64_t*)0x7fff001fe960 = v10425;

    // 0x1815bb466: mov qword ptr [rbp - 0x518], rcx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x60;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x4;
    *(uint64_t*)0x7fff001fe918 = v10438;

    // 0x1815bb475: mov qword ptr [rbp - 0x6f8], rcx
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x0;
    *(uint8_t*)0x7fff001fe73b = 0x0;
    *(uint8_t*)0x7fff001fe73a = 0x0;
    *(uint8_t*)0x7fff001fe739 = 0x0;
    *(uint64_t*)0x7fff001fe738 = v10451;

    // 0x1815bb484: mov qword ptr [rbp - 0x6f0], rcx
    *(uint8_t*)0x7fff001fe747 = 0x0;
    *(uint8_t*)0x7fff001fe746 = 0x0;
    *(uint8_t*)0x7fff001fe745 = 0x0;
    *(uint8_t*)0x7fff001fe744 = 0x0;
    *(uint8_t*)0x7fff001fe743 = 0x0;
    *(uint8_t*)0x7fff001fe742 = 0x0;
    *(uint8_t*)0x7fff001fe741 = 0x0;
    *(uint64_t*)0x7fff001fe740 = v10464;

    // 0x1815bb4c4: mov qword ptr [rbp - 0x6e0], r10
    *(uint8_t*)0x7fff001fe757 = t965;
    *(uint8_t*)0x7fff001fe756 = t966;
    *(uint8_t*)0x7fff001fe755 = t967;
    *(uint8_t*)0x7fff001fe754 = t968;
    *(uint8_t*)0x7fff001fe753 = t969;
    *(uint8_t*)0x7fff001fe752 = t970;
    *(uint8_t*)0x7fff001fe751 = t971;
    *(uint64_t*)0x7fff001fe750 = v10397;

    // 0x1815bb4d5: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v10531;

    // 0x1815bb4f6: mov qword ptr [rbp - 0x6d8], rdi
    *(uint8_t*)0x7fff001fe75f = t972;
    *(uint8_t*)0x7fff001fe75e = t973;
    *(uint8_t*)0x7fff001fe75d = t974;
    *(uint8_t*)0x7fff001fe75c = t975;
    *(uint8_t*)0x7fff001fe75b = t976;
    *(uint8_t*)0x7fff001fe75a = t977;
    *(uint8_t*)0x7fff001fe759 = t978;
    *(uint64_t*)0x7fff001fe758 = v10576;

    // 0x1815bb524: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9566;

    // 0x1815bb52e: mov qword ptr [rbp - 0x6d0], rcx
    *(uint8_t*)0x7fff001fe767 = t979;
    *(uint8_t*)0x7fff001fe766 = t980;
    *(uint8_t*)0x7fff001fe765 = t981;
    *(uint8_t*)0x7fff001fe764 = t982;
    *(uint8_t*)0x7fff001fe763 = t983;
    *(uint8_t*)0x7fff001fe762 = t984;
    *(uint8_t*)0x7fff001fe761 = t985;
    *(uint64_t*)0x7fff001fe760 = v10653;

    // 0x1815bb54c: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1815bb555: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v10698;

    // 0x1815bb565: mov qword ptr [rbp - 0x6c8], r11
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint64_t*)0x7fff001fe768 = v10719;

    // 0x1815bb579: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t986;
    *(uint8_t*)0x7fff001fecae = t987;
    *(uint8_t*)0x7fff001fecad = t988;
    *(uint8_t*)0x7fff001fecac = t989;
    *(uint8_t*)0x7fff001fecab = t990;
    *(uint8_t*)0x7fff001fecaa = t991;
    *(uint8_t*)0x7fff001feca9 = t992;
    *(uint64_t*)0x7fff001feca8 = v9506;

    // 0x1815bb584: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t993;
    *(uint8_t*)0x7fff001fed9e = t994;
    *(uint8_t*)0x7fff001fed9d = t995;
    *(uint8_t*)0x7fff001fed9c = t996;
    *(uint8_t*)0x7fff001fed9b = t997;
    *(uint8_t*)0x7fff001fed9a = t998;
    *(uint8_t*)0x7fff001fed99 = t999;
    *(uint64_t*)0x7fff001fed98 = v10754;

    // 0x1815bb598: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x46;
    *(uint8_t*)0x7fff001fedd6 = 0x77;
    *(uint8_t*)0x7fff001fedd5 = 0x6f;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v10175;

    // 0x1815bb59f: mov qword ptr [rbp - 0x698], rdx
    *(uint8_t*)0x7fff001fe79f = 0x3;
    *(uint8_t*)0x7fff001fe79e = 0x3b;
    *(uint8_t*)0x7fff001fe79d = 0x52;
    *(uint8_t*)0x7fff001fe79c = 0xfd;
    *(uint8_t*)0x7fff001fe79b = 0x48;
    *(uint8_t*)0x7fff001fe79a = 0x5e;
    *(uint8_t*)0x7fff001fe799 = 0xdc;
    *(uint64_t*)0x7fff001fe798 = v10784;

    // 0x1815bb5ba: mov qword ptr [rbp - 0x4b0], rcx
    *(uint8_t*)0x7fff001fe987 = 0x77;
    *(uint8_t*)0x7fff001fe986 = 0xbe;
    *(uint8_t*)0x7fff001fe985 = 0xd6;
    *(uint8_t*)0x7fff001fe984 = 0xcc;
    *(uint8_t*)0x7fff001fe983 = 0x7f;
    *(uint8_t*)0x7fff001fe982 = 0x70;
    *(uint8_t*)0x7fff001fe981 = 0x53;
    *(uint64_t*)0x7fff001fe980 = v10806;

    // 0x1815bb5df: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = t1000;
    *(uint8_t*)0x7fff001fe906 = t1001;
    *(uint8_t*)0x7fff001fe905 = t1002;
    *(uint8_t*)0x7fff001fe904 = t1003;
    *(uint8_t*)0x7fff001fe903 = t1004;
    *(uint8_t*)0x7fff001fe902 = t1005;
    *(uint8_t*)0x7fff001fe901 = t1006;
    *(uint64_t*)0x7fff001fe900 = v10862;

    // 0x1815bb5f3: mov qword ptr [rbp - 0x4b8], rsi
    *(uint8_t*)0x7fff001fe97f = 0x84;
    *(uint8_t*)0x7fff001fe97e = 0x89;
    *(uint8_t*)0x7fff001fe97d = 0x7f;
    *(uint8_t*)0x7fff001fe97c = 0x6a;
    *(uint8_t*)0x7fff001fe97b = 0xeb;
    *(uint8_t*)0x7fff001fe97a = 0xaa;
    *(uint8_t*)0x7fff001fe979 = 0x7b;
    *(uint64_t*)0x7fff001fe978 = v10879;

    // 0x1815bb60c: mov qword ptr [rbp - 0x6b0], rcx
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x7f;
    *(uint8_t*)0x7fff001fe784 = 0xff;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x1f;
    *(uint8_t*)0x7fff001fe781 = 0xe8;
    *(uint64_t*)0x7fff001fe780 = v10931;

    // 0x1815bb628: mov qword ptr [rbp - 0x6a8], rdx
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint64_t*)0x7fff001fe788 = v10960;

    // 0x1815bb63d: mov dword ptr [rbp - 0x32c], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x1815bb64b: mov byte ptr [rbp - 0x330], al
    *(uint8_t*)0x7fff001feb00 = 0x0;

    // 0x1815bb667: mov byte ptr [rbp - 0x6b], dl
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x1815bb671: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11048;

    // 0x1815bb678: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11063;

    // 0x1815bb682: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10685;

    // 0x1815bb689: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v11094;

    // 0x1815bb6a2: mov qword ptr [rbp - 0x490], r14
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v11130;

    // 0x1815bb6ac: mov byte ptr [rbp - 0x1ec], bl
    *(uint8_t*)0x7fff001fec44 = 0x0;

    // 0x1815bb6b2: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb6be: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb6c1: mov byte ptr [rbp - 0x390], r12b
    *(uint8_t*)0x7fff001feaa0 = 0x0;

    // 0x1815bb6ce: mov qword ptr [rbp - 0x400], r8
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v11190;

    // 0x1815bb6ee: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11234;

    // 0x1815bb6fc: mov qword ptr [rbp - 0x4a8], r9
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v11254;

    // 0x1815bb70a: mov qword ptr [rbp - 0x4a0], r10
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v11274;

    // 0x1815bb717: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v11294;

    // 0x1815bb721: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11312;

    // 0x1815bb72b: mov byte ptr [rbp - 0x4b], r9b
    *(uint8_t*)0x7fff001fede5 = 0x0;

    // 0x1815bb737: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb740: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb751: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb75b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb763: mov byte ptr [rbp - 0x488], cl
    *(uint8_t*)0x7fff001fe9a8 = 0x0;

    // 0x1815bb76e: mov qword ptr [rbp - 0x208], rsi
    *(uint64_t*)0x7fff001fec28 = v11456;

    // 0x1815bb781: mov dword ptr [rbp - 0x284], r8d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1815bb790: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v11514;

    // 0x1815bb7b3: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1815bb7ed: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11656;

    // 0x1815bb802: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10993;

    // 0x1815bb812: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v11714;

    // 0x1815bb83f: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb854: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb86a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x46;
    *(uint8_t*)0x7fff001fedb6 = 0x77;
    *(uint8_t*)0x7fff001fedb5 = 0x6f;
    *(uint8_t*)0x7fff001fedb4 = 0xe8;
    *(uint8_t*)0x7fff001fedb3 = 0x88;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0x64;
    *(uint64_t*)0x7fff001fedb0 = v11818;

    // 0x1815bb874: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb88e: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb8a2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb8c6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb8ca: mov byte ptr [rbp - 0x2f8], dl
    *(uint8_t*)0x7fff001feb38 = 0x0;

    // 0x1815bb8df: mov byte ptr [rbp - 0x1c], dl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x1815bb8e7: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bb8ef: cmp dl, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bb8fa: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb90b: cmp r14b, 3
    *(bytes<0>*)<sym> = 0x14;

    // 0x1815bb922: mov byte ptr [rbp - 0x2f0], bl
    *(uint8_t*)0x7fff001feb40 = 0x0;

    // 0x1815bb931: cmp bl, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bb93a: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bb94c: cmp dl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bb96f: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1815bb979: mov qword ptr [rbp - 0x528], rsi
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v12312;

    // 0x1815bb98c: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1815bb9a4: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1815bbb09: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1815bbb21: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1815bbb2b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x77;
    *(uint8_t*)0x7fff001fedcd = 0x6f;
    *(uint8_t*)0x7fff001fedcc = 0xe8;
    *(uint8_t*)0x7fff001fedcb = 0x88;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0x64;
    *(uint64_t*)0x7fff001fedc8 = v12857;

    // 0x1815bbb5b: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12924;

    // 0x1815bbb66: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1815bbb91: mov dword ptr [rbp - 0x1e8], ecx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1815bbba7: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v13029;

    // 0x1815bbbc8: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13078;

    // 0x1815bbbe0: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbbed: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc0c: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v13183;

    // 0x1815bbc1d: mov byte ptr [rbp - 0x6a], r8b
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x1815bbc2f: mov qword ptr [rbp - 0x5d0], r8
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v13219;

    // 0x1815bbc44: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13250;

    // 0x1815bbc55: mov qword ptr [rbp - 0x480], r15
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v13270;

    // 0x1815bbc5f: mov qword ptr [rbp - 0x470], r10
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v13241;

    // 0x1815bbc66: mov byte ptr [rbp - 0x19], r8b
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x1815bbc6a: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc73: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc81: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc8b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbc9b: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v13412;

    // 0x1815bbca8: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13433;

    // 0x1815bbcbc: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v13470;

    // 0x1815bbcdc: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v13517;

    // 0x1815bbcea: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13537;

    // 0x1815bbcf8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13557;

    // 0x1815bbd23: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v13619;

    // 0x1815bbd50: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13684;

    // 0x1815bbd73: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbd86: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbd96: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13766;

    // 0x1815bbda1: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbdb8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbdc3: mov qword ptr [rbp - 0x320], rax
    *(uint64_t*)0x7fff001feb10 = v13847;

    // 0x1815bbdd2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe06: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe16: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe2e: cmp dil, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe44: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe4e: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v14080;

    // 0x1815bbe5f: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbe71: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bbe85: cmp dil, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbe97: mov qword ptr [rbp - 0x4f0], r14
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v14194;

    // 0x1815bbea5: cmp bl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbebc: mov qword ptr [rbp - 0x4f8], r13
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v14254;

    // 0x1815bbeca: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bbed7: test r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bbef2: mov dword ptr [rbp - 0x334], esi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x1815bbefc: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1815bbf10: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x1815bc073: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14620;

    // 0x1815bc093: mov byte ptr [rbp - 0x4a], al
    *(uint8_t*)0x7fff001fede6 = 0x0;

    // 0x1815bc09d: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x88;
    *(uint8_t*)0x7fff001fed7a = 0x24;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint32_t*)0x7fff001fed78 = 0x8824644c;

    // 0x1815bc0c5: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1815bc234: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v15338;

    // 0x1815bc2af: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x88;
    *(uint8_t*)0x7fff001febba = 0x24;
    *(uint8_t*)0x7fff001febb9 = 0x64;
    *(uint8_t*)0x7fff001febb8 = 0x34;
    *(uint32_t*)0x7fff001febb8 = 0x88246434;

    // 0x1815bc2d3: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bc2db: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bc305: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v15664;

    // 0x1815bc32f: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bc34a: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1815bc366: mov byte ptr [rbp - 0x328], bl
    *(uint8_t*)0x7fff001feb08 = 0xe;

    // 0x1815bc3d2: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v16021;

    // 0x1815bc3e3: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v16043;

    // 0x1815bc3ee: mov dword ptr [rbp - 0x348], edx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x1815bc3fc: mov qword ptr [rbp - 0x540], rax
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v16079;

    // 0x1815bc40c: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v16099;

    // 0x1815bc41d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16124;

    // 0x1815bc442: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc44d: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc468: mov qword ptr [rbp - 0x308], r11
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v16249;

    // 0x1815bc47c: mov qword ptr [rbp - 0x450], r15
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v16269;

    // 0x1815bc489: mov qword ptr [rbp - 0x460], r14
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v16242;

    // 0x1815bc493: mov qword ptr [rbp - 0x3f0], r11
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v16291;

    // 0x1815bc49a: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4a4: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4b8: mov byte ptr [rbp - 0xa9], sil
    *(uint8_t*)0x7fff001fed87 = 0x0;

    // 0x1815bc4bf: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4ca: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc4d4: mov qword ptr [rbp - 0x498], rax
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v16420;

    // 0x1815bc4e0: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v16445;

    // 0x1815bc4eb: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v16463;

    // 0x1815bc4f5: mov byte ptr [rbp - 0x1a], r11b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x1815bc501: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v16498;

    // 0x1815bc514: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16535;

    // 0x1815bc531: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v16571;

    // 0x1815bc53f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16591;

    // 0x1815bc581: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16682;

    // 0x1815bc59f: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v16727;

    // 0x1815bc5be: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc5c5: mov qword ptr [rbp - 0x2b0], rcx
    *(uint64_t*)0x7fff001feb80 = v16780;

    // 0x1815bc5d7: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc5e5: mov qword ptr [rbp - 0x4e0], rdx
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v16818;

    // 0x1815bc5f4: cmp r8b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc60d: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc619: mov qword ptr [rbp - 0x3a8], r11
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v16893;

    // 0x1815bc627: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc644: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v16974;

    // 0x1815bc658: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v17003;

    // 0x1815bc66f: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc676: mov byte ptr [rbp - 0x161], sil
    *(uint8_t*)0x7fff001feccf = 0x0;

    // 0x1815bc680: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v17055;

    // 0x1815bc68b: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc6a2: cmp r14b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc6b2: mov byte ptr [rbp - 0x1b], bl
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x1815bc6bc: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc6ca: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bc6e8: cmp al, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bc6f5: cmp r12b, al
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bc704: cmp r13b, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bc726: mov dword ptr [rbp - 0x5a4], eax
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint32_t*)0x7fff001fe88c = 0x0;

    // 0x1815bc72f: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v17348;

    // 0x1815bc742: mov dword ptr [rbp - 0x5a0], eax
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint8_t*)0x7fff001fe890 = 0x0;
    *(uint32_t*)0x7fff001fe890 = 0x0;

    // 0x1815bc758: mov dword ptr [rbp - 0x59c], eax
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint32_t*)0x7fff001fe894 = 0x0;

    // 0x1815bc89e: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1815bc8c7: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v17842;

    // 0x1815bc8d2: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1815bc8dd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17884;

    // 0x1815bc8f8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815bc921: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1815bc93a: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v18024;

    // 0x1815bc946: mov byte ptr [rbp - 0x156], al
    *(uint8_t*)0x7fff001fecda = 0x0;

    // 0x1815bc958: mov byte ptr [rbp - 0x154], al
    *(uint8_t*)0x7fff001fecdc = 0x0;

    // 0x1815bc96a: mov qword ptr [rbp - 0x658], rax
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v18081;

    // 0x1815bc97b: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v18112;

    // 0x1815bc98d: mov byte ptr [rbp - 0x155], al
    *(uint8_t*)0x7fff001fecdb = 0x0;

    // 0x1815bc99f: mov qword ptr [rbp - 0x650], r15
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v18161;

    // 0x1815bc9a9: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc9b6: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bc9bc: mov byte ptr [rbp - 0x298], bl
    *(uint8_t*)0x7fff001feb98 = 0x0;

    // 0x1815bc9c8: mov qword ptr [rbp - 0x3f8], r9
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v18219;

    // 0x1815bc9d2: mov qword ptr [rbp - 0x210], r9
    *(uint64_t*)0x7fff001fec20 = v18238;

    // 0x1815bc9f2: mov qword ptr [rbp - 0x660], r9
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v18277;

    // 0x1815bca04: mov qword ptr [rbp - 0x3c0], r8
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v18299;

    // 0x1815bca12: mov qword ptr [rbp - 0x430], r10
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v18319;

    // 0x1815bca1f: mov byte ptr [rbp - 0x440], r8b
    *(uint8_t*)0x7fff001fe9f0 = 0x0;

    // 0x1815bca29: mov qword ptr [rbp - 0x668], r10
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v18350;

    // 0x1815bca36: mov byte ptr [rbp - 0x153], r9b
    *(uint8_t*)0x7fff001fecdd = 0x0;

    // 0x1815bca45: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca4e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca5c: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca66: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bca6d: mov byte ptr [rbp - 0x152], al
    *(uint8_t*)0x7fff001fecde = 0x0;

    // 0x1815bca8b: mov qword ptr [rbp - 0x2e0], r11
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v18524;

    // 0x1815bcae0: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v18634;

    // 0x1815bcaf2: mov qword ptr [rbp - 0x2d8], r10
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v18611;

    // 0x1815bcb17: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18712;

    // 0x1815bcb2c: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v18741;

    // 0x1815bcb55: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcb5b: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v18812;

    // 0x1815bcb6e: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcb7e: mov qword ptr [rbp - 0x6c0], rax
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint64_t*)0x7fff001fe770 = v18850;

    // 0x1815bcb89: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcba0: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcbad: mov qword ptr [rbp - 0x6b8], r11
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x0;
    *(uint8_t*)0x7fff001fe77b = 0x0;
    *(uint8_t*)0x7fff001fe77a = 0x0;
    *(uint8_t*)0x7fff001fe779 = 0x0;
    *(uint64_t*)0x7fff001fe778 = v18931;

    // 0x1815bcbbb: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcbe3: mov qword ptr [rbp - 0x6a0], rax
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint64_t*)0x7fff001fe790 = v19018;

    // 0x1815bcbf6: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v19047;

    // 0x1815bcc0a: cmp sil, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc15: mov byte ptr [rbp - 0x15f], r14b
    *(uint8_t*)0x7fff001fecd1 = 0x0;

    // 0x1815bcc26: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc3e: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcc55: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bcc6c: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bcc89: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bcc95: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bcc9b: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v19312;

    // 0x1815bccad: cmp r10b, sil
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bccda: mov dword ptr [rbp - 0x594], ecx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint32_t*)0x7fff001fe89c = 0x0;

    // 0x1815bcce3: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v19394;

    // 0x1815bccf6: mov dword ptr [rbp - 0x598], eax
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint8_t*)0x7fff001fe898 = 0x0;
    *(uint32_t*)0x7fff001fe898 = 0x0;

    // 0x1815bcd0c: mov dword ptr [rbp - 0x590], eax
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint8_t*)0x7fff001fe8a0 = 0x0;
    *(uint32_t*)0x7fff001fe8a0 = 0x0;

    // 0x1815bce82: mov byte ptr [rbp - 0xfc], r9b
    *(uint8_t*)0x7fff001fed34 = 0x0;

    // 0x1815bd01a: mov byte ptr [rbp - 0x157], dl
    *(uint8_t*)0x7fff001fecd9 = 0x7;

    // 0x1815bd034: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v20358;

    // 0x1815bd03d: mov qword ptr [rbp - 0x678], rax
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x0;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x0;
    *(uint8_t*)0x7fff001fe7b9 = 0x0;
    *(uint64_t*)0x7fff001fe7b8 = v20403;

    // 0x1815bd096: mov byte ptr [rbp - 0x151], dl
    *(uint8_t*)0x7fff001fecdf = 0x1f;

    // 0x1815bd0c6: mov byte ptr [rbp - 0x200], bl
    *(uint8_t*)0x7fff001fec30 = 0x0;

    // 0x1815bd0d5: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bd0dd: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bd107: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v20712;

    // 0x1815bd131: cmp cl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd148: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v20849;

    // 0x1815bd165: mov byte ptr [rbp - 0x14f], bl
    *(uint8_t*)0x7fff001fece1 = 0xe;

    // 0x1815bd1d7: mov dword ptr [rbp - 0x2c0], esi
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x1815bd1e4: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v21095;

    // 0x1815bd207: mov dword ptr [rbp - 0x568], ebx
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint8_t*)0x7fff001fe8c8 = 0x0;
    *(uint32_t*)0x7fff001fe8c8 = 0x0;

    // 0x1815bd210: mov byte ptr [rbp - 0x238], cl
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x1815bd216: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v21064;

    // 0x1815bd288: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2a4: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2bc: cmp r12b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd2df: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd2f2: cmp r11b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd306: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21488;

    // 0x1815bd32d: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd333: mov byte ptr [rbp - 0x15c], al
    *(uint8_t*)0x7fff001fecd4 = 0x0;

    // 0x1815bd343: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd349: mov byte ptr [rbp - 0x15d], al
    *(uint8_t*)0x7fff001fecd3 = 0x0;

    // 0x1815bd363: cmp r10b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd379: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd37c: mov byte ptr [rbp - 0x15e], al
    *(uint8_t*)0x7fff001fecd2 = 0x0;

    // 0x1815bd396: cmp r8b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd3b0: mov dword ptr [rbp - 0x564], edx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x1;
    *(uint32_t*)0x7fff001fe8cc = 0x1;

    // 0x1815bd3b9: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815bd3c4: cmp r15b, dl
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1815bd3d4: cmp al, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd3e9: mov dword ptr [rbp - 0x584], edx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint32_t*)0x7fff001fe8ac = 0x0;

    // 0x1815bd3f3: mov dword ptr [rbp - 0x588], eax
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint8_t*)0x7fff001fe8a8 = 0x0;
    *(uint32_t*)0x7fff001fe8a8 = 0x0;

    // 0x1815bd3fd: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21858;

    // 0x1815bd410: mov dword ptr [rbp - 0x58c], eax
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint32_t*)0x7fff001fe8a4 = 0x0;

    // 0x1815bd56a: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1815bd5a3: mov byte ptr [rbp - 0x378], dl
    *(uint8_t*)0x7fff001feab8 = 0x0;

    // 0x1815bd5ac: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v22403;

    // 0x1815bd5bd: mov qword ptr [rbp - 0x648], rcx
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v22426;

    // 0x1815bd5eb: mov dword ptr [rbp - 0x560], edx
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint8_t*)0x7fff001fe8d0 = 0x0;
    *(uint32_t*)0x7fff001fe8d0 = 0x0;

    // 0x1815bd60f: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd61a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd620: mov byte ptr [rbp - 0x3c8], cl
    *(uint8_t*)0x7fff001fea68 = 0x0;

    // 0x1815bd639: mov qword ptr [rbp - 0x368], r8
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v22589;

    // 0x1815bd64a: mov byte ptr [rbp - 0x14d], dil
    *(uint8_t*)0x7fff001fece3 = 0x0;

    // 0x1815bd65f: mov qword ptr [rbp - 0x5c8], rdi
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v22625;

    // 0x1815bd67a: mov qword ptr [rbp - 0x638], r11
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v22647;

    // 0x1815bd681: mov byte ptr [rbp - 0x14e], r10b
    *(uint8_t*)0x7fff001fece2 = 0x0;

    // 0x1815bd688: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd690: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd69c: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd6a8: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd6ba: mov qword ptr [rbp - 0x640], rax
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v22780;

    // 0x1815bd6c5: mov qword ptr [rbp - 0x228], rbx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v22801;

    // 0x1815bd6d9: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v22838;

    // 0x1815bd6fc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22885;

    // 0x1815bd75a: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd76d: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd77d: mov qword ptr [rbp - 0x270], r9
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v23036;

    // 0x1815bd78b: cmp r9b, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd7a4: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd7b1: mov qword ptr [rbp - 0x2c8], r14
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v23117;

    // 0x1815bd7c0: cmp dil, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd7d1: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v23169;

    // 0x1815bd805: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd814: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd829: cmp al, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd83e: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815bd84c: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v23365;

    // 0x1815bd861: cmp cl, 0x1d
    *(bytes<0>*)<sym> = 0xec;

    // 0x1815bd871: cmp r10b, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1815bd883: mov qword ptr [rbp - 0x688], r11
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v23454;
```
