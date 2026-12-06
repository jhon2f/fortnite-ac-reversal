# Devirtualized pseudocode — chain driver_140469911

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140469911` |
| seed | `0xbeda71e8592737ce` |
| insns_emulated | `3869` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd4411ee617acdf8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1082 |
| raw mem_writes | 6985 |
| stmts after lifting | 2921 |
| constant-only writes before fold | 1503 |
| constant-only writes after fold  | 1503 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 956 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xbd4411ee617acdfa
```

## CSE common sub-expressions

```
    t1 = (v3587 >> 0x2a)
    t2 = (v3611 ^ v3609)
    t3 = (v3615 * v3609)
    t4 = (v3626 >> 0x3c)
    t5 = (v3635 >> 0x20)
    t6 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
    t7 = (v3644 ^ v3622)
    t8 = (v3678 * v3609)
    t9 = (v3691 ^ v3689)
   t10 = (v3693 * v3689)
   t11 = (v3704 >> 0x3c)
   t12 = (v3713 >> 0x20)
   t13 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t14 = (v3722 ^ v3700)
   t15 = (v3729 * v3689)
   t16 = (v3736 ^ v3685)
   t17 = (v3749 ^ v3747)
   t18 = (v3762 * v3747)
   t19 = (v3773 >> 0x3c)
   t20 = (v3782 >> 0x20)
   t21 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t22 = (v3798 ^ v3740)
   t23 = (v3791 ^ v3769)
   t24 = (v3807 * v3747)
   t25 = (v3814 ^ v3685)
   t26 = (v3836 ^ v3818)
   t27 = (v4083 - v3600)
   t28 = (v3838 | v3800)
   t29 = concat(0x0, ((v4144 == 1) ? 0x1 : 0x0))
   t30 = (v4150 ^ v4148)
   t31 = (v4152 * v4148)
   t32 = (v4163 >> 0x3c)
   t33 = (v4172 >> 0x20)
   t34 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t35 = (v4181 ^ v4159)
   t36 = (v4188 * v4148)
   t37 = (v4195 ^ v3685)
   t38 = concat(0x0, ((v4214 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4220)
   t40 = (v4979 + v4602)
   t41 = (v4987 - v4964)
   t42 = (v5003 + v4995)
   t43 = (v5253 - v4589)
   t44 = (v5255 - v5235)
   t45 = (v5273 + v5271)
   t46 = (v5275 + v5263)
   t47 = (v5291 * v5293)
   t48 = (v5263 - v5295)
   t49 = (v5299 + v5271)
   t50 = (v5315 + v5307)
   t51 = (v5295 + v5327)
   t52 = (v5307 - v5327)
   t53 = (v5283 - v5331)
   t54 = (v5472 - v5474)
   t55 = (v5646 ^ v5642)
   t56 = (v5648 * v5642)
   t57 = (v5659 >> 0x3c)
   t58 = (v5668 >> 0x20)
   t59 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
   t60 = (v5677 ^ v5655)
   t61 = (v5694 * v5642)
   t62 = (v5701 ^ v3685)
   t63 = (v5752 + v5705)
   t64 = (v5754 * v5293)
   t65 = (v5795 - v5791)
   t66 = (v5805 + v5791)
   t67 = (v5817 - v5809)
   t68 = (v5827 + v5819)
   t69 = (v5853 ^ v5849)
   t70 = (v5855 * v5849)
   t71 = (v5866 >> 0x3c)
   t72 = (v5875 >> 0x20)
   t73 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
   t74 = (v5644 ^ v5891)
   t75 = (v5893 * v5891)
   t76 = (v5904 >> 0x3c)
   t77 = (v5913 >> 0x20)
   t78 = (v5915 >> (zext<64>(extract<7:0>(v5906)) & 0x3f))
   t79 = (v5884 ^ v5862)
   t80 = (v5929 * v5849)
   t81 = (v5922 ^ v5900)
   t82 = (v5940 * v5891)
   t83 = (v5947 ^ v5936)
   t84 = (v5958 ^ v5951)
   t85 = (v5969 ^ v5967)
   t86 = (v5971 * v5967)
   t87 = (v5982 >> 0x3c)
   t88 = (v5991 >> 0x20)
   t89 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
   t90 = (v6000 ^ v5978)
   t91 = (v6007 * v5967)
   t92 = (v6014 ^ v5936)
   t93 = (v6025 ^ v6018)
   t94 = (v6036 ^ v6034)
   t95 = (v6038 * v6034)
   t96 = (v6049 >> 0x3c)
   t97 = (v6058 >> 0x20)
   t98 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t99 = (v6027 | v5960)
  t100 = (v6067 ^ v6045)
  t101 = (v6081 * v6034)
  t102 = (v6088 ^ v5936)
  t103 = (v6099 ^ v6092)
  t104 = (v6157 - v5841)
  t105 = (v6101 | v6074)
  t106 = concat(0x0, ((v6196 == 1) ? 0x1 : 0x0))
  t107 = (v5851 ^ v6202)
  t108 = (v6204 * v6202)
  t109 = (v6215 >> 0x3c)
  t110 = (v6224 >> 0x20)
  t111 = (v6228 >> (zext<64>(extract<7:0>(v6217)) & 0x3f))
  t112 = zext<?>(v6251)
  t113 = (v6235 ^ v6226)
  t114 = (v6272 * v6202)
  t115 = (v6279 ^ v5936)
  t116 = (v6283 - v5841)
  t117 = (v6290 - v6180)
  t118 = (v6310 ^ v6306)
  t119 = (v6312 * v6306)
  t120 = (v6323 >> 0x3c)
  t121 = (v6332 >> 0x20)
  t122 = (v6334 >> (zext<64>(extract<7:0>(v6325)) & 0x3f))
  t123 = (v6348 + v6298)
  t124 = (v6341 ^ v6319)
  t125 = (v6358 * v6306)
  t126 = (v6371 ^ v6369)
  t127 = (v6373 * v6369)
  t128 = (v6384 >> 0x3c)
  t129 = (v6393 >> 0x20)
  t130 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
  t131 = (v6402 ^ v6380)
  t132 = (v6409 * v6369)
  t133 = (v6416 ^ v6365)
  t134 = (v6427 ^ v6420)
  t135 = (v6438 ^ v6436)
  t136 = (v6440 * v6436)
  t137 = (v6451 >> 0x3c)
  t138 = (v6460 >> 0x20)
  t139 = (v6462 >> (zext<64>(extract<7:0>(v6453)) & 0x3f))
  t140 = (v6469 ^ v6447)
  t141 = (v6476 * v6436)
  t142 = (v6483 ^ v6365)
  t143 = (v6496 ^ v6494)
  t144 = (v6498 * v6494)
  t145 = (v6509 >> 0x3c)
  t146 = (v6518 >> 0x20)
  t147 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t148 = (v6534 ^ v6487)
  t149 = (v6536 | v6429)
  t150 = (v6527 ^ v6505)
  t151 = (v6550 * v6494)
  t152 = (v6557 ^ v6365)
  t153 = (v6568 ^ v6561)
  t154 = (v6350 * v6259)
  t155 = (v6180 + v6577)
  t156 = (v6590 + v5841)
  t157 = (v6600 - v6592)
  t158 = (v6570 | v6543)
  t159 = concat(0x0, ((v6639 == 1) ? 0x1 : 0x0))
  t160 = (v6308 ^ v6693)
  t161 = (v6695 * v6693)
  t162 = (v6706 >> 0x3c)
  t163 = (v6715 >> 0x20)
  t164 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t165 = (v6724 ^ v6702)
  t166 = (v6759 * v6693)
  t167 = (v6766 ^ v6365)
  t168 = (v6788 - v5841)
  t169 = (v6790 - v6180)
  t170 = (v6798 - v6577)
  t171 = (v6822 + v6814)
  t172 = (v6592 + v4472)
  t173 = (v6848 + v6840)
  t174 = (v6881 * v4485)
  t175 = (v6883 + v5434)
  t176 = (v6895 + v6897)
  t177 = (v6907 + v6899)
  t178 = (v6909 + v5331)
  t179 = (v6929 - v6947)
  t180 = (v6887 - v6947)
  t181 = (v6937 + v6947)
  t182 = (v7038 - v7020)
  t183 = (v7059 * v7061)
  t184 = (v7020 + v7063)
  t185 = (v7010 ^ v4550)
  t186 = (v7075 - v7067)
  t187 = (v7063 + v7105)
  t188 = (v7051 - v7109)
  t189 = (v7147 & v3587)
  t190 = (v7174 - v7090)
  t191 = (v7181 - v7105)
  t192 = (v7128 - v7222)
  t193 = (v7241 * v7249)
  t194 = (v7266 * v7061)
  t195 = (v7274 + v7270)
  t196 = (v7270 - v7284)
  t197 = (v7307 + v7299)
  t198 = (v7342 + v7334)
  t199 = (v7334 - v7352)
  t200 = (v7375 + v7367)
  t201 = (v7377 * v7249)
  t202 = (v7407 * v7400)
  t203 = (v6970 - v7409)
  t204 = (v7421 + v7409)
  t205 = (v7431 + v7423)
  t206 = (v7539 + v4576)
  t207 = (v7541 + v7521)
  t208 = (v7492 & v7549)
  t209 = (v7577 - v7568)
  t210 = (v7587 | v7268)
  t211 = (v7598 * v7579)
  t212 = (v7568 + v7605)
  t213 = (v7511 ^ v4550)
  t214 = (v7617 - v7609)
  t215 = (v7605 + v7634)
  t216 = (v7579 - v7638)
  t217 = (v7654 * v7575)
  t218 = (v7656 - v7609)
  t219 = (v7609 + v7634)
  t220 = (v7660 - v7634)
  t221 = (v7646 * v7400)
  t222 = (v7668 + v7684)
  t223 = (v7676 - v7684)
  t224 = (v7742 - v7744)
  t225 = (v7783 * v7746)
  t226 = (v7792 + v7744)
  t227 = (v7894 * v7896)
  t228 = (v7904 * v7790)
  t229 = (v7916 - v7912)
  t230 = (v7589 | v7632)
  t231 = (v8077 | v7400)
  t232 = (v8091 * v4576)
  t233 = (v8099 * v8069)
  t234 = (v8093 + v8069)
  t235 = (v8127 | v7763)
  t236 = (v8143 * v8145)
  t237 = (v8134 * v8151)
  t238 = (v8176 - v8180)
  t239 = (v8182 - v8190)
  t240 = (v8202 - v8210)
  t241 = (v8212 - v8220)
  t242 = (v8230 + v8222)
  t243 = (v8242 - v8180)
  t244 = (v8246 - v8190)
  t245 = (v8262 - v8210)
  t246 = (v8270 - v8220)
  t247 = (v8300 + v8292)
  t248 = (v8326 - v8312)
  t249 = (v8344 + v8336)
  t250 = (v7367 - v7385)
  t251 = (v8362 + v8354)
  t252 = (v8384 + v8376)
  t253 = (v8110 - v8106)
  t254 = (v8408 - v8159)
  t255 = (v8447 - v8449)
  t256 = (v8484 - v8486)
  t257 = (v8521 - v8519)
  t258 = (v8106 + v7549)
  t259 = (v8612 + v8610)
  t260 = (v8614 + v7222)
  t261 = (v8622 + v7251)
  t262 = (v8714 * v4221)
  t263 = (v8716 + v3389)
  t264 = (v8720 + v7284)
  t265 = (v8736 + v7352)
  t266 = (v8744 + v7385)
  t267 = (v8776 + v8768)
  t268 = (v8778 + v6862)
  t269 = (v8950 * v8948)
  t270 = (v8956 >> 0x20)
  t271 = (v8965 >> 0x3c)
  t272 = (v8974 >> (zext<64>(extract<7:0>(v8967)) & 0x3f))
  t273 = (v8976 ^ v8952)
  t274 = (v8985 * v8948)
  t275 = (v8992 ^ v8828)
  t276 = (v8983 << 0x2a)
  t277 = (v9003 | v8878)
  t278 = (0xfffffffffffffffe + v9010)
  t279 = (0x2 + v9017)
  t280 = (v8958 >> (zext<64>(extract<7:0>(v8967)) & 0x3f))
  t281 = (v8952 ^ v9030)
  t282 = (v9037 * v8948)
  t283 = (v9044 ^ v8828)
  t284 = (v9027 - v9010)
  t285 = (v9063 * v9048)
  t286 = (v9069 ^ v9065)
  t287 = ((v9080 == 1) ? v9055 : v9071)
  t288 = zext<?>(v9088)
  t289 = zext<?>(v9093)
  t290 = zext<?>(v9101)
  t291 = (v9133 * v9048)
  t292 = (v9139 ^ v8828)
  t293 = (v9141 ^ v9135)
  t294 = zext<?>(v9155)
  t295 = zext<?>(v9160)
  t296 = (v8996 * v9168)
  t297 = (v9174 - v9170)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v3587)
  t383 = extract<55:48>(v3587)
  t384 = extract<47:40>(v3587)
  t385 = extract<39:32>(v3587)
  t386 = extract<31:24>(v3587)
  t387 = extract<23:16>(v3587)
  t388 = extract<15:8>(v3587)
  t389 = extract<63:56>(v3613)
  t390 = extract<55:48>(v3613)
  t391 = extract<47:40>(v3613)
  t392 = extract<39:32>(v3613)
  t393 = extract<31:24>(v3613)
  t394 = extract<23:16>(v3613)
  t395 = extract<15:8>(v3613)
  t396 = extract<63:56>(v3685)
  t397 = extract<55:48>(v3685)
  t398 = extract<47:40>(v3685)
  t399 = extract<39:32>(v3685)
  t400 = extract<31:24>(v3685)
  t401 = extract<23:16>(v3685)
  t402 = extract<15:8>(v3685)
  t403 = extract<63:56>(v3600)
  t404 = extract<55:48>(v3600)
  t405 = extract<47:40>(v3600)
  t406 = extract<39:32>(v3600)
  t407 = extract<31:24>(v3600)
  t408 = extract<23:16>(v3600)
  t409 = extract<15:8>(v3600)
  t410 = (v4199 - v4206)
  t411 = (extract<31:0>(v4218) & extract<31:0>(v4146))
  t412 = extract<63:56>(v4221)
  t413 = extract<55:48>(v4221)
  t414 = extract<47:40>(v4221)
  t415 = extract<39:32>(v4221)
  t416 = extract<31:24>(v4220)
  t417 = extract<23:16>(v4220)
  t418 = extract<15:8>(v4220)
  t419 = extract<63:56>(v4485)
  t420 = extract<55:48>(v4485)
  t421 = extract<47:40>(v4485)
  t422 = extract<39:32>(v4485)
  t423 = extract<31:24>(v4485)
  t424 = extract<23:16>(v4485)
  t425 = extract<15:8>(v4485)
  t426 = extract<63:56>(v4498)
  t427 = extract<55:48>(v4498)
  t428 = extract<47:40>(v4498)
  t429 = extract<39:32>(v4498)
  t430 = extract<31:24>(v4498)
  t431 = extract<23:16>(v4498)
  t432 = extract<15:8>(v4498)
  t433 = extract<63:56>(v4524)
  t434 = extract<55:48>(v4524)
  t435 = extract<47:40>(v4524)
  t436 = extract<39:32>(v4524)
  t437 = extract<31:24>(v4524)
  t438 = extract<23:16>(v4524)
  t439 = extract<15:8>(v4524)
  t440 = extract<63:56>(v4537)
  t441 = extract<55:48>(v4537)
  t442 = extract<47:40>(v4537)
  t443 = extract<39:32>(v4537)
  t444 = extract<31:24>(v4537)
  t445 = extract<23:16>(v4537)
  t446 = extract<15:8>(v4537)
  t447 = extract<63:56>(v4550)
  t448 = extract<55:48>(v4550)
  t449 = extract<47:40>(v4550)
  t450 = extract<39:32>(v4550)
  t451 = extract<31:24>(v4550)
  t452 = extract<23:16>(v4550)
  t453 = extract<15:8>(v4550)
  t454 = extract<63:56>(v4563)
  t455 = extract<55:48>(v4563)
  t456 = extract<47:40>(v4563)
  t457 = extract<39:32>(v4563)
  t458 = extract<31:24>(v4563)
  t459 = extract<23:16>(v4563)
  t460 = extract<15:8>(v4563)
  t461 = extract<63:56>(v4576)
  t462 = extract<55:48>(v4576)
  t463 = extract<47:40>(v4576)
  t464 = extract<39:32>(v4576)
  t465 = extract<31:24>(v4576)
  t466 = extract<23:16>(v4576)
  t467 = extract<15:8>(v4576)
  t468 = extract<63:56>(v4589)
  t469 = extract<55:48>(v4589)
  t470 = extract<47:40>(v4589)
  t471 = extract<39:32>(v4589)
  t472 = extract<31:24>(v4589)
  t473 = extract<23:16>(v4589)
  t474 = extract<15:8>(v4589)
  t475 = extract<63:56>(v4602)
  t476 = extract<55:48>(v4602)
  t477 = extract<47:40>(v4602)
  t478 = extract<39:32>(v4602)
  t479 = extract<31:24>(v4602)
  t480 = extract<23:16>(v4602)
  t481 = extract<15:8>(v4602)
  t482 = extract<63:56>(v4632)
  t483 = extract<55:48>(v4632)
  t484 = extract<47:40>(v4632)
  t485 = extract<39:32>(v4632)
  t486 = extract<31:24>(v4632)
  t487 = extract<23:16>(v4632)
  t488 = extract<15:8>(v4632)
  t489 = extract<63:56>(v4671)
  t490 = extract<55:48>(v4671)
  t491 = extract<47:40>(v4671)
  t492 = extract<39:32>(v4671)
  t493 = extract<31:24>(v4671)
  t494 = extract<23:16>(v4671)
  t495 = extract<15:8>(v4671)
  t496 = extract<63:56>(v4114)
  t497 = extract<55:48>(v4114)
  t498 = extract<47:40>(v4114)
  t499 = extract<39:32>(v4114)
  t500 = extract<31:24>(v4114)
  t501 = extract<23:16>(v4114)
  t502 = extract<15:8>(v4114)
  t503 = extract<63:56>(v5331)
  t504 = extract<55:48>(v5331)
  t505 = extract<47:40>(v5331)
  t506 = extract<39:32>(v5331)
  t507 = extract<31:24>(v5331)
  t508 = extract<23:16>(v5331)
  t509 = extract<15:8>(v5331)
  t510 = extract<63:56>(v5387)
  t511 = extract<55:48>(v5387)
  t512 = extract<47:40>(v5387)
  t513 = extract<39:32>(v5387)
  t514 = extract<31:24>(v5387)
  t515 = extract<23:16>(v5387)
  t516 = extract<15:8>(v5387)
  t517 = extract<63:56>(v5434)
  t518 = extract<55:48>(v5434)
  t519 = extract<47:40>(v5434)
  t520 = extract<39:32>(v5434)
  t521 = extract<31:24>(v5434)
  t522 = extract<23:16>(v5434)
  t523 = extract<15:8>(v5434)
  t524 = extract<63:56>(v5453)
  t525 = extract<55:48>(v5453)
  t526 = extract<47:40>(v5453)
  t527 = extract<39:32>(v5453)
  t528 = extract<31:24>(v5453)
  t529 = extract<23:16>(v5453)
  t530 = extract<15:8>(v5453)
  t531 = (extract<31:0>(v6200) & 0x1)
  t532 = extract<63:56>(v6252)
  t533 = extract<55:48>(v6252)
  t534 = extract<47:40>(v6252)
  t535 = extract<39:32>(v6252)
  t536 = extract<31:24>(v6251)
  t537 = extract<23:16>(v6251)
  t538 = extract<15:8>(v6251)
  t539 = extract<63:56>(v6770)
  t540 = extract<55:48>(v6770)
  t541 = extract<47:40>(v6770)
  t542 = extract<39:32>(v6770)
  t543 = extract<31:24>(v6770)
  t544 = extract<23:16>(v6770)
  t545 = extract<15:8>(v6770)
  t546 = extract<63:56>(v6862)
  t547 = extract<55:48>(v6862)
  t548 = extract<47:40>(v6862)
  t549 = extract<39:32>(v6862)
  t550 = extract<31:24>(v6862)
  t551 = extract<23:16>(v6862)
  t552 = extract<15:8>(v6862)
  t553 = extract<63:56>(v6951)
  t554 = extract<55:48>(v6951)
  t555 = extract<47:40>(v6951)
  t556 = extract<39:32>(v6951)
  t557 = extract<31:24>(v6951)
  t558 = extract<23:16>(v6951)
  t559 = extract<15:8>(v6951)
  t560 = extract<63:56>(v6978)
  t561 = extract<55:48>(v6978)
  t562 = extract<47:40>(v6978)
  t563 = extract<39:32>(v6978)
  t564 = extract<31:24>(v6978)
  t565 = extract<23:16>(v6978)
  t566 = extract<15:8>(v6978)
  t567 = extract<63:56>(v7038)
  t568 = extract<55:48>(v7038)
  t569 = extract<47:40>(v7038)
  t570 = extract<39:32>(v7038)
  t571 = extract<31:24>(v7038)
  t572 = extract<23:16>(v7038)
  t573 = extract<15:8>(v7038)
  t574 = extract<63:56>(v7067)
  t575 = extract<55:48>(v7067)
  t576 = extract<47:40>(v7067)
  t577 = extract<39:32>(v7067)
  t578 = extract<31:24>(v7067)
  t579 = extract<23:16>(v7067)
  t580 = extract<15:8>(v7067)
  t581 = extract<63:56>(v7105)
  t582 = extract<55:48>(v7105)
  t583 = extract<47:40>(v7105)
  t584 = extract<39:32>(v7105)
  t585 = extract<31:24>(v7105)
  t586 = extract<23:16>(v7105)
  t587 = extract<15:8>(v7105)
  t588 = extract<63:56>(v7207)
  t589 = extract<55:48>(v7207)
  t590 = extract<47:40>(v7207)
  t591 = extract<39:32>(v7207)
  t592 = extract<31:24>(v7207)
  t593 = extract<23:16>(v7207)
  t594 = extract<15:8>(v7207)
  t595 = extract<63:56>(v7222)
  t596 = extract<55:48>(v7222)
  t597 = extract<47:40>(v7222)
  t598 = extract<39:32>(v7222)
  t599 = extract<31:24>(v7222)
  t600 = extract<23:16>(v7222)
  t601 = extract<15:8>(v7222)
  t602 = extract<63:56>(v7251)
  t603 = extract<55:48>(v7251)
  t604 = extract<47:40>(v7251)
  t605 = extract<39:32>(v7251)
  t606 = extract<31:24>(v7251)
  t607 = extract<23:16>(v7251)
  t608 = extract<15:8>(v7251)
  t609 = extract<63:56>(v7284)
  t610 = extract<55:48>(v7284)
  t611 = extract<47:40>(v7284)
  t612 = extract<39:32>(v7284)
  t613 = extract<31:24>(v7284)
  t614 = extract<23:16>(v7284)
  t615 = extract<15:8>(v7284)
  t616 = extract<63:56>(v7352)
  t617 = extract<55:48>(v7352)
  t618 = extract<47:40>(v7352)
  t619 = extract<39:32>(v7352)
  t620 = extract<31:24>(v7352)
  t621 = extract<23:16>(v7352)
  t622 = extract<15:8>(v7352)
  t623 = extract<63:56>(v7385)
  t624 = extract<55:48>(v7385)
  t625 = extract<47:40>(v7385)
  t626 = extract<39:32>(v7385)
  t627 = extract<31:24>(v7385)
  t628 = extract<23:16>(v7385)
  t629 = extract<15:8>(v7385)
  t630 = extract<63:56>(v7457)
  t631 = extract<55:48>(v7457)
  t632 = extract<47:40>(v7457)
  t633 = extract<39:32>(v7457)
  t634 = extract<31:24>(v7457)
  t635 = extract<23:16>(v7457)
  t636 = extract<15:8>(v7457)
  t637 = extract<63:56>(v7447)
  t638 = extract<55:48>(v7447)
  t639 = extract<47:40>(v7447)
  t640 = extract<39:32>(v7447)
  t641 = extract<31:24>(v7447)
  t642 = extract<23:16>(v7447)
  t643 = extract<15:8>(v7447)
  t644 = extract<63:56>(v7549)
  t645 = extract<55:48>(v7549)
  t646 = extract<47:40>(v7549)
  t647 = extract<39:32>(v7549)
  t648 = extract<31:24>(v7549)
  t649 = extract<23:16>(v7549)
  t650 = extract<15:8>(v7549)
  t651 = extract<63:56>(v7708)
  t652 = extract<55:48>(v7708)
  t653 = extract<47:40>(v7708)
  t654 = extract<39:32>(v7708)
  t655 = extract<31:24>(v7708)
  t656 = extract<23:16>(v7708)
  t657 = extract<15:8>(v7708)
  t658 = extract<63:56>(v7796)
  t659 = extract<55:48>(v7796)
  t660 = extract<47:40>(v7796)
  t661 = extract<39:32>(v7796)
  t662 = extract<31:24>(v7796)
  t663 = extract<23:16>(v7796)
  t664 = extract<15:8>(v7796)
  t665 = extract<63:56>(v7955)
  t666 = extract<55:48>(v7955)
  t667 = extract<47:40>(v7955)
  t668 = extract<39:32>(v7955)
  t669 = extract<31:24>(v7955)
  t670 = extract<23:16>(v7955)
  t671 = extract<15:8>(v7955)
  t672 = extract<63:56>(v8159)
  t673 = extract<55:48>(v8159)
  t674 = extract<47:40>(v8159)
  t675 = extract<39:32>(v8159)
  t676 = extract<31:24>(v8159)
  t677 = extract<23:16>(v8159)
  t678 = extract<15:8>(v8159)
  t679 = extract<63:56>(v8463)
  t680 = extract<55:48>(v8463)
  t681 = extract<47:40>(v8463)
  t682 = extract<39:32>(v8463)
  t683 = extract<31:24>(v8463)
  t684 = extract<23:16>(v8463)
  t685 = extract<15:8>(v8463)
  t686 = extract<63:56>(v8500)
  t687 = extract<55:48>(v8500)
  t688 = extract<47:40>(v8500)
  t689 = extract<39:32>(v8500)
  t690 = extract<31:24>(v8500)
  t691 = extract<23:16>(v8500)
  t692 = extract<15:8>(v8500)
  t693 = extract<63:56>(v8535)
  t694 = extract<55:48>(v8535)
  t695 = extract<47:40>(v8535)
  t696 = extract<39:32>(v8535)
  t697 = extract<31:24>(v8535)
  t698 = extract<23:16>(v8535)
  t699 = extract<15:8>(v8535)
  t700 = extract<63:56>(v8562)
  t701 = extract<55:48>(v8562)
  t702 = extract<47:40>(v8562)
  t703 = extract<39:32>(v8562)
  t704 = extract<31:24>(v8562)
  t705 = extract<23:16>(v8562)
  t706 = extract<15:8>(v8562)
  t707 = extract<63:56>(v8591)
  t708 = extract<55:48>(v8591)
  t709 = extract<47:40>(v8591)
  t710 = extract<39:32>(v8591)
  t711 = extract<31:24>(v8591)
  t712 = extract<23:16>(v8591)
  t713 = extract<15:8>(v8591)
  t714 = extract<63:56>(v8646)
  t715 = extract<55:48>(v8646)
  t716 = extract<47:40>(v8646)
  t717 = extract<39:32>(v8646)
  t718 = extract<31:24>(v8646)
  t719 = extract<23:16>(v8646)
  t720 = extract<15:8>(v8646)
  t721 = extract<63:56>(v8842)
  t722 = extract<55:48>(v8842)
  t723 = extract<47:40>(v8842)
  t724 = extract<39:32>(v8842)
  t725 = extract<31:24>(v8842)
  t726 = extract<23:16>(v8842)
  t727 = extract<15:8>(v8842)
  t728 = extract<63:56>(v8874)
  t729 = extract<55:48>(v8874)
  t730 = extract<47:40>(v8874)
  t731 = extract<39:32>(v8874)
  t732 = extract<31:24>(v8874)
  t733 = extract<23:16>(v8874)
  t734 = extract<15:8>(v8874)
  t735 = extract<63:56>(v8872)
  t736 = extract<55:48>(v8872)
  t737 = extract<47:40>(v8872)
  t738 = extract<39:32>(v8872)
  t739 = extract<31:24>(v8872)
  t740 = extract<23:16>(v8872)
  t741 = extract<15:8>(v8872)
  t742 = (v9055 - v9071)
  t743 = (extract<31:0>(v9048) * 0x2a)
  t744 = (v9088 ^ 0xffff9f80)
  t745 = (v9093 + extract<31:0>(v9086))
  t746 = extract<15:8>(v9086)
  t747 = extract<7:0>(v9086)
  t748 = extract<15:0>(v9086)
  t749 = extract<15:8>(v9101)
  t750 = extract<7:0>(v9101)
  t751 = extract<15:0>(v9101)
  t752 = extract<63:56>(v9010)
  t753 = extract<55:48>(v9010)
  t754 = extract<47:40>(v9010)
  t755 = extract<39:32>(v9010)
  t756 = extract<31:24>(v9010)
  t757 = extract<23:16>(v9010)
  t758 = extract<15:8>(v9010)
  t759 = (extract<31:0>(v9048) * 0xf8406ca0)
  t760 = (v9155 ^ 0xabb8ba04)
  t761 = extract<7:0>(v8946)
  t762 = (0x2 * extract<7:0>(v8946))
  t763 = (0x3 * extract<7:0>(v8946))
  t764 = (0x4 * extract<7:0>(v8946))
  t765 = (0x5 * extract<7:0>(v8946))
  t766 = (0x6 * extract<7:0>(v8946))
  t767 = (0x7 * extract<7:0>(v8946))
  t768 = (0x8 * extract<7:0>(v8946))
  t769 = (0x9 * extract<7:0>(v8946))
  t770 = (0xa * extract<7:0>(v8946))
  t771 = (0xb * extract<7:0>(v8946))
  t772 = (0xc * extract<7:0>(v8946))
  t773 = (0xd * extract<7:0>(v8946))
  t774 = (0xe * extract<7:0>(v8946))
  t775 = (0xf * extract<7:0>(v8946))
  t776 = (0x10 * extract<7:0>(v8946))
  t777 = (0x11 * extract<7:0>(v8946))
  t778 = (0x12 * extract<7:0>(v8946))
  t779 = (0x13 * extract<7:0>(v8946))
  t780 = (0x14 * extract<7:0>(v8946))
  t781 = (0x15 * extract<7:0>(v8946))
  t782 = (0x16 * extract<7:0>(v8946))
  t783 = (0x17 * extract<7:0>(v8946))
  t784 = (0x18 * extract<7:0>(v8946))
  t785 = (0x19 * extract<7:0>(v8946))
  t786 = (0x1a * extract<7:0>(v8946))
  t787 = (0x1b * extract<7:0>(v8946))
  t788 = (0x1c * extract<7:0>(v8946))
  t789 = (0x1d * extract<7:0>(v8946))
  t790 = (0x1e * extract<7:0>(v8946))
  t791 = (0x1f * extract<7:0>(v8946))
  t792 = (0x20 * extract<7:0>(v8946))
  t793 = (0x21 * extract<7:0>(v8946))
  t794 = (0x22 * extract<7:0>(v8946))
  t795 = (0x23 * extract<7:0>(v8946))
  t796 = (0x24 * extract<7:0>(v8946))
  t797 = (0x25 * extract<7:0>(v8946))
  t798 = (0x26 * extract<7:0>(v8946))
  t799 = (0x27 * extract<7:0>(v8946))
  t800 = (0x28 * extract<7:0>(v8946))
  t801 = (0x29 * extract<7:0>(v8946))
  t802 = (0x2a * extract<7:0>(v8946))
  t803 = (0x2b * extract<7:0>(v8946))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142695efd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141745f8c: mov rbp, rsp
    rbp = v2770;

    // 0x141745f96: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141745f9e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141745fe7: mov rsi, rcx
    rsi = v2873;

    // 0x141746003: mov r9, rcx
    r9 = v2905;

    // 0x141746035: mov rcx, rdi
    rcx = v2792;

    // 0x1417461bd: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417461d2: imul r10, r9
    r10 = v3372;

    // 0x1417461f7: mov rcx, rdx
    rcx = v2948;

    // 0x1417461fd: mov rax, rcx
    rax = v3462;

    // 0x141746210: or rsi, r8
    rsi = v2937;

    // 0x14174621a: add r9, rdx
    r9 = v3501;

    // 0x141746252: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x141746261: shr r14, cl
    r14 = t1;

    // 0x141746264: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141746273: mov rsi, rcx
    rsi = v3607;

    // 0x141746276: mov r9, rcx
    r9 = v3607;

    // 0x141746279: xor rsi, rdx
    rsi = t2;

    // 0x14174627c: imul rsi, rdx
    rsi = t3;

    // 0x141746280: mov rcx, rsi
    rcx = v3622;

    // 0x141746283: shr rcx, 0x3c
    rcx = t4;

    // 0x141746287: mov r11, rsi
    r11 = v3622;

    // 0x14174628a: shr r11, 0x20
    r11 = t5;

    // 0x14174628e: shr r11, cl
    r11 = t6;

    // 0x141746294: add r15, rax
    r15 = v3651;

    // 0x14174629b: xor r11, rsi
    r11 = t7;

    // 0x14174629e: imul r11, rdx
    r11 = t8;

    // 0x1417462ac: mov rsi, r9
    rsi = v3613;

    // 0x1417462af: xor rsi, rdx
    rsi = t9;

    // 0x1417462b2: imul rsi, rdx
    rsi = t10;

    // 0x1417462b6: mov rcx, rsi
    rcx = v3700;

    // 0x1417462b9: shr rcx, 0x3c
    rcx = t11;

    // 0x1417462bd: mov rax, rsi
    rax = v3700;

    // 0x1417462c0: shr rax, 0x20
    rax = t12;

    // 0x1417462c4: shr rax, cl
    rax = t13;

    // 0x1417462c7: xor rax, rsi
    rax = t14;

    // 0x1417462ca: imul rax, rdx
    rax = t15;

    // 0x1417462ce: xor rax, r11
    rax = t16;

    // 0x1417462db: mov rsi, r9
    rsi = v3613;

    // 0x1417462e5: xor rsi, rdx
    rsi = t17;

    // 0x1417462e8: imul rsi, rdx
    rsi = t18;

    // 0x1417462ec: mov rcx, rsi
    rcx = v3769;

    // 0x1417462ef: shr rcx, 0x3c
    rcx = t19;

    // 0x1417462f3: mov r15, rsi
    r15 = v3769;

    // 0x1417462f6: shr r15, 0x20
    r15 = t20;

    // 0x1417462fa: shr r15, cl
    r15 = t21;

    // 0x141746307: xor rcx, rax
    rcx = t22;

    // 0x14174630a: xor r15, rsi
    r15 = t23;

    // 0x14174630d: imul r15, rdx
    r15 = t24;

    // 0x141746311: xor r15, r11
    r15 = t25;

    // 0x141746325: xor rax, r15
    rax = t26;

    // 0x14174632f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2970;

    // 0x14174633b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3008;

    // 0x141746347: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3046;

    // 0x141746353: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3084;

    // 0x14174635f: mov rdx, qword ptr [rbp - 8]
    rdx = v3122;

    // 0x14174636b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3160;

    // 0x141746377: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3198;

    // 0x141746383: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3236;

    // 0x14174638f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3285;

    // 0x14174639b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2952;

    // 0x1417463bb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3432;

    // 0x1417463d8: sub rbx, r14
    rbx = t27;

    // 0x1417463df: add rbx, r14
    rbx = v3600;

    // 0x1417463e2: mov r12, rdi
    r12 = v2792;

    // 0x1417463eb: or rax, rcx
    rax = t28;

    // 0x1417463ee: sete r15b
    r15 = t29;

    // 0x1417463fc: mov r14, r9
    r14 = v3613;

    // 0x1417463ff: xor r14, rax
    r14 = t30;

    // 0x141746402: imul r14, rax
    r14 = t31;

    // 0x141746406: mov rcx, r14
    rcx = v4159;

    // 0x141746409: shr rcx, 0x3c
    rcx = t32;

    // 0x14174640d: mov rsi, r14
    rsi = v4159;

    // 0x141746410: shr rsi, 0x20
    rsi = t33;

    // 0x141746414: shr rsi, cl
    rsi = t34;

    // 0x141746417: xor rsi, r14
    rsi = t35;

    // 0x14174641a: imul rsi, rax
    rsi = t36;

    // 0x14174641e: xor rsi, r11
    rsi = t37;

    // 0x141746433: sete al
    rax = t38;

    // 0x141746436: and eax, r15d
    rax = t39;

    // 0x141746440: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x141746447: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2406;

    // 0x141746458: mov rax, r11
    rax = v4241;

    // 0x14174645b: xor rax, r8
    rax = v4243;

    // 0x141746462: mov rcx, rax
    rcx = v4254;

    // 0x141746469: mov r15, rax
    r15 = v4254;

    // 0x141746480: mov rdx, r11
    rdx = v4241;

    // 0x141746483: xor rdx, r14
    rdx = v4290;

    // 0x14174648a: mov rcx, rdx
    rcx = v4301;

    // 0x141746491: mov rax, rdx
    rax = v4301;

    // 0x1417464b3: mov rsi, r11
    rsi = v4241;

    // 0x1417464bd: xor rsi, rdx
    rsi = v4352;

    // 0x1417464c4: mov rcx, rsi
    rcx = v4374;

    // 0x1417464cb: mov r14, rsi
    r14 = v4374;

    // 0x1417464fc: mov r10, qword ptr [rbp - 0x78]
    r10 = v2843;

    // 0x14174650d: mov rax, r9
    rax = v4239;

    // 0x141746518: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x141746522: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14174652d: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x141746543: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141746551: mov rsi, qword ptr [rax + 0xf8]
    rsi = v2053;

    // 0x14174655f: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x14174656d: mov rdi, qword ptr [rax + 0x120]
    rdi = v2057;

    // 0x14174657b: mov r14, qword ptr [rax + 0x150]
    r14 = v2403;

    // 0x141746589: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x141746597: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1417465ac: mov rax, qword ptr [rbp - 0x38]
    rax = v3858;

    // 0x1417465b4: mov rax, qword ptr [rbp - 0x20]
    rax = v3875;

    // 0x1417465b8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3613;

    // 0x1417465c3: mov rax, qword ptr [rbp - 0x18]
    rax = v3892;

    // 0x1417465cb: mov rax, qword ptr [rbp - 0x10]
    rax = v3909;

    // 0x1417465d3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3587;

    // 0x1417465da: mov rdx, qword ptr [rbp - 8]
    rdx = v3926;

    // 0x1417465e2: mov rax, qword ptr [rbp - 0x30]
    rax = v3943;

    // 0x1417465ea: mov rax, qword ptr [rbp - 0x50]
    rax = v3960;

    // 0x1417465f2: mov rax, qword ptr [rbp - 0x48]
    rax = v3977;

    // 0x1417465fa: mov rax, qword ptr [rbp - 0x28]
    rax = v3994;

    // 0x141746602: mov rdi, rcx
    rdi = v4615;

    // 0x141746612: xor r11, rdx
    r11 = v4750;

    // 0x141746619: mov rcx, r11
    rcx = v4759;

    // 0x141746620: mov r14, r11
    r14 = v4759;

    // 0x14174662a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3334;

    // 0x14174662e: mov r8, qword ptr [rbp - 0x148]
    r8 = v4019;

    // 0x141746639: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4057;

    // 0x14174663d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4036;

    // 0x14174666e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3509;

    // 0x141746680: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3659;

    // 0x1417466ba: imul rsi, r10
    rsi = v4915;

    // 0x1417466de: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2905;

    // 0x1417466e5: imul r8, r9
    r8 = v4954;

    // 0x1417466f0: add r12, qword ptr [rbp - 0x90]
    r12 = t40;

    // 0x1417466f7: sub r12, r8
    r12 = t41;

    // 0x141746704: add rax, r12
    rax = t42;

    // 0x141746711: mov r12, qword ptr [rbp - 0x98]
    r12 = v2937;

    // 0x14174671c: add rsi, rax
    rsi = v5021;

    // 0x141746739: mov rdx, r13
    rdx = v2794;

    // 0x14174674c: imul rax, r10
    rax = v5073;

    // 0x141746770: imul r8, r9
    r8 = v5112;

    // 0x141746784: mov r10, qword ptr [rbp - 0x130]
    r10 = v3389;

    // 0x1417467b5: mov r10, r12
    r10 = v5029;

    // 0x1417467b8: add rdi, r9
    rdi = v5187;

    // 0x1417467cc: mov rbx, r11
    rbx = v4885;

    // 0x1417467e2: mov r12, qword ptr [rbp - 0x10]
    r12 = v4124;

    // 0x1417467e6: sub r12, qword ptr [rbp - 0xe8]
    r12 = t43;

    // 0x1417467ed: sub r12, rax
    r12 = t44;

    // 0x1417467fa: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4485;

    // 0x141746801: add rcx, rax
    rcx = t45;

    // 0x141746804: add rcx, r12
    rcx = t46;

    // 0x141746807: mov rsi, rcx
    rsi = v5283;

    // 0x14174680a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4221;

    // 0x141746811: imul rsi, r11
    rsi = t47;

    // 0x141746815: sub r12, rsi
    r12 = t48;

    // 0x141746818: add r12, rax
    r12 = t49;

    // 0x14174681b: mov rax, qword ptr [rbp - 0x88]
    rax = v4511;

    // 0x141746822: add rax, r12
    rax = t50;

    // 0x141746825: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4443;

    // 0x14174682c: imul rax, rdi
    rax = v5317;

    // 0x141746830: add rsi, rax
    rsi = t51;

    // 0x141746837: sub r12, rax
    r12 = t52;

    // 0x141746847: mov r9, qword ptr [rbp - 0x40]
    r9 = v2952;

    // 0x14174685b: sub rcx, rsi
    rcx = t53;

    // 0x14174686a: mov rax, rbx
    rax = v5226;

    // 0x141746871: sub r12, rcx
    r12 = v5350;

    // 0x141746878: add r14, r12
    r14 = v5434;

    // 0x14174687f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4498;

    // 0x14174688d: sub r13, rcx
    r13 = t54;

    // 0x141746915: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3613;

    // 0x14174691c: mov rbx, r14
    rbx = v5644;

    // 0x14174691f: xor rbx, r9
    rbx = t55;

    // 0x141746922: imul rbx, r9
    rbx = t56;

    // 0x141746926: mov rcx, rbx
    rcx = v5655;

    // 0x141746929: shr rcx, 0x3c
    rcx = t57;

    // 0x14174692d: mov r10, rbx
    r10 = v5655;

    // 0x141746930: shr r10, 0x20
    r10 = t58;

    // 0x141746934: shr r10, cl
    r10 = t59;

    // 0x141746944: xor r10, rbx
    r10 = t60;

    // 0x141746947: imul r10, r9
    r10 = t61;

    // 0x14174694b: xor r10, qword ptr [rbp - 0xc0]
    r10 = t62;

    // 0x14174695c: mov r9, qword ptr [rbp - 0x138]
    r9 = v4241;

    // 0x141746963: xor r9, r8
    r9 = v5712;

    // 0x14174696a: mov rcx, r9
    rcx = v5723;

    // 0x141746971: mov rbx, r9
    rbx = v5723;

    // 0x141746985: add rcx, r10
    rcx = t63;

    // 0x141746996: imul rcx, r11
    rcx = t64;

    // 0x1417469a4: sub r8, rcx
    r8 = t65;

    // 0x1417469a7: imul r8, rdi
    r8 = v5797;

    // 0x1417469ab: add r8, rcx
    r8 = t66;

    // 0x1417469ae: mov rcx, rbx
    rcx = v5773;

    // 0x1417469b1: sub rcx, r8
    rcx = t67;

    // 0x1417469be: add r10, rcx
    r10 = t68;

    // 0x1417469c5: add r10, r8
    r10 = v5809;

    // 0x1417469d2: mov rax, r14
    rax = v5644;

    // 0x1417469d5: mov r8, r14
    r8 = v5644;

    // 0x1417469d8: xor r8, r11
    r8 = t69;

    // 0x1417469db: imul r8, r11
    r8 = t70;

    // 0x1417469df: mov rcx, r8
    rcx = v5862;

    // 0x1417469e2: shr rcx, 0x3c
    rcx = t71;

    // 0x1417469e6: mov r9, r8
    r9 = v5862;

    // 0x1417469e9: shr r9, 0x20
    r9 = t72;

    // 0x1417469ed: shr r9, cl
    r9 = t73;

    // 0x1417469fa: xor r14, rbx
    r14 = t74;

    // 0x1417469fd: imul r14, rbx
    r14 = t75;

    // 0x141746a01: mov rcx, r14
    rcx = v5900;

    // 0x141746a04: shr rcx, 0x3c
    rcx = t76;

    // 0x141746a08: mov r15, r14
    r15 = v5900;

    // 0x141746a0b: shr r15, 0x20
    r15 = t77;

    // 0x141746a0f: shr r15, cl
    r15 = t78;

    // 0x141746a12: xor r9, r8
    r9 = t79;

    // 0x141746a15: imul r9, r11
    r9 = t80;

    // 0x141746a19: xor r15, r14
    r15 = t81;

    // 0x141746a1c: imul r15, rbx
    r15 = t82;

    // 0x141746a20: xor r15, r9
    r15 = t83;

    // 0x141746a2d: xor r11, r15
    r11 = t84;

    // 0x141746a3a: mov rbx, rax
    rbx = v5851;

    // 0x141746a3d: xor rbx, r8
    rbx = t85;

    // 0x141746a40: imul rbx, r8
    rbx = t86;

    // 0x141746a44: mov rcx, rbx
    rcx = v5978;

    // 0x141746a47: shr rcx, 0x3c
    rcx = t87;

    // 0x141746a4b: mov r14, rbx
    r14 = v5978;

    // 0x141746a4e: shr r14, 0x20
    r14 = t88;

    // 0x141746a52: shr r14, cl
    r14 = t89;

    // 0x141746a55: xor r14, rbx
    r14 = t90;

    // 0x141746a58: imul r14, r8
    r14 = t91;

    // 0x141746a5c: xor r14, r9
    r14 = t92;

    // 0x141746a69: xor rbx, r14
    rbx = t93;

    // 0x141746a76: mov r14, rax
    r14 = v5851;

    // 0x141746a79: xor r14, r8
    r14 = t94;

    // 0x141746a7c: imul r14, r8
    r14 = t95;

    // 0x141746a80: mov rcx, r14
    rcx = v6045;

    // 0x141746a83: shr rcx, 0x3c
    rcx = t96;

    // 0x141746a87: mov r15, r14
    r15 = v6045;

    // 0x141746a8a: shr r15, 0x20
    r15 = t97;

    // 0x141746a8e: shr r15, cl
    r15 = t98;

    // 0x141746a91: or rbx, r11
    rbx = t99;

    // 0x141746a94: xor r15, r14
    r15 = t100;

    // 0x141746a97: imul r15, r8
    r15 = t101;

    // 0x141746a9b: xor r15, r9
    r15 = t102;

    // 0x141746aa8: xor rcx, r15
    rcx = t103;

    // 0x141746aab: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2937;

    // 0x141746ab2: mov r8, qword ptr [rbp - 8]
    r8 = v5606;

    // 0x141746ac6: mov r12, rdi
    r12 = v6108;

    // 0x141746ac9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2905;

    // 0x141746ad3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5061;

    // 0x141746ae7: sub r11, r10
    r11 = t104;

    // 0x141746af2: imul r11, r8
    r11 = v6159;

    // 0x141746af9: or rcx, rbx
    rcx = t105;

    // 0x141746afc: sete r8b
    r8 = t106;

    // 0x141746b00: mov r15, r8
    r15 = v6198;

    // 0x141746b0d: xor rax, r8
    rax = t107;

    // 0x141746b10: imul rax, r8
    rax = t108;

    // 0x141746b14: mov rcx, rax
    rcx = v6211;

    // 0x141746b17: shr rcx, 0x3c
    rcx = t109;

    // 0x141746b1b: mov rbx, rax
    rbx = v6211;

    // 0x141746b1e: mov r14, rax
    r14 = v6211;

    // 0x141746b21: shr rbx, 0x20
    rbx = t110;

    // 0x141746b25: shr rbx, cl
    rbx = t111;

    // 0x141746b34: and r15d, edx
    r15 = t112;

    // 0x141746b37: mov r13, r15
    r13 = v6252;

    // 0x141746b41: xor rbx, r14
    rbx = t113;

    // 0x141746b44: imul rbx, r8
    rbx = t114;

    // 0x141746b48: xor rbx, r9
    rbx = t115;

    // 0x141746b4b: sub rbx, r10
    rbx = t116;

    // 0x141746b4e: sub rbx, r11
    rbx = t117;

    // 0x141746b5b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4498;

    // 0x141746b62: mov r9, rdx
    r9 = v6308;

    // 0x141746b65: xor r9, r8
    r9 = t118;

    // 0x141746b68: imul r9, r8
    r9 = t119;

    // 0x141746b6c: mov rcx, r9
    rcx = v6319;

    // 0x141746b6f: shr rcx, 0x3c
    rcx = t120;

    // 0x141746b73: mov rsi, r9
    rsi = v6319;

    // 0x141746b76: shr rsi, 0x20
    rsi = t121;

    // 0x141746b7a: shr rsi, cl
    rsi = t122;

    // 0x141746b87: add rax, rbx
    rax = t123;

    // 0x141746b8a: xor rsi, r9
    rsi = t124;

    // 0x141746b8d: imul rsi, r8
    rsi = t125;

    // 0x141746b9b: mov r9, rdx
    r9 = v6308;

    // 0x141746b9e: xor r9, r8
    r9 = t126;

    // 0x141746ba1: imul r9, r8
    r9 = t127;

    // 0x141746ba5: mov rcx, r9
    rcx = v6380;

    // 0x141746ba8: shr rcx, 0x3c
    rcx = t128;

    // 0x141746bac: mov rbx, r9
    rbx = v6380;

    // 0x141746baf: shr rbx, 0x20
    rbx = t129;

    // 0x141746bb3: shr rbx, cl
    rbx = t130;

    // 0x141746bb6: xor rbx, r9
    rbx = t131;

    // 0x141746bb9: imul rbx, r8
    rbx = t132;

    // 0x141746bbd: xor rbx, rsi
    rbx = t133;

    // 0x141746bca: xor r8, rbx
    r8 = t134;

    // 0x141746bd7: mov r14, rdx
    r14 = v6308;

    // 0x141746bda: xor r14, rbx
    r14 = t135;

    // 0x141746bdd: imul r14, rbx
    r14 = t136;

    // 0x141746be1: mov rcx, r14
    rcx = v6447;

    // 0x141746be4: shr rcx, 0x3c
    rcx = t137;

    // 0x141746be8: mov r9, r14
    r9 = v6447;

    // 0x141746beb: shr r9, 0x20
    r9 = t138;

    // 0x141746bef: shr r9, cl
    r9 = t139;

    // 0x141746bf2: xor r9, r14
    r9 = t140;

    // 0x141746bf5: imul r9, rbx
    r9 = t141;

    // 0x141746bf9: xor r9, rsi
    r9 = t142;

    // 0x141746c06: mov r14, rdx
    r14 = v6308;

    // 0x141746c09: xor r14, rbx
    r14 = t143;

    // 0x141746c0c: imul r14, rbx
    r14 = t144;

    // 0x141746c10: mov rcx, r14
    rcx = v6505;

    // 0x141746c13: shr rcx, 0x3c
    rcx = t145;

    // 0x141746c17: mov r15, r14
    r15 = v6505;

    // 0x141746c1a: shr r15, 0x20
    r15 = t146;

    // 0x141746c1e: shr r15, cl
    r15 = t147;

    // 0x141746c2b: xor rcx, r9
    rcx = t148;

    // 0x141746c2e: or rcx, r8
    rcx = t149;

    // 0x141746c31: xor r15, r14
    r15 = t150;

    // 0x141746c34: imul r15, rbx
    r15 = t151;

    // 0x141746c38: xor r15, rsi
    r15 = t152;

    // 0x141746c45: xor rbx, r15
    rbx = t153;

    // 0x141746c48: imul rax, r13
    rax = t154;

    // 0x141746c52: lea r8, [r11 + rax]
    r8 = t155;

    // 0x141746c56: add r8, r10
    r8 = t156;

    // 0x141746c63: sub r9, r8
    r9 = t157;

    // 0x141746c75: or rbx, rcx
    rbx = t158;

    // 0x141746c8c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5505;

    // 0x141746c95: mov rdi, qword ptr [rbp - 8]
    rdi = v6112;

    // 0x141746c9e: sete r14b
    r14 = t159;

    // 0x141746cac: xor rdx, rbx
    rdx = t160;

    // 0x141746caf: imul rdx, rbx
    rdx = t161;

    // 0x141746cb3: mov rcx, rdx
    rcx = v6702;

    // 0x141746cb6: shr rcx, 0x3c
    rcx = t162;

    // 0x141746cba: mov r15, rdx
    r15 = v6702;

    // 0x141746cbd: shr r15, 0x20
    r15 = t163;

    // 0x141746cc1: shr r15, cl
    r15 = t164;

    // 0x141746cc4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6127;

    // 0x141746cd0: xor r15, rdx
    r15 = t165;

    // 0x141746cd3: imul r15, rbx
    r15 = t166;

    // 0x141746cd7: xor r15, rsi
    r15 = t167;

    // 0x141746ce1: mov rcx, r15
    rcx = v6770;

    // 0x141746ce4: sub rcx, r10
    rcx = t168;

    // 0x141746ce7: sub rcx, r11
    rcx = t169;

    // 0x141746cea: sub rcx, rax
    rcx = t170;

    // 0x141746ced: sub rcx, r9
    rcx = v6806;

    // 0x141746cfa: add rax, rcx
    rax = t171;

    // 0x141746cfd: add r8, qword ptr [rbp - 0x140]
    r8 = t172;

    // 0x141746d04: add r8, r9
    r8 = v6832;

    // 0x141746d11: add rcx, r8
    rcx = t173;

    // 0x141746d18: add rcx, rax
    rcx = v6850;

    // 0x141746d29: imul r10, qword ptr [rbp - 0xf8]
    r10 = t174;

    // 0x141746d31: add r10, qword ptr [rbp - 0x10]
    r10 = t175;

    // 0x141746d35: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x141746d3c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4589;

    // 0x141746d43: add rax, rcx
    rax = t176;

    // 0x141746d46: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5235;

    // 0x141746d4a: add rsi, rax
    rsi = t177;

    // 0x141746d4d: add rsi, qword ptr [rbp - 0x28]
    rsi = t178;

    // 0x141746d51: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5387;

    // 0x141746d55: mov rax, qword ptr [rbp - 0x70]
    rax = v5406;

    // 0x141746d59: sub rcx, rax
    rcx = v6925;

    // 0x141746d5c: add rsi, rax
    rsi = v6917;

    // 0x141746d5f: mov rax, qword ptr [rbp - 0x78]
    rax = v5453;

    // 0x141746d63: imul rax, qword ptr [rbp - 0x30]
    rax = v6945;

    // 0x141746d68: sub rcx, rax
    rcx = t179;

    // 0x141746d6f: sub r10, rax
    r10 = t180;

    // 0x141746d72: add rsi, rax
    rsi = t181;

    // 0x141746d83: mov r12, qword ptr [rbp - 0x118]
    r12 = v5061;

    // 0x141746da4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4511;

    // 0x141746db3: add r8, rcx
    r8 = v7020;

    // 0x141746db6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4602;

    // 0x141746dc1: sub rsi, rcx
    rsi = t182;

    // 0x141746dc4: mov rax, rsi
    rax = v7051;

    // 0x141746dc7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4221;

    // 0x141746dce: imul rax, r9
    rax = t183;

    // 0x141746dd2: add rcx, rax
    rcx = t184;

    // 0x141746dd5: xor rbx, qword ptr [rbp - 0xd0]
    rbx = t185;

    // 0x141746ddc: sub rbx, rcx
    rbx = t186;

    // 0x141746ddf: mov rdx, rcx
    rdx = v7067;

    // 0x141746de9: mov r11, qword ptr [rbp - 0x120]
    r11 = v4443;

    // 0x141746df0: imul rbx, r11
    rbx = v7082;

    // 0x141746df4: add rax, rbx
    rax = t187;

    // 0x141746dfb: sub rsi, rax
    rsi = t188;

    // 0x141746e18: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5226;

    // 0x141746e1c: mov r13, rdi
    r13 = v7155;

    // 0x141746e27: and rax, qword ptr [rbp - 0xe0]
    rax = t189;

    // 0x141746e2e: sub rax, rdx
    rax = t190;

    // 0x141746e31: sub rax, rbx
    rax = t191;

    // 0x141746e34: sub rax, r13
    rax = v7189;

    // 0x141746e37: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6167;

    // 0x141746e3b: imul rax, rdx
    rax = v7197;

    // 0x141746e43: add rax, r13
    rax = v7207;

    // 0x141746e4d: sub rsi, rax
    rsi = t192;

    // 0x141746e50: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6252;

    // 0x141746e57: imul rsi, r15
    rsi = t193;

    // 0x141746e6c: mov rsi, r9
    rsi = v7061;

    // 0x141746e6f: imul r13, r9
    r13 = t194;

    // 0x141746e7d: add rcx, r13
    rcx = t195;

    // 0x141746e80: imul rcx, r11
    rcx = v7276;

    // 0x141746e88: sub r13, rcx
    r13 = t196;

    // 0x141746e95: add rcx, r13
    rcx = t197;

    // 0x141746ea3: mov rbx, rdi
    rbx = v7155;

    // 0x141746ea6: sub r13, rcx
    r13 = v7299;

    // 0x141746eb3: add rcx, r13
    rcx = t198;

    // 0x141746eb6: imul rcx, rdx
    rcx = v7344;

    // 0x141746ebe: sub r13, rcx
    r13 = t199;

    // 0x141746ecb: add rcx, r13
    rcx = t200;

    // 0x141746ece: imul rcx, r15
    rcx = t201;

    // 0x141746ed6: or r15, qword ptr [rbp - 0x38]
    r15 = v7249;

    // 0x141746eda: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6951;

    // 0x141746ede: imul rcx, r15
    rcx = t202;

    // 0x141746ee2: sub r10, rcx
    r10 = t203;

    // 0x141746ee5: mov rax, qword ptr [rbp - 0x20]
    rax = v6978;

    // 0x141746ee9: add rax, rcx
    rax = t204;

    // 0x141746ef6: add rcx, rax
    rcx = t205;

    // 0x141746ef9: mov rdx, r14
    rdx = v6752;

    // 0x141746f00: add rcx, r10
    rcx = v7433;

    // 0x141746f03: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x141746f0a: mov rax, qword ptr [rbp - 8]
    rax = v6862;

    // 0x141746f64: add rax, qword ptr [rbp - 0x128]
    rax = t206;

    // 0x141746f6b: add rax, rcx
    rax = t207;

    // 0x141746f72: and rdi, rax
    rdi = t208;

    // 0x141746f75: mov rax, qword ptr [rbp - 0xb0]
    rax = v4498;

    // 0x141746f7c: mov r10, rax
    r10 = v7575;

    // 0x141746f7f: sub r10, rdi
    r10 = t209;

    // 0x141746f82: mov rcx, r11
    rcx = v7103;

    // 0x141746f85: or rcx, rsi
    rcx = t210;

    // 0x141746f88: mov r11, rcx
    r11 = v7589;

    // 0x141746f8b: or r11, rbx
    r11 = v7596;

    // 0x141746f8e: imul r11, r10
    r11 = t211;

    // 0x141746f92: add rdi, r11
    rdi = t212;

    // 0x141746f95: xor r9, qword ptr [rbp - 0xd0]
    r9 = t213;

    // 0x141746f9c: sub r9, rdi
    r9 = t214;

    // 0x141746f9f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6167;

    // 0x141746fa3: imul r9, rbx
    r9 = v7624;

    // 0x141746fa7: add r11, r9
    r11 = t215;

    // 0x141746faa: sub r10, r11
    r10 = t216;

    // 0x141746fb7: imul r11, rax
    r11 = t217;

    // 0x141746fbb: sub r11, rdi
    r11 = t218;

    // 0x141746fbe: add rdi, r9
    rdi = t219;

    // 0x141746fc1: sub r11, r9
    r11 = t220;

    // 0x141746fc4: imul r10, r15
    r10 = t221;

    // 0x141746fc8: add rdi, r10
    rdi = t222;

    // 0x141746fcb: sub r11, r10
    r11 = t223;

    // 0x141746fd2: add r11, rdi
    r11 = v7688;

    // 0x141746fe3: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3587;

    // 0x141746fea: mov r10, qword ptr [rbp - 0x160]
    r10 = v3600;

    // 0x141746ff1: sub r9, r10
    r9 = t224;

    // 0x141746ffc: or r12, r15
    r12 = v7400;

    // 0x141746fff: mov rax, qword ptr [rbp - 0x170]
    rax = v2873;

    // 0x141747006: or rax, r12
    rax = v7763;

    // 0x141747009: mov rdi, rdx
    rdi = v7441;

    // 0x14174700c: mov rsi, rdx
    rsi = v7441;

    // 0x14174700f: or rdi, rax
    rdi = v7772;

    // 0x141747012: mov r11, rax
    r11 = v7772;

    // 0x141747015: imul rdi, r9
    rdi = t225;

    // 0x141747019: add rdi, r10
    rdi = t226;

    // 0x14174702d: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x141747045: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6610;

    // 0x14174705b: sub rdi, r9
    rdi = v7841;

    // 0x14174706f: add r9, rax
    r9 = v7817;

    // 0x141747072: add r10, r9
    r10 = v7867;

    // 0x141747086: mov r9, qword ptr [rbp - 0x150]
    r9 = v4524;

    // 0x14174708d: imul rdi, r9
    rdi = t227;

    // 0x141747091: mov r8, qword ptr [rbp - 0x80]
    r8 = v4872;

    // 0x141747095: sub r9, r8
    r9 = v7896;

    // 0x141747098: imul r9, r11
    r9 = t228;

    // 0x14174709c: sub rdi, r8
    rdi = v7898;

    // 0x14174709f: sub rdi, r9
    rdi = t229;

    // 0x1417470aa: add rdi, r9
    rdi = v7912;

    // 0x1417470ad: add rdi, r8
    rdi = v7947;

    // 0x1417470c5: mov r11, qword ptr [rbp - 0x138]
    r11 = v4241;

    // 0x1417470cc: sub rdi, r11
    rdi = v7976;

    // 0x1417470ee: sub rdi, r11
    rdi = v8006;

    // 0x1417470f1: sub rdi, r9
    rdi = v8010;

    // 0x141747105: add r9, r11
    r9 = v7980;

    // 0x141747108: add r10, r9
    r10 = v8040;

    // 0x141747120: or rcx, rbx
    rcx = t230;

    // 0x141747123: or rcx, r15
    rcx = t231;

    // 0x141747130: imul r8, qword ptr [rbp - 0x128]
    r8 = t232;

    // 0x141747138: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5226;

    // 0x14174713c: or rcx, rdx
    rcx = v8084;

    // 0x14174713f: imul rcx, rdi
    rcx = t233;

    // 0x141747143: add r8, rdi
    r8 = t234;

    // 0x141747146: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2813;

    // 0x14174714d: or r9, rbx
    r9 = v7632;

    // 0x141747150: or r9, rdx
    r9 = v8120;

    // 0x141747153: or r9, r12
    r9 = t235;

    // 0x141747163: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4589;

    // 0x14174716a: imul rsi, rdi
    rsi = t236;

    // 0x14174716e: sub rdi, r15
    rdi = v8145;

    // 0x141747171: imul r9, rdi
    r9 = t237;

    // 0x14174718a: mov r9, qword ptr [rbp - 0x88]
    r9 = v7067;

    // 0x141747191: sub rdi, r9
    rdi = t238;

    // 0x141747194: mov r10, qword ptr [rbp - 0x10]
    r10 = v7105;

    // 0x141747198: sub rdi, r10
    rdi = t239;

    // 0x14174719b: mov r11, qword ptr [rbp - 0x78]
    r11 = v7159;

    // 0x14174719f: sub rdi, r11
    rdi = v8192;

    // 0x1417471a2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7207;

    // 0x1417471a6: sub rdi, rbx
    rdi = t240;

    // 0x1417471a9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7251;

    // 0x1417471b0: sub rdi, rdx
    rdi = t241;

    // 0x1417471bd: add r12, rdi
    r12 = t242;

    // 0x1417471ce: sub rdi, r9
    rdi = t243;

    // 0x1417471d1: sub rdi, r10
    rdi = t244;

    // 0x1417471d4: sub rdi, r11
    rdi = v8254;

    // 0x1417471d7: sub rdi, rbx
    rdi = t245;

    // 0x1417471da: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6610;

    // 0x1417471e2: sub rdi, rdx
    rdi = t246;

    // 0x1417471e5: sub rdi, r12
    rdi = v8284;

    // 0x1417471f2: add rdx, rdi
    rdx = t247;

    // 0x1417471ff: mov rax, qword ptr [rbp - 0x50]
    rax = v5773;

    // 0x14174720a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6770;

    // 0x141747211: sub r9, rax
    r9 = t248;

    // 0x141747214: sub r9, rdi
    r9 = v8328;

    // 0x141747221: add r10, r9
    r10 = t249;

    // 0x141747224: sub r13, qword ptr [rbp - 0x28]
    r13 = t250;

    // 0x141747232: add r9, r13
    r9 = t251;

    // 0x141747239: sub r13, r9
    r13 = v8354;

    // 0x141747246: add r14, r13
    r14 = t252;

    // 0x141747249: sub r8, rcx
    r8 = t253;

    // 0x14174724c: mov r13, qword ptr [rbp - 0x58]
    r13 = v7781;

    // 0x141747254: sub rsi, r15
    rsi = v8147;

    // 0x141747257: sub rsi, qword ptr [rbp - 0xb8]
    rsi = t254;

    // 0x14174726e: or r13, rbx
    r13 = v8278;

    // 0x141747271: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4498;

    // 0x141747278: mov rax, qword ptr [rbp - 0x158]
    rax = v4537;

    // 0x14174727f: sub rbx, rax
    rbx = t255;

    // 0x141747286: add rbx, rax
    rbx = v8449;

    // 0x141747289: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x141747297: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4485;

    // 0x14174729e: mov rax, qword ptr [rbp - 0xd0]
    rax = v4550;

    // 0x1417472a5: sub rbx, rax
    rbx = t256;

    // 0x1417472ac: add rbx, rax
    rbx = v8486;

    // 0x1417472b6: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4563;

    // 0x1417472bd: mov rax, qword ptr [rbp - 0x40]
    rax = v7038;

    // 0x1417472c1: sub rax, rbx
    rax = t257;

    // 0x1417472c8: add rax, rbx
    rax = v8519;

    // 0x1417472d2: add rcx, qword ptr [rbp - 0x20]
    rcx = t258;

    // 0x1417472d6: add rcx, r8
    rcx = v8554;

    // 0x1417472e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v8159;

    // 0x1417472e7: add rsi, rax
    rsi = v8581;

    // 0x1417472ea: add rsi, r15
    rsi = v8583;

    // 0x1417472f4: mov rax, qword ptr [rbp - 0x88]
    rax = v7067;

    // 0x1417472fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7105;

    // 0x1417472ff: add rcx, rax
    rcx = t259;

    // 0x141747302: add rcx, qword ptr [rbp - 0x98]
    rcx = t260;

    // 0x141747309: add rcx, qword ptr [rbp - 0x90]
    rcx = t261;

    // 0x141747310: add rcx, r12
    rcx = v8630;

    // 0x141747313: add rdx, rcx
    rdx = v8638;

    // 0x14174731d: mov rax, qword ptr [rbp - 0x50]
    rax = v5773;

    // 0x141747328: add rax, rdi
    rax = v8667;

    // 0x14174732b: mov rcx, rax
    rcx = v8675;

    // 0x14174733b: add rax, r10
    rax = v8687;

    // 0x14174734f: imul rax, qword ptr [rbp - 0xc8]
    rax = t262;

    // 0x141747357: add rax, qword ptr [rbp - 0x130]
    rax = t263;

    // 0x14174735e: add rax, qword ptr [rbp - 0x70]
    rax = t264;

    // 0x141747362: add rax, qword ptr [rbp - 0xc0]
    rax = v8728;

    // 0x141747369: add rax, qword ptr [rbp - 0x68]
    rax = t265;

    // 0x14174736d: add rax, qword ptr [rbp - 0x28]
    rax = t266;

    // 0x141747371: add rax, r9
    rax = v8752;

    // 0x141747374: add rax, r14
    rax = v8760;

    // 0x141747381: add rcx, rax
    rcx = t267;

    // 0x141747384: add rcx, qword ptr [rbp - 8]
    rcx = t268;

    // 0x141747388: mov r12, r11
    r12 = v8471;

    // 0x141747392: pop rbp
    rbp = v2057;

    // 0x14039b3b2: mov rsp, r12
    rsp = v8794;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7708;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7030;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7796;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7955;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8048;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8463;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8500;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8535;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8562;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8591;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8646;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140024517: mov r10, r9
    r10 = v8852;

    // 0x14002451a: mov rax, rcx
    rax = v8822;

    // 0x140024527: mov rsi, r8
    rsi = v8828;

    // 0x14002452a: imul rsi, rdi
    rsi = t269;

    // 0x14002452e: mov rbx, rsi
    rbx = v8952;

    // 0x140024531: shr rbx, 0x20
    rbx = t270;

    // 0x140024535: mov rcx, rsi
    rcx = v8952;

    // 0x140024538: shr rcx, 0x3c
    rcx = t271;

    // 0x14002453c: mov r11, rbx
    r11 = v8958;

    // 0x14002453f: shr r11, cl
    r11 = t272;

    // 0x140024542: mov r9, qword ptr [rsp + 0x80]
    r9 = v4114;

    // 0x14002454a: xor r11, rsi
    r11 = t273;

    // 0x14002454d: imul r11, rdi
    r11 = t274;

    // 0x140024551: xor r11, r8
    r11 = t275;

    // 0x140024554: shl r9, 0x2a
    r9 = t276;

    // 0x140024558: or r9, rdx
    r9 = t277;

    // 0x14002455b: lea rdx, [r9 - 2]
    rdx = t278;

    // 0x140024564: lea rdx, [rdx + 2]
    rdx = t279;

    // 0x14002456a: shr rbx, cl
    rbx = t280;

    // 0x14002456d: xor rsi, rbx
    rsi = t281;

    // 0x140024570: imul rsi, rdi
    rsi = t282;

    // 0x140024574: xor rsi, r8
    rsi = t283;

    // 0x140024577: sub rdx, r9
    rdx = t284;

    // 0x140024584: imul rcx, rsi
    rcx = t285;

    // 0x140024592: xor rdi, rcx
    rdi = t286;

    // 0x140024598: cmovb rdi, rdx
    rdi = t287;

    // 0x14002459c: imul ecx, esi, 0x2a
    rcx = t288;

    // 0x14002459f: xor ecx, 0xffff9f80
    rcx = t289;

    // 0x1400245a5: add ecx, edi
    rcx = t290;

    // 0x1400245c1: imul rcx, rsi
    rcx = t291;

    // 0x1400245cf: xor r9, r8
    r9 = t292;

    // 0x1400245d2: xor r9, rcx
    r9 = t293;

    // 0x1400245d5: imul r8d, esi, 0xf8406ca0
    r8 = t294;

    // 0x1400245dc: xor r8d, 0xabb8ba04
    r8 = t295;

    // 0x1400245ed: imul r11, rcx
    r11 = t296;

    // 0x1400245f8: sub rsi, r11
    rsi = t297;

    // 0x140024600: mov rcx, rax
    rcx = v8946;

    // 0x140024603: mov rdx, r10
    rdx = v8944;

    // 0x140024606: call rsi
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140469928: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142695f0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142695f1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141745f8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141745fb2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x48a77b51cdc90225;

    // 0x141745fb8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2813;

    // 0x141745fcb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x48a77b51cdc90226;

    // 0x141745fd1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2843;

    // 0x141745fe1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x12fa2e2aad3ae51d;

    // 0x141745fea: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2873;

    // 0x141745ffd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x12fa2e2aad3ae51e;

    // 0x141746006: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2905;

    // 0x14174601a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5c2f76f906a95c8;

    // 0x14174604b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2970;

    // 0x14174606c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x14174608d: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3046;

    // 0x1417460ae: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3084;

    // 0x1417460cf: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3122;

    // 0x1417460f0: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3160;

    // 0x141746111: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3198;

    // 0x141746132: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3236;

    // 0x141746146: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2952;

    // 0x141746157: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3285;

    // 0x14174618f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3334;

    // 0x1417461c5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3389;

    // 0x1417461e6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3432;

    // 0x14174621d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3509;

    // 0x14174624b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x14174625a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t382;
    *(uint8_t*)0x7fff001fed56 = t383;
    *(uint8_t*)0x7fff001fed55 = t384;
    *(uint8_t*)0x7fff001fed54 = t385;
    *(uint8_t*)0x7fff001fed53 = t386;
    *(uint8_t*)0x7fff001fed52 = t387;
    *(uint8_t*)0x7fff001fed51 = t388;
    *(uint64_t*)0x7fff001fed50 = v3587;

    // 0x141746297: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3659;

    // 0x1417462de: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v3613;

    // 0x141746314: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v3685;

    // 0x141746328: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v2937;

    // 0x141746337: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3858;

    // 0x141746343: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3875;

    // 0x14174634f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3892;

    // 0x14174635b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3909;

    // 0x141746367: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3926;

    // 0x141746373: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3943;

    // 0x14174637f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3960;

    // 0x14174638b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3977;

    // 0x141746397: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3994;

    // 0x1417463a6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4019;

    // 0x1417463b7: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4036;

    // 0x1417463c3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4057;

    // 0x1417463c7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1417463d1: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t403;
    *(uint8_t*)0x7fff001fecd6 = t404;
    *(uint8_t*)0x7fff001fecd5 = t405;
    *(uint8_t*)0x7fff001fecd4 = t406;
    *(uint8_t*)0x7fff001fecd3 = t407;
    *(uint8_t*)0x7fff001fecd2 = t408;
    *(uint8_t*)0x7fff001fecd1 = t409;
    *(uint64_t*)0x7fff001fecd0 = v3600;

    // 0x14174642b: cmp rsi, rax
    *(bytes<0>*)<sym> = t410;

    // 0x141746436: and eax, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x141746439: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t412;
    *(uint8_t*)0x7fff001fed6e = t413;
    *(uint8_t*)0x7fff001fed6d = t414;
    *(uint8_t*)0x7fff001fed6c = t415;
    *(uint8_t*)0x7fff001fed6b = t416;
    *(uint8_t*)0x7fff001fed6a = t417;
    *(uint8_t*)0x7fff001fed69 = t418;
    *(uint64_t*)0x7fff001fed68 = v4221;

    // 0x1417464b6: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4241;

    // 0x141746503: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4443;

    // 0x14174651b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xad;
    *(uint8_t*)0x7fff001fecf6 = 0x8f;
    *(uint8_t*)0x7fff001fecf5 = 0x7d;
    *(uint8_t*)0x7fff001fecf4 = 0xd2;
    *(uint8_t*)0x7fff001fecf3 = 0xdc;
    *(uint8_t*)0x7fff001fecf2 = 0xf0;
    *(uint8_t*)0x7fff001fecf1 = 0xb3;
    *(uint64_t*)0x7fff001fecf0 = v4472;

    // 0x141746526: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v4485;

    // 0x141746531: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
    *(uint64_t*)0x7fff001fed80 = v4498;

    // 0x14174653c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4511;

    // 0x14174654a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t433;
    *(uint8_t*)0x7fff001fece6 = t434;
    *(uint8_t*)0x7fff001fece5 = t435;
    *(uint8_t*)0x7fff001fece4 = t436;
    *(uint8_t*)0x7fff001fece3 = t437;
    *(uint8_t*)0x7fff001fece2 = t438;
    *(uint8_t*)0x7fff001fece1 = t439;
    *(uint64_t*)0x7fff001fece0 = v4524;

    // 0x141746558: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t440;
    *(uint8_t*)0x7fff001fecde = t441;
    *(uint8_t*)0x7fff001fecdd = t442;
    *(uint8_t*)0x7fff001fecdc = t443;
    *(uint8_t*)0x7fff001fecdb = t444;
    *(uint8_t*)0x7fff001fecda = t445;
    *(uint8_t*)0x7fff001fecd9 = t446;
    *(uint64_t*)0x7fff001fecd8 = v4537;

    // 0x141746566: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v4550;

    // 0x141746574: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t454;
    *(uint8_t*)0x7fff001fecce = t455;
    *(uint8_t*)0x7fff001feccd = t456;
    *(uint8_t*)0x7fff001feccc = t457;
    *(uint8_t*)0x7fff001feccb = t458;
    *(uint8_t*)0x7fff001fecca = t459;
    *(uint8_t*)0x7fff001fecc9 = t460;
    *(uint64_t*)0x7fff001fecc8 = v4563;

    // 0x141746582: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v4576;

    // 0x141746590: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v4589;

    // 0x14174659e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t475;
    *(uint8_t*)0x7fff001feda6 = t476;
    *(uint8_t*)0x7fff001feda5 = t477;
    *(uint8_t*)0x7fff001feda4 = t478;
    *(uint8_t*)0x7fff001feda3 = t479;
    *(uint8_t*)0x7fff001feda2 = t480;
    *(uint8_t*)0x7fff001feda1 = t481;
    *(uint64_t*)0x7fff001feda0 = v4602;

    // 0x1417465b0: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t447;
    *(uint8_t*)0x7fff001fed26 = t448;
    *(uint8_t*)0x7fff001fed25 = t449;
    *(uint8_t*)0x7fff001fed24 = t450;
    *(uint8_t*)0x7fff001fed23 = t451;
    *(uint8_t*)0x7fff001fed22 = t452;
    *(uint8_t*)0x7fff001fed21 = t453;
    *(uint64_t*)0x7fff001fed20 = v4550;

    // 0x1417465bf: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t482;
    *(uint8_t*)0x7fff001fed26 = t483;
    *(uint8_t*)0x7fff001fed25 = t484;
    *(uint8_t*)0x7fff001fed24 = t485;
    *(uint8_t*)0x7fff001fed23 = t486;
    *(uint8_t*)0x7fff001fed22 = t487;
    *(uint8_t*)0x7fff001fed21 = t488;
    *(uint64_t*)0x7fff001fed20 = v4632;

    // 0x1417465c7: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = t440;
    *(uint8_t*)0x7fff001fed26 = t441;
    *(uint8_t*)0x7fff001fed25 = t442;
    *(uint8_t*)0x7fff001fed24 = t443;
    *(uint8_t*)0x7fff001fed23 = t444;
    *(uint8_t*)0x7fff001fed22 = t445;
    *(uint8_t*)0x7fff001fed21 = t446;
    *(uint64_t*)0x7fff001fed20 = v4537;

    // 0x1417465cf: mov qword ptr [rax + rcx], r9
    *(uint64_t*)0x7fff001fed20 = v4511;

    // 0x1417465de: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v4671;

    // 0x1417465e6: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fed27 = t468;
    *(uint8_t*)0x7fff001fed26 = t469;
    *(uint8_t*)0x7fff001fed25 = t470;
    *(uint8_t*)0x7fff001fed24 = t471;
    *(uint8_t*)0x7fff001fed23 = t472;
    *(uint8_t*)0x7fff001fed22 = t473;
    *(uint8_t*)0x7fff001fed21 = t474;
    *(uint64_t*)0x7fff001fed20 = v4589;

    // 0x1417465ee: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fed27 = t454;
    *(uint8_t*)0x7fff001fed26 = t455;
    *(uint8_t*)0x7fff001fed25 = t456;
    *(uint8_t*)0x7fff001fed24 = t457;
    *(uint8_t*)0x7fff001fed23 = t458;
    *(uint8_t*)0x7fff001fed22 = t459;
    *(uint8_t*)0x7fff001fed21 = t460;
    *(uint64_t*)0x7fff001fed20 = v4563;

    // 0x1417465f6: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fed27 = t461;
    *(uint8_t*)0x7fff001fed26 = t462;
    *(uint8_t*)0x7fff001fed25 = t463;
    *(uint8_t*)0x7fff001fed24 = t464;
    *(uint8_t*)0x7fff001fed23 = t465;
    *(uint8_t*)0x7fff001fed22 = t466;
    *(uint8_t*)0x7fff001fed21 = t467;
    *(uint64_t*)0x7fff001fed20 = v4576;

    // 0x141746635: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed20 = v4788;

    // 0x141746641: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001ff027 = t496;
    *(uint8_t*)0x7fff001ff026 = t497;
    *(uint8_t*)0x7fff001ff025 = t498;
    *(uint8_t*)0x7fff001ff024 = t499;
    *(uint8_t*)0x7fff001ff023 = t500;
    *(uint8_t*)0x7fff001ff022 = t501;
    *(uint8_t*)0x7fff001ff021 = t502;
    *(uint64_t*)0x7fff001ff020 = v4114;

    // 0x141746661: cmp r14, rax
    *(bytes<0>*)<sym> = 0x56ee0c295313245e;

    // 0x141746688: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4872;

    // 0x1417466e9: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4124;

    // 0x1417467c5: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x45;
    *(uint64_t*)0x7fff001ff008 = v5201;

    // 0x1417467de: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5235;

    // 0x141746833: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t503;
    *(uint8_t*)0x7fff001fee0e = t504;
    *(uint8_t*)0x7fff001fee0d = t505;
    *(uint8_t*)0x7fff001fee0c = t506;
    *(uint8_t*)0x7fff001fee0b = t507;
    *(uint8_t*)0x7fff001fee0a = t508;
    *(uint8_t*)0x7fff001fee09 = t509;
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x14174685e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t510;
    *(uint8_t*)0x7fff001fee1e = t511;
    *(uint8_t*)0x7fff001fee1d = t512;
    *(uint8_t*)0x7fff001fee1c = t513;
    *(uint8_t*)0x7fff001fee1b = t514;
    *(uint8_t*)0x7fff001fee1a = t515;
    *(uint8_t*)0x7fff001fee19 = t516;
    *(uint64_t*)0x7fff001fee18 = v5387;

    // 0x141746866: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5406;

    // 0x14174686d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5226;

    // 0x141746874: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v5434;

    // 0x14174687b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t524;
    *(uint8_t*)0x7fff001fedbe = t525;
    *(uint8_t*)0x7fff001fedbd = t526;
    *(uint8_t*)0x7fff001fedbc = t527;
    *(uint8_t*)0x7fff001fedbb = t528;
    *(uint8_t*)0x7fff001fedba = t529;
    *(uint8_t*)0x7fff001fedb9 = t530;
    *(uint64_t*)0x7fff001fedb8 = v5453;

    // 0x1417468a6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5505;

    // 0x1417468b7: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x97;
    *(uint8_t*)0x7fff001fed1e = 0x98;
    *(uint8_t*)0x7fff001fed1d = 0x91;
    *(uint8_t*)0x7fff001fed1c = 0xfa;
    *(uint8_t*)0x7fff001fed1b = 0xfb;
    *(uint8_t*)0x7fff001fed1a = 0xd1;
    *(uint8_t*)0x7fff001fed19 = 0x2c;
    *(uint64_t*)0x7fff001fed18 = v5061;

    // 0x1417468ce: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5549;

    // 0x1417468d6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5568;

    // 0x1417468f7: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5606;

    // 0x141746992: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xf7;
    *(uint8_t*)0x7fff001fede6 = 0xa0;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0x41;
    *(uint8_t*)0x7fff001fede3 = 0x62;
    *(uint8_t*)0x7fff001fede2 = 0x52;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v5773;

    // 0x141746aba: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6112;

    // 0x141746ac2: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6127;

    // 0x141746aee: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6167;

    // 0x141746b2f: mov dword ptr [r13 + rax], esi
    *(uint32_t*)0x7fff001fed20 = 0x39a05d34;

    // 0x141746b34: and r15d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141746b3a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v6252;

    // 0x141746c6a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6610;

    // 0x141746cc8: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint8_t*)0x7fff001fed28 = 0xff;
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0x57;
    *(uint8_t*)0x7fff001fed25 = 0x36;
    *(uint8_t*)0x7fff001fed24 = 0xec;
    *(uint8_t*)0x7fff001fed23 = 0x28;
    *(uint8_t*)0x7fff001fed22 = 0x5f;
    *(uint8_t*)0x7fff001fed21 = 0xa5;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffdf5736ec285fa5d4;

    // 0x141746cda: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t539;
    *(uint8_t*)0x7fff001fed8e = t540;
    *(uint8_t*)0x7fff001fed8d = t541;
    *(uint8_t*)0x7fff001fed8c = t542;
    *(uint8_t*)0x7fff001fed8b = t543;
    *(uint8_t*)0x7fff001fed8a = t544;
    *(uint8_t*)0x7fff001fed89 = t545;
    *(uint64_t*)0x7fff001fed88 = v6770;

    // 0x141746d1b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t546;
    *(uint8_t*)0x7fff001fee2e = t547;
    *(uint8_t*)0x7fff001fee2d = t548;
    *(uint8_t*)0x7fff001fee2c = t549;
    *(uint8_t*)0x7fff001fee2b = t550;
    *(uint8_t*)0x7fff001fee2a = t551;
    *(uint8_t*)0x7fff001fee29 = t552;
    *(uint64_t*)0x7fff001fee28 = v6862;

    // 0x141746d6b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v6951;

    // 0x141746d75: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t560;
    *(uint8_t*)0x7fff001fee16 = t561;
    *(uint8_t*)0x7fff001fee15 = t562;
    *(uint8_t*)0x7fff001fee14 = t563;
    *(uint8_t*)0x7fff001fee13 = t564;
    *(uint8_t*)0x7fff001fee12 = t565;
    *(uint8_t*)0x7fff001fee11 = t566;
    *(uint64_t*)0x7fff001fee10 = v6978;

    // 0x141746dbd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t567;
    *(uint8_t*)0x7fff001fedf6 = t568;
    *(uint8_t*)0x7fff001fedf5 = t569;
    *(uint8_t*)0x7fff001fedf4 = t570;
    *(uint8_t*)0x7fff001fedf3 = t571;
    *(uint8_t*)0x7fff001fedf2 = t572;
    *(uint8_t*)0x7fff001fedf1 = t573;
    *(uint64_t*)0x7fff001fedf0 = v7038;

    // 0x141746de2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t574;
    *(uint8_t*)0x7fff001fedae = t575;
    *(uint8_t*)0x7fff001fedad = t576;
    *(uint8_t*)0x7fff001fedac = t577;
    *(uint8_t*)0x7fff001fedab = t578;
    *(uint8_t*)0x7fff001fedaa = t579;
    *(uint8_t*)0x7fff001feda9 = t580;
    *(uint64_t*)0x7fff001feda8 = v7067;

    // 0x141746df7: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t581;
    *(uint8_t*)0x7fff001fee26 = t582;
    *(uint8_t*)0x7fff001fee25 = t583;
    *(uint8_t*)0x7fff001fee24 = t584;
    *(uint8_t*)0x7fff001fee23 = t585;
    *(uint8_t*)0x7fff001fee22 = t586;
    *(uint8_t*)0x7fff001fee21 = t587;
    *(uint64_t*)0x7fff001fee20 = v7105;

    // 0x141746e23: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7159;

    // 0x141746e3f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t588;
    *(uint8_t*)0x7fff001fedd6 = t589;
    *(uint8_t*)0x7fff001fedd5 = t590;
    *(uint8_t*)0x7fff001fedd4 = t591;
    *(uint8_t*)0x7fff001fedd3 = t592;
    *(uint8_t*)0x7fff001fedd2 = t593;
    *(uint8_t*)0x7fff001fedd1 = t594;
    *(uint64_t*)0x7fff001fedd0 = v7207;

    // 0x141746e46: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t595;
    *(uint8_t*)0x7fff001fed9e = t596;
    *(uint8_t*)0x7fff001fed9d = t597;
    *(uint8_t*)0x7fff001fed9c = t598;
    *(uint8_t*)0x7fff001fed9b = t599;
    *(uint8_t*)0x7fff001fed9a = t600;
    *(uint8_t*)0x7fff001fed99 = t601;
    *(uint64_t*)0x7fff001fed98 = v7222;

    // 0x141746e5b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t602;
    *(uint8_t*)0x7fff001feda6 = t603;
    *(uint8_t*)0x7fff001feda5 = t604;
    *(uint8_t*)0x7fff001feda4 = t605;
    *(uint8_t*)0x7fff001feda3 = t606;
    *(uint8_t*)0x7fff001feda2 = t607;
    *(uint8_t*)0x7fff001feda1 = t608;
    *(uint64_t*)0x7fff001feda0 = v7251;

    // 0x141746e84: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t609;
    *(uint8_t*)0x7fff001fedc6 = t610;
    *(uint8_t*)0x7fff001fedc5 = t611;
    *(uint8_t*)0x7fff001fedc4 = t612;
    *(uint8_t*)0x7fff001fedc3 = t613;
    *(uint8_t*)0x7fff001fedc2 = t614;
    *(uint8_t*)0x7fff001fedc1 = t615;
    *(uint64_t*)0x7fff001fedc0 = v7284;

    // 0x141746e9c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7317;

    // 0x141746eba: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t616;
    *(uint8_t*)0x7fff001fedce = t617;
    *(uint8_t*)0x7fff001fedcd = t618;
    *(uint8_t*)0x7fff001fedcc = t619;
    *(uint8_t*)0x7fff001fedcb = t620;
    *(uint8_t*)0x7fff001fedca = t621;
    *(uint8_t*)0x7fff001fedc9 = t622;
    *(uint64_t*)0x7fff001fedc8 = v7352;

    // 0x141746ed2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t623;
    *(uint8_t*)0x7fff001fee0e = t624;
    *(uint8_t*)0x7fff001fee0d = t625;
    *(uint8_t*)0x7fff001fee0c = t626;
    *(uint8_t*)0x7fff001fee0b = t627;
    *(uint8_t*)0x7fff001fee0a = t628;
    *(uint8_t*)0x7fff001fee09 = t629;
    *(uint64_t*)0x7fff001fee08 = v7385;

    // 0x141746f0e: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v7457;

    // 0x141746f11: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v7447;

    // 0x141746f56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x5b;
    *(uint8_t*)0x7fff001fee1e = 0xba;
    *(uint8_t*)0x7fff001fee1d = 0x16;
    *(uint8_t*)0x7fff001fee1c = 0x51;
    *(uint8_t*)0x7fff001fee1b = 0xf6;
    *(uint8_t*)0x7fff001fee1a = 0xd7;
    *(uint8_t*)0x7fff001fee19 = 0xa6;
    *(uint64_t*)0x7fff001fee18 = v7521;

    // 0x141746f6e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v7549;

    // 0x141746fd5: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v7708;

    // 0x141746fd9: mov qword ptr [r14 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7030;

    // 0x14174701c: mov qword ptr [r14 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t658;
    *(uint8_t*)0x7fff001feece = t659;
    *(uint8_t*)0x7fff001feecd = t660;
    *(uint8_t*)0x7fff001feecc = t661;
    *(uint8_t*)0x7fff001feecb = t662;
    *(uint8_t*)0x7fff001feeca = t663;
    *(uint8_t*)0x7fff001feec9 = t664;
    *(uint64_t*)0x7fff001feec8 = v7796;

    // 0x141747075: mov qword ptr [r14 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7875;

    // 0x1417470a2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7781;

    // 0x1417470b0: mov qword ptr [r14 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t665;
    *(uint8_t*)0x7fff001fef2e = t666;
    *(uint8_t*)0x7fff001fef2d = t667;
    *(uint8_t*)0x7fff001fef2c = t668;
    *(uint8_t*)0x7fff001fef2b = t669;
    *(uint8_t*)0x7fff001fef2a = t670;
    *(uint8_t*)0x7fff001fef29 = t671;
    *(uint64_t*)0x7fff001fef28 = v7955;

    // 0x14174710b: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8048;

    // 0x141747175: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t672;
    *(uint8_t*)0x7fff001fed7e = t673;
    *(uint8_t*)0x7fff001fed7d = t674;
    *(uint8_t*)0x7fff001fed7c = t675;
    *(uint8_t*)0x7fff001fed7b = t676;
    *(uint8_t*)0x7fff001fed7a = t677;
    *(uint8_t*)0x7fff001fed79 = t678;
    *(uint64_t*)0x7fff001fed78 = v8159;

    // 0x141747290: mov qword ptr [r11 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t679;
    *(uint8_t*)0x7fff001fef3e = t680;
    *(uint8_t*)0x7fff001fef3d = t681;
    *(uint8_t*)0x7fff001fef3c = t682;
    *(uint8_t*)0x7fff001fef3b = t683;
    *(uint8_t*)0x7fff001fef3a = t684;
    *(uint8_t*)0x7fff001fef39 = t685;
    *(uint64_t*)0x7fff001fef38 = v8463;

    // 0x1417472af: mov qword ptr [r11 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t686;
    *(uint8_t*)0x7fff001fef46 = t687;
    *(uint8_t*)0x7fff001fef45 = t688;
    *(uint8_t*)0x7fff001fef44 = t689;
    *(uint8_t*)0x7fff001fef43 = t690;
    *(uint8_t*)0x7fff001fef42 = t691;
    *(uint8_t*)0x7fff001fef41 = t692;
    *(uint64_t*)0x7fff001fef40 = v8500;

    // 0x1417472cb: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t693;
    *(uint8_t*)0x7fff001fef66 = t694;
    *(uint8_t*)0x7fff001fef65 = t695;
    *(uint8_t*)0x7fff001fef64 = t696;
    *(uint8_t*)0x7fff001fef63 = t697;
    *(uint8_t*)0x7fff001fef62 = t698;
    *(uint8_t*)0x7fff001fef61 = t699;
    *(uint64_t*)0x7fff001fef60 = v8535;

    // 0x1417472d9: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v8562;

    // 0x1417472ed: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v8591;

    // 0x141747316: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v8646;

    // 0x14174733e: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8695;

    // 0x14039b3b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14039b3ba;

    // 0x14039b3c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14039b3c6;

    // 0x140024510: push rsi
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v8842;

    // 0x140024511: push rdi
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v8874;

    // 0x140024512: push rbx
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v8872;

    // 0x14002455f: cmp word ptr [rdx + 2], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140024595: cmp rdx, rdi
    *(bytes<0>*)<sym> = t742;

    // 0x14002459c: imul ecx, esi, 0x2a
    *(bytes<0>*)<sym> = t743;

    // 0x14002459f: xor ecx, 0xffff9f80
    *(bytes<0>*)<sym> = t744;

    // 0x1400245a5: add ecx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x1400245ac: mov word ptr [rdx], di
    *(uint8_t*)0x7fff001fefd1 = t746;
    *(uint8_t*)0x7fff001fefd0 = t747;
    *(uint16_t*)0x7fff001fefd0 = t748;

    // 0x1400245af: mov word ptr [rdx + 2], cx
    *(uint8_t*)0x7fff001fefd3 = t749;
    *(uint8_t*)0x7fff001fefd2 = t750;
    *(uint16_t*)0x7fff001fefd2 = t751;

    // 0x1400245b3: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v9010;

    // 0x1400245d5: imul r8d, esi, 0xf8406ca0
    *(bytes<0>*)<sym> = t759;

    // 0x1400245dc: xor r8d, 0xabb8ba04
    *(bytes<0>*)<sym> = t760;

    // 0x1400245fb: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xef;
    *(uint64_t*)0x7fff001fefc0 = v9110;

    // 0x140024606: call rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x2;
    *(uint8_t*)0x7fff001fef99 = 0x46;
    *(uint64_t*)0x7fff001fef98 = 0x140024608;

    // 0xbd4411ee617ab98a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xbd4411ee617ab98c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xbd4411ee617ab98e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xbd4411ee617ab990: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xbd4411ee617ab992: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xbd4411ee617ab994: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xbd4411ee617ab996: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xbd4411ee617ab998: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xbd4411ee617ab99a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xbd4411ee617ab99c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xbd4411ee617ab99e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xbd4411ee617ab9a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xbd4411ee617ab9a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xbd4411ee617ab9a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xbd4411ee617ab9a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xbd4411ee617ab9a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xbd4411ee617ab9aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xbd4411ee617ab9ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xbd4411ee617ab9ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xbd4411ee617ab9b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xbd4411ee617ab9b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xbd4411ee617ab9b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xbd4411ee617ab9b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xbd4411ee617ab9b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xbd4411ee617ab9ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xbd4411ee617ab9bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xbd4411ee617ab9be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xbd4411ee617ab9c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xbd4411ee617ab9c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xbd4411ee617ab9c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xbd4411ee617ab9c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xbd4411ee617ab9c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xbd4411ee617ab9ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xbd4411ee617ab9cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xbd4411ee617ab9ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xbd4411ee617ab9d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xbd4411ee617ab9d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xbd4411ee617ab9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xbd4411ee617ab9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xbd4411ee617ab9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xbd4411ee617ab9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xbd4411ee617ab9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xbd4411ee617ab9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;
```
