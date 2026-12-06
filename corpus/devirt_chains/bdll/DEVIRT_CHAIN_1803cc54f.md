# Devirtualized pseudocode — chain bdll_1803cc54f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cc54f` |
| seed | `0x8f88d09991397eb` |
| insns_emulated | `4000` |
| expected_insns | `1207` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1556` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 6766 |
| stmts after lifting | 7885 |
| constant-only writes before fold | 6835 |
| constant-only writes after fold  | 6835 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6153 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xed99dc5d342a1f99
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1558
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2862)
    t2 = (v2969 + v2976)
    t3 = (v3011 + v3003)
    t4 = (v3034 ^ v2055)
    t5 = (v3312 - v3325)
    t6 = (v3619 + v3582)
    t7 = zext<?>(v3643)
    t8 = zext<?>(v3646)
    t9 = zext<?>(v3654)
   t10 = zext<?>(v3657)
   t11 = (v3665 >> 0x1d)
   t12 = zext<?>(v3674)
   t13 = zext<?>(v3677)
   t14 = zext<?>(v3693)
   t15 = zext<?>(v3696)
   t16 = (v3697 << 0x1d)
   t17 = (v3658 | v3707)
   t18 = zext<?>(v3721)
   t19 = (v3729 >> 0x3a)
   t20 = zext<?>(v3750)
   t21 = concat(extract<63:8>(v3751), (extract<7:0>(v3731) + zext<?>(v3740)))
   t22 = (v3714 & v3893)
   t23 = (v3895 + v3611)
   t24 = zext<?>(v3911)
   t25 = (v3912 << 0x3a)
   t26 = (v3902 + v3914)
   t27 = (v3921 - v3635)
   t28 = (v3950 - v3635)
   t29 = (v3986 + v3978)
   t30 = (v3635 + v3601)
   t31 = zext<?>(v4304)
   t32 = zext<?>(v4313)
   t33 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4338)
   t35 = (v4347 << 0x1d)
   t36 = (v4314 | v4349)
   t37 = concat(extract<63:8>(v4339), ((v4368 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((v4330 == 1) ? 0x1 : 0x0) & ((v4368 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((((v4330 == 1) ? 0x1 : 0x0) & ((v4368 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3731)))
   t40 = zext<?>(v4388)
   t41 = (v4389 << 0x3a)
   t42 = (v4356 & v4174)
   t43 = (v4459 | v4391)
   t44 = (v4866 ^ v4862)
   t45 = (v4868 * v4862)
   t46 = (v4879 >> 0x3c)
   t47 = (v4888 >> 0x20)
   t48 = zext<?>(v4901)
   t49 = (v4894 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
   t50 = (v4904 ^ v4875)
   t51 = (v4920 ^ v4918)
   t52 = (v4922 * v4918)
   t53 = (v4933 >> 0x3c)
   t54 = (v4942 >> 0x20)
   t55 = zext<?>(v4953)
   t56 = (v4946 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t57 = (v4911 * v4862)
   t58 = (v4956 ^ v4929)
   t59 = (v4967 * v4918)
   t60 = (v4963 ^ v4974)
   t61 = (v4987 ^ v4985)
   t62 = (v4989 * v4985)
   t63 = (v5000 >> 0x3c)
   t64 = (v5009 >> 0x20)
   t65 = zext<?>(v5020)
   t66 = (v5013 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t67 = (v5030 ^ v4978)
   t68 = (v5023 ^ v4996)
   t69 = (v5039 * v4985)
   t70 = (v5046 ^ v4974)
   t71 = (v5059 ^ v5057)
   t72 = (v5061 * v5057)
   t73 = (v5072 >> 0x3c)
   t74 = (v5081 >> 0x20)
   t75 = zext<?>(v5092)
   t76 = (v5085 >> (zext<64>(extract<7:0>(v5074)) & 0x3f))
   t77 = (v5102 ^ v5050)
   t78 = (v5104 | v5032)
   t79 = (v5095 ^ v5068)
   t80 = (v5118 * v5057)
   t81 = (v5125 ^ v4974)
   t82 = (v5136 ^ v5129)
   t83 = (v5138 | v5111)
   t84 = concat(0x0, ((v5234 == 0) ? 0x1 : 0x0))
   t85 = zext<?>(v5304)
   t86 = (v5359 * v5305)
   t87 = (v5367 + v5341)
   t88 = (v5383 ^ v5381)
   t89 = (v5385 * v5381)
   t90 = (v5396 >> 0x3c)
   t91 = (v5422 >> 0x26)
   t92 = zext<?>(v5433)
   t93 = (v5426 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
   t94 = (v5436 ^ v5392)
   t95 = (v5452 ^ v5450)
   t96 = (v5454 * v5450)
   t97 = (v5465 >> 0x3c)
   t98 = (v5474 >> 0x26)
   t99 = zext<?>(v5485)
  t100 = (v5478 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t101 = (v5443 * v5381)
  t102 = (v5488 ^ v5461)
  t103 = (v5499 * v5450)
  t104 = (v5523 - v5379)
  t105 = (v5495 ^ v5506)
  t106 = concat(0x55bb14b055d311, ((v5567 == 1) ? 0x1 : 0x0))
  t107 = (v5577 ^ v5575)
  t108 = (v5579 * v5575)
  t109 = (v5590 >> 0x3c)
  t110 = (v5599 >> 0x26)
  t111 = zext<?>(v5610)
  t112 = (v5603 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
  t113 = (v5613 ^ v5586)
  t114 = (v5620 * v5575)
  t115 = (v5627 ^ v5506)
  t116 = concat(0x0, ((v5653 == 1) ? 0x1 : 0x0))
  t117 = (v5672 ^ v5670)
  t118 = (v5674 * v5670)
  t119 = (v5685 >> 0x3c)
  t120 = (v5694 >> 0x26)
  t121 = zext<?>(v5705)
  t122 = (v5698 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t123 = (v5708 ^ v5681)
  t124 = (v5715 * v5670)
  t125 = zext<?>(v5726)
  t126 = concat(extract<63:8>(v5727), (((v5567 == 1) ? 0x1 : 0x0) & ((v5653 == 1) ? 0x1 : 0x0)))
  t127 = concat(extract<63:8>(v5727), 0x0)
  t128 = (v5722 ^ v5506)
  t129 = concat(0x0, ((v5765 == 1) ? 0x1 : 0x0))
  t130 = (v5778 ^ v5776)
  t131 = (v5780 * v5776)
  t132 = (v5791 >> 0x3c)
  t133 = (v5800 >> 0x26)
  t134 = zext<?>(v5811)
  t135 = (v5804 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t136 = (v5814 ^ v5787)
  t137 = (v5821 * v5776)
  t138 = (v5828 ^ v5506)
  t139 = (v5850 - v5379)
  t140 = (v5896 ^ v5894)
  t141 = (v5898 * v5894)
  t142 = (v5909 >> 0x3c)
  t143 = (v5935 >> 0x2a)
  t144 = zext<?>(v5946)
  t145 = (v5939 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
  t146 = (v5956 + v5873)
  t147 = (v5949 ^ v5905)
  t148 = (v5966 * v5894)
  t149 = (v5979 ^ v5977)
  t150 = (v5983 * v5977)
  t151 = (v5994 >> 0x3c)
  t152 = (v6003 >> 0x2a)
  t153 = zext<?>(v6014)
  t154 = (v6007 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
  t155 = (v6017 ^ v5990)
  t156 = (v6024 * v5977)
  t157 = (v6080 - v6072)
  t158 = (v5973 ^ v6031)
  t159 = concat(0x0, ((v6129 == 1) ? 0x1 : 0x0))
  t160 = (v6146 ^ v6144)
  t161 = (v6150 * v6144)
  t162 = (v6161 >> 0x3c)
  t163 = (v6170 >> 0x2a)
  t164 = zext<?>(v6181)
  t165 = (v6174 >> (zext<64>(extract<7:0>(v6163)) & 0x3f))
  t166 = (v6184 ^ v6157)
  t167 = (v6191 * v6144)
  t168 = (v6198 ^ v6031)
  t169 = concat(0x0, ((v6224 == 1) ? 0x1 : 0x0))
  t170 = (v6237 ^ v6235)
  t171 = (v6239 * v6235)
  t172 = (v6250 >> 0x3c)
  t173 = (v6259 >> 0x2a)
  t174 = zext<?>(v6270)
  t175 = (v6263 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t176 = (v6273 ^ v6246)
  t177 = (v6280 * v6235)
  t178 = zext<?>(v6291)
  t179 = concat(extract<63:8>(v6292), (((v6129 == 1) ? 0x1 : 0x0) & ((v6224 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v6292), 0x0)
  t181 = (v6287 ^ v6031)
  t182 = concat(0x0, ((v6330 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6334)
  t184 = (v6148 ^ v6344)
  t185 = (v6346 * v6344)
  t186 = (v6357 >> 0x3c)
  t187 = (v6366 >> 0x2a)
  t188 = zext<?>(v6377)
  t189 = (v6370 >> (zext<64>(extract<7:0>(v6359)) & 0x3f))
  t190 = (v6380 ^ v6353)
  t191 = (v6387 * v6344)
  t192 = (v6394 ^ v6031)
  t193 = (v6416 - v5379)
  t194 = (v6450 + v6442)
  t195 = (v6072 + v3761)
  t196 = (v6476 + v6468)
  t197 = zext<?>(v6599)
  t198 = (v6600 ^ v6563)
  t199 = (v6602 & v6544)
  t200 = concat(extract<63:8>(v6609), 0x1)
  t201 = concat(extract<63:8>(v6609), 0xb7)
  t202 = (v6687 - v6681)
  t203 = (v6758 - v6765)
  t204 = (v6775 + v6767)
  t205 = (v6777 * v5305)
  t206 = (v6765 + v6840)
  t207 = -(v6852)
  t208 = (v7096 - v6852)
  t209 = -(v7108)
  t210 = (v7219 * v7215)
  t211 = (v7225 * v7215)
  t212 = (v7221 + v7213)
  t213 = (v7239 - v7213)
  t214 = (v7270 + v7241)
  t215 = (v7272 * v7280)
  t216 = (v7231 + v7282)
  t217 = (v7294 + v7241)
  t218 = (v7262 ^ v7321)
  t219 = (v7323 >> 0x25)
  t220 = (v7337 - v7282)
  t221 = (v7227 - v7282)
  t222 = (v7241 + v7330)
  t223 = (v7355 - v7282)
  t224 = (v7532 * v7530)
  t225 = (v7538 + v7534)
  t226 = (v7540 * v2840)
  t227 = (v7563 * v7565)
  t228 = (v7592 - v7588)
  t229 = (v7652 - v7654)
  t230 = (v7664 + v7654)
  t231 = (v7687 - v7330)
  t232 = (v7697 + v7330)
  t233 = zext<?>(v7917)
  t234 = concat(extract<63:8>(v7920), (((v6330 == 1) ? 0x1 : 0x0) & v6141))
  t235 = concat(extract<63:8>(v7920), 0x0)
  t236 = zext<?>(v8121)
  t237 = concat(extract<63:8>(v8122), (((v5765 == 1) ? 0x1 : 0x0) & ((v5567 == 1) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v8122), 0x0)
  t239 = (v8140 + v5832)
  t240 = zext<?>(v8164)
  t241 = concat(extract<63:8>(v8165), 0x0)
  t242 = zext<?>(v8176)
  t243 = concat(extract<63:8>(v8177), (extract<7:0>(v8148) - 0x9f))
  t244 = concat(extract<63:16>(v8177), 0x0)
  t245 = zext<?>(v8191)
  t246 = (v8196 + v6398)
  t247 = (v8148 >> 0x8)
  t248 = (v8308 - v8300)
  t249 = zext<?>(v8327)
  t250 = concat(extract<63:8>(v8328), (((v6224 == 1) ? 0x1 : 0x0) & v6341))
  t251 = concat(extract<63:8>(v8328), 0x0)
  t252 = zext<?>(v8364)
  t253 = (v8204 >> 0x8)
  t254 = (v8367 - v8300)
  t255 = concat(extract<63:8>(v8365), (extract<7:0>(v8204) - 0x9f))
  t256 = concat(extract<63:16>(v8365), 0x0)
  t257 = (v8531 * v5305)
  t258 = (v8521 - v8539)
  t259 = (v8551 + v8543)
  t260 = (v8573 + v8565)
  t261 = (v8595 + v8587)
  t262 = (v8617 + v8609)
  t263 = (v8639 + v8539)
  t264 = (v8687 + v8679)
  t265 = (v8689 + v6512)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2247)
  t323 = extract<55:48>(v2247)
  t324 = extract<47:40>(v2247)
  t325 = extract<39:32>(v2247)
  t326 = extract<31:24>(v2247)
  t327 = extract<23:16>(v2247)
  t328 = extract<15:8>(v2247)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2976)
  t351 = extract<55:48>(v2976)
  t352 = extract<47:40>(v2976)
  t353 = extract<39:32>(v2976)
  t354 = extract<31:24>(v2976)
  t355 = extract<23:16>(v2976)
  t356 = extract<15:8>(v2976)
  t357 = extract<63:56>(v3042)
  t358 = extract<55:48>(v3042)
  t359 = extract<47:40>(v3042)
  t360 = extract<39:32>(v3042)
  t361 = extract<31:24>(v3042)
  t362 = extract<23:16>(v3042)
  t363 = extract<15:8>(v3042)
  t364 = extract<63:56>(v3312)
  t365 = extract<55:48>(v3312)
  t366 = extract<47:40>(v3312)
  t367 = extract<39:32>(v3312)
  t368 = extract<31:24>(v3312)
  t369 = extract<23:16>(v3312)
  t370 = extract<15:8>(v3312)
  t371 = extract<31:0>(v3641)
  t372 = (v3643 & 0x1fffffff)
  t373 = extract<31:0>((0x21e8 + v3641))
  t374 = (v3654 & 0x1fffffff)
  t375 = extract<31:0>(v3667)
  t376 = (v3674 & 0x1fffffff)
  t377 = (v3657 - v3646)
  t378 = (v3693 + zext<?>(v3687))
  t379 = (v3696 & 0x1fffffff)
  t380 = (v3721 - v3677)
  t381 = extract<31:0>(v3731)
  t382 = extract<63:56>(v3774)
  t383 = extract<55:48>(v3774)
  t384 = extract<47:40>(v3774)
  t385 = extract<39:32>(v3774)
  t386 = extract<31:24>(v3774)
  t387 = extract<23:16>(v3774)
  t388 = extract<15:8>(v3774)
  t389 = extract<63:56>(v3787)
  t390 = extract<55:48>(v3787)
  t391 = extract<47:40>(v3787)
  t392 = extract<39:32>(v3787)
  t393 = extract<31:24>(v3787)
  t394 = extract<23:16>(v3787)
  t395 = extract<15:8>(v3787)
  t396 = extract<63:56>(v3800)
  t397 = extract<55:48>(v3800)
  t398 = extract<47:40>(v3800)
  t399 = extract<39:32>(v3800)
  t400 = extract<31:24>(v3800)
  t401 = extract<23:16>(v3800)
  t402 = extract<15:8>(v3800)
  t403 = extract<63:56>(v3813)
  t404 = extract<55:48>(v3813)
  t405 = extract<47:40>(v3813)
  t406 = extract<39:32>(v3813)
  t407 = extract<31:24>(v3813)
  t408 = extract<23:16>(v3813)
  t409 = extract<15:8>(v3813)
  t410 = extract<63:56>(v3826)
  t411 = extract<55:48>(v3826)
  t412 = extract<47:40>(v3826)
  t413 = extract<39:32>(v3826)
  t414 = extract<31:24>(v3826)
  t415 = extract<23:16>(v3826)
  t416 = extract<15:8>(v3826)
  t417 = (extract<7:0>(v3731) + zext<?>(v3740))
  t418 = zext<?>(v3910)
  t419 = (extract<31:0>(v4302) + 0x21a0)
  t420 = (v4304 & 0x1fffffff)
  t421 = (v4313 - 0x21a0)
  t422 = (extract<31:0>(v3667) + extract<31:0>(v4336))
  t423 = (v4338 & 0x1fffffff)
  t424 = ((((v4330 == 1) ? 0x1 : 0x0) & ((v4368 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3731))
  t425 = zext<?>(v4387)
  t426 = extract<63:56>(v4466)
  t427 = extract<55:48>(v4466)
  t428 = extract<47:40>(v4466)
  t429 = extract<39:32>(v4466)
  t430 = extract<31:24>(v4466)
  t431 = extract<23:16>(v4466)
  t432 = extract<15:8>(v4466)
  t433 = extract<31:0>(v4881)
  t434 = extract<31:0>(v4935)
  t435 = extract<31:0>(v5002)
  t436 = extract<31:0>(v5074)
  t437 = (extract<31:0>(v5238) & 0x1)
  t438 = extract<63:56>(v5305)
  t439 = extract<55:48>(v5305)
  t440 = extract<47:40>(v5305)
  t441 = extract<39:32>(v5305)
  t442 = extract<31:24>(v5304)
  t443 = extract<23:16>(v5304)
  t444 = extract<15:8>(v5304)
  t445 = extract<31:0>(v5398)
  t446 = extract<31:0>(v5467)
  t447 = (v5552 - v5559)
  t448 = ((v5567 == 1) ? 0x1 : 0x0)
  t449 = extract<31:0>(v5592)
  t450 = (v5631 - v5638)
  t451 = extract<31:0>(v5687)
  t452 = extract<31:0>(v5569)
  t453 = (v5743 - v5750)
  t454 = ((v5765 == 1) ? 0x1 : 0x0)
  t455 = extract<31:0>(v5767)
  t456 = extract<31:0>(v5793)
  t457 = extract<63:56>(v5832)
  t458 = extract<55:48>(v5832)
  t459 = extract<47:40>(v5832)
  t460 = extract<39:32>(v5832)
  t461 = extract<31:24>(v5832)
  t462 = extract<23:16>(v5832)
  t463 = extract<15:8>(v5832)
  t464 = extract<63:56>(v5379)
  t465 = extract<55:48>(v5379)
  t466 = extract<47:40>(v5379)
  t467 = extract<39:32>(v5379)
  t468 = extract<31:24>(v5379)
  t469 = extract<23:16>(v5379)
  t470 = extract<15:8>(v5379)
  t471 = extract<31:0>(v5911)
  t472 = extract<31:0>(v5996)
  t473 = (v6107 - v6114)
  t474 = extract<31:0>(v6163)
  t475 = (v6202 - v6209)
  t476 = ((v6224 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v6226)
  t478 = extract<31:0>(v6252)
  t479 = extract<31:0>(v6131)
  t480 = (v6308 - v6315)
  t481 = extract<31:0>(v6332)
  t482 = ((v6330 == 1) ? 0x1 : 0x0)
  t483 = extract<31:0>(v6359)
  t484 = extract<63:56>(v6398)
  t485 = extract<55:48>(v6398)
  t486 = extract<47:40>(v6398)
  t487 = extract<39:32>(v6398)
  t488 = extract<31:24>(v6398)
  t489 = extract<23:16>(v6398)
  t490 = extract<15:8>(v6398)
  t491 = extract<63:56>(v6512)
  t492 = extract<55:48>(v6512)
  t493 = extract<47:40>(v6512)
  t494 = extract<39:32>(v6512)
  t495 = extract<31:24>(v6512)
  t496 = extract<23:16>(v6512)
  t497 = extract<15:8>(v6512)
  t498 = extract<31:0>(v3826)
  t499 = extract<63:56>(v6609)
  t500 = extract<55:48>(v6609)
  t501 = extract<47:40>(v6609)
  t502 = extract<39:32>(v6609)
  t503 = extract<31:24>(v6609)
  t504 = extract<23:16>(v6609)
  t505 = extract<15:8>(v6609)
  t506 = extract<63:56>(v6737)
  t507 = extract<55:48>(v6737)
  t508 = extract<47:40>(v6737)
  t509 = extract<39:32>(v6737)
  t510 = extract<31:24>(v6737)
  t511 = extract<23:16>(v6737)
  t512 = extract<15:8>(v6737)
  t513 = extract<63:56>(v6935)
  t514 = extract<55:48>(v6935)
  t515 = extract<47:40>(v6935)
  t516 = extract<39:32>(v6935)
  t517 = extract<31:24>(v6935)
  t518 = extract<23:16>(v6935)
  t519 = extract<15:8>(v6935)
  t520 = extract<63:56>(v7016)
  t521 = extract<55:48>(v7016)
  t522 = extract<47:40>(v7016)
  t523 = extract<39:32>(v7016)
  t524 = extract<31:24>(v7016)
  t525 = extract<23:16>(v7016)
  t526 = extract<15:8>(v7016)
  t527 = extract<63:56>(v7029)
  t528 = extract<55:48>(v7029)
  t529 = extract<47:40>(v7029)
  t530 = extract<39:32>(v7029)
  t531 = extract<31:24>(v7029)
  t532 = extract<23:16>(v7029)
  t533 = extract<15:8>(v7029)
  t534 = extract<63:56>(v7192)
  t535 = extract<55:48>(v7192)
  t536 = extract<47:40>(v7192)
  t537 = extract<39:32>(v7192)
  t538 = extract<31:24>(v7192)
  t539 = extract<23:16>(v7192)
  t540 = extract<15:8>(v7192)
  t541 = extract<63:56>(v7459)
  t542 = extract<55:48>(v7459)
  t543 = extract<47:40>(v7459)
  t544 = extract<39:32>(v7459)
  t545 = extract<31:24>(v7459)
  t546 = extract<23:16>(v7459)
  t547 = extract<15:8>(v7459)
  t548 = extract<63:56>(v7548)
  t549 = extract<55:48>(v7548)
  t550 = extract<47:40>(v7548)
  t551 = extract<39:32>(v7548)
  t552 = extract<31:24>(v7548)
  t553 = extract<23:16>(v7548)
  t554 = extract<15:8>(v7548)
  t555 = extract<63:56>(v7622)
  t556 = extract<55:48>(v7622)
  t557 = extract<47:40>(v7622)
  t558 = extract<39:32>(v7622)
  t559 = extract<31:24>(v7622)
  t560 = extract<23:16>(v7622)
  t561 = extract<15:8>(v7622)
  t562 = extract<63:56>(v7668)
  t563 = extract<55:48>(v7668)
  t564 = extract<47:40>(v7668)
  t565 = extract<39:32>(v7668)
  t566 = extract<31:24>(v7668)
  t567 = extract<23:16>(v7668)
  t568 = extract<15:8>(v7668)
  t569 = extract<63:56>(v7701)
  t570 = extract<55:48>(v7701)
  t571 = extract<47:40>(v7701)
  t572 = extract<39:32>(v7701)
  t573 = extract<31:24>(v7701)
  t574 = extract<23:16>(v7701)
  t575 = extract<15:8>(v7701)
  t576 = extract<31:0>(v8131)
  t577 = extract<31:0>(v8148)
  t578 = extract<31:0>(v8187)
  t579 = extract<31:0>(v8204)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a49193: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180db5914: mov rbp, rsp
    rbp = v2770;

    // 0x180db591e: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180db5926: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180db5955: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180db59be: mov rdx, rcx
    rdx = v2952;

    // 0x180db59d2: sub rsi, rdi
    rsi = t1;

    // 0x180db59dc: add rax, rsi
    rax = t2;

    // 0x180db59df: sub rax, rbx
    rax = v2995;

    // 0x180db59ec: add rcx, rax
    rcx = t3;

    // 0x180db59ef: mov rsi, rcx
    rsi = v3013;

    // 0x180db5a0c: xor rcx, qword ptr [r12 + 0xa0]
    rcx = t4;

    // 0x180db5a58: mov rdi, r8
    rdi = v2794;

    // 0x180db5a69: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180db5a86: mov r11, r9
    r11 = v3170;

    // 0x180db5a89: xor r11, rdx
    r11 = v3172;

    // 0x180db5a90: mov rsi, r11
    rsi = v3183;

    // 0x180db5aa2: mov rdi, r11
    rdi = v3183;

    // 0x180db5aad: shr rdi, cl
    rdi = v3217;

    // 0x180db5aba: mov r14, r9
    r14 = v3170;

    // 0x180db5abd: xor r14, rax
    r14 = v3233;

    // 0x180db5ac4: mov rsi, r14
    rsi = v3244;

    // 0x180db5acb: mov r8, r12
    r8 = v2673;

    // 0x180db5ad5: mov r12, r14
    r12 = v3244;

    // 0x180db5af1: mov r14, qword ptr [r8 + 8]
    r14 = v2059;

    // 0x180db5b00: sub r14, r13
    r14 = t5;

    // 0x180db5b22: mov rax, r9
    rax = v3170;

    // 0x180db5b29: mov rsi, r9
    rsi = v3170;

    // 0x180db5b2c: xor rsi, r8
    rsi = v3361;

    // 0x180db5b33: mov r11, rsi
    r11 = v3385;

    // 0x180db5b3a: mov r12, rsi
    r12 = v3385;

    // 0x180db5b5a: mov r8, rdi
    r8 = v3297;

    // 0x180db5b81: xor rax, rdi
    rax = v3476;

    // 0x180db5b88: mov rsi, rax
    rsi = v3485;

    // 0x180db5b8f: mov r12, rax
    r12 = v3485;

    // 0x180db5bce: imul rax, r14
    rax = v3327;

    // 0x180db5bd2: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x180db5bd9: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x180db5bf7: add r13, rax
    r13 = t6;

    // 0x180db5bfa: imul r13, qword ptr [rbp - 0x90]
    r13 = v3627;

    // 0x180db5c07: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3312;

    // 0x180db5c0b: mov eax, edi
    rax = t7;

    // 0x180db5c0d: and eax, edx
    rax = t8;

    // 0x180db5c0f: lea r11d, [rdi + 0x21e8]
    r11 = t9;

    // 0x180db5c16: and r11d, edx
    r11 = t10;

    // 0x180db5c19: mov rcx, rdi
    rcx = v3641;

    // 0x180db5c1c: shr rcx, 0x1d
    rcx = t11;

    // 0x180db5c20: mov r14d, ecx
    r14 = t12;

    // 0x180db5c23: and r14d, edx
    r14 = t13;

    // 0x180db5c29: mov eax, ecx
    rax = t14;

    // 0x180db5c2b: adc eax, 0
    rax = t15;

    // 0x180db5c2e: mov esi, eax
    rsi = t15;

    // 0x180db5c30: shl rax, 0x1d
    rax = t16;

    // 0x180db5c34: or r11, rax
    r11 = t17;

    // 0x180db5c37: and esi, edx
    rsi = t18;

    // 0x180db5c39: mov rax, rdi
    rax = v3641;

    // 0x180db5c3c: shr rax, 0x3a
    rax = t19;

    // 0x180db5c4a: lea rsi, [rbx + rdx]
    rsi = v3746;

    // 0x180db5c4e: mov ebx, eax
    rbx = t20;

    // 0x180db5c50: adc bl, 0
    rbx = t21;

    // 0x180db5c53: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x180db5c5d: mov rdx, qword ptr [r8 + 0x38]
    rdx = v2050;

    // 0x180db5c68: mov rdx, qword ptr [r8 + 0x78]
    rdx = v2048;

    // 0x180db5c73: mov rdx, qword ptr [r8 + 0x80]
    rdx = v2049;

    // 0x180db5c81: mov rdx, qword ptr [r8 + 0xc8]
    rdx = v2051;

    // 0x180db5c8f: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v2247;

    // 0x180db5cc7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3060;

    // 0x180db5cdd: and r11, r8
    r11 = t22;

    // 0x180db5ce0: add r11, r12
    r11 = t23;

    // 0x180db5ce3: movzx esi, bl
    rsi = t24;

    // 0x180db5ce6: shl rsi, 0x3a
    rsi = t25;

    // 0x180db5cea: add r11, rsi
    r11 = t26;

    // 0x180db5cf7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x180db5cfe: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2840;

    // 0x180db5d0b: sub r11, r13
    r11 = t27;

    // 0x180db5d13: sub rbx, r13
    rbx = t28;

    // 0x180db5d16: sub rbx, r11
    rbx = v3970;

    // 0x180db5d23: add rsi, rbx
    rsi = t29;

    // 0x180db5d26: add r13, r10
    r13 = t30;

    // 0x180db5d29: add r13, r11
    r13 = v3996;

    // 0x180db5d2c: mov r12, qword ptr [rbp - 0x70]
    r12 = v2952;

    // 0x180db5d34: add r13, rsi
    r13 = v4004;

    // 0x180db5d5d: mov r10, rdx
    r10 = v4028;

    // 0x180db5d60: mov rdi, rdx
    rdi = v4028;

    // 0x180db5d8e: or r15, rsi
    r15 = v4052;

    // 0x180db5d94: mov rsi, rdi
    rsi = v4061;

    // 0x180db5da9: mov r14, r8
    r14 = v3893;

    // 0x180db5db9: add r15, rsi
    r15 = v4185;

    // 0x180db5de5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2976;

    // 0x180db5df7: mov rdx, rdi
    rdx = v4061;

    // 0x180db5e18: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3312;

    // 0x180db5e1c: add edx, esi
    rdx = t31;

    // 0x180db5e1e: and edx, r11d
    rdx = t32;

    // 0x180db5e25: setb bl
    rbx = t33;

    // 0x180db5e28: add ecx, ebx
    rcx = t34;

    // 0x180db5e2a: mov rsi, rcx
    rsi = v4339;

    // 0x180db5e2d: shl rsi, 0x1d
    rsi = t35;

    // 0x180db5e31: or rdx, rsi
    rdx = t36;

    // 0x180db5e3a: sete cl
    rcx = t37;

    // 0x180db5e3d: and bl, cl
    rbx = t38;

    // 0x180db5e3f: add bl, al
    rbx = t39;

    // 0x180db5e41: movzx eax, bl
    rax = t40;

    // 0x180db5e44: shl rax, 0x3a
    rax = t41;

    // 0x180db5e52: mov r11, rdi
    r11 = v4061;

    // 0x180db5e55: xor r11, r10
    r11 = v4398;

    // 0x180db5e5c: mov rsi, r11
    rsi = v4409;

    // 0x180db5e6c: mov r8, r11
    r8 = v4409;

    // 0x180db5e79: and rdx, r14
    rdx = t42;

    // 0x180db5e7c: or rdx, rax
    rdx = t43;

    // 0x180db5e97: mov r10, rdi
    r10 = v4061;

    // 0x180db5e9a: xor r10, rax
    r10 = v4495;

    // 0x180db5ea1: mov rsi, r10
    rsi = v4506;

    // 0x180db5ea8: mov rdx, r10
    rdx = v4506;

    // 0x180db5ec6: mov r10, rdi
    r10 = v4061;

    // 0x180db5ec9: mov r14, rdi
    r14 = v4061;

    // 0x180db5ecc: xor r10, rax
    r10 = v4550;

    // 0x180db5ed3: mov rsi, r10
    rsi = v4563;

    // 0x180db5eda: mov r11, r10
    r11 = v4563;

    // 0x180db5f27: mov r11, r14
    r11 = v4554;

    // 0x180db5f2a: mov r15, r14
    r15 = v4554;

    // 0x180db5f34: xor r11, rax
    r11 = v4658;

    // 0x180db5f3b: mov rsi, r11
    rsi = v4682;

    // 0x180db5f42: mov r14, r11
    r14 = v4682;

    // 0x180db5f6b: mov rdx, rcx
    rdx = v4750;

    // 0x180db5f7f: mov r11, r15
    r11 = v4662;

    // 0x180db5f82: xor r11, rax
    r11 = v4765;

    // 0x180db5f89: mov rsi, r11
    rsi = v4776;

    // 0x180db5f90: mov r14, r11
    r14 = v4776;

    // 0x180db5fcf: mov r15, qword ptr [rbp - 0x18]
    r15 = v3312;

    // 0x180db5fd3: mov rax, r15
    rax = v4864;

    // 0x180db5fd6: xor rax, r12
    rax = t44;

    // 0x180db5fd9: imul rax, r12
    rax = t45;

    // 0x180db5fdd: mov rsi, rax
    rsi = v4875;

    // 0x180db5fe0: shr rsi, 0x3c
    rsi = t46;

    // 0x180db5fe4: mov r11, rax
    r11 = v4875;

    // 0x180db5fee: shr r11, cl
    r11 = t47;

    // 0x180db5ff1: mov ecx, esi
    rcx = t48;

    // 0x180db5ff3: shr r11, cl
    r11 = t49;

    // 0x180db5ff6: xor r11, rax
    r11 = t50;

    // 0x180db6003: mov r14, r15
    r14 = v4864;

    // 0x180db6006: xor r14, rax
    r14 = t51;

    // 0x180db6009: imul r14, rax
    r14 = t52;

    // 0x180db600d: mov rsi, r14
    rsi = v4929;

    // 0x180db6010: shr rsi, 0x3c
    rsi = t53;

    // 0x180db6014: mov r8, r14
    r8 = v4929;

    // 0x180db601a: shr r8, cl
    r8 = t54;

    // 0x180db601d: mov ecx, esi
    rcx = t55;

    // 0x180db601f: shr r8, cl
    r8 = t56;

    // 0x180db6022: imul r11, r12
    r11 = t57;

    // 0x180db6026: xor r8, r14
    r8 = t58;

    // 0x180db6029: imul r8, rax
    r8 = t59;

    // 0x180db602d: xor r11, r8
    r11 = t60;

    // 0x180db603a: mov rsi, r15
    rsi = v4864;

    // 0x180db603d: xor rsi, r14
    rsi = t61;

    // 0x180db6040: imul rsi, r14
    rsi = t62;

    // 0x180db6044: mov rax, rsi
    rax = v4996;

    // 0x180db6047: shr rax, 0x3c
    rax = t63;

    // 0x180db604b: mov r12, rsi
    r12 = v4996;

    // 0x180db6051: shr r12, cl
    r12 = t64;

    // 0x180db6054: mov ecx, eax
    rcx = t65;

    // 0x180db6056: shr r12, cl
    r12 = t66;

    // 0x180db6063: xor rax, r11
    rax = t67;

    // 0x180db6066: xor r12, rsi
    r12 = t68;

    // 0x180db6069: imul r12, r14
    r12 = t69;

    // 0x180db606d: xor r12, r8
    r12 = t70;

    // 0x180db607a: mov rsi, r15
    rsi = v4864;

    // 0x180db607d: xor rsi, r11
    rsi = t71;

    // 0x180db6080: imul rsi, r11
    rsi = t72;

    // 0x180db6084: mov rbx, rsi
    rbx = v5068;

    // 0x180db6087: shr rbx, 0x3c
    rbx = t73;

    // 0x180db608b: mov r14, rsi
    r14 = v5068;

    // 0x180db6091: shr r14, cl
    r14 = t74;

    // 0x180db6094: mov ecx, ebx
    rcx = t75;

    // 0x180db6096: shr r14, cl
    r14 = t76;

    // 0x180db60a3: xor rcx, r12
    rcx = t77;

    // 0x180db60a6: or rcx, rax
    rcx = t78;

    // 0x180db60a9: xor r14, rsi
    r14 = t79;

    // 0x180db60ac: imul r14, r11
    r14 = t80;

    // 0x180db60b0: xor r14, r8
    r14 = t81;

    // 0x180db60bd: xor rax, r14
    rax = t82;

    // 0x180db60d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x180db60e8: sub r8, r10
    r8 = v5184;

    // 0x180db60ee: mov r14, r13
    r14 = v5169;

    // 0x180db60f1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3144;

    // 0x180db60fe: imul r8, rsi
    r8 = v5186;

    // 0x180db6104: or rax, rcx
    rax = t83;

    // 0x180db6107: setne sil
    rsi = t84;

    // 0x180db610b: mov rdi, rsi
    rdi = v5236;

    // 0x180db6122: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3170;

    // 0x180db6126: xor rcx, rax
    rcx = v5258;

    // 0x180db612d: mov rsi, rcx
    rsi = v5269;

    // 0x180db6134: mov r11, rcx
    r11 = v5269;

    // 0x180db6137: mov rdx, rcx
    rdx = v5269;

    // 0x180db6145: and edi, ebx
    rdi = t85;

    // 0x180db6156: add r8, r10
    r8 = v5218;

    // 0x180db6169: imul rax, rdi
    rax = t86;

    // 0x180db616d: add rax, r8
    rax = t87;

    // 0x180db6170: mov r12, rax
    r12 = v5371;

    // 0x180db617d: mov rdi, r15
    rdi = v4864;

    // 0x180db6180: xor rdi, r9
    rdi = t88;

    // 0x180db6183: imul rdi, r9
    rdi = t89;

    // 0x180db6187: mov rsi, rdi
    rsi = v5392;

    // 0x180db618a: shr rsi, 0x3c
    rsi = t90;

    // 0x180db6195: mov r8, rdi
    r8 = v5392;

    // 0x180db619a: shr r8, cl
    r8 = t91;

    // 0x180db619d: mov ecx, esi
    rcx = t92;

    // 0x180db619f: shr r8, cl
    r8 = t93;

    // 0x180db61a2: xor r8, rdi
    r8 = t94;

    // 0x180db61af: mov r11, r15
    r11 = v4864;

    // 0x180db61b2: xor r11, r10
    r11 = t95;

    // 0x180db61b5: imul r11, r10
    r11 = t96;

    // 0x180db61b9: mov rsi, r11
    rsi = v5461;

    // 0x180db61bc: shr rsi, 0x3c
    rsi = t97;

    // 0x180db61c0: mov rdi, r11
    rdi = v5461;

    // 0x180db61c5: shr rdi, cl
    rdi = t98;

    // 0x180db61c8: mov ecx, esi
    rcx = t99;

    // 0x180db61ca: shr rdi, cl
    rdi = t100;

    // 0x180db61cd: imul r8, r9
    r8 = t101;

    // 0x180db61d1: xor rdi, r11
    rdi = t102;

    // 0x180db61d4: imul rdi, r10
    rdi = t103;

    // 0x180db61db: mov rbx, r13
    rbx = v5169;

    // 0x180db61de: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2827;

    // 0x180db61ee: sub rsi, r12
    rsi = t104;

    // 0x180db61fc: mov r13, rsi
    r13 = v5546;

    // 0x180db61ff: xor r8, rdi
    r8 = t105;

    // 0x180db620f: sete r14b
    r14 = t106;

    // 0x180db6221: mov r9, r15
    r9 = v4864;

    // 0x180db6224: xor r9, r8
    r9 = t107;

    // 0x180db6227: imul r9, r8
    r9 = t108;

    // 0x180db622b: mov rsi, r9
    rsi = v5586;

    // 0x180db622e: shr rsi, 0x3c
    rsi = t109;

    // 0x180db6232: mov r10, r9
    r10 = v5586;

    // 0x180db6237: shr r10, cl
    r10 = t110;

    // 0x180db623a: mov ecx, esi
    rcx = t111;

    // 0x180db623c: shr r10, cl
    r10 = t112;

    // 0x180db623f: xor r10, r9
    r10 = t113;

    // 0x180db6242: imul r10, r8
    r10 = t114;

    // 0x180db6246: xor r10, rdi
    r10 = t115;

    // 0x180db6258: sete sil
    rsi = t116;

    // 0x180db625c: mov r11, rsi
    r11 = v5655;

    // 0x180db6270: mov r9, r15
    r9 = v4864;

    // 0x180db6273: xor r9, r8
    r9 = t117;

    // 0x180db6276: imul r9, r8
    r9 = t118;

    // 0x180db627a: mov rsi, r9
    rsi = v5681;

    // 0x180db627d: shr rsi, 0x3c
    rsi = t119;

    // 0x180db6281: mov r10, r9
    r10 = v5681;

    // 0x180db6286: shr r10, cl
    r10 = t120;

    // 0x180db6289: mov ecx, esi
    rcx = t121;

    // 0x180db628b: shr r10, cl
    r10 = t122;

    // 0x180db628e: xor r10, r9
    r10 = t123;

    // 0x180db6291: imul r10, r8
    r10 = t124;

    // 0x180db6295: mov r8d, r14d
    r8 = t125;

    // 0x180db6298: and r8b, r11b
    r8 = t126;

    // 0x180db629b: and r8b, dl
    r8 = t127;

    // 0x180db629e: xor r10, rdi
    r10 = t128;

    // 0x180db62b0: sete dl
    rdx = t129;

    // 0x180db62c0: mov r10, r15
    r10 = v4864;

    // 0x180db62c3: xor r10, r9
    r10 = t130;

    // 0x180db62c6: imul r10, r9
    r10 = t131;

    // 0x180db62ca: mov rsi, r10
    rsi = v5787;

    // 0x180db62cd: shr rsi, 0x3c
    rsi = t132;

    // 0x180db62d1: mov r11, r10
    r11 = v5787;

    // 0x180db62d6: shr r11, cl
    r11 = t133;

    // 0x180db62d9: mov ecx, esi
    rcx = t134;

    // 0x180db62db: shr r11, cl
    r11 = t135;

    // 0x180db62de: xor r11, r10
    r11 = t136;

    // 0x180db62e1: imul r11, r9
    r11 = t137;

    // 0x180db62e5: xor r11, rdi
    r11 = t138;

    // 0x180db62ef: mov r9, r11
    r9 = v5832;

    // 0x180db62f2: mov rdi, r12
    rdi = v5379;

    // 0x180db62f9: sub r9, r12
    r9 = t139;

    // 0x180db62fc: sub r9, r13
    r9 = v5865;

    // 0x180db62ff: mov rdx, r13
    rdx = v5550;

    // 0x180db6310: mov r14, r15
    r14 = v4864;

    // 0x180db6313: xor r14, r10
    r14 = t140;

    // 0x180db6316: imul r14, r10
    r14 = t141;

    // 0x180db631a: mov rsi, r14
    rsi = v5905;

    // 0x180db631d: shr rsi, 0x3c
    rsi = t142;

    // 0x180db6327: mov r11, r14
    r11 = v5905;

    // 0x180db632c: shr r11, cl
    r11 = t143;

    // 0x180db632f: mov ecx, esi
    rcx = t144;

    // 0x180db6331: shr r11, cl
    r11 = t145;

    // 0x180db633e: add r13, r9
    r13 = t146;

    // 0x180db6341: xor r11, r14
    r11 = t147;

    // 0x180db6344: imul r11, r10
    r11 = t148;

    // 0x180db6352: mov r14, r15
    r14 = v4864;

    // 0x180db6355: mov r12, r15
    r12 = v4864;

    // 0x180db6358: xor r14, r10
    r14 = t149;

    // 0x180db635b: imul r14, r10
    r14 = t150;

    // 0x180db635f: mov rsi, r14
    rsi = v5990;

    // 0x180db6362: shr rsi, 0x3c
    rsi = t151;

    // 0x180db6366: mov r9, r14
    r9 = v5990;

    // 0x180db636b: shr r9, cl
    r9 = t152;

    // 0x180db636e: mov ecx, esi
    rcx = t153;

    // 0x180db6370: shr r9, cl
    r9 = t154;

    // 0x180db6373: xor r9, r14
    r9 = t155;

    // 0x180db6376: imul r9, r10
    r9 = t156;

    // 0x180db638b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2952;

    // 0x180db6395: add r8, rdi
    r8 = v5852;

    // 0x180db63a2: sub r10, r8
    r10 = t157;

    // 0x180db63b0: xor r11, r9
    r11 = t158;

    // 0x180db63c3: sete r15b
    r15 = t159;

    // 0x180db63d8: mov r14, r12
    r14 = v5981;

    // 0x180db63db: mov rdi, r12
    rdi = v5981;

    // 0x180db63de: xor r14, r11
    r14 = t160;

    // 0x180db63e1: imul r14, r11
    r14 = t161;

    // 0x180db63e5: mov rsi, r14
    rsi = v6157;

    // 0x180db63e8: shr rsi, 0x3c
    rsi = t162;

    // 0x180db63ec: mov r12, r14
    r12 = v6157;

    // 0x180db63f1: shr r12, cl
    r12 = t163;

    // 0x180db63f4: mov ecx, esi
    rcx = t164;

    // 0x180db63f6: shr r12, cl
    r12 = t165;

    // 0x180db63f9: xor r12, r14
    r12 = t166;

    // 0x180db63fc: imul r12, r11
    r12 = t167;

    // 0x180db6400: xor r12, r9
    r12 = t168;

    // 0x180db6412: sete dl
    rdx = t169;

    // 0x180db6422: mov r14, rdi
    r14 = v6148;

    // 0x180db6425: xor r14, r11
    r14 = t170;

    // 0x180db6428: imul r14, r11
    r14 = t171;

    // 0x180db642c: mov rsi, r14
    rsi = v6246;

    // 0x180db642f: shr rsi, 0x3c
    rsi = t172;

    // 0x180db6433: mov r12, r14
    r12 = v6246;

    // 0x180db6438: shr r12, cl
    r12 = t173;

    // 0x180db643b: mov ecx, esi
    rcx = t174;

    // 0x180db643d: shr r12, cl
    r12 = t175;

    // 0x180db6440: xor r12, r14
    r12 = t176;

    // 0x180db6443: imul r12, r11
    r12 = t177;

    // 0x180db6447: mov r11d, r15d
    r11 = t178;

    // 0x180db644a: and r11b, dl
    r11 = t179;

    // 0x180db644d: and r11b, bl
    r11 = t180;

    // 0x180db6450: xor r12, r9
    r12 = t181;

    // 0x180db6462: sete dl
    rdx = t182;

    // 0x180db6465: mov ebx, edx
    rbx = t183;

    // 0x180db6474: xor rdi, rdx
    rdi = t184;

    // 0x180db6477: imul rdi, rdx
    rdi = t185;

    // 0x180db647b: mov r14, rdi
    r14 = v6353;

    // 0x180db647e: shr r14, 0x3c
    r14 = t186;

    // 0x180db6482: mov r15, rdi
    r15 = v6353;

    // 0x180db6487: shr r15, cl
    r15 = t187;

    // 0x180db648a: mov ecx, r14d
    rcx = t188;

    // 0x180db648d: shr r15, cl
    r15 = t189;

    // 0x180db6490: xor r15, rdi
    r15 = t190;

    // 0x180db6493: imul r15, rdx
    r15 = t191;

    // 0x180db6497: xor r15, r9
    r15 = t192;

    // 0x180db64a1: mov rax, r15
    rax = v6398;

    // 0x180db64a4: sub rax, qword ptr [rbp - 0x60]
    rax = t193;

    // 0x180db64a8: sub rax, qword ptr [rbp - 0x10]
    rax = v6418;

    // 0x180db64ac: sub rax, r13
    rax = v6426;

    // 0x180db64af: sub rax, r10
    rax = v6434;

    // 0x180db64bc: add rcx, rax
    rcx = t194;

    // 0x180db64bf: add r8, qword ptr [rbp - 0xd0]
    r8 = t195;

    // 0x180db64c6: add r8, r10
    r8 = v6460;

    // 0x180db64d3: add rax, r8
    rax = t196;

    // 0x180db64e0: mov rsi, rdx
    rsi = v6488;

    // 0x180db64e7: add rax, rcx
    rax = v6478;

    // 0x180db64f8: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x180db652f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4554;

    // 0x180db6536: mov r9, r10
    r9 = v6588;

    // 0x180db653c: mov eax, dword ptr [rbp - 0xc8]
    rax = t197;

    // 0x180db6542: xor rax, r8
    rax = t198;

    // 0x180db6545: and rax, rdi
    rax = t199;

    // 0x180db6548: mov rdi, rax
    rdi = v6609;

    // 0x180db6552: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3774;

    // 0x180db6559: sub rdx, r9
    rdx = v6629;

    // 0x180db6560: mov al, byte ptr [rbp - 3]
    rax = t200;

    // 0x180db6563: or al, cl
    rax = t201;

    // 0x180db6565: mov r12, rcx
    r12 = v6639;

    // 0x180db6572: or rbx, qword ptr [rbp - 0x28]
    rbx = v6665;

    // 0x180db6576: mov rcx, rbx
    rcx = v6672;

    // 0x180db6579: imul rcx, rdx
    rcx = v6631;

    // 0x180db657d: mov rax, rdx
    rax = v6631;

    // 0x180db6580: sub rdi, r9
    rdi = v6616;

    // 0x180db6583: lea r8, [rcx + r9]
    r8 = v6681;

    // 0x180db6587: sub rdi, rcx
    rdi = t202;

    // 0x180db6592: add r8, rdi
    r8 = v6695;

    // 0x180db6595: sub rax, rdi
    rax = v6705;

    // 0x180db659c: add rax, r8
    rax = v6717;

    // 0x180db65b3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3787;

    // 0x180db65ba: sub rdi, rsi
    rdi = t203;

    // 0x180db65c7: add rcx, rdi
    rcx = t204;

    // 0x180db65ca: mov r15, qword ptr [rbp - 0x138]
    r15 = v4063;

    // 0x180db65e6: mov rax, r10
    rax = v6588;

    // 0x180db65f3: or r8, rdi
    r8 = v6808;

    // 0x180db65fa: imul rcx, qword ptr [rbp - 0x40]
    rcx = t205;

    // 0x180db65ff: add rsi, rcx
    rsi = t206;

    // 0x180db6602: mov rdi, rsi
    rdi = v6844;

    // 0x180db662b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3880;

    // 0x180db662f: mov r14, qword ptr [rbp - 0x130]
    r14 = v4228;

    // 0x180db663a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4245;

    // 0x180db6646: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4270;

    // 0x180db6656: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4285;

    // 0x180db665d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4466;

    // 0x180db6695: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x180db669c: mov rax, qword ptr [rbp - 0x10]
    rax = v6512;

    // 0x180db66a3: mov rax, qword ptr [rbp - 0x88]
    rax = v6737;

    // 0x180db66ca: sub r8, rdi
    r8 = t207;

    // 0x180db66cd: add r8, r9
    r8 = v7076;

    // 0x180db66d5: mov rdx, rsi
    rdx = v6935;

    // 0x180db66d8: sub rdx, rdi
    rdx = t208;

    // 0x180db66db: lea r9, [rdi + r8]
    r9 = v6852;

    // 0x180db66df: add rcx, r8
    rcx = v6840;

    // 0x180db66e2: sub rdx, r8
    rdx = v7098;

    // 0x180db66e5: neg rcx
    rcx = t209;

    // 0x180db66e8: mov r8, rcx
    r8 = v7124;

    // 0x180db66eb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6037;

    // 0x180db66f3: add r9, r8
    r9 = v7106;

    // 0x180db66f6: sub rdx, r8
    rdx = v7116;

    // 0x180db66f9: sub rcx, r8
    rcx = v7124;

    // 0x180db66fc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6090;

    // 0x180db6704: add r9, rdx
    r9 = v7140;

    // 0x180db6707: sub rcx, rdx
    rcx = v7156;

    // 0x180db670a: mov r13, qword ptr [rbp - 0x60]
    r13 = v6488;

    // 0x180db6712: add rcx, r9
    rcx = v7170;

    // 0x180db6719: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5200;

    // 0x180db671d: mov rax, qword ptr [rbp - 0x150]
    rax = v3800;

    // 0x180db6724: imul rcx, rax
    rcx = v7213;

    // 0x180db6732: imul r9, rcx
    r9 = t210;

    // 0x180db6740: imul r10, rcx
    r10 = t211;

    // 0x180db6744: add r9, rax
    r9 = t212;

    // 0x180db6747: mov r11, r10
    r11 = v7227;

    // 0x180db674a: sub r11, rax
    r11 = t213;

    // 0x180db6757: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2794;

    // 0x180db676b: mov rax, qword ptr [rbp - 0x18]
    rax = v3312;

    // 0x180db676f: add rax, r11
    rax = t214;

    // 0x180db6772: mov r15, qword ptr [rbp - 0x40]
    r15 = v5305;

    // 0x180db6776: imul rax, r15
    rax = t215;

    // 0x180db677a: add r9, rax
    r9 = t216;

    // 0x180db677d: mov r14, qword ptr [rbp - 0x188]
    r14 = v3042;

    // 0x180db6784: add r14, r11
    r14 = t217;

    // 0x180db678f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3826;

    // 0x180db6796: xor r8, rdx
    r8 = t218;

    // 0x180db6799: shr r8, cl
    r8 = t219;

    // 0x180db679c: mov rcx, r14
    rcx = v7296;

    // 0x180db679f: sub rcx, rax
    rcx = t220;

    // 0x180db67a2: sub r10, rax
    r10 = t221;

    // 0x180db67a5: add r11, r8
    r11 = t222;

    // 0x180db67a8: sub r11, rax
    r11 = t223;

    // 0x180db67ab: mov rax, qword ptr [rbp - 0x20]
    rax = v5533;

    // 0x180db67b3: add r9, rcx
    r9 = v7286;

    // 0x180db67b6: sub r10, rcx
    r10 = v7347;

    // 0x180db67b9: sub r11, rcx
    r11 = v7363;

    // 0x180db67bc: mov rcx, r10
    rcx = v7385;

    // 0x180db67c3: add r9, rcx
    r9 = v7377;

    // 0x180db67c6: sub r11, rcx
    r11 = v7393;

    // 0x180db67c9: sub r10, rcx
    r10 = v7385;

    // 0x180db67cc: mov r14, rsi
    r14 = v7164;

    // 0x180db67d3: add r9, r11
    r9 = v7407;

    // 0x180db67d6: sub r10, r11
    r10 = v7423;

    // 0x180db67d9: mov rcx, r13
    rcx = v7186;

    // 0x180db67e0: add r10, r9
    r10 = v7437;

    // 0x180db67e3: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x180db67f1: or r12, rcx
    r12 = v7453;

    // 0x180db67f4: mov rsi, rcx
    rsi = v7453;

    // 0x180db67f7: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3101;

    // 0x180db67fe: or rcx, rax
    rcx = v7371;

    // 0x180db6801: or rcx, r14
    rcx = v7431;

    // 0x180db6804: or rcx, rdi
    rcx = v7134;

    // 0x180db6807: mov r11, rdi
    r11 = v7134;

    // 0x180db680a: or rcx, r12
    rcx = v7480;

    // 0x180db680d: mov r10, r15
    r10 = v7280;

    // 0x180db6810: or rcx, r15
    rcx = v7280;

    // 0x180db6813: mov r9, rcx
    r9 = v7523;

    // 0x180db6820: imul rcx, r9
    rcx = t224;

    // 0x180db682e: add r9, rcx
    r9 = t225;

    // 0x180db6831: imul r9, qword ptr [rbp - 0xe0]
    r9 = t226;

    // 0x180db684a: mov r9, qword ptr [rbp - 0x168]
    r9 = v3813;

    // 0x180db6851: imul rcx, r9
    rcx = t227;

    // 0x180db6855: mov rax, qword ptr [rbp - 0x68]
    rax = v3880;

    // 0x180db6859: sub r9, rax
    r9 = v7565;

    // 0x180db685c: or rbx, r14
    rbx = v6672;

    // 0x180db685f: imul rbx, r9
    rbx = v7573;

    // 0x180db6863: sub rcx, rax
    rcx = v7567;

    // 0x180db6866: sub rcx, rbx
    rcx = t228;

    // 0x180db6869: add rbx, rax
    rbx = v7588;

    // 0x180db6870: mov r15, rsi
    r15 = v7487;

    // 0x180db6873: add rcx, rbx
    rcx = v7608;

    // 0x180db687d: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v2922;

    // 0x180db6884: mov rcx, r9
    rcx = v7641;

    // 0x180db6887: or rcx, r12
    rcx = v7643;

    // 0x180db688a: mov rdi, rdx
    rdi = v7321;

    // 0x180db688d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6609;

    // 0x180db6894: sub rdi, rdx
    rdi = t229;

    // 0x180db6897: imul rdi, rcx
    rdi = v7656;

    // 0x180db689b: add rdi, rdx
    rdi = t230;

    // 0x180db68a5: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3839;

    // 0x180db68ac: sub rbx, r8
    rbx = t231;

    // 0x180db68af: imul rbx, rcx
    rbx = v7689;

    // 0x180db68b3: add rbx, r8
    rbx = t232;

    // 0x180db68b6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5200;

    // 0x180db68ba: mov r8, qword ptr [rbp - 0x198]
    r8 = v3157;

    // 0x180db68e1: add rdx, r8
    rdx = v7711;

    // 0x180db68e4: mov rdi, rcx
    rdi = v7725;

    // 0x180db68e7: sub rdi, r8
    rdi = v7737;

    // 0x180db68ea: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4554;

    // 0x180db68f1: add rsi, rdi
    rsi = v7739;

    // 0x180db68f4: add rdi, rax
    rdi = v7571;

    // 0x180db68fb: add rdx, rsi
    rdx = v7765;

    // 0x180db68fe: sub rcx, rsi
    rcx = v7725;

    // 0x180db6901: sub rdi, rsi
    rdi = v7757;

    // 0x180db6904: mov r8, r11
    r8 = v7512;

    // 0x180db6907: or r8, qword ptr [rbp - 0x20]
    r8 = v5533;

    // 0x180db690f: add rdx, r8
    rdx = v7802;

    // 0x180db6912: sub rdi, r8
    rdi = v7785;

    // 0x180db6915: sub rcx, r8
    rcx = v7777;

    // 0x180db691c: add rdx, rdi
    rdx = v7830;

    // 0x180db691f: sub rcx, rdi
    rcx = v7822;

    // 0x180db6926: add rcx, rdx
    rcx = v7834;

    // 0x180db6933: mov r10, qword ptr [rbp - 0x178]
    r10 = v3865;

    // 0x180db693a: sub r10, rdx
    r10 = v7866;

    // 0x180db6942: mov r11, qword ptr [rbp - 0x180]
    r11 = v3852;

    // 0x180db6949: sbb r11, r8
    r11 = v7878;

    // 0x180db6953: mov rdi, r9
    rdi = v7641;

    // 0x180db6961: mov esi, dword ptr [rbp - 0x4c]
    rsi = t233;

    // 0x180db6964: mov ebx, esi
    rbx = t233;

    // 0x180db6966: and bl, byte ptr [rbp - 0xc0]
    rbx = t234;

    // 0x180db696c: and bl, byte ptr [rbp - 0x70]
    rbx = t235;

    // 0x180db697c: or r9, rax
    r9 = v7910;

    // 0x180db697f: mov rax, r11
    rax = v7880;

    // 0x180db698a: add r9, rdx
    r9 = v7864;

    // 0x180db69a5: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3761;

    // 0x180db69ac: mov rax, qword ptr [rbp - 0xd8]
    rax = v3588;

    // 0x180db69d6: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4750;

    // 0x180db69e4: mov rax, qword ptr [rbp - 0x90]
    rax = v3144;

    // 0x180db6a07: mov edi, dword ptr [rbp - 0x50]
    rdi = t236;

    // 0x180db6a0a: and dil, byte ptr [rbp - 1]
    rdi = t237;

    // 0x180db6a0e: and dil, byte ptr [rbp - 0x80]
    rdi = t238;

    // 0x180db6a1f: add r8, qword ptr [rbp - 0x108]
    r8 = t239;

    // 0x180db6a28: mov edx, edi
    rdx = t240;

    // 0x180db6a2a: mov r12, qword ptr [rbp - 0x110]
    r12 = v5655;

    // 0x180db6a31: and dl, r12b
    rdx = t241;

    // 0x180db6a34: mov eax, r8d
    rax = t242;

    // 0x180db6a37: sub al, cl
    rax = t243;

    // 0x180db6a39: mul dl
    rax = t244;

    // 0x180db6a3b: mov edx, eax
    rdx = t245;

    // 0x180db6a4a: add r11, qword ptr [rbp - 0x100]
    r11 = t246;

    // 0x180db6a6f: mov rax, rbx
    rax = v8222;

    // 0x180db6a79: add rsi, r10
    rsi = v8239;

    // 0x180db6a80: mov r14, r12
    r14 = v8167;

    // 0x180db6a8d: mov r10, qword ptr [rbp - 0x38]
    r10 = v5200;

    // 0x180db6a91: imul r9, r10
    r9 = v8286;

    // 0x180db6a98: shr r8, 8
    r8 = t247;

    // 0x180db6a9c: sub r8, r9
    r8 = t248;

    // 0x180db6aa3: mov eax, dword ptr [rbp - 0x54]
    rax = t249;

    // 0x180db6aac: and al, byte ptr [rbp - 0x4c]
    rax = t250;

    // 0x180db6aaf: and al, byte ptr [rbp - 0x70]
    rax = t251;

    // 0x180db6ab5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6131;

    // 0x180db6abe: mov eax, r11d
    rax = t252;

    // 0x180db6ac1: shr r11, 8
    r11 = t253;

    // 0x180db6ac5: sub r11, r9
    r11 = t254;

    // 0x180db6ac8: sub r11, r8
    r11 = v8374;

    // 0x180db6acf: add r8, r9
    r8 = v8300;

    // 0x180db6ad2: sub al, cl
    rax = t255;

    // 0x180db6ad4: sub al, dl
    rax = t255;

    // 0x180db6ad6: mul dil
    rax = t256;

    // 0x180db6ae4: add r8, r11
    r8 = v8394;

    // 0x180db6ae7: mov rax, r8
    rax = v8442;

    // 0x180db6b1d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5147;

    // 0x180db6b40: add rcx, rdx
    rcx = v8507;

    // 0x180db6b43: imul rcx, r10
    rcx = v8509;

    // 0x180db6b57: imul rdi, qword ptr [rbp - 0x40]
    rdi = t257;

    // 0x180db6b5c: sub rdx, rdi
    rdx = t258;

    // 0x180db6b69: add r8, rdx
    r8 = t259;

    // 0x180db6b71: sub rdx, r8
    rdx = v8543;

    // 0x180db6b7e: add r9, rdx
    r9 = t260;

    // 0x180db6b86: sub rdx, r9
    rdx = v8565;

    // 0x180db6b93: add r10, rdx
    r10 = t261;

    // 0x180db6b9b: sub rdx, r10
    rdx = v8587;

    // 0x180db6ba8: add r11, rdx
    r11 = t262;

    // 0x180db6bb0: add rax, qword ptr [rbp - 0xd8]
    rax = v3588;

    // 0x180db6bba: add rax, rdi
    rax = t263;

    // 0x180db6bbd: add rax, r8
    rax = v8647;

    // 0x180db6bc0: add rax, r9
    rax = v8655;

    // 0x180db6bc3: add rax, r10
    rax = v8663;

    // 0x180db6bc6: add rax, r11
    rax = v8671;

    // 0x180db6bd3: add rcx, rax
    rcx = t264;

    // 0x180db6bd6: add rcx, qword ptr [rbp - 0x10]
    rcx = t265;

    // 0x180db6bda: mov r12, r13
    r12 = v7467;

    // 0x180db6be4: pop rbp
    rbp = v2057;

    // 0x1803f85a1: mov rsp, r12
    rsp = v8705;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7029;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7192;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7459;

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
    r9 = v7622;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7668;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7701;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7854;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f85b1: call qword ptr [rax + 0xe0]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001feebf = t287;
    *(uint8_t*)0x7fff001feebe = t288;
    *(uint8_t*)0x7fff001feebd = t289;
    *(uint8_t*)0x7fff001feebc = t290;
    *(uint8_t*)0x7fff001feebb = t291;
    *(uint8_t*)0x7fff001feeba = t292;
    *(uint8_t*)0x7fff001feeb9 = t293;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t294;
    *(uint8_t*)0x7fff001feec6 = t295;
    *(uint8_t*)0x7fff001feec5 = t296;
    *(uint8_t*)0x7fff001feec4 = t297;
    *(uint8_t*)0x7fff001feec3 = t298;
    *(uint8_t*)0x7fff001feec2 = t299;
    *(uint8_t*)0x7fff001feec1 = t300;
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
    *(uint8_t*)0x7fff001feee7 = t301;
    *(uint8_t*)0x7fff001feee6 = t302;
    *(uint8_t*)0x7fff001feee5 = t303;
    *(uint8_t*)0x7fff001feee4 = t304;
    *(uint8_t*)0x7fff001feee3 = t305;
    *(uint8_t*)0x7fff001feee2 = t306;
    *(uint8_t*)0x7fff001feee1 = t307;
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
    *(uint8_t*)0x7fff001feeff = t308;
    *(uint8_t*)0x7fff001feefe = t309;
    *(uint8_t*)0x7fff001feefd = t310;
    *(uint8_t*)0x7fff001feefc = t311;
    *(uint8_t*)0x7fff001feefb = t312;
    *(uint8_t*)0x7fff001feefa = t313;
    *(uint8_t*)0x7fff001feef9 = t314;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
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
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef7f = t336;
    *(uint8_t*)0x7fff001fef7e = t337;
    *(uint8_t*)0x7fff001fef7d = t338;
    *(uint8_t*)0x7fff001fef7c = t339;
    *(uint8_t*)0x7fff001fef7b = t340;
    *(uint8_t*)0x7fff001fef7a = t341;
    *(uint8_t*)0x7fff001fef79 = t342;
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
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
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

    // 0x1803cc566: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a491a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a491b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180db5913: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180db5938: cmp r8, rax
    *(bytes<0>*)<sym> = 0x92f06a2b1de4c79d;

    // 0x180db593b: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180db594b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x92f06a2b1de4c79e;

    // 0x180db5951: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2827;

    // 0x180db595d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2840;

    // 0x180db597b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2864;

    // 0x180db599f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5d91d0d2eec2c7a3;

    // 0x180db59a5: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2922;

    // 0x180db59b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5d91d0d2eec2c7a4;

    // 0x180db59c1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2952;

    // 0x180db59d5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t350;
    *(uint8_t*)0x7fff001fed96 = t351;
    *(uint8_t*)0x7fff001fed95 = t352;
    *(uint8_t*)0x7fff001fed94 = t353;
    *(uint8_t*)0x7fff001fed93 = t354;
    *(uint8_t*)0x7fff001fed92 = t355;
    *(uint8_t*)0x7fff001fed91 = t356;
    *(uint64_t*)0x7fff001fed90 = v2976;

    // 0x180db5a14: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t357;
    *(uint8_t*)0x7fff001fecae = t358;
    *(uint8_t*)0x7fff001fecad = t359;
    *(uint8_t*)0x7fff001fecac = t360;
    *(uint8_t*)0x7fff001fecab = t361;
    *(uint8_t*)0x7fff001fecaa = t362;
    *(uint8_t*)0x7fff001feca9 = t363;
    *(uint64_t*)0x7fff001feca8 = v3042;

    // 0x180db5a1f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3060;

    // 0x180db5a3c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1d6551e79de8ba5;

    // 0x180db5a42: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3101;

    // 0x180db5a55: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1d6551e79de8ba6;

    // 0x180db5a5b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x55;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0x14;
    *(uint8_t*)0x7fff001fedec = 0xb0;
    *(uint8_t*)0x7fff001fedeb = 0x55;
    *(uint8_t*)0x7fff001fedea = 0xd3;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x180db5a62: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3144;

    // 0x180db5a71: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3157;

    // 0x180db5ace: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180db5af5: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v3312;

    // 0x180db5b12: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db5b25: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3170;

    // 0x180db5b5d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3297;

    // 0x180db5b6d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db5ba3: mov dword ptr [rbp - 0x40], r9d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180db5bbb: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db5bc6: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180db5bdd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3588;

    // 0x180db5c0b: mov eax, edi
    *(bytes<0>*)<sym> = t371;

    // 0x180db5c0d: and eax, edx
    *(bytes<0>*)<sym> = t372;

    // 0x180db5c0f: lea r11d, [rdi + 0x21e8]
    *(bytes<0>*)<sym> = t373;

    // 0x180db5c16: and r11d, edx
    *(bytes<0>*)<sym> = t374;

    // 0x180db5c20: mov r14d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x180db5c23: and r14d, edx
    *(bytes<0>*)<sym> = t376;

    // 0x180db5c26: cmp r11d, eax
    *(bytes<0>*)<sym> = t377;

    // 0x180db5c29: mov eax, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x180db5c2b: adc eax, 0
    *(bytes<0>*)<sym> = t378;

    // 0x180db5c37: and esi, edx
    *(bytes<0>*)<sym> = t379;

    // 0x180db5c40: cmp esi, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x180db5c4e: mov ebx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x180db5c56: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x30;
    *(uint8_t*)0x7fff001fed66 = 0xef;
    *(uint8_t*)0x7fff001fed65 = 0x3e;
    *(uint8_t*)0x7fff001fed64 = 0xf3;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0xc5;
    *(uint8_t*)0x7fff001fed61 = 0xb8;
    *(uint64_t*)0x7fff001fed60 = v3761;

    // 0x180db5c61: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t382;
    *(uint8_t*)0x7fff001fedae = t383;
    *(uint8_t*)0x7fff001fedad = t384;
    *(uint8_t*)0x7fff001fedac = t385;
    *(uint8_t*)0x7fff001fedab = t386;
    *(uint8_t*)0x7fff001fedaa = t387;
    *(uint8_t*)0x7fff001feda9 = t388;
    *(uint64_t*)0x7fff001feda8 = v3774;

    // 0x180db5c6c: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t389;
    *(uint8_t*)0x7fff001fecf6 = t390;
    *(uint8_t*)0x7fff001fecf5 = t391;
    *(uint8_t*)0x7fff001fecf4 = t392;
    *(uint8_t*)0x7fff001fecf3 = t393;
    *(uint8_t*)0x7fff001fecf2 = t394;
    *(uint8_t*)0x7fff001fecf1 = t395;
    *(uint64_t*)0x7fff001fecf0 = v3787;

    // 0x180db5c7a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v3800;

    // 0x180db5c88: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t403;
    *(uint8_t*)0x7fff001fecce = t404;
    *(uint8_t*)0x7fff001feccd = t405;
    *(uint8_t*)0x7fff001feccc = t406;
    *(uint8_t*)0x7fff001feccb = t407;
    *(uint8_t*)0x7fff001fecca = t408;
    *(uint8_t*)0x7fff001fecc9 = t409;
    *(uint64_t*)0x7fff001fecc8 = v3813;

    // 0x180db5c96: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t410;
    *(uint8_t*)0x7fff001fed6e = t411;
    *(uint8_t*)0x7fff001fed6d = t412;
    *(uint8_t*)0x7fff001fed6c = t413;
    *(uint8_t*)0x7fff001fed6b = t414;
    *(uint8_t*)0x7fff001fed6a = t415;
    *(uint8_t*)0x7fff001fed69 = t416;
    *(uint64_t*)0x7fff001fed68 = v3826;

    // 0x180db5ca4: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3839;

    // 0x180db5cb2: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3852;

    // 0x180db5cc0: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3865;

    // 0x180db5ccf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3880;

    // 0x180db5ce3: movzx esi, bl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x180db5d50: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180db5d67: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4063;

    // 0x180db5d73: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180db5d7f: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180db5d9b: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db5dde: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4228;

    // 0x180db5df0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4245;

    // 0x180db5e01: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4270;

    // 0x180db5e0c: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4285;

    // 0x180db5e1c: add edx, esi
    *(bytes<0>*)<sym> = t419;

    // 0x180db5e1e: and edx, r11d
    *(bytes<0>*)<sym> = t420;

    // 0x180db5e23: cmp edx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x180db5e28: add ecx, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x180db5e34: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t423;

    // 0x180db5e41: movzx eax, bl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x180db5e7f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t426;
    *(uint8_t*)0x7fff001fed1e = t427;
    *(uint8_t*)0x7fff001fed1d = t428;
    *(uint8_t*)0x7fff001fed1c = t429;
    *(uint8_t*)0x7fff001fed1b = t430;
    *(uint8_t*)0x7fff001fed1a = t431;
    *(uint8_t*)0x7fff001fed19 = t432;
    *(uint64_t*)0x7fff001fed18 = v4466;

    // 0x180db5ef1: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x64;
    *(uint8_t*)0x7fff001fecd6 = 0x54;
    *(uint8_t*)0x7fff001fecd5 = 0xda;
    *(uint8_t*)0x7fff001fecd4 = 0xf9;
    *(uint8_t*)0x7fff001fecd3 = 0xe4;
    *(uint8_t*)0x7fff001fecd2 = 0x91;
    *(uint8_t*)0x7fff001fecd1 = 0x6e;
    *(uint64_t*)0x7fff001fecd0 = v4607;

    // 0x180db5f12: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd335db2be430f60c;

    // 0x180db5f19: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180db5f2d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4554;

    // 0x180db5f65: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f02599fa9d55521;

    // 0x180db5f6e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4750;

    // 0x180db5fb6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x93fe4510a6e3421e;

    // 0x180db5fbf: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180db5ff1: mov ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x180db601d: mov ecx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x180db6054: mov ecx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x180db6094: mov ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x180db60c6: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5147;

    // 0x180db60fa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5200;

    // 0x180db6145: and edi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x180db6147: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v5305;

    // 0x180db619d: mov ecx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x180db61c8: mov ecx, esi
    *(bytes<0>*)<sym> = t446;

    // 0x180db61f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5533;

    // 0x180db620c: cmp r8, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x180db6213: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t448;
    *(uint8_t*)0x7fff001fee2f = t448;

    // 0x180db623a: mov ecx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x180db6255: cmp r10, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x180db625f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5655;

    // 0x180db6289: mov ecx, esi
    *(bytes<0>*)<sym> = t451;

    // 0x180db6295: mov r8d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x180db62ad: cmp r10, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x180db62b3: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = t454;
    *(uint32_t*)0x7fff001fede0 = t455;

    // 0x180db62d9: mov ecx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x180db62e8: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v5832;

    // 0x180db62f5: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t464;
    *(uint8_t*)0x7fff001fedd6 = t465;
    *(uint8_t*)0x7fff001fedd5 = t466;
    *(uint8_t*)0x7fff001fedd4 = t467;
    *(uint8_t*)0x7fff001fedd3 = t468;
    *(uint8_t*)0x7fff001fedd2 = t469;
    *(uint8_t*)0x7fff001fedd1 = t470;
    *(uint64_t*)0x7fff001fedd0 = v5379;

    // 0x180db6302: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5550;

    // 0x180db632f: mov ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x180db636e: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x180db6381: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6037;

    // 0x180db63a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6090;

    // 0x180db63c0: cmp r11, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x180db63c7: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6131;

    // 0x180db63f4: mov ecx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x180db640f: cmp r12, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x180db6415: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint32_t*)0x7fff001feddc = t477;

    // 0x180db643b: mov ecx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x180db6447: mov r11d, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x180db645f: cmp r12, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x180db6465: mov ebx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x180db6467: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint32_t*)0x7fff001fede4 = t481;

    // 0x180db648a: mov ecx, r14d
    *(bytes<0>*)<sym> = t483;

    // 0x180db649a: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t484;
    *(uint8_t*)0x7fff001fed36 = t485;
    *(uint8_t*)0x7fff001fed35 = t486;
    *(uint8_t*)0x7fff001fed34 = t487;
    *(uint8_t*)0x7fff001fed33 = t488;
    *(uint8_t*)0x7fff001fed32 = t489;
    *(uint8_t*)0x7fff001fed31 = t490;
    *(uint64_t*)0x7fff001fed30 = v6398;

    // 0x180db64e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6488;

    // 0x180db64ea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v6512;

    // 0x180db653c: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t498;

    // 0x180db654b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t499;
    *(uint8_t*)0x7fff001fed3e = t500;
    *(uint8_t*)0x7fff001fed3d = t501;
    *(uint8_t*)0x7fff001fed3c = t502;
    *(uint8_t*)0x7fff001fed3b = t503;
    *(uint8_t*)0x7fff001fed3a = t504;
    *(uint8_t*)0x7fff001fed39 = t505;
    *(uint64_t*)0x7fff001fed38 = v6609;

    // 0x180db6568: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6639;

    // 0x180db659f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t506;
    *(uint8_t*)0x7fff001fedae = t507;
    *(uint8_t*)0x7fff001fedad = t508;
    *(uint8_t*)0x7fff001fedac = t509;
    *(uint8_t*)0x7fff001fedab = t510;
    *(uint8_t*)0x7fff001fedaa = t511;
    *(uint8_t*)0x7fff001feda9 = t512;
    *(uint64_t*)0x7fff001feda8 = v6737;

    // 0x180db661d: cmp dword ptr [rbp - 0xa4], r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180db6636: mov qword ptr [r14 + rax], rdx
    *(uint64_t*)0x7fff001fed40 = v6891;

    // 0x180db664d: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x180db6664: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed47 = t513;
    *(uint8_t*)0x7fff001fed46 = t514;
    *(uint8_t*)0x7fff001fed45 = t515;
    *(uint8_t*)0x7fff001fed44 = t516;
    *(uint8_t*)0x7fff001fed43 = t517;
    *(uint8_t*)0x7fff001fed42 = t518;
    *(uint8_t*)0x7fff001fed41 = t519;
    *(uint64_t*)0x7fff001fed40 = v6935;

    // 0x180db6673: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x180db667d: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0xf;

    // 0x180db668e: cmp r14d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = 0xf;

    // 0x180db66a0: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t520;
    *(uint8_t*)0x7fff001fee46 = t521;
    *(uint8_t*)0x7fff001fee45 = t522;
    *(uint8_t*)0x7fff001fee44 = t523;
    *(uint8_t*)0x7fff001fee43 = t524;
    *(uint8_t*)0x7fff001fee42 = t525;
    *(uint8_t*)0x7fff001fee41 = t526;
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x180db66aa: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t527;
    *(uint8_t*)0x7fff001fee7e = t528;
    *(uint8_t*)0x7fff001fee7d = t529;
    *(uint8_t*)0x7fff001fee7c = t530;
    *(uint8_t*)0x7fff001fee7b = t531;
    *(uint8_t*)0x7fff001fee7a = t532;
    *(uint8_t*)0x7fff001fee79 = t533;
    *(uint64_t*)0x7fff001fee78 = v7029;

    // 0x180db6715: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t534;
    *(uint8_t*)0x7fff001feebe = t535;
    *(uint8_t*)0x7fff001feebd = t536;
    *(uint8_t*)0x7fff001feebc = t537;
    *(uint8_t*)0x7fff001feebb = t538;
    *(uint8_t*)0x7fff001feeba = t539;
    *(uint8_t*)0x7fff001feeb9 = t540;
    *(uint64_t*)0x7fff001feeb8 = v7192;

    // 0x180db67ea: mov qword ptr [r13 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t541;
    *(uint8_t*)0x7fff001feec6 = t542;
    *(uint8_t*)0x7fff001feec5 = t543;
    *(uint8_t*)0x7fff001feec4 = t544;
    *(uint8_t*)0x7fff001feec3 = t545;
    *(uint8_t*)0x7fff001feec2 = t546;
    *(uint8_t*)0x7fff001feec1 = t547;
    *(uint64_t*)0x7fff001feec0 = v7459;

    // 0x180db6839: mov qword ptr [r13 + 0xc0], r9
    *(uint8_t*)0x7fff001fef07 = t548;
    *(uint8_t*)0x7fff001fef06 = t549;
    *(uint8_t*)0x7fff001fef05 = t550;
    *(uint8_t*)0x7fff001fef04 = t551;
    *(uint8_t*)0x7fff001fef03 = t552;
    *(uint8_t*)0x7fff001fef02 = t553;
    *(uint8_t*)0x7fff001fef01 = t554;
    *(uint64_t*)0x7fff001fef00 = v7548;

    // 0x180db6876: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t555;
    *(uint8_t*)0x7fff001fef0e = t556;
    *(uint8_t*)0x7fff001fef0d = t557;
    *(uint8_t*)0x7fff001fef0c = t558;
    *(uint8_t*)0x7fff001fef0b = t559;
    *(uint8_t*)0x7fff001fef0a = t560;
    *(uint8_t*)0x7fff001fef09 = t561;
    *(uint64_t*)0x7fff001fef08 = v7622;

    // 0x180db689e: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v7668;

    // 0x180db694c: mov qword ptr [r13 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t569;
    *(uint8_t*)0x7fff001fef3e = t570;
    *(uint8_t*)0x7fff001fef3d = t571;
    *(uint8_t*)0x7fff001fef3c = t572;
    *(uint8_t*)0x7fff001fef3b = t573;
    *(uint8_t*)0x7fff001fef3a = t574;
    *(uint8_t*)0x7fff001fef39 = t575;
    *(uint64_t*)0x7fff001fef38 = v7701;

    // 0x180db6961: mov esi, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t481;

    // 0x180db6972: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180db6990: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7854;

    // 0x180db6997: mov qword ptr [r13 + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7971;

    // 0x180db699e: mov qword ptr [r13 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7979;

    // 0x180db6a07: mov edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t455;

    // 0x180db6a28: mov edx, edi
    *(bytes<0>*)<sym> = t576;

    // 0x180db6a34: mov eax, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x180db6a3b: mov edx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x180db6aa3: mov eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t477;

    // 0x180db6abe: mov eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x180db6aee: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0x2b;

    // 0x180db6af5: mov dword ptr [r13 + 0x199], r8d
    *(uint8_t*)0x7fff001fefdc = 0xc1;
    *(uint8_t*)0x7fff001fefdb = 0xb3;
    *(uint8_t*)0x7fff001fefda = 0x72;
    *(uint8_t*)0x7fff001fefd9 = 0x7e;
    *(uint32_t*)0x7fff001fefd9 = 0xc1b3727e;

    // 0x180db6b00: mov word ptr [r13 + 0x19d], r8w
    *(uint8_t*)0x7fff001fefde = 0xc1;
    *(uint8_t*)0x7fff001fefdd = 0x48;
    *(uint16_t*)0x7fff001fefdd = 0xc148;

    // 0x180db6b0c: mov byte ptr [r13 + 0x1a0], bl
    *(uint8_t*)0x7fff001fefe0 = 0xae;

    // 0x1803f85a4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803f85a9;

    // 0x1803f85b1: call qword ptr [rax + 0xe0]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803f85b7;

    // 0x1556: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
