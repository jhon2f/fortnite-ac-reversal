# Devirtualized pseudocode — chain driver_1403e1c7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1c7e` |
| seed | `0x6436763f4ab6ce6e` |
| insns_emulated | `3754` |
| expected_insns | `1162` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86e38add92712632` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1128 |
| raw mem_writes | 6225 |
| stmts after lifting | 2431 |
| constant-only writes before fold | 1175 |
| constant-only writes after fold  | 1175 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x3b575480b706633c
   rcx = 0x524f55fa01db6ca
   rdx = 0x86e38add927112a4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x86e38add92712634
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2792 >> 0x29)
    t3 = (v2805 & v2814)
    t4 = zext<?>(v2831)
    t5 = (v2832 << 0x29)
    t6 = (v2842 | v2816)
    t7 = (v2942 - v2849)
    t8 = (v2988 - v2849)
    t9 = (v2992 + v2979)
   t10 = (v2849 + v2952)
   t11 = (v3000 - v2952)
   t12 = (v3024 + v3016)
   t13 = (v3279 + v2990)
   t14 = (v3281 + v3272)
   t15 = (v3330 - v3196)
   t16 = (v3323 + v3332)
   t17 = (v3359 + v3351)
   t18 = zext<?>(v3448)
   t19 = zext<?>(v3464)
   t20 = zext<?>(v3473)
   t21 = (v3641 - v3607)
   t22 = (v3666 + v3656)
   t23 = (v3673 - v3598)
   t24 = (v3681 - v3637)
   t25 = (v3697 + v3689)
   t26 = (v3793 + v3643)
   t27 = -(v3800)
   t28 = (v3802 + v2782)
   t29 = (v3810 + 0xfffffffffffffed0)
   t30 = (v3826 + v3818)
   t31 = (v3793 + v3656)
   t32 = zext<?>(v3844)
   t33 = (v3828 * v3845)
   t34 = (v3836 - v3737)
   t35 = (v3867 + v3852)
   t36 = (v3875 - v3787)
   t37 = (v3891 + v3883)
   t38 = concat(v3311, v3312, v3313, v3314, v3527, v3528, v3529, v3530)
   t39 = (v4096 * v3845)
   t40 = (v4114 + v4106)
   t41 = zext<?>(v4132)
   t42 = zext<?>(v4137)
   t43 = zext<?>(v4145)
   t44 = zext<?>(v4148)
   t45 = (v4158 >> 0x17)
   t46 = zext<?>(v4178)
   t47 = zext<?>(v4181)
   t48 = zext<?>(v4197)
   t49 = (v4198 << 0x17)
   t50 = (v4149 | v4208)
   t51 = zext<?>(v4222)
   t52 = (v4230 >> 0x2e)
   t53 = zext<?>(v4247)
   t54 = (v4248 << 0x2e)
   t55 = (v4215 & v4076)
   t56 = (v4263 | v4256)
   t57 = (v4294 + v3332)
   t58 = (v4309 + v4301)
   t59 = (v4333 - v4325)
   t60 = (v4469 * v4485)
   t61 = (v4487 + v4477)
   t62 = (v4622 * v4485)
   t63 = (v4634 + v4630)
   t64 = (v4662 + v4654)
   t65 = (v4758 - v4750)
   t66 = (v4768 + v4760)
   t67 = (v5212 * v3103)
   t68 = (v5220 ^ v5218)
   t69 = (v5224 * v5218)
   t70 = (v5235 >> 0x3c)
   t71 = (v5244 >> 0x20)
   t72 = (v5246 >> (zext<64>(extract<7:0>(v5237)) & 0x3f))
   t73 = (v5253 ^ v5231)
   t74 = (v5280 * v5218)
   t75 = (v5293 ^ v5291)
   t76 = (v5295 * v5291)
   t77 = (v5306 >> 0x3c)
   t78 = (v5315 >> 0x20)
   t79 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
   t80 = (v5324 ^ v5302)
   t81 = (v5331 * v5291)
   t82 = (v5287 ^ v5338)
   t83 = (v5349 ^ v5342)
   t84 = (v5373 ^ v5371)
   t85 = (v5375 * v5371)
   t86 = (v5386 >> 0x3c)
   t87 = (v5395 >> 0x20)
   t88 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
   t89 = (v5404 ^ v5382)
   t90 = (v5411 * v5371)
   t91 = (v5418 ^ v5338)
   t92 = (v5431 ^ v5429)
   t93 = (v5444 * v5429)
   t94 = (v5455 >> 0x3c)
   t95 = (v5464 >> 0x20)
   t96 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t97 = (v5480 ^ v5422)
   t98 = (v5473 ^ v5451)
   t99 = (v5500 * v5429)
  t100 = (v5507 ^ v5338)
  t101 = (v5518 ^ v5511)
  t102 = (v5482 | v5358)
  t103 = (v5582 | v5527)
  t104 = concat(0x0, ((v5594 == 1) ? 0x1 : 0x0))
  t105 = (v5622 ^ v5620)
  t106 = (v5624 * v5620)
  t107 = (v5635 >> 0x3c)
  t108 = (v5644 >> 0x20)
  t109 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t110 = (v5653 ^ v5631)
  t111 = (v5660 * v5620)
  t112 = (v5667 ^ v5338)
  t113 = (v5694 + v5686)
  t114 = (v6140 ^ v6136)
  t115 = (v6142 * v6136)
  t116 = (v6153 >> 0x3c)
  t117 = (v6162 >> 0x20)
  t118 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
  t119 = (v6171 ^ v6149)
  t120 = (v6188 * v6136)
  t121 = (v6201 ^ v6199)
  t122 = (v6205 * v6199)
  t123 = (v6216 >> 0x3c)
  t124 = (v6225 >> 0x20)
  t125 = (v6227 >> (zext<64>(extract<7:0>(v6218)) & 0x3f))
  t126 = (v6234 ^ v6212)
  t127 = (v6241 * v6199)
  t128 = (v6248 ^ v6195)
  t129 = (v6259 ^ v6252)
  t130 = (v6138 ^ v6268)
  t131 = (v6270 * v6268)
  t132 = (v6281 >> 0x3c)
  t133 = (v6290 >> 0x20)
  t134 = (v6292 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
  t135 = (v6299 ^ v6277)
  t136 = (v6306 * v6268)
  t137 = (v6313 ^ v6195)
  t138 = (v6326 ^ v6324)
  t139 = (v6328 * v6324)
  t140 = (v6339 >> 0x3c)
  t141 = (v6348 >> 0x20)
  t142 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
  t143 = (v6364 ^ v6317)
  t144 = (v6366 | v6261)
  t145 = (v6357 ^ v6335)
  t146 = (v6380 * v6324)
  t147 = (v6387 ^ v6195)
  t148 = (v6398 ^ v6391)
  t149 = concat(extract<63:8>(v6409), 0x0)
  t150 = (v6400 | v6373)
  t151 = concat(0x0, ((v6491 == 0) ? 0x1 : 0x0))
  t152 = (v6622 ^ v3157)
  t153 = (v6656 * v6658)
  t154 = (v6658 - v6649)
  t155 = (v6697 >> 0x28)
  t156 = (v6699 - v6706)
  t157 = (v6660 - v6726)
  t158 = -(v6726)
  t159 = (v6641 + v6772)
  t160 = zext<?>(v6843)
  t161 = zext<?>(v6846)
  t162 = zext<?>(v6854)
  t163 = zext<?>(v6865)
  t164 = zext<?>(v6876)
  t165 = zext<?>(v6884)
  t166 = zext<?>(v6893)
  t167 = zext<?>(v6896)
  t168 = zext<?>(v6905)
  t169 = (v6913 >> 0x17)
  t170 = (v6922 >> 0x16)
  t171 = zext<?>(v6931)
  t172 = concat(0x0, ((v6948 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v6965) & ~(v6969)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6973)
  t175 = zext<?>(v6984)
  t176 = zext<?>(v6995)
  t177 = zext<?>(v7004)
  t178 = (v7005 << 0x17)
  t179 = (v6906 | v7015)
  t180 = zext<?>(v7031)
  t181 = zext<?>(v7039)
  t182 = (v7047 >> 0x2e)
  t183 = (v6841 >> 0x2d)
  t184 = zext<?>(v7063)
  t185 = concat(0x0, ((v7083 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7087)
  t187 = concat(0x0, ((v7106 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7114)
  t189 = zext<?>(v7122)
  t190 = zext<?>(v7131)
  t191 = concat(0x0, ((v7152 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7156)
  t193 = concat(0x0, (((~(v7173) & ~(v7177)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7181)
  t195 = zext<?>(v7189)
  t196 = zext<?>(v7197)
  t197 = zext<?>(v7206)
  t198 = (v7022 & v7223)
  t199 = (v7215 + v7225)
  t200 = zext<?>(v7240)
  t201 = (v7241 << 0x2e)
  t202 = (v7258 + v7249)
  t203 = (v7329 - v7331)
  t204 = (v7345 * v7331)
  t205 = -(v7331)
  t206 = (v7395 + v2990)
  t207 = zext<?>(v7410)
  t208 = (v7411 + v7385)
  t209 = (v7402 + v7385)
  t210 = (v7475 + v7467)
  t211 = (v7535 | v5482)
  t212 = concat(extract<63:8>(v7505), 0x30)
  t213 = concat(extract<63:8>(v7505), 0x31)
  t214 = (v7537 | v5351)
  t215 = concat(extract<63:8>(v7566), ((v7571 == 0) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v7566), (((v7571 == 0) ? 0x1 : 0x0) | 0x1))
  t217 = concat(0x0, (0x31 & (((v7571 == 0) ? 0x1 : 0x0) | 0x1)))
  t218 = zext<?>(v7590)
  t219 = (v7625 * v3103)
  t220 = (v7627 * v7618)
  t221 = (v7631 + v5222)
  t222 = (v7656 - v7658)
  t223 = (v7684 + v7658)
  t224 = (v7698 >> 0x29)
  t225 = zext<?>(v7707)
  t226 = zext<?>(v7710)
  t227 = zext<?>(v7718)
  t228 = zext<?>(v7727)
  t229 = zext<?>(v7736)
  t230 = (v7737 << 0x29)
  t231 = (v7752 & v7696)
  t232 = (v7754 | v7745)
  t233 = (v7768 - v7761)
  t234 = (v7793 - v7778)
  t235 = (v7778 + v7789)
  t236 = (v7795 - v7789)
  t237 = (v7770 - v7789)
  t238 = (v7696 - v7987)
  t239 = (v8020 - v8022)
  t240 = (v8032 + v8022)
  t241 = (v8055 * v8057)
  t242 = (v8057 - v8063)
  t243 = (v8087 - v8079)
  t244 = (v8059 - v8101)
  t245 = -(v8101)
  t246 = (v8163 + v8147)
  t247 = zext<?>(v8211)
  t248 = zext<?>(v8216)
  t249 = (v8224 >> 0x17)
  t250 = concat(0x0, ((v8242 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v8250)
  t252 = zext<?>(v8261)
  t253 = zext<?>(v8264)
  t254 = (v8262 << 0x17)
  t255 = (v8217 | v8272)
  t256 = (v8209 >> 0x2e)
  t257 = concat(0x0, ((v8302 == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, ((v8437 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8441)
  t260 = zext<?>(v8449)
  t261 = zext<?>(v8457)
  t262 = zext<?>(v8466)
  t263 = (v8279 & v8475)
  t264 = (v8486 + v8477)
  t265 = (v8467 << 0x2e)
  t266 = (v8509 + v8502)
  t267 = (v8987 * v8985)
  t268 = (v8993 >> 0x20)
  t269 = (v9002 >> 0x3c)
  t270 = (v8995 >> (zext<64>(extract<7:0>(v9004)) & 0x3f))
  t271 = (v9011 ^ v8989)
  t272 = (v9018 * v8985)
  t273 = (v9025 ^ v8983)
  t274 = concat(extract<63:8>(v8923), 0x0)
  t275 = (v9040 * v9029)
  t276 = (v9046 ^ v8983)
  t277 = (v9048 ^ v9042)
  t278 = (v9062 * v9029)
  t279 = (v9068 - v9064)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2792)
  t365 = extract<55:48>(v2792)
  t366 = extract<47:40>(v2792)
  t367 = extract<39:32>(v2792)
  t368 = extract<31:24>(v2792)
  t369 = extract<23:16>(v2792)
  t370 = extract<15:8>(v2792)
  t371 = (v2816 - 0x20)
  t372 = (extract<31:0>(v2807) + zext<?>(v2825))
  t373 = extract<63:56>(v3064)
  t374 = extract<55:48>(v3064)
  t375 = extract<47:40>(v3064)
  t376 = extract<39:32>(v3064)
  t377 = extract<31:24>(v3064)
  t378 = extract<23:16>(v3064)
  t379 = extract<15:8>(v3064)
  t380 = extract<63:56>(v3077)
  t381 = extract<55:48>(v3077)
  t382 = extract<47:40>(v3077)
  t383 = extract<39:32>(v3077)
  t384 = extract<31:24>(v3077)
  t385 = extract<23:16>(v3077)
  t386 = extract<15:8>(v3077)
  t387 = extract<63:56>(v3103)
  t388 = extract<55:48>(v3103)
  t389 = extract<47:40>(v3103)
  t390 = extract<39:32>(v3103)
  t391 = extract<31:24>(v3103)
  t392 = extract<23:16>(v3103)
  t393 = extract<15:8>(v3103)
  t394 = extract<63:56>(v3131)
  t395 = extract<55:48>(v3131)
  t396 = extract<47:40>(v3131)
  t397 = extract<39:32>(v3131)
  t398 = extract<31:24>(v3131)
  t399 = extract<23:16>(v3131)
  t400 = extract<15:8>(v3131)
  t401 = extract<63:56>(v3157)
  t402 = extract<55:48>(v3157)
  t403 = extract<47:40>(v3157)
  t404 = extract<39:32>(v3157)
  t405 = extract<31:24>(v3157)
  t406 = extract<23:16>(v3157)
  t407 = extract<15:8>(v3157)
  t408 = extract<63:56>(v3172)
  t409 = extract<55:48>(v3172)
  t410 = extract<47:40>(v3172)
  t411 = extract<39:32>(v3172)
  t412 = extract<31:24>(v3172)
  t413 = extract<23:16>(v3172)
  t414 = extract<15:8>(v3172)
  t415 = extract<63:56>(v3289)
  t416 = extract<55:48>(v3289)
  t417 = extract<47:40>(v3289)
  t418 = extract<39:32>(v3289)
  t419 = extract<31:24>(v3289)
  t420 = extract<23:16>(v3289)
  t421 = extract<15:8>(v3289)
  t422 = extract<63:56>(v3332)
  t423 = extract<55:48>(v3332)
  t424 = extract<47:40>(v3332)
  t425 = extract<39:32>(v3332)
  t426 = extract<31:24>(v3332)
  t427 = extract<23:16>(v3332)
  t428 = extract<15:8>(v3332)
  t429 = extract<31:0>(v3170)
  t430 = extract<63:56>(v3170)
  t431 = extract<55:48>(v3170)
  t432 = extract<47:40>(v3170)
  t433 = extract<39:32>(v3170)
  t434 = extract<31:24>(v3170)
  t435 = extract<23:16>(v3170)
  t436 = extract<15:8>(v3170)
  t437 = (v3448 - 0xa72e1e01)
  t438 = (v3464 + 0xddfb6189)
  t439 = extract<63:56>(v2990)
  t440 = extract<55:48>(v2990)
  t441 = extract<47:40>(v2990)
  t442 = extract<39:32>(v2990)
  t443 = extract<31:24>(v2990)
  t444 = extract<23:16>(v2990)
  t445 = extract<15:8>(v2990)
  t446 = (extract<31:0>(v3451) >> 0x1f)
  t447 = extract<63:56>(v3845)
  t448 = extract<55:48>(v3845)
  t449 = extract<47:40>(v3845)
  t450 = extract<39:32>(v3845)
  t451 = extract<31:24>(v3844)
  t452 = extract<23:16>(v3844)
  t453 = extract<15:8>(v3844)
  t454 = extract<31:0>(v4067)
  t455 = (v4132 & 0x7fffff)
  t456 = extract<31:0>((0x1bb53c + v4067))
  t457 = (v4145 & 0x7fffff)
  t458 = extract<31:0>(v4171)
  t459 = (v4178 & 0x7fffff)
  t460 = (v4148 - v4137)
  t461 = ((extract<31:0>(v4171) + 0x21f588) + zext<?>(v4191))
  t462 = (v4197 & 0x7fffff)
  t463 = (v4222 - v4181)
  t464 = ((extract<31:0>(v4232) + 0x133ff) + zext<?>(v4241))
  t465 = extract<63:56>(v4272)
  t466 = extract<55:48>(v4272)
  t467 = extract<47:40>(v4272)
  t468 = extract<39:32>(v4272)
  t469 = extract<31:24>(v4272)
  t470 = extract<23:16>(v4272)
  t471 = extract<15:8>(v4272)
  t472 = extract<63:56>(v4503)
  t473 = extract<55:48>(v4503)
  t474 = extract<47:40>(v4503)
  t475 = extract<39:32>(v4503)
  t476 = extract<31:24>(v4503)
  t477 = extract<23:16>(v4503)
  t478 = extract<15:8>(v4503)
  t479 = extract<63:56>(v5351)
  t480 = extract<55:48>(v5351)
  t481 = extract<47:40>(v5351)
  t482 = extract<39:32>(v5351)
  t483 = extract<31:24>(v5351)
  t484 = extract<23:16>(v5351)
  t485 = extract<15:8>(v5351)
  t486 = extract<63:56>(v5222)
  t487 = extract<55:48>(v5222)
  t488 = extract<47:40>(v5222)
  t489 = extract<39:32>(v5222)
  t490 = extract<31:24>(v5222)
  t491 = extract<23:16>(v5222)
  t492 = extract<15:8>(v5222)
  t493 = extract<63:56>(v5482)
  t494 = extract<55:48>(v5482)
  t495 = extract<47:40>(v5482)
  t496 = extract<39:32>(v5482)
  t497 = extract<31:24>(v5482)
  t498 = extract<23:16>(v5482)
  t499 = extract<15:8>(v5482)
  t500 = extract<63:56>(v5520)
  t501 = extract<55:48>(v5520)
  t502 = extract<47:40>(v5520)
  t503 = extract<39:32>(v5520)
  t504 = extract<31:24>(v5520)
  t505 = extract<23:16>(v5520)
  t506 = extract<15:8>(v5520)
  t507 = extract<31:0>(v6841)
  t508 = (v6843 & 0x339f95)
  t509 = (v6846 + v6846)
  t510 = (extract<31:0>(v6695) + 0x739f95)
  t511 = (v6865 & 0x7fffff)
  t512 = -(v6854)
  t513 = extract<31:0>((v6841 + v6885))
  t514 = (v6893 + 0x739f95)
  t515 = (v6896 & 0x7fffff)
  t516 = (extract<31:0>(v6924) & 0x7e92eb)
  t517 = (v6876 - 0x739f95)
  t518 = (v6905 - v6876)
  t519 = (extract<31:0>(v6915) + extract<31:0>(v6954))
  t520 = (0x3f4975 + v6973)
  t521 = (v6984 - v6931)
  t522 = (v6995 - extract<31:0>(v6971))
  t523 = (v6984 & 0x7fffff)
  t524 = (v7004 & 0x7fffff)
  t525 = (extract<31:0>(v7056) & 0x3a60c)
  t526 = (v6973 & 0x7fffff)
  t527 = (extract<31:0>(v7085) & extract<31:0>(v6954))
  t528 = (v7031 - 0x3f4975)
  t529 = (extract<31:0>(v7112) | v7087)
  t530 = (v6931 + extract<31:0>(v6971))
  t531 = -(v7122)
  t532 = (v7131 & 0x7fffff)
  t533 = (extract<31:0>(v7154) & extract<31:0>(v6971))
  t534 = (v7039 - v7031)
  t535 = (extract<31:0>(v7179) | v7156)
  t536 = (v7181 | v7063)
  t537 = (v7114 + extract<31:0>(v7049))
  t538 = (v7197 - v7189)
  t539 = (v7206 + 0x1d306)
  t540 = extract<63:56>(v7310)
  t541 = extract<55:48>(v7310)
  t542 = extract<47:40>(v7310)
  t543 = extract<39:32>(v7310)
  t544 = extract<31:24>(v7310)
  t545 = extract<23:16>(v7310)
  t546 = extract<15:8>(v7310)
  t547 = (0x31 & (((v7571 == 0) ? 0x1 : 0x0) | 0x1))
  t548 = zext<?>(v7589)
  t549 = extract<63:56>(v7635)
  t550 = extract<55:48>(v7635)
  t551 = extract<47:40>(v7635)
  t552 = extract<39:32>(v7635)
  t553 = extract<31:24>(v7635)
  t554 = extract<23:16>(v7635)
  t555 = extract<15:8>(v7635)
  t556 = extract<31:0>(v7700)
  t557 = (v7707 | 0x7f)
  t558 = -(v7710)
  t559 = (extract<31:0>(v7700) + v7718)
  t560 = (v7727 + 0x7f)
  t561 = extract<63:56>(v7853)
  t562 = extract<55:48>(v7853)
  t563 = extract<47:40>(v7853)
  t564 = extract<39:32>(v7853)
  t565 = extract<31:24>(v7853)
  t566 = extract<23:16>(v7853)
  t567 = extract<15:8>(v7853)
  t568 = extract<63:56>(v8001)
  t569 = extract<55:48>(v8001)
  t570 = extract<47:40>(v8001)
  t571 = extract<39:32>(v8001)
  t572 = extract<31:24>(v8001)
  t573 = extract<23:16>(v8001)
  t574 = extract<15:8>(v8001)
  t575 = extract<63:56>(v8036)
  t576 = extract<55:48>(v8036)
  t577 = extract<47:40>(v8036)
  t578 = extract<39:32>(v8036)
  t579 = extract<31:24>(v8036)
  t580 = extract<23:16>(v8036)
  t581 = extract<15:8>(v8036)
  t582 = extract<31:0>((v8209 + v8207))
  t583 = (v8211 & 0x7fffff)
  t584 = (v8216 - 0x5cff68)
  t585 = (extract<31:0>(v8226) + extract<31:0>(v8248))
  t586 = extract<31:0>((v8251 + v8259))
  t587 = (0x7fffff & v8261)
  t588 = (v8264 - 0x17b3bb)
  t589 = extract<63:56>(v8323)
  t590 = extract<55:48>(v8323)
  t591 = extract<47:40>(v8323)
  t592 = extract<39:32>(v8323)
  t593 = extract<31:24>(v8323)
  t594 = extract<23:16>(v8323)
  t595 = extract<15:8>(v8323)
  t596 = extract<63:56>(v7527)
  t597 = extract<55:48>(v7527)
  t598 = extract<47:40>(v7527)
  t599 = extract<39:32>(v7527)
  t600 = extract<31:24>(v7527)
  t601 = extract<23:16>(v7527)
  t602 = extract<15:8>(v7527)
  t603 = extract<63:56>(v8347)
  t604 = extract<55:48>(v8347)
  t605 = extract<47:40>(v8347)
  t606 = extract<39:32>(v8347)
  t607 = extract<31:24>(v8347)
  t608 = extract<23:16>(v8347)
  t609 = extract<15:8>(v8347)
  t610 = extract<63:56>(v7688)
  t611 = extract<55:48>(v7688)
  t612 = extract<47:40>(v7688)
  t613 = extract<39:32>(v7688)
  t614 = extract<31:24>(v7688)
  t615 = extract<23:16>(v7688)
  t616 = extract<15:8>(v7688)
  t617 = extract<63:56>(v8371)
  t618 = extract<55:48>(v8371)
  t619 = extract<47:40>(v8371)
  t620 = extract<39:32>(v8371)
  t621 = extract<31:24>(v8371)
  t622 = extract<23:16>(v8371)
  t623 = extract<15:8>(v8371)
  t624 = extract<63:56>(v8397)
  t625 = extract<55:48>(v8397)
  t626 = extract<47:40>(v8397)
  t627 = extract<39:32>(v8397)
  t628 = extract<31:24>(v8397)
  t629 = extract<23:16>(v8397)
  t630 = extract<15:8>(v8397)
  t631 = extract<63:56>(v8410)
  t632 = extract<55:48>(v8410)
  t633 = extract<47:40>(v8410)
  t634 = extract<39:32>(v8410)
  t635 = extract<31:24>(v8410)
  t636 = extract<23:16>(v8410)
  t637 = extract<15:8>(v8410)
  t638 = (v8250 & 0x7fffff)
  t639 = (extract<31:0>(v8439) & extract<31:0>(v8248))
  t640 = (v8441 | extract<31:0>(v8423))
  t641 = (v8449 + extract<31:0>(v8286))
  t642 = (v8457 + 0x319bd)
  t643 = extract<63:56>(v8561)
  t644 = extract<55:48>(v8561)
  t645 = extract<47:40>(v8561)
  t646 = extract<39:32>(v8561)
  t647 = extract<31:24>(v8561)
  t648 = extract<23:16>(v8561)
  t649 = extract<15:8>(v8561)
  t650 = extract<63:56>(v8893)
  t651 = extract<55:48>(v8893)
  t652 = extract<47:40>(v8893)
  t653 = extract<39:32>(v8893)
  t654 = extract<31:24>(v8893)
  t655 = extract<23:16>(v8893)
  t656 = extract<15:8>(v8893)
  t657 = extract<63:56>(v8923)
  t658 = extract<55:48>(v8923)
  t659 = extract<47:40>(v8923)
  t660 = extract<39:32>(v8923)
  t661 = extract<31:24>(v8923)
  t662 = extract<23:16>(v8923)
  t663 = extract<15:8>(v8923)
  t664 = extract<7:0>(v9064)
  t665 = (0x2 * extract<7:0>(v9064))
  t666 = (0x3 * extract<7:0>(v9064))
  t667 = (0x4 * extract<7:0>(v9064))
  t668 = (0x5 * extract<7:0>(v9064))
  t669 = (0x6 * extract<7:0>(v9064))
  t670 = (0x7 * extract<7:0>(v9064))
  t671 = (0x8 * extract<7:0>(v9064))
  t672 = (0x9 * extract<7:0>(v9064))
  t673 = (0xa * extract<7:0>(v9064))
  t674 = (0xb * extract<7:0>(v9064))
  t675 = (0xc * extract<7:0>(v9064))
  t676 = (0xd * extract<7:0>(v9064))
  t677 = (0xe * extract<7:0>(v9064))
  t678 = (0xf * extract<7:0>(v9064))
  t679 = (0x10 * extract<7:0>(v9064))
  t680 = (0x11 * extract<7:0>(v9064))
  t681 = (0x12 * extract<7:0>(v9064))
  t682 = (0x13 * extract<7:0>(v9064))
  t683 = (0x14 * extract<7:0>(v9064))
  t684 = (0x15 * extract<7:0>(v9064))
  t685 = (0x16 * extract<7:0>(v9064))
  t686 = (0x17 * extract<7:0>(v9064))
  t687 = (0x18 * extract<7:0>(v9064))
  t688 = (0x19 * extract<7:0>(v9064))
  t689 = (0x1a * extract<7:0>(v9064))
  t690 = (0x1b * extract<7:0>(v9064))
  t691 = (0x1c * extract<7:0>(v9064))
  t692 = (0x1d * extract<7:0>(v9064))
  t693 = (0x1e * extract<7:0>(v9064))
  t694 = (0x1f * extract<7:0>(v9064))
  t695 = (0x20 * extract<7:0>(v9064))
  t696 = (0x21 * extract<7:0>(v9064))
  t697 = (0x22 * extract<7:0>(v9064))
  t698 = (0x23 * extract<7:0>(v9064))
  t699 = (0x24 * extract<7:0>(v9064))
  t700 = (0x25 * extract<7:0>(v9064))
  t701 = (0x26 * extract<7:0>(v9064))
  t702 = (0x27 * extract<7:0>(v9064))
  t703 = (0x28 * extract<7:0>(v9064))
  t704 = (0x29 * extract<7:0>(v9064))
  t705 = (0x2a * extract<7:0>(v9064))
  t706 = (0x2b * extract<7:0>(v9064))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14102f24b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14258ad2f: mov rbp, rsp
    rbp = v2770;

    // 0x14258ad39: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14258ad48: lea rax, [rcx + 0x20]
    rax = t1;

    // 0x14258ad4c: shr rcx, 0x29
    rcx = t2;

    // 0x14258ad5a: and rax, rdx
    rax = t3;

    // 0x14258ad61: adc ecx, 0
    rcx = t4;

    // 0x14258ad64: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14258ad6c: shl rcx, 0x29
    rcx = t5;

    // 0x14258ad70: or rcx, rax
    rcx = t6;

    // 0x14258adcc: sub rdx, rcx
    rdx = t7;

    // 0x14258adcf: imul rdx, rbx
    rdx = v2944;

    // 0x14258ade6: mov r10, rdi
    r10 = v2973;

    // 0x14258adf6: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14258adfe: mov rdi, r9
    rdi = v2986;

    // 0x14258ae01: mov r11, r9
    r11 = v2986;

    // 0x14258ae04: sub rdi, rcx
    rdi = t8;

    // 0x14258ae07: add rdi, rsi
    rdi = t9;

    // 0x14258ae0a: add rcx, rdx
    rcx = t10;

    // 0x14258ae0d: sub rdi, rdx
    rdi = t11;

    // 0x14258ae1a: add rsi, rdi
    rsi = t12;

    // 0x14258ae21: mov r14, r10
    r14 = v2975;

    // 0x14258ae2b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14258ae36: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14258ae3f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14258ae54: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14258ae5d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14258ae65: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14258ae74: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14258ae83: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14258ae8f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14258ae9e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14258aea6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14258aeca: mov rsi, r12
    rsi = v3196;

    // 0x14258aecd: mov rdx, rdi
    rdx = v3116;

    // 0x14258aee9: imul rax, rdi
    rax = v3220;

    // 0x14258aef0: mov rdi, rdx
    rdi = v3200;

    // 0x14258af11: add rsi, r11
    rsi = t13;

    // 0x14258af14: add rsi, rax
    rsi = t14;

    // 0x14258af39: mov rdx, r11
    rdx = v2990;

    // 0x14258af3c: sub rdx, r12
    rdx = t15;

    // 0x14258af43: add rax, rdx
    rax = t16;

    // 0x14258af50: add rsi, rax
    rsi = t17;

    // 0x14258af6a: sub rdi, rsi
    rdi = v3386;

    // 0x14258af82: add rax, rsi
    rax = v3394;

    // 0x14258af8e: mov edi, r10d
    rdi = t18;

    // 0x14258af91: mov r12, r10
    r12 = v3170;

    // 0x14258af98: sub edi, esi
    rdi = t19;

    // 0x14258af9a: add edi, 0xddfb6189
    rdi = t20;

    // 0x14258afac: lea rdi, [rax + rbp]
    rdi = v2782;

    // 0x14258afbb: mov r13, r14
    r13 = v3038;

    // 0x14258afc5: mov r14, r9
    r14 = v3185;

    // 0x14258afd6: lea rsi, [r9 + rax]
    rsi = v3553;

    // 0x14258b009: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3118;

    // 0x14258b013: mov rax, r8
    rax = v3609;

    // 0x14258b026: imul rdi, rbx
    rdi = v3629;

    // 0x14258b02a: mov rsi, r11
    rsi = v2990;

    // 0x14258b02d: mov rcx, r11
    rcx = v2990;

    // 0x14258b037: sub rsi, rdx
    rsi = t21;

    // 0x14258b047: add rax, rsi
    rax = t22;

    // 0x14258b04a: sub rax, r10
    rax = t23;

    // 0x14258b04d: sub rax, rdi
    rax = t24;

    // 0x14258b05a: add r9, rax
    r9 = t25;

    // 0x14258b067: add r10, r9
    r10 = v3715;

    // 0x14258b095: imul r11, rbx
    r11 = v3764;

    // 0x14258b099: imul rdi, rbx
    rdi = v3754;

    // 0x14258b0aa: lea r9, [r8 + rcx]
    r9 = t26;

    // 0x14258b0ae: neg r9
    r9 = t27;

    // 0x14258b0b1: add r9, rbp
    r9 = t28;

    // 0x14258b0b4: add r9, -0x130
    r9 = t29;

    // 0x14258b0c5: add rbx, r9
    rbx = t30;

    // 0x14258b0c8: add r8, rsi
    r8 = t31;

    // 0x14258b0cb: shr r12d, 0x1f
    r12 = t32;

    // 0x14258b0cf: imul rbx, r12
    rbx = t33;

    // 0x14258b0d7: sub r8, rax
    r8 = t34;

    // 0x14258b0da: add r8, rbx
    r8 = t35;

    // 0x14258b0dd: sub r8, rdi
    r8 = t36;

    // 0x14258b0ea: add rsi, r8
    rsi = t37;

    // 0x14258b0f7: add rax, rsi
    rax = v3909;

    // 0x14258b0ff: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b10f: mov rbx, rcx
    rbx = v3931;

    // 0x14258b12a: or rdi, rsi
    rdi = v3944;

    // 0x14258b130: mov rsi, rcx
    rsi = v3931;

    // 0x14258b14f: mov rcx, qword ptr [r8 + r10]
    rcx = t38;

    // 0x14258b168: mov rdx, qword ptr [r9 + rax]
    rdx = t38;

    // 0x14258b17d: or rdi, r8
    rdi = v4078;

    // 0x14258b187: mov rax, r10
    rax = v4092;

    // 0x14258b194: imul rax, r12
    rax = t39;

    // 0x14258b198: add rax, rdi
    rax = t40;

    // 0x14258b19f: mov r12, r13
    r12 = v3524;

    // 0x14258b1a2: mov r8d, edx
    r8 = t41;

    // 0x14258b1ab: and r8d, r9d
    r8 = t42;

    // 0x14258b1ae: lea edi, [rdx + 0x1bb53c]
    rdi = t43;

    // 0x14258b1b4: and edi, r9d
    rdi = t44;

    // 0x14258b1bd: mov r9, rdx
    r9 = v4067;

    // 0x14258b1c7: shr r9, 0x17
    r9 = t45;

    // 0x14258b1cb: mov r11d, r9d
    r11 = t46;

    // 0x14258b1ce: and r11d, r14d
    r11 = t47;

    // 0x14258b1d4: adc r9d, 0x21f588
    r9 = t48;

    // 0x14258b1db: mov r8d, r9d
    r8 = t48;

    // 0x14258b1de: shl r9, 0x17
    r9 = t49;

    // 0x14258b1e2: or rdi, r9
    rdi = t50;

    // 0x14258b1e5: and r8d, r14d
    r8 = t51;

    // 0x14258b1e8: mov r9, rdx
    r9 = v4067;

    // 0x14258b1eb: shr r9, 0x2e
    r9 = t52;

    // 0x14258b1f2: adc r9d, 0x133ff
    r9 = t53;

    // 0x14258b1f9: shl r9, 0x2e
    r9 = t54;

    // 0x14258b1fd: and rdi, rcx
    rdi = t55;

    // 0x14258b200: mov rdx, rcx
    rdx = v4076;

    // 0x14258b203: or rdi, r9
    rdi = t56;

    // 0x14258b21b: add rax, qword ptr [rbp - 0x40]
    rax = t57;

    // 0x14258b229: add rcx, rax
    rcx = t58;

    // 0x14258b22c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2904;

    // 0x14258b234: add rcx, r8
    rcx = v4279;

    // 0x14258b237: mov rax, qword ptr [rbp - 0x50]
    rax = v3103;

    // 0x14258b23b: sub rax, rcx
    rax = t59;

    // 0x14258b23e: mov r13, qword ptr [rbp - 0x48]
    r13 = v2885;

    // 0x14258b246: add rax, rcx
    rax = v4325;

    // 0x14258b249: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b25e: mov r8, rbx
    r8 = v4391;

    // 0x14258b265: or rcx, r8
    rcx = v4367;

    // 0x14258b282: or rcx, r8
    rcx = v4453;

    // 0x14258b285: mov rsi, r10
    rsi = v4092;

    // 0x14258b28e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3845;

    // 0x14258b292: imul rsi, rdx
    rsi = t60;

    // 0x14258b296: add rsi, rcx
    rsi = t61;

    // 0x14258b29d: mov r8, qword ptr [rsi + rax]
    r8 = v4272;

    // 0x14258b2d2: mov rbx, r9
    rbx = v4319;

    // 0x14258b2d9: add rax, rcx
    rax = v4518;

    // 0x14258b306: mov r9, qword ptr [rbp - 0x18]
    r9 = v3200;

    // 0x14258b31d: imul rdi, rdx
    rdi = t62;

    // 0x14258b324: add rsi, rdi
    rsi = t63;

    // 0x14258b32b: sub rsi, rcx
    rsi = v4642;

    // 0x14258b338: add rdi, rsi
    rdi = t64;

    // 0x14258b33e: add rax, rcx
    rax = v4672;

    // 0x14258b345: add rax, rdi
    rax = v4680;

    // 0x14258b376: add rsi, rcx
    rsi = v4702;

    // 0x14258b379: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3118;

    // 0x14258b383: mov rdx, r8
    rdx = v4503;

    // 0x14258b386: sub rdx, rcx
    rdx = t65;

    // 0x14258b393: add rdi, rdx
    rdi = t66;

    // 0x14258b3aa: sub rdx, rdi
    rdx = v4787;

    // 0x14258b3ba: add rdi, rcx
    rdi = v4750;

    // 0x14258b3ce: add rcx, rsi
    rcx = v4827;

    // 0x14258b3e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3144;

    // 0x14258b3ed: mov rsi, r9
    rsi = v4862;

    // 0x14258b3f0: xor rsi, rax
    rsi = v4860;

    // 0x14258b3f7: mov rcx, rsi
    rcx = v4873;

    // 0x14258b3fe: mov rdx, rsi
    rdx = v4873;

    // 0x14258b405: shr rdx, cl
    rdx = v4888;

    // 0x14258b415: mov r8, r9
    r8 = v4862;

    // 0x14258b418: xor r8, rdi
    r8 = v4909;

    // 0x14258b41f: mov rcx, r8
    rcx = v4920;

    // 0x14258b426: mov rsi, r8
    rsi = v4920;

    // 0x14258b448: mov r8, r9
    r8 = v4862;

    // 0x14258b44b: mov r10, r9
    r10 = v4862;

    // 0x14258b44e: xor r8, rdi
    r8 = v4971;

    // 0x14258b455: mov rcx, r8
    rcx = v4984;

    // 0x14258b45c: mov r9, r8
    r9 = v4984;

    // 0x14258b494: mov r8, r10
    r8 = v4975;

    // 0x14258b497: xor r8, rsi
    r8 = v5050;

    // 0x14258b49e: mov rcx, r8
    rcx = v5061;

    // 0x14258b4a5: mov r9, r8
    r9 = v5061;

    // 0x14258b4d9: mov r8, r10
    r8 = v4975;

    // 0x14258b4dc: xor r8, rdi
    r8 = v5133;

    // 0x14258b4e3: mov rcx, r8
    rcx = v5144;

    // 0x14258b4ea: mov r9, r8
    r9 = v5144;

    // 0x14258b510: mov r9, rdx
    r9 = v5208;

    // 0x14258b51d: imul rcx, qword ptr [rbp - 0x50]
    rcx = t67;

    // 0x14258b52c: mov r8, rcx
    r8 = v5214;

    // 0x14258b52f: mov r11, rcx
    r11 = v5214;

    // 0x14258b532: xor r8, rdx
    r8 = t68;

    // 0x14258b535: imul r8, rdx
    r8 = t69;

    // 0x14258b539: mov rcx, r8
    rcx = v5231;

    // 0x14258b53c: shr rcx, 0x3c
    rcx = t70;

    // 0x14258b540: mov rdi, r8
    rdi = v5231;

    // 0x14258b543: shr rdi, 0x20
    rdi = t71;

    // 0x14258b547: shr rdi, cl
    rdi = t72;

    // 0x14258b54d: mov r10, r9
    r10 = v5260;

    // 0x14258b554: xor rdi, r8
    rdi = t73;

    // 0x14258b557: imul rdi, rdx
    rdi = t74;

    // 0x14258b565: mov r8, r11
    r8 = v5222;

    // 0x14258b568: xor r8, rsi
    r8 = t75;

    // 0x14258b56b: imul r8, rsi
    r8 = t76;

    // 0x14258b56f: mov rcx, r8
    rcx = v5302;

    // 0x14258b572: shr rcx, 0x3c
    rcx = t77;

    // 0x14258b576: mov rdx, r8
    rdx = v5302;

    // 0x14258b579: shr rdx, 0x20
    rdx = t78;

    // 0x14258b57d: shr rdx, cl
    rdx = t79;

    // 0x14258b580: xor rdx, r8
    rdx = t80;

    // 0x14258b583: imul rdx, rsi
    rdx = t81;

    // 0x14258b587: xor rdi, rdx
    rdi = t82;

    // 0x14258b594: xor rcx, rdi
    rcx = t83;

    // 0x14258b597: mov r14, rcx
    r14 = v5351;

    // 0x14258b5ab: mov r8, r11
    r8 = v5222;

    // 0x14258b5ae: xor r8, rdi
    r8 = t84;

    // 0x14258b5b1: imul r8, rdi
    r8 = t85;

    // 0x14258b5b5: mov rcx, r8
    rcx = v5382;

    // 0x14258b5b8: shr rcx, 0x3c
    rcx = t86;

    // 0x14258b5bc: mov rsi, r8
    rsi = v5382;

    // 0x14258b5bf: shr rsi, 0x20
    rsi = t87;

    // 0x14258b5c3: shr rsi, cl
    rsi = t88;

    // 0x14258b5c6: xor rsi, r8
    rsi = t89;

    // 0x14258b5c9: imul rsi, rdi
    rsi = t90;

    // 0x14258b5cd: xor rsi, rdx
    rsi = t91;

    // 0x14258b5da: mov r8, r11
    r8 = v5222;

    // 0x14258b5e4: xor r8, rdi
    r8 = t92;

    // 0x14258b5e7: imul r8, rdi
    r8 = t93;

    // 0x14258b5eb: mov rcx, r8
    rcx = v5451;

    // 0x14258b5ee: shr rcx, 0x3c
    rcx = t94;

    // 0x14258b5f2: mov r9, r8
    r9 = v5451;

    // 0x14258b5f5: shr r9, 0x20
    r9 = t95;

    // 0x14258b5f9: shr r9, cl
    r9 = t96;

    // 0x14258b606: xor rax, rsi
    rax = t97;

    // 0x14258b610: xor r9, r8
    r9 = t98;

    // 0x14258b613: imul r9, rdi
    r9 = t99;

    // 0x14258b617: xor r9, rdx
    r9 = t100;

    // 0x14258b624: xor rcx, r9
    rcx = t101;

    // 0x14258b627: mov r8, rcx
    r8 = v5520;

    // 0x14258b635: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2904;

    // 0x14258b648: sub rsi, rbx
    rsi = v5555;

    // 0x14258b656: or rax, r14
    rax = t102;

    // 0x14258b659: or rax, r8
    rax = t103;

    // 0x14258b661: sete cl
    rcx = t104;

    // 0x14258b666: mov rax, rcx
    rax = v5600;

    // 0x14258b677: mov r8, r11
    r8 = v5222;

    // 0x14258b67a: xor r8, rdi
    r8 = t105;

    // 0x14258b67d: imul r8, rdi
    r8 = t106;

    // 0x14258b681: mov rcx, r8
    rcx = v5631;

    // 0x14258b684: shr rcx, 0x3c
    rcx = t107;

    // 0x14258b688: mov r9, r8
    r9 = v5631;

    // 0x14258b68b: shr r9, 0x20
    r9 = t108;

    // 0x14258b68f: shr r9, cl
    r9 = t109;

    // 0x14258b692: xor r9, r8
    r9 = t110;

    // 0x14258b695: imul r9, rdi
    r9 = t111;

    // 0x14258b699: xor r9, rdx
    r9 = t112;

    // 0x14258b69c: add rsi, rbx
    rsi = v5540;

    // 0x14258b69f: sub r9, rsi
    r9 = v5671;

    // 0x14258b6ac: add rdx, r9
    rdx = t113;

    // 0x14258b6b3: add rdx, rsi
    rdx = v5678;

    // 0x14258b6c0: mov r11, qword ptr [rbp - 0x38]
    r11 = v3090;

    // 0x14258b6c4: mov rdi, r11
    rdi = v5718;

    // 0x14258b6ce: mov rcx, rdi
    rcx = v5729;

    // 0x14258b6d5: mov rax, rdi
    rax = v5729;

    // 0x14258b6e9: mov r9, r11
    r9 = v5718;

    // 0x14258b6f3: mov rcx, r9
    rcx = v5769;

    // 0x14258b6fa: mov r10, r9
    r10 = v5769;

    // 0x14258b72c: mov r8, r11
    r8 = v5718;

    // 0x14258b736: mov rcx, r8
    rcx = v5847;

    // 0x14258b73d: mov r9, r8
    r9 = v5847;

    // 0x14258b768: mov r9, r11
    r9 = v5718;

    // 0x14258b772: mov rcx, r9
    rcx = v5914;

    // 0x14258b779: mov r10, r9
    r10 = v5914;

    // 0x14258b7b6: sub rsi, rdx
    rsi = v5999;

    // 0x14258b7d9: mov r8, r11
    r8 = v5718;

    // 0x14258b7e3: mov rcx, r8
    rcx = v6053;

    // 0x14258b7ea: mov r11, r8
    r11 = v6053;

    // 0x14258b808: mov rdi, r11
    rdi = v6100;

    // 0x14258b80b: sub rdi, rdx
    rdi = v6118;

    // 0x14258b80e: sub rdi, rsi
    rdi = v6120;

    // 0x14258b81b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2792;

    // 0x14258b822: mov r9, r10
    r9 = v6138;

    // 0x14258b825: xor r9, r8
    r9 = t114;

    // 0x14258b828: imul r9, r8
    r9 = t115;

    // 0x14258b82c: mov rcx, r9
    rcx = v6149;

    // 0x14258b82f: shr rcx, 0x3c
    rcx = t116;

    // 0x14258b833: mov r11, r9
    r11 = v6149;

    // 0x14258b836: shr r11, 0x20
    r11 = t117;

    // 0x14258b83a: shr r11, cl
    r11 = t118;

    // 0x14258b84a: xor r11, r9
    r11 = t119;

    // 0x14258b84d: imul r11, r8
    r11 = t120;

    // 0x14258b85b: mov r8, r10
    r8 = v6138;

    // 0x14258b85e: mov rbx, r10
    rbx = v6138;

    // 0x14258b861: xor r8, rdi
    r8 = t121;

    // 0x14258b864: imul r8, rdi
    r8 = t122;

    // 0x14258b868: mov rcx, r8
    rcx = v6212;

    // 0x14258b86b: shr rcx, 0x3c
    rcx = t123;

    // 0x14258b86f: mov r9, r8
    r9 = v6212;

    // 0x14258b872: shr r9, 0x20
    r9 = t124;

    // 0x14258b876: shr r9, cl
    r9 = t125;

    // 0x14258b879: xor r9, r8
    r9 = t126;

    // 0x14258b87c: imul r9, rdi
    r9 = t127;

    // 0x14258b880: xor r9, r11
    r9 = t128;

    // 0x14258b88d: xor rdi, r9
    rdi = t129;

    // 0x14258b89a: xor r10, r9
    r10 = t130;

    // 0x14258b89d: imul r10, r9
    r10 = t131;

    // 0x14258b8a1: mov rcx, r10
    rcx = v6277;

    // 0x14258b8a4: shr rcx, 0x3c
    rcx = t132;

    // 0x14258b8a8: mov r8, r10
    r8 = v6277;

    // 0x14258b8ab: shr r8, 0x20
    r8 = t133;

    // 0x14258b8af: shr r8, cl
    r8 = t134;

    // 0x14258b8b2: xor r8, r10
    r8 = t135;

    // 0x14258b8b5: imul r8, r9
    r8 = t136;

    // 0x14258b8b9: xor r8, r11
    r8 = t137;

    // 0x14258b8c6: mov r10, rbx
    r10 = v6203;

    // 0x14258b8c9: xor r10, r9
    r10 = t138;

    // 0x14258b8cc: imul r10, r9
    r10 = t139;

    // 0x14258b8d0: mov rcx, r10
    rcx = v6335;

    // 0x14258b8d3: shr rcx, 0x3c
    rcx = t140;

    // 0x14258b8d7: mov rbx, r10
    rbx = v6335;

    // 0x14258b8da: shr rbx, 0x20
    rbx = t141;

    // 0x14258b8de: shr rbx, cl
    rbx = t142;

    // 0x14258b8eb: xor rcx, r8
    rcx = t143;

    // 0x14258b8ee: or rcx, rdi
    rcx = t144;

    // 0x14258b8f1: xor rbx, r10
    rbx = t145;

    // 0x14258b8f4: imul rbx, r9
    rbx = t146;

    // 0x14258b8f8: xor rbx, r11
    rbx = t147;

    // 0x14258b905: xor rdi, rbx
    rdi = t148;

    // 0x14258b908: mov r8, r12
    r8 = v4130;

    // 0x14258b90b: mov r10, qword ptr [rbp - 0x30]
    r10 = v3845;

    // 0x14258b90f: and r10b, r8b
    r10 = t149;

    // 0x14258b924: add r8, rax
    r8 = v6420;

    // 0x14258b931: sub r9, r8
    r9 = v6452;

    // 0x14258b945: or rdi, rcx
    rdi = t150;

    // 0x14258b948: setne bl
    rbx = t151;

    // 0x14258b951: mov rdi, rcx
    rdi = v6497;

    // 0x14258b958: add r8, r9
    r8 = v6475;

    // 0x14258b965: sub rcx, r8
    rcx = v6525;

    // 0x14258b968: add rdx, qword ptr [rbp - 0xb8]
    rdx = v3051;

    // 0x14258b96f: add rdx, rsi
    rdx = v6535;

    // 0x14258b972: add rdx, rax
    rdx = v6543;

    // 0x14258b975: add rdx, r9
    rdx = v6551;

    // 0x14258b989: add rax, rcx
    rax = v6569;

    // 0x14258b9cb: xor r13, qword ptr [rbp - 0xb0]
    r13 = t152;

    // 0x14258b9dc: mov r12, qword ptr [rbp - 0x28]
    r12 = v3064;

    // 0x14258b9e0: imul rax, r12
    rax = t153;

    // 0x14258b9e4: sub r12, r13
    r12 = t154;

    // 0x14258b9e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5260;

    // 0x14258b9f8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4042;

    // 0x14258b9fc: mov rsi, rdi
    rsi = v6695;

    // 0x14258b9ff: shr rsi, cl
    rsi = t155;

    // 0x14258ba02: add r13, rdx
    r13 = v6649;

    // 0x14258ba05: sub rsi, r13
    rsi = t156;

    // 0x14258ba0d: add r13, rsi
    r13 = v6706;

    // 0x14258ba10: add rsi, rdx
    rsi = v6674;

    // 0x14258ba13: sub r12, rsi
    r12 = v6664;

    // 0x14258ba16: sub rax, r13
    rax = t157;

    // 0x14258ba1e: lea r11, [rax + r13]
    r11 = v6726;

    // 0x14258ba22: neg r13
    r13 = t158;

    // 0x14258ba25: sub r13, rax
    r13 = v6764;

    // 0x14258ba28: sub r12, rax
    r12 = v6742;

    // 0x14258ba2b: add r10, r13
    r10 = t159;

    // 0x14258ba33: add r11, r10
    r11 = v6762;

    // 0x14258ba36: sub r12, r10
    r12 = v6780;

    // 0x14258ba39: mov rax, r12
    rax = v6808;

    // 0x14258ba44: add r11, rax
    r11 = v6800;

    // 0x14258ba47: mov rdx, rdi
    rdx = v6695;

    // 0x14258ba4a: mov eax, edx
    rax = t160;

    // 0x14258ba4c: and eax, 0x339f95
    rax = t161;

    // 0x14258ba51: add eax, eax
    rax = t162;

    // 0x14258ba58: add edi, ecx
    rdi = t163;

    // 0x14258ba5f: and edi, esi
    rdi = t164;

    // 0x14258ba61: neg eax
    rax = t165;

    // 0x14258ba63: lea r15d, [rdx + rax]
    r15 = t166;

    // 0x14258ba67: add r15d, 0x739f95
    r15 = t167;

    // 0x14258ba6e: and r15d, esi
    r15 = t168;

    // 0x14258ba71: mov rax, rdx
    rax = v6841;

    // 0x14258ba74: shr rax, 0x17
    rax = t169;

    // 0x14258ba78: mov r14, rdx
    r14 = v6841;

    // 0x14258ba7b: shr r14, 0x16
    r14 = t170;

    // 0x14258ba7f: and r14d, 0x7e92eb
    r14 = t171;

    // 0x14258ba8a: setb sil
    rsi = t172;

    // 0x14258ba93: seta bl
    rbx = t173;

    // 0x14258ba96: add eax, esi
    rax = t174;

    // 0x14258ba9d: add ecx, eax
    rcx = t175;

    // 0x14258ba9f: mov edi, ecx
    rdi = t175;

    // 0x14258baa1: sub ecx, r14d
    rcx = t176;

    // 0x14258baa4: sub ecx, ebx
    rcx = t177;

    // 0x14258baa6: mov r9d, ecx
    r9 = t177;

    // 0x14258baa9: shl rcx, 0x17
    rcx = t178;

    // 0x14258baad: or r15, rcx
    r15 = t179;

    // 0x14258bab5: and edi, ecx
    rdi = t180;

    // 0x14258bab7: and r9d, ecx
    r9 = t181;

    // 0x14258baba: mov r8, rdx
    r8 = v6841;

    // 0x14258babd: shr r8, 0x2e
    r8 = t182;

    // 0x14258bac1: shr rdx, 0x2d
    rdx = t183;

    // 0x14258bac5: and edx, 0x3a60c
    rdx = t184;

    // 0x14258bad2: sete cl
    rcx = t185;

    // 0x14258bad5: and ecx, esi
    rcx = t186;

    // 0x14258bae0: setb al
    rax = t187;

    // 0x14258bae3: or eax, ecx
    rax = t188;

    // 0x14258bae5: add r14d, ebx
    r14 = t189;

    // 0x14258bae8: neg r14d
    r14 = t190;

    // 0x14258baf4: sete cl
    rcx = t191;

    // 0x14258baf7: and ecx, ebx
    rcx = t192;

    // 0x14258bafe: seta sil
    rsi = t193;

    // 0x14258bb02: or esi, ecx
    rsi = t194;

    // 0x14258bb04: or esi, edx
    rsi = t195;

    // 0x14258bb06: add eax, r8d
    rax = t196;

    // 0x14258bb09: sub eax, esi
    rax = t197;

    // 0x14258bb0b: sub r13, r10
    r13 = v6772;

    // 0x14258bb18: and r15, rcx
    r15 = t198;

    // 0x14258bb1b: add r13, r15
    r13 = t199;

    // 0x14258bb1e: add eax, 0x1d306
    rax = t200;

    // 0x14258bb23: shl rax, 0x2e
    rax = t201;

    // 0x14258bb27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6818;

    // 0x14258bb2b: sub r13, rcx
    r13 = v7232;

    // 0x14258bb2e: add r13, rax
    r13 = t202;

    // 0x14258bb31: sub r12, rcx
    r12 = v6808;

    // 0x14258bb34: mov r10, qword ptr [rbp - 0x98]
    r10 = v6462;

    // 0x14258bb3f: add r11, r13
    r11 = v6833;

    // 0x14258bb42: sub r12, r13
    r12 = v7274;

    // 0x14258bb45: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6497;

    // 0x14258bb4d: add r12, r11
    r12 = v7288;

    // 0x14258bb54: mov rax, qword ptr [rbp - 0xa8]
    rax = v4503;

    // 0x14258bb5b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3077;

    // 0x14258bb62: sub rax, rsi
    rax = t203;

    // 0x14258bb74: imul rcx, rsi
    rcx = t204;

    // 0x14258bb78: sub rcx, rax
    rcx = v7347;

    // 0x14258bb7b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5600;

    // 0x14258bb83: add rcx, rax
    rcx = v7341;

    // 0x14258bb86: lea rax, [rcx + rsi]
    rax = v7331;

    // 0x14258bb8d: mov rdx, rcx
    rdx = v7375;

    // 0x14258bb90: sub rdx, rsi
    rdx = t205;

    // 0x14258bba4: add rsi, qword ptr [rbp - 0xf8]
    rsi = t206;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    rdi = t207;

    // 0x14258bbae: add rdi, rdx
    rdi = t208;

    // 0x14258bbb1: add rsi, rdx
    rsi = t209;

    // 0x14258bbb4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6009;

    // 0x14258bbbc: add rax, rdi
    rax = v7373;

    // 0x14258bbbf: sub rcx, rdi
    rcx = v7375;

    // 0x14258bbc2: sub rsi, rdi
    rsi = v7421;

    // 0x14258bbc5: mov rdx, rcx
    rdx = v7443;

    // 0x14258bbc8: mov r8, qword ptr [rbp - 0x38]
    r8 = v6082;

    // 0x14258bbd0: sub rsi, rdx
    rsi = v7451;

    // 0x14258bbdd: add rdi, rsi
    rdi = t210;

    // 0x14258bbe0: add rax, rdx
    rax = v7435;

    // 0x14258bbe3: sub rcx, rdx
    rcx = v7443;

    // 0x14258bbea: add rax, rdi
    rax = v7485;

    // 0x14258bbed: sub rcx, rdi
    rcx = v7493;

    // 0x14258bbf0: mov rdi, rbx
    rdi = v7304;

    // 0x14258bbf7: add rcx, rax
    rcx = v7505;

    // 0x14258bbfa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5520;

    // 0x14258bc01: or rdx, qword ptr [rbp - 0xd0]
    rdx = t211;

    // 0x14258bc0b: mov al, byte ptr [rbp - 1]
    rax = t212;

    // 0x14258bc0e: or al, bl
    rax = t213;

    // 0x14258bc1a: or rdx, qword ptr [rbp - 0xd8]
    rdx = t214;

    // 0x14258bc21: setne dl
    rdx = t215;

    // 0x14258bc24: or dl, bl
    rdx = t216;

    // 0x14258bc26: and al, dl
    rax = t217;

    // 0x14258bc28: movzx eax, al
    rax = t218;

    // 0x14258bc2b: or rdi, r10
    rdi = v7282;

    // 0x14258bc2e: mov r14, rdi
    r14 = v7593;

    // 0x14258bc31: or r14, r8
    r14 = v7461;

    // 0x14258bc34: mov rsi, r14
    rsi = v7602;

    // 0x14258bc37: or rsi, r12
    rsi = v7429;

    // 0x14258bc3a: or rax, rsi
    rax = v7591;

    // 0x14258bc47: imul rdx, qword ptr [rbp - 0x50]
    rdx = t219;

    // 0x14258bc4c: imul rdx, rax
    rdx = t220;

    // 0x14258bc50: add rdx, qword ptr [rbp - 0xe0]
    rdx = t221;

    // 0x14258bc5b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2792;

    // 0x14258bc62: mov r13, rbx
    r13 = v7654;

    // 0x14258bc65: mov rax, qword ptr [rbp - 0x100]
    rax = v3589;

    // 0x14258bc6c: sub r13, rax
    r13 = t222;

    // 0x14258bc6f: or rsi, r15
    rsi = v7559;

    // 0x14258bc72: mov rdx, r9
    rdx = v7359;

    // 0x14258bc75: or rsi, r9
    rsi = v7668;

    // 0x14258bc78: imul r13, rsi
    r13 = v7660;

    // 0x14258bc7c: add r13, rax
    r13 = t223;

    // 0x14258bc7f: mov r10, qword ptr [rbp - 0x58]
    r10 = v4042;

    // 0x14258bc83: mov rax, r10
    rax = v7696;

    // 0x14258bc86: shr rax, 0x29
    rax = t224;

    // 0x14258bc8a: mov r8d, eax
    r8 = t225;

    // 0x14258bc8d: or r8d, 0x7f
    r8 = t226;

    // 0x14258bc91: neg r8d
    r8 = t227;

    // 0x14258bc94: add eax, r8d
    rax = t228;

    // 0x14258bc97: add eax, 0x7f
    rax = t229;

    // 0x14258bc9a: shl rax, 0x29
    rax = t230;

    // 0x14258bca8: and r8, r10
    r8 = t231;

    // 0x14258bcab: or r8, rax
    r8 = t232;

    // 0x14258bcae: mov r11, qword ptr [rbp - 0x88]
    r11 = v3131;

    // 0x14258bcb5: sub r11, r8
    r11 = t233;

    // 0x14258bcb8: mov r9, r8
    r9 = v7761;

    // 0x14258bcbb: or r15, rdx
    r15 = v7559;

    // 0x14258bcbe: mov rax, r11
    rax = v7770;

    // 0x14258bcc1: imul rax, r15
    rax = v7787;

    // 0x14258bcc5: mov r8, rbx
    r8 = v7654;

    // 0x14258bcc8: sub r8, r9
    r8 = t234;

    // 0x14258bccb: add r9, rax
    r9 = t235;

    // 0x14258bcce: sub r8, rax
    r8 = t236;

    // 0x14258bcd1: sub r11, rax
    r11 = t237;

    // 0x14258bcd8: add r9, r8
    r9 = v7803;

    // 0x14258bcdb: mov rax, r11
    rax = v7819;

    // 0x14258bcde: sub rax, r8
    rax = v7839;

    // 0x14258bce5: add rax, r9
    rax = v7831;

    // 0x14258bcef: mov rax, qword ptr [rbp - 0x60]
    rax = v3144;

    // 0x14258bcf3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3185;

    // 0x14258bcf7: sub rax, r9
    rax = v7872;

    // 0x14258bcfe: mov r8, qword ptr [rbp - 0x120]
    r8 = v3289;

    // 0x14258bd05: sub r8, r9
    r8 = v7888;

    // 0x14258bd08: sub r8, r15
    r8 = v7890;

    // 0x14258bd0f: add r8, r15
    r8 = v7884;

    // 0x14258bd12: add r9, r8
    r9 = v7910;

    // 0x14258bd15: sub rax, r8
    rax = v7876;

    // 0x14258bd18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6082;

    // 0x14258bd20: add r9, rax
    r9 = v7936;

    // 0x14258bd23: add rax, r8
    rax = v7910;

    // 0x14258bd2d: add rax, r9
    rax = v7940;

    // 0x14258bd34: mov rax, qword ptr [rbp - 0xb0]
    rax = v3157;

    // 0x14258bd3b: sub r10, rax
    r10 = t238;

    // 0x14258bd42: add r10, rax
    r10 = v7987;

    // 0x14258bd49: mov rax, qword ptr [rbp - 0x68]
    rax = v3170;

    // 0x14258bd4d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4027;

    // 0x14258bd54: sub rax, rdi
    rax = t239;

    // 0x14258bd57: imul rax, rsi
    rax = v8024;

    // 0x14258bd5b: add rax, rdi
    rax = t240;

    // 0x14258bd6c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3172;

    // 0x14258bd73: imul rax, rsi
    rax = t241;

    // 0x14258bd77: mov r15, qword ptr [rbp - 0x50]
    r15 = v3103;

    // 0x14258bd7b: sub rsi, r15
    rsi = t242;

    // 0x14258bd7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5260;

    // 0x14258bd86: add r15, rdi
    r15 = v8063;

    // 0x14258bd89: mov r8, qword ptr [rbp - 0x108]
    r8 = v4067;

    // 0x14258bd90: sub r8, r15
    r8 = t243;

    // 0x14258bd98: add r15, r8
    r15 = v8079;

    // 0x14258bd9b: add r8, rdi
    r8 = v8075;

    // 0x14258bd9e: sub rsi, r8
    rsi = v8065;

    // 0x14258bda1: sub rax, r15
    rax = t244;

    // 0x14258bda9: lea rdi, [r15 + rax]
    rdi = v8101;

    // 0x14258bdad: neg r15
    r15 = t245;

    // 0x14258bdb0: sub r15, rax
    r15 = v8139;

    // 0x14258bdb3: sub rsi, rax
    rsi = v8117;

    // 0x14258bdb6: mov r11, rbx
    r11 = v7654;

    // 0x14258bdb9: add r11, r15
    r11 = t246;

    // 0x14258bdc0: add rdi, r11
    rdi = v8137;

    // 0x14258bdc3: sub rsi, r11
    rsi = v8155;

    // 0x14258bdc6: mov r14, rsi
    r14 = v8185;

    // 0x14258bdcd: add rdi, r14
    rdi = v8177;

    // 0x14258bdd6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4503;

    // 0x14258bddd: lea eax, [rdx + r9]
    rax = t247;

    // 0x14258bde7: and eax, r12d
    rax = t248;

    // 0x14258bdea: mov r8, rdx
    r8 = v8209;

    // 0x14258bded: shr r8, 0x17
    r8 = t249;

    // 0x14258bdf6: setb bl
    rbx = t250;

    // 0x14258bdf9: add r8d, ebx
    r8 = t251;

    // 0x14258be02: lea r10d, [r8 + r9]
    r10 = t252;

    // 0x14258be06: and r12d, r10d
    r12 = t253;

    // 0x14258be09: shl r10, 0x17
    r10 = t254;

    // 0x14258be0d: or rax, r10
    rax = t255;

    // 0x14258be10: shr rdx, 0x2e
    rdx = t256;

    // 0x14258be1a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6581;

    // 0x14258be1e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x14258be29: mov r9, qword ptr [rbp - 0x28]
    r9 = v7310;

    // 0x14258be37: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7635;

    // 0x14258be48: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7853;

    // 0x14258be57: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7968;

    // 0x14258be63: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8001;

    // 0x14258be6f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8036;

    // 0x14258be7b: setb r10b
    r10 = t257;

    // 0x14258be88: sete cl
    rcx = t258;

    // 0x14258be8b: and ecx, ebx
    rcx = t259;

    // 0x14258be8d: or ecx, r10d
    rcx = t260;

    // 0x14258be90: add ecx, edx
    rcx = t261;

    // 0x14258be92: add ecx, 0x319bd
    rcx = t262;

    // 0x14258bea2: and rax, rdx
    rax = t263;

    // 0x14258bea5: mov rdx, r15
    rdx = v8147;

    // 0x14258bea8: sub rdx, r11
    rdx = v8484;

    // 0x14258beab: add rdx, rax
    rdx = t264;

    // 0x14258beae: shl rcx, 0x2e
    rcx = t265;

    // 0x14258beb2: sub rdx, r14
    rdx = v8494;

    // 0x14258beb5: add rdx, rcx
    rdx = t266;

    // 0x14258beb8: sub rsi, r14
    rsi = v8185;

    // 0x14258bebb: mov r10, qword ptr [rbp - 0x98]
    r10 = v6462;

    // 0x14258bec6: add rdi, rdx
    rdi = v8199;

    // 0x14258bec9: sub rsi, rdx
    rsi = v8525;

    // 0x14258becc: mov r11, qword ptr [rbp - 0x48]
    r11 = v6497;

    // 0x14258bed4: add rsi, rdi
    rsi = v8539;

    // 0x14258bee9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6100;

    // 0x14258befa: mov rdx, rcx
    rdx = v8592;

    // 0x14258bf0e: add rcx, rax
    rcx = v8604;

    // 0x14258bf23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5260;

    // 0x14258bf43: add rcx, rdx
    rcx = v8649;

    // 0x14258bf4b: sub rdx, rcx
    rdx = v8645;

    // 0x14258bf58: add rsi, rdx
    rsi = v8671;

    // 0x14258bf60: sub rdx, rsi
    rdx = v8663;

    // 0x14258bf6d: add rdi, rdx
    rdi = v8693;

    // 0x14258bf75: sub rdx, rdi
    rdx = v8685;

    // 0x14258bf82: add r8, rdx
    r8 = v8715;

    // 0x14258bf8a: sub rdx, r8
    rdx = v8707;

    // 0x14258bf97: add r9, rdx
    r9 = v8737;

    // 0x14258bf9e: sub rdx, r9
    rdx = v8729;

    // 0x14258bfab: add r10, rdx
    r10 = v8759;

    // 0x14258bfb2: add rax, qword ptr [rbp - 0x90]
    rax = v3118;

    // 0x14258bfb9: add rax, rcx
    rax = v8773;

    // 0x14258bfbc: add rax, rsi
    rax = v8781;

    // 0x14258bfbf: add rax, rdi
    rax = v8789;

    // 0x14258bfc2: add rax, r8
    rax = v8797;

    // 0x14258bfc5: add rax, r9
    rax = v8805;

    // 0x14258bfc8: add rax, r10
    rax = v8813;

    // 0x14258bfe3: pop rbp
    rbp = v2057;

    // 0x1404019cf: mov rsp, r12
    rsp = v8310;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8323;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7527;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8347;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7688;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8371;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8384;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8397;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8410;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8561;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8873;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8873;

    // 0x140016112: imul r9, r8
    r9 = t267;

    // 0x140016116: mov r10, r9
    r10 = v8989;

    // 0x140016119: shr r10, 0x20
    r10 = t268;

    // 0x14001611d: mov rcx, r9
    rcx = v8989;

    // 0x140016120: shr rcx, 0x3c
    rcx = t269;

    // 0x140016124: shr r10, cl
    r10 = t270;

    // 0x140016127: xor r10, r9
    r10 = t271;

    // 0x14001612a: imul r10, r8
    r10 = t272;

    // 0x14001612e: xor r10, rax
    r10 = t273;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t274;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t275;

    // 0x140016155: xor rcx, rax
    rcx = t276;

    // 0x140016158: xor rcx, rdx
    rcx = t277;

    // 0x140016165: imul rax, r10
    rax = t278;

    // 0x140016170: sub rdx, rax
    rdx = t279;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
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
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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

    // 0x1403e1c95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14102f25c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14102f26d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14258ad2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14258ad41: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t364;
    *(uint8_t*)0x7fff001fed96 = t365;
    *(uint8_t*)0x7fff001fed95 = t366;
    *(uint8_t*)0x7fff001fed94 = t367;
    *(uint8_t*)0x7fff001fed93 = t368;
    *(uint8_t*)0x7fff001fed92 = t369;
    *(uint8_t*)0x7fff001fed91 = t370;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14258ad5d: cmp rax, 0x20
    *(bytes<0>*)<sym> = t371;

    // 0x14258ad61: adc ecx, 0
    *(bytes<0>*)<sym> = t372;

    // 0x14258ad7d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd299492cc97a5dc3;

    // 0x14258ad90: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd299492cc97a5dc4;

    // 0x14258ada4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xebcdb406ef869c7c;

    // 0x14258adab: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x14258adb9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xebcdb406ef869c7b;

    // 0x14258addf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x87bfd772bcba9a3c;

    // 0x14258ae24: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14258ae2f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0x3a;
    *(uint8_t*)0x7fff001fed7d = 0xb3;
    *(uint8_t*)0x7fff001fed7c = 0x1c;
    *(uint8_t*)0x7fff001fed7b = 0xe6;
    *(uint8_t*)0x7fff001fed7a = 0x4b;
    *(uint8_t*)0x7fff001fed79 = 0xf3;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x14258ae3b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x14258ae44: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t380;
    *(uint8_t*)0x7fff001fed1e = t381;
    *(uint8_t*)0x7fff001fed1d = t382;
    *(uint8_t*)0x7fff001fed1c = t383;
    *(uint8_t*)0x7fff001fed1b = t384;
    *(uint8_t*)0x7fff001fed1a = t385;
    *(uint8_t*)0x7fff001fed19 = t386;
    *(uint64_t*)0x7fff001fed18 = v3077;

    // 0x14258ae50: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x14258ae59: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v3103;

    // 0x14258ae6d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3118;

    // 0x14258ae7c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t394;
    *(uint8_t*)0x7fff001fedae = t395;
    *(uint8_t*)0x7fff001fedad = t396;
    *(uint8_t*)0x7fff001fedac = t397;
    *(uint8_t*)0x7fff001fedab = t398;
    *(uint8_t*)0x7fff001fedaa = t399;
    *(uint8_t*)0x7fff001feda9 = t400;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x14258ae8b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x14258ae97: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t401;
    *(uint8_t*)0x7fff001fed86 = t402;
    *(uint8_t*)0x7fff001fed85 = t403;
    *(uint8_t*)0x7fff001fed84 = t404;
    *(uint8_t*)0x7fff001fed83 = t405;
    *(uint8_t*)0x7fff001fed82 = t406;
    *(uint8_t*)0x7fff001fed81 = t407;
    *(uint64_t*)0x7fff001fed80 = v3157;

    // 0x14258aeae: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v3172;

    // 0x14258aef3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3200;

    // 0x14258af17: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t415;
    *(uint8_t*)0x7fff001fed16 = t416;
    *(uint8_t*)0x7fff001fed15 = t417;
    *(uint8_t*)0x7fff001fed14 = t418;
    *(uint8_t*)0x7fff001fed13 = t419;
    *(uint8_t*)0x7fff001fed12 = t420;
    *(uint8_t*)0x7fff001fed11 = t421;
    *(uint64_t*)0x7fff001fed10 = v3289;

    // 0x14258af28: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fee17 = t415;
    *(uint8_t*)0x7fff001fee16 = t416;
    *(uint8_t*)0x7fff001fee15 = t417;
    *(uint8_t*)0x7fff001fee14 = t418;
    *(uint8_t*)0x7fff001fee13 = t419;
    *(uint8_t*)0x7fff001fee12 = t420;
    *(uint8_t*)0x7fff001fee11 = t421;
    *(uint64_t*)0x7fff001fee10 = v3289;

    // 0x14258af3f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v3332;

    // 0x14258af7a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x14258af8e: mov edi, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x14258af94: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t430;
    *(uint8_t*)0x7fff001fedce = t431;
    *(uint8_t*)0x7fff001fedcd = t432;
    *(uint8_t*)0x7fff001fedcc = t433;
    *(uint8_t*)0x7fff001fedcb = t434;
    *(uint8_t*)0x7fff001fedca = t435;
    *(uint8_t*)0x7fff001fedc9 = t436;
    *(uint64_t*)0x7fff001fedc8 = v3170;

    // 0x14258af98: sub edi, esi
    *(bytes<0>*)<sym> = t437;

    // 0x14258af9a: add edi, 0xddfb6189
    *(bytes<0>*)<sym> = t438;

    // 0x14258afbe: mov dword ptr [rax + rdi], esi
    *(uint32_t*)0x7fff001fee10 = 0xc932bc78;

    // 0x14258afc1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x14258afe7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b030: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t439;
    *(uint8_t*)0x7fff001fed3e = t440;
    *(uint8_t*)0x7fff001fed3d = t441;
    *(uint8_t*)0x7fff001fed3c = t442;
    *(uint8_t*)0x7fff001fed3b = t443;
    *(uint8_t*)0x7fff001fed3a = t444;
    *(uint8_t*)0x7fff001fed39 = t445;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x14258b08e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x43;
    *(uint8_t*)0x7fff001fed36 = 0xf7;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x79;
    *(uint8_t*)0x7fff001fed33 = 0xa2;
    *(uint8_t*)0x7fff001fed32 = 0x67;
    *(uint8_t*)0x7fff001fed31 = 0x94;
    *(uint64_t*)0x7fff001fed30 = v3589;

    // 0x14258b0cb: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t446;

    // 0x14258b0d3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v3845;

    // 0x14258b11c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x88;

    // 0x14258b137: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b13e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xc9;
    *(uint8_t*)0x7fff001fed22 = 0x32;
    *(uint8_t*)0x7fff001fed21 = 0xbc;
    *(uint64_t*)0x7fff001fed20 = v4027;

    // 0x14258b153: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = v3311;
    *(uint8_t*)0x7fff001fedde = v3312;
    *(uint8_t*)0x7fff001feddd = v3313;
    *(uint8_t*)0x7fff001feddc = v3314;
    *(uint8_t*)0x7fff001feddb = v3527;
    *(uint8_t*)0x7fff001fedda = v3528;
    *(uint8_t*)0x7fff001fedd9 = v3529;
    *(uint64_t*)0x7fff001fedd8 = v4042;

    // 0x14258b1a2: mov r8d, edx
    *(bytes<0>*)<sym> = t454;

    // 0x14258b1ab: and r8d, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x14258b1ae: lea edi, [rdx + 0x1bb53c]
    *(bytes<0>*)<sym> = t456;

    // 0x14258b1b4: and edi, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x14258b1c0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = v3311;
    *(uint8_t*)0x7fff001fed2e = v3312;
    *(uint8_t*)0x7fff001fed2d = v3313;
    *(uint8_t*)0x7fff001fed2c = v3314;
    *(uint8_t*)0x7fff001fed2b = v3527;
    *(uint8_t*)0x7fff001fed2a = v3528;
    *(uint8_t*)0x7fff001fed29 = v3529;
    *(uint64_t*)0x7fff001fed28 = v4067;

    // 0x14258b1cb: mov r11d, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14258b1ce: and r11d, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x14258b1d1: cmp edi, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x14258b1d4: adc r9d, 0x21f588
    *(bytes<0>*)<sym> = t461;

    // 0x14258b1e5: and r8d, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x14258b1ef: cmp r8d, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x14258b1f2: adc r9d, 0x133ff
    *(bytes<0>*)<sym> = t464;

    // 0x14258b20a: mov qword ptr [rax + r8], rdi
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v4272;

    // 0x14258b255: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b26b: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b2a1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t472;
    *(uint8_t*)0x7fff001fed8e = t473;
    *(uint8_t*)0x7fff001fed8d = t474;
    *(uint8_t*)0x7fff001fed8c = t475;
    *(uint8_t*)0x7fff001fed8b = t476;
    *(uint8_t*)0x7fff001fed8a = t477;
    *(uint8_t*)0x7fff001fed89 = t478;
    *(uint64_t*)0x7fff001fed88 = v4503;

    // 0x14258b3db: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4839;

    // 0x14258b50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3905b04bb394532d;

    // 0x14258b550: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5260;

    // 0x14258b59a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t479;
    *(uint8_t*)0x7fff001fed5e = t480;
    *(uint8_t*)0x7fff001fed5d = t481;
    *(uint8_t*)0x7fff001fed5c = t482;
    *(uint8_t*)0x7fff001fed5b = t483;
    *(uint8_t*)0x7fff001fed5a = t484;
    *(uint8_t*)0x7fff001fed59 = t485;
    *(uint64_t*)0x7fff001fed58 = v5351;

    // 0x14258b5dd: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t486;
    *(uint8_t*)0x7fff001fed56 = t487;
    *(uint8_t*)0x7fff001fed55 = t488;
    *(uint8_t*)0x7fff001fed54 = t489;
    *(uint8_t*)0x7fff001fed53 = t490;
    *(uint8_t*)0x7fff001fed52 = t491;
    *(uint8_t*)0x7fff001fed51 = t492;
    *(uint64_t*)0x7fff001fed50 = v5222;

    // 0x14258b609: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t493;
    *(uint8_t*)0x7fff001fed66 = t494;
    *(uint8_t*)0x7fff001fed65 = t495;
    *(uint8_t*)0x7fff001fed64 = t496;
    *(uint8_t*)0x7fff001fed63 = t497;
    *(uint8_t*)0x7fff001fed62 = t498;
    *(uint8_t*)0x7fff001fed61 = t499;
    *(uint64_t*)0x7fff001fed60 = v5482;

    // 0x14258b62a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v5520;

    // 0x14258b64e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5565;

    // 0x14258b669: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x14258b7a3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x30;

    // 0x14258b7bd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6009;

    // 0x14258b801: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x99;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0x99;
    *(uint8_t*)0x7fff001fed4c = 0x5c;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v6100;

    // 0x14258b919: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6082;

    // 0x14258b938: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6462;

    // 0x14258b954: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6497;

    // 0x14258b98c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x8e;
    *(uint8_t*)0x7fff001fee06 = 0x2b;
    *(uint8_t*)0x7fff001fee05 = 0x5c;
    *(uint8_t*)0x7fff001fee04 = 0x45;
    *(uint8_t*)0x7fff001fee03 = 0x9;
    *(uint8_t*)0x7fff001fee02 = 0x8e;
    *(uint8_t*)0x7fff001fee01 = 0x35;
    *(uint64_t*)0x7fff001fee00 = v6581;

    // 0x14258b99a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x3c;
    *(uint8_t*)0x7fff001fed76 = 0xb0;
    *(uint8_t*)0x7fff001fed75 = 0x6;
    *(uint8_t*)0x7fff001fed74 = 0x74;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0xfa;
    *(uint64_t*)0x7fff001fed70 = v2840;

    // 0x14258ba40: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6818;

    // 0x14258ba4a: mov eax, edx
    *(bytes<0>*)<sym> = t507;

    // 0x14258ba4c: and eax, 0x339f95
    *(bytes<0>*)<sym> = t508;

    // 0x14258ba51: add eax, eax
    *(bytes<0>*)<sym> = t509;

    // 0x14258ba58: add edi, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x14258ba5f: and edi, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14258ba61: neg eax
    *(bytes<0>*)<sym> = t512;

    // 0x14258ba63: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t513;

    // 0x14258ba67: add r15d, 0x739f95
    *(bytes<0>*)<sym> = t514;

    // 0x14258ba6e: and r15d, esi
    *(bytes<0>*)<sym> = t515;

    // 0x14258ba7f: and r14d, 0x7e92eb
    *(bytes<0>*)<sym> = t516;

    // 0x14258ba88: cmp edi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x14258ba90: cmp r15d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14258ba96: add eax, esi
    *(bytes<0>*)<sym> = t519;

    // 0x14258ba9d: add ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x14258baa1: sub ecx, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x14258baa4: sub ecx, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x14258bab5: and edi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x14258bab7: and r9d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x14258bac5: and edx, 0x3a60c
    *(bytes<0>*)<sym> = t525;

    // 0x14258bacd: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t526;

    // 0x14258bad5: and ecx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x14258bade: cmp edi, esi
    *(bytes<0>*)<sym> = t528;

    // 0x14258bae3: or eax, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14258bae5: add r14d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x14258bae8: neg r14d
    *(bytes<0>*)<sym> = t531;

    // 0x14258baed: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = t532;

    // 0x14258baf7: and ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x14258bafb: cmp r9d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x14258bb02: or esi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x14258bb04: or esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x14258bb06: add eax, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x14258bb09: sub eax, esi
    *(bytes<0>*)<sym> = t538;

    // 0x14258bb1e: add eax, 0x1d306
    *(bytes<0>*)<sym> = t539;

    // 0x14258bb50: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t540;
    *(uint8_t*)0x7fff001fee0e = t541;
    *(uint8_t*)0x7fff001fee0d = t542;
    *(uint8_t*)0x7fff001fee0c = t543;
    *(uint8_t*)0x7fff001fee0b = t544;
    *(uint8_t*)0x7fff001fee0a = t545;
    *(uint8_t*)0x7fff001fee09 = t546;
    *(uint64_t*)0x7fff001fee08 = v7310;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t429;

    // 0x14258bc28: movzx eax, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x14258bc57: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t549;
    *(uint8_t*)0x7fff001fedc6 = t550;
    *(uint8_t*)0x7fff001fedc5 = t551;
    *(uint8_t*)0x7fff001fedc4 = t552;
    *(uint8_t*)0x7fff001fedc3 = t553;
    *(uint8_t*)0x7fff001fedc2 = t554;
    *(uint8_t*)0x7fff001fedc1 = t555;
    *(uint64_t*)0x7fff001fedc0 = v7635;

    // 0x14258bc8a: mov r8d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x14258bc8d: or r8d, 0x7f
    *(bytes<0>*)<sym> = t557;

    // 0x14258bc91: neg r8d
    *(bytes<0>*)<sym> = t558;

    // 0x14258bc94: add eax, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x14258bc97: add eax, 0x7f
    *(bytes<0>*)<sym> = t560;

    // 0x14258bce8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t561;
    *(uint8_t*)0x7fff001fedae = t562;
    *(uint8_t*)0x7fff001fedad = t563;
    *(uint8_t*)0x7fff001fedac = t564;
    *(uint8_t*)0x7fff001fedab = t565;
    *(uint8_t*)0x7fff001fedaa = t566;
    *(uint8_t*)0x7fff001feda9 = t567;
    *(uint64_t*)0x7fff001feda8 = v7853;

    // 0x14258bd30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7968;

    // 0x14258bd45: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t568;
    *(uint8_t*)0x7fff001fedde = t569;
    *(uint8_t*)0x7fff001feddd = t570;
    *(uint8_t*)0x7fff001feddc = t571;
    *(uint8_t*)0x7fff001feddb = t572;
    *(uint8_t*)0x7fff001fedda = t573;
    *(uint8_t*)0x7fff001fedd9 = t574;
    *(uint64_t*)0x7fff001fedd8 = v8001;

    // 0x14258bd5e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t575;
    *(uint8_t*)0x7fff001fedce = t576;
    *(uint8_t*)0x7fff001fedcd = t577;
    *(uint8_t*)0x7fff001fedcc = t578;
    *(uint8_t*)0x7fff001fedcb = t579;
    *(uint8_t*)0x7fff001fedca = t580;
    *(uint8_t*)0x7fff001fedc9 = t581;
    *(uint64_t*)0x7fff001fedc8 = v8036;

    // 0x14258bddd: lea eax, [rdx + r9]
    *(bytes<0>*)<sym> = t582;

    // 0x14258bde7: and eax, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x14258bdf3: cmp eax, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x14258bdf9: add r8d, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x14258be02: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t586;

    // 0x14258be06: and r12d, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x14258be17: cmp r12d, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x14258be25: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x8e;
    *(uint8_t*)0x7fff001fee46 = 0x2b;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x45;
    *(uint8_t*)0x7fff001fee43 = 0x9;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v8308;

    // 0x14258be2d: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v8323;

    // 0x14258be32: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v7527;

    // 0x14258be3b: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v8347;

    // 0x14258be40: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v7688;

    // 0x14258be4f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t617;
    *(uint8_t*)0x7fff001fef2e = t618;
    *(uint8_t*)0x7fff001fef2d = t619;
    *(uint8_t*)0x7fff001fef2c = t620;
    *(uint8_t*)0x7fff001fef2b = t621;
    *(uint8_t*)0x7fff001fef2a = t622;
    *(uint8_t*)0x7fff001fef29 = t623;
    *(uint64_t*)0x7fff001fef28 = v8371;

    // 0x14258be5b: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8384;

    // 0x14258be67: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t624;
    *(uint8_t*)0x7fff001fef46 = t625;
    *(uint8_t*)0x7fff001fef45 = t626;
    *(uint8_t*)0x7fff001fef44 = t627;
    *(uint8_t*)0x7fff001fef43 = t628;
    *(uint8_t*)0x7fff001fef42 = t629;
    *(uint8_t*)0x7fff001fef41 = t630;
    *(uint64_t*)0x7fff001fef40 = v8397;

    // 0x14258be73: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t631;
    *(uint8_t*)0x7fff001fef9e = t632;
    *(uint8_t*)0x7fff001fef9d = t633;
    *(uint8_t*)0x7fff001fef9c = t634;
    *(uint8_t*)0x7fff001fef9b = t635;
    *(uint8_t*)0x7fff001fef9a = t636;
    *(uint8_t*)0x7fff001fef99 = t637;
    *(uint64_t*)0x7fff001fef98 = v8410;

    // 0x14258be81: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t638;

    // 0x14258be8b: and ecx, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x14258be8d: or ecx, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x14258be90: add ecx, edx
    *(bytes<0>*)<sym> = t641;

    // 0x14258be92: add ecx, 0x319bd
    *(bytes<0>*)<sym> = t642;

    // 0x14258bed7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v8561;

    // 0x14258bf11: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4c;
    *(uint8_t*)0x7fff001fefde = 0xca;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0x5d;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0x4b;
    *(uint8_t*)0x7fff001fefd9 = 0x1;
    *(uint64_t*)0x7fff001fefd8 = v8616;

    // 0x1404019d2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1404019d7;

    // 0x1404019df: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1404019e3;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t650;
    *(uint8_t*)0x7fff001feff6 = t651;
    *(uint8_t*)0x7fff001feff5 = t652;
    *(uint8_t*)0x7fff001feff4 = t653;
    *(uint8_t*)0x7fff001feff3 = t654;
    *(uint8_t*)0x7fff001feff2 = t655;
    *(uint8_t*)0x7fff001feff1 = t656;
    *(uint64_t*)0x7fff001feff0 = v8893;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t657;
    *(uint8_t*)0x7fff001fefee = t658;
    *(uint8_t*)0x7fff001fefed = t659;
    *(uint8_t*)0x7fff001fefec = t660;
    *(uint8_t*)0x7fff001fefeb = t661;
    *(uint8_t*)0x7fff001fefea = t662;
    *(uint8_t*)0x7fff001fefe9 = t663;
    *(uint64_t*)0x7fff001fefe8 = v8923;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x86e38add927112a4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t664;
    *(uint8_t*)0x3b575480b706633c = t664;

    // 0x86e38add927112a6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t665;
    *(uint8_t*)0x3b575480b706633c = t665;

    // 0x86e38add927112a8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t666;
    *(uint8_t*)0x3b575480b706633c = t666;

    // 0x86e38add927112aa: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t667;
    *(uint8_t*)0x3b575480b706633c = t667;

    // 0x86e38add927112ac: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t668;
    *(uint8_t*)0x3b575480b706633c = t668;

    // 0x86e38add927112ae: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t669;
    *(uint8_t*)0x3b575480b706633c = t669;

    // 0x86e38add927112b0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t670;
    *(uint8_t*)0x3b575480b706633c = t670;

    // 0x86e38add927112b2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t671;
    *(uint8_t*)0x3b575480b706633c = t671;

    // 0x86e38add927112b4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t672;
    *(uint8_t*)0x3b575480b706633c = t672;

    // 0x86e38add927112b6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t673;
    *(uint8_t*)0x3b575480b706633c = t673;

    // 0x86e38add927112b8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t674;
    *(uint8_t*)0x3b575480b706633c = t674;

    // 0x86e38add927112ba: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t675;
    *(uint8_t*)0x3b575480b706633c = t675;

    // 0x86e38add927112bc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t676;
    *(uint8_t*)0x3b575480b706633c = t676;

    // 0x86e38add927112be: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t677;
    *(uint8_t*)0x3b575480b706633c = t677;

    // 0x86e38add927112c0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t678;
    *(uint8_t*)0x3b575480b706633c = t678;

    // 0x86e38add927112c2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t679;
    *(uint8_t*)0x3b575480b706633c = t679;

    // 0x86e38add927112c4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t680;
    *(uint8_t*)0x3b575480b706633c = t680;

    // 0x86e38add927112c6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t681;
    *(uint8_t*)0x3b575480b706633c = t681;

    // 0x86e38add927112c8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t682;
    *(uint8_t*)0x3b575480b706633c = t682;

    // 0x86e38add927112ca: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t683;
    *(uint8_t*)0x3b575480b706633c = t683;

    // 0x86e38add927112cc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t684;
    *(uint8_t*)0x3b575480b706633c = t684;

    // 0x86e38add927112ce: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t685;
    *(uint8_t*)0x3b575480b706633c = t685;

    // 0x86e38add927112d0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t686;
    *(uint8_t*)0x3b575480b706633c = t686;

    // 0x86e38add927112d2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t687;
    *(uint8_t*)0x3b575480b706633c = t687;

    // 0x86e38add927112d4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t688;
    *(uint8_t*)0x3b575480b706633c = t688;

    // 0x86e38add927112d6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t689;
    *(uint8_t*)0x3b575480b706633c = t689;

    // 0x86e38add927112d8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t690;
    *(uint8_t*)0x3b575480b706633c = t690;

    // 0x86e38add927112da: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t691;
    *(uint8_t*)0x3b575480b706633c = t691;

    // 0x86e38add927112dc: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t692;
    *(uint8_t*)0x3b575480b706633c = t692;

    // 0x86e38add927112de: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t693;
    *(uint8_t*)0x3b575480b706633c = t693;

    // 0x86e38add927112e0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t694;
    *(uint8_t*)0x3b575480b706633c = t694;

    // 0x86e38add927112e2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t695;
    *(uint8_t*)0x3b575480b706633c = t695;

    // 0x86e38add927112e4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t696;
    *(uint8_t*)0x3b575480b706633c = t696;

    // 0x86e38add927112e6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t697;
    *(uint8_t*)0x3b575480b706633c = t697;

    // 0x86e38add927112e8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t698;
    *(uint8_t*)0x3b575480b706633c = t698;

    // 0x86e38add927112ea: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t699;
    *(uint8_t*)0x3b575480b706633c = t699;

    // 0x86e38add927112ec: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t700;
    *(uint8_t*)0x3b575480b706633c = t700;

    // 0x86e38add927112ee: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t701;
    *(uint8_t*)0x3b575480b706633c = t701;

    // 0x86e38add927112f0: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t702;
    *(uint8_t*)0x3b575480b706633c = t702;

    // 0x86e38add927112f2: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t703;
    *(uint8_t*)0x3b575480b706633c = t703;

    // 0x86e38add927112f4: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t704;
    *(uint8_t*)0x3b575480b706633c = t704;

    // 0x86e38add927112f6: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t705;
    *(uint8_t*)0x3b575480b706633c = t705;

    // 0x86e38add927112f8: add byte ptr [rax], al
    *(uint8_t*)0x3b575480b706633c = t706;
    *(uint8_t*)0x3b575480b706633c = t706;
```
