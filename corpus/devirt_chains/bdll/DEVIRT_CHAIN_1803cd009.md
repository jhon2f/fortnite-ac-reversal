# Devirtualized pseudocode — chain bdll_1803cd009

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd009` |
| seed | `0x393c69ca5906a0ba` |
| insns_emulated | `3839` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd738` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 6665 |
| stmts after lifting | 2620 |
| constant-only writes before fold | 1268 |
| constant-only writes after fold  | 1268 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 660 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd73a
```

## CSE common sub-expressions

```
    t1 = (v2821 - v2819)
    t2 = (v2833 + v2823)
    t3 = (v2859 + v2840)
    t4 = (v2886 + v2823)
    t5 = (v2901 + v2893)
    t6 = (v2928 + v2823)
    t7 = (v2943 + v2935)
    t8 = zext<?>(v3017)
    t9 = zext<?>(v3022)
   t10 = (v3030 >> 0x19)
   t11 = concat(0x0, ((v3059 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3067)
   t13 = (v3076 << 0x19)
   t14 = (v3023 | v3078)
   t15 = (v3092 >> 0x32)
   t16 = concat(0x0, ((v3126 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3130)
   t18 = zext<?>(v3138)
   t19 = (v3139 << 0x32)
   t20 = (v3085 & v3154)
   t21 = (v3156 | v3147)
   t22 = (v3220 - v3163)
   t23 = (v3212 + v3222)
   t24 = (v3296 + v3222)
   t25 = (v3319 - v3253)
   t26 = (v3360 + v3352)
   t27 = (v3513 + v2794)
   t28 = (v3528 - v3520)
   t29 = (v3538 + v3530)
   t30 = (v3568 + v3520)
   t31 = (v3593 + v3600)
   t32 = (v3610 + v3602)
   t33 = (v3761 + v3600)
   t34 = (v3786 + v3776)
   t35 = (0x10 + v3798)
   t36 = (v3802 & v3800)
   t37 = (v3845 >> 0x27)
   t38 = zext<?>(v3862)
   t39 = (v3863 << 0x27)
   t40 = (v3871 | v3804)
   t41 = (v3669 - v3878)
   t42 = (v3692 - (v3798 + zext<?>(v3887)))
   t43 = (v3798 + zext<?>(v3946))
   t44 = (v3984 + v3600)
   t45 = (v4001 ^ v3999)
   t46 = (v4003 * v3999)
   t47 = (v4014 >> 0x3c)
   t48 = (v4032 >> 0x20)
   t49 = zext<?>(v4043)
   t50 = (v4036 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t51 = (v4053 + v3991)
   t52 = (v4046 ^ v4010)
   t53 = (v4065 * v3999)
   t54 = (v4076 ^ v4078)
   t55 = (v4080 * v4078)
   t56 = (v4091 >> 0x3c)
   t57 = (v4100 >> 0x20)
   t58 = zext<?>(v4111)
   t59 = (v4104 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t60 = (v4114 ^ v4087)
   t61 = (v4121 * v4078)
   t62 = (v4072 ^ v4128)
   t63 = (v4139 + v4132)
   t64 = (v4149 ^ v4151)
   t65 = (v4153 * v4151)
   t66 = (v4164 >> 0x3c)
   t67 = (v4173 >> 0x20)
   t68 = zext<?>(v4184)
   t69 = (v4177 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t70 = (v4187 ^ v4160)
   t71 = (v4194 * v4151)
   t72 = (v4201 ^ v4128)
   t73 = (v4212 ^ v4205)
   t74 = (v4221 ^ v4236)
   t75 = (v4238 * v4236)
   t76 = (v4249 >> 0x3c)
   t77 = (v4258 >> 0x20)
   t78 = zext<?>(v4269)
   t79 = (v4262 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t80 = (v4272 ^ v4245)
   t81 = (v4279 * v4236)
   t82 = (v4286 ^ v4128)
   t83 = (v4297 ^ v4290)
   t84 = (v4299 | v4214)
   t85 = concat(0x0, ((v4333 == 1) ? 0x1 : 0x0))
   t86 = (v4337 ^ v4339)
   t87 = (v4341 * v4339)
   t88 = (v4352 >> 0x3c)
   t89 = (v4361 >> 0x20)
   t90 = zext<?>(v4372)
   t91 = (v4365 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t92 = (v4375 ^ v4348)
   t93 = (v4382 * v4339)
   t94 = (v4389 ^ v4128)
   t95 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4484)
   t97 = (v4141 * v4492)
   t98 = (v4673 - v4658)
   t99 = (v4902 - v4894)
  t100 = (v4912 + v4904)
  t101 = (v4932 ^ v4928)
  t102 = (v4934 * v4928)
  t103 = (v4945 >> 0x3c)
  t104 = (v4971 >> 0x24)
  t105 = zext<?>(v4982)
  t106 = (v4975 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
  t107 = (v5013 ^ v5011)
  t108 = (v5017 * v5011)
  t109 = (v5028 >> 0x3c)
  t110 = (v5037 >> 0x24)
  t111 = zext<?>(v5048)
  t112 = (v5041 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t113 = (v4985 ^ v4941)
  t114 = (v5058 * v4928)
  t115 = (v5051 ^ v5024)
  t116 = (v5069 * v5011)
  t117 = (v5115 - v4992)
  t118 = (v5065 ^ v5076)
  t119 = concat(0x0, ((v5168 == 1) ? 0x1 : 0x0))
  t120 = (v5184 ^ v5180)
  t121 = (v5186 * v5180)
  t122 = (v5197 >> 0x3c)
  t123 = (v5206 >> 0x24)
  t124 = zext<?>(v5217)
  t125 = (v5210 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t126 = (v5220 ^ v5193)
  t127 = (v5227 * v5180)
  t128 = (v5234 ^ v5076)
  t129 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
  t130 = (v5447 ^ v5445)
  t131 = (v5449 * v5445)
  t132 = (v5460 >> 0x3c)
  t133 = (v5469 >> 0x24)
  t134 = zext<?>(v5480)
  t135 = (v5473 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
  t136 = (v5483 ^ v5456)
  t137 = (v5522 * v5445)
  t138 = zext<?>(v5533)
  t139 = concat(extract<63:8>(v5534), (((v5168 == 1) ? 0x1 : 0x0) & ((v5260 == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v5534), 0x0)
  t141 = (v5529 ^ v5076)
  t142 = concat(0x0, ((v5572 == 1) ? 0x1 : 0x0))
  t143 = (v5182 ^ v5587)
  t144 = (v5589 * v5587)
  t145 = (v5600 >> 0x3c)
  t146 = (v5609 >> 0x24)
  t147 = zext<?>(v5620)
  t148 = (v5613 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t149 = (v5623 ^ v5596)
  t150 = (v5630 * v5587)
  t151 = (v5637 ^ v5076)
  t152 = (v5659 - v4992)
  t153 = (v5744 + v5671)
  t154 = (v5954 - v5946)
  t155 = (v6149 - v4992)
  t156 = (v6199 + v6191)
  t157 = (v5946 + v5270)
  t158 = (v6225 + v6217)
  t159 = (v6282 - v6284)
  t160 = (v6286 + v6273)
  t161 = (v6302 - v6284)
  t162 = (v6312 * v6304)
  t163 = (v6294 - v6314)
  t164 = (v6326 + v6318)
  t165 = (v6357 - v6340)
  t166 = (v6359 - v6284)
  t167 = (v6367 + v6350)
  t168 = (v6383 - v6340)
  t169 = (v6397 + v6284)
  t170 = -(v6397)
  t171 = (v6463 + v6455)
  t172 = zext<?>(v6503)
  t173 = zext<?>(v6508)
  t174 = zext<?>(v6529)
  t175 = concat(0x0, ((v6539 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6558)
  t177 = zext<?>(v6569)
  t178 = zext<?>(v6577)
  t179 = zext<?>(v6587)
  t180 = zext<?>(v6595)
  t181 = zext<?>(v6603)
  t182 = zext<?>(v6611)
  t183 = zext<?>(v6618)
  t184 = zext<?>(v6626)
  t185 = zext<?>(v6631)
  t186 = zext<?>(v6640)
  t187 = zext<?>(v6645)
  t188 = zext<?>(v6653)
  t189 = zext<?>(v6666)
  t190 = zext<?>(v6674)
  t191 = zext<?>(v6682)
  t192 = zext<?>(v6690)
  t193 = zext<?>(v6700)
  t194 = zext<?>(v6708)
  t195 = zext<?>(v6716)
  t196 = zext<?>(v6736)
  t197 = concat(0x0, (((~(v6730) & ~(v6734)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6741)
  t199 = zext<?>(v6750)
  t200 = zext<?>(v6759)
  t201 = zext<?>(v6776)
  t202 = zext<?>(v6787)
  t203 = zext<?>(v6795)
  t204 = zext<?>(v6807)
  t205 = zext<?>(v6817)
  t206 = zext<?>(v6830)
  t207 = zext<?>(v6838)
  t208 = zext<?>(v6847)
  t209 = zext<?>(v6858)
  t210 = zext<?>(v6868)
  t211 = zext<?>(v6876)
  t212 = zext<?>(v6885)
  t213 = zext<?>(v6888)
  t214 = zext<?>(v6897)
  t215 = zext<?>(v6902)
  t216 = zext<?>(v6910)
  t217 = zext<?>(v6918)
  t218 = concat(0x0, (((~(v6935) & ~(v6939)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((v6952 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7004)
  t221 = zext<?>(v7007)
  t222 = zext<?>(v7010)
  t223 = concat(0x0, (((~(v6969) & ~(v6973)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7038)
  t225 = zext<?>(v7041)
  t226 = zext<?>(v7058)
  t227 = zext<?>(v7063)
  t228 = (v7087 << 0x19)
  t229 = (v6911 | v7089)
  t230 = zext<?>(v7103)
  t231 = zext<?>(v7111)
  t232 = zext<?>(v7119)
  t233 = concat(0x0, ((v7140 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7144)
  t235 = concat(0x0, (((~(v7161) & ~(v7165)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7176)
  t237 = zext<?>(v7179)
  t238 = concat(0x0, ((v7186 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7190)
  t240 = zext<?>(v7198)
  t241 = concat(extract<63:16>(v7199), (extract<15:0>(v7198) + zext<?>(v7208)))
  t242 = concat(extract<63:16>(v7145), (extract<15:0>(v7144) + zext<?>(v7224)))
  t243 = zext<?>(v7264)
  t244 = (v7265 << 0x32)
  t245 = (v7096 & v7280)
  t246 = (v7282 | v7273)
  t247 = (v7296 - v7289)
  t248 = (v7306 * v7308)
  t249 = (v7289 + v7310)
  t250 = (v7322 - v7314)
  t251 = (v7298 - v7342)
  t252 = (v7368 - v7314)
  t253 = (v7407 + v7399)
  t254 = (v7487 << 0x19)
  t255 = concat(0x0, ((v7508 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7512)
  t257 = zext<?>(v7520)
  t258 = (v7489 + v7529)
  t259 = (v7531 & v7539)
  t260 = (v7521 << 0x32)
  t261 = (v7541 | v7548)
  t262 = (v7585 - v7555)
  t263 = (v7597 * v7587)
  t264 = (v7606 + v7555)
  t265 = concat(extract<63:8>(v7587), ((v5572 == 0) ? 0x1 : 0x0))
  t266 = concat(extract<63:8>(v7587), (((v5572 == 0) ? 0x1 : 0x0) | ((v5260 == 0) ? 0x1 : 0x0)))
  t267 = concat(extract<63:8>(v7555), 0x1)
  t268 = concat(extract<63:8>(v7610), ((v5168 == 0) ? 0x1 : 0x0))
  t269 = concat(extract<63:8>(v7610), (((v5168 == 0) ? 0x1 : 0x0) | 0x1))
  t270 = concat(extract<63:8>(v7587), ((((v5572 == 0) ? 0x1 : 0x0) | ((v5260 == 0) ? 0x1 : 0x0)) | (((v5168 == 0) ? 0x1 : 0x0) | 0x1)))
  t271 = concat(extract<63:8>(v7610), 0xb2)
  t272 = concat(extract<63:8>(v7610), 0xb3)
  t273 = concat(extract<63:8>(v7610), (0xb3 & ((((v5572 == 0) ? 0x1 : 0x0) | ((v5260 == 0) ? 0x1 : 0x0)) | (((v5168 == 0) ? 0x1 : 0x0) | 0x1))))
  t274 = (v7674 - v7676)
  t275 = zext<?>(v7687)
  t276 = (v7692 * v7678)
  t277 = (v7699 + v7676)
  t278 = -(v7676)
  t279 = -((v7672 + zext<?>(v7715)))
  t280 = (v7723 * v7749)
  t281 = (v7749 * v7713)
  t282 = extract<127:64>((zext<?>(v7749) * zext<?>(v7713)))
  t283 = (v7763 | v7760)
  t284 = (v7762 + v7676)
  t285 = ((v7767 + v7672) + zext<?>(v7776))
  t286 = zext<?>(v7814)
  t287 = zext<?>(v7822)
  t288 = zext<?>(v7847)
  t289 = -(v7848)
  t290 = (v7857 * v7578)
  t291 = (v7869 - v7848)
  t292 = (v7848 + v7865)
  t293 = (v7871 - v7865)
  t294 = (v7895 + v7887)
  t295 = -(zext<?>(v7923))
  t296 = zext<?>(v7941)
  t297 = concat(extract<63:8>(v7942), (((v5572 == 1) ? 0x1 : 0x0) & ((v5168 == 1) ? 0x1 : 0x0)))
  t298 = concat(extract<63:8>(v7942), 0x0)
  t299 = (v8123 - v8121)
  t300 = (v8133 + v8125)
  t301 = (v8228 * v8230)
  t302 = (v8236 * v8230)
  t303 = (v8242 + v8238)
  t304 = (v8264 + v8256)
  t305 = (v8286 + v8278)
  t306 = (v8308 + v8300)
  t307 = (v8330 + v8322)
  t308 = (v8352 + v8344)
  t309 = (v8232 + v2792)
  t310 = (v8422 + v8414)
  t311 = (v8424 + v6250)
  t312 = zext<?>(v8516)
  t313 = (v8633 * v8631)
  t314 = (v8639 >> 0x20)
  t315 = (v8648 >> 0x3c)
  t316 = (v8641 >> (zext<64>(extract<7:0>(v8650)) & 0x3f))
  t317 = (v8657 ^ v8635)
  t318 = (v8664 * v8631)
  t319 = (v8671 ^ v8629)
  t320 = (v8682 * v8675)
  t321 = -(v8684)
  t322 = (v8700 * v8675)
  t323 = -(v8702)
  t324 = (v8718 * v8675)
  t325 = -(v8720)
  t326 = (v8736 * v8675)
  t327 = -(v8738)
  t328 = (v8754 * v8675)
  t329 = (v8760 ^ v8629)
  t330 = (v8762 ^ v8756)
  t331 = (v8776 * v8675)
  t332 = (v8782 - v8778)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2247)
  t390 = extract<55:48>(v2247)
  t391 = extract<47:40>(v2247)
  t392 = extract<39:32>(v2247)
  t393 = extract<31:24>(v2247)
  t394 = extract<23:16>(v2247)
  t395 = extract<15:8>(v2247)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2823)
  t418 = extract<55:48>(v2823)
  t419 = extract<47:40>(v2823)
  t420 = extract<39:32>(v2823)
  t421 = extract<31:24>(v2823)
  t422 = extract<23:16>(v2823)
  t423 = extract<15:8>(v2823)
  t424 = extract<31:0>((0x78 + v2794))
  t425 = (v3017 & 0x1ffffff)
  t426 = extract<63:56>(v3032)
  t427 = extract<55:48>(v3032)
  t428 = extract<47:40>(v3032)
  t429 = extract<39:32>(v3032)
  t430 = extract<31:24>(v3032)
  t431 = extract<23:16>(v3032)
  t432 = extract<15:8>(v3032)
  t433 = (v3022 - 0x78)
  t434 = (extract<31:0>(v3032) + extract<31:0>(v3065))
  t435 = extract<63:56>(v3094)
  t436 = extract<55:48>(v3094)
  t437 = extract<47:40>(v3094)
  t438 = extract<39:32>(v3094)
  t439 = extract<31:24>(v3094)
  t440 = extract<23:16>(v3094)
  t441 = extract<15:8>(v3094)
  t442 = (v3067 & 0x1ffffff)
  t443 = (extract<31:0>(v3128) & extract<31:0>(v3065))
  t444 = (v3130 + extract<31:0>(v3101))
  t445 = extract<63:56>(v3333)
  t446 = extract<55:48>(v3333)
  t447 = extract<47:40>(v3333)
  t448 = extract<39:32>(v3333)
  t449 = extract<31:24>(v3333)
  t450 = extract<23:16>(v3333)
  t451 = extract<15:8>(v3333)
  t452 = extract<63:56>(v3572)
  t453 = extract<55:48>(v3572)
  t454 = extract<47:40>(v3572)
  t455 = extract<39:32>(v3572)
  t456 = extract<31:24>(v3572)
  t457 = extract<23:16>(v3572)
  t458 = extract<15:8>(v3572)
  t459 = (v3804 - 0x10)
  t460 = (extract<31:0>(v3847) + zext<?>(v3856))
  t461 = extract<63:56>(v3878)
  t462 = extract<55:48>(v3878)
  t463 = extract<47:40>(v3878)
  t464 = extract<39:32>(v3878)
  t465 = extract<31:24>(v3878)
  t466 = extract<23:16>(v3878)
  t467 = extract<15:8>(v3878)
  t468 = extract<63:56>(v3798)
  t469 = extract<55:48>(v3798)
  t470 = extract<47:40>(v3798)
  t471 = extract<39:32>(v3798)
  t472 = extract<31:24>(v3798)
  t473 = extract<23:16>(v3798)
  t474 = extract<15:8>(v3798)
  t475 = extract<63:56>(v3944)
  t476 = extract<55:48>(v3944)
  t477 = extract<47:40>(v3944)
  t478 = extract<39:32>(v3944)
  t479 = extract<31:24>(v3944)
  t480 = extract<23:16>(v3944)
  t481 = extract<15:8>(v3944)
  t482 = extract<63:56>(v3963)
  t483 = extract<55:48>(v3963)
  t484 = extract<47:40>(v3963)
  t485 = extract<39:32>(v3963)
  t486 = extract<31:24>(v3963)
  t487 = extract<23:16>(v3963)
  t488 = extract<15:8>(v3963)
  t489 = extract<31:0>(v4016)
  t490 = extract<31:0>(v4093)
  t491 = extract<31:0>(v4166)
  t492 = extract<63:56>(v2794)
  t493 = extract<55:48>(v2794)
  t494 = extract<47:40>(v2794)
  t495 = extract<39:32>(v2794)
  t496 = extract<31:24>(v2794)
  t497 = extract<23:16>(v2794)
  t498 = extract<15:8>(v2794)
  t499 = extract<31:0>(v4251)
  t500 = extract<31:0>(v4354)
  t501 = (v4393 - v4400)
  t502 = (extract<31:0>(v4419) & extract<31:0>(v4335))
  t503 = extract<63:56>(v4485)
  t504 = extract<55:48>(v4485)
  t505 = extract<47:40>(v4485)
  t506 = extract<39:32>(v4485)
  t507 = extract<31:24>(v4484)
  t508 = extract<23:16>(v4484)
  t509 = extract<15:8>(v4484)
  t510 = extract<31:0>(v4947)
  t511 = extract<63:56>(v4992)
  t512 = extract<55:48>(v4992)
  t513 = extract<47:40>(v4992)
  t514 = extract<39:32>(v4992)
  t515 = extract<31:24>(v4992)
  t516 = extract<23:16>(v4992)
  t517 = extract<15:8>(v4992)
  t518 = extract<31:0>(v5030)
  t519 = (v5153 - v5160)
  t520 = ((v5168 == 0) ? 0x1 : 0x0)
  t521 = ((v5168 == 1) ? 0x1 : 0x0)
  t522 = extract<31:0>(v5199)
  t523 = (v5238 - v5245)
  t524 = extract<63:56>(v5283)
  t525 = extract<55:48>(v5283)
  t526 = extract<47:40>(v5283)
  t527 = extract<39:32>(v5283)
  t528 = extract<31:24>(v5283)
  t529 = extract<23:16>(v5283)
  t530 = extract<15:8>(v5283)
  t531 = extract<63:56>(v5298)
  t532 = extract<55:48>(v5298)
  t533 = extract<47:40>(v5298)
  t534 = extract<39:32>(v5298)
  t535 = extract<31:24>(v5298)
  t536 = extract<23:16>(v5298)
  t537 = extract<15:8>(v5298)
  t538 = extract<63:56>(v5311)
  t539 = extract<55:48>(v5311)
  t540 = extract<47:40>(v5311)
  t541 = extract<39:32>(v5311)
  t542 = extract<31:24>(v5311)
  t543 = extract<23:16>(v5311)
  t544 = extract<15:8>(v5311)
  t545 = extract<63:56>(v5324)
  t546 = extract<55:48>(v5324)
  t547 = extract<47:40>(v5324)
  t548 = extract<39:32>(v5324)
  t549 = extract<31:24>(v5324)
  t550 = extract<23:16>(v5324)
  t551 = extract<15:8>(v5324)
  t552 = extract<63:56>(v5337)
  t553 = extract<55:48>(v5337)
  t554 = extract<47:40>(v5337)
  t555 = extract<39:32>(v5337)
  t556 = extract<31:24>(v5337)
  t557 = extract<23:16>(v5337)
  t558 = extract<15:8>(v5337)
  t559 = extract<31:0>(v5324)
  t560 = ((v5260 == 0) ? 0x1 : 0x0)
  t561 = extract<31:0>(v5462)
  t562 = extract<31:0>(v5174)
  t563 = (v5550 - v5557)
  t564 = extract<31:0>(v5574)
  t565 = extract<31:0>(v5602)
  t566 = extract<63:56>(v5641)
  t567 = extract<55:48>(v5641)
  t568 = extract<47:40>(v5641)
  t569 = extract<39:32>(v5641)
  t570 = extract<31:24>(v5641)
  t571 = extract<23:16>(v5641)
  t572 = extract<15:8>(v5641)
  t573 = extract<63:56>(v6250)
  t574 = extract<55:48>(v6250)
  t575 = extract<47:40>(v6250)
  t576 = extract<39:32>(v6250)
  t577 = extract<31:24>(v6250)
  t578 = extract<23:16>(v6250)
  t579 = extract<15:8>(v6250)
  t580 = extract<31:0>((0x70 + v6280))
  t581 = (v6503 & 0x1ffffff)
  t582 = extract<63:56>(v6509)
  t583 = extract<55:48>(v6509)
  t584 = extract<47:40>(v6509)
  t585 = extract<39:32>(v6509)
  t586 = extract<31:24>(v6508)
  t587 = extract<23:16>(v6508)
  t588 = extract<15:8>(v6508)
  t589 = (v6508 >> 0x4)
  t590 = (v6508 - 0x70)
  t591 = extract<31:0>(v6547)
  t592 = (extract<31:0>(v6556) + extract<31:0>(v6547))
  t593 = (v6558 << 0x15)
  t594 = (v6569 | v6529)
  t595 = (v6577 & 0xfff000)
  t596 = (v6577 & 0xfff)
  t597 = (v6587 >> 0xc)
  t598 = (v6603 * 0xc8f)
  t599 = (v6611 << 0xc)
  t600 = (v6595 * 0xc8f)
  t601 = (v6618 + v6626)
  t602 = extract<31:0>((v6596 + (v6596 * 0x2)))
  t603 = (v6640 << 0xc)
  t604 = (v6645 + v6631)
  t605 = (v6631 & 0xffffff)
  t606 = (v6653 & 0xffffff)
  t607 = (v6611 >> 0xc)
  t608 = (v6640 >> 0xc)
  t609 = (v6558 >> 0x3)
  t610 = (v6700 & 0xf)
  t611 = (v6708 * 0xc8f)
  t612 = (v6626 - v6666)
  t613 = extract<31:0>((v6604 + (v6604 * 0x2)))
  t614 = (v6716 + v6736)
  t615 = (v6741 + v6690)
  t616 = (v6750 + v6682)
  t617 = (v6674 - v6666)
  t618 = ((v6759 + extract<31:0>(v6739)) + zext<?>(v6770))
  t619 = (v6776 << 0x18)
  t620 = (v6787 | v6674)
  t621 = (v6795 | 0x3ffc)
  t622 = (v6795 - v6807)
  t623 = (v6795 & 0x1ffffff)
  t624 = (v6795 + 0x3ffc)
  t625 = (0x3ffc + v6817)
  t626 = (v6847 & 0x1ffffff)
  t627 = (v6847 & 0x8000)
  t628 = -(v6868)
  t629 = extract<31:0>((v6818 + v6877))
  t630 = (v6885 + 0xbffc)
  t631 = extract<31:0>((0xbffc + v6818))
  t632 = (v6897 & 0x1ffffff)
  t633 = (v6888 & 0x1ffffff)
  t634 = (v6838 & 0x1ffffff)
  t635 = (v6830 - v6918)
  t636 = (v6902 - 0x8000)
  t637 = (v6858 - v6918)
  t638 = concat(0xffffffffffffffff, v3944)
  t639 = concat(0x0, v3963)
  t640 = concat(v3963, v3944)
  t641 = extract<7:0>(v3963)
  t642 = extract<31:0>(v6941)
  t643 = (v7038 - extract<31:0>(v7013))
  t644 = (v6902 - v6910)
  t645 = extract<31:0>((v7042 + v6958))
  t646 = (v7058 - zext<?>(v7052))
  t647 = extract<63:56>(v7074)
  t648 = extract<55:48>(v7074)
  t649 = extract<47:40>(v7074)
  t650 = extract<39:32>(v7074)
  t651 = extract<31:24>(v7074)
  t652 = extract<23:16>(v7074)
  t653 = extract<15:8>(v7074)
  t654 = (v6776 >> 0x1)
  t655 = (v7103 & 0x7f)
  t656 = (extract<31:0>(v6941) + v7111)
  t657 = (extract<31:0>(v7142) & extract<31:0>(v6958))
  t658 = (v7041 - v7119)
  t659 = extract<31:0>(v7013)
  t660 = (v7176 + v7111)
  t661 = (extract<31:0>(v7188) & extract<31:0>(v7013))
  t662 = (v7190 | extract<31:0>(v7167))
  t663 = (v7058 - v7063)
  t664 = (v7119 - v7111)
  t665 = extract<63:56>(v7232)
  t666 = extract<55:48>(v7232)
  t667 = extract<47:40>(v7232)
  t668 = extract<39:32>(v7232)
  t669 = extract<31:24>(v7232)
  t670 = extract<23:16>(v7232)
  t671 = extract<15:8>(v7232)
  t672 = extract<63:56>(v6495)
  t673 = extract<55:48>(v6495)
  t674 = extract<47:40>(v6495)
  t675 = extract<39:32>(v6495)
  t676 = extract<31:24>(v6495)
  t677 = extract<23:16>(v6495)
  t678 = extract<15:8>(v6495)
  t679 = (extract<31:0>(v7245) - extract<31:0>(v7214))
  t680 = extract<63:56>(v7457)
  t681 = extract<55:48>(v7457)
  t682 = extract<47:40>(v7457)
  t683 = extract<39:32>(v7457)
  t684 = extract<31:24>(v7457)
  t685 = extract<23:16>(v7457)
  t686 = extract<15:8>(v7457)
  t687 = extract<63:56>(v6559)
  t688 = extract<55:48>(v6559)
  t689 = extract<47:40>(v6559)
  t690 = extract<39:32>(v6559)
  t691 = extract<31:24>(v6558)
  t692 = extract<23:16>(v6558)
  t693 = extract<15:8>(v6558)
  t694 = (v6558 & 0x1ffffff)
  t695 = (extract<31:0>(v7510) & extract<31:0>(v6547))
  t696 = (v7512 + extract<31:0>(v3094))
  t697 = extract<63:56>(v7610)
  t698 = extract<55:48>(v7610)
  t699 = extract<47:40>(v7610)
  t700 = extract<39:32>(v7610)
  t701 = extract<31:24>(v7610)
  t702 = extract<23:16>(v7610)
  t703 = extract<15:8>(v7610)
  t704 = (0xb3 & ((((v5572 == 0) ? 0x1 : 0x0) | ((v5260 == 0) ? 0x1 : 0x0)) | (((v5168 == 0) ? 0x1 : 0x0) | 0x1)))
  t705 = zext<?>(v7686)
  t706 = extract<63:56>(v7703)
  t707 = extract<55:48>(v7703)
  t708 = extract<47:40>(v7703)
  t709 = extract<39:32>(v7703)
  t710 = extract<31:24>(v7703)
  t711 = extract<23:16>(v7703)
  t712 = extract<15:8>(v7703)
  t713 = extract<63:56>(v7782)
  t714 = extract<55:48>(v7782)
  t715 = extract<47:40>(v7782)
  t716 = extract<39:32>(v7782)
  t717 = extract<31:24>(v7782)
  t718 = extract<23:16>(v7782)
  t719 = extract<15:8>(v7782)
  t720 = (v6558 << 0x19)
  t721 = (v7814 | v6508)
  t722 = (v7822 >> 0x4)
  t723 = extract<63:56>(v7774)
  t724 = extract<55:48>(v7774)
  t725 = extract<47:40>(v7774)
  t726 = extract<39:32>(v7774)
  t727 = extract<31:24>(v7774)
  t728 = extract<23:16>(v7774)
  t729 = extract<15:8>(v7774)
  t730 = extract<63:56>(v7909)
  t731 = extract<55:48>(v7909)
  t732 = extract<47:40>(v7909)
  t733 = extract<39:32>(v7909)
  t734 = extract<31:24>(v7909)
  t735 = extract<23:16>(v7909)
  t736 = extract<15:8>(v7909)
  t737 = concat(v7802, v7803, v7804, v7805, v7806, v7807, v7808, v7809, v8018, v8019, v8020, v8021, v8022, v8023, v8024, v8025)
  t738 = extract<63:56>(v8490)
  t739 = extract<55:48>(v8490)
  t740 = extract<47:40>(v8490)
  t741 = extract<39:32>(v8490)
  t742 = extract<31:24>(v8490)
  t743 = extract<23:16>(v8490)
  t744 = extract<15:8>(v8490)
  t745 = extract<63:56>(v8494)
  t746 = extract<55:48>(v8494)
  t747 = extract<47:40>(v8494)
  t748 = extract<39:32>(v8494)
  t749 = extract<31:24>(v8494)
  t750 = extract<23:16>(v8494)
  t751 = extract<15:8>(v8494)
  t752 = extract<63:56>(v8510)
  t753 = extract<55:48>(v8510)
  t754 = extract<47:40>(v8510)
  t755 = extract<39:32>(v8510)
  t756 = extract<31:24>(v8510)
  t757 = extract<23:16>(v8510)
  t758 = extract<15:8>(v8510)
  t759 = extract<63:56>(v8468)
  t760 = extract<55:48>(v8468)
  t761 = extract<47:40>(v8468)
  t762 = extract<39:32>(v8468)
  t763 = extract<31:24>(v8468)
  t764 = extract<23:16>(v8468)
  t765 = extract<15:8>(v8468)
  t766 = extract<63:56>(v8502)
  t767 = extract<55:48>(v8502)
  t768 = extract<47:40>(v8502)
  t769 = extract<39:32>(v8502)
  t770 = extract<31:24>(v8502)
  t771 = extract<23:16>(v8502)
  t772 = extract<15:8>(v8502)
  t773 = extract<7:0>(v8778)
  t774 = (0x2 * extract<7:0>(v8778))
  t775 = (0x3 * extract<7:0>(v8778))
  t776 = (0x4 * extract<7:0>(v8778))
  t777 = (0x5 * extract<7:0>(v8778))
  t778 = (0x6 * extract<7:0>(v8778))
  t779 = (0x7 * extract<7:0>(v8778))
  t780 = (0x8 * extract<7:0>(v8778))
  t781 = (0x9 * extract<7:0>(v8778))
  t782 = (0xa * extract<7:0>(v8778))
  t783 = (0xb * extract<7:0>(v8778))
  t784 = (0xc * extract<7:0>(v8778))
  t785 = (0xd * extract<7:0>(v8778))
  t786 = (0xe * extract<7:0>(v8778))
  t787 = (0xf * extract<7:0>(v8778))
  t788 = (0x10 * extract<7:0>(v8778))
  t789 = (0x11 * extract<7:0>(v8778))
  t790 = (0x12 * extract<7:0>(v8778))
  t791 = (0x13 * extract<7:0>(v8778))
  t792 = (0x14 * extract<7:0>(v8778))
  t793 = (0x15 * extract<7:0>(v8778))
  t794 = (0x16 * extract<7:0>(v8778))
  t795 = (0x17 * extract<7:0>(v8778))
  t796 = (0x18 * extract<7:0>(v8778))
  t797 = (0x19 * extract<7:0>(v8778))
  t798 = (0x1a * extract<7:0>(v8778))
  t799 = (0x1b * extract<7:0>(v8778))
  t800 = (0x1c * extract<7:0>(v8778))
  t801 = (0x1d * extract<7:0>(v8778))
  t802 = (0x1e * extract<7:0>(v8778))
  t803 = (0x1f * extract<7:0>(v8778))
  t804 = (0x20 * extract<7:0>(v8778))
  t805 = (0x21 * extract<7:0>(v8778))
  t806 = (0x22 * extract<7:0>(v8778))
  t807 = (0x23 * extract<7:0>(v8778))
  t808 = (0x24 * extract<7:0>(v8778))
  t809 = (0x25 * extract<7:0>(v8778))
  t810 = (0x26 * extract<7:0>(v8778))
  t811 = (0x27 * extract<7:0>(v8778))
  t812 = (0x28 * extract<7:0>(v8778))
  t813 = (0x29 * extract<7:0>(v8778))
  t814 = (0x2a * extract<7:0>(v8778))
  t815 = (0x2b * extract<7:0>(v8778))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18177b6c2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18048939c: mov rbp, rsp
    rbp = v2770;

    // 0x1804893a6: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1804893ab: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x1804893b3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1804893bb: mov r13, r12
    r13 = v2673;

    // 0x1804893d7: mov rax, r15
    rax = v2794;

    // 0x1804893da: sub rax, r12
    rax = t1;

    // 0x1804893ea: add rcx, rax
    rcx = t2;

    // 0x1804893fb: add rsi, rcx
    rsi = t3;

    // 0x180489413: add rcx, rax
    rcx = t4;

    // 0x180489420: add rsi, rcx
    rsi = t5;

    // 0x180489438: add rcx, rax
    rcx = t6;

    // 0x180489445: add rsi, rcx
    rsi = t7;

    // 0x180489478: lea eax, [r15 + 0x78]
    rax = t8;

    // 0x180489481: and eax, ecx
    rax = t9;

    // 0x180489483: mov rdx, r15
    rdx = v2794;

    // 0x180489486: shr rdx, 0x19
    rdx = t10;

    // 0x180489496: setb cl
    rcx = t11;

    // 0x180489499: add edx, ecx
    rdx = t12;

    // 0x18048949b: mov rsi, rdx
    rsi = v3068;

    // 0x18048949e: shl rsi, 0x19
    rsi = t13;

    // 0x1804894a2: or rax, rsi
    rax = t14;

    // 0x1804894a5: mov rsi, r15
    rsi = v2794;

    // 0x1804894a8: shr rsi, 0x32
    rsi = t15;

    // 0x1804894ac: mov rdi, rsi
    rdi = v3094;

    // 0x1804894be: sete sil
    rsi = t16;

    // 0x1804894c2: and esi, ecx
    rsi = t17;

    // 0x1804894c4: add esi, edi
    rsi = t18;

    // 0x1804894c6: shl rsi, 0x32
    rsi = t19;

    // 0x1804894d4: and rax, rcx
    rax = t20;

    // 0x1804894d7: or rax, rsi
    rax = t21;

    // 0x180489517: mov rsi, r15
    rsi = v2794;

    // 0x18048951a: sub rsi, rax
    rsi = t22;

    // 0x18048951d: add rdx, rsi
    rdx = t23;

    // 0x180489528: add rax, rdx
    rax = v3163;

    // 0x18048955d: add r8, rsi
    r8 = t24;

    // 0x180489560: sub r8, rdx
    r8 = v3303;

    // 0x180489563: mov rdx, r12
    rdx = v2819;

    // 0x180489566: sub rdx, rax
    rdx = t25;

    // 0x18048956d: add rax, rdx
    rax = v3253;

    // 0x180489574: sub r8, rdx
    r8 = v3311;

    // 0x180489581: add rdx, r8
    rdx = t26;

    // 0x180489584: mov rdi, rdx
    rdi = v3362;

    // 0x180489594: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2411;

    // 0x1804895d0: sub rsi, r8
    rsi = v3444;

    // 0x1804895e0: add r8, rdx
    r8 = v3374;

    // 0x1804895f4: add rdx, r9
    rdx = v3488;

    // 0x180489608: add rdx, r15
    rdx = t27;

    // 0x18048960b: mov rsi, r12
    rsi = v2819;

    // 0x18048960e: sub rsi, rdx
    rsi = t28;

    // 0x18048961b: add r8, rsi
    r8 = t29;

    // 0x18048962c: imul rcx, r8
    rcx = v3540;

    // 0x180489630: add rcx, rdx
    rcx = t30;

    // 0x180489644: mov r11, qword ptr [rbp - 0x20]
    r11 = v2823;

    // 0x180489648: add rcx, r11
    rcx = t31;

    // 0x180489655: add rdx, rcx
    rdx = t32;

    // 0x180489685: mov rsi, rdx
    rsi = v3661;

    // 0x180489698: mov r8, rcx
    r8 = v3684;

    // 0x1804896b6: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2398;

    // 0x1804896c0: mov rdi, r12
    rdi = v2819;

    // 0x1804896e4: add rcx, r11
    rcx = t33;

    // 0x1804896e7: sub rcx, r9
    rcx = v3768;

    // 0x1804896ea: mov r14, r9
    r14 = v3755;

    // 0x1804896f7: add rdx, rcx
    rdx = t34;

    // 0x1804896fa: mov r12, rdx
    r12 = v3788;

    // 0x1804896fd: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x180489704: lea rcx, [r9 + 0x10]
    rcx = t35;

    // 0x180489712: and rdx, rcx
    rdx = t36;

    // 0x180489715: add r14, rdi
    r14 = v3735;

    // 0x18048972a: mov rcx, r9
    rcx = v3798;

    // 0x18048972d: shr rcx, 0x27
    rcx = t37;

    // 0x180489735: adc ecx, 0
    rcx = t38;

    // 0x180489738: shl rcx, 0x27
    rcx = t39;

    // 0x18048973c: or rcx, rdx
    rcx = t40;

    // 0x18048973f: sub rsi, rcx
    rsi = t41;

    // 0x180489750: sbb r8, r9
    r8 = t42;

    // 0x180489753: mov rdi, rbx
    rdi = v2817;

    // 0x180489765: add rsi, rcx
    rsi = v3878;

    // 0x18048976f: adc r8, r9
    r8 = t43;

    // 0x180489786: add rsi, r11
    rsi = t44;

    // 0x180489793: mov rbx, r15
    rbx = v2794;

    // 0x180489796: xor rbx, r8
    rbx = t45;

    // 0x180489799: imul rbx, r8
    rbx = t46;

    // 0x18048979d: mov rdx, rbx
    rdx = v4010;

    // 0x1804897a0: shr rdx, 0x3c
    rdx = t47;

    // 0x1804897a9: mov r9, rbx
    r9 = v4010;

    // 0x1804897ae: shr r9, cl
    r9 = t48;

    // 0x1804897b1: mov ecx, edx
    rcx = t49;

    // 0x1804897b3: shr r9, cl
    r9 = t50;

    // 0x1804897c0: add rcx, rsi
    rcx = t51;

    // 0x1804897c3: mov r12, rcx
    r12 = v4055;

    // 0x1804897c6: xor r9, rbx
    r9 = t52;

    // 0x1804897c9: imul r9, r8
    r9 = t53;

    // 0x1804897cd: mov rsi, r15
    rsi = v2794;

    // 0x1804897da: xor rsi, rbx
    rsi = t54;

    // 0x1804897dd: imul rsi, rbx
    rsi = t55;

    // 0x1804897e1: mov rdx, rsi
    rdx = v4087;

    // 0x1804897e4: shr rdx, 0x3c
    rdx = t56;

    // 0x1804897e8: mov r8, rsi
    r8 = v4087;

    // 0x1804897ed: shr r8, cl
    r8 = t57;

    // 0x1804897f0: mov ecx, edx
    rcx = t58;

    // 0x1804897f2: shr r8, cl
    r8 = t59;

    // 0x1804897f5: xor r8, rsi
    r8 = t60;

    // 0x1804897f8: imul r8, rbx
    r8 = t61;

    // 0x1804897fc: xor r9, r8
    r9 = t62;

    // 0x180489809: add rsi, r9
    rsi = t63;

    // 0x18048980c: mov r9, r15
    r9 = v2794;

    // 0x180489819: xor r9, rbx
    r9 = t64;

    // 0x18048981c: imul r9, rbx
    r9 = t65;

    // 0x180489820: mov rdx, r9
    rdx = v4160;

    // 0x180489823: shr rdx, 0x3c
    rdx = t66;

    // 0x180489827: mov r14, r9
    r14 = v4160;

    // 0x18048982c: shr r14, cl
    r14 = t67;

    // 0x18048982f: mov ecx, edx
    rcx = t68;

    // 0x180489831: shr r14, cl
    r14 = t69;

    // 0x180489834: xor r14, r9
    r14 = t70;

    // 0x180489837: imul r14, rbx
    r14 = t71;

    // 0x18048983b: xor r14, r8
    r14 = t72;

    // 0x180489848: xor r9, r14
    r9 = t73;

    // 0x18048984b: mov rbx, r15
    rbx = v2794;

    // 0x18048984e: mov r13, r15
    r13 = v2794;

    // 0x18048985f: xor rbx, r14
    rbx = t74;

    // 0x180489862: imul rbx, r14
    rbx = t75;

    // 0x180489866: mov rdx, rbx
    rdx = v4245;

    // 0x180489869: shr rdx, 0x3c
    rdx = t76;

    // 0x18048986d: mov r15, rbx
    r15 = v4245;

    // 0x180489872: shr r15, cl
    r15 = t77;

    // 0x180489875: mov ecx, edx
    rcx = t78;

    // 0x180489877: shr r15, cl
    r15 = t79;

    // 0x18048987a: xor r15, rbx
    r15 = t80;

    // 0x18048987d: imul r15, r14
    r15 = t81;

    // 0x180489881: xor r15, r8
    r15 = t82;

    // 0x18048988e: xor rcx, r15
    rcx = t83;

    // 0x18048989e: or rcx, r9
    rcx = t84;

    // 0x1804898a1: sete bl
    rbx = t85;

    // 0x1804898a4: mov r9, r13
    r9 = v4223;

    // 0x1804898b1: xor r9, r14
    r9 = t86;

    // 0x1804898b4: imul r9, r14
    r9 = t87;

    // 0x1804898b8: mov rdx, r9
    rdx = v4348;

    // 0x1804898bb: shr rdx, 0x3c
    rdx = t88;

    // 0x1804898bf: mov r15, r9
    r15 = v4348;

    // 0x1804898c4: shr r15, cl
    r15 = t89;

    // 0x1804898c7: mov ecx, edx
    rcx = t90;

    // 0x1804898c9: shr r15, cl
    r15 = t91;

    // 0x1804898cc: xor r15, r9
    r15 = t92;

    // 0x1804898cf: imul r15, r14
    r15 = t93;

    // 0x1804898d3: xor r15, r8
    r15 = t94;

    // 0x1804898e5: sete cl
    rcx = t95;

    // 0x1804898e8: mov r15, rcx
    r15 = v4417;

    // 0x1804898f5: mov r13, qword ptr [rbp - 0x90]
    r13 = v3381;

    // 0x1804898fc: mov r14, r13
    r14 = v4423;

    // 0x1804898ff: xor r14, r9
    r14 = v4421;

    // 0x180489906: mov rdx, r14
    rdx = v4434;

    // 0x180489914: mov r8, r14
    r8 = v4434;

    // 0x180489921: and r15d, ebx
    r15 = t96;

    // 0x180489924: mov r12, r15
    r12 = v4485;

    // 0x18048993f: mov rbx, r13
    rbx = v4423;

    // 0x180489942: xor rbx, r9
    rbx = v4516;

    // 0x180489949: mov rdx, rbx
    rdx = v4527;

    // 0x180489950: mov r14, rbx
    r14 = v4527;

    // 0x18048997e: mov r14, r13
    r14 = v4423;

    // 0x180489981: xor r14, r9
    r14 = v4587;

    // 0x180489988: mov rdx, r14
    rdx = v4598;

    // 0x18048998f: mov r15, r14
    r15 = v4598;

    // 0x1804899b3: imul rsi, r12
    rsi = t97;

    // 0x1804899b7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3199;

    // 0x1804899ca: sub r9, rsi
    r9 = t98;

    // 0x1804899e8: mov r15, r13
    r15 = v4423;

    // 0x1804899eb: mov r11, r13
    r11 = v4423;

    // 0x1804899ee: xor r15, r14
    r15 = v4709;

    // 0x1804899f5: mov rdx, r15
    rdx = v4722;

    // 0x1804899fc: mov r13, r15
    r13 = v4722;

    // 0x180489a28: mov r15, rdx
    r15 = v4797;

    // 0x180489a35: mov r14, r11
    r14 = v4713;

    // 0x180489a38: xor r14, rdi
    r14 = v4801;

    // 0x180489a3f: mov rdx, r14
    rdx = v4812;

    // 0x180489a46: mov r12, r14
    r12 = v4812;

    // 0x180489a6e: add r9, rsi
    r9 = v4658;

    // 0x180489a71: mov rax, r12
    rax = v4876;

    // 0x180489a74: sub rax, r9
    rax = t99;

    // 0x180489a81: add rcx, rax
    rcx = t100;

    // 0x180489a88: mov r11, rcx
    r11 = v4922;

    // 0x180489a95: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3798;

    // 0x180489a9c: mov rbx, rdi
    rbx = v4930;

    // 0x180489a9f: xor rbx, r8
    rbx = t101;

    // 0x180489aa2: imul rbx, r8
    rbx = t102;

    // 0x180489aa6: mov rdx, rbx
    rdx = v4941;

    // 0x180489aa9: shr rdx, 0x3c
    rdx = t103;

    // 0x180489ab4: mov rsi, rbx
    rsi = v4941;

    // 0x180489ab9: shr rsi, cl
    rsi = t104;

    // 0x180489abc: mov ecx, edx
    rcx = t105;

    // 0x180489abe: shr rsi, cl
    rsi = t106;

    // 0x180489ac1: add r11, r9
    r11 = v4894;

    // 0x180489ad2: mov r14, rdi
    r14 = v4930;

    // 0x180489ad5: mov r13, rdi
    r13 = v4930;

    // 0x180489ad8: xor r14, r9
    r14 = t107;

    // 0x180489adb: imul r14, r9
    r14 = t108;

    // 0x180489adf: mov rdx, r14
    rdx = v5024;

    // 0x180489ae2: shr rdx, 0x3c
    rdx = t109;

    // 0x180489ae6: mov rdi, r14
    rdi = v5024;

    // 0x180489aeb: shr rdi, cl
    rdi = t110;

    // 0x180489aee: mov ecx, edx
    rcx = t111;

    // 0x180489af0: shr rdi, cl
    rdi = t112;

    // 0x180489af3: xor rsi, rbx
    rsi = t113;

    // 0x180489af6: imul rsi, r8
    rsi = t114;

    // 0x180489afa: xor rdi, r14
    rdi = t115;

    // 0x180489afd: imul rdi, r9
    rdi = t116;

    // 0x180489b14: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3292;

    // 0x180489b28: sub rdx, r11
    rdx = t117;

    // 0x180489b3d: xor rsi, rdi
    rsi = t118;

    // 0x180489b51: sete r15b
    r15 = t119;

    // 0x180489b63: mov r10, r13
    r10 = v5015;

    // 0x180489b66: mov r8, r13
    r8 = v5015;

    // 0x180489b69: xor r8, rsi
    r8 = t120;

    // 0x180489b6c: imul r8, rsi
    r8 = t121;

    // 0x180489b70: mov rdx, r8
    rdx = v5193;

    // 0x180489b73: shr rdx, 0x3c
    rdx = t122;

    // 0x180489b77: mov r9, r8
    r9 = v5193;

    // 0x180489b7c: shr r9, cl
    r9 = t123;

    // 0x180489b7f: mov ecx, edx
    rcx = t124;

    // 0x180489b81: shr r9, cl
    r9 = t125;

    // 0x180489b84: xor r9, r8
    r9 = t126;

    // 0x180489b87: imul r9, rsi
    r9 = t127;

    // 0x180489b8b: xor r9, rdi
    r9 = t128;

    // 0x180489b9d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2798;

    // 0x180489bad: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x180489bb7: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x180489bc2: mov rcx, rsi
    rcx = v5262;

    // 0x180489bc5: mov rsi, qword ptr [rsi + 0x78]
    rsi = v2048;

    // 0x180489bcd: mov rsi, qword ptr [rcx + 0x80]
    rsi = v2049;

    // 0x180489bdb: mov r8, qword ptr [rcx + 0xa0]
    r8 = v2055;

    // 0x180489be9: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2058;

    // 0x180489c33: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2869;

    // 0x180489c3b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2911;

    // 0x180489c43: sete dl
    rdx = t129;

    // 0x180489c46: mov rsi, rdx
    rsi = v5426;

    // 0x180489c5b: mov r9, r13
    r9 = v5015;

    // 0x180489c5e: xor r9, r8
    r9 = t130;

    // 0x180489c61: imul r9, r8
    r9 = t131;

    // 0x180489c65: mov rdx, r9
    rdx = v5456;

    // 0x180489c68: shr rdx, 0x3c
    rdx = t132;

    // 0x180489c6c: mov rbx, r9
    rbx = v5456;

    // 0x180489c71: shr rbx, cl
    rbx = t133;

    // 0x180489c74: mov ecx, edx
    rcx = t134;

    // 0x180489c76: shr rbx, cl
    rbx = t135;

    // 0x180489c79: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2953;

    // 0x180489c7d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2998;

    // 0x180489c85: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3492;

    // 0x180489c89: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3620;

    // 0x180489c8d: mov r11, qword ptr [rbp - 0x58]
    r11 = v3333;

    // 0x180489c95: xor rbx, r9
    rbx = t136;

    // 0x180489c98: imul rbx, r8
    rbx = t137;

    // 0x180489c9c: mov r12d, r15d
    r12 = t138;

    // 0x180489c9f: and r12b, sil
    r12 = t139;

    // 0x180489ca2: and r12b, r14b
    r12 = t140;

    // 0x180489ca5: xor rbx, rdi
    rbx = t141;

    // 0x180489cb7: sete dl
    rdx = t142;

    // 0x180489ccb: xor r10, r8
    r10 = t143;

    // 0x180489cce: imul r10, r8
    r10 = t144;

    // 0x180489cd2: mov rdx, r10
    rdx = v5596;

    // 0x180489cd5: shr rdx, 0x3c
    rdx = t145;

    // 0x180489cd9: mov rsi, r10
    rsi = v5596;

    // 0x180489cde: shr rsi, cl
    rsi = t146;

    // 0x180489ce1: mov ecx, edx
    rcx = t147;

    // 0x180489ce3: shr rsi, cl
    rsi = t148;

    // 0x180489ce6: xor rsi, r10
    rsi = t149;

    // 0x180489ce9: imul rsi, r8
    rsi = t150;

    // 0x180489ced: xor rsi, rdi
    rsi = t151;

    // 0x180489cf4: mov r9, rsi
    r9 = v5641;

    // 0x180489cf7: sub r9, qword ptr [rbp - 0x10]
    r9 = t152;

    // 0x180489cfb: mov r13, qword ptr [rbp - 0x28]
    r13 = v5138;

    // 0x180489cff: sub r9, r13
    r9 = v5661;

    // 0x180489d0c: mov r8, qword ptr [rbp - 0x90]
    r8 = v3381;

    // 0x180489d13: mov rbx, r8
    rbx = v5681;

    // 0x180489d16: xor rbx, r11
    rbx = v5679;

    // 0x180489d1d: mov rdx, rbx
    rdx = v5692;

    // 0x180489d24: mov r14, qword ptr [rbp - 0x88]
    r14 = v2796;

    // 0x180489d36: mov rdi, rbx
    rdi = v5692;

    // 0x180489d4d: add r15, r9
    r15 = t153;

    // 0x180489d61: mov rbx, r8
    rbx = v5681;

    // 0x180489d64: xor rbx, r9
    rbx = v5765;

    // 0x180489d6b: mov rdx, rbx
    rdx = v5776;

    // 0x180489d72: mov r11, rbx
    r11 = v5776;

    // 0x180489da0: mov rdx, r8
    rdx = v5681;

    // 0x180489da3: mov r10, r8
    r10 = v5681;

    // 0x180489da6: xor rdx, r9
    rdx = v5836;

    // 0x180489dad: mov r8, rdx
    r8 = v5849;

    // 0x180489db4: mov r11, rdx
    r11 = v5849;

    // 0x180489dbf: shr r11, cl
    r11 = v5866;

    // 0x180489deb: mov rax, qword ptr [rbp - 0xa8]
    rax = v2817;

    // 0x180489df8: add r9, qword ptr [rbp - 0x10]
    r9 = v4992;

    // 0x180489e06: sub r11, r9
    r11 = t154;

    // 0x180489e24: mov rdx, r10
    rdx = v5840;

    // 0x180489e27: mov r14, r10
    r14 = v5840;

    // 0x180489e2a: xor rdx, r12
    rdx = v5990;

    // 0x180489e31: mov r8, rdx
    r8 = v6003;

    // 0x180489e38: mov r10, rdx
    r10 = v6003;

    // 0x180489e50: mov r8, qword ptr [rbp - 0x80]
    r8 = v3572;

    // 0x180489e82: mov r10, rax
    r10 = v6087;

    // 0x180489e8f: xor r14, r8
    r14 = v6096;

    // 0x180489e96: mov rdx, r14
    rdx = v6105;

    // 0x180489e9d: mov rax, r14
    rax = v6105;

    // 0x180489eb8: sub rax, qword ptr [rbp - 0x10]
    rax = t155;

    // 0x180489ebc: sub rax, qword ptr [rbp - 0x28]
    rax = v6167;

    // 0x180489ec0: sub rax, r15
    rax = v6175;

    // 0x180489ec3: sub rax, r11
    rax = v6183;

    // 0x180489ed0: add rcx, rax
    rcx = t156;

    // 0x180489ed3: add r9, qword ptr [rbp - 0xc8]
    r9 = t157;

    // 0x180489eda: add r9, r11
    r9 = v6209;

    // 0x180489ee7: add rax, r9
    rax = t158;

    // 0x180489ef2: add rax, rcx
    rax = v6227;

    // 0x180489f03: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2796;

    // 0x180489f0d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x180489f11: mov rcx, rdi
    rcx = v6280;

    // 0x180489f14: mov r8, qword ptr [rbp - 0x48]
    r8 = v5337;

    // 0x180489f18: sub rcx, r8
    rcx = t159;

    // 0x180489f1b: add rcx, rax
    rcx = t160;

    // 0x180489f1e: mov r9, qword ptr [rbp - 0x50]
    r9 = v5298;

    // 0x180489f22: sub r9, r8
    r9 = t161;

    // 0x180489f25: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4485;

    // 0x180489f2c: imul rdx, r9
    rdx = t162;

    // 0x180489f30: sub rcx, rdx
    rcx = t163;

    // 0x180489f3d: add rax, rcx
    rax = t164;

    // 0x180489f45: add rax, rdx
    rax = v6314;

    // 0x180489f55: mov rdx, rdi
    rdx = v6280;

    // 0x180489f58: sub rdx, rax
    rdx = t165;

    // 0x180489f5b: sub rdx, r8
    rdx = t166;

    // 0x180489f5e: add rdx, rcx
    rdx = t167;

    // 0x180489f61: mov rcx, r9
    rcx = v6304;

    // 0x180489f64: sub rcx, rax
    rcx = t168;

    // 0x180489f6c: add rax, rcx
    rax = v6340;

    // 0x180489f6f: sub rdx, rcx
    rdx = v6375;

    // 0x180489f72: lea rcx, [rax + r8]
    rcx = t169;

    // 0x180489f76: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5911;

    // 0x180489f7a: or rsi, qword ptr [rbp - 0xd0]
    rsi = v5125;

    // 0x180489f85: neg rax
    rax = t170;

    // 0x180489f8c: add rcx, rax
    rcx = v6413;

    // 0x180489f8f: sub rdx, rax
    rdx = v6405;

    // 0x180489f9c: add rsi, rdx
    rsi = t171;

    // 0x180489f9f: or r10, qword ptr [rbp - 0x40]
    r10 = v5964;

    // 0x180489fab: add rsi, rcx
    rsi = v6447;

    // 0x180489fae: lea ecx, [rdi + 0x70]
    rcx = t172;

    // 0x180489fb6: and ecx, eax
    rcx = t173;

    // 0x180489fbc: mov eax, ecx
    rax = t173;

    // 0x180489fbe: shr eax, 4
    rax = t174;

    // 0x180489fc9: setb cl
    rcx = t175;

    // 0x180489fcf: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3032;

    // 0x180489fd6: add r15d, ecx
    r15 = t176;

    // 0x180489fd9: mov ecx, r15d
    rcx = t176;

    // 0x180489fdc: shl ecx, 0x15
    rcx = t177;

    // 0x180489fdf: or ecx, eax
    rcx = t178;

    // 0x180489fe1: mov r8d, ecx
    r8 = t178;

    // 0x180489fe4: and r8d, 0xfff000
    r8 = t179;

    // 0x180489feb: and ecx, 0xfff
    rcx = t180;

    // 0x180489ff1: shr r8d, 0xc
    r8 = t181;

    // 0x180489ff5: imul eax, r8d, 0xc8f
    rax = t182;

    // 0x180489ffc: mov edi, eax
    rdi = t182;

    // 0x180489ffe: shl edi, 0xc
    rdi = t183;

    // 0x18048a001: imul edx, ecx, 0xc8f
    rdx = t184;

    // 0x18048a007: add edi, edx
    rdi = t185;

    // 0x18048a009: lea ecx, [rcx + rcx*2]
    rcx = t186;

    // 0x18048a00c: mov ebx, ecx
    rbx = t186;

    // 0x18048a00e: shl ebx, 0xc
    rbx = t187;

    // 0x18048a011: add ebx, edi
    rbx = t188;

    // 0x18048a013: mov r9d, edi
    r9 = t185;

    // 0x18048a01b: and r9d, edi
    r9 = t189;

    // 0x18048a01e: and ebx, edi
    rbx = t190;

    // 0x18048a020: shr eax, 0xc
    rax = t191;

    // 0x18048a023: shr ecx, 0xc
    rcx = t192;

    // 0x18048a026: mov edi, r15d
    rdi = t176;

    // 0x18048a029: shr edi, 3
    rdi = t193;

    // 0x18048a02c: and edi, 0xf
    rdi = t194;

    // 0x18048a02f: imul edi, edi, 0xc8f
    rdi = t195;

    // 0x18048a03b: lea edx, [r8 + r8*2]
    rdx = t196;

    // 0x18048a03f: seta r11b
    r11 = t197;

    // 0x18048a043: add edi, edx
    rdi = t198;

    // 0x18048a045: add edi, ecx
    rdi = t199;

    // 0x18048a047: add edi, eax
    rdi = t200;

    // 0x18048a04c: adc edi, r11d
    rdi = t201;

    // 0x18048a04f: mov r9d, edi
    r9 = t201;

    // 0x18048a052: shl r9d, 0x18
    r9 = t202;

    // 0x18048a056: or r9d, ebx
    r9 = t203;

    // 0x18048a05e: mov eax, r9d
    rax = t203;

    // 0x18048a061: or eax, edx
    rax = t204;

    // 0x18048a063: mov ecx, r9d
    rcx = t203;

    // 0x18048a066: sub ecx, eax
    rcx = t205;

    // 0x18048a068: mov eax, r9d
    rax = t203;

    // 0x18048a070: and eax, ebx
    rax = t206;

    // 0x18048a072: add r9d, edx
    r9 = t207;

    // 0x18048a075: add edx, ecx
    rdx = t208;

    // 0x18048a077: mov r12d, edx
    r12 = t208;

    // 0x18048a07a: and r12d, ebx
    r12 = t209;

    // 0x18048a083: and edx, r11d
    rdx = t210;

    // 0x18048a086: neg edx
    rdx = t211;

    // 0x18048a088: lea r8d, [rcx + rdx]
    r8 = t212;

    // 0x18048a08c: add r8d, 0xbffc
    r8 = t213;

    // 0x18048a093: lea r14d, [rcx + 0xbffc]
    r14 = t214;

    // 0x18048a09f: and r14d, ecx
    r14 = t215;

    // 0x18048a0a2: and r8d, ecx
    r8 = t216;

    // 0x18048a0a5: and r9d, ecx
    r9 = t217;

    // 0x18048a0ad: seta bl
    rbx = t218;

    // 0x18048a0b5: setb dl
    rdx = t219;

    // 0x18048a0d1: mov rax, qword ptr [rbp - 0x150]
    rax = v3635;

    // 0x18048a0e4: movsd xmm0, qword ptr [rbp - 0x138]
    zmm0 = t220;

    // 0x18048a0ec: movsd xmm1, qword ptr [rbp - 0x130]
    zmm1 = t221;

    // 0x18048a0f4: movlhps xmm0, xmm1
    zmm0 = t222;

    // 0x18048a0f7: seta r11b
    r11 = t223;

    // 0x18048a0fb: mov rax, qword ptr [rbp - 0x148]
    rax = v3811;

    // 0x18048a102: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3830;

    // 0x18048a10d: mov eax, ebx
    rax = t224;

    // 0x18048a10f: sub eax, r11d
    rax = t225;

    // 0x18048a115: lea r14d, [rax + rdx]
    r14 = t226;

    // 0x18048a119: mov ecx, r14d
    rcx = t226;

    // 0x18048a11c: sbb ecx, 0
    rcx = t227;

    // 0x18048a11f: mov r9, qword ptr [rbp - 0x120]
    r9 = v4306;

    // 0x18048a126: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5324;

    // 0x18048a131: mov r9, rcx
    r9 = v7064;

    // 0x18048a134: shl r9, 0x19
    r9 = t228;

    // 0x18048a138: or r8, r9
    r8 = t229;

    // 0x18048a13b: shr edi, 1
    rdi = t230;

    // 0x18048a13d: and edi, 0x7f
    rdi = t231;

    // 0x18048a140: add ebx, edi
    rbx = t232;

    // 0x18048a148: sete r9b
    r9 = t233;

    // 0x18048a14c: and r9d, edx
    r9 = t234;

    // 0x18048a153: seta dl
    rdx = t235;

    // 0x18048a158: mov r12d, r11d
    r12 = t236;

    // 0x18048a15b: add r12d, edi
    r12 = t237;

    // 0x18048a15e: sete al
    rax = t238;

    // 0x18048a161: and eax, r11d
    rax = t239;

    // 0x18048a164: or eax, edx
    rax = t240;

    // 0x18048a169: adc ax, 0
    rax = t241;

    // 0x18048a16f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2798;

    // 0x18048a176: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6250;

    // 0x18048a17d: adc r9w, 0
    r9 = t242;

    // 0x18048a186: sub r9d, eax
    r9 = t243;

    // 0x18048a189: shl r9, 0x32
    r9 = t244;

    // 0x18048a197: and r8, rax
    r8 = t245;

    // 0x18048a19a: or r8, r9
    r8 = t246;

    // 0x18048a19d: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5311;

    // 0x18048a1a4: sub r11, r8
    r11 = t247;

    // 0x18048a1a7: mov rax, r11
    rax = v7298;

    // 0x18048a1aa: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4485;

    // 0x18048a1b1: imul rax, rbx
    rax = t248;

    // 0x18048a1b5: add r8, rax
    r8 = t249;

    // 0x18048a1b8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5283;

    // 0x18048a1bf: sub rdx, r8
    rdx = t250;

    // 0x18048a1c2: mov rcx, rdx
    rcx = v7324;

    // 0x18048a1c5: mov r9, rdx
    r9 = v7324;

    // 0x18048a1c8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4683;

    // 0x18048a1d0: add rax, rcx
    rax = v7310;

    // 0x18048a1d3: sub r11, rax
    r11 = t251;

    // 0x18048a1d6: mov r12, qword ptr [rbp - 0x18]
    r12 = v4847;

    // 0x18048a1e8: mov r10, qword ptr [rbp - 0x88]
    r10 = v2796;

    // 0x18048a1f2: sub rax, r8
    rax = t252;

    // 0x18048a1f5: sub rax, rcx
    rax = v7375;

    // 0x18048a1f8: add rcx, r11
    rcx = v7360;

    // 0x18048a1fb: sub rax, r11
    rax = v7383;

    // 0x18048a208: add rdx, rax
    rdx = t253;

    // 0x18048a20b: lea rax, [rcx + r8]
    rax = v7314;

    // 0x18048a20f: mov r8, r9
    r8 = v7334;

    // 0x18048a212: sub r8, rcx
    r8 = v7419;

    // 0x18048a215: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6417;

    // 0x18048a21d: add rax, rdx
    rax = v7417;

    // 0x18048a220: sub r8, rdx
    r8 = v7421;

    // 0x18048a223: mov r11, qword ptr [rbp - 0x48]
    r11 = v6473;

    // 0x18048a22b: add r8, rax
    r8 = v7435;

    // 0x18048a23c: mov rax, r15
    rax = v6559;

    // 0x18048a23f: shl rax, 0x19
    rax = t254;

    // 0x18048a24c: sete cl
    rcx = t255;

    // 0x18048a24f: and ecx, dword ptr [rbp - 0x60]
    rcx = t256;

    // 0x18048a252: add ecx, dword ptr [rbp - 0x160]
    rcx = t257;

    // 0x18048a258: mov r15, qword ptr [rbp - 0x28]
    r15 = v6509;

    // 0x18048a25c: add rax, r15
    rax = t258;

    // 0x18048a269: and rax, rdx
    rax = t259;

    // 0x18048a26c: shl rcx, 0x32
    rcx = t260;

    // 0x18048a270: or rax, rcx
    rax = t261;

    // 0x18048a273: mov r9, rdi
    r9 = v7336;

    // 0x18048a276: or r9, rbx
    r9 = v7308;

    // 0x18048a279: or r9, r12
    r9 = v7564;

    // 0x18048a27c: or r9, rsi
    r9 = v7571;

    // 0x18048a27f: mov rdx, r13
    rdx = v7074;

    // 0x18048a282: sub rdx, rax
    rdx = t262;

    // 0x18048a285: mov rcx, r9
    rcx = v7578;

    // 0x18048a288: or rcx, r11
    rcx = v7595;

    // 0x18048a28b: mov r13, r11
    r13 = v7451;

    // 0x18048a28e: imul rcx, rdx
    rcx = t263;

    // 0x18048a292: add rcx, rax
    rcx = t264;

    // 0x18048a29c: mov dl, byte ptr [rbp - 0x68]
    rdx = t265;

    // 0x18048a29f: or dl, byte ptr [rbp - 2]
    rdx = t266;

    // 0x18048a2a2: mov al, byte ptr [rbp - 6]
    rax = t267;

    // 0x18048a2a5: mov cl, byte ptr [rbp - 3]
    rcx = t268;

    // 0x18048a2a8: or cl, al
    rcx = t269;

    // 0x18048a2aa: or dl, cl
    rdx = t270;

    // 0x18048a2ac: mov cl, byte ptr [rbp - 4]
    rcx = t271;

    // 0x18048a2af: or cl, al
    rcx = t272;

    // 0x18048a2b1: and cl, dl
    rcx = t273;

    // 0x18048a2b3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3798;

    // 0x18048a2ba: mov rdx, r8
    rdx = v7672;

    // 0x18048a2bd: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3878;

    // 0x18048a2c4: sub rdx, rbx
    rdx = t274;

    // 0x18048a2c7: movzx eax, cl
    rax = t275;

    // 0x18048a2ca: mov rcx, rax
    rcx = v7688;

    // 0x18048a2cd: or rcx, r11
    rcx = v7690;

    // 0x18048a2d0: imul rcx, rdx
    rcx = t276;

    // 0x18048a2d4: add rcx, rbx
    rcx = t277;

    // 0x18048a2d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5363;

    // 0x18048a2de: sub rsi, rbx
    rsi = t278;

    // 0x18048a2e1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5350;

    // 0x18048a2e8: sbb rdx, r8
    rdx = t279;

    // 0x18048a2eb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2817;

    // 0x18048a2f5: mov r12, qword ptr [rbp - 0x58]
    r12 = v6094;

    // 0x18048a2fc: or rax, rdi
    rax = v7688;

    // 0x18048a2ff: imul rdx, rax
    rdx = t280;

    // 0x18048a303: mov r11, rdx
    r11 = v7756;

    // 0x18048a306: mul rsi
    rax = t281;
    rdx = t282;

    // 0x18048a309: or rdx, r11
    rdx = t283;

    // 0x18048a30c: add rax, rbx
    rax = t284;

    // 0x18048a30f: adc rdx, r8
    rdx = t285;

    // 0x18048a320: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6559;

    // 0x18048a327: shl edx, 0x19
    rdx = t286;

    // 0x18048a32a: or edx, r15d
    rdx = t287;

    // 0x18048a336: shr edx, cl
    rdx = t288;

    // 0x18048a338: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3381;

    // 0x18048a33f: sub rcx, rdx
    rcx = t289;

    // 0x18048a342: imul rcx, r9
    rcx = t290;

    // 0x18048a346: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3425;

    // 0x18048a34d: sub rsi, rdx
    rsi = t291;

    // 0x18048a350: add rdx, rcx
    rdx = t292;

    // 0x18048a353: sub rsi, rcx
    rsi = t293;

    // 0x18048a360: add rcx, rsi
    rcx = t294;

    // 0x18048a367: add rcx, rdx
    rcx = v7879;

    // 0x18048a36a: mov rsi, r8
    rsi = v7672;

    // 0x18048a36d: mov r13, qword ptr [rbp - 0x110]
    r13 = v5389;

    // 0x18048a374: sub rsi, r13
    rsi = v7917;

    // 0x18048a37d: mov r15, qword ptr [rbp - 0x118]
    r15 = v5376;

    // 0x18048a384: sbb r8, r15
    r8 = t295;

    // 0x18048a387: mov r9d, dword ptr [rbp - 0x38]
    r9 = t296;

    // 0x18048a38b: and r9b, byte ptr [rbp - 5]
    r9 = t297;

    // 0x18048a38f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3292;

    // 0x18048a399: and r9b, dl
    r9 = t298;

    // 0x18048a3a0: mov r9, qword ptr [rbp - 0x78]
    r9 = v5426;

    // 0x18048a3b2: mov rdx, rsi
    rdx = v7989;

    // 0x18048a3b5: mov r11, rsi
    r11 = v7989;

    // 0x18048a3b8: add rdx, r13
    rdx = v7919;

    // 0x18048a3bb: mov rsi, r8
    rsi = v7985;

    // 0x18048a3be: mov r9, r8
    r9 = v7985;

    // 0x18048a3cb: mov rax, qword ptr [rbp - 0xe0]
    rax = v3661;

    // 0x18048a3d2: sub rax, r13
    rax = v8028;

    // 0x18048a3d5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3684;

    // 0x18048a3dc: sbb r8, r15
    r8 = v8038;

    // 0x18048a3df: sub rax, r11
    rax = v8030;

    // 0x18048a3e2: sbb r8, r9
    r8 = v8040;

    // 0x18048a3ed: add rax, rdx
    rax = v7997;

    // 0x18048a408: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4876;

    // 0x18048a40f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5641;

    // 0x18048a413: sub rcx, rdx
    rcx = t299;

    // 0x18048a420: add rax, rcx
    rax = t300;

    // 0x18048a423: mov r9, qword ptr [rbp - 0x30]
    r9 = v5911;

    // 0x18048a42b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6149;

    // 0x18048a432: sub rcx, rax
    rcx = v8151;

    // 0x18048a435: mov rsi, rcx
    rsi = v8159;

    // 0x18048a44c: add rdx, rax
    rdx = v8179;

    // 0x18048a460: add rax, rcx
    rax = v8197;

    // 0x18048a474: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4485;

    // 0x18048a47b: imul rax, rcx
    rax = t301;

    // 0x18048a489: imul rdx, rcx
    rdx = t302;

    // 0x18048a497: add rcx, rdx
    rcx = t303;

    // 0x18048a49f: sub rdx, rcx
    rdx = v8238;

    // 0x18048a4ac: add rsi, rdx
    rsi = t304;

    // 0x18048a4b4: sub rdx, rsi
    rdx = v8256;

    // 0x18048a4c1: add rdi, rdx
    rdi = t305;

    // 0x18048a4cc: sub rdx, rdi
    rdx = v8278;

    // 0x18048a4d9: add r8, rdx
    r8 = t306;

    // 0x18048a4e0: sub rdx, r8
    rdx = v8300;

    // 0x18048a4ed: add r9, rdx
    r9 = t307;

    // 0x18048a4f5: sub rdx, r9
    rdx = v8322;

    // 0x18048a502: add r10, rdx
    r10 = t308;

    // 0x18048a509: add rax, qword ptr [rbp - 0x170]
    rax = t309;

    // 0x18048a510: add rax, rcx
    rax = v8366;

    // 0x18048a513: add rax, rsi
    rax = v8374;

    // 0x18048a516: add rax, rdi
    rax = v8382;

    // 0x18048a519: add rax, r8
    rax = v8390;

    // 0x18048a51c: add rax, r9
    rax = v8398;

    // 0x18048a51f: add rax, r10
    rax = v8406;

    // 0x18048a52c: add rcx, rax
    rcx = t310;

    // 0x18048a52f: add rcx, qword ptr [rbp - 0x10]
    rcx = t311;

    // 0x18048a533: mov r12, r14
    r12 = v7230;

    // 0x18048a53d: pop rbp
    rbp = v2057;

    // 0x1804060d8: mov rsp, r12
    rsp = v8440;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6495;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7457;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7610;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7703;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t312;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7909;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8484;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8482;

    // 0x180185aad: mov rdx, rcx
    rdx = v8482;

    // 0x180185ab0: imul rdx, rax
    rdx = t313;

    // 0x180185ab4: mov r15, rdx
    r15 = v8635;

    // 0x180185ab7: shr r15, 0x20
    r15 = t314;

    // 0x180185abb: mov rcx, rdx
    rcx = v8635;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t315;

    // 0x180185ac2: shr r15, cl
    r15 = t316;

    // 0x180185ac5: xor r15, rdx
    r15 = t317;

    // 0x180185ac8: imul r15, rax
    r15 = t318;

    // 0x180185acc: xor r15, rbx
    r15 = t319;

    // 0x180185ad9: imul rax, r15
    rax = t320;

    // 0x180185ae4: neg rax
    rax = t321;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t322;

    // 0x180185b00: neg rax
    rax = t323;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t324;

    // 0x180185b1c: neg rax
    rax = t325;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t326;

    // 0x180185b38: neg rax
    rax = t327;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t328;

    // 0x180185b57: xor r8, rbx
    r8 = t329;

    // 0x180185b5a: xor r8, rax
    r8 = t330;

    // 0x180185b67: imul rax, r15
    rax = t331;

    // 0x180185b72: sub r9, rax
    r9 = t332;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee7f = t340;
    *(uint8_t*)0x7fff001fee7e = t341;
    *(uint8_t*)0x7fff001fee7d = t342;
    *(uint8_t*)0x7fff001fee7c = t343;
    *(uint8_t*)0x7fff001fee7b = t344;
    *(uint8_t*)0x7fff001fee7a = t345;
    *(uint8_t*)0x7fff001fee79 = t346;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001feebf = t354;
    *(uint8_t*)0x7fff001feebe = t355;
    *(uint8_t*)0x7fff001feebd = t356;
    *(uint8_t*)0x7fff001feebc = t357;
    *(uint8_t*)0x7fff001feebb = t358;
    *(uint8_t*)0x7fff001feeba = t359;
    *(uint8_t*)0x7fff001feeb9 = t360;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t361;
    *(uint8_t*)0x7fff001feec6 = t362;
    *(uint8_t*)0x7fff001feec5 = t363;
    *(uint8_t*)0x7fff001feec4 = t364;
    *(uint8_t*)0x7fff001feec3 = t365;
    *(uint8_t*)0x7fff001feec2 = t366;
    *(uint8_t*)0x7fff001feec1 = t367;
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
    *(uint8_t*)0x7fff001feee7 = t368;
    *(uint8_t*)0x7fff001feee6 = t369;
    *(uint8_t*)0x7fff001feee5 = t370;
    *(uint8_t*)0x7fff001feee4 = t371;
    *(uint8_t*)0x7fff001feee3 = t372;
    *(uint8_t*)0x7fff001feee2 = t373;
    *(uint8_t*)0x7fff001feee1 = t374;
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
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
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
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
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
    *(uint8_t*)0x7fff001fef37 = t389;
    *(uint8_t*)0x7fff001fef36 = t390;
    *(uint8_t*)0x7fff001fef35 = t391;
    *(uint8_t*)0x7fff001fef34 = t392;
    *(uint8_t*)0x7fff001fef33 = t393;
    *(uint8_t*)0x7fff001fef32 = t394;
    *(uint8_t*)0x7fff001fef31 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef7f = t403;
    *(uint8_t*)0x7fff001fef7e = t404;
    *(uint8_t*)0x7fff001fef7d = t405;
    *(uint8_t*)0x7fff001fef7c = t406;
    *(uint8_t*)0x7fff001fef7b = t407;
    *(uint8_t*)0x7fff001fef7a = t408;
    *(uint8_t*)0x7fff001fef79 = t409;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cd020: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18177b6d3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18177b6e4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18048939b: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804893ca: cmp r10, rax
    *(bytes<0>*)<sym> = 0x70644501ea2c799c;

    // 0x1804893ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v2823;

    // 0x180489402: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2869;

    // 0x180489427: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2911;

    // 0x18048944c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x18048946a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v2792;

    // 0x180489474: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x180489478: lea eax, [r15 + 0x78]
    *(bytes<0>*)<sym> = t424;

    // 0x180489481: and eax, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x18048948a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x180489493: cmp eax, 0x78
    *(bytes<0>*)<sym> = t433;

    // 0x180489499: add edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x1804894af: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t435;
    *(uint8_t*)0x7fff001fecd6 = t436;
    *(uint8_t*)0x7fff001fecd5 = t437;
    *(uint8_t*)0x7fff001fecd4 = t438;
    *(uint8_t*)0x7fff001fecd3 = t439;
    *(uint8_t*)0x7fff001fecd2 = t440;
    *(uint8_t*)0x7fff001fecd1 = t441;
    *(uint64_t*)0x7fff001fecd0 = v3094;

    // 0x1804894b8: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t442;

    // 0x1804894c2: and esi, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x1804894c4: add esi, edi
    *(bytes<0>*)<sym> = t444;

    // 0x1804894e4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe1bba79e25a1cdd1;

    // 0x1804894f7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe1bba79e25a1cdd2;

    // 0x180489524: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3199;

    // 0x180489535: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb0ecf77476629735;

    // 0x180489538: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180489549: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb0ecf77476629736;

    // 0x180489570: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t445;
    *(uint8_t*)0x7fff001fedde = t446;
    *(uint8_t*)0x7fff001feddd = t447;
    *(uint8_t*)0x7fff001feddc = t448;
    *(uint8_t*)0x7fff001feddb = t449;
    *(uint8_t*)0x7fff001fedda = t450;
    *(uint8_t*)0x7fff001fedd9 = t451;
    *(uint64_t*)0x7fff001fedd8 = v3333;

    // 0x18048959b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3381;

    // 0x1804895c6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x11;
    *(uint8_t*)0x7fff001fecce = 0x61;
    *(uint8_t*)0x7fff001feccd = 0x59;
    *(uint8_t*)0x7fff001feccc = 0x65;
    *(uint8_t*)0x7fff001feccb = 0x1e;
    *(uint8_t*)0x7fff001fecca = 0xf2;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v3425;

    // 0x1804895f7: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3492;

    // 0x18048961e: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3292;

    // 0x180489633: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v3572;

    // 0x18048965c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3620;

    // 0x180489664: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3635;

    // 0x180489688: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xbb;
    *(uint8_t*)0x7fff001fed56 = 0xb1;
    *(uint8_t*)0x7fff001fed55 = 0x72;
    *(uint8_t*)0x7fff001fed54 = 0xe9;
    *(uint8_t*)0x7fff001fed53 = 0x94;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0x6b;
    *(uint64_t*)0x7fff001fed50 = v3661;

    // 0x18048969b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v3684;

    // 0x1804896af: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2798;

    // 0x180489718: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v3811;

    // 0x180489723: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3830;

    // 0x180489731: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t459;

    // 0x180489735: adc ecx, 0
    *(bytes<0>*)<sym> = t460;

    // 0x180489742: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t461;
    *(uint8_t*)0x7fff001fecde = t462;
    *(uint8_t*)0x7fff001fecdd = t463;
    *(uint8_t*)0x7fff001fecdc = t464;
    *(uint8_t*)0x7fff001fecdb = t465;
    *(uint8_t*)0x7fff001fecda = t466;
    *(uint8_t*)0x7fff001fecd9 = t467;
    *(uint64_t*)0x7fff001fecd8 = v3878;

    // 0x180489749: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t468;
    *(uint8_t*)0x7fff001fed7e = t469;
    *(uint8_t*)0x7fff001fed7d = t470;
    *(uint8_t*)0x7fff001fed7c = t471;
    *(uint8_t*)0x7fff001fed7b = t472;
    *(uint8_t*)0x7fff001fed7a = t473;
    *(uint8_t*)0x7fff001fed79 = t474;
    *(uint64_t*)0x7fff001fed78 = v3798;

    // 0x18048975e: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2817;

    // 0x180489768: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t475;
    *(uint8_t*)0x7fff001fecfe = t476;
    *(uint8_t*)0x7fff001fecfd = t477;
    *(uint8_t*)0x7fff001fecfc = t478;
    *(uint8_t*)0x7fff001fecfb = t479;
    *(uint8_t*)0x7fff001fecfa = t480;
    *(uint8_t*)0x7fff001fecf9 = t481;
    *(uint64_t*)0x7fff001fecf8 = v3944;

    // 0x180489772: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t482;
    *(uint8_t*)0x7fff001fed06 = t483;
    *(uint8_t*)0x7fff001fed05 = t484;
    *(uint8_t*)0x7fff001fed04 = t485;
    *(uint8_t*)0x7fff001fed03 = t486;
    *(uint8_t*)0x7fff001fed02 = t487;
    *(uint8_t*)0x7fff001fed01 = t488;
    *(uint64_t*)0x7fff001fed00 = v3963;

    // 0x1804897b1: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x1804897f0: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x18048982f: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x180489851: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x180489875: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x180489895: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4306;

    // 0x1804898c7: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1804898e2: cmp r15, rax
    *(bytes<0>*)<sym> = t501;

    // 0x180489921: and r15d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x180489927: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t503;
    *(uint8_t*)0x7fff001fed9e = t504;
    *(uint8_t*)0x7fff001fed9d = t505;
    *(uint8_t*)0x7fff001fed9c = t506;
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint64_t*)0x7fff001fed98 = v4485;

    // 0x1804899d0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4683;

    // 0x180489a22: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xda1072c1afd1c65;

    // 0x180489a59: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4847;

    // 0x180489a67: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0xd9;
    *(uint8_t*)0x7fff001fed0e = 0xe3;
    *(uint8_t*)0x7fff001fed0d = 0xa9;
    *(uint8_t*)0x7fff001fed0c = 0xec;
    *(uint8_t*)0x7fff001fed0b = 0x26;
    *(uint8_t*)0x7fff001fed0a = 0x87;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = v4876;

    // 0x180489abc: mov ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x180489ac4: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x180489aee: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x180489b01: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x31;
    *(uint8_t*)0x7fff001fedae = 0x7c;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0x82;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0xea;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x180489b0e: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0xb2;

    // 0x180489b2e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5125;

    // 0x180489b39: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5138;

    // 0x180489b4a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x180489b4d: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2d = t520;

    // 0x180489b55: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = t521;
    *(uint8_t*)0x7fff001fee2b = t521;

    // 0x180489b7f: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x180489b9a: cmp r9, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x180489baa: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180489bb0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x42;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0x9d;
    *(uint8_t*)0x7fff001fed6b = 0xb4;
    *(uint8_t*)0x7fff001fed6a = 0xdb;
    *(uint8_t*)0x7fff001fed69 = 0xcb;
    *(uint64_t*)0x7fff001fed68 = v5270;

    // 0x180489bbb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t524;
    *(uint8_t*)0x7fff001fed3e = t525;
    *(uint8_t*)0x7fff001fed3d = t526;
    *(uint8_t*)0x7fff001fed3c = t527;
    *(uint8_t*)0x7fff001fed3b = t528;
    *(uint8_t*)0x7fff001fed3a = t529;
    *(uint8_t*)0x7fff001fed39 = t530;
    *(uint64_t*)0x7fff001fed38 = v5283;

    // 0x180489bc9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t531;
    *(uint8_t*)0x7fff001fede6 = t532;
    *(uint8_t*)0x7fff001fede5 = t533;
    *(uint8_t*)0x7fff001fede4 = t534;
    *(uint8_t*)0x7fff001fede3 = t535;
    *(uint8_t*)0x7fff001fede2 = t536;
    *(uint8_t*)0x7fff001fede1 = t537;
    *(uint64_t*)0x7fff001fede0 = v5298;

    // 0x180489bd4: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t538;
    *(uint8_t*)0x7fff001fed46 = t539;
    *(uint8_t*)0x7fff001fed45 = t540;
    *(uint8_t*)0x7fff001fed44 = t541;
    *(uint8_t*)0x7fff001fed43 = t542;
    *(uint8_t*)0x7fff001fed42 = t543;
    *(uint8_t*)0x7fff001fed41 = t544;
    *(uint64_t*)0x7fff001fed40 = v5311;

    // 0x180489be2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t545;
    *(uint8_t*)0x7fff001fed4e = t546;
    *(uint8_t*)0x7fff001fed4d = t547;
    *(uint8_t*)0x7fff001fed4c = t548;
    *(uint8_t*)0x7fff001fed4b = t549;
    *(uint8_t*)0x7fff001fed4a = t550;
    *(uint8_t*)0x7fff001fed49 = t551;
    *(uint64_t*)0x7fff001fed48 = v5324;

    // 0x180489bf0: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t552;
    *(uint8_t*)0x7fff001fedee = t553;
    *(uint8_t*)0x7fff001feded = t554;
    *(uint8_t*)0x7fff001fedec = t555;
    *(uint8_t*)0x7fff001fedeb = t556;
    *(uint8_t*)0x7fff001fedea = t557;
    *(uint8_t*)0x7fff001fede9 = t558;
    *(uint64_t*)0x7fff001fede8 = v5337;

    // 0x180489bfb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5350;

    // 0x180489c09: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5363;

    // 0x180489c17: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5376;

    // 0x180489c25: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5389;

    // 0x180489c37: mov qword ptr [rsi + r12], r8
    *(uint8_t*)0x7fff001fecb7 = t545;
    *(uint8_t*)0x7fff001fecb6 = t546;
    *(uint8_t*)0x7fff001fecb5 = t547;
    *(uint8_t*)0x7fff001fecb4 = t548;
    *(uint8_t*)0x7fff001fecb3 = t549;
    *(uint8_t*)0x7fff001fecb2 = t550;
    *(uint8_t*)0x7fff001fecb1 = t551;
    *(uint64_t*)0x7fff001fecb0 = v5324;

    // 0x180489c3f: mov dword ptr [rsi + r12], r8d
    *(uint8_t*)0x7fff001fecb3 = t549;
    *(uint8_t*)0x7fff001fecb2 = t550;
    *(uint8_t*)0x7fff001fecb1 = t551;
    *(uint32_t*)0x7fff001fecb0 = t559;

    // 0x180489c49: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5426;

    // 0x180489c4d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t560;
    *(uint8_t*)0x7fff001fee2e = t560;

    // 0x180489c74: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x180489c81: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fecb0 = v5492;

    // 0x180489c91: mov qword ptr [rdx + r11], rcx
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint64_t*)0x78 = v5505;

    // 0x180489c9c: mov r12d, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x180489cb4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x180489cba: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t564;

    // 0x180489ce1: mov ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x180489cf0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t566;
    *(uint8_t*)0x7fff001fedc6 = t567;
    *(uint8_t*)0x7fff001fedc5 = t568;
    *(uint8_t*)0x7fff001fedc4 = t569;
    *(uint8_t*)0x7fff001fedc3 = t570;
    *(uint8_t*)0x7fff001fedc2 = t571;
    *(uint8_t*)0x7fff001fedc1 = t572;
    *(uint64_t*)0x7fff001fedc0 = v5641;

    // 0x180489de0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5911;

    // 0x180489e0c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5964;

    // 0x180489e72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4f60a4b6f0e8a17;

    // 0x180489eb4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xea;
    *(uint8_t*)0x7fff001fedb6 = 0xb0;
    *(uint8_t*)0x7fff001fedb5 = 0xad;
    *(uint8_t*)0x7fff001fedb4 = 0x11;
    *(uint8_t*)0x7fff001fedb3 = 0x4e;
    *(uint8_t*)0x7fff001fedb2 = 0xd8;
    *(uint8_t*)0x7fff001fedb1 = 0xf8;
    *(uint64_t*)0x7fff001fedb0 = v6149;

    // 0x180489eee: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6094;

    // 0x180489ef5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
    *(uint64_t*)0x7fff001fee20 = v6250;

    // 0x180489f81: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6417;

    // 0x180489fa3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6473;

    // 0x180489fae: lea ecx, [rdi + 0x70]
    *(bytes<0>*)<sym> = t580;

    // 0x180489fb6: and ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x180489fb8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v6509;

    // 0x180489fbe: shr eax, 4
    *(bytes<0>*)<sym> = t589;

    // 0x180489fc1: cmp ecx, 0x70
    *(bytes<0>*)<sym> = t590;

    // 0x180489fcc: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t591;

    // 0x180489fd6: add r15d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x180489fdc: shl ecx, 0x15
    *(bytes<0>*)<sym> = t593;

    // 0x180489fdf: or ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x180489fe4: and r8d, 0xfff000
    *(bytes<0>*)<sym> = t595;

    // 0x180489feb: and ecx, 0xfff
    *(bytes<0>*)<sym> = t596;

    // 0x180489ff1: shr r8d, 0xc
    *(bytes<0>*)<sym> = t597;

    // 0x180489ff5: imul eax, r8d, 0xc8f
    *(bytes<0>*)<sym> = t598;

    // 0x180489ffe: shl edi, 0xc
    *(bytes<0>*)<sym> = t599;

    // 0x18048a001: imul edx, ecx, 0xc8f
    *(bytes<0>*)<sym> = t600;

    // 0x18048a007: add edi, edx
    *(bytes<0>*)<sym> = t601;

    // 0x18048a009: lea ecx, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t602;

    // 0x18048a00e: shl ebx, 0xc
    *(bytes<0>*)<sym> = t603;

    // 0x18048a011: add ebx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x18048a01b: and r9d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x18048a01e: and ebx, edi
    *(bytes<0>*)<sym> = t606;

    // 0x18048a020: shr eax, 0xc
    *(bytes<0>*)<sym> = t607;

    // 0x18048a023: shr ecx, 0xc
    *(bytes<0>*)<sym> = t608;

    // 0x18048a029: shr edi, 3
    *(bytes<0>*)<sym> = t609;

    // 0x18048a02c: and edi, 0xf
    *(bytes<0>*)<sym> = t610;

    // 0x18048a02f: imul edi, edi, 0xc8f
    *(bytes<0>*)<sym> = t611;

    // 0x18048a038: cmp edx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x18048a03b: lea edx, [r8 + r8*2]
    *(bytes<0>*)<sym> = t613;

    // 0x18048a043: add edi, edx
    *(bytes<0>*)<sym> = t614;

    // 0x18048a045: add edi, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x18048a047: add edi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x18048a049: cmp ebx, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x18048a04c: adc edi, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x18048a052: shl r9d, 0x18
    *(bytes<0>*)<sym> = t619;

    // 0x18048a056: or r9d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x18048a061: or eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x18048a066: sub ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x18048a070: and eax, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x18048a072: add r9d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x18048a075: add edx, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x18048a07a: and r12d, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x18048a083: and edx, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x18048a086: neg edx
    *(bytes<0>*)<sym> = t628;

    // 0x18048a088: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t629;

    // 0x18048a08c: add r8d, 0xbffc
    *(bytes<0>*)<sym> = t630;

    // 0x18048a093: lea r14d, [rcx + 0xbffc]
    *(bytes<0>*)<sym> = t631;

    // 0x18048a09f: and r14d, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x18048a0a2: and r8d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x18048a0a5: and r9d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x18048a0aa: cmp eax, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x18048a0b2: cmp r14d, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x18048a0bb: cmp r12d, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x18048a0e4: movsd xmm0, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t638;

    // 0x18048a0ec: movsd xmm1, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t639;

    // 0x18048a0f4: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t640;

    // 0x18048a109: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecbf = t482;
    *(uint8_t*)0x7fff001fecbe = t483;
    *(uint8_t*)0x7fff001fecbd = t484;
    *(uint8_t*)0x7fff001fecbc = t485;
    *(uint8_t*)0x7fff001fecbb = t486;
    *(uint8_t*)0x7fff001fecba = t487;
    *(uint8_t*)0x7fff001fecb9 = t488;
    *(uint8_t*)0x7fff001fecb8 = t641;
    *(uint8_t*)0x7fff001fecb7 = t475;
    *(uint8_t*)0x7fff001fecb6 = t476;
    *(uint8_t*)0x7fff001fecb5 = t477;
    *(uint8_t*)0x7fff001fecb4 = t478;
    *(uint8_t*)0x7fff001fecb3 = t479;
    *(uint8_t*)0x7fff001fecb2 = t480;
    *(uint8_t*)0x7fff001fecb1 = t481;
    *(uint128_t*)0x7fff001fecb0 = v7010;

    // 0x18048a10d: mov eax, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x18048a10f: sub eax, r11d
    *(bytes<0>*)<sym> = t643;

    // 0x18048a112: cmp r14d, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x18048a115: lea r14d, [rax + rdx]
    *(bytes<0>*)<sym> = t645;

    // 0x18048a11c: sbb ecx, 0
    *(bytes<0>*)<sym> = t646;

    // 0x18048a12d: mov qword ptr [r9 + r12], r13
    *(uint8_t*)0x7fff001fecb7 = t647;
    *(uint8_t*)0x7fff001fecb6 = t648;
    *(uint8_t*)0x7fff001fecb5 = t649;
    *(uint8_t*)0x7fff001fecb4 = t650;
    *(uint8_t*)0x7fff001fecb3 = t651;
    *(uint8_t*)0x7fff001fecb2 = t652;
    *(uint8_t*)0x7fff001fecb1 = t653;
    *(uint64_t*)0x7fff001fecb0 = v7074;

    // 0x18048a13b: shr edi, 1
    *(bytes<0>*)<sym> = t654;

    // 0x18048a13d: and edi, 0x7f
    *(bytes<0>*)<sym> = t655;

    // 0x18048a140: add ebx, edi
    *(bytes<0>*)<sym> = t656;

    // 0x18048a145: test r14d, r14d
    *(bytes<0>*)<sym> = v7058;

    // 0x18048a14c: and r9d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x18048a151: cmp eax, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x18048a158: mov r12d, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x18048a15b: add r12d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x18048a161: and eax, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x18048a164: or eax, edx
    *(bytes<0>*)<sym> = t662;

    // 0x18048a166: cmp r14d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x18048a16d: cmp ebx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x18048a17a: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v7232;

    // 0x18048a182: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t672;
    *(uint8_t*)0x7fff001feebe = t673;
    *(uint8_t*)0x7fff001feebd = t674;
    *(uint8_t*)0x7fff001feebc = t675;
    *(uint8_t*)0x7fff001feebb = t676;
    *(uint8_t*)0x7fff001feeba = t677;
    *(uint8_t*)0x7fff001feeb9 = t678;
    *(uint64_t*)0x7fff001feeb8 = v6495;

    // 0x18048a186: sub r9d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x18048a22e: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t680;
    *(uint8_t*)0x7fff001feec6 = t681;
    *(uint8_t*)0x7fff001feec5 = t682;
    *(uint8_t*)0x7fff001feec4 = t683;
    *(uint8_t*)0x7fff001feec3 = t684;
    *(uint8_t*)0x7fff001feec2 = t685;
    *(uint8_t*)0x7fff001feec1 = t686;
    *(uint64_t*)0x7fff001feec0 = v7457;

    // 0x18048a235: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t687;
    *(uint8_t*)0x7fff001fed96 = t688;
    *(uint8_t*)0x7fff001fed95 = t689;
    *(uint8_t*)0x7fff001fed94 = t690;
    *(uint8_t*)0x7fff001fed93 = t691;
    *(uint8_t*)0x7fff001fed92 = t692;
    *(uint8_t*)0x7fff001fed91 = t693;
    *(uint64_t*)0x7fff001fed90 = v6559;

    // 0x18048a245: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = t694;

    // 0x18048a24f: and ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t695;

    // 0x18048a252: add ecx, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t696;

    // 0x18048a295: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t697;
    *(uint8_t*)0x7fff001feee6 = t698;
    *(uint8_t*)0x7fff001feee5 = t699;
    *(uint8_t*)0x7fff001feee4 = t700;
    *(uint8_t*)0x7fff001feee3 = t701;
    *(uint8_t*)0x7fff001feee2 = t702;
    *(uint8_t*)0x7fff001feee1 = t703;
    *(uint64_t*)0x7fff001feee0 = v7610;

    // 0x18048a2c7: movzx eax, cl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x18048a312: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t706;
    *(uint8_t*)0x7fff001fef36 = t707;
    *(uint8_t*)0x7fff001fef35 = t708;
    *(uint8_t*)0x7fff001fef34 = t709;
    *(uint8_t*)0x7fff001fef33 = t710;
    *(uint8_t*)0x7fff001fef32 = t711;
    *(uint8_t*)0x7fff001fef31 = t712;
    *(uint64_t*)0x7fff001fef30 = v7703;

    // 0x18048a319: mov qword ptr [r14 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t713;
    *(uint8_t*)0x7fff001fef8e = t714;
    *(uint8_t*)0x7fff001fef8d = t715;
    *(uint8_t*)0x7fff001fef8c = t716;
    *(uint8_t*)0x7fff001fef8b = t717;
    *(uint8_t*)0x7fff001fef8a = t718;
    *(uint8_t*)0x7fff001fef89 = t719;
    *(uint64_t*)0x7fff001fef88 = v7782;

    // 0x18048a327: shl edx, 0x19
    *(bytes<0>*)<sym> = t720;

    // 0x18048a32a: or edx, r15d
    *(bytes<0>*)<sym> = t721;

    // 0x18048a336: shr edx, cl
    *(bytes<0>*)<sym> = t722;

    // 0x18048a387: mov r9d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t564;

    // 0x18048a3c4: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t723;
    *(uint8_t*)0x7fff001fef86 = t724;
    *(uint8_t*)0x7fff001fef85 = t725;
    *(uint8_t*)0x7fff001fef84 = t726;
    *(uint8_t*)0x7fff001fef83 = t727;
    *(uint8_t*)0x7fff001fef82 = t728;
    *(uint8_t*)0x7fff001fef81 = t729;
    *(uint64_t*)0x7fff001fef80 = v7774;

    // 0x18048a3f3: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t730;
    *(uint8_t*)0x7fff001fefb6 = t731;
    *(uint8_t*)0x7fff001fefb5 = t732;
    *(uint8_t*)0x7fff001fefb4 = t733;
    *(uint8_t*)0x7fff001fefb3 = t734;
    *(uint8_t*)0x7fff001fefb2 = t735;
    *(uint8_t*)0x7fff001fefb1 = t736;
    *(uint64_t*)0x7fff001fefb0 = v7909;

    // 0x18048a3fa: mov qword ptr [r14 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v8080;

    // 0x18048a401: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8072;

    // 0x18048a463: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8209;

    // 0x1804060db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1804060e0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t737;

    // 0x1804060e8: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1804060ed;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v8490;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v8494;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8504;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v8510;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t759;
    *(uint8_t*)0x7fff001fefd6 = t760;
    *(uint8_t*)0x7fff001fefd5 = t761;
    *(uint8_t*)0x7fff001fefd4 = t762;
    *(uint8_t*)0x7fff001fefd3 = t763;
    *(uint8_t*)0x7fff001fefd2 = t764;
    *(uint8_t*)0x7fff001fefd1 = t765;
    *(uint64_t*)0x7fff001fefd0 = v8468;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t766;
    *(uint8_t*)0x7fff001fefce = t767;
    *(uint8_t*)0x7fff001fefcd = t768;
    *(uint8_t*)0x7fff001fefcc = t769;
    *(uint8_t*)0x7fff001fefcb = t770;
    *(uint8_t*)0x7fff001fefca = t771;
    *(uint8_t*)0x7fff001fefc9 = t772;
    *(uint64_t*)0x7fff001fefc8 = v8502;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;
```
