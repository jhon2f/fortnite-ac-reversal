# Devirtualized pseudocode — chain driver_1403fdb00

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdb00` |
| seed | `0xaf9430b0e75c00c2` |
| insns_emulated | `4000` |
| expected_insns | `1125` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d08d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1042 |
| raw mem_writes | 6964 |
| stmts after lifting | 8006 |
| constant-only writes before fold | 6868 |
| constant-only writes after fold  | 6868 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 6253 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d08f
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3009 * v2994)
    t3 = (v3017 ^ v3015)
    t4 = (v3021 * v3015)
    t5 = (v3032 >> 0x3c)
    t6 = (v3041 >> 0x20)
    t7 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
    t8 = (v3050 ^ v3028)
    t9 = (v3057 * v3015)
   t10 = (v3070 ^ v3068)
   t11 = (v3074 * v3068)
   t12 = (v3085 >> 0x3c)
   t13 = (v3094 >> 0x20)
   t14 = (v3096 >> (zext<64>(extract<7:0>(v3087)) & 0x3f))
   t15 = (v3103 ^ v3081)
   t16 = (v3110 * v3068)
   t17 = (v3064 ^ v3117)
   t18 = (v3128 ^ v3121)
   t19 = (v3019 ^ v3137)
   t20 = (v3150 * v3137)
   t21 = (v3161 >> 0x3c)
   t22 = (v3170 >> 0x20)
   t23 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t24 = (v3179 ^ v3157)
   t25 = (v3186 * v3137)
   t26 = (v3193 ^ v3117)
   t27 = (v3217 ^ v3215)
   t28 = (v3219 * v3215)
   t29 = (v3230 >> 0x3c)
   t30 = (v3239 >> 0x20)
   t31 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t32 = (v3255 ^ v3197)
   t33 = (v3257 | v3130)
   t34 = (v3248 ^ v3226)
   t35 = (v3271 * v3215)
   t36 = (v3278 ^ v3117)
   t37 = (v3289 ^ v3282)
   t38 = (v3291 | v3264)
   t39 = concat(0x0, ((v3316 == 1) ? 0x1 : 0x0))
   t40 = concat(extract<63:8>(v2403), 0xb5)
   t41 = (v4750 ^ v4748)
   t42 = (v4752 * v4748)
   t43 = (v4763 >> 0x3c)
   t44 = (v4772 >> 0x20)
   t45 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t46 = (v4781 ^ v4759)
   t47 = (v4808 * v4748)
   t48 = (v4821 ^ v4819)
   t49 = (v4823 * v4819)
   t50 = (v4834 >> 0x3c)
   t51 = (v4843 >> 0x20)
   t52 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t53 = (v4861 ^ v4859)
   t54 = (v4863 * v4859)
   t55 = (v4874 >> 0x3c)
   t56 = (v4883 >> 0x20)
   t57 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
   t58 = (v4852 ^ v4830)
   t59 = (v4899 * v4819)
   t60 = (v4892 ^ v4870)
   t61 = (v4910 * v4859)
   t62 = (v4917 ^ v4815)
   t63 = (v4928 ^ v4921)
   t64 = (v4939 ^ v4937)
   t65 = (v4941 * v4937)
   t66 = (v4952 >> 0x3c)
   t67 = (v4961 >> 0x20)
   t68 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t69 = (v4970 ^ v4948)
   t70 = (v4977 * v4937)
   t71 = (v4984 ^ v4815)
   t72 = (v4995 ^ v4988)
   t73 = (v4906 ^ v4815)
   t74 = (v5037 + v5019)
   t75 = (v4997 | v4930)
   t76 = concat(0x0, ((v5059 == 1) ? 0x1 : 0x0))
   t77 = (v5065 ^ v5063)
   t78 = (v5067 * v5063)
   t79 = (v5078 >> 0x3c)
   t80 = (v5087 >> 0x20)
   t81 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t82 = (v5096 ^ v5074)
   t83 = (v5103 * v5063)
   t84 = (v5110 ^ v4815)
   t85 = concat(0x0, ((v5129 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5305)
   t87 = (v5328 ^ v5326)
   t88 = (v5330 * v5326)
   t89 = (v5341 >> 0x3c)
   t90 = (v5350 >> 0x20)
   t91 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t92 = (v5359 ^ v5337)
   t93 = (v5375 ^ v5373)
   t94 = (v5377 * v5373)
   t95 = (v5388 >> 0x3c)
   t96 = (v5397 >> 0x20)
   t97 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t98 = (v5366 * v5326)
   t99 = (v5406 ^ v5384)
  t100 = (v5417 * v5373)
  t101 = (v5424 ^ v5413)
  t102 = (v5437 ^ v5435)
  t103 = (v5439 * v5435)
  t104 = (v5450 >> 0x3c)
  t105 = (v5459 >> 0x20)
  t106 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
  t107 = (v5475 ^ v5428)
  t108 = (v5468 ^ v5446)
  t109 = (v5495 * v5435)
  t110 = (v5502 ^ v5413)
  t111 = (v5513 ^ v5506)
  t112 = (v5039 * v5313)
  t113 = (v5559 - v5533)
  t114 = (v5477 | v5515)
  t115 = concat(0x0, ((v5578 == 1) ? 0x1 : 0x0))
  t116 = (v5584 ^ v5582)
  t117 = (v5597 * v5582)
  t118 = (v5608 >> 0x3c)
  t119 = (v5617 >> 0x20)
  t120 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t121 = (v5626 ^ v5604)
  t122 = (v5648 * v5582)
  t123 = (v5655 ^ v5413)
  t124 = (v5673 ^ v5666)
  t125 = concat(0x0, ((v5687 == 1) ? 0x1 : 0x0))
  t126 = (v5235 ^ v5711)
  t127 = (v5713 * v5711)
  t128 = (v5724 >> 0x3c)
  t129 = (v5733 >> 0x20)
  t130 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t131 = (v5742 ^ v5720)
  t132 = (v5749 * v5711)
  t133 = (v5756 ^ v5413)
  t134 = (v5760 - v5767)
  t135 = (v5783 + v5775)
  t136 = (v5799 ^ v5797)
  t137 = (v5801 * v5797)
  t138 = (v5812 >> 0x3c)
  t139 = (v5821 >> 0x20)
  t140 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t141 = (v5830 ^ v5808)
  t142 = (v5845 * v5797)
  t143 = (v5858 ^ v5856)
  t144 = (v5860 * v5856)
  t145 = (v5871 >> 0x3c)
  t146 = (v5880 >> 0x20)
  t147 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t148 = (v5889 ^ v5867)
  t149 = (v5896 * v5856)
  t150 = (v5918 - v5837)
  t151 = (v5903 ^ v5852)
  t152 = (v5952 ^ v5945)
  t153 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5981)
  t155 = (v5993 ^ v5991)
  t156 = (v5995 * v5991)
  t157 = (v6006 >> 0x3c)
  t158 = (v6015 >> 0x20)
  t159 = (v6017 >> (zext<64>(extract<7:0>(v6008)) & 0x3f))
  t160 = (v6024 ^ v6002)
  t161 = (v6046 * v5991)
  t162 = (v6053 ^ v5852)
  t163 = (v6073 ^ v6066)
  t164 = concat(0x0, ((v6087 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6102)
  t166 = (v6114 ^ v6112)
  t167 = (v6116 * v6112)
  t168 = (v6127 >> 0x3c)
  t169 = (v6136 >> 0x20)
  t170 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
  t171 = (v6145 ^ v6123)
  t172 = (v6152 * v6112)
  t173 = (v6159 ^ v5852)
  t174 = (v6170 ^ v6163)
  t175 = concat(0x0, ((v6177 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6203)
  t177 = (v6215 ^ v6213)
  t178 = (v6217 * v6213)
  t179 = (v6228 >> 0x3c)
  t180 = (v6237 >> 0x20)
  t181 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t182 = (v6246 ^ v6224)
  t183 = (v6260 * v6213)
  t184 = (v6267 ^ v5852)
  t185 = (v6289 - v5837)
  t186 = (v6311 ^ v6307)
  t187 = (v6313 * v6307)
  t188 = (v6324 >> 0x3c)
  t189 = (v6333 >> 0x20)
  t190 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
  t191 = (v6349 + v6299)
  t192 = (v6342 ^ v6320)
  t193 = (v6359 * v6307)
  t194 = (v6366 ^ v3117)
  t195 = (v6370 - v5837)
  t196 = (v6424 - v6383)
  t197 = (v6461 + v6453)
  t198 = (v6383 + v5131)
  t199 = (v6487 + v6479)
  t200 = -(v4746)
  t201 = (v6595 * v5222)
  t202 = (v6597 - v6612)
  t203 = (v6634 - v6612)
  t204 = (v6652 - v6612)
  t205 = (v6727 & v6723)
  t206 = (v6729 + v6729)
  t207 = (v6723 + v6725)
  t208 = (v6744 - v6736)
  t209 = (v6764 & v6762)
  t210 = (v6752 & v6762)
  t211 = (v6780 >> 0x24)
  t212 = (v6789 >> 0x23)
  t213 = zext<?>(v6798)
  t214 = (v6754 & v6762)
  t215 = concat(0x0, (((~(v6822) & ~(v6826)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6830)
  t217 = zext<?>(v6846)
  t218 = zext<?>(v6855)
  t219 = zext<?>(v6864)
  t220 = (v6865 << 0x24)
  t221 = (v6873 | v6806)
  t222 = (v6887 - v6889)
  t223 = (v6907 - v6889)
  t224 = (v6930 + v6922)
  t225 = (v7066 * v7046)
  t226 = (v7118 | v5477)
  t227 = (v6725 - v6880)
  t228 = concat(extract<63:8>(v7046), 0x1)
  t229 = (v7120 | v5515)
  t230 = zext<?>(v7157)
  t231 = concat(0x0, ((v7151 == 0) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v7151 == 0) ? 0x1 : 0x0) | 0x1))
  t233 = concat(0x0, ((((v7151 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5))
  t234 = zext<?>(v7177)
  t235 = (v7127 * v7189)
  t236 = (v7207 + v6880)
  t237 = -(v7315)
  t238 = (v7343 * v5235)
  t239 = (v7345 - v7315)
  t240 = (v7476 * v7158)
  t241 = (v7478 - v7440)
  t242 = (v7584 * v7558)
  t243 = (v7632 & v7634)
  t244 = (v7158 + v7630)
  t245 = (v7643 & v7634)
  t246 = (v7658 >> 0x24)
  t247 = zext<?>(v7675)
  t248 = (v7676 << 0x24)
  t249 = (v7684 | v7651)
  t250 = (v7698 * v7691)
  t251 = (v7704 * v7691)
  t252 = (v7706 + v7630)
  t253 = (v7718 + v7700)
  t254 = (v7730 | v5961)
  t255 = concat(extract<63:8>(v7630), 0x1)
  t256 = concat(extract<63:8>(v7691), 0xb4)
  t257 = concat(extract<63:8>(v7691), 0xb5)
  t258 = (v7732 | v6172)
  t259 = concat(0x7fff001fee, ((v7755 == 0) ? 0x1 : 0x0))
  t260 = concat(0x7fff001fee, (((v7755 == 0) ? 0x1 : 0x0) | 0x1))
  t261 = concat(0x7fff001fee, ((((v7755 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5))
  t262 = zext<?>(v7907)
  t263 = (v7917 * v5222)
  t264 = (v7919 * v7910)
  t265 = (v7923 + v6597)
  t266 = (v7970 * v7968)
  t267 = (v8041 * v7189)
  t268 = (v8072 * v5196)
  t269 = -(v8083)
  t270 = (v8079 - v8083)
  t271 = (v8174 + v5019)
  t272 = zext<?>(v8190)
  t273 = zext<?>(v8200)
  t274 = zext<?>(v8203)
  t275 = (v8220 + v6271)
  t276 = zext<?>(v8245)
  t277 = zext<?>(v8248)
  t278 = zext<?>(v8261)
  t279 = zext<?>(v8274)
  t280 = (v8182 >> 0x20)
  t281 = (v8228 >> 0x20)
  t282 = zext<?>(v8316)
  t283 = zext<?>(v8329)
  t284 = zext<?>(v8340)
  t285 = (v8402 * v8404)
  t286 = (v8410 + v8406)
  t287 = (v8432 + v8424)
  t288 = (v8404 * v8446)
  t289 = (v8446 + v8452)
  t290 = (v8480 + v8472)
  t291 = (v8502 + v8494)
  t292 = (v8448 + v2877)
  t293 = (v8548 + v7759)
  t294 = (v8558 + v8566)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2994)
  t380 = extract<55:48>(v2994)
  t381 = extract<47:40>(v2994)
  t382 = extract<39:32>(v2994)
  t383 = extract<31:24>(v2994)
  t384 = extract<23:16>(v2994)
  t385 = extract<15:8>(v2994)
  t386 = extract<63:56>(v3019)
  t387 = extract<55:48>(v3019)
  t388 = extract<47:40>(v3019)
  t389 = extract<39:32>(v3019)
  t390 = extract<31:24>(v3019)
  t391 = extract<23:16>(v3019)
  t392 = extract<15:8>(v3019)
  t393 = extract<63:56>(v3117)
  t394 = extract<55:48>(v3117)
  t395 = extract<47:40>(v3117)
  t396 = extract<39:32>(v3117)
  t397 = extract<31:24>(v3117)
  t398 = extract<23:16>(v3117)
  t399 = extract<15:8>(v3117)
  t400 = extract<63:56>(v5019)
  t401 = extract<55:48>(v5019)
  t402 = extract<47:40>(v5019)
  t403 = extract<39:32>(v5019)
  t404 = extract<31:24>(v5019)
  t405 = extract<23:16>(v5019)
  t406 = extract<15:8>(v5019)
  t407 = (v5114 - v5121)
  t408 = extract<63:56>(v5144)
  t409 = extract<55:48>(v5144)
  t410 = extract<47:40>(v5144)
  t411 = extract<39:32>(v5144)
  t412 = extract<31:24>(v5144)
  t413 = extract<23:16>(v5144)
  t414 = extract<15:8>(v5144)
  t415 = extract<63:56>(v5157)
  t416 = extract<55:48>(v5157)
  t417 = extract<47:40>(v5157)
  t418 = extract<39:32>(v5157)
  t419 = extract<31:24>(v5157)
  t420 = extract<23:16>(v5157)
  t421 = extract<15:8>(v5157)
  t422 = extract<63:56>(v5170)
  t423 = extract<55:48>(v5170)
  t424 = extract<47:40>(v5170)
  t425 = extract<39:32>(v5170)
  t426 = extract<31:24>(v5170)
  t427 = extract<23:16>(v5170)
  t428 = extract<15:8>(v5170)
  t429 = extract<63:56>(v5183)
  t430 = extract<55:48>(v5183)
  t431 = extract<47:40>(v5183)
  t432 = extract<39:32>(v5183)
  t433 = extract<31:24>(v5183)
  t434 = extract<23:16>(v5183)
  t435 = extract<15:8>(v5183)
  t436 = extract<63:56>(v5196)
  t437 = extract<55:48>(v5196)
  t438 = extract<47:40>(v5196)
  t439 = extract<39:32>(v5196)
  t440 = extract<31:24>(v5196)
  t441 = extract<23:16>(v5196)
  t442 = extract<15:8>(v5196)
  t443 = extract<63:56>(v5209)
  t444 = extract<55:48>(v5209)
  t445 = extract<47:40>(v5209)
  t446 = extract<39:32>(v5209)
  t447 = extract<31:24>(v5209)
  t448 = extract<23:16>(v5209)
  t449 = extract<15:8>(v5209)
  t450 = extract<63:56>(v5222)
  t451 = extract<55:48>(v5222)
  t452 = extract<47:40>(v5222)
  t453 = extract<39:32>(v5222)
  t454 = extract<31:24>(v5222)
  t455 = extract<23:16>(v5222)
  t456 = extract<15:8>(v5222)
  t457 = extract<63:56>(v5237)
  t458 = extract<55:48>(v5237)
  t459 = extract<47:40>(v5237)
  t460 = extract<39:32>(v5237)
  t461 = extract<31:24>(v5237)
  t462 = extract<23:16>(v5237)
  t463 = extract<15:8>(v5237)
  t464 = (extract<31:0>(v5303) & extract<31:0>(v5061))
  t465 = extract<63:56>(v5306)
  t466 = extract<55:48>(v5306)
  t467 = extract<47:40>(v5306)
  t468 = extract<39:32>(v5306)
  t469 = extract<31:24>(v5305)
  t470 = extract<23:16>(v5305)
  t471 = extract<15:8>(v5305)
  t472 = extract<63:56>(v5477)
  t473 = extract<55:48>(v5477)
  t474 = extract<47:40>(v5477)
  t475 = extract<39:32>(v5477)
  t476 = extract<31:24>(v5477)
  t477 = extract<23:16>(v5477)
  t478 = extract<15:8>(v5477)
  t479 = extract<63:56>(v5515)
  t480 = extract<55:48>(v5515)
  t481 = extract<47:40>(v5515)
  t482 = extract<39:32>(v5515)
  t483 = extract<31:24>(v5515)
  t484 = extract<23:16>(v5515)
  t485 = extract<15:8>(v5515)
  t486 = extract<63:56>(v5235)
  t487 = extract<55:48>(v5235)
  t488 = extract<47:40>(v5235)
  t489 = extract<39:32>(v5235)
  t490 = extract<31:24>(v5235)
  t491 = extract<23:16>(v5235)
  t492 = extract<15:8>(v5235)
  t493 = extract<63:56>(v4746)
  t494 = extract<55:48>(v4746)
  t495 = extract<47:40>(v4746)
  t496 = extract<39:32>(v4746)
  t497 = extract<31:24>(v4746)
  t498 = extract<23:16>(v4746)
  t499 = extract<15:8>(v4746)
  t500 = extract<63:56>(v5682)
  t501 = extract<55:48>(v5682)
  t502 = extract<47:40>(v5682)
  t503 = extract<39:32>(v5682)
  t504 = extract<31:24>(v5682)
  t505 = extract<23:16>(v5682)
  t506 = extract<15:8>(v5682)
  t507 = extract<63:56>(v5961)
  t508 = extract<55:48>(v5961)
  t509 = extract<47:40>(v5961)
  t510 = extract<39:32>(v5961)
  t511 = extract<31:24>(v5961)
  t512 = extract<23:16>(v5961)
  t513 = extract<15:8>(v5961)
  t514 = extract<31:0>(v5979)
  t515 = ((v5966 == 1) ? 0x1 : 0x0)
  t516 = extract<63:56>(v6082)
  t517 = extract<55:48>(v6082)
  t518 = extract<47:40>(v6082)
  t519 = extract<39:32>(v6082)
  t520 = extract<31:24>(v6082)
  t521 = extract<23:16>(v6082)
  t522 = extract<15:8>(v6082)
  t523 = extract<31:0>(v6100)
  t524 = ((v6087 == 1) ? 0x1 : 0x0)
  t525 = extract<63:56>(v6172)
  t526 = extract<55:48>(v6172)
  t527 = extract<47:40>(v6172)
  t528 = extract<39:32>(v6172)
  t529 = extract<31:24>(v6172)
  t530 = extract<23:16>(v6172)
  t531 = extract<15:8>(v6172)
  t532 = extract<31:0>(v6192)
  t533 = (v6102 & extract<31:0>(v6192))
  t534 = extract<63:56>(v6271)
  t535 = extract<55:48>(v6271)
  t536 = extract<47:40>(v6271)
  t537 = extract<39:32>(v6271)
  t538 = extract<31:24>(v6271)
  t539 = extract<23:16>(v6271)
  t540 = extract<15:8>(v6271)
  t541 = extract<63:56>(v6533)
  t542 = extract<55:48>(v6533)
  t543 = extract<47:40>(v6533)
  t544 = extract<39:32>(v6533)
  t545 = extract<31:24>(v6533)
  t546 = extract<23:16>(v6533)
  t547 = extract<15:8>(v6533)
  t548 = extract<63:56>(v6597)
  t549 = extract<55:48>(v6597)
  t550 = extract<47:40>(v6597)
  t551 = extract<39:32>(v6597)
  t552 = extract<31:24>(v6597)
  t553 = extract<23:16>(v6597)
  t554 = extract<15:8>(v6597)
  t555 = (extract<31:0>(v6791) & 0x1bd69a)
  t556 = (v6806 - v6773)
  t557 = (extract<31:0>(v6828) | v6798)
  t558 = (v6773 - v6766)
  t559 = (extract<31:0>(v6782) + zext<?>(v6840))
  t560 = (v6846 - v6830)
  t561 = (v6855 + 0xdeb4d)
  t562 = zext<?>(v5645)
  t563 = ((((v7151 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5)
  t564 = zext<?>(v7176)
  t565 = extract<63:56>(v7189)
  t566 = extract<55:48>(v7189)
  t567 = extract<47:40>(v7189)
  t568 = extract<39:32>(v7189)
  t569 = extract<31:24>(v7177)
  t570 = extract<23:16>(v7177)
  t571 = extract<15:8>(v7177)
  t572 = extract<63:56>(v7211)
  t573 = extract<55:48>(v7211)
  t574 = extract<47:40>(v7211)
  t575 = extract<39:32>(v7211)
  t576 = extract<31:24>(v7211)
  t577 = extract<23:16>(v7211)
  t578 = extract<15:8>(v7211)
  t579 = (v7651 - v7636)
  t580 = (extract<31:0>(v7660) + zext<?>(v7669))
  t581 = extract<63:56>(v7759)
  t582 = extract<55:48>(v7759)
  t583 = extract<47:40>(v7759)
  t584 = extract<39:32>(v7759)
  t585 = extract<31:24>(v7759)
  t586 = extract<23:16>(v7759)
  t587 = extract<15:8>(v7759)
  t588 = extract<63:56>(v6715)
  t589 = extract<55:48>(v6715)
  t590 = extract<47:40>(v6715)
  t591 = extract<39:32>(v6715)
  t592 = extract<31:24>(v6715)
  t593 = extract<23:16>(v6715)
  t594 = extract<15:8>(v6715)
  t595 = extract<63:56>(v7016)
  t596 = extract<55:48>(v7016)
  t597 = extract<47:40>(v7016)
  t598 = extract<39:32>(v7016)
  t599 = extract<31:24>(v7016)
  t600 = extract<23:16>(v7016)
  t601 = extract<15:8>(v7016)
  t602 = extract<63:56>(v7110)
  t603 = extract<55:48>(v7110)
  t604 = extract<47:40>(v7110)
  t605 = extract<39:32>(v7110)
  t606 = extract<31:24>(v7110)
  t607 = extract<23:16>(v7110)
  t608 = extract<15:8>(v7110)
  t609 = extract<63:56>(v7818)
  t610 = extract<55:48>(v7818)
  t611 = extract<47:40>(v7818)
  t612 = extract<39:32>(v7818)
  t613 = extract<31:24>(v7818)
  t614 = extract<23:16>(v7818)
  t615 = extract<15:8>(v7818)
  t616 = extract<63:56>(v7399)
  t617 = extract<55:48>(v7399)
  t618 = extract<47:40>(v7399)
  t619 = extract<39:32>(v7399)
  t620 = extract<31:24>(v7399)
  t621 = extract<23:16>(v7399)
  t622 = extract<15:8>(v7399)
  t623 = extract<63:56>(v7622)
  t624 = extract<55:48>(v7622)
  t625 = extract<47:40>(v7622)
  t626 = extract<39:32>(v7622)
  t627 = extract<31:24>(v7622)
  t628 = extract<23:16>(v7622)
  t629 = extract<15:8>(v7622)
  t630 = extract<63:56>(v7722)
  t631 = extract<55:48>(v7722)
  t632 = extract<47:40>(v7722)
  t633 = extract<39:32>(v7722)
  t634 = extract<31:24>(v7722)
  t635 = extract<23:16>(v7722)
  t636 = extract<15:8>(v7722)
  t637 = ((((v7755 == 0) ? 0x1 : 0x0) | 0x1) & 0xb5)
  t638 = zext<?>(v7906)
  t639 = extract<63:56>(v7927)
  t640 = extract<55:48>(v7927)
  t641 = extract<47:40>(v7927)
  t642 = extract<39:32>(v7927)
  t643 = extract<31:24>(v7927)
  t644 = extract<23:16>(v7927)
  t645 = extract<15:8>(v7927)
  t646 = extract<63:56>(v8018)
  t647 = extract<55:48>(v8018)
  t648 = extract<47:40>(v8018)
  t649 = extract<39:32>(v8018)
  t650 = extract<31:24>(v8018)
  t651 = extract<23:16>(v8018)
  t652 = extract<15:8>(v8018)
  t653 = extract<63:56>(v8053)
  t654 = extract<55:48>(v8053)
  t655 = extract<47:40>(v8053)
  t656 = extract<39:32>(v8053)
  t657 = extract<31:24>(v8053)
  t658 = extract<23:16>(v8053)
  t659 = extract<15:8>(v8053)
  t660 = extract<63:56>(v8151)
  t661 = extract<55:48>(v8151)
  t662 = extract<47:40>(v8151)
  t663 = extract<39:32>(v8151)
  t664 = extract<31:24>(v8151)
  t665 = extract<23:16>(v8151)
  t666 = extract<15:8>(v8151)
  t667 = (v8200 & extract<31:0>(v5979))
  t668 = extract<31:0>(v8228)
  t669 = (v8245 - extract<31:0>(v8182))
  t670 = extract<31:0>(v8182)
  t671 = (0xb4efb67f - v8261)
  t672 = extract<31:24>(v8182)
  t673 = extract<23:16>(v8182)
  t674 = extract<15:8>(v8182)
  t675 = (extract<31:0>(v8309) - extract<31:0>(v8302))
  t676 = extract<31:0>(v8302)
  t677 = (0x85db429a - v8329)
  t678 = extract<31:24>(v8302)
  t679 = extract<23:16>(v8302)
  t680 = extract<15:8>(v8302)
  t681 = extract<7:0>(v8302)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14021f15c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409b3f7f: mov rbp, rsp
    rbp = v2770;

    // 0x1409b3f89: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1409b3fdc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1409b400a: mov rcx, r8
    rcx = v2906;

    // 0x1409b401d: imul rdx, r14
    rdx = v2926;

    // 0x1409b4038: setb bl
    rbx = t1;

    // 0x1409b404b: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1409b4062: imul rcx, rsi
    rcx = t2;

    // 0x1409b4070: mov rdi, rcx
    rdi = v3011;

    // 0x1409b4073: mov r9, rcx
    r9 = v3011;

    // 0x1409b4076: xor rdi, rdx
    rdi = t3;

    // 0x1409b4079: imul rdi, rdx
    rdi = t4;

    // 0x1409b407d: mov rcx, rdi
    rcx = v3028;

    // 0x1409b4080: shr rcx, 0x3c
    rcx = t5;

    // 0x1409b4084: mov rsi, rdi
    rsi = v3028;

    // 0x1409b4087: shr rsi, 0x20
    rsi = t6;

    // 0x1409b408b: shr rsi, cl
    rsi = t7;

    // 0x1409b408e: xor rsi, rdi
    rsi = t8;

    // 0x1409b4091: imul rsi, rdx
    rsi = t9;

    // 0x1409b409f: mov rdi, r9
    rdi = v3019;

    // 0x1409b40a2: mov r10, r9
    r10 = v3019;

    // 0x1409b40a5: xor rdi, rdx
    rdi = t10;

    // 0x1409b40a8: imul rdi, rdx
    rdi = t11;

    // 0x1409b40ac: mov rcx, rdi
    rcx = v3081;

    // 0x1409b40af: shr rcx, 0x3c
    rcx = t12;

    // 0x1409b40b3: mov rax, rdi
    rax = v3081;

    // 0x1409b40b6: shr rax, 0x20
    rax = t13;

    // 0x1409b40ba: shr rax, cl
    rax = t14;

    // 0x1409b40bd: xor rax, rdi
    rax = t15;

    // 0x1409b40c0: imul rax, rdx
    rax = t16;

    // 0x1409b40c4: xor rsi, rax
    rsi = t17;

    // 0x1409b40d1: xor rdx, rsi
    rdx = t18;

    // 0x1409b40e2: xor r9, rdi
    r9 = t19;

    // 0x1409b40e5: imul r9, rdi
    r9 = t20;

    // 0x1409b40e9: mov rcx, r9
    rcx = v3157;

    // 0x1409b40ec: shr rcx, 0x3c
    rcx = t21;

    // 0x1409b40f0: mov rsi, r9
    rsi = v3157;

    // 0x1409b40f3: shr rsi, 0x20
    rsi = t22;

    // 0x1409b40f7: shr rsi, cl
    rsi = t23;

    // 0x1409b40fa: xor rsi, r9
    rsi = t24;

    // 0x1409b40fd: imul rsi, rdi
    rsi = t25;

    // 0x1409b4101: xor rsi, rax
    rsi = t26;

    // 0x1409b4112: mov r9, r10
    r9 = v3072;

    // 0x1409b4115: xor r9, rdi
    r9 = t27;

    // 0x1409b4118: imul r9, rdi
    r9 = t28;

    // 0x1409b411c: mov rcx, r9
    rcx = v3226;

    // 0x1409b411f: shr rcx, 0x3c
    rcx = t29;

    // 0x1409b4123: mov r10, r9
    r10 = v3226;

    // 0x1409b4126: shr r10, 0x20
    r10 = t30;

    // 0x1409b412a: shr r10, cl
    r10 = t31;

    // 0x1409b4137: xor rcx, rsi
    rcx = t32;

    // 0x1409b413a: or rcx, rdx
    rcx = t33;

    // 0x1409b413d: xor r10, r9
    r10 = t34;

    // 0x1409b4140: imul r10, rdi
    r10 = t35;

    // 0x1409b4144: xor r10, rax
    r10 = t36;

    // 0x1409b4151: xor rdx, r10
    rdx = t37;

    // 0x1409b415f: or rdx, rcx
    rdx = t38;

    // 0x1409b4167: sete cl
    rcx = t39;

    // 0x1409b4171: or bl, sil
    rbx = t40;

    // 0x1409b417a: or rdx, rcx
    rdx = v3349;

    // 0x1409b418e: imul rcx, rdx
    rcx = v3374;

    // 0x1409b419f: mov rsi, rdx
    rsi = v3382;

    // 0x1409b41af: mov rcx, r8
    rcx = v2906;

    // 0x1409b41c2: imul rdx, r14
    rdx = v3413;

    // 0x1409b41f7: imul rcx, r14
    rcx = v3482;

    // 0x1409b4215: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1409b4227: mov rcx, rax
    rcx = v3534;

    // 0x1409b424a: imul rcx, rdx
    rcx = v3554;

    // 0x1409b4292: add r8, rcx
    r8 = v3628;

    // 0x1409b42ba: sub rax, rdx
    rax = v3716;

    // 0x1409b42cd: add r8, rdx
    r8 = v3742;

    // 0x1409b42d4: add r8, rcx
    r8 = v3750;

    // 0x1409b42e8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1409b42fc: mov r13, rdx
    r13 = v3796;

    // 0x1409b4310: mov r8, r14
    r8 = v3834;

    // 0x1409b4322: add r8, rax
    r8 = v3847;

    // 0x1409b432c: mov r10, r15
    r10 = v3870;

    // 0x1409b4333: add r10, r8
    r10 = v3862;

    // 0x1409b4343: mov rcx, r10
    rcx = v3883;

    // 0x1409b437b: mov r11, rcx
    r11 = v3902;

    // 0x1409b43d0: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3796;

    // 0x1409b449d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2792;

    // 0x1409b44f0: btr r9, 0x3f
    r9 = v4433;

    // 0x1409b4512: mov rax, qword ptr [rbp - 0xd8]
    rax = v2877;

    // 0x1409b4536: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2864;

    // 0x1409b453e: sub rdx, rcx
    rdx = v4656;

    // 0x1409b4553: add r13, r9
    r13 = v4592;

    // 0x1409b4556: add r13, rcx
    r13 = v4692;

    // 0x1409b4566: mov r14, r15
    r14 = v4447;

    // 0x1409b4576: mov rdi, rcx
    rdi = v4721;

    // 0x1409b458b: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1409b4592: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1409b45a4: mov rsi, r15
    rsi = v4746;

    // 0x1409b45a7: xor rsi, rdx
    rsi = t41;

    // 0x1409b45aa: imul rsi, rdx
    rsi = t42;

    // 0x1409b45ae: mov rcx, rsi
    rcx = v4759;

    // 0x1409b45b1: shr rcx, 0x3c
    rcx = t43;

    // 0x1409b45b5: mov r10, rsi
    r10 = v4759;

    // 0x1409b45b8: shr r10, 0x20
    r10 = t44;

    // 0x1409b45bc: shr r10, cl
    r10 = t45;

    // 0x1409b45cc: mov r9, rdi
    r9 = v4798;

    // 0x1409b45cf: xor r10, rsi
    r10 = t46;

    // 0x1409b45d2: imul r10, rdx
    r10 = t47;

    // 0x1409b45e0: mov rdx, r15
    rdx = v4746;

    // 0x1409b45e3: xor rdx, rax
    rdx = t48;

    // 0x1409b45e6: imul rdx, rax
    rdx = t49;

    // 0x1409b45ea: mov rcx, rdx
    rcx = v4830;

    // 0x1409b45ed: shr rcx, 0x3c
    rcx = t50;

    // 0x1409b45f1: mov r11, rdx
    r11 = v4830;

    // 0x1409b45f4: shr r11, 0x20
    r11 = t51;

    // 0x1409b45f8: shr r11, cl
    r11 = t52;

    // 0x1409b4605: mov rdi, r15
    rdi = v4746;

    // 0x1409b4608: xor rdi, rsi
    rdi = t53;

    // 0x1409b460b: imul rdi, rsi
    rdi = t54;

    // 0x1409b460f: mov rcx, rdi
    rcx = v4870;

    // 0x1409b4612: shr rcx, 0x3c
    rcx = t55;

    // 0x1409b4616: mov r8, rdi
    r8 = v4870;

    // 0x1409b4619: shr r8, 0x20
    r8 = t56;

    // 0x1409b461d: shr r8, cl
    r8 = t57;

    // 0x1409b4620: xor r11, rdx
    r11 = t58;

    // 0x1409b4623: imul r11, rax
    r11 = t59;

    // 0x1409b4627: xor r8, rdi
    r8 = t60;

    // 0x1409b462a: imul r8, rsi
    r8 = t61;

    // 0x1409b462e: xor r8, r10
    r8 = t62;

    // 0x1409b463b: xor rdx, r8
    rdx = t63;

    // 0x1409b4648: mov rsi, r15
    rsi = v4746;

    // 0x1409b464b: xor rsi, rax
    rsi = t64;

    // 0x1409b464e: imul rsi, rax
    rsi = t65;

    // 0x1409b4652: mov rcx, rsi
    rcx = v4948;

    // 0x1409b4655: shr rcx, 0x3c
    rcx = t66;

    // 0x1409b4659: mov rdi, rsi
    rdi = v4948;

    // 0x1409b465c: shr rdi, 0x20
    rdi = t67;

    // 0x1409b4660: shr rdi, cl
    rdi = t68;

    // 0x1409b4663: xor rdi, rsi
    rdi = t69;

    // 0x1409b4666: imul rdi, rax
    rdi = t70;

    // 0x1409b466a: xor rdi, r10
    rdi = t71;

    // 0x1409b4677: xor rcx, rdi
    rcx = t72;

    // 0x1409b4689: xor r11, r10
    r11 = t73;

    // 0x1409b469d: add r9, r11
    r9 = t74;

    // 0x1409b46a2: or rcx, rdx
    rcx = t75;

    // 0x1409b46a5: sete al
    rax = t76;

    // 0x1409b46b2: mov rsi, r15
    rsi = v4746;

    // 0x1409b46b5: xor rsi, rdx
    rsi = t77;

    // 0x1409b46b8: imul rsi, rdx
    rsi = t78;

    // 0x1409b46bc: mov rcx, rsi
    rcx = v5074;

    // 0x1409b46bf: shr rcx, 0x3c
    rcx = t79;

    // 0x1409b46c3: mov rdi, rsi
    rdi = v5074;

    // 0x1409b46c6: shr rdi, 0x20
    rdi = t80;

    // 0x1409b46ca: shr rdi, cl
    rdi = t81;

    // 0x1409b46cd: xor rdi, rsi
    rdi = t82;

    // 0x1409b46d0: imul rdi, rdx
    rdi = t83;

    // 0x1409b46d4: xor rdi, r10
    rdi = t84;

    // 0x1409b46e4: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1409b46ec: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1409b46f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1409b4704: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409b4710: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1409b471f: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1409b472b: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1409b473a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1409b4746: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1409b474e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1409b4767: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2946;

    // 0x1409b4780: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3444;

    // 0x1409b4799: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3502;

    // 0x1409b47b0: sete cl
    rcx = t85;

    // 0x1409b47b3: and ecx, eax
    rcx = t86;

    // 0x1409b47b5: mov r8, rcx
    r8 = v5306;

    // 0x1409b47c9: mov rsi, r11
    rsi = v5235;

    // 0x1409b47cc: xor rsi, rax
    rsi = t87;

    // 0x1409b47cf: imul rsi, rax
    rsi = t88;

    // 0x1409b47d3: mov rcx, rsi
    rcx = v5337;

    // 0x1409b47d6: shr rcx, 0x3c
    rcx = t89;

    // 0x1409b47da: mov rdx, rsi
    rdx = v5337;

    // 0x1409b47dd: shr rdx, 0x20
    rdx = t90;

    // 0x1409b47e1: shr rdx, cl
    rdx = t91;

    // 0x1409b47e4: xor rdx, rsi
    rdx = t92;

    // 0x1409b47f1: mov r10, r11
    r10 = v5235;

    // 0x1409b47f4: xor r10, rdi
    r10 = t93;

    // 0x1409b47f7: imul r10, rdi
    r10 = t94;

    // 0x1409b47fb: mov rcx, r10
    rcx = v5384;

    // 0x1409b47fe: shr rcx, 0x3c
    rcx = t95;

    // 0x1409b4802: mov rsi, r10
    rsi = v5384;

    // 0x1409b4805: shr rsi, 0x20
    rsi = t96;

    // 0x1409b4809: shr rsi, cl
    rsi = t97;

    // 0x1409b480c: imul rdx, rax
    rdx = t98;

    // 0x1409b4810: xor rsi, r10
    rsi = t99;

    // 0x1409b4813: imul rsi, rdi
    rsi = t100;

    // 0x1409b4817: xor rsi, rdx
    rsi = t101;

    // 0x1409b4824: mov rdi, r11
    rdi = v5235;

    // 0x1409b4827: xor rdi, rax
    rdi = t102;

    // 0x1409b482a: imul rdi, rax
    rdi = t103;

    // 0x1409b482e: mov rcx, rdi
    rcx = v5446;

    // 0x1409b4831: shr rcx, 0x3c
    rcx = t104;

    // 0x1409b4835: mov r10, rdi
    r10 = v5446;

    // 0x1409b4838: shr r10, 0x20
    r10 = t105;

    // 0x1409b483c: shr r10, cl
    r10 = t106;

    // 0x1409b4849: xor rcx, rsi
    rcx = t107;

    // 0x1409b4853: xor r10, rdi
    r10 = t108;

    // 0x1409b4856: imul r10, rax
    r10 = t109;

    // 0x1409b485a: xor r10, rdx
    r10 = t110;

    // 0x1409b4867: xor rdi, r10
    rdi = t111;

    // 0x1409b4871: imul r9, r8
    r9 = t112;

    // 0x1409b4878: mov r12, r14
    r12 = v4717;

    // 0x1409b488b: sub rax, r9
    rax = t113;

    // 0x1409b4892: or rcx, rdi
    rcx = t114;

    // 0x1409b4895: sete sil
    rsi = t115;

    // 0x1409b48a3: mov rdi, r11
    rdi = v5235;

    // 0x1409b48ad: xor rdi, r8
    rdi = t116;

    // 0x1409b48b0: imul rdi, r8
    rdi = t117;

    // 0x1409b48b4: mov rcx, rdi
    rcx = v5604;

    // 0x1409b48b7: shr rcx, 0x3c
    rcx = t118;

    // 0x1409b48bb: mov r10, rdi
    r10 = v5604;

    // 0x1409b48be: shr r10, 0x20
    r10 = t119;

    // 0x1409b48c2: shr r10, cl
    r10 = t120;

    // 0x1409b48cf: mov r14, qword ptr [rbp - 0x38]
    r14 = v3607;

    // 0x1409b48d7: xor r10, rdi
    r10 = t121;

    // 0x1409b48da: imul r10, r8
    r10 = t122;

    // 0x1409b48e1: xor r10, rdx
    r10 = t123;

    // 0x1409b48f1: xor rsi, r10
    rsi = t124;

    // 0x1409b48fb: sete r14b
    r14 = t125;

    // 0x1409b490f: xor r11, rsi
    r11 = t126;

    // 0x1409b4912: imul r11, rsi
    r11 = t127;

    // 0x1409b4916: mov rcx, r11
    rcx = v5720;

    // 0x1409b4919: shr rcx, 0x3c
    rcx = t128;

    // 0x1409b491d: mov r10, r11
    r10 = v5720;

    // 0x1409b4920: shr r10, 0x20
    r10 = t129;

    // 0x1409b4924: shr r10, cl
    r10 = t130;

    // 0x1409b4927: xor r10, r11
    r10 = t131;

    // 0x1409b492a: imul r10, rsi
    r10 = t132;

    // 0x1409b492e: xor r10, rdx
    r10 = t133;

    // 0x1409b4931: add rax, r9
    rax = v5533;

    // 0x1409b4934: sub r10, rax
    r10 = t134;

    // 0x1409b4941: add rdx, r10
    rdx = t135;

    // 0x1409b4952: mov r8, r15
    r8 = v4746;

    // 0x1409b4955: xor r8, rsi
    r8 = t136;

    // 0x1409b4958: imul r8, rsi
    r8 = t137;

    // 0x1409b495c: mov rcx, r8
    rcx = v5808;

    // 0x1409b495f: shr rcx, 0x3c
    rcx = t138;

    // 0x1409b4963: mov rdi, r8
    rdi = v5808;

    // 0x1409b4966: shr rdi, 0x20
    rdi = t139;

    // 0x1409b496a: shr rdi, cl
    rdi = t140;

    // 0x1409b496d: add rdx, rax
    rdx = v5767;

    // 0x1409b4970: xor rdi, r8
    rdi = t141;

    // 0x1409b4973: imul rdi, rsi
    rdi = t142;

    // 0x1409b4981: mov rsi, r15
    rsi = v4746;

    // 0x1409b4984: xor rsi, rax
    rsi = t143;

    // 0x1409b4987: imul rsi, rax
    rsi = t144;

    // 0x1409b498b: mov rcx, rsi
    rcx = v5867;

    // 0x1409b498e: shr rcx, 0x3c
    rcx = t145;

    // 0x1409b4992: mov r8, rsi
    r8 = v5867;

    // 0x1409b4995: shr r8, 0x20
    r8 = t146;

    // 0x1409b4999: shr r8, cl
    r8 = t147;

    // 0x1409b499c: xor r8, rsi
    r8 = t148;

    // 0x1409b499f: imul r8, rax
    r8 = t149;

    // 0x1409b49a6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2834;

    // 0x1409b49b6: sub rsi, rdx
    rsi = t150;

    // 0x1409b49c4: xor r8, rdi
    r8 = t151;

    // 0x1409b49d3: xor rcx, r8
    rcx = t152;

    // 0x1409b49dd: sete al
    rax = t153;

    // 0x1409b49e0: mov r11d, eax
    r11 = t154;

    // 0x1409b49f3: mov r8, r15
    r8 = v4746;

    // 0x1409b49f6: xor r8, rax
    r8 = t155;

    // 0x1409b49f9: imul r8, rax
    r8 = t156;

    // 0x1409b49fd: mov rcx, r8
    rcx = v6002;

    // 0x1409b4a00: shr rcx, 0x3c
    rcx = t157;

    // 0x1409b4a04: mov r10, r8
    r10 = v6002;

    // 0x1409b4a07: shr r10, 0x20
    r10 = t158;

    // 0x1409b4a0b: shr r10, cl
    r10 = t159;

    // 0x1409b4a18: mov r9, qword ptr [rbp - 0x80]
    r9 = v3762;

    // 0x1409b4a20: xor r10, r8
    r10 = t160;

    // 0x1409b4a23: imul r10, rax
    r10 = t161;

    // 0x1409b4a27: mov eax, r11d
    rax = t154;

    // 0x1409b4a2c: xor r10, rdi
    r10 = t162;

    // 0x1409b4a3b: xor r8, r10
    r8 = t163;

    // 0x1409b4a45: sete cl
    rcx = t164;

    // 0x1409b4a48: mov ebx, ecx
    rbx = t165;

    // 0x1409b4a5a: mov r9, r15
    r9 = v4746;

    // 0x1409b4a5d: xor r9, r8
    r9 = t166;

    // 0x1409b4a60: imul r9, r8
    r9 = t167;

    // 0x1409b4a64: mov rcx, r9
    rcx = v6123;

    // 0x1409b4a67: shr rcx, 0x3c
    rcx = t168;

    // 0x1409b4a6b: mov r10, r9
    r10 = v6123;

    // 0x1409b4a6e: shr r10, 0x20
    r10 = t169;

    // 0x1409b4a72: shr r10, cl
    r10 = t170;

    // 0x1409b4a75: xor r10, r9
    r10 = t171;

    // 0x1409b4a78: imul r10, r8
    r10 = t172;

    // 0x1409b4a7c: xor r10, rdi
    r10 = t173;

    // 0x1409b4a89: xor rcx, r10
    rcx = t174;

    // 0x1409b4a99: sete r8b
    r8 = t175;

    // 0x1409b4aa1: mov ecx, ebx
    rcx = t165;

    // 0x1409b4aa3: and ecx, r8d
    rcx = t176;

    // 0x1409b4aa6: mov rbx, rcx
    rbx = v6204;

    // 0x1409b4ab3: mov r9, r15
    r9 = v4746;

    // 0x1409b4ab6: xor r9, r8
    r9 = t177;

    // 0x1409b4ab9: imul r9, r8
    r9 = t178;

    // 0x1409b4abd: mov rcx, r9
    rcx = v6224;

    // 0x1409b4ac0: shr rcx, 0x3c
    rcx = t179;

    // 0x1409b4ac4: mov r10, r9
    r10 = v6224;

    // 0x1409b4ac7: shr r10, 0x20
    r10 = t180;

    // 0x1409b4acb: shr r10, cl
    r10 = t181;

    // 0x1409b4ad0: xor r10, r9
    r10 = t182;

    // 0x1409b4ad3: imul r10, r8
    r10 = t183;

    // 0x1409b4ad7: xor r10, rdi
    r10 = t184;

    // 0x1409b4ae1: mov rax, r10
    rax = v6271;

    // 0x1409b4ae4: sub rax, rdx
    rax = t185;

    // 0x1409b4ae7: sub rax, rsi
    rax = v6291;

    // 0x1409b4af4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3019;

    // 0x1409b4af8: mov r9, r10
    r9 = v6309;

    // 0x1409b4afb: xor r9, r8
    r9 = t186;

    // 0x1409b4afe: imul r9, r8
    r9 = t187;

    // 0x1409b4b02: mov rcx, r9
    rcx = v6320;

    // 0x1409b4b05: shr rcx, 0x3c
    rcx = t188;

    // 0x1409b4b09: mov rdi, r9
    rdi = v6320;

    // 0x1409b4b0c: shr rdi, 0x20
    rdi = t189;

    // 0x1409b4b10: shr rdi, cl
    rdi = t190;

    // 0x1409b4b1d: add rcx, rax
    rcx = t191;

    // 0x1409b4b20: xor rdi, r9
    rdi = t192;

    // 0x1409b4b23: imul rdi, r8
    rdi = t193;

    // 0x1409b4b27: xor rdi, qword ptr [rbp - 0x30]
    rdi = t194;

    // 0x1409b4b33: add rax, rdx
    rax = v5837;

    // 0x1409b4b36: sub rdi, rdx
    rdi = t195;

    // 0x1409b4b39: sub rdi, rsi
    rdi = v6391;

    // 0x1409b4b3c: sub rdi, rcx
    rdi = v6399;

    // 0x1409b4b52: sub rdx, rax
    rdx = t196;

    // 0x1409b4b5c: mov r8, rcx
    r8 = v6434;

    // 0x1409b4b63: sub rdi, rdx
    rdi = v6407;

    // 0x1409b4b70: add rsi, rdi
    rsi = t197;

    // 0x1409b4b73: add rax, qword ptr [rbp - 0x20]
    rax = t198;

    // 0x1409b4b77: add rax, rdx
    rax = v6471;

    // 0x1409b4b84: add rcx, rax
    rcx = t199;

    // 0x1409b4b87: mov rdi, rcx
    rdi = v6489;

    // 0x1409b4b8a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3322;

    // 0x1409b4b95: mov r9, r12
    r9 = v5539;

    // 0x1409b4b9e: mov rax, qword ptr [rbp - 0x48]
    rax = v5271;

    // 0x1409b4ba5: add rdi, rsi
    rdi = v6497;

    // 0x1409b4baf: or r14, qword ptr [rbp - 0x78]
    r14 = v5541;

    // 0x1409b4bba: sub rax, r15
    rax = t200;

    // 0x1409b4bc1: mov r12, r14
    r12 = v6552;

    // 0x1409b4bd2: imul r13, qword ptr [rbp - 0x58]
    r13 = t201;

    // 0x1409b4bdb: add rax, r15
    rax = v4746;

    // 0x1409b4bde: sub r13, rax
    r13 = t202;

    // 0x1409b4be1: mov r11, qword ptr [rbp - 0x38]
    r11 = v5928;

    // 0x1409b4be9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2994;

    // 0x1409b4bed: sub rsi, rax
    rsi = t203;

    // 0x1409b4bf0: sub rsi, r13
    rsi = v6636;

    // 0x1409b4bf3: mov rcx, r10
    rcx = v6309;

    // 0x1409b4bf6: sub rcx, rax
    rcx = t204;

    // 0x1409b4bf9: sub rcx, r13
    rcx = v6654;

    // 0x1409b4bfc: add r13, rax
    r13 = v6612;

    // 0x1409b4bff: mov rax, rsi
    rax = v6644;

    // 0x1409b4c06: sub rcx, rax
    rcx = v6662;

    // 0x1409b4c09: add r13, rax
    r13 = v6670;

    // 0x1409b4c0c: mov rax, rdx
    rax = v6499;

    // 0x1409b4c0f: or rax, r8
    rax = v6440;

    // 0x1409b4c16: mov r10, rax
    r10 = v6702;

    // 0x1409b4c19: add r13, rcx
    r13 = v6692;

    // 0x1409b4c26: mov r14, qword ptr [rbp - 0x18]
    r14 = v5170;

    // 0x1409b4c2a: mov rax, r14
    rax = v6725;

    // 0x1409b4c2d: and rax, rcx
    rax = t205;

    // 0x1409b4c30: add rax, rax
    rax = t206;

    // 0x1409b4c33: add rcx, r14
    rcx = t207;

    // 0x1409b4c36: mov rdx, rcx
    rdx = v6744;

    // 0x1409b4c39: sub rcx, rax
    rcx = t208;

    // 0x1409b4c46: mov rsi, r14
    rsi = v6725;

    // 0x1409b4c49: and rsi, r15
    rsi = t209;

    // 0x1409b4c4c: and rdx, r15
    rdx = t210;

    // 0x1409b4c4f: mov rax, r14
    rax = v6725;

    // 0x1409b4c52: shr rax, 0x24
    rax = t211;

    // 0x1409b4c56: mov rdi, r14
    rdi = v6725;

    // 0x1409b4c59: shr rdi, 0x23
    rdi = t212;

    // 0x1409b4c5d: and edi, 0x1bd69a
    rdi = t213;

    // 0x1409b4c63: and rcx, r15
    rcx = t214;

    // 0x1409b4c6c: seta r8b
    r8 = t215;

    // 0x1409b4c70: or r8d, edi
    r8 = t216;

    // 0x1409b4c76: adc eax, 0
    rax = t217;

    // 0x1409b4c79: sub eax, r8d
    rax = t218;

    // 0x1409b4c7c: add eax, 0xdeb4d
    rax = t219;

    // 0x1409b4c81: shl rax, 0x24
    rax = t220;

    // 0x1409b4c85: or rax, rcx
    rax = t221;

    // 0x1409b4c88: mov rcx, rax
    rcx = v6880;

    // 0x1409b4c8b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5144;

    // 0x1409b4c92: sub rcx, rdi
    rcx = t222;

    // 0x1409b4ca3: mov r12, r9
    r12 = v6507;

    // 0x1409b4ca9: sub rsi, rdi
    rsi = t223;

    // 0x1409b4cac: sub rsi, rcx
    rsi = v6914;

    // 0x1409b4cb9: add r9, rsi
    r9 = t224;

    // 0x1409b4cc0: add r9, rcx
    r9 = v6899;

    // 0x1409b4cc3: add rdi, r9
    rdi = v6889;

    // 0x1409b4cc6: mov rcx, r10
    rcx = v6713;

    // 0x1409b4cc9: mov r15, r10
    r15 = v6713;

    // 0x1409b4cda: or rcx, rbx
    rcx = v6253;

    // 0x1409b4ce8: add r9, rdi
    r9 = v6952;

    // 0x1409b4ceb: mov rcx, rbx
    rcx = v6253;

    // 0x1409b4cee: or rcx, r11
    rcx = v6628;

    // 0x1409b4cf5: mov rbx, r11
    rbx = v6628;

    // 0x1409b4cf8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5157;

    // 0x1409b4d11: add rdi, rdx
    rdi = v7046;

    // 0x1409b4d1e: imul r8, rdx
    r8 = t225;

    // 0x1409b4d30: add r8, r10
    r8 = v7068;

    // 0x1409b4d38: add rdi, r8
    rdi = v7058;

    // 0x1409b4d3b: sub r10, r8
    r10 = v7074;

    // 0x1409b4d43: add r10, rdi
    r10 = v7090;

    // 0x1409b4d46: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5682;

    // 0x1409b4d4d: or rsi, qword ptr [rbp - 0x108]
    rsi = t226;

    // 0x1409b4d54: sub r14, rax
    r14 = t227;

    // 0x1409b4d5a: mov dl, byte ptr [rbp - 0x98]
    rdx = t228;

    // 0x1409b4d62: or rsi, qword ptr [rbp - 0x110]
    rsi = t229;

    // 0x1409b4d70: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5004;

    // 0x1409b4d77: movzx r11d, byte ptr [rdi + rsi]
    r11 = t230;

    // 0x1409b4d7c: setne r8b
    r8 = t231;

    // 0x1409b4d80: or r8b, dl
    r8 = t232;

    // 0x1409b4d83: and r8b, cl
    r8 = t233;

    // 0x1409b4d86: movzx ecx, r8b
    rcx = t234;

    // 0x1409b4d8a: or rcx, rbx
    rcx = v7178;

    // 0x1409b4d8d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6986;

    // 0x1409b4d91: or rcx, rdi
    rcx = v7180;

    // 0x1409b4d9b: imul r14, rcx
    r14 = t235;

    // 0x1409b4d9f: add r14, rax
    r14 = t236;

    // 0x1409b4da6: mov rax, qword ptr [rbp - 0x60]
    rax = v3530;

    // 0x1409b4dbc: add rcx, rax
    rcx = v7230;

    // 0x1409b4dc3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5271;

    // 0x1409b4dc7: mov rax, rsi
    rax = v7261;

    // 0x1409b4def: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5183;

    // 0x1409b4df6: sub rsi, rcx
    rsi = t237;

    // 0x1409b4df9: add rsi, rax
    rsi = v7317;

    // 0x1409b4dfc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6552;

    // 0x1409b4e04: mov r8, rsi
    r8 = v7335;

    // 0x1409b4e15: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t238;

    // 0x1409b4e1d: mov rax, rcx
    rax = v7315;

    // 0x1409b4e20: sub rsi, rcx
    rsi = t239;

    // 0x1409b4e23: sub rsi, r8
    rsi = v7351;

    // 0x1409b4e2a: add rsi, r8
    rsi = v7339;

    // 0x1409b4e2d: add rax, rsi
    rax = v7349;

    // 0x1409b4e37: add rsi, rax
    rsi = v7379;

    // 0x1409b4e47: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4592;

    // 0x1409b4e62: add r14, rcx
    r14 = v7416;

    // 0x1409b4e6f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3796;

    // 0x1409b4e8b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7026;

    // 0x1409b4e9d: imul rax, r11
    rax = t240;

    // 0x1409b4ea1: sub rax, r14
    rax = t241;

    // 0x1409b4ea7: add r14, r12
    r14 = v7440;

    // 0x1409b4eaa: sub rax, r12
    rax = v7482;

    // 0x1409b4ead: sub rdx, r12
    rdx = v7490;

    // 0x1409b4eb0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6434;

    // 0x1409b4eb8: add r14, rax
    r14 = v7498;

    // 0x1409b4ebb: sub rdx, rax
    rdx = v7514;

    // 0x1409b4ebe: mov r8, qword ptr [rbp - 0x70]
    r8 = v3322;

    // 0x1409b4ec6: add rdx, r14
    rdx = v7528;

    // 0x1409b4ec9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5196;

    // 0x1409b4eed: add rcx, rbx
    rcx = v7558;

    // 0x1409b4efa: imul rax, rbx
    rax = t242;

    // 0x1409b4efe: add rax, r12
    rax = v7586;

    // 0x1409b4f05: add rcx, rax
    rcx = v7576;

    // 0x1409b4f08: sub r12, rax
    r12 = v7566;

    // 0x1409b4f0f: add r12, rcx
    r12 = v7602;

    // 0x1409b4f12: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5209;

    // 0x1409b4f19: mov rax, rbx
    rax = v7630;

    // 0x1409b4f26: and rax, rcx
    rax = t243;

    // 0x1409b4f29: add r11, rbx
    r11 = t244;

    // 0x1409b4f2c: and r11, rcx
    r11 = t245;

    // 0x1409b4f2f: mov rcx, rbx
    rcx = v7630;

    // 0x1409b4f32: shr rcx, 0x24
    rcx = t246;

    // 0x1409b4f39: adc ecx, 0
    rcx = t247;

    // 0x1409b4f3c: shl rcx, 0x24
    rcx = t248;

    // 0x1409b4f40: or rcx, r11
    rcx = t249;

    // 0x1409b4f4d: imul rax, rcx
    rax = t250;

    // 0x1409b4f5b: imul rdi, rcx
    rdi = t251;

    // 0x1409b4f5f: add rdi, rbx
    rdi = t252;

    // 0x1409b4f62: imul rdi, qword ptr [rbp - 0x188]
    rdi = v7710;

    // 0x1409b4f6a: add rdi, rax
    rdi = t253;

    // 0x1409b4f6d: mov rax, qword ptr [rbp - 0x120]
    rax = v6082;

    // 0x1409b4f74: or rax, qword ptr [rbp - 0x130]
    rax = t254;

    // 0x1409b4f7b: mov bl, byte ptr [rbp - 1]
    rbx = t255;

    // 0x1409b4f7e: mov cl, byte ptr [rbp - 2]
    rcx = t256;

    // 0x1409b4f81: or cl, bl
    rcx = t257;

    // 0x1409b4f83: or rax, qword ptr [rbp - 0x118]
    rax = t258;

    // 0x1409b4f8a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1409b4f91: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6533;

    // 0x1409b4fa3: mov r9, qword ptr [rbp - 0x180]
    r9 = v3781;

    // 0x1409b4fb2: mov r8, qword ptr [rbp - 0x18]
    r8 = v7211;

    // 0x1409b4fbd: mov r8, qword ptr [rbp - 0x60]
    r8 = v7242;

    // 0x1409b4fe4: mov r12, rax
    r12 = v7757;

    // 0x1409b4fe7: setne al
    rax = t259;

    // 0x1409b4fea: or al, bl
    rax = t260;

    // 0x1409b4fec: and al, cl
    rax = t261;

    // 0x1409b4fee: movzx eax, al
    rax = t262;

    // 0x1409b4ff1: or rax, qword ptr [rbp - 0xe0]
    rax = v7908;

    // 0x1409b5002: imul rcx, qword ptr [rbp - 0x58]
    rcx = t263;

    // 0x1409b5007: imul rcx, rax
    rcx = t264;

    // 0x1409b500b: add rcx, qword ptr [rbp - 0x78]
    rcx = t265;

    // 0x1409b5017: mov rax, qword ptr [rbp - 0xc0]
    rax = v5235;

    // 0x1409b501e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7026;

    // 0x1409b502a: mov rdx, rcx
    rdx = v7950;

    // 0x1409b502d: add r15, rax
    r15 = v7946;

    // 0x1409b5030: mov rcx, rax
    rcx = v7946;

    // 0x1409b503d: imul rax, rcx
    rax = t266;

    // 0x1409b504f: add rax, rcx
    rax = v7972;

    // 0x1409b5052: mov r13, qword ptr [rbp - 0x10]
    r13 = v6434;

    // 0x1409b505a: add r15, rax
    r15 = v7960;

    // 0x1409b505d: sub rcx, rax
    rcx = v7978;

    // 0x1409b5060: mov r11, qword ptr [rbp - 0x70]
    r11 = v3322;

    // 0x1409b5068: add rcx, r15
    rcx = v7996;

    // 0x1409b5073: mov rax, qword ptr [rbp - 0xf0]
    rax = v4746;

    // 0x1409b507a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5254;

    // 0x1409b5081: sub rax, rcx
    rax = v8037;

    // 0x1409b5084: imul rax, qword ptr [rbp - 0x98]
    rax = t267;

    // 0x1409b508c: add rax, rcx
    rax = v8049;

    // 0x1409b509a: imul r14, qword ptr [rbp - 0x50]
    r14 = t268;

    // 0x1409b509f: mov rax, qword ptr [rbp - 0x170]
    rax = v5237;

    // 0x1409b50a6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5288;

    // 0x1409b50ad: sub rcx, rax
    rcx = t269;

    // 0x1409b50b0: mov r10, qword ptr [rbp - 0x30]
    r10 = v6552;

    // 0x1409b50b8: sub r14, rax
    r14 = t270;

    // 0x1409b50bb: sub r14, rcx
    r14 = v8101;

    // 0x1409b50be: mov r9, qword ptr [rbp - 0x38]
    r9 = v5928;

    // 0x1409b50c6: add r14, rcx
    r14 = v8097;

    // 0x1409b50c9: add rax, r14
    rax = v8083;

    // 0x1409b50d4: add r14, rax
    r14 = v8131;

    // 0x1409b50e9: mov r8, qword ptr [rbp - 0x20]
    r8 = v5131;

    // 0x1409b50f0: add rax, qword ptr [rbp - 0x178]
    rax = t271;

    // 0x1409b50f7: mov ecx, dword ptr [rbp - 0xac]
    rcx = t272;

    // 0x1409b5100: mov ebx, dword ptr [rbp - 0x80]
    rbx = t273;

    // 0x1409b5103: and ebx, dword ptr [rbp - 0xb0]
    rbx = t274;

    // 0x1409b5118: add rcx, qword ptr [rbp - 0x140]
    rcx = t275;

    // 0x1409b511f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3007;

    // 0x1409b512c: mov edx, ecx
    rdx = t276;

    // 0x1409b512e: sub edx, eax
    rdx = t277;

    // 0x1409b5133: add edx, eax
    rdx = t278;

    // 0x1409b513e: sub edi, edx
    rdi = t279;

    // 0x1409b5143: add edi, edx
    rdi = t278;

    // 0x1409b514d: shr rax, 0x20
    rax = t280;

    // 0x1409b5151: shr rcx, 0x20
    rcx = t281;

    // 0x1409b5155: sub ecx, eax
    rcx = t282;

    // 0x1409b515a: add ecx, eax
    rcx = t283;

    // 0x1409b5161: sub eax, ecx
    rax = t284;

    // 0x1409b5166: add eax, ecx
    rax = t283;

    // 0x1409b51a1: mov rax, qword ptr [rbp - 0x90]
    rax = v5306;

    // 0x1409b51a8: imul rdx, rax
    rdx = t285;

    // 0x1409b51b6: add rcx, rdx
    rcx = t286;

    // 0x1409b51bd: sub rdx, rcx
    rdx = v8406;

    // 0x1409b51ca: add rsi, rdx
    rsi = t287;

    // 0x1409b51db: imul rax, rdi
    rax = t288;

    // 0x1409b51df: sub rdx, rsi
    rdx = v8424;

    // 0x1409b51e2: add rdi, rdx
    rdi = t289;

    // 0x1409b51ed: sub rdx, rdi
    rdx = v8452;

    // 0x1409b51fa: add r8, rdx
    r8 = t290;

    // 0x1409b5201: sub rdx, r8
    rdx = v8472;

    // 0x1409b520e: add r9, rdx
    r9 = t291;

    // 0x1409b5215: add rax, qword ptr [rbp - 0xd8]
    rax = t292;

    // 0x1409b521c: add rax, rcx
    rax = v8516;

    // 0x1409b521f: add rax, rsi
    rax = v8524;

    // 0x1409b5222: add rax, rdi
    rax = v8532;

    // 0x1409b5225: add rax, r8
    rax = v8540;

    // 0x1409b5232: add rcx, r9
    rcx = v8556;

    // 0x1409b5235: add rax, qword ptr [r12]
    rax = t293;

    // 0x1409b5239: add rcx, rax
    rcx = t294;

    // 0x1409b5243: pop rbp
    rbp = v2057;

    // 0x14046aeec: mov rsp, r12
    rsp = v7888;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6715;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7016;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7794;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7110;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7818;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7399;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7622;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7722;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7927;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8018;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8053;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8151;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046aefc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x1403fdb17: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14021f16d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14021f17e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409b3f7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409b3fa8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb4f8ed36ee870f89;

    // 0x1409b3fab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1409b3fbb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb4f8ed36ee870f8a;

    // 0x1409b3fc1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2834;

    // 0x1409b3fd1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeeb63e731c74b5fe;

    // 0x1409b3fd8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x1409b3fee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeeb63e731c74b5fd;

    // 0x1409b4027: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2946;

    // 0x1409b4035: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x91d064a6ddfbce3b;

    // 0x1409b4048: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x91d064a6ddfbce3c;

    // 0x1409b4050: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = v2994;

    // 0x1409b40de: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v3019;

    // 0x1409b4104: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t393;
    *(uint8_t*)0x7fff001fee06 = t394;
    *(uint8_t*)0x7fff001fee05 = t395;
    *(uint8_t*)0x7fff001fee04 = t396;
    *(uint8_t*)0x7fff001fee03 = t397;
    *(uint8_t*)0x7fff001fee02 = t398;
    *(uint8_t*)0x7fff001fee01 = t399;
    *(uint64_t*)0x7fff001fee00 = v3117;

    // 0x1409b415b: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0xb4;

    // 0x1409b416d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3322;

    // 0x1409b417d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3356;

    // 0x1409b41c6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2877;

    // 0x1409b41d3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3444;

    // 0x1409b4201: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3502;

    // 0x1409b423d: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3007;

    // 0x1409b4251: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3530;

    // 0x1409b4258: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3607;

    // 0x1409b4276: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x58;
    *(uint8_t*)0x7fff001fed7e = 0x31;
    *(uint8_t*)0x7fff001fed7d = 0x4b;
    *(uint8_t*)0x7fff001fed7c = 0x53;
    *(uint8_t*)0x7fff001fed7b = 0x67;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0xe0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1409b42d7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0xcd;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint64_t*)0x7fff001fedb0 = v3762;

    // 0x1409b42e1: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3781;

    // 0x1409b42f0: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3796;

    // 0x1409b431e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3847;

    // 0x1409b435b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1409b438f: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b4395: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1409b439a: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b43a2: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1409b43c6: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x13d63e;

    // 0x1409b43f7: cmp qword ptr [rbp - 0x58], r8
    *(bytes<0>*)<sym> = v3847;

    // 0x1409b4419: cmp rcx, r8
    *(bytes<0>*)<sym> = v3902;

    // 0x1409b4426: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b442e: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b4457: cmp dword ptr [rbp - 0x50], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44a7: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44b5: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44d3: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44de: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b451c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xb4;
    *(uint8_t*)0x7fff001fecd6 = 0x73;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0x7a;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xc8;
    *(uint8_t*)0x7fff001fecd1 = 0xba;
    *(uint64_t*)0x7fff001fecd0 = v4592;

    // 0x1409b4682: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5004;

    // 0x1409b468c: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t400;
    *(uint8_t*)0x7fff001fecbe = t401;
    *(uint8_t*)0x7fff001fecbd = t402;
    *(uint8_t*)0x7fff001fecbc = t403;
    *(uint8_t*)0x7fff001fecbb = t404;
    *(uint8_t*)0x7fff001fecba = t405;
    *(uint8_t*)0x7fff001fecb9 = t406;
    *(uint64_t*)0x7fff001fecb8 = v5019;

    // 0x1409b46e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x1409b46e8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x7d;
    *(uint8_t*)0x7fff001fee16 = 0xd6;
    *(uint8_t*)0x7fff001fee15 = 0x5d;
    *(uint8_t*)0x7fff001fee14 = 0x7b;
    *(uint8_t*)0x7fff001fee13 = 0xf4;
    *(uint8_t*)0x7fff001fee12 = 0x58;
    *(uint8_t*)0x7fff001fee11 = 0xdc;
    *(uint64_t*)0x7fff001fee10 = v5131;

    // 0x1409b46f1: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v5144;

    // 0x1409b46fd: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t415;
    *(uint8_t*)0x7fff001fecfe = t416;
    *(uint8_t*)0x7fff001fecfd = t417;
    *(uint8_t*)0x7fff001fecfc = t418;
    *(uint8_t*)0x7fff001fecfb = t419;
    *(uint8_t*)0x7fff001fecfa = t420;
    *(uint8_t*)0x7fff001fecf9 = t421;
    *(uint64_t*)0x7fff001fecf8 = v5157;

    // 0x1409b470c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v5170;

    // 0x1409b4718: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t429;
    *(uint8_t*)0x7fff001fece6 = t430;
    *(uint8_t*)0x7fff001fece5 = t431;
    *(uint8_t*)0x7fff001fece4 = t432;
    *(uint8_t*)0x7fff001fece3 = t433;
    *(uint8_t*)0x7fff001fece2 = t434;
    *(uint8_t*)0x7fff001fece1 = t435;
    *(uint64_t*)0x7fff001fece0 = v5183;

    // 0x1409b4727: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v5196;

    // 0x1409b4733: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t443;
    *(uint8_t*)0x7fff001fecde = t444;
    *(uint8_t*)0x7fff001fecdd = t445;
    *(uint8_t*)0x7fff001fecdc = t446;
    *(uint8_t*)0x7fff001fecdb = t447;
    *(uint8_t*)0x7fff001fecda = t448;
    *(uint8_t*)0x7fff001fecd9 = t449;
    *(uint64_t*)0x7fff001fecd8 = v5209;

    // 0x1409b4742: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v5222;

    // 0x1409b4756: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t457;
    *(uint8_t*)0x7fff001fecc6 = t458;
    *(uint8_t*)0x7fff001fecc5 = t459;
    *(uint8_t*)0x7fff001fecc4 = t460;
    *(uint8_t*)0x7fff001fecc3 = t461;
    *(uint8_t*)0x7fff001fecc2 = t462;
    *(uint8_t*)0x7fff001fecc1 = t463;
    *(uint64_t*)0x7fff001fecc0 = v5237;

    // 0x1409b476f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5254;

    // 0x1409b478b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5271;

    // 0x1409b47a4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5288;

    // 0x1409b47b3: and ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x1409b47b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t465;
    *(uint8_t*)0x7fff001feda6 = t466;
    *(uint8_t*)0x7fff001feda5 = t467;
    *(uint8_t*)0x7fff001feda4 = t468;
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint64_t*)0x7fff001feda0 = v5306;

    // 0x1409b484c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t472;
    *(uint8_t*)0x7fff001fed2e = t473;
    *(uint8_t*)0x7fff001fed2d = t474;
    *(uint8_t*)0x7fff001fed2c = t475;
    *(uint8_t*)0x7fff001fed2b = t476;
    *(uint8_t*)0x7fff001fed2a = t477;
    *(uint8_t*)0x7fff001fed29 = t478;
    *(uint64_t*)0x7fff001fed28 = v5477;

    // 0x1409b486a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t479;
    *(uint8_t*)0x7fff001fed26 = t480;
    *(uint8_t*)0x7fff001fed25 = t481;
    *(uint8_t*)0x7fff001fed24 = t482;
    *(uint8_t*)0x7fff001fed23 = t483;
    *(uint8_t*)0x7fff001fed22 = t484;
    *(uint8_t*)0x7fff001fed21 = t485;
    *(uint64_t*)0x7fff001fed20 = v5515;

    // 0x1409b487d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5541;

    // 0x1409b48a6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v5235;

    // 0x1409b48d3: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001fed8f = t493;
    *(uint8_t*)0x7fff001fed8e = t494;
    *(uint8_t*)0x7fff001fed8d = t495;
    *(uint8_t*)0x7fff001fed8c = t496;
    *(uint8_t*)0x7fff001fed8b = t497;
    *(uint8_t*)0x7fff001fed8a = t498;
    *(uint8_t*)0x7fff001fed89 = t499;
    *(uint64_t*)0x7fff001fed88 = v4746;

    // 0x1409b48f4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t500;
    *(uint8_t*)0x7fff001fed36 = t501;
    *(uint8_t*)0x7fff001fed35 = t502;
    *(uint8_t*)0x7fff001fed34 = t503;
    *(uint8_t*)0x7fff001fed33 = t504;
    *(uint8_t*)0x7fff001fed32 = t505;
    *(uint8_t*)0x7fff001fed31 = t506;
    *(uint64_t*)0x7fff001fed30 = v5682;

    // 0x1409b49bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5928;

    // 0x1409b49d6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t507;
    *(uint8_t*)0x7fff001fed06 = t508;
    *(uint8_t*)0x7fff001fed05 = t509;
    *(uint8_t*)0x7fff001fed04 = t510;
    *(uint8_t*)0x7fff001fed03 = t511;
    *(uint8_t*)0x7fff001fed02 = t512;
    *(uint8_t*)0x7fff001fed01 = t513;
    *(uint64_t*)0x7fff001fed00 = v5961;

    // 0x1409b49e0: mov r11d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1409b49e3: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t515;
    *(uint32_t*)0x7fff001fed80 = t514;

    // 0x1409b4a1c: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4700;

    // 0x1409b4a3e: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t516;
    *(uint8_t*)0x7fff001fed16 = t517;
    *(uint8_t*)0x7fff001fed15 = t518;
    *(uint8_t*)0x7fff001fed14 = t519;
    *(uint8_t*)0x7fff001fed13 = t520;
    *(uint8_t*)0x7fff001fed12 = t521;
    *(uint8_t*)0x7fff001fed11 = t522;
    *(uint64_t*)0x7fff001fed10 = v6082;

    // 0x1409b4a48: mov ebx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1409b4a4a: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t524;
    *(uint32_t*)0x7fff001fed84 = t523;

    // 0x1409b4a8c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t525;
    *(uint8_t*)0x7fff001fed1e = t526;
    *(uint8_t*)0x7fff001fed1d = t527;
    *(uint8_t*)0x7fff001fed1c = t528;
    *(uint8_t*)0x7fff001fed1b = t529;
    *(uint8_t*)0x7fff001fed1a = t530;
    *(uint8_t*)0x7fff001fed19 = t531;
    *(uint64_t*)0x7fff001fed18 = v6172;

    // 0x1409b4a9d: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t532;

    // 0x1409b4aa3: and ecx, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x1409b4ada: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t534;
    *(uint8_t*)0x7fff001fecf6 = t535;
    *(uint8_t*)0x7fff001fecf5 = t536;
    *(uint8_t*)0x7fff001fecf4 = t537;
    *(uint8_t*)0x7fff001fecf3 = t538;
    *(uint8_t*)0x7fff001fecf2 = t539;
    *(uint8_t*)0x7fff001fecf1 = t540;
    *(uint64_t*)0x7fff001fecf0 = v6271;

    // 0x1409b4b5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6434;

    // 0x1409b4ba8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t541;
    *(uint8_t*)0x7fff001fed4e = t542;
    *(uint8_t*)0x7fff001fed4d = t543;
    *(uint8_t*)0x7fff001fed4c = t544;
    *(uint8_t*)0x7fff001fed4b = t545;
    *(uint8_t*)0x7fff001fed4a = t546;
    *(uint8_t*)0x7fff001fed49 = t547;
    *(uint64_t*)0x7fff001fed48 = v6533;

    // 0x1409b4bb3: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t493;
    *(uint8_t*)0x7fff001fed46 = t494;
    *(uint8_t*)0x7fff001fed45 = t495;
    *(uint8_t*)0x7fff001fed44 = t496;
    *(uint8_t*)0x7fff001fed43 = t497;
    *(uint8_t*)0x7fff001fed42 = t498;
    *(uint8_t*)0x7fff001fed41 = t499;
    *(uint64_t*)0x7fff001fed40 = v4746;

    // 0x1409b4bc4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6552;

    // 0x1409b4bd7: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v6597;

    // 0x1409b4c5d: and edi, 0x1bd69a
    *(bytes<0>*)<sym> = t555;

    // 0x1409b4c69: cmp rcx, rdx
    *(bytes<0>*)<sym> = t556;

    // 0x1409b4c70: or r8d, edi
    *(bytes<0>*)<sym> = t557;

    // 0x1409b4c73: cmp rdx, rsi
    *(bytes<0>*)<sym> = t558;

    // 0x1409b4c76: adc eax, 0
    *(bytes<0>*)<sym> = t559;

    // 0x1409b4c79: sub eax, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x1409b4c7c: add eax, 0xdeb4d
    *(bytes<0>*)<sym> = t561;

    // 0x1409b4ccc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6713;

    // 0x1409b4cd3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6253;

    // 0x1409b4cdd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6986;

    // 0x1409b4cf1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7026;

    // 0x1409b4d77: movzx r11d, byte ptr [rdi + rsi]
    *(bytes<0>*)<sym> = t562;

    // 0x1409b4d86: movzx ecx, r8b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1409b4d94: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t565;
    *(uint8_t*)0x7fff001fed9e = t566;
    *(uint8_t*)0x7fff001fed9d = t567;
    *(uint8_t*)0x7fff001fed9c = t568;
    *(uint8_t*)0x7fff001fed9b = t569;
    *(uint8_t*)0x7fff001fed9a = t570;
    *(uint8_t*)0x7fff001fed99 = t571;
    *(uint64_t*)0x7fff001fed98 = v7189;

    // 0x1409b4da2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t572;
    *(uint8_t*)0x7fff001fee1e = t573;
    *(uint8_t*)0x7fff001fee1d = t574;
    *(uint8_t*)0x7fff001fee1c = t575;
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint64_t*)0x7fff001fee18 = v7211;

    // 0x1409b4dbf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7242;

    // 0x1409b4f36: cmp r11, rax
    *(bytes<0>*)<sym> = t579;

    // 0x1409b4f39: adc ecx, 0
    *(bytes<0>*)<sym> = t580;

    // 0x1409b4f98: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t581;
    *(uint8_t*)0x7fff001fee46 = t582;
    *(uint8_t*)0x7fff001fee45 = t583;
    *(uint8_t*)0x7fff001fee44 = t584;
    *(uint8_t*)0x7fff001fee43 = t585;
    *(uint8_t*)0x7fff001fee42 = t586;
    *(uint8_t*)0x7fff001fee41 = t587;
    *(uint64_t*)0x7fff001fee40 = v7759;

    // 0x1409b4f9b: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t588;
    *(uint8_t*)0x7fff001fee4e = t589;
    *(uint8_t*)0x7fff001fee4d = t590;
    *(uint8_t*)0x7fff001fee4c = t591;
    *(uint8_t*)0x7fff001fee4b = t592;
    *(uint8_t*)0x7fff001fee4a = t593;
    *(uint8_t*)0x7fff001fee49 = t594;
    *(uint64_t*)0x7fff001fee48 = v6715;

    // 0x1409b4f9f: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t595;
    *(uint8_t*)0x7fff001fee76 = t596;
    *(uint8_t*)0x7fff001fee75 = t597;
    *(uint8_t*)0x7fff001fee74 = t598;
    *(uint8_t*)0x7fff001fee73 = t599;
    *(uint8_t*)0x7fff001fee72 = t600;
    *(uint8_t*)0x7fff001fee71 = t601;
    *(uint64_t*)0x7fff001fee70 = v7016;

    // 0x1409b4faa: mov qword ptr [rax + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7794;

    // 0x1409b4fae: mov qword ptr [rax + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t602;
    *(uint8_t*)0x7fff001fee96 = t603;
    *(uint8_t*)0x7fff001fee95 = t604;
    *(uint8_t*)0x7fff001fee94 = t605;
    *(uint8_t*)0x7fff001fee93 = t606;
    *(uint8_t*)0x7fff001fee92 = t607;
    *(uint8_t*)0x7fff001fee91 = t608;
    *(uint64_t*)0x7fff001fee90 = v7110;

    // 0x1409b4fb6: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t609;
    *(uint8_t*)0x7fff001feece = t610;
    *(uint8_t*)0x7fff001feecd = t611;
    *(uint8_t*)0x7fff001feecc = t612;
    *(uint8_t*)0x7fff001feecb = t613;
    *(uint8_t*)0x7fff001feeca = t614;
    *(uint8_t*)0x7fff001feec9 = t615;
    *(uint64_t*)0x7fff001feec8 = v7818;

    // 0x1409b4fc1: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7831;

    // 0x1409b4fc8: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t616;
    *(uint8_t*)0x7fff001fef2e = t617;
    *(uint8_t*)0x7fff001fef2d = t618;
    *(uint8_t*)0x7fff001fef2c = t619;
    *(uint8_t*)0x7fff001fef2b = t620;
    *(uint8_t*)0x7fff001fef2a = t621;
    *(uint8_t*)0x7fff001fef29 = t622;
    *(uint64_t*)0x7fff001fef28 = v7399;

    // 0x1409b4fcf: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7550;

    // 0x1409b4fd6: mov qword ptr [rax + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t623;
    *(uint8_t*)0x7fff001fef3e = t624;
    *(uint8_t*)0x7fff001fef3d = t625;
    *(uint8_t*)0x7fff001fef3c = t626;
    *(uint8_t*)0x7fff001fef3b = t627;
    *(uint8_t*)0x7fff001fef3a = t628;
    *(uint8_t*)0x7fff001fef39 = t629;
    *(uint64_t*)0x7fff001fef38 = v7622;

    // 0x1409b4fdd: mov qword ptr [rax + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v7722;

    // 0x1409b4fee: movzx eax, al
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x1409b500f: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
    *(uint64_t*)0x7fff001fef60 = v7927;

    // 0x1409b506b: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v8018;

    // 0x1409b508f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v8053;

    // 0x1409b50d7: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v8151;

    // 0x1409b50f7: mov ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t523;

    // 0x1409b5100: mov ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t532;

    // 0x1409b5103: and ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t667;

    // 0x1409b512c: mov edx, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1409b512e: sub edx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x1409b5133: add edx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x1409b513e: sub edi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1409b5145: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t672;
    *(uint8_t*)0x7fff001fefda = t673;
    *(uint8_t*)0x7fff001fefd9 = t674;
    *(uint32_t*)0x7fff001fefd8 = v8261;

    // 0x1409b5155: sub ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x1409b515a: add ecx, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1409b5161: sub eax, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x1409b5168: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint32_t*)0x7fff001fefdc = v8329;

    // 0x1409b517a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf8;
    *(uint8_t*)0x7fff001fefe6 = 0x35;
    *(uint8_t*)0x7fff001fefe5 = 0x49;
    *(uint8_t*)0x7fff001fefe4 = 0xa3;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x59;
    *(uint8_t*)0x7fff001fefe1 = 0xe;
    *(uint64_t*)0x7fff001fefe0 = v8368;

    // 0x1409b518f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xf8;
    *(uint8_t*)0x7fff001fefee = 0x29;
    *(uint8_t*)0x7fff001fefed = 0xa;
    *(uint8_t*)0x7fff001fefec = 0xa3;
    *(uint8_t*)0x7fff001fefeb = 0x8d;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xf4;
    *(uint64_t*)0x7fff001fefe8 = v8383;

    // 0x14046aeef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14046aef4;

    // 0x14046aefc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14046af00;

    // 0xb473ee7ac7c8d08d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xda;
```
