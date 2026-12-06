# Devirtualized pseudocode — chain driver_1403b8a31

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b8a31` |
| seed | `0x6292902f263359ab` |
| insns_emulated | `3162` |
| expected_insns | `926` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 5402 |
| stmts after lifting | 2123 |
| constant-only writes before fold | 1078 |
| constant-only writes after fold  | 1078 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256c6
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2809 - v2798)
    t3 = (v2847 + v2839)
    t4 = (v2798 + v2792)
    t5 = (v2989 + v2985)
    t6 = (v3336 - v3410)
    t7 = (v3403 + v3412)
    t8 = (v3420 - v3394)
    t9 = (v3436 + v3428)
   t10 = (v3394 + v3448)
   t11 = (v3454 - v3452)
   t12 = (v3464 + v3456)
   t13 = (v3476 + v3412)
   t14 = (v3501 - v3394)
   t15 = (v3534 - v3448)
   t16 = (v3542 - v3552)
   t17 = (v3564 + v3556)
   t18 = (v3452 + v3410)
   t19 = (v3574 + v3552)
   t20 = (v3582 + v3592)
   t21 = (v4135 - v4126)
   t22 = (v4145 + v4137)
   t23 = concat(extract<63:8>(v4137), 0x0)
   t24 = concat(extract<63:8>(v4137), 0x1)
   t25 = (v4126 + v4170)
   t26 = (v4172 + v4166)
   t27 = (v4133 - v4201)
   t28 = (v4216 + v4208)
   t29 = (v4201 + v4170)
   t30 = (v4238 + v4226)
   t31 = (v4680 ^ v4676)
   t32 = (v4682 * v4676)
   t33 = (v4693 >> 0x3c)
   t34 = (v4702 >> 0x20)
   t35 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t36 = (v4711 ^ v4689)
   t37 = (v4727 ^ v4725)
   t38 = (v4729 * v4725)
   t39 = (v4740 >> 0x3c)
   t40 = (v4749 >> 0x20)
   t41 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t42 = (v4718 * v4676)
   t43 = (v4758 ^ v4736)
   t44 = (v4769 * v4725)
   t45 = (v4765 ^ v4776)
   t46 = (v4789 ^ v4787)
   t47 = (v4791 * v4787)
   t48 = (v4802 >> 0x3c)
   t49 = (v4811 >> 0x20)
   t50 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t51 = (v4827 ^ v4780)
   t52 = (v4820 ^ v4798)
   t53 = (v4836 * v4787)
   t54 = (v4843 ^ v4776)
   t55 = (v4854 ^ v4847)
   t56 = (v4856 | v4829)
   t57 = (v4872 ^ v4870)
   t58 = (v4874 * v4870)
   t59 = (v4885 >> 0x3c)
   t60 = (v4894 >> 0x20)
   t61 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t62 = (v4903 ^ v4881)
   t63 = (v4910 * v4870)
   t64 = (v4917 ^ v4776)
   t65 = (v4928 ^ v4921)
   t66 = (v4930 | v4863)
   t67 = concat(0x0, ((v5015 == 1) ? 0x1 : 0x0))
   t68 = (v5021 ^ v5019)
   t69 = (v5023 * v5019)
   t70 = (v5034 >> 0x3c)
   t71 = (v5043 >> 0x20)
   t72 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t73 = zext<?>(v5059)
   t74 = (v5052 ^ v5030)
   t75 = (v5067 * v5019)
   t76 = (v5074 ^ v4776)
   t77 = (v5104 - v5096)
   t78 = (v5114 + v5106)
   t79 = (v5116 * v5060)
   t80 = (v5124 + v5096)
   t81 = (v5138 ^ v5136)
   t82 = (v5140 * v5136)
   t83 = (v5151 >> 0x3c)
   t84 = (v5160 >> 0x20)
   t85 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t86 = (v5169 ^ v5147)
   t87 = (v5185 ^ v5183)
   t88 = (v5187 * v5183)
   t89 = (v5198 >> 0x3c)
   t90 = (v5207 >> 0x20)
   t91 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t92 = (v5176 * v5136)
   t93 = (v5216 ^ v5194)
   t94 = (v5227 * v5183)
   t95 = (v5234 ^ v5223)
   t96 = (v5247 ^ v5245)
   t97 = (v5249 * v5245)
   t98 = (v5260 >> 0x3c)
   t99 = (v5269 >> 0x20)
  t100 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
  t101 = (v5285 ^ v5238)
  t102 = (v5278 ^ v5256)
  t103 = (v5294 * v5245)
  t104 = (v5301 ^ v5223)
  t105 = (v5312 ^ v5305)
  t106 = (v5314 | v5287)
  t107 = (v5330 ^ v5328)
  t108 = (v5332 * v5328)
  t109 = (v5343 >> 0x3c)
  t110 = (v5352 >> 0x20)
  t111 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
  t112 = (v5361 ^ v5339)
  t113 = (v5368 * v5328)
  t114 = (v5375 ^ v5223)
  t115 = (v5386 ^ v5379)
  t116 = (v5406 - v5128)
  t117 = (v5388 | v5321)
  t118 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
  t119 = (v5457 ^ v5455)
  t120 = (v5459 * v5455)
  t121 = (v5470 >> 0x3c)
  t122 = (v5479 >> 0x20)
  t123 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t124 = zext<?>(v5508)
  t125 = (v5488 ^ v5466)
  t126 = (v5516 * v5455)
  t127 = (v5523 ^ v5223)
  t128 = (v5545 - v5128)
  t129 = (v5547 - v5429)
  t130 = (v5563 + v5555)
  t131 = (v5565 * v5509)
  t132 = (v5128 + v5429)
  t133 = (v5610 + v5593)
  t134 = (v5620 - v5612)
  t135 = (v5612 + v5632)
  t136 = (v5646 - v5638)
  t137 = (v5128 + v2933)
  t138 = (v5656 + v5429)
  t139 = (v5664 + v5593)
  t140 = (v5672 + v5632)
  t141 = (v5688 + v5680)
  t142 = -(v5792)
  t143 = -(v5844)
  t144 = (v5828 - v5844)
  t145 = (v5836 + v5844)
  t146 = (v5597 | v5416)
  t147 = (v5899 | v5060)
  t148 = (v5955 * v5937)
  t149 = (v5856 - v5957)
  t150 = (v5848 - v5957)
  t151 = (v5864 + v5957)
  t152 = (v5969 - v5985)
  t153 = (v5977 + v5985)
  t154 = (v6026 - v6019)
  t155 = (v6028 + v6036)
  t156 = (v5913 | v5060)
  t157 = (v6053 * v6038)
  t158 = (v6072 - v6068)
  t159 = (v6074 - v6019)
  t160 = (v6082 + v6036)
  t161 = (v6038 - v6098)
  t162 = (v6113 - v6068)
  t163 = (v6068 + v6019)
  t164 = (v6129 + v6098)
  t165 = (v6145 + v6137)
  t166 = concat(0x0, (0x1 | ((v5445 == 0) ? 0x1 : 0x0)))
  t167 = (v6207 * v6209)
  t168 = zext<?>(v6216)
  t169 = (v6217 * v6209)
  t170 = (v6223 * v6219)
  t171 = (v6225 + v6211)
  t172 = (v6237 * v6209)
  t173 = (v6219 * v6205)
  t174 = (v6243 + v6239)
  t175 = concat(extract<63:8>(v5680), 0x30)
  t176 = (v6439 * v6055)
  t177 = concat(extract<63:8>(v6517), 0x0)
  t178 = -(v6458)
  t179 = (v6706 - v6458)
  t180 = (v6696 + v6718)
  t181 = (v6708 - v6718)
  t182 = (v6887 * v6871)
  t183 = (v6879 - v6889)
  t184 = (v6901 + v6893)
  t185 = (v6863 + v6889)
  t186 = (v6919 - v6889)
  t187 = (v6911 + v6929)
  t188 = (v6921 - v6929)
  t189 = zext<?>(v6983)
  t190 = (v6993 - v6991)
  t191 = (v7003 + v6995)
  t192 = (v7005 * v7013)
  t193 = (v7015 + v6991)
  t194 = (v7027 - v7019)
  t195 = (v7039 + v7019)
  t196 = (v7051 - v7043)
  t197 = (v7061 + v7053)
  t198 = (v7063 * v7071)
  t199 = (v7073 + v7043)
  t200 = (v7131 * v7013)
  t201 = (v7121 - v7139)
  t202 = (v7115 + v7143)
  t203 = (v7143 - v7159)
  t204 = (v7171 + v7163)
  t205 = (v7173 * v7071)
  t206 = (v7163 - v7181)
  t207 = (v7193 + v7185)
  t208 = (v7185 - v7203)
  t209 = (v7217 + v7215)
  t210 = zext<?>(v7227)
  t211 = (v7244 - v7077)
  t212 = (v7262 | v7013)
  t213 = (v7269 | v5906)
  t214 = (v7276 * v7287)
  t215 = (v7237 * v7322)
  t216 = (v7077 + v2933)
  t217 = (v7361 + v7353)
  t218 = (v7398 + v7139)
  t219 = (v7406 + v7159)
  t220 = (v7414 + v7181)
  t221 = (v7422 + v7203)
  t222 = (v7446 + v7438)
  t223 = (v7448 + v5706)
  t224 = (v7630 * v7628)
  t225 = (v7636 >> 0x20)
  t226 = (v7645 >> 0x3c)
  t227 = (v7638 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t228 = (v7654 ^ v7632)
  t229 = (v7663 * v7628)
  t230 = (v7670 ^ v7624)
  t231 = (v7626 << 0x30)
  t232 = (v7681 | v7520)
  t233 = (v7695 * v7674)
  t234 = -(v7697)
  t235 = (v7713 * v7674)
  t236 = (v7719 ^ v7624)
  t237 = (v7721 ^ v7715)
  t238 = (v7735 * v7674)
  t239 = (v7741 - v7737)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2809)
  t325 = extract<55:48>(v2809)
  t326 = extract<47:40>(v2809)
  t327 = extract<39:32>(v2809)
  t328 = extract<31:24>(v2809)
  t329 = extract<23:16>(v2809)
  t330 = extract<15:8>(v2809)
  t331 = extract<63:56>(v2792)
  t332 = extract<55:48>(v2792)
  t333 = extract<47:40>(v2792)
  t334 = extract<39:32>(v2792)
  t335 = extract<31:24>(v2792)
  t336 = extract<23:16>(v2792)
  t337 = extract<15:8>(v2792)
  t338 = extract<63:56>(v3005)
  t339 = extract<55:48>(v3005)
  t340 = extract<47:40>(v3005)
  t341 = extract<39:32>(v3005)
  t342 = extract<31:24>(v3005)
  t343 = extract<23:16>(v3005)
  t344 = extract<15:8>(v3005)
  t345 = extract<63:56>(v3018)
  t346 = extract<55:48>(v3018)
  t347 = extract<47:40>(v3018)
  t348 = extract<39:32>(v3018)
  t349 = extract<31:24>(v3018)
  t350 = extract<23:16>(v3018)
  t351 = extract<15:8>(v3018)
  t352 = extract<63:56>(v3031)
  t353 = extract<55:48>(v3031)
  t354 = extract<47:40>(v3031)
  t355 = extract<39:32>(v3031)
  t356 = extract<31:24>(v3031)
  t357 = extract<23:16>(v3031)
  t358 = extract<15:8>(v3031)
  t359 = extract<63:56>(v3044)
  t360 = extract<55:48>(v3044)
  t361 = extract<47:40>(v3044)
  t362 = extract<39:32>(v3044)
  t363 = extract<31:24>(v3044)
  t364 = extract<23:16>(v3044)
  t365 = extract<15:8>(v3044)
  t366 = extract<63:56>(v3072)
  t367 = extract<55:48>(v3072)
  t368 = extract<47:40>(v3072)
  t369 = extract<39:32>(v3072)
  t370 = extract<31:24>(v3072)
  t371 = extract<23:16>(v3072)
  t372 = extract<15:8>(v3072)
  t373 = extract<63:56>(v3098)
  t374 = extract<55:48>(v3098)
  t375 = extract<47:40>(v3098)
  t376 = extract<39:32>(v3098)
  t377 = extract<31:24>(v3098)
  t378 = extract<23:16>(v3098)
  t379 = extract<15:8>(v3098)
  t380 = extract<63:56>(v3111)
  t381 = extract<55:48>(v3111)
  t382 = extract<47:40>(v3111)
  t383 = extract<39:32>(v3111)
  t384 = extract<31:24>(v3111)
  t385 = extract<23:16>(v3111)
  t386 = extract<15:8>(v3111)
  t387 = extract<63:56>(v3124)
  t388 = extract<55:48>(v3124)
  t389 = extract<47:40>(v3124)
  t390 = extract<39:32>(v3124)
  t391 = extract<31:24>(v3124)
  t392 = extract<23:16>(v3124)
  t393 = extract<15:8>(v3124)
  t394 = extract<63:56>(v4180)
  t395 = extract<55:48>(v4180)
  t396 = extract<47:40>(v4180)
  t397 = extract<39:32>(v4180)
  t398 = extract<31:24>(v4180)
  t399 = extract<23:16>(v4180)
  t400 = extract<15:8>(v4180)
  t401 = extract<63:56>(v4280)
  t402 = extract<55:48>(v4280)
  t403 = extract<47:40>(v4280)
  t404 = extract<39:32>(v4280)
  t405 = extract<31:24>(v4280)
  t406 = extract<23:16>(v4280)
  t407 = extract<15:8>(v4280)
  t408 = (extract<31:0>(v5017) & 0x1)
  t409 = extract<63:56>(v5078)
  t410 = extract<55:48>(v5078)
  t411 = extract<47:40>(v5078)
  t412 = extract<39:32>(v5078)
  t413 = extract<31:24>(v5078)
  t414 = extract<23:16>(v5078)
  t415 = extract<15:8>(v5078)
  t416 = ((v5445 == 0) ? 0x1 : 0x0)
  t417 = (extract<31:0>(v5449) & 0x1)
  t418 = extract<63:56>(v5527)
  t419 = extract<55:48>(v5527)
  t420 = extract<47:40>(v5527)
  t421 = extract<39:32>(v5527)
  t422 = extract<31:24>(v5527)
  t423 = extract<23:16>(v5527)
  t424 = extract<15:8>(v5527)
  t425 = extract<63:56>(v5509)
  t426 = extract<55:48>(v5509)
  t427 = extract<47:40>(v5509)
  t428 = extract<39:32>(v5509)
  t429 = extract<31:24>(v5508)
  t430 = extract<23:16>(v5508)
  t431 = extract<15:8>(v5508)
  t432 = extract<63:56>(v5706)
  t433 = extract<55:48>(v5706)
  t434 = extract<47:40>(v5706)
  t435 = extract<39:32>(v5706)
  t436 = extract<31:24>(v5706)
  t437 = extract<23:16>(v5706)
  t438 = extract<15:8>(v5706)
  t439 = extract<63:56>(v5906)
  t440 = extract<55:48>(v5906)
  t441 = extract<47:40>(v5906)
  t442 = extract<39:32>(v5906)
  t443 = extract<31:24>(v5906)
  t444 = extract<23:16>(v5906)
  t445 = extract<15:8>(v5906)
  t446 = extract<63:56>(v5060)
  t447 = extract<55:48>(v5060)
  t448 = extract<47:40>(v5060)
  t449 = extract<39:32>(v5060)
  t450 = extract<31:24>(v5059)
  t451 = extract<23:16>(v5059)
  t452 = extract<15:8>(v5059)
  t453 = extract<63:56>(v5937)
  t454 = extract<55:48>(v5937)
  t455 = extract<47:40>(v5937)
  t456 = extract<39:32>(v5937)
  t457 = extract<31:24>(v5937)
  t458 = extract<23:16>(v5937)
  t459 = extract<15:8>(v5937)
  t460 = extract<63:56>(v6046)
  t461 = extract<55:48>(v6046)
  t462 = extract<47:40>(v6046)
  t463 = extract<39:32>(v6046)
  t464 = extract<31:24>(v6046)
  t465 = extract<23:16>(v6046)
  t466 = extract<15:8>(v6046)
  t467 = extract<63:56>(v6170)
  t468 = extract<55:48>(v6170)
  t469 = extract<47:40>(v6170)
  t470 = extract<39:32>(v6170)
  t471 = extract<31:24>(v6170)
  t472 = extract<23:16>(v6170)
  t473 = extract<15:8>(v6170)
  t474 = (0x1 | ((v5445 == 0) ? 0x1 : 0x0))
  t475 = zext<?>(v6215)
  t476 = extract<63:56>(v6439)
  t477 = extract<55:48>(v6439)
  t478 = extract<47:40>(v6439)
  t479 = extract<39:32>(v6439)
  t480 = extract<31:24>(v6439)
  t481 = extract<23:16>(v6439)
  t482 = extract<15:8>(v6439)
  t483 = extract<63:56>(v6596)
  t484 = extract<55:48>(v6596)
  t485 = extract<47:40>(v6596)
  t486 = extract<39:32>(v6596)
  t487 = extract<31:24>(v6596)
  t488 = extract<23:16>(v6596)
  t489 = extract<15:8>(v6596)
  t490 = extract<63:56>(v6009)
  t491 = extract<55:48>(v6009)
  t492 = extract<47:40>(v6009)
  t493 = extract<39:32>(v6009)
  t494 = extract<31:24>(v6009)
  t495 = extract<23:16>(v6009)
  t496 = extract<15:8>(v6009)
  t497 = extract<63:56>(v6620)
  t498 = extract<55:48>(v6620)
  t499 = extract<47:40>(v6620)
  t500 = extract<39:32>(v6620)
  t501 = extract<31:24>(v6620)
  t502 = extract<23:16>(v6620)
  t503 = extract<15:8>(v6620)
  t504 = extract<63:56>(v6259)
  t505 = extract<55:48>(v6259)
  t506 = extract<47:40>(v6259)
  t507 = extract<39:32>(v6259)
  t508 = extract<31:24>(v6259)
  t509 = extract<23:16>(v6259)
  t510 = extract<15:8>(v6259)
  t511 = extract<63:56>(v6744)
  t512 = extract<55:48>(v6744)
  t513 = extract<47:40>(v6744)
  t514 = extract<39:32>(v6744)
  t515 = extract<31:24>(v6744)
  t516 = extract<23:16>(v6744)
  t517 = extract<15:8>(v6744)
  t518 = extract<63:56>(v6953)
  t519 = extract<55:48>(v6953)
  t520 = extract<47:40>(v6953)
  t521 = extract<39:32>(v6953)
  t522 = extract<31:24>(v6953)
  t523 = extract<23:16>(v6953)
  t524 = extract<15:8>(v6953)
  t525 = (0x6e & extract<31:0>(v6046))
  t526 = (v6983 & 0x1)
  t527 = extract<63:56>(v7299)
  t528 = extract<55:48>(v7299)
  t529 = extract<47:40>(v7299)
  t530 = extract<39:32>(v7299)
  t531 = extract<31:24>(v7299)
  t532 = extract<23:16>(v7299)
  t533 = extract<15:8>(v7299)
  t534 = extract<63:56>(v7334)
  t535 = extract<55:48>(v7334)
  t536 = extract<47:40>(v7334)
  t537 = extract<39:32>(v7334)
  t538 = extract<31:24>(v7334)
  t539 = extract<23:16>(v7334)
  t540 = extract<15:8>(v7334)
  t541 = extract<63:56>(v7371)
  t542 = extract<55:48>(v7371)
  t543 = extract<47:40>(v7371)
  t544 = extract<39:32>(v7371)
  t545 = extract<31:24>(v7371)
  t546 = extract<23:16>(v7371)
  t547 = extract<15:8>(v7371)
  t548 = extract<63:56>(v7502)
  t549 = extract<55:48>(v7502)
  t550 = extract<47:40>(v7502)
  t551 = extract<39:32>(v7502)
  t552 = extract<31:24>(v7502)
  t553 = extract<23:16>(v7502)
  t554 = extract<15:8>(v7502)
  t555 = extract<63:56>(v7510)
  t556 = extract<55:48>(v7510)
  t557 = extract<47:40>(v7510)
  t558 = extract<39:32>(v7510)
  t559 = extract<31:24>(v7510)
  t560 = extract<23:16>(v7510)
  t561 = extract<15:8>(v7510)
  t562 = extract<63:56>(v7542)
  t563 = extract<55:48>(v7542)
  t564 = extract<47:40>(v7542)
  t565 = extract<39:32>(v7542)
  t566 = extract<31:24>(v7542)
  t567 = extract<23:16>(v7542)
  t568 = extract<15:8>(v7542)
  t569 = extract<63:56>(v7540)
  t570 = extract<55:48>(v7540)
  t571 = extract<47:40>(v7540)
  t572 = extract<39:32>(v7540)
  t573 = extract<31:24>(v7540)
  t574 = extract<23:16>(v7540)
  t575 = extract<15:8>(v7540)
  t576 = extract<7:0>(v7688)
  t577 = (0x2 * extract<7:0>(v7688))
  t578 = (0x3 * extract<7:0>(v7688))
  t579 = (0x4 * extract<7:0>(v7688))
  t580 = (0x5 * extract<7:0>(v7688))
  t581 = (0x6 * extract<7:0>(v7688))
  t582 = (0x7 * extract<7:0>(v7688))
  t583 = (0x8 * extract<7:0>(v7688))
  t584 = (0x9 * extract<7:0>(v7688))
  t585 = (0xa * extract<7:0>(v7688))
  t586 = (0xb * extract<7:0>(v7688))
  t587 = (0xc * extract<7:0>(v7688))
  t588 = (0xd * extract<7:0>(v7688))
  t589 = (0xe * extract<7:0>(v7688))
  t590 = (0xf * extract<7:0>(v7688))
  t591 = (0x10 * extract<7:0>(v7688))
  t592 = (0x11 * extract<7:0>(v7688))
  t593 = (0x12 * extract<7:0>(v7688))
  t594 = (0x13 * extract<7:0>(v7688))
  t595 = (0x14 * extract<7:0>(v7688))
  t596 = (0x15 * extract<7:0>(v7688))
  t597 = (0x16 * extract<7:0>(v7688))
  t598 = (0x17 * extract<7:0>(v7688))
  t599 = (0x18 * extract<7:0>(v7688))
  t600 = (0x19 * extract<7:0>(v7688))
  t601 = (0x1a * extract<7:0>(v7688))
  t602 = (0x1b * extract<7:0>(v7688))
  t603 = (0x1c * extract<7:0>(v7688))
  t604 = (0x1d * extract<7:0>(v7688))
  t605 = (0x1e * extract<7:0>(v7688))
  t606 = (0x1f * extract<7:0>(v7688))
  t607 = (0x20 * extract<7:0>(v7688))
  t608 = (0x21 * extract<7:0>(v7688))
  t609 = (0x22 * extract<7:0>(v7688))
  t610 = (0x23 * extract<7:0>(v7688))
  t611 = (0x24 * extract<7:0>(v7688))
  t612 = (0x25 * extract<7:0>(v7688))
  t613 = (0x26 * extract<7:0>(v7688))
  t614 = (0x27 * extract<7:0>(v7688))
  t615 = (0x28 * extract<7:0>(v7688))
  t616 = (0x29 * extract<7:0>(v7688))
  t617 = (0x2a * extract<7:0>(v7688))
  t618 = (0x2b * extract<7:0>(v7688))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413544be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dbfa8e: mov rbp, rsp
    rbp = v2770;

    // 0x141dbfa98: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141dbfaa0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141dbfabc: mov rdi, r14
    rdi = v2805;

    // 0x141dbfabf: sub rdi, rsi
    rdi = t1;

    // 0x141dbfaca: sub rdi, rax
    rdi = t2;

    // 0x141dbfad7: add r8, rdi
    r8 = t3;

    // 0x141dbfafd: mov rdx, rcx
    rdx = v2888;

    // 0x141dbfb1a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141dbfb3b: mov rdi, rcx
    rdi = v2963;

    // 0x141dbfb3e: or rdi, rdx
    rdi = v2890;

    // 0x141dbfb41: imul r8, rdi
    r8 = v2849;

    // 0x141dbfb45: add rax, rsi
    rax = t4;

    // 0x141dbfb48: add rax, r8
    rax = t5;

    // 0x141dbfb4b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141dbfb54: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141dbfb5d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141dbfb66: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141dbfb75: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141dbfb81: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141dbfb89: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141dbfb95: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141dbfba4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141dbfbb0: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141dbfbbf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141dbfbf0: mov rax, r14
    rax = v2805;

    // 0x141dbfc06: imul rbx, rdi
    rbx = v3181;

    // 0x141dbfc45: mov rdi, r9
    rdi = v3246;

    // 0x141dbfc52: mov r12, rdi
    r12 = v3250;

    // 0x141dbfc6c: mov r8, rsi
    r8 = v3289;

    // 0x141dbfc72: add r15, r13
    r15 = v3302;

    // 0x141dbfc85: mov r13, rdx
    r13 = v3070;

    // 0x141dbfc92: imul r12, rcx
    r12 = v3328;

    // 0x141dbfcc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x141dbfccc: sub r13, rcx
    r13 = t6;

    // 0x141dbfccf: add r10, r13
    r10 = t7;

    // 0x141dbfcd2: sub r10, rbx
    r10 = t8;

    // 0x141dbfcdf: add r15, r10
    r15 = t9;

    // 0x141dbfce2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2920;

    // 0x141dbfce6: imul r15, rsi
    r15 = v3438;

    // 0x141dbfcea: lea r10, [rbx + r15]
    r10 = t10;

    // 0x141dbfcee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2809;

    // 0x141dbfcf2: sub rdx, r10
    rdx = t11;

    // 0x141dbfcff: add r12, rdx
    r12 = t12;

    // 0x141dbfd1f: add rdx, r13
    rdx = t13;

    // 0x141dbfd22: sub rdx, rbx
    rdx = t14;

    // 0x141dbfd29: mov rbx, r8
    rbx = v3300;

    // 0x141dbfd30: add rdx, rax
    rdx = v3509;

    // 0x141dbfd33: sub rdx, r15
    rdx = t15;

    // 0x141dbfd36: mov r13, qword ptr [rbp - 0x20]
    r13 = v2888;

    // 0x141dbfd3a: imul r12, r13
    r12 = v3466;

    // 0x141dbfd3e: sub rdx, r12
    rdx = t16;

    // 0x141dbfd4b: add rax, rdx
    rax = t17;

    // 0x141dbfd4e: add r10, rcx
    r10 = t18;

    // 0x141dbfd51: add r10, r12
    r10 = t19;

    // 0x141dbfd54: mov r8, qword ptr [rbp - 0x10]
    r8 = v3224;

    // 0x141dbfd58: imul rax, r8
    rax = v3566;

    // 0x141dbfd5c: add r10, rax
    r10 = t20;

    // 0x141dbfd97: mov r15, rsi
    r15 = v3446;

    // 0x141dbfd9a: imul rax, rsi
    rax = v3636;

    // 0x141dbfda4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3057;

    // 0x141dbfddf: add rdx, rsi
    rdx = v3725;

    // 0x141dbfde2: imul r10, r13
    r10 = v3678;

    // 0x141dbfdfc: imul rcx, r8
    rcx = v3755;

    // 0x141dbfe00: mov r13, r8
    r13 = v3590;

    // 0x141dbfe0b: mov rsi, r12
    rsi = v3606;

    // 0x141dbfe16: mov r9, r12
    r9 = v3606;

    // 0x141dbfe44: mov rdx, rcx
    rdx = v3880;

    // 0x141dbfe4b: or rsi, rdx
    rsi = v3890;

    // 0x141dbfe8e: or rcx, rdx
    rcx = v3999;

    // 0x141dbfe91: mov rsi, rcx
    rsi = v4006;

    // 0x141dbfeae: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3070;

    // 0x141dbfeb2: sub rcx, rsi
    rcx = v4034;

    // 0x141dbfeb5: mov r8, rsi
    r8 = v4013;

    // 0x141dbfecf: imul rdx, r15
    rdx = v4057;

    // 0x141dbfee3: imul rdi, r13
    rdi = v4096;

    // 0x141dbfee7: add rdi, r8
    rdi = v4104;

    // 0x141dbfefa: mov r10, qword ptr [rbp - 0x28]
    r10 = v2809;

    // 0x141dbfefe: mov rcx, r10
    rcx = v4133;

    // 0x141dbff01: sub rcx, rsi
    rcx = t21;

    // 0x141dbff0e: add rdx, rcx
    rdx = t22;

    // 0x141dbff11: mov cl, byte ptr [rbp - 1]
    rcx = t23;

    // 0x141dbff14: or cl, r13b
    rcx = t24;

    // 0x141dbff1a: imul rdx, rcx
    rdx = v4147;

    // 0x141dbff1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x141dbff22: add rsi, r8
    rsi = t25;

    // 0x141dbff25: add rsi, rdx
    rsi = t26;

    // 0x141dbff3c: sub r10, rdx
    r10 = t27;

    // 0x141dbff49: add rsi, r10
    rsi = t28;

    // 0x141dbff4c: imul rsi, rcx
    rsi = v4218;

    // 0x141dbff50: add rdx, r8
    rdx = t29;

    // 0x141dbff53: mov rbx, rdx
    rbx = v4230;

    // 0x141dbff60: mov r8, r12
    r8 = v3606;

    // 0x141dbff63: xor r8, rdx
    r8 = v4240;

    // 0x141dbff6a: mov rcx, r8
    rcx = v4251;

    // 0x141dbff71: mov r10, r8
    r10 = v4251;

    // 0x141dbff7b: add rbx, rsi
    rbx = t30;

    // 0x141dbff8c: mov r15, r10
    r15 = v4306;

    // 0x141dbff99: mov r8, r12
    r8 = v3606;

    // 0x141dbff9c: xor r8, rsi
    r8 = v4312;

    // 0x141dbffa3: mov rcx, r8
    rcx = v4323;

    // 0x141dbffaa: mov rdx, r8
    rdx = v4323;

    // 0x141dbffc1: mov r10, r12
    r10 = v3606;

    // 0x141dbffc4: xor r10, r9
    r10 = v4359;

    // 0x141dbffcb: mov rcx, r10
    rcx = v4370;

    // 0x141dbffd2: mov r8, r10
    r8 = v4370;

    // 0x141dbfff4: mov r9, r12
    r9 = v3606;

    // 0x141dbfffe: xor r9, rsi
    r9 = v4421;

    // 0x141dc0005: mov rcx, r9
    rcx = v4443;

    // 0x141dc000c: mov r10, r9
    r10 = v4443;

    // 0x141dc007e: mov r9, r12
    r9 = v3606;

    // 0x141dc0081: xor r9, r8
    r9 = v4597;

    // 0x141dc0088: mov rcx, r9
    rcx = v4608;

    // 0x141dc008f: mov r10, r9
    r10 = v4608;

    // 0x141dc00c7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3031;

    // 0x141dc00cb: mov rdx, r15
    rdx = v4678;

    // 0x141dc00ce: xor rdx, r10
    rdx = t31;

    // 0x141dc00d1: imul rdx, r10
    rdx = t32;

    // 0x141dc00d5: mov rcx, rdx
    rcx = v4689;

    // 0x141dc00d8: shr rcx, 0x3c
    rcx = t33;

    // 0x141dc00dc: mov r8, rdx
    r8 = v4689;

    // 0x141dc00df: shr r8, 0x20
    r8 = t34;

    // 0x141dc00e3: shr r8, cl
    r8 = t35;

    // 0x141dc00e6: xor r8, rdx
    r8 = t36;

    // 0x141dc00f3: mov rbx, r15
    rbx = v4678;

    // 0x141dc00f6: xor rbx, r9
    rbx = t37;

    // 0x141dc00f9: imul rbx, r9
    rbx = t38;

    // 0x141dc00fd: mov rcx, rbx
    rcx = v4736;

    // 0x141dc0100: shr rcx, 0x3c
    rcx = t39;

    // 0x141dc0104: mov rdx, rbx
    rdx = v4736;

    // 0x141dc0107: shr rdx, 0x20
    rdx = t40;

    // 0x141dc010b: shr rdx, cl
    rdx = t41;

    // 0x141dc010e: imul r8, r10
    r8 = t42;

    // 0x141dc0112: xor rdx, rbx
    rdx = t43;

    // 0x141dc0115: imul rdx, r9
    rdx = t44;

    // 0x141dc0119: xor r8, rdx
    r8 = t45;

    // 0x141dc0126: mov r10, r15
    r10 = v4678;

    // 0x141dc0129: xor r10, r9
    r10 = t46;

    // 0x141dc012c: imul r10, r9
    r10 = t47;

    // 0x141dc0130: mov rcx, r10
    rcx = v4798;

    // 0x141dc0133: shr rcx, 0x3c
    rcx = t48;

    // 0x141dc0137: mov rbx, r10
    rbx = v4798;

    // 0x141dc013a: shr rbx, 0x20
    rbx = t49;

    // 0x141dc013e: shr rbx, cl
    rbx = t50;

    // 0x141dc014b: xor rcx, r8
    rcx = t51;

    // 0x141dc014e: xor rbx, r10
    rbx = t52;

    // 0x141dc0151: imul rbx, r9
    rbx = t53;

    // 0x141dc0155: xor rbx, rdx
    rbx = t54;

    // 0x141dc0162: xor r10, rbx
    r10 = t55;

    // 0x141dc0165: or r10, rcx
    r10 = t56;

    // 0x141dc0172: mov r9, r15
    r9 = v4678;

    // 0x141dc0175: xor r9, r8
    r9 = t57;

    // 0x141dc0178: imul r9, r8
    r9 = t58;

    // 0x141dc017c: mov rcx, r9
    rcx = v4881;

    // 0x141dc017f: shr rcx, 0x3c
    rcx = t59;

    // 0x141dc0183: mov rbx, r9
    rbx = v4881;

    // 0x141dc0186: shr rbx, 0x20
    rbx = t60;

    // 0x141dc018a: shr rbx, cl
    rbx = t61;

    // 0x141dc018d: xor rbx, r9
    rbx = t62;

    // 0x141dc0190: imul rbx, r8
    rbx = t63;

    // 0x141dc0194: xor rbx, rdx
    rbx = t64;

    // 0x141dc01a1: xor rcx, rbx
    rcx = t65;

    // 0x141dc01af: mov r14, r11
    r14 = v2794;

    // 0x141dc01be: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2920;

    // 0x141dc01d3: sub r8, rsi
    r8 = v4989;

    // 0x141dc01d6: imul r8, r9
    r8 = v4991;

    // 0x141dc01dd: or rcx, r10
    rcx = t66;

    // 0x141dc01e0: sete r13b
    r13 = t67;

    // 0x141dc01ee: mov r10, r15
    r10 = v4678;

    // 0x141dc01f1: xor r10, r9
    r10 = t68;

    // 0x141dc01f4: imul r10, r9
    r10 = t69;

    // 0x141dc01f8: mov rcx, r10
    rcx = v5030;

    // 0x141dc01fb: shr rcx, 0x3c
    rcx = t70;

    // 0x141dc01ff: mov r11, r10
    r11 = v5030;

    // 0x141dc0202: shr r11, 0x20
    r11 = t71;

    // 0x141dc0206: shr r11, cl
    r11 = t72;

    // 0x141dc0209: and r13d, ebx
    r13 = t73;

    // 0x141dc020c: xor r11, r10
    r11 = t74;

    // 0x141dc020f: imul r11, r9
    r11 = t75;

    // 0x141dc0213: xor r11, rdx
    r11 = t76;

    // 0x141dc021d: add r8, rsi
    r8 = v4999;

    // 0x141dc0220: mov rcx, r11
    rcx = v5078;

    // 0x141dc0223: sub rcx, r8
    rcx = t77;

    // 0x141dc0230: add rbx, rcx
    rbx = t78;

    // 0x141dc0233: imul rbx, r13
    rbx = t79;

    // 0x141dc0237: add rbx, r8
    rbx = t80;

    // 0x141dc0244: mov r8, r15
    r8 = v4678;

    // 0x141dc0247: xor r8, rsi
    r8 = t81;

    // 0x141dc024a: imul r8, rsi
    r8 = t82;

    // 0x141dc024e: mov rcx, r8
    rcx = v5147;

    // 0x141dc0251: shr rcx, 0x3c
    rcx = t83;

    // 0x141dc0255: mov rdx, r8
    rdx = v5147;

    // 0x141dc0258: shr rdx, 0x20
    rdx = t84;

    // 0x141dc025c: shr rdx, cl
    rdx = t85;

    // 0x141dc025f: xor rdx, r8
    rdx = t86;

    // 0x141dc026c: mov r10, r15
    r10 = v4678;

    // 0x141dc026f: xor r10, r9
    r10 = t87;

    // 0x141dc0272: imul r10, r9
    r10 = t88;

    // 0x141dc0276: mov rcx, r10
    rcx = v5194;

    // 0x141dc0279: shr rcx, 0x3c
    rcx = t89;

    // 0x141dc027d: mov r8, r10
    r8 = v5194;

    // 0x141dc0280: shr r8, 0x20
    r8 = t90;

    // 0x141dc0284: shr r8, cl
    r8 = t91;

    // 0x141dc0287: imul rdx, rsi
    rdx = t92;

    // 0x141dc028b: xor r8, r10
    r8 = t93;

    // 0x141dc028e: imul r8, r9
    r8 = t94;

    // 0x141dc0292: xor r8, rdx
    r8 = t95;

    // 0x141dc029f: mov r9, r15
    r9 = v4678;

    // 0x141dc02a2: xor r9, rsi
    r9 = t96;

    // 0x141dc02a5: imul r9, rsi
    r9 = t97;

    // 0x141dc02a9: mov rcx, r9
    rcx = v5256;

    // 0x141dc02ac: shr rcx, 0x3c
    rcx = t98;

    // 0x141dc02b0: mov r10, r9
    r10 = v5256;

    // 0x141dc02b3: shr r10, 0x20
    r10 = t99;

    // 0x141dc02b7: shr r10, cl
    r10 = t100;

    // 0x141dc02c4: xor rcx, r8
    rcx = t101;

    // 0x141dc02c7: xor r10, r9
    r10 = t102;

    // 0x141dc02ca: imul r10, rsi
    r10 = t103;

    // 0x141dc02ce: xor r10, rdx
    r10 = t104;

    // 0x141dc02db: xor r8, r10
    r8 = t105;

    // 0x141dc02de: or r8, rcx
    r8 = t106;

    // 0x141dc02eb: mov r9, r15
    r9 = v4678;

    // 0x141dc02ee: xor r9, rsi
    r9 = t107;

    // 0x141dc02f1: imul r9, rsi
    r9 = t108;

    // 0x141dc02f5: mov rcx, r9
    rcx = v5339;

    // 0x141dc02f8: shr rcx, 0x3c
    rcx = t109;

    // 0x141dc02fc: mov r10, r9
    r10 = v5339;

    // 0x141dc02ff: shr r10, 0x20
    r10 = t110;

    // 0x141dc0303: shr r10, cl
    r10 = t111;

    // 0x141dc0306: xor r10, r9
    r10 = t112;

    // 0x141dc0309: imul r10, rsi
    r10 = t113;

    // 0x141dc030d: xor r10, rdx
    r10 = t114;

    // 0x141dc031a: xor rcx, r10
    rcx = t115;

    // 0x141dc031d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2888;

    // 0x141dc0331: sub rsi, rbx
    rsi = t116;

    // 0x141dc033c: imul rsi, r9
    rsi = v5408;

    // 0x141dc0343: or rcx, r8
    rcx = t117;

    // 0x141dc0346: sete r9b
    r9 = t118;

    // 0x141dc034a: mov r11, r9
    r11 = v5447;

    // 0x141dc035b: mov r9, r15
    r9 = v4678;

    // 0x141dc035e: xor r9, r8
    r9 = t119;

    // 0x141dc0361: imul r9, r8
    r9 = t120;

    // 0x141dc0365: mov rcx, r9
    rcx = v5466;

    // 0x141dc0368: shr rcx, 0x3c
    rcx = t121;

    // 0x141dc036c: mov r15, r9
    r15 = v5466;

    // 0x141dc036f: shr r15, 0x20
    r15 = t122;

    // 0x141dc0373: shr r15, cl
    r15 = t123;

    // 0x141dc0384: and r11d, r10d
    r11 = t124;

    // 0x141dc0387: xor r15, r9
    r15 = t125;

    // 0x141dc038a: imul r15, r8
    r15 = t126;

    // 0x141dc038e: xor r15, rdx
    r15 = t127;

    // 0x141dc0395: mov rcx, r15
    rcx = v5527;

    // 0x141dc0398: sub rcx, rbx
    rcx = t128;

    // 0x141dc039b: sub rcx, rsi
    rcx = t129;

    // 0x141dc03a8: add rax, rcx
    rax = t130;

    // 0x141dc03ae: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3224;

    // 0x141dc03b4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3300;

    // 0x141dc03bb: imul rax, r11
    rax = t131;

    // 0x141dc03bf: mov r15, r11
    r15 = v5509;

    // 0x141dc03c9: lea rdx, [rbx + rsi]
    rdx = t132;

    // 0x141dc03cd: add rdx, rax
    rdx = t133;

    // 0x141dc03da: sub rdi, rdx
    rdi = t134;

    // 0x141dc03e0: imul rdi, rcx
    rdi = v5622;

    // 0x141dc03e4: mov r9, rcx
    r9 = v5630;

    // 0x141dc03e7: add rdx, rdi
    rdx = t135;

    // 0x141dc03f4: sub rcx, rdx
    rcx = t136;

    // 0x141dc03f7: add rbx, qword ptr [rbp - 0x88]
    rbx = t137;

    // 0x141dc03fe: add rbx, rsi
    rbx = t138;

    // 0x141dc0401: add rbx, rax
    rbx = t139;

    // 0x141dc0404: add rbx, rdi
    rbx = t140;

    // 0x141dc0411: add rax, rbx
    rax = t141;

    // 0x141dc041c: mov r8, rdx
    r8 = v5698;

    // 0x141dc041f: add rax, rcx
    rax = v5690;

    // 0x141dc042f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3379;

    // 0x141dc0436: mov rdx, r11
    rdx = v5742;

    // 0x141dc044c: mov rax, r11
    rax = v5742;

    // 0x141dc0452: mov rsi, r12
    rsi = v4669;

    // 0x141dc0455: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3005;

    // 0x141dc0479: mov rsi, rcx
    rsi = v5806;

    // 0x141dc047c: sub rsi, rdi
    rsi = t142;

    // 0x141dc047f: add rdx, rsi
    rdx = v5812;

    // 0x141dc0482: add rax, rsi
    rax = v5812;

    // 0x141dc0485: add r12, rdi
    r12 = v5792;

    // 0x141dc0488: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5820;

    // 0x141dc048d: sub rcx, rdx
    rcx = t143;

    // 0x141dc0490: sub rax, rdx
    rax = t144;

    // 0x141dc0493: add r12, rdx
    r12 = t145;

    // 0x141dc04a1: or rdx, qword ptr [rbp - 0x58]
    rdx = v2963;

    // 0x141dc04a5: or r15, qword ptr [rbp - 0x18]
    r15 = t146;

    // 0x141dc04a9: or rdx, r15
    rdx = v5899;

    // 0x141dc04ac: mov rdi, rdx
    rdi = v5906;

    // 0x141dc04ba: or r15, r13
    r15 = t147;

    // 0x141dc04c1: mov rdx, rcx
    rdx = v5848;

    // 0x141dc04c4: imul rdx, r15
    rdx = t148;

    // 0x141dc04c8: sub rax, rdx
    rax = t149;

    // 0x141dc04cb: sub rcx, rdx
    rcx = t150;

    // 0x141dc04ce: add r12, rdx
    r12 = t151;

    // 0x141dc04d1: imul rax, r9
    rax = v5961;

    // 0x141dc04d5: sub rcx, rax
    rcx = t152;

    // 0x141dc04d8: add r12, rax
    r12 = t153;

    // 0x141dc04df: add r12, rcx
    r12 = v5997;

    // 0x141dc04ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3018;

    // 0x141dc04f3: sub rsi, rax
    rsi = t154;

    // 0x141dc0500: add rsi, rcx
    rsi = t155;

    // 0x141dc0503: or rdi, r13
    rdi = t156;

    // 0x141dc0506: mov rdx, rdi
    rdx = v6046;

    // 0x141dc0509: mov r13, rdi
    r13 = v6046;

    // 0x141dc0510: imul rdx, rsi
    rdx = t157;

    // 0x141dc0514: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3098;

    // 0x141dc0518: sub rdi, rdx
    rdi = t158;

    // 0x141dc051b: sub rdi, rax
    rdi = t159;

    // 0x141dc051e: add rdi, rcx
    rdi = t160;

    // 0x141dc0521: imul rdi, r9
    rdi = v6090;

    // 0x141dc052c: sub rsi, rdi
    rsi = t161;

    // 0x141dc052f: sub rsi, rdx
    rsi = t162;

    // 0x141dc0532: add rdx, rax
    rdx = t163;

    // 0x141dc0535: add rdx, rdi
    rdx = t164;

    // 0x141dc0542: add rax, rdx
    rax = t165;

    // 0x141dc054d: add rax, rsi
    rax = v6147;

    // 0x141dc055a: or al, byte ptr [rbp - 2]
    rax = t166;

    // 0x141dc056b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3044;

    // 0x141dc0572: imul rdx, rsi
    rdx = t167;

    // 0x141dc0576: movzx r9d, al
    r9 = t168;

    // 0x141dc057a: imul r9, rsi
    r9 = t169;

    // 0x141dc0588: imul rax, r9
    rax = t170;

    // 0x141dc058c: add rax, rdx
    rax = t171;

    // 0x141dc0599: imul rdx, rsi
    rdx = t172;

    // 0x141dc059d: imul r9, rcx
    r9 = t173;

    // 0x141dc05a1: add r9, rdx
    r9 = t174;

    // 0x141dc05a8: add r9, rax
    r9 = v6229;

    // 0x141dc05ab: mov rax, r11
    rax = v5742;

    // 0x141dc05c5: and rsi, r8
    rsi = v6287;

    // 0x141dc05e4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4180;

    // 0x141dc05eb: mov bl, byte ptr [rbp - 4]
    rbx = t175;

    // 0x141dc05f8: or rcx, r8
    rcx = v6321;

    // 0x141dc05fb: mov rdi, r11
    rdi = v5742;

    // 0x141dc0620: or r10, rax
    r10 = v6414;

    // 0x141dc0623: mov r15, qword ptr [rbp - 0x70]
    r15 = v3072;

    // 0x141dc0627: sub r15, rcx
    r15 = v6437;

    // 0x141dc062e: imul r15, r13
    r15 = t176;

    // 0x141dc065f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4280;

    // 0x141dc067d: seta sil
    rsi = t177;

    // 0x141dc0694: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2673;

    // 0x141dc069b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5706;

    // 0x141dc06a6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6170;

    // 0x141dc06b5: mov r12, rdx
    r12 = v6594;

    // 0x141dc06d0: sub rdx, rcx
    rdx = v6656;

    // 0x141dc06d3: add rdx, rax
    rdx = v6673;

    // 0x141dc06d6: lea rax, [r15 + rcx]
    rax = v6458;

    // 0x141dc06da: sub rdx, r15
    rdx = t178;

    // 0x141dc06dd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6439;

    // 0x141dc06e1: sub rcx, r15
    rcx = t179;

    // 0x141dc06e4: mov r13, qword ptr [rbp - 0x90]
    r13 = v5636;

    // 0x141dc06eb: imul rdx, r13
    rdx = v6698;

    // 0x141dc06ef: add rax, rdx
    rax = t180;

    // 0x141dc06f2: sub rcx, rdx
    rcx = t181;

    // 0x141dc06f5: mov r10, qword ptr [rbp - 0x10]
    r10 = v5704;

    // 0x141dc06fd: add rcx, rax
    rcx = v6722;

    // 0x141dc0708: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4013;

    // 0x141dc070c: mov rdx, rsi
    rdx = v6763;

    // 0x141dc070f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4669;

    // 0x141dc0736: add rax, rsi
    rax = v6763;

    // 0x141dc0739: sub rcx, rsi
    rcx = v6781;

    // 0x141dc0746: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4952;

    // 0x141dc076a: add rsi, rcx
    rsi = v6814;

    // 0x141dc076d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3085;

    // 0x141dc0774: add rdi, rcx
    rdi = v6793;

    // 0x141dc0777: add rdx, rcx
    rdx = v6824;

    // 0x141dc077a: mov r9, qword ptr [rbp - 0x28]
    r9 = v4971;

    // 0x141dc077e: imul rsi, r9
    rsi = v6831;

    // 0x141dc0782: add rax, rsi
    rax = v6859;

    // 0x141dc078b: mov r11, qword ptr [rbp - 0x40]
    r11 = v5937;

    // 0x141dc078f: imul r11, rdi
    r11 = t182;

    // 0x141dc0793: sub rdx, r11
    rdx = t183;

    // 0x141dc07a0: add rcx, rdx
    rcx = t184;

    // 0x141dc07a3: add rax, r11
    rax = t185;

    // 0x141dc07a6: mov rdx, rdi
    rdx = v6871;

    // 0x141dc07a9: sub rdx, r11
    rdx = t186;

    // 0x141dc07ac: imul rcx, r13
    rcx = v6903;

    // 0x141dc07b0: add rax, rcx
    rax = t187;

    // 0x141dc07b3: sub rdx, rcx
    rdx = t188;

    // 0x141dc07ba: add rdx, rax
    rdx = v6933;

    // 0x141dc07c5: mov rax, qword ptr [rbp - 0x50]
    rax = v5872;

    // 0x141dc07cf: and eax, dword ptr [rbp - 0x60]
    rax = t189;

    // 0x141dc07d2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4553;

    // 0x141dc07d6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5078;

    // 0x141dc07dd: sub rsi, rdx
    rsi = t190;

    // 0x141dc07ea: add rcx, rsi
    rcx = t191;

    // 0x141dc07ed: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5060;

    // 0x141dc07f4: imul rcx, r15
    rcx = t192;

    // 0x141dc07f8: add rcx, rdx
    rcx = t193;

    // 0x141dc0805: sub rdx, rcx
    rdx = t194;

    // 0x141dc0808: mov r10, qword ptr [rbp - 0x18]
    r10 = v5416;

    // 0x141dc080c: imul rdx, r10
    rdx = v7029;

    // 0x141dc0810: add rdx, rcx
    rdx = t195;

    // 0x141dc0813: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5527;

    // 0x141dc0817: sub rsi, rdx
    rsi = t196;

    // 0x141dc0824: add rcx, rsi
    rcx = t197;

    // 0x141dc0827: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5509;

    // 0x141dc082e: imul rcx, rbx
    rcx = t198;

    // 0x141dc0832: add rcx, rdx
    rcx = t199;

    // 0x141dc0846: mov rdx, r8
    rdx = v6767;

    // 0x141dc0857: add rsi, r11
    rsi = v7101;

    // 0x141dc085a: imul rsi, r9
    rsi = v7103;

    // 0x141dc087c: imul r8, r15
    r8 = t200;

    // 0x141dc0880: sub r11, r8
    r11 = t201;

    // 0x141dc0883: add rdi, r11
    rdi = t202;

    // 0x141dc0886: imul rdi, r10
    rdi = v7151;

    // 0x141dc088a: sub r11, rdi
    r11 = t203;

    // 0x141dc0897: add r9, r11
    r9 = t204;

    // 0x141dc089a: imul r9, rbx
    r9 = t205;

    // 0x141dc089e: sub r11, r9
    r11 = t206;

    // 0x141dc08ab: add r10, r11
    r10 = t207;

    // 0x141dc08ae: imul r10, r13
    r10 = v7195;

    // 0x141dc08b2: sub r11, r10
    r11 = t208;

    // 0x141dc08b5: mov rbx, r11
    rbx = v7207;

    // 0x141dc08c2: add r11, rbx
    r11 = t209;

    // 0x141dc08c5: and eax, 1
    rax = t210;

    // 0x141dc08c8: mov r14, qword ptr [rbp - 0x10]
    r14 = v5704;

    // 0x141dc08cc: or rax, r14
    rax = v7228;

    // 0x141dc08d9: sub rbx, rcx
    rbx = t211;

    // 0x141dc08e4: or r14, r13
    r14 = v6716;

    // 0x141dc08e7: or r14, r15
    r14 = t212;

    // 0x141dc08ea: or r14, qword ptr [rbp - 0x58]
    r14 = t213;

    // 0x141dc08ee: mov r15, qword ptr [rbp - 0x100]
    r15 = v3111;

    // 0x141dc08f5: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3139;

    // 0x141dc08fc: sub r15, r13
    r15 = v7283;

    // 0x141dc08ff: imul r14, r15
    r14 = t214;

    // 0x141dc0903: add r14, r13
    r14 = v7295;

    // 0x141dc090e: mov r14, qword ptr [rbp - 0x108]
    r14 = v3124;

    // 0x141dc0915: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3606;

    // 0x141dc091c: sub r14, r15
    r14 = v7318;

    // 0x141dc091f: imul rax, r14
    rax = t215;

    // 0x141dc0923: add rax, r15
    rax = v7330;

    // 0x141dc092e: add rcx, qword ptr [rbp - 0x88]
    rcx = t216;

    // 0x141dc093f: add rax, rcx
    rax = t217;

    // 0x141dc0942: add rax, rbx
    rax = v7363;

    // 0x141dc094d: add rdx, qword ptr [rbp - 0x80]
    rdx = v3070;

    // 0x141dc0954: add rdx, r8
    rdx = t218;

    // 0x141dc0957: add rdx, rdi
    rdx = t219;

    // 0x141dc095a: add rdx, r9
    rdx = t220;

    // 0x141dc095d: add rdx, r10
    rdx = t221;

    // 0x141dc0960: add rdx, r11
    rdx = v7430;

    // 0x141dc096d: add rax, rdx
    rax = t222;

    // 0x141dc0970: add rax, qword ptr [rbp - 0x20]
    rax = t223;

    // 0x141dc097b: pop rbp
    rbp = v2057;

    // 0x14042b79e: mov rsp, r12
    rsp = v6644;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6009;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6620;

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
    rsi = v6259;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6744;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6953;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7299;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7334;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7496;

    // 0x14014ff7b: mov rax, rcx
    rax = v7490;

    // 0x14014ff88: mov r10, rsi
    r10 = v7624;

    // 0x14014ff8b: imul r10, r8
    r10 = t224;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7632;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t225;

    // 0x14014ff96: mov rcx, r10
    rcx = v7632;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t226;

    // 0x14014ff9d: shr rbx, cl
    rbx = t227;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7546;

    // 0x14014ffa3: xor rbx, r10
    rbx = t228;

    // 0x14014ffa6: imul rbx, r8
    rbx = t229;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t230;

    // 0x14014ffad: shl rax, 0x30
    rax = t231;

    // 0x14014ffb1: or rax, r9
    rax = t232;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t233;

    // 0x14014ffc9: neg rcx
    rcx = t234;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t235;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t236;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t237;

    // 0x14014fff8: imul rdx, rbx
    rdx = t238;

    // 0x140150003: sub r9, rdx
    r9 = t239;

    // 0x140150006: mov rdx, rax
    rdx = v7688;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1403b8a48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413544cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413544e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dbfa8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dbfac2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t324;
    *(uint8_t*)0x7fff001fee0e = t325;
    *(uint8_t*)0x7fff001fee0d = t326;
    *(uint8_t*)0x7fff001fee0c = t327;
    *(uint8_t*)0x7fff001fee0b = t328;
    *(uint8_t*)0x7fff001fee0a = t329;
    *(uint8_t*)0x7fff001fee09 = t330;
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x141dbfac6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141dbfae4: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x31ae07bf90a8c3ff;

    // 0x141dbfae7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141dbfaf7: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x31ae07bf90a8c400;

    // 0x141dbfb00: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x141dbfb10: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7b72a4eb8bdc932a;

    // 0x141dbfb16: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x141dbfb1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x98;
    *(uint8_t*)0x7fff001fedae = 0x73;
    *(uint8_t*)0x7fff001fedad = 0x8d;
    *(uint8_t*)0x7fff001fedac = 0x87;
    *(uint8_t*)0x7fff001fedab = 0xb8;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0x6b;
    *(uint64_t*)0x7fff001feda8 = v2933;

    // 0x141dbfb31: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7b72a4eb8bdc9329;

    // 0x141dbfb37: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2963;

    // 0x141dbfb50: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t338;
    *(uint8_t*)0x7fff001fede6 = t339;
    *(uint8_t*)0x7fff001fede5 = t340;
    *(uint8_t*)0x7fff001fede4 = t341;
    *(uint8_t*)0x7fff001fede3 = t342;
    *(uint8_t*)0x7fff001fede2 = t343;
    *(uint8_t*)0x7fff001fede1 = t344;
    *(uint64_t*)0x7fff001fede0 = v3005;

    // 0x141dbfb59: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t345;
    *(uint8_t*)0x7fff001fedd6 = t346;
    *(uint8_t*)0x7fff001fedd5 = t347;
    *(uint8_t*)0x7fff001fedd4 = t348;
    *(uint8_t*)0x7fff001fedd3 = t349;
    *(uint8_t*)0x7fff001fedd2 = t350;
    *(uint8_t*)0x7fff001fedd1 = t351;
    *(uint64_t*)0x7fff001fedd0 = v3018;

    // 0x141dbfb62: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v3031;

    // 0x141dbfb6e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t359;
    *(uint8_t*)0x7fff001fed56 = t360;
    *(uint8_t*)0x7fff001fed55 = t361;
    *(uint8_t*)0x7fff001fed54 = t362;
    *(uint8_t*)0x7fff001fed53 = t363;
    *(uint8_t*)0x7fff001fed52 = t364;
    *(uint8_t*)0x7fff001fed51 = t365;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x141dbfb7d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3057;

    // 0x141dbfb91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v3072;

    // 0x141dbfb9d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3085;

    // 0x141dbfbac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v3098;

    // 0x141dbfbb8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t380;
    *(uint8_t*)0x7fff001fed36 = t381;
    *(uint8_t*)0x7fff001fed35 = t382;
    *(uint8_t*)0x7fff001fed34 = t383;
    *(uint8_t*)0x7fff001fed33 = t384;
    *(uint8_t*)0x7fff001fed32 = t385;
    *(uint8_t*)0x7fff001fed31 = t386;
    *(uint64_t*)0x7fff001fed30 = v3111;

    // 0x141dbfbc7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t387;
    *(uint8_t*)0x7fff001fed2e = t388;
    *(uint8_t*)0x7fff001fed2d = t389;
    *(uint8_t*)0x7fff001fed2c = t390;
    *(uint8_t*)0x7fff001fed2b = t391;
    *(uint8_t*)0x7fff001fed2a = t392;
    *(uint8_t*)0x7fff001fed29 = t393;
    *(uint64_t*)0x7fff001fed28 = v3124;

    // 0x141dbfbdc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x141dbfc14: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1f82ab8c03185905;

    // 0x141dbfc17: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141dbfc27: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1f82ab8c03185906;

    // 0x141dbfc2d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3224;

    // 0x141dbfc4b: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141dbfc88: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x141dbfca7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3379;

    // 0x141dbfd2c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3300;

    // 0x141dbfe31: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbfe3a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141dbfe64: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbfeb8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141dbff28: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t394;
    *(uint8_t*)0x7fff001fed76 = t395;
    *(uint8_t*)0x7fff001fed75 = t396;
    *(uint8_t*)0x7fff001fed74 = t397;
    *(uint8_t*)0x7fff001fed73 = t398;
    *(uint8_t*)0x7fff001fed72 = t399;
    *(uint8_t*)0x7fff001fed71 = t400;
    *(uint64_t*)0x7fff001fed70 = v4180;

    // 0x141dbff7e: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t401;
    *(uint8_t*)0x7fff001fed6e = t402;
    *(uint8_t*)0x7fff001fed6d = t403;
    *(uint8_t*)0x7fff001fed6c = t404;
    *(uint8_t*)0x7fff001fed6b = t405;
    *(uint8_t*)0x7fff001fed6a = t406;
    *(uint8_t*)0x7fff001fed69 = t407;
    *(uint64_t*)0x7fff001fed68 = v4280;

    // 0x141dbfff7: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3606;

    // 0x141dc0043: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x30;

    // 0x141dc0055: mov dword ptr [rbp - 0x74], esi
    *(uint8_t*)0x7fff001fedbf = 0xb0;
    *(uint8_t*)0x7fff001fedbe = 0xf7;
    *(uint8_t*)0x7fff001fedbd = 0x30;
    *(uint8_t*)0x7fff001fedbc = 0x71;
    *(uint32_t*)0x7fff001fedbc = 0xb0f73071;

    // 0x141dc005b: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xba;
    *(uint8_t*)0x7fff001fee04 = 0xfd;
    *(uint8_t*)0x7fff001fee03 = 0x77;
    *(uint8_t*)0x7fff001fee02 = 0x60;
    *(uint8_t*)0x7fff001fee01 = 0x3e;
    *(uint64_t*)0x7fff001fee00 = v4553;

    // 0x141dc00ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9eb474443f3453b4;

    // 0x141dc01a8: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4669;

    // 0x141dc01b8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x6e;

    // 0x141dc01c5: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4971;

    // 0x141dc0209: and r13d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x141dc0216: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t409;
    *(uint8_t*)0x7fff001fed7e = t410;
    *(uint8_t*)0x7fff001fed7d = t411;
    *(uint8_t*)0x7fff001fed7c = t412;
    *(uint8_t*)0x7fff001fed7b = t413;
    *(uint8_t*)0x7fff001fed7a = t414;
    *(uint8_t*)0x7fff001fed79 = t415;
    *(uint64_t*)0x7fff001fed78 = v5078;

    // 0x141dc0338: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5416;

    // 0x141dc034d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2e = t416;

    // 0x141dc0380: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4116;

    // 0x141dc0384: and r11d, r10d
    *(bytes<0>*)<sym> = t417;

    // 0x141dc0391: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t418;
    *(uint8_t*)0x7fff001fedfe = t419;
    *(uint8_t*)0x7fff001fedfd = t420;
    *(uint8_t*)0x7fff001fedfc = t421;
    *(uint8_t*)0x7fff001fedfb = t422;
    *(uint8_t*)0x7fff001fedfa = t423;
    *(uint8_t*)0x7fff001fedf9 = t424;
    *(uint64_t*)0x7fff001fedf8 = v5527;

    // 0x141dc03c2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v5509;

    // 0x141dc0422: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t432;
    *(uint8_t*)0x7fff001fee16 = t433;
    *(uint8_t*)0x7fff001fee15 = t434;
    *(uint8_t*)0x7fff001fee14 = t435;
    *(uint8_t*)0x7fff001fee13 = t436;
    *(uint8_t*)0x7fff001fee12 = t437;
    *(uint8_t*)0x7fff001fee11 = t438;
    *(uint64_t*)0x7fff001fee10 = v5706;

    // 0x141dc043f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xa8;
    *(uint8_t*)0x7fff001fed9e = 0x2c;
    *(uint8_t*)0x7fff001fed9d = 0x62;
    *(uint8_t*)0x7fff001fed9c = 0x20;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0x99;
    *(uint8_t*)0x7fff001fed99 = 0xa9;
    *(uint64_t*)0x7fff001fed98 = v4952;

    // 0x141dc049a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5872;

    // 0x141dc04af: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t439;
    *(uint8_t*)0x7fff001fedde = t440;
    *(uint8_t*)0x7fff001feddd = t441;
    *(uint8_t*)0x7fff001feddc = t442;
    *(uint8_t*)0x7fff001feddb = t443;
    *(uint8_t*)0x7fff001fedda = t444;
    *(uint8_t*)0x7fff001fedd9 = t445;
    *(uint64_t*)0x7fff001fedd8 = v5906;

    // 0x141dc04b3: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint8_t*)0x7fff001fed8b = t450;
    *(uint8_t*)0x7fff001fed8a = t451;
    *(uint8_t*)0x7fff001fed89 = t452;
    *(uint64_t*)0x7fff001fed88 = v5060;

    // 0x141dc04bd: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t453;
    *(uint8_t*)0x7fff001fedf6 = t454;
    *(uint8_t*)0x7fff001fedf5 = t455;
    *(uint8_t*)0x7fff001fedf4 = t456;
    *(uint8_t*)0x7fff001fedf3 = t457;
    *(uint8_t*)0x7fff001fedf2 = t458;
    *(uint8_t*)0x7fff001fedf1 = t459;
    *(uint64_t*)0x7fff001fedf0 = v5937;

    // 0x141dc050c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t460;
    *(uint8_t*)0x7fff001fedd6 = t461;
    *(uint8_t*)0x7fff001fedd5 = t462;
    *(uint8_t*)0x7fff001fedd4 = t463;
    *(uint8_t*)0x7fff001fedd3 = t464;
    *(uint8_t*)0x7fff001fedd2 = t465;
    *(uint8_t*)0x7fff001fedd1 = t466;
    *(uint64_t*)0x7fff001fedd0 = v6046;

    // 0x141dc0525: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5636;

    // 0x141dc0549: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5704;

    // 0x141dc0550: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t467;
    *(uint8_t*)0x7fff001fedce = t468;
    *(uint8_t*)0x7fff001fedcd = t469;
    *(uint8_t*)0x7fff001fedcc = t470;
    *(uint8_t*)0x7fff001fedcb = t471;
    *(uint8_t*)0x7fff001fedca = t472;
    *(uint8_t*)0x7fff001fedc9 = t473;
    *(uint64_t*)0x7fff001fedc8 = v6170;

    // 0x141dc0576: movzx r9d, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x141dc05ca: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc05d5: cmp rsi, r8
    *(bytes<0>*)<sym> = v6289;

    // 0x141dc062a: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t476;
    *(uint8_t*)0x7fff001fedc6 = t477;
    *(uint8_t*)0x7fff001fedc5 = t478;
    *(uint8_t*)0x7fff001fedc4 = t479;
    *(uint8_t*)0x7fff001fedc3 = t480;
    *(uint8_t*)0x7fff001fedc2 = t481;
    *(uint8_t*)0x7fff001fedc1 = t482;
    *(uint64_t*)0x7fff001fedc0 = v6439;

    // 0x141dc0650: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141dc066a: mov dword ptr [rdx + rsi], r13d
    *(uint8_t*)0x7fff001fed1b = 0xb0;
    *(uint8_t*)0x7fff001fed1a = 0xf7;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint8_t*)0x7fff001fed18 = 0x71;
    *(uint32_t*)0x7fff001fed18 = 0xb0f73071;

    // 0x141dc067a: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141dc0683: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dc0691: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dc069f: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t483;
    *(uint8_t*)0x7fff001fee46 = t484;
    *(uint8_t*)0x7fff001fee45 = t485;
    *(uint8_t*)0x7fff001fee44 = t486;
    *(uint8_t*)0x7fff001fee43 = t487;
    *(uint8_t*)0x7fff001fee42 = t488;
    *(uint8_t*)0x7fff001fee41 = t489;
    *(uint64_t*)0x7fff001fee40 = v6596;

    // 0x141dc06a2: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v6009;

    // 0x141dc06aa: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t497;
    *(uint8_t*)0x7fff001fee76 = t498;
    *(uint8_t*)0x7fff001fee75 = t499;
    *(uint8_t*)0x7fff001fee74 = t500;
    *(uint8_t*)0x7fff001fee73 = t501;
    *(uint8_t*)0x7fff001fee72 = t502;
    *(uint8_t*)0x7fff001fee71 = t503;
    *(uint64_t*)0x7fff001fee70 = v6620;

    // 0x141dc06ae: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v6259;

    // 0x141dc0700: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v6744;

    // 0x141dc07bd: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v6953;

    // 0x141dc07cf: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t525;

    // 0x141dc08c5: and eax, 1
    *(bytes<0>*)<sym> = t526;

    // 0x141dc0906: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t527;
    *(uint8_t*)0x7fff001fef96 = t528;
    *(uint8_t*)0x7fff001fef95 = t529;
    *(uint8_t*)0x7fff001fef94 = t530;
    *(uint8_t*)0x7fff001fef93 = t531;
    *(uint8_t*)0x7fff001fef92 = t532;
    *(uint8_t*)0x7fff001fef91 = t533;
    *(uint64_t*)0x7fff001fef90 = v7299;

    // 0x141dc0926: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v7334;

    // 0x141dc0945: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t541;
    *(uint8_t*)0x7fff001fefde = t542;
    *(uint8_t*)0x7fff001fefdd = t543;
    *(uint8_t*)0x7fff001fefdc = t544;
    *(uint8_t*)0x7fff001fefdb = t545;
    *(uint8_t*)0x7fff001fefda = t546;
    *(uint8_t*)0x7fff001fefd9 = t547;
    *(uint64_t*)0x7fff001fefd8 = v7371;

    // 0x14042b7a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x14042b7a6;

    // 0x14042b7ae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x14042b7b2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t548;
    *(uint8_t*)0x7fff001feff6 = t549;
    *(uint8_t*)0x7fff001feff5 = t550;
    *(uint8_t*)0x7fff001feff4 = t551;
    *(uint8_t*)0x7fff001feff3 = t552;
    *(uint8_t*)0x7fff001feff2 = t553;
    *(uint8_t*)0x7fff001feff1 = t554;
    *(uint64_t*)0x7fff001feff0 = v7502;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t555;
    *(uint8_t*)0x7fff001fefee = t556;
    *(uint8_t*)0x7fff001fefed = t557;
    *(uint8_t*)0x7fff001fefec = t558;
    *(uint8_t*)0x7fff001fefeb = t559;
    *(uint8_t*)0x7fff001fefea = t560;
    *(uint8_t*)0x7fff001fefe9 = t561;
    *(uint64_t*)0x7fff001fefe8 = v7510;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t562;
    *(uint8_t*)0x7fff001fefe6 = t563;
    *(uint8_t*)0x7fff001fefe5 = t564;
    *(uint8_t*)0x7fff001fefe4 = t565;
    *(uint8_t*)0x7fff001fefe3 = t566;
    *(uint8_t*)0x7fff001fefe2 = t567;
    *(uint8_t*)0x7fff001fefe1 = t568;
    *(uint64_t*)0x7fff001fefe0 = v7542;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t569;
    *(uint8_t*)0x7fff001fefde = t570;
    *(uint8_t*)0x7fff001fefdd = t571;
    *(uint8_t*)0x7fff001fefdc = t572;
    *(uint8_t*)0x7fff001fefdb = t573;
    *(uint8_t*)0x7fff001fefda = t574;
    *(uint8_t*)0x7fff001fefd9 = t575;
    *(uint64_t*)0x7fff001fefd8 = v7540;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;
```
