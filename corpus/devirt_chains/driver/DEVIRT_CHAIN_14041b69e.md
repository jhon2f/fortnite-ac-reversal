# Devirtualized pseudocode — chain driver_14041b69e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b69e` |
| seed | `0x1100b9c0757f34c4` |
| insns_emulated | `3747` |
| expected_insns | `1064` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc210` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 6567 |
| stmts after lifting | 2509 |
| constant-only writes before fold | 1340 |
| constant-only writes after fold  | 1340 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc212
```

## CSE common sub-expressions

```
    t1 = (v3129 * v2818)
    t2 = (v3157 * v2818)
    t3 = (v3159 + v2887)
    t4 = (v3239 >> 0x21)
    t5 = (0x18 + v2978)
    t6 = (v3248 & v3250)
    t7 = zext<?>(v3267)
    t8 = (v3268 << 0x21)
    t9 = (v3252 - v2887)
   t10 = (v3285 + v3276)
   t11 = (v3345 - v3301)
   t12 = (v3361 + v3353)
   t13 = (v3301 + v3343)
   t14 = (v4481 ^ v4477)
   t15 = (v4483 * v4477)
   t16 = (v4494 >> 0x3c)
   t17 = (v4503 >> 0x20)
   t18 = (v4505 >> (zext<64>(extract<7:0>(v4496)) & 0x3f))
   t19 = (v4521 ^ v4519)
   t20 = (v4523 * v4519)
   t21 = (v4534 >> 0x3c)
   t22 = (v4543 >> 0x20)
   t23 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t24 = (v4512 ^ v4490)
   t25 = (v4559 * v4477)
   t26 = (v4552 ^ v4530)
   t27 = (v4570 * v4519)
   t28 = (v4566 ^ v4577)
   t29 = (v4588 ^ v4581)
   t30 = (v4599 ^ v4597)
   t31 = (v4601 * v4597)
   t32 = (v4612 >> 0x3c)
   t33 = (v4621 >> 0x20)
   t34 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t35 = (v4630 ^ v4608)
   t36 = (v4637 * v4597)
   t37 = (v4644 ^ v4577)
   t38 = (v4655 ^ v4648)
   t39 = (v4657 | v4590)
   t40 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t41 = (v4728 ^ v4726)
   t42 = (v4730 * v4726)
   t43 = (v4741 >> 0x3c)
   t44 = (v4750 >> 0x20)
   t45 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t46 = (v4759 ^ v4737)
   t47 = (v4766 * v4726)
   t48 = concat(0x0, (0x1 & ((v4711 == 1) ? 0x1 : 0x0)))
   t49 = (v4773 ^ v4577)
   t50 = (v4793 ^ v4786)
   t51 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4818)
   t53 = zext<?>(v4821)
   t54 = (v4842 ^ v4840)
   t55 = (v4844 * v4840)
   t56 = (v4855 >> 0x3c)
   t57 = (v4864 >> 0x20)
   t58 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t59 = (v4873 ^ v4851)
   t60 = (v4880 * v4840)
   t61 = (v4887 ^ v4577)
   t62 = (v4891 - v4898)
   t63 = (v4914 + v4906)
   t64 = (v4916 * v4822)
   t65 = (v4924 + v4898)
   t66 = -(v5223)
   t67 = (v5233 - v4970)
   t68 = (v5386 - v5256)
   t69 = (v5398 + v5388)
   t70 = (v5225 - v5418)
   t71 = (v5474 + v5426)
   t72 = (v5388 + v5836)
   t73 = (v5878 + v5870)
   t74 = (v4970 + v2805)
   t75 = (v5888 + v5418)
   t76 = (v5912 + v5904)
   t77 = (v5947 >> 0xc)
   t78 = zext<?>(v5956)
   t79 = zext<?>(v5961)
   t80 = zext<?>(v5964)
   t81 = zext<?>(v5976)
   t82 = zext<?>(v5987)
   t83 = zext<?>(v5995)
   t84 = zext<?>(v6003)
   t85 = (v6011 >> 0x17)
   t86 = (v6022 >> 0x23)
   t87 = zext<?>(v6031)
   t88 = zext<?>(v6034)
   t89 = zext<?>(v6042)
   t90 = zext<?>(v6045)
   t91 = concat(0x0, (((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6087)
   t94 = zext<?>(v6098)
   t95 = zext<?>(v6106)
   t96 = zext<?>(v6115)
   t97 = zext<?>(v6124)
   t98 = (v6116 << 0x17)
   t99 = (v6004 | v6132)
  t100 = (v6146 >> 0x2e)
  t101 = (v6155 >> 0x3a)
  t102 = zext<?>(v6164)
  t103 = zext<?>(v6167)
  t104 = concat(0x0, (((~(v6184) & ~(v6188)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6209)
  t106 = concat(0x0, ((v6230 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6234)
  t108 = zext<?>(v6242)
  t109 = concat(0x0, (((~(v6259) & ~(v6263)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6267)
  t111 = zext<?>(v6276)
  t112 = concat(0x0, ((v6297 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6301)
  t114 = zext<?>(v6309)
  t115 = zext<?>(v6317)
  t116 = zext<?>(v6326)
  t117 = zext<?>(v6335)
  t118 = zext<?>(v6344)
  t119 = (v6353 & v6139)
  t120 = (v6345 << 0x2e)
  t121 = (v6355 | v6362)
  t122 = (v6376 - v6369)
  t123 = (v6400 | v4674)
  t124 = (v6409 * v6411)
  t125 = (v6411 - v6398)
  t126 = (v6417 * v6402)
  t127 = -(v6398)
  t128 = (v6413 - v6398)
  t129 = (v6398 + v6425)
  t130 = (v6476 - v6425)
  t131 = (v6484 - v6425)
  t132 = (v6492 - v6425)
  t133 = (v6500 + v6528)
  t134 = (v6510 - v6528)
  t135 = (v6518 - v6528)
  t136 = (v6614 - v6653)
  t137 = (v6616 - v6653)
  t138 = (v6667 - v6663)
  t139 = (v6653 + v6687)
  t140 = -(v6687)
  t141 = -(v6723)
  t142 = -(v6779)
  t143 = (v6816 * v6818)
  t144 = (v6824 * v6818)
  t145 = (v6832 * v6830)
  t146 = (v6834 + v6820)
  t147 = (v6869 * v6818)
  t148 = (v6875 & v6877)
  t149 = (v6859 & v6877)
  t150 = (v6900 >> 0x21)
  t151 = zext<?>(v6911)
  t152 = zext<?>(v6927)
  t153 = zext<?>(v6951)
  t154 = (v6952 << 0x21)
  t155 = (v6826 * v6974)
  t156 = (v6871 + v6976)
  t157 = (v6988 * v6967)
  t158 = (v6980 + v6967)
  t159 = (v6990 + v6980)
  t160 = (v6818 * v7004)
  t161 = (v6838 + v7012)
  t162 = (v6996 - v7012)
  t163 = (v6976 - v7012)
  t164 = (v7032 + v7006)
  t165 = -(v7180)
  t166 = (v7210 - v3112)
  t167 = concat(extract<63:8>(v7180), 0x0)
  t168 = (v7240 | v4706)
  t169 = concat(extract<63:8>(v7242), ((v7247 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v7242), (((v7247 == 0) ? 0x1 : 0x0) & 0xa0))
  t171 = -(v7401)
  t172 = (v7423 * v7431)
  t173 = -(v7433)
  t174 = (v7456 + v7448)
  t175 = zext<?>(v7502)
  t176 = (v7503 | v7494)
  t177 = (v7505 * v7212)
  t178 = (v7512 + v3112)
  t179 = -(v7537)
  t180 = (v7494 | v7431)
  t181 = (v7611 * v7604)
  t182 = (v7617 + v7613)
  t183 = -(v7642)
  t184 = (v7738 - v7411)
  t185 = (v7448 - v7466)
  t186 = (v7772 + v7764)
  t187 = -(v7786)
  t188 = (v7863 + v7855)
  t189 = -(v7855)
  t190 = (v8116 + v8108)
  t191 = (v8130 + v7433)
  t192 = (v8138 + v7466)
  t193 = (v8170 + v8162)
  t194 = (v8172 + v5926)
  t195 = (v8356 * v8354)
  t196 = (v8362 >> 0x20)
  t197 = (v8371 >> 0x3c)
  t198 = (v8364 >> (zext<64>(extract<7:0>(v8373)) & 0x3f))
  t199 = (v8380 ^ v8358)
  t200 = (v8389 * v8354)
  t201 = (v8396 ^ v8350)
  t202 = (v8352 << 0x30)
  t203 = (v8407 | v8246)
  t204 = (v8421 * v8400)
  t205 = -(v8423)
  t206 = (v8439 * v8400)
  t207 = (v8445 ^ v8350)
  t208 = (v8447 ^ v8441)
  t209 = (v8461 * v8400)
  t210 = (v8467 - v8463)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v2820)
  t296 = extract<55:48>(v2820)
  t297 = extract<47:40>(v2820)
  t298 = extract<39:32>(v2820)
  t299 = extract<31:24>(v2820)
  t300 = extract<23:16>(v2820)
  t301 = extract<15:8>(v2820)
  t302 = extract<63:56>(v2965)
  t303 = extract<55:48>(v2965)
  t304 = extract<47:40>(v2965)
  t305 = extract<39:32>(v2965)
  t306 = extract<31:24>(v2965)
  t307 = extract<23:16>(v2965)
  t308 = extract<15:8>(v2965)
  t309 = extract<63:56>(v2982)
  t310 = extract<55:48>(v2982)
  t311 = extract<47:40>(v2982)
  t312 = extract<39:32>(v2982)
  t313 = extract<31:24>(v2982)
  t314 = extract<23:16>(v2982)
  t315 = extract<15:8>(v2982)
  t316 = extract<63:56>(v3008)
  t317 = extract<55:48>(v3008)
  t318 = extract<47:40>(v3008)
  t319 = extract<39:32>(v3008)
  t320 = extract<31:24>(v3008)
  t321 = extract<23:16>(v3008)
  t322 = extract<15:8>(v3008)
  t323 = extract<63:56>(v3021)
  t324 = extract<55:48>(v3021)
  t325 = extract<47:40>(v3021)
  t326 = extract<39:32>(v3021)
  t327 = extract<31:24>(v3021)
  t328 = extract<23:16>(v3021)
  t329 = extract<15:8>(v3021)
  t330 = extract<63:56>(v3047)
  t331 = extract<55:48>(v3047)
  t332 = extract<47:40>(v3047)
  t333 = extract<39:32>(v3047)
  t334 = extract<31:24>(v3047)
  t335 = extract<23:16>(v3047)
  t336 = extract<15:8>(v3047)
  t337 = extract<63:56>(v3073)
  t338 = extract<55:48>(v3073)
  t339 = extract<47:40>(v3073)
  t340 = extract<39:32>(v3073)
  t341 = extract<31:24>(v3073)
  t342 = extract<23:16>(v3073)
  t343 = extract<15:8>(v3073)
  t344 = extract<63:56>(v3086)
  t345 = extract<55:48>(v3086)
  t346 = extract<47:40>(v3086)
  t347 = extract<39:32>(v3086)
  t348 = extract<31:24>(v3086)
  t349 = extract<23:16>(v3086)
  t350 = extract<15:8>(v3086)
  t351 = extract<63:56>(v3099)
  t352 = extract<55:48>(v3099)
  t353 = extract<47:40>(v3099)
  t354 = extract<39:32>(v3099)
  t355 = extract<31:24>(v3099)
  t356 = extract<23:16>(v3099)
  t357 = extract<15:8>(v3099)
  t358 = extract<63:56>(v2818)
  t359 = extract<55:48>(v2818)
  t360 = extract<47:40>(v2818)
  t361 = extract<39:32>(v2818)
  t362 = extract<31:24>(v2818)
  t363 = extract<23:16>(v2818)
  t364 = extract<15:8>(v2818)
  t365 = extract<63:56>(v3142)
  t366 = extract<55:48>(v3142)
  t367 = extract<47:40>(v3142)
  t368 = extract<39:32>(v3142)
  t369 = extract<31:24>(v3142)
  t370 = extract<23:16>(v3142)
  t371 = extract<15:8>(v3142)
  t372 = extract<63:56>(v2978)
  t373 = extract<55:48>(v2978)
  t374 = extract<47:40>(v2978)
  t375 = extract<39:32>(v2978)
  t376 = extract<31:24>(v2978)
  t377 = extract<23:16>(v2978)
  t378 = extract<15:8>(v2978)
  t379 = (v3252 - 0x18)
  t380 = (extract<31:0>(v3241) + zext<?>(v3261))
  t381 = extract<63:56>(v4706)
  t382 = extract<55:48>(v4706)
  t383 = extract<47:40>(v4706)
  t384 = extract<39:32>(v4706)
  t385 = extract<31:24>(v4706)
  t386 = extract<23:16>(v4706)
  t387 = extract<15:8>(v4706)
  t388 = extract<63:56>(v4795)
  t389 = extract<55:48>(v4795)
  t390 = extract<47:40>(v4795)
  t391 = extract<39:32>(v4795)
  t392 = extract<31:24>(v4795)
  t393 = extract<23:16>(v4795)
  t394 = extract<15:8>(v4795)
  t395 = (0x1 & ((v4711 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v4817)
  t397 = (extract<31:0>(v4815) & v4818)
  t398 = extract<63:56>(v4822)
  t399 = extract<55:48>(v4822)
  t400 = extract<47:40>(v4822)
  t401 = extract<39:32>(v4822)
  t402 = extract<31:24>(v4821)
  t403 = extract<23:16>(v4821)
  t404 = extract<15:8>(v4821)
  t405 = extract<63:56>(v5926)
  t406 = extract<55:48>(v5926)
  t407 = extract<47:40>(v5926)
  t408 = extract<39:32>(v5926)
  t409 = extract<31:24>(v5926)
  t410 = extract<23:16>(v5926)
  t411 = extract<15:8>(v5926)
  t412 = extract<31:0>(v5949)
  t413 = extract<31:0>((v5959 + v5949))
  t414 = (extract<31:0>(v5949) | extract<31:0>(v5959))
  t415 = (v5961 - v5964)
  t416 = (v5956 & 0x7fffff)
  t417 = (v5961 & 0x7fffff)
  t418 = (v5976 & 0x7fffff)
  t419 = extract<31:0>(v6024)
  t420 = (v6031 & 0x7fffff)
  t421 = extract<31:0>((v6015 + v6024))
  t422 = (extract<31:0>(v6024) | extract<31:0>(v6015))
  t423 = (v5987 - v5995)
  t424 = (v6003 - v5995)
  t425 = (v6042 + extract<31:0>(v6068))
  t426 = (v6087 & 0x7fffff)
  t427 = (v6087 - v6045)
  t428 = (v6106 - extract<31:0>(v6085))
  t429 = (0x7fffff & v6115)
  t430 = extract<31:0>(v6148)
  t431 = (v6164 | extract<31:0>(v6157))
  t432 = (v6034 - v6098)
  t433 = (extract<31:0>(v6015) + extract<31:0>(v6068))
  t434 = (v6209 & 0x7fffff)
  t435 = (extract<31:0>(v6232) & extract<31:0>(v6068))
  t436 = (v6234 | extract<31:0>(v6190))
  t437 = (v6124 - v6098)
  t438 = (v6045 + extract<31:0>(v6085))
  t439 = -(v6267)
  t440 = (v6276 & 0x7fffff)
  t441 = (extract<31:0>(v6299) & extract<31:0>(v6085))
  t442 = (v6301 | extract<31:0>(v6265))
  t443 = (v6309 + v6167)
  t444 = (extract<31:0>(v6148) + extract<31:0>(v6157))
  t445 = (v6326 + v6242)
  t446 = (v6335 - v6317)
  t447 = extract<63:56>(v6402)
  t448 = extract<55:48>(v6402)
  t449 = extract<47:40>(v6402)
  t450 = extract<39:32>(v6402)
  t451 = extract<31:24>(v6402)
  t452 = extract<23:16>(v6402)
  t453 = extract<15:8>(v6402)
  t454 = extract<63:56>(v6795)
  t455 = extract<55:48>(v6795)
  t456 = extract<47:40>(v6795)
  t457 = extract<39:32>(v6795)
  t458 = extract<31:24>(v6795)
  t459 = extract<23:16>(v6795)
  t460 = extract<15:8>(v6795)
  t461 = extract<31:0>(v6902)
  t462 = (v6886 - v6879)
  t463 = (extract<31:0>(v6902) + zext<?>(v6921))
  t464 = (v6927 - (v6911 + zext<?>(v6945)))
  t465 = extract<63:56>(v7212)
  t466 = extract<55:48>(v7212)
  t467 = extract<47:40>(v7212)
  t468 = extract<39:32>(v7212)
  t469 = extract<31:24>(v7212)
  t470 = extract<23:16>(v7212)
  t471 = extract<15:8>(v7212)
  t472 = extract<63:56>(v7251)
  t473 = extract<55:48>(v7251)
  t474 = extract<47:40>(v7251)
  t475 = extract<39:32>(v7251)
  t476 = extract<31:24>(v7251)
  t477 = extract<23:16>(v7251)
  t478 = extract<15:8>(v7251)
  t479 = extract<63:56>(v6604)
  t480 = extract<55:48>(v6604)
  t481 = extract<47:40>(v6604)
  t482 = extract<39:32>(v6604)
  t483 = extract<31:24>(v6604)
  t484 = extract<23:16>(v6604)
  t485 = extract<15:8>(v6604)
  t486 = extract<63:56>(v6715)
  t487 = extract<55:48>(v6715)
  t488 = extract<47:40>(v6715)
  t489 = extract<39:32>(v6715)
  t490 = extract<31:24>(v6715)
  t491 = extract<23:16>(v6715)
  t492 = extract<15:8>(v6715)
  t493 = extract<63:56>(v6771)
  t494 = extract<55:48>(v6771)
  t495 = extract<47:40>(v6771)
  t496 = extract<39:32>(v6771)
  t497 = extract<31:24>(v6771)
  t498 = extract<23:16>(v6771)
  t499 = extract<15:8>(v6771)
  t500 = extract<63:56>(v7310)
  t501 = extract<55:48>(v7310)
  t502 = extract<47:40>(v7310)
  t503 = extract<39:32>(v7310)
  t504 = extract<31:24>(v7310)
  t505 = extract<23:16>(v7310)
  t506 = extract<15:8>(v7310)
  t507 = extract<63:56>(v7076)
  t508 = extract<55:48>(v7076)
  t509 = extract<47:40>(v7076)
  t510 = extract<39:32>(v7076)
  t511 = extract<31:24>(v7076)
  t512 = extract<23:16>(v7076)
  t513 = extract<15:8>(v7076)
  t514 = extract<63:56>(v7202)
  t515 = extract<55:48>(v7202)
  t516 = extract<47:40>(v7202)
  t517 = extract<39:32>(v7202)
  t518 = extract<31:24>(v7202)
  t519 = extract<23:16>(v7202)
  t520 = extract<15:8>(v7202)
  t521 = extract<63:56>(v7433)
  t522 = extract<55:48>(v7433)
  t523 = extract<47:40>(v7433)
  t524 = extract<39:32>(v7433)
  t525 = extract<31:24>(v7433)
  t526 = extract<23:16>(v7433)
  t527 = extract<15:8>(v7433)
  t528 = extract<63:56>(v7466)
  t529 = extract<55:48>(v7466)
  t530 = extract<47:40>(v7466)
  t531 = extract<39:32>(v7466)
  t532 = extract<31:24>(v7466)
  t533 = extract<23:16>(v7466)
  t534 = extract<15:8>(v7466)
  t535 = (((v7247 == 0) ? 0x1 : 0x0) & 0xa0)
  t536 = zext<?>(v7501)
  t537 = extract<63:56>(v7516)
  t538 = extract<55:48>(v7516)
  t539 = extract<47:40>(v7516)
  t540 = extract<39:32>(v7516)
  t541 = extract<31:24>(v7516)
  t542 = extract<23:16>(v7516)
  t543 = extract<15:8>(v7516)
  t544 = extract<63:56>(v7585)
  t545 = extract<55:48>(v7585)
  t546 = extract<47:40>(v7585)
  t547 = extract<39:32>(v7585)
  t548 = extract<31:24>(v7585)
  t549 = extract<23:16>(v7585)
  t550 = extract<15:8>(v7585)
  t551 = extract<63:56>(v7660)
  t552 = extract<55:48>(v7660)
  t553 = extract<47:40>(v7660)
  t554 = extract<39:32>(v7660)
  t555 = extract<31:24>(v7660)
  t556 = extract<23:16>(v7660)
  t557 = extract<15:8>(v7660)
  t558 = extract<63:56>(v7836)
  t559 = extract<55:48>(v7836)
  t560 = extract<47:40>(v7836)
  t561 = extract<39:32>(v7836)
  t562 = extract<31:24>(v7836)
  t563 = extract<23:16>(v7836)
  t564 = extract<15:8>(v7836)
  t565 = extract<63:56>(v7885)
  t566 = extract<55:48>(v7885)
  t567 = extract<47:40>(v7885)
  t568 = extract<39:32>(v7885)
  t569 = extract<31:24>(v7885)
  t570 = extract<23:16>(v7885)
  t571 = extract<15:8>(v7885)
  t572 = extract<63:56>(v8228)
  t573 = extract<55:48>(v8228)
  t574 = extract<47:40>(v8228)
  t575 = extract<39:32>(v8228)
  t576 = extract<31:24>(v8228)
  t577 = extract<23:16>(v8228)
  t578 = extract<15:8>(v8228)
  t579 = extract<63:56>(v8236)
  t580 = extract<55:48>(v8236)
  t581 = extract<47:40>(v8236)
  t582 = extract<39:32>(v8236)
  t583 = extract<31:24>(v8236)
  t584 = extract<23:16>(v8236)
  t585 = extract<15:8>(v8236)
  t586 = extract<63:56>(v8268)
  t587 = extract<55:48>(v8268)
  t588 = extract<47:40>(v8268)
  t589 = extract<39:32>(v8268)
  t590 = extract<31:24>(v8268)
  t591 = extract<23:16>(v8268)
  t592 = extract<15:8>(v8268)
  t593 = extract<63:56>(v8266)
  t594 = extract<55:48>(v8266)
  t595 = extract<47:40>(v8266)
  t596 = extract<39:32>(v8266)
  t597 = extract<31:24>(v8266)
  t598 = extract<23:16>(v8266)
  t599 = extract<15:8>(v8266)
  t600 = extract<7:0>(v8414)
  t601 = (0x2 * extract<7:0>(v8414))
  t602 = (0x3 * extract<7:0>(v8414))
  t603 = (0x4 * extract<7:0>(v8414))
  t604 = (0x5 * extract<7:0>(v8414))
  t605 = (0x6 * extract<7:0>(v8414))
  t606 = (0x7 * extract<7:0>(v8414))
  t607 = (0x8 * extract<7:0>(v8414))
  t608 = (0x9 * extract<7:0>(v8414))
  t609 = (0xa * extract<7:0>(v8414))
  t610 = (0xb * extract<7:0>(v8414))
  t611 = (0xc * extract<7:0>(v8414))
  t612 = (0xd * extract<7:0>(v8414))
  t613 = (0xe * extract<7:0>(v8414))
  t614 = (0xf * extract<7:0>(v8414))
  t615 = (0x10 * extract<7:0>(v8414))
  t616 = (0x11 * extract<7:0>(v8414))
  t617 = (0x12 * extract<7:0>(v8414))
  t618 = (0x13 * extract<7:0>(v8414))
  t619 = (0x14 * extract<7:0>(v8414))
  t620 = (0x15 * extract<7:0>(v8414))
  t621 = (0x16 * extract<7:0>(v8414))
  t622 = (0x17 * extract<7:0>(v8414))
  t623 = (0x18 * extract<7:0>(v8414))
  t624 = (0x19 * extract<7:0>(v8414))
  t625 = (0x1a * extract<7:0>(v8414))
  t626 = (0x1b * extract<7:0>(v8414))
  t627 = (0x1c * extract<7:0>(v8414))
  t628 = (0x1d * extract<7:0>(v8414))
  t629 = (0x1e * extract<7:0>(v8414))
  t630 = (0x1f * extract<7:0>(v8414))
  t631 = (0x20 * extract<7:0>(v8414))
  t632 = (0x21 * extract<7:0>(v8414))
  t633 = (0x22 * extract<7:0>(v8414))
  t634 = (0x23 * extract<7:0>(v8414))
  t635 = (0x24 * extract<7:0>(v8414))
  t636 = (0x25 * extract<7:0>(v8414))
  t637 = (0x26 * extract<7:0>(v8414))
  t638 = (0x27 * extract<7:0>(v8414))
  t639 = (0x28 * extract<7:0>(v8414))
  t640 = (0x29 * extract<7:0>(v8414))
  t641 = (0x2a * extract<7:0>(v8414))
  t642 = (0x2b * extract<7:0>(v8414))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b6a9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a5b23d: mov rbp, rsp
    rbp = v2783;

    // 0x140a5b247: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a5b24f: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140a5b254: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a5b260: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x140a5b295: mov rax, rdx
    rax = v2833;

    // 0x140a5b29c: mov r9, rsi
    r9 = v2877;

    // 0x140a5b29f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a5b2ae: mov rdi, rsi
    rdi = v2883;

    // 0x140a5b2b1: mov r14, rsi
    r14 = v2883;

    // 0x140a5b2b7: mov rsi, rdi
    rsi = v2889;

    // 0x140a5b2ba: mov rbx, rdi
    rbx = v2889;

    // 0x140a5b2d9: imul rdi, r9
    rdi = v2911;

    // 0x140a5b2dd: mov r11, r9
    r11 = v2879;

    // 0x140a5b2ea: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140a5b2f6: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140a5b2fe: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140a5b306: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140a5b315: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140a5b324: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140a5b330: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140a5b348: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140a5b366: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140a5b375: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140a5b384: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140a5b393: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x140a5b3c0: imul r9, r8
    r9 = t1;

    // 0x140a5b3d5: imul rsi, r8
    rsi = t2;

    // 0x140a5b3d9: add rsi, r14
    rsi = t3;

    // 0x140a5b3dc: imul rsi, r11
    rsi = v3163;

    // 0x140a5b408: mov r8, rsi
    r8 = v3213;

    // 0x140a5b416: mov rcx, rdi
    rcx = v2978;

    // 0x140a5b419: shr rcx, 0x21
    rcx = t4;

    // 0x140a5b41d: lea rsi, [rdi + 0x18]
    rsi = t5;

    // 0x140a5b42b: and rsi, rdi
    rsi = t6;

    // 0x140a5b432: adc ecx, 0
    rcx = t7;

    // 0x140a5b435: shl rcx, 0x21
    rcx = t8;

    // 0x140a5b439: mov rdi, r14
    rdi = v2887;

    // 0x140a5b43c: sub rsi, r14
    rsi = t9;

    // 0x140a5b43f: add rsi, rcx
    rsi = t10;

    // 0x140a5b442: imul rsi, r8
    rsi = v3293;

    // 0x140a5b467: mov r14, rdx
    r14 = v2881;

    // 0x140a5b46d: mov r15, rdi
    r15 = v3283;

    // 0x140a5b473: sub rcx, rsi
    rcx = t11;

    // 0x140a5b480: add r9, rcx
    r9 = t12;

    // 0x140a5b48b: mov rdi, r10
    rdi = v2995;

    // 0x140a5b4a5: sub rcx, rdi
    rcx = v3410;

    // 0x140a5b4b5: lea rcx, [rsi + r15]
    rcx = t13;

    // 0x140a5b4b9: mov r10, r15
    r10 = v3343;

    // 0x140a5b4c8: add r11, rdi
    r11 = v3390;

    // 0x140a5b551: mov rcx, rax
    rcx = v2875;

    // 0x140a5b5b9: mov rdx, r10
    rdx = v3437;

    // 0x140a5b5cf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3213;

    // 0x140a5b5d3: imul r8, rsi
    r8 = v3739;

    // 0x140a5b625: mov r10, rcx
    r10 = v3614;

    // 0x140a5b62b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3322;

    // 0x140a5b678: mov r15, r14
    r15 = v3845;

    // 0x140a5b68d: imul r13, rsi
    r13 = v3818;

    // 0x140a5b6a8: mov rbx, rcx
    rbx = v4003;

    // 0x140a5b6da: mov rsi, r10
    rsi = v3835;

    // 0x140a5b702: mov r10, qword ptr [rbp - 0x38]
    r10 = v3034;

    // 0x140a5b706: mov rdi, r10
    rdi = v4097;

    // 0x140a5b709: xor rdi, rax
    rdi = v4095;

    // 0x140a5b710: mov rcx, rdi
    rcx = v4108;

    // 0x140a5b717: mov rdx, rdi
    rdx = v4108;

    // 0x140a5b72e: mov r9, r10
    r9 = v4097;

    // 0x140a5b731: xor r9, r8
    r9 = v4144;

    // 0x140a5b738: mov rcx, r9
    rcx = v4155;

    // 0x140a5b73f: mov rdi, r9
    rdi = v4155;

    // 0x140a5b761: mov r9, r10
    r9 = v4097;

    // 0x140a5b764: xor r9, r8
    r9 = v4206;

    // 0x140a5b76b: mov rcx, r9
    rcx = v4217;

    // 0x140a5b772: mov r11, r9
    r11 = v4217;

    // 0x140a5b7aa: mov r8, r10
    r8 = v4097;

    // 0x140a5b7ad: xor r8, rdi
    r8 = v4283;

    // 0x140a5b7b4: mov rcx, r8
    rcx = v4294;

    // 0x140a5b7bb: mov r11, r8
    r11 = v4294;

    // 0x140a5b7dc: mov r14, qword ptr [rbp - 0x18]
    r14 = v3780;

    // 0x140a5b7ff: xor r10, r8
    r10 = v4387;

    // 0x140a5b806: mov rcx, r10
    rcx = v4396;

    // 0x140a5b80d: mov r9, r10
    r9 = v4396;

    // 0x140a5b814: shr r9, cl
    r9 = v4411;

    // 0x140a5b838: mov rbx, rcx
    rbx = v4457;

    // 0x140a5b849: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3086;

    // 0x140a5b850: mov r10, r12
    r10 = v4479;

    // 0x140a5b853: xor r10, r9
    r10 = t14;

    // 0x140a5b856: imul r10, r9
    r10 = t15;

    // 0x140a5b85a: mov rcx, r10
    rcx = v4490;

    // 0x140a5b85d: shr rcx, 0x3c
    rcx = t16;

    // 0x140a5b861: mov rdi, r10
    rdi = v4490;

    // 0x140a5b864: shr rdi, 0x20
    rdi = t17;

    // 0x140a5b868: shr rdi, cl
    rdi = t18;

    // 0x140a5b875: mov r11, r12
    r11 = v4479;

    // 0x140a5b878: xor r11, r8
    r11 = t19;

    // 0x140a5b87b: imul r11, r8
    r11 = t20;

    // 0x140a5b87f: mov rcx, r11
    rcx = v4530;

    // 0x140a5b882: shr rcx, 0x3c
    rcx = t21;

    // 0x140a5b886: mov rdx, r11
    rdx = v4530;

    // 0x140a5b889: shr rdx, 0x20
    rdx = t22;

    // 0x140a5b88d: shr rdx, cl
    rdx = t23;

    // 0x140a5b890: xor rdi, r10
    rdi = t24;

    // 0x140a5b893: imul rdi, r9
    rdi = t25;

    // 0x140a5b897: xor rdx, r11
    rdx = t26;

    // 0x140a5b89a: imul rdx, r8
    rdx = t27;

    // 0x140a5b89e: xor rdi, rdx
    rdi = t28;

    // 0x140a5b8ab: xor r10, rdi
    r10 = t29;

    // 0x140a5b8b8: mov r8, r12
    r8 = v4479;

    // 0x140a5b8bb: xor r8, rdi
    r8 = t30;

    // 0x140a5b8be: imul r8, rdi
    r8 = t31;

    // 0x140a5b8c2: mov rcx, r8
    rcx = v4608;

    // 0x140a5b8c5: shr rcx, 0x3c
    rcx = t32;

    // 0x140a5b8c9: mov r9, r8
    r9 = v4608;

    // 0x140a5b8cc: shr r9, 0x20
    r9 = t33;

    // 0x140a5b8d0: shr r9, cl
    r9 = t34;

    // 0x140a5b8d3: xor r9, r8
    r9 = t35;

    // 0x140a5b8d6: imul r9, rdi
    r9 = t36;

    // 0x140a5b8da: xor r9, rdx
    r9 = t37;

    // 0x140a5b8e7: xor rcx, r9
    rcx = t38;

    // 0x140a5b8ee: mov r15, rsi
    r15 = v4064;

    // 0x140a5b8f4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2879;

    // 0x140a5b90b: sub r9, rax
    r9 = v4692;

    // 0x140a5b90e: imul r9, rdi
    r9 = v4694;

    // 0x140a5b912: or rcx, r10
    rcx = t39;

    // 0x140a5b919: sete bl
    rbx = t40;

    // 0x140a5b926: mov r8, r12
    r8 = v4479;

    // 0x140a5b929: xor r8, rdi
    r8 = t41;

    // 0x140a5b92c: imul r8, rdi
    r8 = t42;

    // 0x140a5b930: mov rcx, r8
    rcx = v4737;

    // 0x140a5b933: shr rcx, 0x3c
    rcx = t43;

    // 0x140a5b937: mov r10, r8
    r10 = v4737;

    // 0x140a5b93a: shr r10, 0x20
    r10 = t44;

    // 0x140a5b93e: shr r10, cl
    r10 = t45;

    // 0x140a5b941: xor r10, r8
    r10 = t46;

    // 0x140a5b944: imul r10, rdi
    r10 = t47;

    // 0x140a5b948: mov rdi, rsi
    rdi = v4672;

    // 0x140a5b94b: and dil, bl
    rdi = t48;

    // 0x140a5b94e: xor r10, rdx
    r10 = t49;

    // 0x140a5b95b: xor rcx, r10
    rcx = t50;

    // 0x140a5b96a: sete sil
    rsi = t51;

    // 0x140a5b96e: movzx ecx, dil
    rcx = t52;

    // 0x140a5b972: and esi, ecx
    rsi = t53;

    // 0x140a5b982: mov r8, r12
    r8 = v4479;

    // 0x140a5b985: xor r8, rdi
    r8 = t54;

    // 0x140a5b988: imul r8, rdi
    r8 = t55;

    // 0x140a5b98c: mov rcx, r8
    rcx = v4851;

    // 0x140a5b98f: shr rcx, 0x3c
    rcx = t56;

    // 0x140a5b993: mov r10, r8
    r10 = v4851;

    // 0x140a5b996: shr r10, 0x20
    r10 = t57;

    // 0x140a5b99a: shr r10, cl
    r10 = t58;

    // 0x140a5b99d: xor r10, r8
    r10 = t59;

    // 0x140a5b9a0: imul r10, rdi
    r10 = t60;

    // 0x140a5b9a4: xor r10, rdx
    r10 = t61;

    // 0x140a5b9a7: add r9, rax
    r9 = v4702;

    // 0x140a5b9aa: sub r10, r9
    r10 = t62;

    // 0x140a5b9b7: add r8, r10
    r8 = t63;

    // 0x140a5b9ba: imul r8, rsi
    r8 = t64;

    // 0x140a5b9c8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2995;

    // 0x140a5b9cf: mov rdi, rsi
    rdi = v4930;

    // 0x140a5b9d2: xor rdi, rdx
    rdi = v4928;

    // 0x140a5b9d9: mov rcx, rdi
    rcx = v4941;

    // 0x140a5b9e0: mov rax, rdi
    rax = v4941;

    // 0x140a5b9ea: add r8, r9
    r8 = t65;

    // 0x140a5b9fe: mov rdi, rsi
    rdi = v4930;

    // 0x140a5ba01: xor rdi, rdx
    rdi = v4989;

    // 0x140a5ba08: mov rcx, rdi
    rcx = v5000;

    // 0x140a5ba0f: mov r9, rdi
    r9 = v5000;

    // 0x140a5ba16: shr r9, cl
    r9 = v5015;

    // 0x140a5ba3a: mov r10, rsi
    r10 = v4930;

    // 0x140a5ba3d: xor r10, r9
    r10 = v5056;

    // 0x140a5ba44: mov rcx, r10
    rcx = v5067;

    // 0x140a5ba4b: mov rdi, r10
    rdi = v5067;

    // 0x140a5ba69: mov r10, rsi
    r10 = v4930;

    // 0x140a5ba6c: mov r13, rsi
    r13 = v4930;

    // 0x140a5ba6f: xor r10, r9
    r10 = v5114;

    // 0x140a5ba76: mov rcx, r10
    rcx = v5127;

    // 0x140a5ba7d: mov r11, r10
    r11 = v5127;

    // 0x140a5baae: mov r11, qword ptr [rbp - 0x10]
    r11 = v3213;

    // 0x140a5bab8: mov r12, r15
    r12 = v4668;

    // 0x140a5babf: mov rdi, r8
    rdi = v4970;

    // 0x140a5bac2: neg rdi
    rdi = t66;

    // 0x140a5bacf: sub r10, r8
    r10 = t67;

    // 0x140a5bad9: imul r10, rsi
    r10 = v5235;

    // 0x140a5bae2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3951;

    // 0x140a5baf1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3974;

    // 0x140a5baf5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4356;

    // 0x140a5bb01: mov r14, rsi
    r14 = v5295;

    // 0x140a5bb0e: mov rsi, r13
    rsi = v5118;

    // 0x140a5bb11: xor rsi, rdx
    rsi = v5299;

    // 0x140a5bb18: mov rcx, rsi
    rcx = v5310;

    // 0x140a5bb1f: mov r9, rsi
    r9 = v5310;

    // 0x140a5bb3e: mov rdx, rdi
    rdx = v5225;

    // 0x140a5bb41: sub rdx, r10
    rdx = t68;

    // 0x140a5bb51: add rsi, rdx
    rsi = t69;

    // 0x140a5bb58: add r10, rsi
    r10 = v5256;

    // 0x140a5bb5b: sub rdi, r10
    rdi = t70;

    // 0x140a5bb68: mov r11, rbx
    r11 = v5293;

    // 0x140a5bb6b: xor r11, rax
    r11 = v5434;

    // 0x140a5bb72: mov rcx, r11
    rcx = v5445;

    // 0x140a5bb79: mov r14, r11
    r14 = v5445;

    // 0x140a5bb8d: add r9, rdi
    r9 = t71;

    // 0x140a5bba1: mov r11, rbx
    r11 = v5293;

    // 0x140a5bba4: xor r11, rdi
    r11 = v5495;

    // 0x140a5bbab: mov rcx, r11
    rcx = v5506;

    // 0x140a5bbb2: mov rax, r11
    rax = v5506;

    // 0x140a5bbd0: mov r11, rbx
    r11 = v5293;

    // 0x140a5bbd3: mov r15, rbx
    r15 = v5293;

    // 0x140a5bbd6: xor r11, rdi
    r11 = v5553;

    // 0x140a5bbdd: mov rcx, r11
    rcx = v5566;

    // 0x140a5bbe4: mov rbx, r11
    rbx = v5566;

    // 0x140a5bc15: mov r12, qword ptr [rbp - 0x20]
    r12 = v3322;

    // 0x140a5bc39: mov rbx, r15
    rbx = v5557;

    // 0x140a5bc43: xor rbx, r11
    rbx = v5668;

    // 0x140a5bc4a: mov rcx, rbx
    rcx = v5690;

    // 0x140a5bc51: mov r14, rbx
    r14 = v5690;

    // 0x140a5bc7c: mov r14, r11
    r14 = v5761;

    // 0x140a5bc89: mov rbx, r15
    rbx = v5557;

    // 0x140a5bc8c: xor rbx, r11
    rbx = v5765;

    // 0x140a5bc93: mov rcx, rbx
    rcx = v5776;

    // 0x140a5bc9a: mov r12, rbx
    r12 = v5776;

    // 0x140a5bcc0: add rdx, r12
    rdx = t72;

    // 0x140a5bcc3: sub rdx, rsi
    rdx = v5854;

    // 0x140a5bcc6: sub rdx, r9
    rdx = v5862;

    // 0x140a5bcd3: add rax, rdx
    rax = t73;

    // 0x140a5bcd6: add r8, qword ptr [rbp - 0x80]
    r8 = t74;

    // 0x140a5bcda: add r8, r10
    r8 = t75;

    // 0x140a5bcdd: add r8, r9
    r8 = v5896;

    // 0x140a5bcea: add rcx, r8
    rcx = t76;

    // 0x140a5bcf1: add rcx, rax
    rcx = v5914;

    // 0x140a5bcf8: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3142;

    // 0x140a5bcff: mov rcx, r12
    rcx = v5945;

    // 0x140a5bd02: shr rcx, 0xc
    rcx = t77;

    // 0x140a5bd06: mov eax, ecx
    rax = t78;

    // 0x140a5bd08: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3008;

    // 0x140a5bd0c: lea esi, [rdx + rcx]
    rsi = t79;

    // 0x140a5bd0f: or ecx, edx
    rcx = t80;

    // 0x140a5bd11: mov r9, rdx
    r9 = v5959;

    // 0x140a5bd14: mov edi, esi
    rdi = t79;

    // 0x140a5bd16: sub esi, ecx
    rsi = t81;

    // 0x140a5bd1d: and eax, edx
    rax = t82;

    // 0x140a5bd1f: and edi, edx
    rdi = t83;

    // 0x140a5bd21: and esi, edx
    rsi = t84;

    // 0x140a5bd23: mov r8, r9
    r8 = v5972;

    // 0x140a5bd26: mov r11, r9
    r11 = v5972;

    // 0x140a5bd29: shr r8, 0x17
    r8 = t85;

    // 0x140a5bd2d: mov rcx, r12
    rcx = v5945;

    // 0x140a5bd30: shr rcx, 0x23
    rcx = t86;

    // 0x140a5bd34: mov r14d, ecx
    r14 = t87;

    // 0x140a5bd37: and r14d, edx
    r14 = t88;

    // 0x140a5bd3a: lea r10d, [r8 + rcx]
    r10 = t89;

    // 0x140a5bd3e: or ecx, r8d
    rcx = t90;

    // 0x140a5bd46: seta r9b
    r9 = t91;

    // 0x140a5bd4e: seta bl
    rbx = t92;

    // 0x140a5bd51: add r10d, r9d
    r10 = t93;

    // 0x140a5bd54: mov eax, r10d
    rax = t93;

    // 0x140a5bd57: and eax, edx
    rax = t94;

    // 0x140a5bd59: sub r10d, ecx
    r10 = t95;

    // 0x140a5bd5c: sub r10d, ebx
    r10 = t96;

    // 0x140a5bd5f: and edx, r10d
    rdx = t97;

    // 0x140a5bd62: shl r10, 0x17
    r10 = t98;

    // 0x140a5bd66: or rsi, r10
    rsi = t99;

    // 0x140a5bd69: mov rdi, r11
    rdi = v6013;

    // 0x140a5bd6c: shr rdi, 0x2e
    rdi = t100;

    // 0x140a5bd70: mov r10, r12
    r10 = v5945;

    // 0x140a5bd73: shr r10, 0x3a
    r10 = t101;

    // 0x140a5bd77: mov r11d, edi
    r11 = t102;

    // 0x140a5bd7a: or r11d, r10d
    r11 = t103;

    // 0x140a5bd83: seta r13b
    r13 = t104;

    // 0x140a5bd91: mov r12, qword ptr [rbp - 0x98]
    r12 = v3505;

    // 0x140a5bd98: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4076;

    // 0x140a5bda3: add r8d, r9d
    r8 = t105;

    // 0x140a5bdb0: sete r14b
    r14 = t106;

    // 0x140a5bdb4: and r14d, r9d
    r14 = t107;

    // 0x140a5bdb7: or r14d, r13d
    r14 = t108;

    // 0x140a5bdbf: seta r8b
    r8 = t109;

    // 0x140a5bdc3: add ecx, ebx
    rcx = t110;

    // 0x140a5bdc5: neg ecx
    rcx = t111;

    // 0x140a5bdcf: sete al
    rax = t112;

    // 0x140a5bdd2: and eax, ebx
    rax = t113;

    // 0x140a5bdd4: or eax, r8d
    rax = t114;

    // 0x140a5bdd7: add eax, r11d
    rax = t115;

    // 0x140a5bdda: add edi, r10d
    rdi = t116;

    // 0x140a5bddd: add edi, r14d
    rdi = t117;

    // 0x140a5bde0: sub edi, eax
    rdi = t118;

    // 0x140a5bdec: and rax, rsi
    rax = t119;

    // 0x140a5bdef: shl rdi, 0x2e
    rdi = t120;

    // 0x140a5bdf3: or rax, rdi
    rax = t121;

    // 0x140a5bdf6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3142;

    // 0x140a5bdfd: sub rcx, rax
    rcx = t122;

    // 0x140a5be05: add rcx, rax
    rcx = v6369;

    // 0x140a5be08: mov rax, rcx
    rax = v6390;

    // 0x140a5be0b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4822;

    // 0x140a5be0f: or rcx, qword ptr [rbp - 0xc8]
    rcx = t123;

    // 0x140a5be20: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2818;

    // 0x140a5be27: imul r12, rdx
    r12 = t124;

    // 0x140a5be2b: sub rdx, rax
    rdx = t125;

    // 0x140a5be2e: imul rdx, rcx
    rdx = t126;

    // 0x140a5be32: mov r11, rcx
    r11 = v6402;

    // 0x140a5be39: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4668;

    // 0x140a5be43: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5276;

    // 0x140a5be4a: mov rsi, r9
    rsi = v6459;

    // 0x140a5be5e: sub rsi, rax
    rsi = t127;

    // 0x140a5be61: sub rcx, rax
    rcx = t127;

    // 0x140a5be64: sub r12, rax
    r12 = t128;

    // 0x140a5be67: lea rdi, [rax + rdx]
    rdi = t129;

    // 0x140a5be6b: sub rsi, rdx
    rsi = t130;

    // 0x140a5be6e: sub rcx, rdx
    rcx = t131;

    // 0x140a5be71: sub r12, rdx
    r12 = t132;

    // 0x140a5be74: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5243;

    // 0x140a5be78: imul rsi, rbx
    rsi = v6502;

    // 0x140a5be7c: add rdi, rsi
    rdi = t133;

    // 0x140a5be7f: sub rcx, rsi
    rcx = t134;

    // 0x140a5be82: sub r12, rsi
    r12 = t135;

    // 0x140a5be85: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5339;

    // 0x140a5be8d: add rdi, rcx
    rdi = v6532;

    // 0x140a5be90: sub r12, rcx
    r12 = v6548;

    // 0x140a5be93: mov rax, qword ptr [rbp - 0x10]
    rax = v5642;

    // 0x140a5be97: or rax, qword ptr [rbp - 0x58]
    rax = v5807;

    // 0x140a5be9f: mov r10, rax
    r10 = v6580;

    // 0x140a5bea6: add r12, rdi
    r12 = v6562;

    // 0x140a5beb3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2919;

    // 0x140a5bebe: mov rax, qword ptr [rbp - 0x40]
    rax = v3919;

    // 0x140a5bec9: add rax, rdx
    rax = v6614;

    // 0x140a5bed0: mov rax, qword ptr [rbp - 0x130]
    rax = v2820;

    // 0x140a5bed7: sub rdx, rax
    rdx = t136;

    // 0x140a5beda: imul rdx, rbx
    rdx = v6655;

    // 0x140a5bede: sub r8, rax
    r8 = t137;

    // 0x140a5bee1: sub r8, rdx
    r8 = t138;

    // 0x140a5bee8: add r8, rdx
    r8 = v6663;

    // 0x140a5beeb: add rax, r8
    rax = t139;

    // 0x140a5beee: neg r8
    r8 = t140;

    // 0x140a5bef5: add r8, rax
    r8 = v6695;

    // 0x140a5bef8: mov rax, qword ptr [rbp - 0x118]
    rax = v2965;

    // 0x140a5bf1f: add rdi, rax
    rdi = v6723;

    // 0x140a5bf22: sub rdx, rax
    rdx = t141;

    // 0x140a5bf25: mov rcx, r9
    rcx = v6459;

    // 0x140a5bf28: add rdx, r9
    rdx = v6749;

    // 0x140a5bf2f: add rdx, rdi
    rdx = v6741;

    // 0x140a5bf32: mov rax, qword ptr [rbp - 0x110]
    rax = v2978;

    // 0x140a5bf39: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3902;

    // 0x140a5bf3d: sub rsi, rax
    rsi = t142;

    // 0x140a5bf44: add rsi, rax
    rsi = v6779;

    // 0x140a5bf59: mov r9, qword ptr [rbp - 0x128]
    r9 = v2982;

    // 0x140a5bf60: imul r10, r9
    r10 = t143;

    // 0x140a5bf64: mov rsi, r11
    rsi = v6429;

    // 0x140a5bf67: imul rsi, r9
    rsi = t144;

    // 0x140a5bf75: mov rdi, rsi
    rdi = v6826;

    // 0x140a5bf78: imul rdi, r14
    rdi = t145;

    // 0x140a5bf7c: add rdi, r10
    rdi = t146;

    // 0x140a5bf7f: mov r10, rcx
    r10 = v6757;

    // 0x140a5bf82: mov rax, qword ptr [rbp - 0x70]
    rax = v3021;

    // 0x140a5bf86: or rcx, rax
    rcx = v6848;

    // 0x140a5bf89: lea r11, [r10 + rax]
    r11 = v6848;

    // 0x140a5bf8d: mov rbx, r11
    rbx = v6857;

    // 0x140a5bf97: imul rcx, r9
    rcx = t147;

    // 0x140a5bf9b: mov r14, rax
    r14 = v6848;

    // 0x140a5bfa8: and r14, r15
    r14 = t148;

    // 0x140a5bfab: and rbx, r15
    rbx = t149;

    // 0x140a5bfb2: mov r13, rax
    r13 = v6848;

    // 0x140a5bfb5: shr r13, 0x21
    r13 = t150;

    // 0x140a5bfbc: or eax, r13d
    rax = t151;

    // 0x140a5bfc2: adc r10d, r13d
    r10 = t152;

    // 0x140a5bfcb: sbb r10d, eax
    r10 = t153;

    // 0x140a5bfce: shl r10, 0x21
    r10 = t154;

    // 0x140a5bfd2: or r10, r11
    r10 = v6960;

    // 0x140a5bfdf: imul rsi, rax
    rsi = t155;

    // 0x140a5bfe3: add rcx, rsi
    rcx = t156;

    // 0x140a5bff0: imul rax, r10
    rax = t157;

    // 0x140a5bff4: lea r11, [rcx + r10]
    r11 = t158;

    // 0x140a5bff8: add rax, rcx
    rax = t159;

    // 0x140a5c005: imul r9, rcx
    r9 = t160;

    // 0x140a5c009: mov r14, qword ptr [rbp - 0x50]
    r14 = v5243;

    // 0x140a5c00d: imul r11, r14
    r11 = v6994;

    // 0x140a5c011: add rdi, r11
    rdi = t161;

    // 0x140a5c014: sub rax, r11
    rax = t162;

    // 0x140a5c017: sub rsi, r11
    rsi = t163;

    // 0x140a5c01a: add rsi, r9
    rsi = t164;

    // 0x140a5c01d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5339;

    // 0x140a5c025: add rdi, rax
    rdi = v7016;

    // 0x140a5c028: sub rsi, rax
    rsi = v7040;

    // 0x140a5c02b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6580;

    // 0x140a5c033: add rsi, rdi
    rsi = v7054;

    // 0x140a5c040: mov r9, qword ptr [rbp - 0x120]
    r9 = v3390;

    // 0x140a5c04b: mov r10, qword ptr [rbp - 0x90]
    r10 = v2995;

    // 0x140a5c052: sub r9, r10
    r9 = v7086;

    // 0x140a5c059: mov r11, r14
    r11 = v7010;

    // 0x140a5c05c: sub rax, r10
    rax = v7088;

    // 0x140a5c06d: add r10, r9
    r10 = v7102;

    // 0x140a5c070: sub rax, r9
    rax = v7108;

    // 0x140a5c073: sub rdi, r9
    rdi = v7118;

    // 0x140a5c07a: add r10, rax
    r10 = v7146;

    // 0x140a5c07d: sub rdi, rax
    rdi = v7138;

    // 0x140a5c084: add rdi, r10
    rdi = v7150;

    // 0x140a5c087: mov rax, qword ptr [rbp - 0xf0]
    rax = v3938;

    // 0x140a5c08e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3008;

    // 0x140a5c092: sub rax, r9
    rax = t165;

    // 0x140a5c099: add rax, r9
    rax = v7180;

    // 0x140a5c09c: mov r10, rax
    r10 = v7194;

    // 0x140a5c09f: mov rax, qword ptr [rbp - 0x68]
    rax = v4668;

    // 0x140a5c0a7: mov rax, qword ptr [rbp - 0x70]
    rax = v3021;

    // 0x140a5c0ab: sub rax, qword ptr [rbp - 0xb0]
    rax = t166;

    // 0x140a5c0b6: mov r9b, byte ptr [rbp - 1]
    r9 = t167;

    // 0x140a5c0bd: mov rax, qword ptr [rbp - 0xe8]
    rax = v4795;

    // 0x140a5c0c4: or rax, qword ptr [rbp - 0x78]
    rax = t168;

    // 0x140a5c0c8: mov r14, qword ptr [rbp - 0x100]
    r14 = v2673;

    // 0x140a5c0cf: mov r15, qword ptr [rbp - 0x20]
    r15 = v5926;

    // 0x140a5c0de: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6634;

    // 0x140a5c0ea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6795;

    // 0x140a5c10a: setne al
    rax = t169;

    // 0x140a5c10d: or al, r9b
    rax = t169;

    // 0x140a5c110: and al, bl
    rax = t170;

    // 0x140a5c11c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5557;

    // 0x140a5c131: add rdx, rsi
    rdx = v7380;

    // 0x140a5c138: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3099;

    // 0x140a5c13f: sub rsi, r15
    rsi = t171;

    // 0x140a5c142: imul rsi, r11
    rsi = v7403;

    // 0x140a5c15f: add rdi, r8
    rdi = v7421;

    // 0x140a5c162: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6402;

    // 0x140a5c166: imul rdi, rdx
    rdi = t172;

    // 0x140a5c16e: sub r8, rdi
    r8 = t173;

    // 0x140a5c17b: add r13, r8
    r13 = t174;

    // 0x140a5c17e: imul r13, r11
    r13 = v7458;

    // 0x140a5c186: mov r10, r11
    r10 = v7106;

    // 0x140a5c189: mov r12, qword ptr [rbp - 0x28]
    r12 = v5339;

    // 0x140a5c18d: or r10, r12
    r10 = v7481;

    // 0x140a5c190: mov r9, qword ptr [rbp - 0x10]
    r9 = v6580;

    // 0x140a5c194: or r10, r9
    r10 = v7485;

    // 0x140a5c197: movzx eax, al
    rax = t175;

    // 0x140a5c19a: or rax, r10
    rax = t176;

    // 0x140a5c19d: imul rax, qword ptr [rbp - 0x70]
    rax = t177;

    // 0x140a5c1a2: add rax, qword ptr [rbp - 0xb0]
    rax = t178;

    // 0x140a5c1b0: mov rax, r12
    rax = v7483;

    // 0x140a5c1b3: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3047;

    // 0x140a5c1cc: add r11, rbx
    r11 = v7537;

    // 0x140a5c1cf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3868;

    // 0x140a5c1d6: sub rdi, rbx
    rdi = t179;

    // 0x140a5c1e7: add rbx, rdi
    rbx = v7559;

    // 0x140a5c1ee: add rbx, r11
    rbx = v7549;

    // 0x140a5c1f8: or r10, rdx
    r10 = t180;

    // 0x140a5c205: imul rax, r10
    rax = t181;

    // 0x140a5c213: add r10, rax
    r10 = t182;

    // 0x140a5c225: mov rax, qword ptr [rbp - 0x160]
    rax = v3073;

    // 0x140a5c22c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3851;

    // 0x140a5c233: sub rdi, rax
    rdi = t183;

    // 0x140a5c23a: mov rdx, r9
    rdx = v7492;

    // 0x140a5c23d: add rdi, rax
    rdi = v7642;

    // 0x140a5c247: mov r9, r14
    r9 = v7249;

    // 0x140a5c258: mov r10, qword ptr [rbp - 0x88]
    r10 = v2980;

    // 0x140a5c262: mov rbx, r10
    rbx = v7692;

    // 0x140a5c268: mov rax, qword ptr [rbp - 0x80]
    rax = v2805;

    // 0x140a5c280: sub rcx, r15
    rcx = t171;

    // 0x140a5c283: sub rcx, rsi
    rcx = t184;

    // 0x140a5c286: mov r15, r12
    r15 = v7483;

    // 0x140a5c291: sub r8, r13
    r8 = t185;

    // 0x140a5c29e: add rdi, r8
    rdi = t186;

    // 0x140a5c2a5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3086;

    // 0x140a5c2be: add r13, r12
    r13 = v7786;

    // 0x140a5c2c1: mov rax, qword ptr [rbp - 0x148]
    rax = v3885;

    // 0x140a5c2c8: sub rax, r12
    rax = t187;

    // 0x140a5c2d9: add r12, rax
    r12 = v7808;

    // 0x140a5c2dc: mov rax, rdx
    rax = v7658;

    // 0x140a5c2e3: add r12, r13
    r12 = v7798;

    // 0x140a5c2ed: add rcx, rsi
    rcx = v7411;

    // 0x140a5c2f0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3099;

    // 0x140a5c2f7: add rsi, rcx
    rsi = t188;

    // 0x140a5c2fa: neg rcx
    rcx = t189;

    // 0x140a5c301: add rcx, rsi
    rcx = v7865;

    // 0x140a5c30b: sub rbx, r14
    rbx = v7702;

    // 0x140a5c30e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7382;

    // 0x140a5c315: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2980;

    // 0x140a5c31f: add r11, r14
    r11 = v7924;

    // 0x140a5c333: add rcx, rdx
    rcx = v7942;

    // 0x140a5c358: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x140a5c365: mov r10, rsi
    r10 = v7922;

    // 0x140a5c36c: add rdx, rcx
    rdx = v8010;

    // 0x140a5c3a3: add rcx, rdx
    rcx = v8075;

    // 0x140a5c3bc: sub r8, rdi
    r8 = v7764;

    // 0x140a5c3c9: add rdx, r8
    rdx = t190;

    // 0x140a5c3d0: add rcx, r10
    rcx = v8018;

    // 0x140a5c3d3: add rcx, qword ptr [rbp - 0x40]
    rcx = t191;

    // 0x140a5c3d7: add rcx, qword ptr [rbp - 0x60]
    rcx = t192;

    // 0x140a5c3db: add rcx, rdi
    rcx = v8146;

    // 0x140a5c3de: add rcx, rdx
    rcx = v8154;

    // 0x140a5c3eb: add rax, rcx
    rax = t193;

    // 0x140a5c3ee: add rax, qword ptr [rbp - 0x20]
    rax = t194;

    // 0x140a5c3f2: mov r12, r9
    r12 = v7679;

    // 0x140a5c3fc: pop rbp
    rbp = v2057;

    // 0x14043b275: mov rsp, r12
    rsp = v8188;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6604;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6715;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7286;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6771;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7310;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7076;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7170;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7202;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7516;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7585;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7627;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7660;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7836;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7885;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8222;

    // 0x14014ff7b: mov rax, rcx
    rax = v8216;

    // 0x14014ff88: mov r10, rsi
    r10 = v8350;

    // 0x14014ff8b: imul r10, r8
    r10 = t195;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8358;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t196;

    // 0x14014ff96: mov rcx, r10
    rcx = v8358;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t197;

    // 0x14014ff9d: shr rbx, cl
    rbx = t198;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8272;

    // 0x14014ffa3: xor rbx, r10
    rbx = t199;

    // 0x14014ffa6: imul rbx, r8
    rbx = t200;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t201;

    // 0x14014ffad: shl rax, 0x30
    rax = t202;

    // 0x14014ffb1: or rax, r9
    rax = t203;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t204;

    // 0x14014ffc9: neg rcx
    rcx = t205;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t206;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t207;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t208;

    // 0x14014fff8: imul rdx, rbx
    rdx = t209;

    // 0x140150003: sub r9, rdx
    r9 = t210;

    // 0x140150006: mov rdx, rax
    rdx = v8414;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x14041b6b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b6aad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b6abb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401b6ad0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a5b23c: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a5b24b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0x10;
    *(uint8_t*)0x7fff001fedb5 = 0xc4;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xa7;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x140a5b259: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t295;
    *(uint8_t*)0x7fff001fed06 = t296;
    *(uint8_t*)0x7fff001fed05 = t297;
    *(uint8_t*)0x7fff001fed04 = t298;
    *(uint8_t*)0x7fff001fed03 = t299;
    *(uint8_t*)0x7fff001fed02 = t300;
    *(uint8_t*)0x7fff001fed01 = t301;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x140a5b27f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x854fc6ac3409ed87;

    // 0x140a5b282: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a5b292: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x854fc6ac3409ed88;

    // 0x140a5b2d2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2919;

    // 0x140a5b2e0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2879;

    // 0x140a5b2ef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t302;
    *(uint8_t*)0x7fff001fed1e = t303;
    *(uint8_t*)0x7fff001fed1d = t304;
    *(uint8_t*)0x7fff001fed1c = t305;
    *(uint8_t*)0x7fff001fed1b = t306;
    *(uint8_t*)0x7fff001fed1a = t307;
    *(uint8_t*)0x7fff001fed19 = t308;
    *(uint64_t*)0x7fff001fed18 = v2965;

    // 0x140a5b30e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t309;
    *(uint8_t*)0x7fff001fed0e = t310;
    *(uint8_t*)0x7fff001fed0d = t311;
    *(uint8_t*)0x7fff001fed0c = t312;
    *(uint8_t*)0x7fff001fed0b = t313;
    *(uint8_t*)0x7fff001fed0a = t314;
    *(uint8_t*)0x7fff001fed09 = t315;
    *(uint64_t*)0x7fff001fed08 = v2982;

    // 0x140a5b31d: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2995;

    // 0x140a5b32c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t316;
    *(uint8_t*)0x7fff001fedd6 = t317;
    *(uint8_t*)0x7fff001fedd5 = t318;
    *(uint8_t*)0x7fff001fedd4 = t319;
    *(uint8_t*)0x7fff001fedd3 = t320;
    *(uint8_t*)0x7fff001fedd2 = t321;
    *(uint8_t*)0x7fff001fedd1 = t322;
    *(uint64_t*)0x7fff001fedd0 = v3008;

    // 0x140a5b338: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v3021;

    // 0x140a5b344: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3034;

    // 0x140a5b350: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t330;
    *(uint8_t*)0x7fff001fece6 = t331;
    *(uint8_t*)0x7fff001fece5 = t332;
    *(uint8_t*)0x7fff001fece4 = t333;
    *(uint8_t*)0x7fff001fece3 = t334;
    *(uint8_t*)0x7fff001fece2 = t335;
    *(uint8_t*)0x7fff001fece1 = t336;
    *(uint64_t*)0x7fff001fece0 = v3047;

    // 0x140a5b35f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3060;

    // 0x140a5b36e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t337;
    *(uint8_t*)0x7fff001fecd6 = t338;
    *(uint8_t*)0x7fff001fecd5 = t339;
    *(uint8_t*)0x7fff001fecd4 = t340;
    *(uint8_t*)0x7fff001fecd3 = t341;
    *(uint8_t*)0x7fff001fecd2 = t342;
    *(uint8_t*)0x7fff001fecd1 = t343;
    *(uint64_t*)0x7fff001fecd0 = v3073;

    // 0x140a5b37d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3086;

    // 0x140a5b38c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t351;
    *(uint8_t*)0x7fff001fed7e = t352;
    *(uint8_t*)0x7fff001fed7d = t353;
    *(uint8_t*)0x7fff001fed7c = t354;
    *(uint8_t*)0x7fff001fed7b = t355;
    *(uint8_t*)0x7fff001fed7a = t356;
    *(uint8_t*)0x7fff001fed79 = t357;
    *(uint64_t*)0x7fff001fed78 = v3099;

    // 0x140a5b39b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0xcd;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0x8d;
    *(uint8_t*)0x7fff001fed82 = 0xc6;
    *(uint8_t*)0x7fff001fed81 = 0xb7;
    *(uint64_t*)0x7fff001fed80 = v3112;

    // 0x140a5b3b9: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t358;
    *(uint8_t*)0x7fff001fed3e = t359;
    *(uint8_t*)0x7fff001fed3d = t360;
    *(uint8_t*)0x7fff001fed3c = t361;
    *(uint8_t*)0x7fff001fed3b = t362;
    *(uint8_t*)0x7fff001fed3a = t363;
    *(uint8_t*)0x7fff001fed39 = t364;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140a5b3c4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v3142;

    // 0x140a5b3e0: mov dword ptr [rsi + r9], ecx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140a5b3ee: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x22be5c7620f27c39;

    // 0x140a5b401: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x22be5c7620f27c3a;

    // 0x140a5b40b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3213;

    // 0x140a5b40f: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t372;
    *(uint8_t*)0x7fff001fed26 = t373;
    *(uint8_t*)0x7fff001fed25 = t374;
    *(uint8_t*)0x7fff001fed24 = t375;
    *(uint8_t*)0x7fff001fed23 = t376;
    *(uint8_t*)0x7fff001fed22 = t377;
    *(uint8_t*)0x7fff001fed21 = t378;
    *(uint64_t*)0x7fff001fed20 = v2978;

    // 0x140a5b42e: cmp rsi, 0x18
    *(bytes<0>*)<sym> = t379;

    // 0x140a5b432: adc ecx, 0
    *(bytes<0>*)<sym> = t380;

    // 0x140a5b453: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfb827a65b31bd944;

    // 0x140a5b491: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3390;

    // 0x140a5b4bc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3322;

    // 0x140a5b4cb: mov qword ptr [r9 + rcx], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v3458;

    // 0x140a5b4df: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3486;

    // 0x140a5b4e6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3505;

    // 0x140a5b591: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140a5b5b2: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2980;

    // 0x140a5b5f7: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3780;

    // 0x140a5b637: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3851;

    // 0x140a5b646: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3868;

    // 0x140a5b655: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3885;

    // 0x140a5b664: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3902;

    // 0x140a5b670: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3919;

    // 0x140a5b67f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3938;

    // 0x140a5b689: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3951;

    // 0x140a5b694: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3974;

    // 0x140a5b6c6: add qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x78;
    *(uint8_t*)0x7fff001fed9e = 0xd4;
    *(uint8_t*)0x7fff001fed9d = 0x37;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint8_t*)0x7fff001fed9b = 0x84;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0x8;
    *(uint64_t*)0x7fff001fed98 = v3505;

    // 0x140a5b6f1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4076;

    // 0x140a5b7e8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4356;

    // 0x140a5b82b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x31fdc760848cbcac;

    // 0x140a5b83b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4457;

    // 0x140a5b8fa: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x140a5b915: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t381;
    *(uint8_t*)0x7fff001fedbe = t382;
    *(uint8_t*)0x7fff001fedbd = t383;
    *(uint8_t*)0x7fff001fedbc = t384;
    *(uint8_t*)0x7fff001fedbb = t385;
    *(uint8_t*)0x7fff001fedba = t386;
    *(uint8_t*)0x7fff001fedb9 = t387;
    *(uint64_t*)0x7fff001fedb8 = v4706;

    // 0x140a5b95e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t388;
    *(uint8_t*)0x7fff001fed4e = t389;
    *(uint8_t*)0x7fff001fed4d = t390;
    *(uint8_t*)0x7fff001fed4c = t391;
    *(uint8_t*)0x7fff001fed4b = t392;
    *(uint8_t*)0x7fff001fed4a = t393;
    *(uint8_t*)0x7fff001fed49 = t394;
    *(uint64_t*)0x7fff001fed48 = v4795;

    // 0x140a5b96e: movzx ecx, dil
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x140a5b972: and esi, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x140a5b974: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t398;
    *(uint8_t*)0x7fff001fee06 = t399;
    *(uint8_t*)0x7fff001fee05 = t400;
    *(uint8_t*)0x7fff001fee04 = t401;
    *(uint8_t*)0x7fff001fee03 = t402;
    *(uint8_t*)0x7fff001fee02 = t403;
    *(uint8_t*)0x7fff001fee01 = t404;
    *(uint64_t*)0x7fff001fee00 = v4822;

    // 0x140a5babb: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xd8;
    *(uint8_t*)0x7fff001fedce = 0x36;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0x3c;
    *(uint8_t*)0x7fff001fedcb = 0x58;
    *(uint8_t*)0x7fff001fedca = 0x86;
    *(uint8_t*)0x7fff001fedc9 = 0xe5;
    *(uint64_t*)0x7fff001fedc8 = v4668;

    // 0x140a5bad5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5243;

    // 0x140a5baea: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5276;

    // 0x140a5bb2c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5339;

    // 0x140a5bb3a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x36;
    *(uint8_t*)0x7fff001fee1e = 0xdc;
    *(uint8_t*)0x7fff001fee1d = 0x29;
    *(uint8_t*)0x7fff001fee1c = 0x3;
    *(uint8_t*)0x7fff001fee1b = 0x54;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0x60;
    *(uint64_t*)0x7fff001fee18 = v5368;

    // 0x140a5bc20: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5642;

    // 0x140a5bc3c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5557;

    // 0x140a5bc75: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf851c99356446939;

    // 0x140a5bcab: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5807;

    // 0x140a5bcb9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x63;
    *(uint8_t*)0x7fff001fed56 = 0x1;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x37;
    *(uint8_t*)0x7fff001fed53 = 0x64;
    *(uint8_t*)0x7fff001fed52 = 0xc5;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v5836;

    // 0x140a5bcf4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t405;
    *(uint8_t*)0x7fff001fee16 = t406;
    *(uint8_t*)0x7fff001fee15 = t407;
    *(uint8_t*)0x7fff001fee14 = t408;
    *(uint8_t*)0x7fff001fee13 = t409;
    *(uint8_t*)0x7fff001fee12 = t410;
    *(uint8_t*)0x7fff001fee11 = t411;
    *(uint64_t*)0x7fff001fee10 = v5926;

    // 0x140a5bd06: mov eax, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x140a5bd0c: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t413;

    // 0x140a5bd0f: or ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x140a5bd16: sub esi, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x140a5bd1d: and eax, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140a5bd1f: and edi, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140a5bd21: and esi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x140a5bd34: mov r14d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x140a5bd37: and r14d, edx
    *(bytes<0>*)<sym> = t420;

    // 0x140a5bd3a: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t421;

    // 0x140a5bd3e: or ecx, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x140a5bd44: cmp eax, edi
    *(bytes<0>*)<sym> = t423;

    // 0x140a5bd4c: cmp esi, edi
    *(bytes<0>*)<sym> = t424;

    // 0x140a5bd51: add r10d, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x140a5bd57: and eax, edx
    *(bytes<0>*)<sym> = t426;

    // 0x140a5bd59: sub r10d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x140a5bd5c: sub r10d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x140a5bd5f: and edx, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x140a5bd77: mov r11d, edi
    *(bytes<0>*)<sym> = t430;

    // 0x140a5bd7a: or r11d, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x140a5bd80: cmp r14d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140a5bd9f: mov qword ptr [r14 + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6196;

    // 0x140a5bda3: add r8d, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x140a5bda9: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t434;

    // 0x140a5bdb4: and r14d, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x140a5bdb7: or r14d, r13d
    *(bytes<0>*)<sym> = t436;

    // 0x140a5bdbd: cmp edx, eax
    *(bytes<0>*)<sym> = t437;

    // 0x140a5bdc3: add ecx, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x140a5bdc5: neg ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140a5bdc9: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t440;

    // 0x140a5bdd2: and eax, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x140a5bdd4: or eax, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x140a5bdd7: add eax, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x140a5bdda: add edi, r10d
    *(bytes<0>*)<sym> = t444;

    // 0x140a5bddd: add edi, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x140a5bde0: sub edi, eax
    *(bytes<0>*)<sym> = t446;

    // 0x140a5be35: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v6402;

    // 0x140a5bea2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6580;

    // 0x140a5becc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6634;

    // 0x140a5bf47: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t454;
    *(uint8_t*)0x7fff001fedee = t455;
    *(uint8_t*)0x7fff001feded = t456;
    *(uint8_t*)0x7fff001fedec = t457;
    *(uint8_t*)0x7fff001fedeb = t458;
    *(uint8_t*)0x7fff001fedea = t459;
    *(uint8_t*)0x7fff001fede9 = t460;
    *(uint64_t*)0x7fff001fede8 = v6795;

    // 0x140a5bfbc: or eax, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x140a5bfbf: cmp rbx, r14
    *(bytes<0>*)<sym> = t462;

    // 0x140a5bfc2: adc r10d, r13d
    *(bytes<0>*)<sym> = t463;

    // 0x140a5bfc8: cmp rbx, r11
    *(bytes<0>*)<sym> = v6886;

    // 0x140a5bfcb: sbb r10d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x140a5c0b2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t465;
    *(uint8_t*)0x7fff001fedc6 = t466;
    *(uint8_t*)0x7fff001fedc5 = t467;
    *(uint8_t*)0x7fff001fedc4 = t468;
    *(uint8_t*)0x7fff001fedc3 = t469;
    *(uint8_t*)0x7fff001fedc2 = t470;
    *(uint8_t*)0x7fff001fedc1 = t471;
    *(uint64_t*)0x7fff001fedc0 = v7212;

    // 0x140a5c0d3: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v7251;

    // 0x140a5c0d6: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v6604;

    // 0x140a5c0da: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v6715;

    // 0x140a5c0e2: mov qword ptr [r14 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7286;

    // 0x140a5c0e6: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
    *(uint64_t*)0x7fff001fee90 = v6771;

    // 0x140a5c0ee: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t500;
    *(uint8_t*)0x7fff001feece = t501;
    *(uint8_t*)0x7fff001feecd = t502;
    *(uint8_t*)0x7fff001feecc = t503;
    *(uint8_t*)0x7fff001feecb = t504;
    *(uint8_t*)0x7fff001feeca = t505;
    *(uint8_t*)0x7fff001feec9 = t506;
    *(uint64_t*)0x7fff001feec8 = v7310;

    // 0x140a5c0f5: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v7076;

    // 0x140a5c0fc: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7170;

    // 0x140a5c103: mov qword ptr [r14 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v7202;

    // 0x140a5c134: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xd6;
    *(uint8_t*)0x7fff001fedee = 0x86;
    *(uint8_t*)0x7fff001feded = 0x3;
    *(uint8_t*)0x7fff001fedec = 0x2f;
    *(uint8_t*)0x7fff001fedeb = 0xda;
    *(uint8_t*)0x7fff001fedea = 0x64;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7382;

    // 0x140a5c16a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t521;
    *(uint8_t*)0x7fff001fedf6 = t522;
    *(uint8_t*)0x7fff001fedf5 = t523;
    *(uint8_t*)0x7fff001fedf4 = t524;
    *(uint8_t*)0x7fff001fedf3 = t525;
    *(uint8_t*)0x7fff001fedf2 = t526;
    *(uint8_t*)0x7fff001fedf1 = t527;
    *(uint64_t*)0x7fff001fedf0 = v7433;

    // 0x140a5c182: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t528;
    *(uint8_t*)0x7fff001fedd6 = t529;
    *(uint8_t*)0x7fff001fedd5 = t530;
    *(uint8_t*)0x7fff001fedd4 = t531;
    *(uint8_t*)0x7fff001fedd3 = t532;
    *(uint8_t*)0x7fff001fedd2 = t533;
    *(uint8_t*)0x7fff001fedd1 = t534;
    *(uint64_t*)0x7fff001fedd0 = v7466;

    // 0x140a5c197: movzx eax, al
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x140a5c1a9: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t537;
    *(uint8_t*)0x7fff001fef46 = t538;
    *(uint8_t*)0x7fff001fef45 = t539;
    *(uint8_t*)0x7fff001fef44 = t540;
    *(uint8_t*)0x7fff001fef43 = t541;
    *(uint8_t*)0x7fff001fef42 = t542;
    *(uint8_t*)0x7fff001fef41 = t543;
    *(uint64_t*)0x7fff001fef40 = v7516;

    // 0x140a5c1f1: mov qword ptr [r14 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
    *(uint64_t*)0x7fff001fef60 = v7585;

    // 0x140a5c21e: mov qword ptr [r14 + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7627;

    // 0x140a5c240: mov qword ptr [r14 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t551;
    *(uint8_t*)0x7fff001fef96 = t552;
    *(uint8_t*)0x7fff001fef95 = t553;
    *(uint8_t*)0x7fff001fef94 = t554;
    *(uint8_t*)0x7fff001fef93 = t555;
    *(uint8_t*)0x7fff001fef92 = t556;
    *(uint8_t*)0x7fff001fef91 = t557;
    *(uint64_t*)0x7fff001fef90 = v7660;

    // 0x140a5c2e6: mov qword ptr [r9 + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t558;
    *(uint8_t*)0x7fff001fef9e = t559;
    *(uint8_t*)0x7fff001fef9d = t560;
    *(uint8_t*)0x7fff001fef9c = t561;
    *(uint8_t*)0x7fff001fef9b = t562;
    *(uint8_t*)0x7fff001fef9a = t563;
    *(uint8_t*)0x7fff001fef99 = t564;
    *(uint64_t*)0x7fff001fef98 = v7836;

    // 0x140a5c304: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
    *(uint64_t*)0x7fff001fefb0 = v7885;

    // 0x140a5c336: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7954;

    // 0x140a5c383: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8042;

    // 0x140a5c3a6: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8083;

    // 0x14043b278: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14043b27d;

    // 0x14043b285: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14043b289;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t572;
    *(uint8_t*)0x7fff001feff6 = t573;
    *(uint8_t*)0x7fff001feff5 = t574;
    *(uint8_t*)0x7fff001feff4 = t575;
    *(uint8_t*)0x7fff001feff3 = t576;
    *(uint8_t*)0x7fff001feff2 = t577;
    *(uint8_t*)0x7fff001feff1 = t578;
    *(uint64_t*)0x7fff001feff0 = v8228;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t579;
    *(uint8_t*)0x7fff001fefee = t580;
    *(uint8_t*)0x7fff001fefed = t581;
    *(uint8_t*)0x7fff001fefec = t582;
    *(uint8_t*)0x7fff001fefeb = t583;
    *(uint8_t*)0x7fff001fefea = t584;
    *(uint8_t*)0x7fff001fefe9 = t585;
    *(uint64_t*)0x7fff001fefe8 = v8236;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t586;
    *(uint8_t*)0x7fff001fefe6 = t587;
    *(uint8_t*)0x7fff001fefe5 = t588;
    *(uint8_t*)0x7fff001fefe4 = t589;
    *(uint8_t*)0x7fff001fefe3 = t590;
    *(uint8_t*)0x7fff001fefe2 = t591;
    *(uint8_t*)0x7fff001fefe1 = t592;
    *(uint64_t*)0x7fff001fefe0 = v8268;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v8266;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;
```
