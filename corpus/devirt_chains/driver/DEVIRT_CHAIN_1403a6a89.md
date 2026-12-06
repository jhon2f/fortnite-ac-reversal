# Devirtualized pseudocode — chain driver_1403a6a89

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6a89` |
| seed | `0xdd0bced2f90995e0` |
| insns_emulated | `3167` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x78ec717f1e9c4554` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1058 |
| raw mem_writes | 5602 |
| stmts after lifting | 2856 |
| constant-only writes before fold | 1556 |
| constant-only writes after fold  | 1556 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 947 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.80 |

## Final register state (meta.final_regs)

```
   rax = 0x7841b544f84c5414
   rcx = 0x183ca20f9f4881ab
   rdx = 0x78ec717f1e9c3624
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x78ec717f1e9c4556
```

## CSE common sub-expressions

```
    t1 = (v3587 >> 0x1a)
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
   t41 = (v5003 + v4995)
   t42 = (v5253 - v4589)
   t43 = (v5255 - v5235)
   t44 = (v5273 + v5271)
   t45 = (v5275 + v5263)
   t46 = (v5291 * v5293)
   t47 = (v5263 - v5295)
   t48 = (v5299 + v5271)
   t49 = (v5315 + v5307)
   t50 = (v5295 + v5327)
   t51 = (v5307 - v5327)
   t52 = (v5283 - v5331)
   t53 = (v4866 + v5434)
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
  t112 = (v6235 ^ v6226)
  t113 = (v6271 * v6202)
  t114 = (v6278 ^ v5936)
  t115 = (v6282 - v5841)
  t116 = (v6309 ^ v6305)
  t117 = (v6311 * v6305)
  t118 = (v6322 >> 0x3c)
  t119 = (v6331 >> 0x20)
  t120 = (v6333 >> (zext<64>(extract<7:0>(v6324)) & 0x3f))
  t121 = (v6347 + v6297)
  t122 = (v6340 ^ v6318)
  t123 = (v6357 * v6305)
  t124 = (v6370 ^ v6368)
  t125 = (v6372 * v6368)
  t126 = (v6383 >> 0x3c)
  t127 = (v6392 >> 0x20)
  t128 = (v6394 >> (zext<64>(extract<7:0>(v6385)) & 0x3f))
  t129 = (v6401 ^ v6379)
  t130 = (v6408 * v6368)
  t131 = (v6415 ^ v6364)
  t132 = (v6426 ^ v6419)
  t133 = (v6437 ^ v6435)
  t134 = (v6439 * v6435)
  t135 = (v6450 >> 0x3c)
  t136 = (v6459 >> 0x20)
  t137 = (v6461 >> (zext<64>(extract<7:0>(v6452)) & 0x3f))
  t138 = (v6468 ^ v6446)
  t139 = (v6475 * v6435)
  t140 = (v6482 ^ v6364)
  t141 = (v6495 ^ v6493)
  t142 = (v6497 * v6493)
  t143 = (v6508 >> 0x3c)
  t144 = (v6517 >> 0x20)
  t145 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
  t146 = (v6533 ^ v6486)
  t147 = (v6535 | v6428)
  t148 = (v6526 ^ v6504)
  t149 = (v6549 * v6493)
  t150 = (v6556 ^ v6364)
  t151 = (v6567 ^ v6560)
  t152 = (v6599 - v6591)
  t153 = (v6569 | v6542)
  t154 = concat(0x0, ((v6638 == 1) ? 0x1 : 0x0))
  t155 = (v6307 ^ v6692)
  t156 = (v6694 * v6692)
  t157 = (v6705 >> 0x3c)
  t158 = (v6714 >> 0x20)
  t159 = (v6716 >> (zext<64>(extract<7:0>(v6707)) & 0x3f))
  t160 = (v6723 ^ v6701)
  t161 = (v6758 * v6692)
  t162 = (v6765 ^ v6364)
  t163 = (v6787 - v5841)
  t164 = (v6821 + v6813)
  t165 = (v6591 + v4472)
  t166 = (v6847 + v6839)
  t167 = (v6880 * v4485)
  t168 = (v6882 + v5434)
  t169 = (v6894 + v6896)
  t170 = (v6906 + v6898)
  t171 = (v6908 + v5331)
  t172 = (v7037 - v7019)
  t173 = (v7058 * v7060)
  t174 = (v7019 + v7062)
  t175 = (v7009 ^ v4550)
  t176 = (v7074 - v7066)
  t177 = (v7062 + v7104)
  t178 = (v7050 - v7108)
  t179 = (v7146 & v3587)
  t180 = (v7173 - v7089)
  t181 = (v7180 - v7104)
  t182 = (v7265 * v7060)
  t183 = (v7273 + v7269)
  t184 = (v7269 - v7283)
  t185 = (v7306 + v7298)
  t186 = (v7341 + v7333)
  t187 = (v7374 + v7366)
  t188 = (v7430 + v7422)
  t189 = (v7538 + v4576)
  t190 = (v7540 + v7520)
  t191 = (v7491 & v7548)
  t192 = (v7576 - v7567)
  t193 = (v7586 | v7267)
  t194 = (v7597 * v7578)
  t195 = (v7567 + v7604)
  t196 = (v7510 ^ v4550)
  t197 = (v7616 - v7608)
  t198 = (v7578 - v7637)
  t199 = (v7653 * v7574)
  t200 = (v7655 - v7608)
  t201 = (v7741 - v7743)
  t202 = (v7791 + v7743)
  t203 = (v7893 * v7895)
  t204 = (v7895 - v7901)
  t205 = (v7897 - v7901)
  t206 = (v7915 - v7911)
  t207 = (v7946 + v7901)
  t208 = (v8090 * v4576)
  t209 = (v8098 * v8068)
  t210 = (v8092 + v8068)
  t211 = (v8142 * v8144)
  t212 = (v8175 - v8179)
  t213 = (v8181 - v8189)
  t214 = (v8229 + v8221)
  t215 = (v8241 - v8179)
  t216 = (v8245 - v8189)
  t217 = (v8299 + v8291)
  t218 = (v8325 - v8311)
  t219 = (v8343 + v8335)
  t220 = (v8361 + v8353)
  t221 = (v8383 + v8375)
  t222 = (v8109 - v8105)
  t223 = (v8446 - v8448)
  t224 = (v8483 - v8485)
  t225 = (v8520 - v8518)
  t226 = (v8105 + v7548)
  t227 = (v8611 + v8609)
  t228 = (v8713 * v4221)
  t229 = (v8715 + v3389)
  t230 = (v8719 + v7283)
  t231 = (v8775 + v8767)
  t232 = (v8777 + v6861)
  t233 = (v8935 * v8933)
  t234 = (v8941 >> 0x20)
  t235 = (v8950 >> 0x3c)
  t236 = (v8943 >> (zext<64>(extract<7:0>(v8952)) & 0x3f))
  t237 = (v8959 ^ v8937)
  t238 = (v8966 * v8933)
  t239 = (v8973 ^ v8877)
  t240 = concat(extract<63:8>(v8871), vip_ctx_208)
  t241 = (v8988 * v8977)
  t242 = (v8994 ^ v8877)
  t243 = (v8996 ^ v8990)
  t244 = (v9010 * v8977)
  t245 = (v9016 - v9012)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3587)
  t331 = extract<55:48>(v3587)
  t332 = extract<47:40>(v3587)
  t333 = extract<39:32>(v3587)
  t334 = extract<31:24>(v3587)
  t335 = extract<23:16>(v3587)
  t336 = extract<15:8>(v3587)
  t337 = extract<63:56>(v3613)
  t338 = extract<55:48>(v3613)
  t339 = extract<47:40>(v3613)
  t340 = extract<39:32>(v3613)
  t341 = extract<31:24>(v3613)
  t342 = extract<23:16>(v3613)
  t343 = extract<15:8>(v3613)
  t344 = extract<63:56>(v3685)
  t345 = extract<55:48>(v3685)
  t346 = extract<47:40>(v3685)
  t347 = extract<39:32>(v3685)
  t348 = extract<31:24>(v3685)
  t349 = extract<23:16>(v3685)
  t350 = extract<15:8>(v3685)
  t351 = extract<63:56>(v3600)
  t352 = extract<55:48>(v3600)
  t353 = extract<47:40>(v3600)
  t354 = extract<39:32>(v3600)
  t355 = extract<31:24>(v3600)
  t356 = extract<23:16>(v3600)
  t357 = extract<15:8>(v3600)
  t358 = (v4199 - v4206)
  t359 = (extract<31:0>(v4218) & extract<31:0>(v4146))
  t360 = extract<63:56>(v4221)
  t361 = extract<55:48>(v4221)
  t362 = extract<47:40>(v4221)
  t363 = extract<39:32>(v4221)
  t364 = extract<31:24>(v4220)
  t365 = extract<23:16>(v4220)
  t366 = extract<15:8>(v4220)
  t367 = extract<63:56>(v4485)
  t368 = extract<55:48>(v4485)
  t369 = extract<47:40>(v4485)
  t370 = extract<39:32>(v4485)
  t371 = extract<31:24>(v4485)
  t372 = extract<23:16>(v4485)
  t373 = extract<15:8>(v4485)
  t374 = extract<63:56>(v4498)
  t375 = extract<55:48>(v4498)
  t376 = extract<47:40>(v4498)
  t377 = extract<39:32>(v4498)
  t378 = extract<31:24>(v4498)
  t379 = extract<23:16>(v4498)
  t380 = extract<15:8>(v4498)
  t381 = extract<63:56>(v4524)
  t382 = extract<55:48>(v4524)
  t383 = extract<47:40>(v4524)
  t384 = extract<39:32>(v4524)
  t385 = extract<31:24>(v4524)
  t386 = extract<23:16>(v4524)
  t387 = extract<15:8>(v4524)
  t388 = extract<63:56>(v4537)
  t389 = extract<55:48>(v4537)
  t390 = extract<47:40>(v4537)
  t391 = extract<39:32>(v4537)
  t392 = extract<31:24>(v4537)
  t393 = extract<23:16>(v4537)
  t394 = extract<15:8>(v4537)
  t395 = extract<63:56>(v4550)
  t396 = extract<55:48>(v4550)
  t397 = extract<47:40>(v4550)
  t398 = extract<39:32>(v4550)
  t399 = extract<31:24>(v4550)
  t400 = extract<23:16>(v4550)
  t401 = extract<15:8>(v4550)
  t402 = extract<63:56>(v4563)
  t403 = extract<55:48>(v4563)
  t404 = extract<47:40>(v4563)
  t405 = extract<39:32>(v4563)
  t406 = extract<31:24>(v4563)
  t407 = extract<23:16>(v4563)
  t408 = extract<15:8>(v4563)
  t409 = extract<63:56>(v4576)
  t410 = extract<55:48>(v4576)
  t411 = extract<47:40>(v4576)
  t412 = extract<39:32>(v4576)
  t413 = extract<31:24>(v4576)
  t414 = extract<23:16>(v4576)
  t415 = extract<15:8>(v4576)
  t416 = extract<63:56>(v4589)
  t417 = extract<55:48>(v4589)
  t418 = extract<47:40>(v4589)
  t419 = extract<39:32>(v4589)
  t420 = extract<31:24>(v4589)
  t421 = extract<23:16>(v4589)
  t422 = extract<15:8>(v4589)
  t423 = extract<63:56>(v4602)
  t424 = extract<55:48>(v4602)
  t425 = extract<47:40>(v4602)
  t426 = extract<39:32>(v4602)
  t427 = extract<31:24>(v4602)
  t428 = extract<23:16>(v4602)
  t429 = extract<15:8>(v4602)
  t430 = extract<63:56>(v4632)
  t431 = extract<55:48>(v4632)
  t432 = extract<47:40>(v4632)
  t433 = extract<39:32>(v4632)
  t434 = extract<31:24>(v4632)
  t435 = extract<23:16>(v4632)
  t436 = extract<15:8>(v4632)
  t437 = extract<63:56>(v4671)
  t438 = extract<55:48>(v4671)
  t439 = extract<47:40>(v4671)
  t440 = extract<39:32>(v4671)
  t441 = extract<31:24>(v4671)
  t442 = extract<23:16>(v4671)
  t443 = extract<15:8>(v4671)
  t444 = extract<63:56>(v4114)
  t445 = extract<55:48>(v4114)
  t446 = extract<47:40>(v4114)
  t447 = extract<39:32>(v4114)
  t448 = extract<31:24>(v4114)
  t449 = extract<23:16>(v4114)
  t450 = extract<15:8>(v4114)
  t451 = extract<63:56>(v4872)
  t452 = extract<55:48>(v4872)
  t453 = extract<47:40>(v4872)
  t454 = extract<39:32>(v4872)
  t455 = extract<31:24>(v4872)
  t456 = extract<23:16>(v4872)
  t457 = extract<15:8>(v4872)
  t458 = extract<63:56>(v5331)
  t459 = extract<55:48>(v5331)
  t460 = extract<47:40>(v5331)
  t461 = extract<39:32>(v5331)
  t462 = extract<31:24>(v5331)
  t463 = extract<23:16>(v5331)
  t464 = extract<15:8>(v5331)
  t465 = extract<63:56>(v5387)
  t466 = extract<55:48>(v5387)
  t467 = extract<47:40>(v5387)
  t468 = extract<39:32>(v5387)
  t469 = extract<31:24>(v5387)
  t470 = extract<23:16>(v5387)
  t471 = extract<15:8>(v5387)
  t472 = extract<63:56>(v5434)
  t473 = extract<55:48>(v5434)
  t474 = extract<47:40>(v5434)
  t475 = extract<39:32>(v5434)
  t476 = extract<31:24>(v5434)
  t477 = extract<23:16>(v5434)
  t478 = extract<15:8>(v5434)
  t479 = extract<63:56>(v5453)
  t480 = extract<55:48>(v5453)
  t481 = extract<47:40>(v5453)
  t482 = extract<39:32>(v5453)
  t483 = extract<31:24>(v5453)
  t484 = extract<23:16>(v5453)
  t485 = extract<15:8>(v5453)
  t486 = extract<63:56>(v6769)
  t487 = extract<55:48>(v6769)
  t488 = extract<47:40>(v6769)
  t489 = extract<39:32>(v6769)
  t490 = extract<31:24>(v6769)
  t491 = extract<23:16>(v6769)
  t492 = extract<15:8>(v6769)
  t493 = extract<63:56>(v6861)
  t494 = extract<55:48>(v6861)
  t495 = extract<47:40>(v6861)
  t496 = extract<39:32>(v6861)
  t497 = extract<31:24>(v6861)
  t498 = extract<23:16>(v6861)
  t499 = extract<15:8>(v6861)
  t500 = extract<63:56>(v6950)
  t501 = extract<55:48>(v6950)
  t502 = extract<47:40>(v6950)
  t503 = extract<39:32>(v6950)
  t504 = extract<31:24>(v6950)
  t505 = extract<23:16>(v6950)
  t506 = extract<15:8>(v6950)
  t507 = extract<63:56>(v6977)
  t508 = extract<55:48>(v6977)
  t509 = extract<47:40>(v6977)
  t510 = extract<39:32>(v6977)
  t511 = extract<31:24>(v6977)
  t512 = extract<23:16>(v6977)
  t513 = extract<15:8>(v6977)
  t514 = extract<63:56>(v7037)
  t515 = extract<55:48>(v7037)
  t516 = extract<47:40>(v7037)
  t517 = extract<39:32>(v7037)
  t518 = extract<31:24>(v7037)
  t519 = extract<23:16>(v7037)
  t520 = extract<15:8>(v7037)
  t521 = extract<63:56>(v7066)
  t522 = extract<55:48>(v7066)
  t523 = extract<47:40>(v7066)
  t524 = extract<39:32>(v7066)
  t525 = extract<31:24>(v7066)
  t526 = extract<23:16>(v7066)
  t527 = extract<15:8>(v7066)
  t528 = extract<63:56>(v7104)
  t529 = extract<55:48>(v7104)
  t530 = extract<47:40>(v7104)
  t531 = extract<39:32>(v7104)
  t532 = extract<31:24>(v7104)
  t533 = extract<23:16>(v7104)
  t534 = extract<15:8>(v7104)
  t535 = extract<63:56>(v7283)
  t536 = extract<55:48>(v7283)
  t537 = extract<47:40>(v7283)
  t538 = extract<39:32>(v7283)
  t539 = extract<31:24>(v7283)
  t540 = extract<23:16>(v7283)
  t541 = extract<15:8>(v7283)
  t542 = extract<63:56>(v7456)
  t543 = extract<55:48>(v7456)
  t544 = extract<47:40>(v7456)
  t545 = extract<39:32>(v7456)
  t546 = extract<31:24>(v7456)
  t547 = extract<23:16>(v7456)
  t548 = extract<15:8>(v7456)
  t549 = extract<63:56>(v7446)
  t550 = extract<55:48>(v7446)
  t551 = extract<47:40>(v7446)
  t552 = extract<39:32>(v7446)
  t553 = extract<31:24>(v7446)
  t554 = extract<23:16>(v7446)
  t555 = extract<15:8>(v7446)
  t556 = extract<63:56>(v7548)
  t557 = extract<55:48>(v7548)
  t558 = extract<47:40>(v7548)
  t559 = extract<39:32>(v7548)
  t560 = extract<31:24>(v7548)
  t561 = extract<23:16>(v7548)
  t562 = extract<15:8>(v7548)
  t563 = extract<63:56>(v7707)
  t564 = extract<55:48>(v7707)
  t565 = extract<47:40>(v7707)
  t566 = extract<39:32>(v7707)
  t567 = extract<31:24>(v7707)
  t568 = extract<23:16>(v7707)
  t569 = extract<15:8>(v7707)
  t570 = extract<63:56>(v7795)
  t571 = extract<55:48>(v7795)
  t572 = extract<47:40>(v7795)
  t573 = extract<39:32>(v7795)
  t574 = extract<31:24>(v7795)
  t575 = extract<23:16>(v7795)
  t576 = extract<15:8>(v7795)
  t577 = extract<63:56>(v7954)
  t578 = extract<55:48>(v7954)
  t579 = extract<47:40>(v7954)
  t580 = extract<39:32>(v7954)
  t581 = extract<31:24>(v7954)
  t582 = extract<23:16>(v7954)
  t583 = extract<15:8>(v7954)
  t584 = extract<63:56>(v8462)
  t585 = extract<55:48>(v8462)
  t586 = extract<47:40>(v8462)
  t587 = extract<39:32>(v8462)
  t588 = extract<31:24>(v8462)
  t589 = extract<23:16>(v8462)
  t590 = extract<15:8>(v8462)
  t591 = extract<63:56>(v8499)
  t592 = extract<55:48>(v8499)
  t593 = extract<47:40>(v8499)
  t594 = extract<39:32>(v8499)
  t595 = extract<31:24>(v8499)
  t596 = extract<23:16>(v8499)
  t597 = extract<15:8>(v8499)
  t598 = extract<63:56>(v8534)
  t599 = extract<55:48>(v8534)
  t600 = extract<47:40>(v8534)
  t601 = extract<39:32>(v8534)
  t602 = extract<31:24>(v8534)
  t603 = extract<23:16>(v8534)
  t604 = extract<15:8>(v8534)
  t605 = extract<63:56>(v8561)
  t606 = extract<55:48>(v8561)
  t607 = extract<47:40>(v8561)
  t608 = extract<39:32>(v8561)
  t609 = extract<31:24>(v8561)
  t610 = extract<23:16>(v8561)
  t611 = extract<15:8>(v8561)
  t612 = extract<63:56>(v8645)
  t613 = extract<55:48>(v8645)
  t614 = extract<47:40>(v8645)
  t615 = extract<39:32>(v8645)
  t616 = extract<31:24>(v8645)
  t617 = extract<23:16>(v8645)
  t618 = extract<15:8>(v8645)
  t619 = extract<63:56>(v8841)
  t620 = extract<55:48>(v8841)
  t621 = extract<47:40>(v8841)
  t622 = extract<39:32>(v8841)
  t623 = extract<31:24>(v8841)
  t624 = extract<23:16>(v8841)
  t625 = extract<15:8>(v8841)
  t626 = extract<63:56>(v8871)
  t627 = extract<55:48>(v8871)
  t628 = extract<47:40>(v8871)
  t629 = extract<39:32>(v8871)
  t630 = extract<31:24>(v8871)
  t631 = extract<23:16>(v8871)
  t632 = extract<15:8>(v8871)
  t633 = extract<7:0>(v9012)
  t634 = (0x2 * extract<7:0>(v9012))
  t635 = (0x3 * extract<7:0>(v9012))
  t636 = (0x4 * extract<7:0>(v9012))
  t637 = (0x5 * extract<7:0>(v9012))
  t638 = (0x6 * extract<7:0>(v9012))
  t639 = (0x7 * extract<7:0>(v9012))
  t640 = (0x8 * extract<7:0>(v9012))
  t641 = (0x9 * extract<7:0>(v9012))
  t642 = (0xa * extract<7:0>(v9012))
  t643 = (0xb * extract<7:0>(v9012))
  t644 = (0xc * extract<7:0>(v9012))
  t645 = (0xd * extract<7:0>(v9012))
  t646 = (0xe * extract<7:0>(v9012))
  t647 = (0xf * extract<7:0>(v9012))
  t648 = (0x10 * extract<7:0>(v9012))
  t649 = (0x11 * extract<7:0>(v9012))
  t650 = (0x12 * extract<7:0>(v9012))
  t651 = (0x13 * extract<7:0>(v9012))
  t652 = (0x14 * extract<7:0>(v9012))
  t653 = (0x15 * extract<7:0>(v9012))
  t654 = (0x16 * extract<7:0>(v9012))
  t655 = (0x17 * extract<7:0>(v9012))
  t656 = (0x18 * extract<7:0>(v9012))
  t657 = (0x19 * extract<7:0>(v9012))
  t658 = (0x1a * extract<7:0>(v9012))
  t659 = (0x1b * extract<7:0>(v9012))
  t660 = (0x1c * extract<7:0>(v9012))
  t661 = (0x1d * extract<7:0>(v9012))
  t662 = (0x1e * extract<7:0>(v9012))
  t663 = (0x1f * extract<7:0>(v9012))
  t664 = (0x20 * extract<7:0>(v9012))
  t665 = (0x21 * extract<7:0>(v9012))
  t666 = (0x22 * extract<7:0>(v9012))
  t667 = (0x23 * extract<7:0>(v9012))
  t668 = (0x24 * extract<7:0>(v9012))
  t669 = (0x25 * extract<7:0>(v9012))
  t670 = (0x26 * extract<7:0>(v9012))
  t671 = (0x27 * extract<7:0>(v9012))
  t672 = (0x28 * extract<7:0>(v9012))
  t673 = (0x29 * extract<7:0>(v9012))
  t674 = (0x2a * extract<7:0>(v9012))
  t675 = (0x2b * extract<7:0>(v9012))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141462df5: mov rax, qword ptr [r12]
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

    // 0x1417461d6: sub rcx, r10
    rcx = v3410;

    // 0x1417461f7: mov rcx, rdx
    rcx = v2948;

    // 0x1417461fd: mov rax, rcx
    rax = v3462;

    // 0x141746210: or rsi, r8
    rsi = v2875;

    // 0x141746213: imul rdx, rsi
    rdx = v3482;

    // 0x14174623e: imul rax, rsi
    rax = v3547;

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

    // 0x1417463b4: add r10, rdx
    r10 = v4034;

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

    // 0x141746672: mov r14, qword ptr [rax + rdx]
    r14 = v4114;

    // 0x141746680: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3659;

    // 0x141746684: mov rax, qword ptr [rax + rdx]
    rax = v4114;

    // 0x1417466ba: imul rsi, r10
    rsi = v4915;

    // 0x1417466de: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2905;

    // 0x1417466f0: add r12, qword ptr [rbp - 0x90]
    r12 = t40;

    // 0x1417466f7: sub r12, r8
    r12 = v4987;

    // 0x141746704: add rax, r12
    rax = t41;

    // 0x14174670e: add rsi, r8
    rsi = v5013;

    // 0x141746711: mov r12, qword ptr [rbp - 0x98]
    r12 = v2937;

    // 0x14174671c: add rsi, rax
    rsi = v5021;

    // 0x141746739: mov rdx, r13
    rdx = v2794;

    // 0x14174674c: imul rax, r10
    rax = v5073;

    // 0x141746784: mov r10, qword ptr [rbp - 0x130]
    r10 = v3389;

    // 0x14174678b: sub rdi, r8
    rdi = v5133;

    // 0x1417467a1: add rax, r8
    rax = v5169;

    // 0x1417467b5: mov r10, r12
    r10 = v5029;

    // 0x1417467b8: add rdi, r9
    rdi = v5187;

    // 0x1417467cc: mov rbx, r11
    rbx = v4885;

    // 0x1417467e2: mov r12, qword ptr [rbp - 0x10]
    r12 = v4124;

    // 0x1417467e6: sub r12, qword ptr [rbp - 0xe8]
    r12 = t42;

    // 0x1417467ed: sub r12, rax
    r12 = t43;

    // 0x1417467fa: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4485;

    // 0x141746801: add rcx, rax
    rcx = t44;

    // 0x141746804: add rcx, r12
    rcx = t45;

    // 0x141746807: mov rsi, rcx
    rsi = v5283;

    // 0x14174680a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4221;

    // 0x141746811: imul rsi, r11
    rsi = t46;

    // 0x141746815: sub r12, rsi
    r12 = t47;

    // 0x141746818: add r12, rax
    r12 = t48;

    // 0x14174681b: mov rax, qword ptr [rbp - 0x88]
    rax = v4511;

    // 0x141746822: add rax, r12
    rax = t49;

    // 0x141746825: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4443;

    // 0x14174682c: imul rax, rdi
    rax = v5317;

    // 0x141746830: add rsi, rax
    rsi = t50;

    // 0x141746837: sub r12, rax
    r12 = t51;

    // 0x141746847: mov r9, qword ptr [rbp - 0x40]
    r9 = v2952;

    // 0x14174685b: sub rcx, rsi
    rcx = t52;

    // 0x14174686a: mov rax, rbx
    rax = v5226;

    // 0x141746871: sub r12, rcx
    r12 = v5350;

    // 0x141746878: add r14, r12
    r14 = t53;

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

    // 0x141746b37: mov r13, r15
    r13 = v6251;

    // 0x141746b41: xor rbx, r14
    rbx = t112;

    // 0x141746b44: imul rbx, r8
    rbx = t113;

    // 0x141746b48: xor rbx, r9
    rbx = t114;

    // 0x141746b4b: sub rbx, r10
    rbx = t115;

    // 0x141746b4e: sub rbx, r11
    rbx = v6289;

    // 0x141746b5b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4498;

    // 0x141746b62: mov r9, rdx
    r9 = v6307;

    // 0x141746b65: xor r9, r8
    r9 = t116;

    // 0x141746b68: imul r9, r8
    r9 = t117;

    // 0x141746b6c: mov rcx, r9
    rcx = v6318;

    // 0x141746b6f: shr rcx, 0x3c
    rcx = t118;

    // 0x141746b73: mov rsi, r9
    rsi = v6318;

    // 0x141746b76: shr rsi, 0x20
    rsi = t119;

    // 0x141746b7a: shr rsi, cl
    rsi = t120;

    // 0x141746b87: add rax, rbx
    rax = t121;

    // 0x141746b8a: xor rsi, r9
    rsi = t122;

    // 0x141746b8d: imul rsi, r8
    rsi = t123;

    // 0x141746b9b: mov r9, rdx
    r9 = v6307;

    // 0x141746b9e: xor r9, r8
    r9 = t124;

    // 0x141746ba1: imul r9, r8
    r9 = t125;

    // 0x141746ba5: mov rcx, r9
    rcx = v6379;

    // 0x141746ba8: shr rcx, 0x3c
    rcx = t126;

    // 0x141746bac: mov rbx, r9
    rbx = v6379;

    // 0x141746baf: shr rbx, 0x20
    rbx = t127;

    // 0x141746bb3: shr rbx, cl
    rbx = t128;

    // 0x141746bb6: xor rbx, r9
    rbx = t129;

    // 0x141746bb9: imul rbx, r8
    rbx = t130;

    // 0x141746bbd: xor rbx, rsi
    rbx = t131;

    // 0x141746bca: xor r8, rbx
    r8 = t132;

    // 0x141746bd7: mov r14, rdx
    r14 = v6307;

    // 0x141746bda: xor r14, rbx
    r14 = t133;

    // 0x141746bdd: imul r14, rbx
    r14 = t134;

    // 0x141746be1: mov rcx, r14
    rcx = v6446;

    // 0x141746be4: shr rcx, 0x3c
    rcx = t135;

    // 0x141746be8: mov r9, r14
    r9 = v6446;

    // 0x141746beb: shr r9, 0x20
    r9 = t136;

    // 0x141746bef: shr r9, cl
    r9 = t137;

    // 0x141746bf2: xor r9, r14
    r9 = t138;

    // 0x141746bf5: imul r9, rbx
    r9 = t139;

    // 0x141746bf9: xor r9, rsi
    r9 = t140;

    // 0x141746c06: mov r14, rdx
    r14 = v6307;

    // 0x141746c09: xor r14, rbx
    r14 = t141;

    // 0x141746c0c: imul r14, rbx
    r14 = t142;

    // 0x141746c10: mov rcx, r14
    rcx = v6504;

    // 0x141746c13: shr rcx, 0x3c
    rcx = t143;

    // 0x141746c17: mov r15, r14
    r15 = v6504;

    // 0x141746c1a: shr r15, 0x20
    r15 = t144;

    // 0x141746c1e: shr r15, cl
    r15 = t145;

    // 0x141746c2b: xor rcx, r9
    rcx = t146;

    // 0x141746c2e: or rcx, r8
    rcx = t147;

    // 0x141746c31: xor r15, r14
    r15 = t148;

    // 0x141746c34: imul r15, rbx
    r15 = t149;

    // 0x141746c38: xor r15, rsi
    r15 = t150;

    // 0x141746c45: xor rbx, r15
    rbx = t151;

    // 0x141746c56: add r8, r10
    r8 = v5841;

    // 0x141746c63: sub r9, r8
    r9 = t152;

    // 0x141746c75: or rbx, rcx
    rbx = t153;

    // 0x141746c8c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5505;

    // 0x141746c95: mov rdi, qword ptr [rbp - 8]
    rdi = v6112;

    // 0x141746c9e: sete r14b
    r14 = t154;

    // 0x141746cac: xor rdx, rbx
    rdx = t155;

    // 0x141746caf: imul rdx, rbx
    rdx = t156;

    // 0x141746cb3: mov rcx, rdx
    rcx = v6701;

    // 0x141746cb6: shr rcx, 0x3c
    rcx = t157;

    // 0x141746cba: mov r15, rdx
    r15 = v6701;

    // 0x141746cbd: shr r15, 0x20
    r15 = t158;

    // 0x141746cc1: shr r15, cl
    r15 = t159;

    // 0x141746cc4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6127;

    // 0x141746cd0: xor r15, rdx
    r15 = t160;

    // 0x141746cd3: imul r15, rbx
    r15 = t161;

    // 0x141746cd7: xor r15, rsi
    r15 = t162;

    // 0x141746ce1: mov rcx, r15
    rcx = v6769;

    // 0x141746ce4: sub rcx, r10
    rcx = t163;

    // 0x141746ce7: sub rcx, r11
    rcx = v6789;

    // 0x141746cea: sub rcx, rax
    rcx = v6797;

    // 0x141746ced: sub rcx, r9
    rcx = v6805;

    // 0x141746cfa: add rax, rcx
    rax = t164;

    // 0x141746cfd: add r8, qword ptr [rbp - 0x140]
    r8 = t165;

    // 0x141746d04: add r8, r9
    r8 = v6831;

    // 0x141746d11: add rcx, r8
    rcx = t166;

    // 0x141746d18: add rcx, rax
    rcx = v6849;

    // 0x141746d29: imul r10, qword ptr [rbp - 0xf8]
    r10 = t167;

    // 0x141746d31: add r10, qword ptr [rbp - 0x10]
    r10 = t168;

    // 0x141746d35: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x141746d3c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4589;

    // 0x141746d43: add rax, rcx
    rax = t169;

    // 0x141746d46: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5235;

    // 0x141746d4a: add rsi, rax
    rsi = t170;

    // 0x141746d4d: add rsi, qword ptr [rbp - 0x28]
    rsi = t171;

    // 0x141746d51: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5387;

    // 0x141746d55: mov rax, qword ptr [rbp - 0x70]
    rax = v5406;

    // 0x141746d59: sub rcx, rax
    rcx = v6924;

    // 0x141746d5c: add rsi, rax
    rsi = v6916;

    // 0x141746d5f: mov rax, qword ptr [rbp - 0x78]
    rax = v5453;

    // 0x141746d68: sub rcx, rax
    rcx = v6928;

    // 0x141746d6f: sub r10, rax
    r10 = v6886;

    // 0x141746d72: add rsi, rax
    rsi = v6936;

    // 0x141746d83: mov r12, qword ptr [rbp - 0x118]
    r12 = v5061;

    // 0x141746da4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4511;

    // 0x141746db3: add r8, rcx
    r8 = v7019;

    // 0x141746db6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4602;

    // 0x141746dc1: sub rsi, rcx
    rsi = t172;

    // 0x141746dc4: mov rax, rsi
    rax = v7050;

    // 0x141746dc7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4221;

    // 0x141746dce: imul rax, r9
    rax = t173;

    // 0x141746dd2: add rcx, rax
    rcx = t174;

    // 0x141746dd5: xor rbx, qword ptr [rbp - 0xd0]
    rbx = t175;

    // 0x141746ddc: sub rbx, rcx
    rbx = t176;

    // 0x141746ddf: mov rdx, rcx
    rdx = v7066;

    // 0x141746de9: mov r11, qword ptr [rbp - 0x120]
    r11 = v4443;

    // 0x141746df0: imul rbx, r11
    rbx = v7081;

    // 0x141746df4: add rax, rbx
    rax = t177;

    // 0x141746dfb: sub rsi, rax
    rsi = t178;

    // 0x141746e18: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5226;

    // 0x141746e1c: mov r13, rdi
    r13 = v7154;

    // 0x141746e27: and rax, qword ptr [rbp - 0xe0]
    rax = t179;

    // 0x141746e2e: sub rax, rdx
    rax = t180;

    // 0x141746e31: sub rax, rbx
    rax = t181;

    // 0x141746e34: sub rax, r13
    rax = v7188;

    // 0x141746e37: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6167;

    // 0x141746e43: add rax, r13
    rax = v7158;

    // 0x141746e4d: sub rsi, rax
    rsi = v7127;

    // 0x141746e50: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6251;

    // 0x141746e6c: mov rsi, r9
    rsi = v7060;

    // 0x141746e6f: imul r13, r9
    r13 = t182;

    // 0x141746e7d: add rcx, r13
    rcx = t183;

    // 0x141746e80: imul rcx, r11
    rcx = v7275;

    // 0x141746e88: sub r13, rcx
    r13 = t184;

    // 0x141746e95: add rcx, r13
    rcx = t185;

    // 0x141746ea3: mov rbx, rdi
    rbx = v7154;

    // 0x141746ea6: sub r13, rcx
    r13 = v7298;

    // 0x141746eb3: add rcx, r13
    rcx = t186;

    // 0x141746ebe: sub r13, rcx
    r13 = v7333;

    // 0x141746ecb: add rcx, r13
    rcx = t187;

    // 0x141746ed6: or r15, qword ptr [rbp - 0x38]
    r15 = v6609;

    // 0x141746eda: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6950;

    // 0x141746ee2: sub r10, rcx
    r10 = v6969;

    // 0x141746ee5: mov rax, qword ptr [rbp - 0x20]
    rax = v6977;

    // 0x141746ee9: add rax, rcx
    rax = v7420;

    // 0x141746ef6: add rcx, rax
    rcx = t188;

    // 0x141746ef9: mov rdx, r14
    rdx = v6751;

    // 0x141746f00: add rcx, r10
    rcx = v7432;

    // 0x141746f03: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x141746f0a: mov rax, qword ptr [rbp - 8]
    rax = v6861;

    // 0x141746f64: add rax, qword ptr [rbp - 0x128]
    rax = t189;

    // 0x141746f6b: add rax, rcx
    rax = t190;

    // 0x141746f72: and rdi, rax
    rdi = t191;

    // 0x141746f75: mov rax, qword ptr [rbp - 0xb0]
    rax = v4498;

    // 0x141746f7c: mov r10, rax
    r10 = v7574;

    // 0x141746f7f: sub r10, rdi
    r10 = t192;

    // 0x141746f82: mov rcx, r11
    rcx = v7102;

    // 0x141746f85: or rcx, rsi
    rcx = t193;

    // 0x141746f88: mov r11, rcx
    r11 = v7588;

    // 0x141746f8b: or r11, rbx
    r11 = v7595;

    // 0x141746f8e: imul r11, r10
    r11 = t194;

    // 0x141746f92: add rdi, r11
    rdi = t195;

    // 0x141746f95: xor r9, qword ptr [rbp - 0xd0]
    r9 = t196;

    // 0x141746f9c: sub r9, rdi
    r9 = t197;

    // 0x141746f9f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6167;

    // 0x141746fa7: add r11, r9
    r11 = v7604;

    // 0x141746faa: sub r10, r11
    r10 = t198;

    // 0x141746fb7: imul r11, rax
    r11 = t199;

    // 0x141746fbb: sub r11, rdi
    r11 = t200;

    // 0x141746fbe: add rdi, r9
    rdi = v7608;

    // 0x141746fc1: sub r11, r9
    r11 = v7659;

    // 0x141746fc8: add rdi, r10
    rdi = v7667;

    // 0x141746fcb: sub r11, r10
    r11 = v7675;

    // 0x141746fd2: add r11, rdi
    r11 = v7687;

    // 0x141746fe3: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3587;

    // 0x141746fea: mov r10, qword ptr [rbp - 0x160]
    r10 = v3600;

    // 0x141746ff1: sub r9, r10
    r9 = t201;

    // 0x141746ffc: or r12, r15
    r12 = v7399;

    // 0x141746fff: mov rax, qword ptr [rbp - 0x170]
    rax = v2873;

    // 0x141747006: or rax, r12
    rax = v7769;

    // 0x141747009: mov rdi, rdx
    rdi = v7440;

    // 0x14174700c: mov rsi, rdx
    rsi = v7440;

    // 0x14174700f: or rdi, rax
    rdi = v7771;

    // 0x141747012: mov r11, rax
    r11 = v7771;

    // 0x141747015: imul rdi, r9
    rdi = v7745;

    // 0x141747019: add rdi, r10
    rdi = t202;

    // 0x14174702d: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x141747045: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6609;

    // 0x14174705b: sub rdi, r9
    rdi = v7840;

    // 0x14174706f: add r9, rax
    r9 = v7816;

    // 0x141747072: add r10, r9
    r10 = v7866;

    // 0x141747086: mov r9, qword ptr [rbp - 0x150]
    r9 = v4524;

    // 0x14174708d: imul rdi, r9
    rdi = t203;

    // 0x141747091: mov r8, qword ptr [rbp - 0x80]
    r8 = v4872;

    // 0x141747095: sub r9, r8
    r9 = t204;

    // 0x141747098: imul r9, r11
    r9 = v7903;

    // 0x14174709c: sub rdi, r8
    rdi = t205;

    // 0x14174709f: sub rdi, r9
    rdi = t206;

    // 0x1417470aa: add rdi, r9
    rdi = v7911;

    // 0x1417470ad: add rdi, r8
    rdi = t207;

    // 0x1417470c5: mov r11, qword ptr [rbp - 0x138]
    r11 = v4241;

    // 0x1417470cc: sub rdi, r11
    rdi = v7975;

    // 0x1417470ee: sub rdi, r11
    rdi = v8005;

    // 0x1417470f1: sub rdi, r9
    rdi = v8009;

    // 0x141747105: add r9, r11
    r9 = v7979;

    // 0x141747108: add r10, r9
    r10 = v8039;

    // 0x141747120: or rcx, rbx
    rcx = v7588;

    // 0x141747123: or rcx, r15
    rcx = v8076;

    // 0x141747130: imul r8, qword ptr [rbp - 0x128]
    r8 = t208;

    // 0x141747138: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5226;

    // 0x14174713c: or rcx, rdx
    rcx = v8083;

    // 0x14174713f: imul rcx, rdi
    rcx = t209;

    // 0x141747143: add r8, rdi
    r8 = t210;

    // 0x141747146: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2813;

    // 0x14174714d: or r9, rbx
    r9 = v7631;

    // 0x141747150: or r9, rdx
    r9 = v8096;

    // 0x141747153: or r9, r12
    r9 = v7762;

    // 0x141747163: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4589;

    // 0x14174716a: imul rsi, rdi
    rsi = t211;

    // 0x14174716e: sub rdi, r15
    rdi = v8144;

    // 0x14174718a: mov r9, qword ptr [rbp - 0x88]
    r9 = v7066;

    // 0x141747191: sub rdi, r9
    rdi = t212;

    // 0x141747194: mov r10, qword ptr [rbp - 0x10]
    r10 = v7104;

    // 0x141747198: sub rdi, r10
    rdi = t213;

    // 0x14174719b: mov r11, qword ptr [rbp - 0x78]
    r11 = v7158;

    // 0x14174719f: sub rdi, r11
    rdi = v8191;

    // 0x1417471a2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7206;

    // 0x1417471a6: sub rdi, rbx
    rdi = v8201;

    // 0x1417471a9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7250;

    // 0x1417471b0: sub rdi, rdx
    rdi = v8211;

    // 0x1417471bd: add r12, rdi
    r12 = t214;

    // 0x1417471ce: sub rdi, r9
    rdi = t215;

    // 0x1417471d1: sub rdi, r10
    rdi = t216;

    // 0x1417471d4: sub rdi, r11
    rdi = v8253;

    // 0x1417471d7: sub rdi, rbx
    rdi = v8261;

    // 0x1417471da: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6609;

    // 0x1417471e2: sub rdi, rdx
    rdi = v8269;

    // 0x1417471e5: sub rdi, r12
    rdi = v8283;

    // 0x1417471f2: add rdx, rdi
    rdx = t217;

    // 0x1417471ff: mov rax, qword ptr [rbp - 0x50]
    rax = v5773;

    // 0x14174720a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6769;

    // 0x141747211: sub r9, rax
    r9 = t218;

    // 0x141747214: sub r9, rdi
    r9 = v8327;

    // 0x141747221: add r10, r9
    r10 = t219;

    // 0x141747224: sub r13, qword ptr [rbp - 0x28]
    r13 = v7366;

    // 0x141747232: add r9, r13
    r9 = t220;

    // 0x141747239: sub r13, r9
    r13 = v8353;

    // 0x141747246: add r14, r13
    r14 = t221;

    // 0x141747249: sub r8, rcx
    r8 = t222;

    // 0x14174724c: mov r13, qword ptr [rbp - 0x58]
    r13 = v7780;

    // 0x141747254: sub rsi, r15
    rsi = v8146;

    // 0x141747257: sub rsi, qword ptr [rbp - 0xb8]
    rsi = v8407;

    // 0x14174726e: or r13, rbx
    r13 = v8277;

    // 0x141747271: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4498;

    // 0x141747278: mov rax, qword ptr [rbp - 0x158]
    rax = v4537;

    // 0x14174727f: sub rbx, rax
    rbx = t223;

    // 0x141747286: add rbx, rax
    rbx = v8448;

    // 0x141747289: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x141747297: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4485;

    // 0x14174729e: mov rax, qword ptr [rbp - 0xd0]
    rax = v4550;

    // 0x1417472a5: sub rbx, rax
    rbx = t224;

    // 0x1417472ac: add rbx, rax
    rbx = v8485;

    // 0x1417472b6: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4563;

    // 0x1417472bd: mov rax, qword ptr [rbp - 0x40]
    rax = v7037;

    // 0x1417472c1: sub rax, rbx
    rax = t225;

    // 0x1417472c8: add rax, rbx
    rax = v8518;

    // 0x1417472d2: add rcx, qword ptr [rbp - 0x20]
    rcx = t226;

    // 0x1417472d6: add rcx, r8
    rcx = v8553;

    // 0x1417472e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v8158;

    // 0x1417472e7: add rsi, rax
    rsi = v8580;

    // 0x1417472ea: add rsi, r15
    rsi = v8140;

    // 0x1417472f4: mov rax, qword ptr [rbp - 0x88]
    rax = v7066;

    // 0x1417472fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7104;

    // 0x1417472ff: add rcx, rax
    rcx = t227;

    // 0x141747302: add rcx, qword ptr [rbp - 0x98]
    rcx = v8613;

    // 0x141747309: add rcx, qword ptr [rbp - 0x90]
    rcx = v8621;

    // 0x141747310: add rcx, r12
    rcx = v8629;

    // 0x141747313: add rdx, rcx
    rdx = v8637;

    // 0x14174731d: mov rax, qword ptr [rbp - 0x50]
    rax = v5773;

    // 0x141747328: add rax, rdi
    rax = v8666;

    // 0x14174732b: mov rcx, rax
    rcx = v8674;

    // 0x14174733b: add rax, r10
    rax = v8686;

    // 0x14174734f: imul rax, qword ptr [rbp - 0xc8]
    rax = t228;

    // 0x141747357: add rax, qword ptr [rbp - 0x130]
    rax = t229;

    // 0x14174735e: add rax, qword ptr [rbp - 0x70]
    rax = t230;

    // 0x141747362: add rax, qword ptr [rbp - 0xc0]
    rax = v8727;

    // 0x141747369: add rax, qword ptr [rbp - 0x68]
    rax = v8735;

    // 0x14174736d: add rax, qword ptr [rbp - 0x28]
    rax = v8743;

    // 0x141747371: add rax, r9
    rax = v8751;

    // 0x141747374: add rax, r14
    rax = v8759;

    // 0x141747381: add rcx, rax
    rcx = t231;

    // 0x141747384: add rcx, qword ptr [rbp - 8]
    rcx = t232;

    // 0x141747388: mov r12, r11
    r12 = v8470;

    // 0x141747392: pop rbp
    rbp = v2057;

    // 0x14041f5c2: mov rsp, r12
    rsp = v8793;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7446;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7707;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7029;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7795;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7954;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8047;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8462;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8499;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8534;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8561;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8590;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8645;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v8821;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v8877;

    // 0x140023674: imul r9, r8
    r9 = t233;

    // 0x140023678: mov r10, r9
    r10 = v8937;

    // 0x14002367b: shr r10, 0x20
    r10 = t234;

    // 0x14002367f: mov rcx, r9
    rcx = v8937;

    // 0x140023682: shr rcx, 0x3c
    rcx = t235;

    // 0x140023686: shr r10, cl
    r10 = t236;

    // 0x140023689: xor r10, r9
    r10 = t237;

    // 0x14002368c: imul r10, r8
    r10 = t238;

    // 0x140023690: xor r10, rdx
    r10 = t239;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t240;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t241;

    // 0x1400236b7: xor rcx, rdx
    rcx = t242;

    // 0x1400236ba: xor rcx, rax
    rcx = t243;

    // 0x1400236c7: imul rax, r10
    rax = t244;

    // 0x1400236d2: sub rdx, rax
    rdx = t245;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x1403a6aa0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141462e06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141462e17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141745f8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141745fb2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33548155f4fd4f5;

    // 0x141745fb8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2813;

    // 0x141745fcb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33548155f4fd4f6;

    // 0x141745fd1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2843;

    // 0x141745fe1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcd87faee3ec1b7ed;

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
    *(bytes<0>*)<sym> = 0xcd87faee3ec1b7ee;

    // 0x141746006: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2905;

    // 0x14174601a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb050c43321f16898;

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
    *(uint8_t*)0x7fff001fed57 = t330;
    *(uint8_t*)0x7fff001fed56 = t331;
    *(uint8_t*)0x7fff001fed55 = t332;
    *(uint8_t*)0x7fff001fed54 = t333;
    *(uint8_t*)0x7fff001fed53 = t334;
    *(uint8_t*)0x7fff001fed52 = t335;
    *(uint8_t*)0x7fff001fed51 = t336;
    *(uint64_t*)0x7fff001fed50 = v3587;

    // 0x141746297: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3659;

    // 0x1417462de: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v3613;

    // 0x141746314: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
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
    *(uint8_t*)0x7fff001fecd7 = t351;
    *(uint8_t*)0x7fff001fecd6 = t352;
    *(uint8_t*)0x7fff001fecd5 = t353;
    *(uint8_t*)0x7fff001fecd4 = t354;
    *(uint8_t*)0x7fff001fecd3 = t355;
    *(uint8_t*)0x7fff001fecd2 = t356;
    *(uint8_t*)0x7fff001fecd1 = t357;
    *(uint64_t*)0x7fff001fecd0 = v3600;

    // 0x14174642b: cmp rsi, rax
    *(bytes<0>*)<sym> = t358;

    // 0x141746436: and eax, r15d
    *(bytes<0>*)<sym> = t359;

    // 0x141746439: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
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
    *(uint8_t*)0x7fff001fed3f = t367;
    *(uint8_t*)0x7fff001fed3e = t368;
    *(uint8_t*)0x7fff001fed3d = t369;
    *(uint8_t*)0x7fff001fed3c = t370;
    *(uint8_t*)0x7fff001fed3b = t371;
    *(uint8_t*)0x7fff001fed3a = t372;
    *(uint8_t*)0x7fff001fed39 = t373;
    *(uint64_t*)0x7fff001fed38 = v4485;

    // 0x141746531: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t374;
    *(uint8_t*)0x7fff001fed86 = t375;
    *(uint8_t*)0x7fff001fed85 = t376;
    *(uint8_t*)0x7fff001fed84 = t377;
    *(uint8_t*)0x7fff001fed83 = t378;
    *(uint8_t*)0x7fff001fed82 = t379;
    *(uint8_t*)0x7fff001fed81 = t380;
    *(uint64_t*)0x7fff001fed80 = v4498;

    // 0x14174653c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4511;

    // 0x14174654a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t381;
    *(uint8_t*)0x7fff001fece6 = t382;
    *(uint8_t*)0x7fff001fece5 = t383;
    *(uint8_t*)0x7fff001fece4 = t384;
    *(uint8_t*)0x7fff001fece3 = t385;
    *(uint8_t*)0x7fff001fece2 = t386;
    *(uint8_t*)0x7fff001fece1 = t387;
    *(uint64_t*)0x7fff001fece0 = v4524;

    // 0x141746558: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t388;
    *(uint8_t*)0x7fff001fecde = t389;
    *(uint8_t*)0x7fff001fecdd = t390;
    *(uint8_t*)0x7fff001fecdc = t391;
    *(uint8_t*)0x7fff001fecdb = t392;
    *(uint8_t*)0x7fff001fecda = t393;
    *(uint8_t*)0x7fff001fecd9 = t394;
    *(uint64_t*)0x7fff001fecd8 = v4537;

    // 0x141746566: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t395;
    *(uint8_t*)0x7fff001fed66 = t396;
    *(uint8_t*)0x7fff001fed65 = t397;
    *(uint8_t*)0x7fff001fed64 = t398;
    *(uint8_t*)0x7fff001fed63 = t399;
    *(uint8_t*)0x7fff001fed62 = t400;
    *(uint8_t*)0x7fff001fed61 = t401;
    *(uint64_t*)0x7fff001fed60 = v4550;

    // 0x141746574: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t402;
    *(uint8_t*)0x7fff001fecce = t403;
    *(uint8_t*)0x7fff001feccd = t404;
    *(uint8_t*)0x7fff001feccc = t405;
    *(uint8_t*)0x7fff001feccb = t406;
    *(uint8_t*)0x7fff001fecca = t407;
    *(uint8_t*)0x7fff001fecc9 = t408;
    *(uint64_t*)0x7fff001fecc8 = v4563;

    // 0x141746582: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t409;
    *(uint8_t*)0x7fff001fed0e = t410;
    *(uint8_t*)0x7fff001fed0d = t411;
    *(uint8_t*)0x7fff001fed0c = t412;
    *(uint8_t*)0x7fff001fed0b = t413;
    *(uint8_t*)0x7fff001fed0a = t414;
    *(uint8_t*)0x7fff001fed09 = t415;
    *(uint64_t*)0x7fff001fed08 = v4576;

    // 0x141746590: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t416;
    *(uint8_t*)0x7fff001fed4e = t417;
    *(uint8_t*)0x7fff001fed4d = t418;
    *(uint8_t*)0x7fff001fed4c = t419;
    *(uint8_t*)0x7fff001fed4b = t420;
    *(uint8_t*)0x7fff001fed4a = t421;
    *(uint8_t*)0x7fff001fed49 = t422;
    *(uint64_t*)0x7fff001fed48 = v4589;

    // 0x14174659e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t423;
    *(uint8_t*)0x7fff001feda6 = t424;
    *(uint8_t*)0x7fff001feda5 = t425;
    *(uint8_t*)0x7fff001feda4 = t426;
    *(uint8_t*)0x7fff001feda3 = t427;
    *(uint8_t*)0x7fff001feda2 = t428;
    *(uint8_t*)0x7fff001feda1 = t429;
    *(uint64_t*)0x7fff001feda0 = v4602;

    // 0x1417465b0: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t395;
    *(uint8_t*)0x7fff001fed26 = t396;
    *(uint8_t*)0x7fff001fed25 = t397;
    *(uint8_t*)0x7fff001fed24 = t398;
    *(uint8_t*)0x7fff001fed23 = t399;
    *(uint8_t*)0x7fff001fed22 = t400;
    *(uint8_t*)0x7fff001fed21 = t401;
    *(uint64_t*)0x7fff001fed20 = v4550;

    // 0x1417465bf: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v4632;

    // 0x1417465c7: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = t388;
    *(uint8_t*)0x7fff001fed26 = t389;
    *(uint8_t*)0x7fff001fed25 = t390;
    *(uint8_t*)0x7fff001fed24 = t391;
    *(uint8_t*)0x7fff001fed23 = t392;
    *(uint8_t*)0x7fff001fed22 = t393;
    *(uint8_t*)0x7fff001fed21 = t394;
    *(uint64_t*)0x7fff001fed20 = v4537;

    // 0x1417465cf: mov qword ptr [rax + rcx], r9
    *(uint64_t*)0x7fff001fed20 = v4511;

    // 0x1417465de: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t437;
    *(uint8_t*)0x7fff001fed26 = t438;
    *(uint8_t*)0x7fff001fed25 = t439;
    *(uint8_t*)0x7fff001fed24 = t440;
    *(uint8_t*)0x7fff001fed23 = t441;
    *(uint8_t*)0x7fff001fed22 = t442;
    *(uint8_t*)0x7fff001fed21 = t443;
    *(uint64_t*)0x7fff001fed20 = v4671;

    // 0x1417465e6: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fed27 = t416;
    *(uint8_t*)0x7fff001fed26 = t417;
    *(uint8_t*)0x7fff001fed25 = t418;
    *(uint8_t*)0x7fff001fed24 = t419;
    *(uint8_t*)0x7fff001fed23 = t420;
    *(uint8_t*)0x7fff001fed22 = t421;
    *(uint8_t*)0x7fff001fed21 = t422;
    *(uint64_t*)0x7fff001fed20 = v4589;

    // 0x1417465ee: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fed27 = t402;
    *(uint8_t*)0x7fff001fed26 = t403;
    *(uint8_t*)0x7fff001fed25 = t404;
    *(uint8_t*)0x7fff001fed24 = t405;
    *(uint8_t*)0x7fff001fed23 = t406;
    *(uint8_t*)0x7fff001fed22 = t407;
    *(uint8_t*)0x7fff001fed21 = t408;
    *(uint64_t*)0x7fff001fed20 = v4563;

    // 0x1417465f6: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fed27 = t409;
    *(uint8_t*)0x7fff001fed26 = t410;
    *(uint8_t*)0x7fff001fed25 = t411;
    *(uint8_t*)0x7fff001fed24 = t412;
    *(uint8_t*)0x7fff001fed23 = t413;
    *(uint8_t*)0x7fff001fed22 = t414;
    *(uint8_t*)0x7fff001fed21 = t415;
    *(uint64_t*)0x7fff001fed20 = v4576;

    // 0x141746635: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed20 = v4788;

    // 0x141746641: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fed27 = t444;
    *(uint8_t*)0x7fff001fed26 = t445;
    *(uint8_t*)0x7fff001fed25 = t446;
    *(uint8_t*)0x7fff001fed24 = t447;
    *(uint8_t*)0x7fff001fed23 = t448;
    *(uint8_t*)0x7fff001fed22 = t449;
    *(uint8_t*)0x7fff001fed21 = t450;
    *(uint64_t*)0x7fff001fed20 = v4114;

    // 0x141746661: cmp r14, rax
    *(bytes<0>*)<sym> = 0x56ee0c295313245e;

    // 0x141746688: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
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
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v5201;

    // 0x1417467de: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5235;

    // 0x141746833: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t458;
    *(uint8_t*)0x7fff001fee0e = t459;
    *(uint8_t*)0x7fff001fee0d = t460;
    *(uint8_t*)0x7fff001fee0c = t461;
    *(uint8_t*)0x7fff001fee0b = t462;
    *(uint8_t*)0x7fff001fee0a = t463;
    *(uint8_t*)0x7fff001fee09 = t464;
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x14174685e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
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
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v5434;

    // 0x14174687b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t479;
    *(uint8_t*)0x7fff001fedbe = t480;
    *(uint8_t*)0x7fff001fedbd = t481;
    *(uint8_t*)0x7fff001fedbc = t482;
    *(uint8_t*)0x7fff001fedbb = t483;
    *(uint8_t*)0x7fff001fedba = t484;
    *(uint8_t*)0x7fff001fedb9 = t485;
    *(uint64_t*)0x7fff001fedb8 = v5453;

    // 0x1417468a6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5505;

    // 0x1417468b7: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x52;
    *(uint8_t*)0x7fff001fed1e = 0x26;
    *(uint8_t*)0x7fff001fed1d = 0x5e;
    *(uint8_t*)0x7fff001fed1c = 0xbe;
    *(uint8_t*)0x7fff001fed1b = 0x8d;
    *(uint8_t*)0x7fff001fed1a = 0x57;
    *(uint8_t*)0x7fff001fed19 = 0xff;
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
    *(uint32_t*)0x7fff001fed20 = 0x4f1a8c64;

    // 0x141746b3a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6251;

    // 0x141746c6a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6609;

    // 0x141746cc8: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint8_t*)0x7fff001fed28 = 0xff;
    *(uint8_t*)0x7fff001fed27 = 0x1a;
    *(uint8_t*)0x7fff001fed26 = 0x9;
    *(uint8_t*)0x7fff001fed25 = 0x77;
    *(uint8_t*)0x7fff001fed24 = 0xa8;
    *(uint8_t*)0x7fff001fed23 = 0x3e;
    *(uint8_t*)0x7fff001fed22 = 0xe2;
    *(uint8_t*)0x7fff001fed21 = 0x54;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffff1a0977a83ee254e4;

    // 0x141746cda: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t486;
    *(uint8_t*)0x7fff001fed8e = t487;
    *(uint8_t*)0x7fff001fed8d = t488;
    *(uint8_t*)0x7fff001fed8c = t489;
    *(uint8_t*)0x7fff001fed8b = t490;
    *(uint8_t*)0x7fff001fed8a = t491;
    *(uint8_t*)0x7fff001fed89 = t492;
    *(uint64_t*)0x7fff001fed88 = v6769;

    // 0x141746d1b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t493;
    *(uint8_t*)0x7fff001fee2e = t494;
    *(uint8_t*)0x7fff001fee2d = t495;
    *(uint8_t*)0x7fff001fee2c = t496;
    *(uint8_t*)0x7fff001fee2b = t497;
    *(uint8_t*)0x7fff001fee2a = t498;
    *(uint8_t*)0x7fff001fee29 = t499;
    *(uint64_t*)0x7fff001fee28 = v6861;

    // 0x141746d6b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v6950;

    // 0x141746d75: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v6977;

    // 0x141746dbd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v7037;

    // 0x141746de2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t521;
    *(uint8_t*)0x7fff001fedae = t522;
    *(uint8_t*)0x7fff001fedad = t523;
    *(uint8_t*)0x7fff001fedac = t524;
    *(uint8_t*)0x7fff001fedab = t525;
    *(uint8_t*)0x7fff001fedaa = t526;
    *(uint8_t*)0x7fff001feda9 = t527;
    *(uint64_t*)0x7fff001feda8 = v7066;

    // 0x141746df7: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v7104;

    // 0x141746e23: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7158;

    // 0x141746e3f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7206;

    // 0x141746e46: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7221;

    // 0x141746e5b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7250;

    // 0x141746e84: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t535;
    *(uint8_t*)0x7fff001fedc6 = t536;
    *(uint8_t*)0x7fff001fedc5 = t537;
    *(uint8_t*)0x7fff001fedc4 = t538;
    *(uint8_t*)0x7fff001fedc3 = t539;
    *(uint8_t*)0x7fff001fedc2 = t540;
    *(uint8_t*)0x7fff001fedc1 = t541;
    *(uint64_t*)0x7fff001fedc0 = v7283;

    // 0x141746e9c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7316;

    // 0x141746eba: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7351;

    // 0x141746ed2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7384;

    // 0x141746f0e: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t542;
    *(uint8_t*)0x7fff001fee46 = t543;
    *(uint8_t*)0x7fff001fee45 = t544;
    *(uint8_t*)0x7fff001fee44 = t545;
    *(uint8_t*)0x7fff001fee43 = t546;
    *(uint8_t*)0x7fff001fee42 = t547;
    *(uint8_t*)0x7fff001fee41 = t548;
    *(uint64_t*)0x7fff001fee40 = v7456;

    // 0x141746f11: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
    *(uint64_t*)0x7fff001fee48 = v7446;

    // 0x141746f56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x9e;
    *(uint8_t*)0x7fff001fee1e = 0x4;
    *(uint8_t*)0x7fff001fee1d = 0xd9;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0x51;
    *(uint8_t*)0x7fff001fee19 = 0x75;
    *(uint64_t*)0x7fff001fee18 = v7520;

    // 0x141746f6e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t556;
    *(uint8_t*)0x7fff001fee16 = t557;
    *(uint8_t*)0x7fff001fee15 = t558;
    *(uint8_t*)0x7fff001fee14 = t559;
    *(uint8_t*)0x7fff001fee13 = t560;
    *(uint8_t*)0x7fff001fee12 = t561;
    *(uint8_t*)0x7fff001fee11 = t562;
    *(uint64_t*)0x7fff001fee10 = v7548;

    // 0x141746fd5: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t563;
    *(uint8_t*)0x7fff001fee76 = t564;
    *(uint8_t*)0x7fff001fee75 = t565;
    *(uint8_t*)0x7fff001fee74 = t566;
    *(uint8_t*)0x7fff001fee73 = t567;
    *(uint8_t*)0x7fff001fee72 = t568;
    *(uint8_t*)0x7fff001fee71 = t569;
    *(uint64_t*)0x7fff001fee70 = v7707;

    // 0x141746fd9: mov qword ptr [r14 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7029;

    // 0x14174701c: mov qword ptr [r14 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t570;
    *(uint8_t*)0x7fff001feece = t571;
    *(uint8_t*)0x7fff001feecd = t572;
    *(uint8_t*)0x7fff001feecc = t573;
    *(uint8_t*)0x7fff001feecb = t574;
    *(uint8_t*)0x7fff001feeca = t575;
    *(uint8_t*)0x7fff001feec9 = t576;
    *(uint64_t*)0x7fff001feec8 = v7795;

    // 0x141747075: mov qword ptr [r14 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7874;

    // 0x1417470a2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7780;

    // 0x1417470b0: mov qword ptr [r14 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t577;
    *(uint8_t*)0x7fff001fef2e = t578;
    *(uint8_t*)0x7fff001fef2d = t579;
    *(uint8_t*)0x7fff001fef2c = t580;
    *(uint8_t*)0x7fff001fef2b = t581;
    *(uint8_t*)0x7fff001fef2a = t582;
    *(uint8_t*)0x7fff001fef29 = t583;
    *(uint64_t*)0x7fff001fef28 = v7954;

    // 0x14174710b: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8047;

    // 0x141747175: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8158;

    // 0x141747290: mov qword ptr [r11 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t584;
    *(uint8_t*)0x7fff001fef3e = t585;
    *(uint8_t*)0x7fff001fef3d = t586;
    *(uint8_t*)0x7fff001fef3c = t587;
    *(uint8_t*)0x7fff001fef3b = t588;
    *(uint8_t*)0x7fff001fef3a = t589;
    *(uint8_t*)0x7fff001fef39 = t590;
    *(uint64_t*)0x7fff001fef38 = v8462;

    // 0x1417472af: mov qword ptr [r11 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t591;
    *(uint8_t*)0x7fff001fef46 = t592;
    *(uint8_t*)0x7fff001fef45 = t593;
    *(uint8_t*)0x7fff001fef44 = t594;
    *(uint8_t*)0x7fff001fef43 = t595;
    *(uint8_t*)0x7fff001fef42 = t596;
    *(uint8_t*)0x7fff001fef41 = t597;
    *(uint64_t*)0x7fff001fef40 = v8499;

    // 0x1417472cb: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v8534;

    // 0x1417472d9: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t605;
    *(uint8_t*)0x7fff001fef96 = t606;
    *(uint8_t*)0x7fff001fef95 = t607;
    *(uint8_t*)0x7fff001fef94 = t608;
    *(uint8_t*)0x7fff001fef93 = t609;
    *(uint8_t*)0x7fff001fef92 = t610;
    *(uint8_t*)0x7fff001fef91 = t611;
    *(uint64_t*)0x7fff001fef90 = v8561;

    // 0x1417472ed: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8590;

    // 0x141747316: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
    *(uint64_t*)0x7fff001fefb0 = v8645;

    // 0x14174733e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe9;
    *(uint8_t*)0x7fff001fefde = 0x7a;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xee;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x83;
    *(uint64_t*)0x7fff001fefd8 = v8694;

    // 0x14041f5c5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14041f5ca;

    // 0x14041f5d2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14041f5d6;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v8841;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v8871;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x78ec717f1e9c3624: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t633;
    *(uint8_t*)0x7841b544f84c5414 = t633;

    // 0x78ec717f1e9c3626: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t634;
    *(uint8_t*)0x7841b544f84c5414 = t634;

    // 0x78ec717f1e9c3628: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t635;
    *(uint8_t*)0x7841b544f84c5414 = t635;

    // 0x78ec717f1e9c362a: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t636;
    *(uint8_t*)0x7841b544f84c5414 = t636;

    // 0x78ec717f1e9c362c: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t637;
    *(uint8_t*)0x7841b544f84c5414 = t637;

    // 0x78ec717f1e9c362e: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t638;
    *(uint8_t*)0x7841b544f84c5414 = t638;

    // 0x78ec717f1e9c3630: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t639;
    *(uint8_t*)0x7841b544f84c5414 = t639;

    // 0x78ec717f1e9c3632: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t640;
    *(uint8_t*)0x7841b544f84c5414 = t640;

    // 0x78ec717f1e9c3634: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t641;
    *(uint8_t*)0x7841b544f84c5414 = t641;

    // 0x78ec717f1e9c3636: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t642;
    *(uint8_t*)0x7841b544f84c5414 = t642;

    // 0x78ec717f1e9c3638: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t643;
    *(uint8_t*)0x7841b544f84c5414 = t643;

    // 0x78ec717f1e9c363a: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t644;
    *(uint8_t*)0x7841b544f84c5414 = t644;

    // 0x78ec717f1e9c363c: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t645;
    *(uint8_t*)0x7841b544f84c5414 = t645;

    // 0x78ec717f1e9c363e: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t646;
    *(uint8_t*)0x7841b544f84c5414 = t646;

    // 0x78ec717f1e9c3640: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t647;
    *(uint8_t*)0x7841b544f84c5414 = t647;

    // 0x78ec717f1e9c3642: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t648;
    *(uint8_t*)0x7841b544f84c5414 = t648;

    // 0x78ec717f1e9c3644: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t649;
    *(uint8_t*)0x7841b544f84c5414 = t649;

    // 0x78ec717f1e9c3646: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t650;
    *(uint8_t*)0x7841b544f84c5414 = t650;

    // 0x78ec717f1e9c3648: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t651;
    *(uint8_t*)0x7841b544f84c5414 = t651;

    // 0x78ec717f1e9c364a: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t652;
    *(uint8_t*)0x7841b544f84c5414 = t652;

    // 0x78ec717f1e9c364c: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t653;
    *(uint8_t*)0x7841b544f84c5414 = t653;

    // 0x78ec717f1e9c364e: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t654;
    *(uint8_t*)0x7841b544f84c5414 = t654;

    // 0x78ec717f1e9c3650: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t655;
    *(uint8_t*)0x7841b544f84c5414 = t655;

    // 0x78ec717f1e9c3652: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t656;
    *(uint8_t*)0x7841b544f84c5414 = t656;

    // 0x78ec717f1e9c3654: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t657;
    *(uint8_t*)0x7841b544f84c5414 = t657;

    // 0x78ec717f1e9c3656: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t658;
    *(uint8_t*)0x7841b544f84c5414 = t658;

    // 0x78ec717f1e9c3658: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t659;
    *(uint8_t*)0x7841b544f84c5414 = t659;

    // 0x78ec717f1e9c365a: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t660;
    *(uint8_t*)0x7841b544f84c5414 = t660;

    // 0x78ec717f1e9c365c: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t661;
    *(uint8_t*)0x7841b544f84c5414 = t661;

    // 0x78ec717f1e9c365e: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t662;
    *(uint8_t*)0x7841b544f84c5414 = t662;

    // 0x78ec717f1e9c3660: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t663;
    *(uint8_t*)0x7841b544f84c5414 = t663;

    // 0x78ec717f1e9c3662: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t664;
    *(uint8_t*)0x7841b544f84c5414 = t664;

    // 0x78ec717f1e9c3664: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t665;
    *(uint8_t*)0x7841b544f84c5414 = t665;

    // 0x78ec717f1e9c3666: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t666;
    *(uint8_t*)0x7841b544f84c5414 = t666;

    // 0x78ec717f1e9c3668: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t667;
    *(uint8_t*)0x7841b544f84c5414 = t667;

    // 0x78ec717f1e9c366a: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t668;
    *(uint8_t*)0x7841b544f84c5414 = t668;

    // 0x78ec717f1e9c366c: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t669;
    *(uint8_t*)0x7841b544f84c5414 = t669;

    // 0x78ec717f1e9c366e: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t670;
    *(uint8_t*)0x7841b544f84c5414 = t670;

    // 0x78ec717f1e9c3670: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t671;
    *(uint8_t*)0x7841b544f84c5414 = t671;

    // 0x78ec717f1e9c3672: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t672;
    *(uint8_t*)0x7841b544f84c5414 = t672;

    // 0x78ec717f1e9c3674: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t673;
    *(uint8_t*)0x7841b544f84c5414 = t673;

    // 0x78ec717f1e9c3676: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t674;
    *(uint8_t*)0x7841b544f84c5414 = t674;

    // 0x78ec717f1e9c3678: add byte ptr [rax], al
    *(uint8_t*)0x7841b544f84c5414 = t675;
    *(uint8_t*)0x7841b544f84c5414 = t675;
```
