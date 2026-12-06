# Devirtualized pseudocode — chain bdll_18039ea0d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039ea0d` |
| seed | `0x51abf0a837502cdb` |
| insns_emulated | `3408` |
| expected_insns | `988` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6818b9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 974 |
| raw mem_writes | 5985 |
| stmts after lifting | 2469 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 620 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6818bb
```

## CSE common sub-expressions

```
    t1 = (v2955 + v2059)
    t2 = (v2919 - v2885)
    t3 = concat(extract<63:8>(v2247), 0x0)
    t4 = concat(extract<63:8>(v2247), 0x1)
    t5 = (v2887 - v2885)
    t6 = (v3200 + v3193)
    t7 = (v3219 - v3187)
    t8 = (v3235 + v3227)
    t9 = (v3187 + v2885)
   t10 = (v3736 ^ v3732)
   t11 = (v3738 * v3732)
   t12 = (v3749 >> 0x3c)
   t13 = (v3758 >> 0x20)
   t14 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t15 = (v3776 ^ v3774)
   t16 = (v3778 * v3774)
   t17 = (v3789 >> 0x3c)
   t18 = (v3798 >> 0x20)
   t19 = (v3800 >> (zext<64>(extract<7:0>(v3791)) & 0x3f))
   t20 = (v3767 ^ v3745)
   t21 = (v3814 * v3732)
   t22 = (v3807 ^ v3785)
   t23 = (v3825 * v3774)
   t24 = (v3832 ^ v3821)
   t25 = (v3843 ^ v3836)
   t26 = (v3854 ^ v3852)
   t27 = (v3856 * v3852)
   t28 = (v3867 >> 0x3c)
   t29 = (v3876 >> 0x20)
   t30 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t31 = (v3885 ^ v3863)
   t32 = (v3892 * v3852)
   t33 = (v3899 ^ v3821)
   t34 = (v3910 ^ v3903)
   t35 = (v3921 ^ v3919)
   t36 = (v3934 * v3919)
   t37 = (v3945 >> 0x3c)
   t38 = (v3954 >> 0x20)
   t39 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t40 = (v3912 | v3845)
   t41 = (v3963 ^ v3941)
   t42 = (v3977 * v3919)
   t43 = (v3984 ^ v3821)
   t44 = (v3995 ^ v3988)
   t45 = (v3997 | v3970)
   t46 = concat(0x0, ((v4110 == 1) ? 0x1 : 0x0))
   t47 = (v4120 ^ v4118)
   t48 = (v4122 * v4118)
   t49 = (v4133 >> 0x3c)
   t50 = (v4142 >> 0x20)
   t51 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t52 = zext<?>(v4158)
   t53 = (v4151 ^ v4129)
   t54 = (v4179 * v4118)
   t55 = (v4186 ^ v3821)
   t56 = (v4405 + v4190)
   t57 = (v4407 + v4397)
   t58 = (v4415 * v4166)
   t59 = (v4397 - v4423)
   t60 = (v4446 + v4438)
   t61 = (v4438 + v4643)
   t62 = (v4661 - v4473)
   t63 = (v4682 + v4674)
   t64 = (v4709 - v4696)
   t65 = (v4761 + v4711)
   t66 = (v4438 + v5094)
   t67 = (v5112 - v4473)
   t68 = (v5128 - v4942)
   t69 = (v5144 + v5136)
   t70 = (v5177 + v4423)
   t71 = (v5185 + v4696)
   t72 = (v5193 + v4942)
   t73 = (v5209 + v5201)
   t74 = (v5242 + v2959)
   t75 = (v5289 + v5359)
   t76 = (v5384 * v5386)
   t77 = (v5410 | v4159)
   t78 = (v5430 | v5412)
   t79 = (v5450 * v5386)
   t80 = (v5458 * v5456)
   t81 = (v5460 + v5388)
   t82 = (v5452 * v5382)
   t83 = (v5476 * v5386)
   t84 = (v5478 + v2885)
   t85 = (v5482 + v5472)
   t86 = (v5456 * v5386)
   t87 = (v5498 + v5472)
   t88 = (v5464 + v5510)
   t89 = (v5502 - v5510)
   t90 = (v5553 * v2872)
   t91 = zext<?>(v5559)
   t92 = zext<?>(v5562)
   t93 = zext<?>(v5570)
   t94 = zext<?>(v5573)
   t95 = zext<?>(v5582)
   t96 = zext<?>(v5587)
   t97 = zext<?>(v5596)
   t98 = zext<?>(v5601)
   t99 = zext<?>(v5609)
  t100 = zext<?>(v5619)
  t101 = (v5628 * v5630)
  t102 = (v5630 * v5647)
  t103 = zext<?>(v5655)
  t104 = zext<?>(v5658)
  t105 = zext<?>(v5666)
  t106 = zext<?>(v5674)
  t107 = zext<?>(v5689)
  t108 = zext<?>(v5697)
  t109 = zext<?>(v5707)
  t110 = (v5386 >> 0x17)
  t111 = zext<?>(v5722)
  t112 = zext<?>(v5725)
  t113 = (v5740 >> 0x17)
  t114 = zext<?>(v5749)
  t115 = zext<?>(v5752)
  t116 = concat(0x0, (((~(v5769) & ~(v5773)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5777)
  t118 = zext<?>(v5788)
  t119 = zext<?>(v5803)
  t120 = zext<?>(v5820)
  t121 = zext<?>(v5823)
  t122 = zext<?>(v5832)
  t123 = concat(0x0, (((~(v5849) & ~(v5853)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5883)
  t126 = zext<?>(v5894)
  t127 = zext<?>(v5909)
  t128 = zext<?>(v5923)
  t129 = zext<?>(v5928)
  t130 = zext<?>(v5943)
  t131 = concat(0x0, (((~(v5960) & ~(v5964)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5975)
  t133 = zext<?>(v5984)
  t134 = zext<?>(v5995)
  t135 = (v5985 << 0x17)
  t136 = (v6003 | v5708)
  t137 = (v6017 >> 0x2e)
  t138 = (v5555 >> 0x2e)
  t139 = zext<?>(v6044)
  t140 = zext<?>(v6047)
  t141 = concat(0x0, (((~(v6073) & ~(v6077)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6081)
  t143 = concat(0x0, ((v6102 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6106)
  t145 = zext<?>(v6114)
  t146 = concat(0x0, (((~(v6133) & ~(v6137)) == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((v6153 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6157)
  t149 = zext<?>(v6165)
  t150 = concat(0x0, (((~(v6182) & ~(v6186)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6207)
  t152 = zext<?>(v6210)
  t153 = zext<?>(v6219)
  t154 = concat(0x0, ((v6240 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6244)
  t156 = zext<?>(v6252)
  t157 = concat(0x0, (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((v6330 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6334)
  t160 = zext<?>(v6342)
  t161 = zext<?>(v6350)
  t162 = zext<?>(v6359)
  t163 = zext<?>(v6368)
  t164 = zext<?>(v6377)
  t165 = zext<?>(v6386)
  t166 = zext<?>(v6395)
  t167 = (v6404 & v6010)
  t168 = (v6396 << 0x2e)
  t169 = (v6406 + v5649)
  t170 = (v6420 + v6413)
  t171 = (v6436 * v2870)
  t172 = (v6428 * v6455)
  t173 = (v6461 + v6457)
  t174 = (v6443 - v6457)
  t175 = (v6447 - v6457)
  t176 = (v6463 + v6489)
  t177 = (v6479 - v6489)
  t178 = (v6471 - v6489)
  t179 = (v6493 + v6519)
  t180 = (v6509 - v6519)
  t181 = (v6566 * v6568)
  t182 = (v6574 * v6568)
  t183 = (v6580 * v6576)
  t184 = (v6582 + v6570)
  t185 = (v6594 * v6576)
  t186 = (v6602 * v6600)
  t187 = (v6608 * v6568)
  t188 = (v6619 - v6621)
  t189 = (v6680 + v6621)
  t190 = (v6692 * v6684)
  t191 = (v6604 + v6596)
  t192 = (v6694 + v6698)
  t193 = (v6596 - v6716)
  t194 = (v6720 + v6615)
  t195 = (v6698 + v6736)
  t196 = (v6738 - v6716)
  t197 = (v6716 + v6586)
  t198 = (v6776 - v6792)
  t199 = (v6784 + v6792)
  t200 = (v6841 * v6843)
  t201 = (v6849 * v6843)
  t202 = (v6857 * v6855)
  t203 = (v6859 + v6845)
  t204 = (v6851 * v6839)
  t205 = (v6875 * v6843)
  t206 = (v6843 * v6855)
  t207 = (v6877 + v6885)
  t208 = (v6887 + v6871)
  t209 = (v6881 + v6871)
  t210 = (v6863 + v6911)
  t211 = (v6903 - v6911)
  t212 = concat(extract<63:8>(v6911), 0x0)
  t213 = concat(0x29017deac42575, ((v4110 == 0) ? 0x1 : 0x0))
  t214 = concat(0x29017deac42575, (((v4110 == 0) ? 0x1 : 0x0) & 0xc8))
  t215 = zext<?>(v6991)
  t216 = (v6983 | v6992)
  t217 = (v6885 - v7001)
  t218 = (v7011 * v7003)
  t219 = (v7018 + v7001)
  t220 = (v7052 - v7045)
  t221 = (v7062 + v7054)
  t222 = (v7078 + v7072)
  t223 = (v7144 * v6455)
  t224 = (v7158 * v6455)
  t225 = (v7166 * v7152)
  t226 = (v7297 + v7295)
  t227 = (v7160 + v7295)
  t228 = (v7337 + v7299)
  t229 = (v7339 + v7349)
  t230 = (v7365 - v7154)
  t231 = (v7405 + v7397)
  t232 = (v7415 + v7154)
  t233 = (v7427 - v7419)
  t234 = (v7437 + v7429)
  t235 = (v7461 - v7453)
  t236 = (v7471 + v7453)
  t237 = (v7357 * v4159)
  t238 = (v7375 - v7504)
  t239 = (v7510 + v7518)
  t240 = (v7546 + v7538)
  t241 = (v7556 + v7504)
  t242 = (v7580 + v7572)
  t243 = (v7671 + v7174)
  t244 = (v7673 - v7683)
  t245 = (v7695 + v7687)
  t246 = (v7717 + v7709)
  t247 = (v7709 - v7727)
  t248 = (v7741 + v7739)
  t249 = (v7307 + v7683)
  t250 = (v7763 + v7727)
  t251 = (v7787 + v7779)
  t252 = (v7789 + v5223)
  t253 = (v8023 * v8021)
  t254 = (v8029 >> 0x20)
  t255 = (v8038 >> 0x3c)
  t256 = (v8031 >> (zext<64>(extract<7:0>(v8040)) & 0x3f))
  t257 = (v8025 ^ v8047)
  t258 = (v8085 * v8021)
  t259 = (v8092 ^ v7859)
  t260 = (v8147 * v8096)
  t261 = (v8153 ^ v8149)
  t262 = zext<?>(v8175)
  t263 = (v8185 * v8096)
  t264 = (v8191 ^ v8187)
  t265 = (((~(v8240) & ~(v8244)) == 1) ? v8193 : v8236)
  t266 = (v8248 * v8096)
  t267 = (v8254 ^ v7859)
  t268 = (v8267 ^ v8250)
  t269 = (v8281 * v8096)
  t270 = (v8287 - v8283)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2844)
  t356 = extract<55:48>(v2844)
  t357 = extract<47:40>(v2844)
  t358 = extract<39:32>(v2844)
  t359 = extract<31:24>(v2844)
  t360 = extract<23:16>(v2844)
  t361 = extract<15:8>(v2844)
  t362 = extract<63:56>(v2872)
  t363 = extract<55:48>(v2872)
  t364 = extract<47:40>(v2872)
  t365 = extract<39:32>(v2872)
  t366 = extract<31:24>(v2872)
  t367 = extract<23:16>(v2872)
  t368 = extract<15:8>(v2872)
  t369 = extract<63:56>(v2959)
  t370 = extract<55:48>(v2959)
  t371 = extract<47:40>(v2959)
  t372 = extract<39:32>(v2959)
  t373 = extract<31:24>(v2959)
  t374 = extract<23:16>(v2959)
  t375 = extract<15:8>(v2959)
  t376 = extract<63:56>(v2978)
  t377 = extract<55:48>(v2978)
  t378 = extract<47:40>(v2978)
  t379 = extract<39:32>(v2978)
  t380 = extract<31:24>(v2978)
  t381 = extract<23:16>(v2978)
  t382 = extract<15:8>(v2978)
  t383 = extract<63:56>(v2991)
  t384 = extract<55:48>(v2991)
  t385 = extract<47:40>(v2991)
  t386 = extract<39:32>(v2991)
  t387 = extract<31:24>(v2991)
  t388 = extract<23:16>(v2991)
  t389 = extract<15:8>(v2991)
  t390 = extract<63:56>(v3004)
  t391 = extract<55:48>(v3004)
  t392 = extract<47:40>(v3004)
  t393 = extract<39:32>(v3004)
  t394 = extract<31:24>(v3004)
  t395 = extract<23:16>(v3004)
  t396 = extract<15:8>(v3004)
  t397 = extract<63:56>(v2885)
  t398 = extract<55:48>(v2885)
  t399 = extract<47:40>(v2885)
  t400 = extract<39:32>(v2885)
  t401 = extract<31:24>(v2885)
  t402 = extract<23:16>(v2885)
  t403 = extract<15:8>(v2885)
  t404 = extract<63:56>(v3597)
  t405 = extract<55:48>(v3597)
  t406 = extract<47:40>(v3597)
  t407 = extract<39:32>(v3597)
  t408 = extract<31:24>(v3597)
  t409 = extract<23:16>(v3597)
  t410 = extract<15:8>(v3597)
  t411 = extract<63:56>(v3616)
  t412 = extract<55:48>(v3616)
  t413 = extract<47:40>(v3616)
  t414 = extract<39:32>(v3616)
  t415 = extract<31:24>(v3616)
  t416 = extract<23:16>(v3616)
  t417 = extract<15:8>(v3616)
  t418 = extract<63:56>(v2870)
  t419 = extract<55:48>(v2870)
  t420 = extract<47:40>(v2870)
  t421 = extract<39:32>(v2870)
  t422 = extract<31:24>(v2870)
  t423 = extract<23:16>(v2870)
  t424 = extract<15:8>(v2870)
  t425 = ((v4110 == 0) ? 0x1 : 0x0)
  t426 = (extract<31:0>(v4112) & 0x1)
  t427 = extract<63:56>(v4159)
  t428 = extract<55:48>(v4159)
  t429 = extract<47:40>(v4159)
  t430 = extract<39:32>(v4159)
  t431 = extract<31:24>(v4158)
  t432 = extract<23:16>(v4158)
  t433 = extract<15:8>(v4158)
  t434 = extract<63:56>(v4190)
  t435 = extract<55:48>(v4190)
  t436 = extract<47:40>(v4190)
  t437 = extract<39:32>(v4190)
  t438 = extract<31:24>(v4190)
  t439 = extract<23:16>(v4190)
  t440 = extract<15:8>(v4190)
  t441 = extract<63:56>(v4473)
  t442 = extract<55:48>(v4473)
  t443 = extract<47:40>(v4473)
  t444 = extract<39:32>(v4473)
  t445 = extract<31:24>(v4473)
  t446 = extract<23:16>(v4473)
  t447 = extract<15:8>(v4473)
  t448 = extract<63:56>(v4696)
  t449 = extract<55:48>(v4696)
  t450 = extract<47:40>(v4696)
  t451 = extract<39:32>(v4696)
  t452 = extract<31:24>(v4696)
  t453 = extract<23:16>(v4696)
  t454 = extract<15:8>(v4696)
  t455 = extract<63:56>(v5223)
  t456 = extract<55:48>(v5223)
  t457 = extract<47:40>(v5223)
  t458 = extract<39:32>(v5223)
  t459 = extract<31:24>(v5223)
  t460 = extract<23:16>(v5223)
  t461 = extract<15:8>(v5223)
  t462 = extract<63:56>(v5363)
  t463 = extract<55:48>(v5363)
  t464 = extract<47:40>(v5363)
  t465 = extract<39:32>(v5363)
  t466 = extract<31:24>(v5363)
  t467 = extract<23:16>(v5363)
  t468 = extract<15:8>(v5363)
  t469 = extract<63:56>(v5412)
  t470 = extract<55:48>(v5412)
  t471 = extract<47:40>(v5412)
  t472 = extract<39:32>(v5412)
  t473 = extract<31:24>(v5412)
  t474 = extract<23:16>(v5412)
  t475 = extract<15:8>(v5412)
  t476 = extract<63:56>(v5432)
  t477 = extract<55:48>(v5432)
  t478 = extract<47:40>(v5432)
  t479 = extract<39:32>(v5432)
  t480 = extract<31:24>(v5432)
  t481 = extract<23:16>(v5432)
  t482 = extract<15:8>(v5432)
  t483 = extract<63:56>(v5534)
  t484 = extract<55:48>(v5534)
  t485 = extract<47:40>(v5534)
  t486 = extract<39:32>(v5534)
  t487 = extract<31:24>(v5534)
  t488 = extract<23:16>(v5534)
  t489 = extract<15:8>(v5534)
  t490 = extract<31:0>(v5555)
  t491 = (v5559 | extract<31:0>(v5386))
  t492 = extract<31:0>((v5386 + (v5555 * 0x2)))
  t493 = (v5570 - v5562)
  t494 = extract<31:0>((v5555 + v5386))
  t495 = (v5582 - v5562)
  t496 = extract<31:0>((0x1 + v5555))
  t497 = (v5587 & v5596)
  t498 = (v5573 + 0x1)
  t499 = (v5609 - v5601)
  t500 = extract<63:56>(v5632)
  t501 = extract<55:48>(v5632)
  t502 = extract<47:40>(v5632)
  t503 = extract<39:32>(v5632)
  t504 = extract<31:24>(v5632)
  t505 = extract<23:16>(v5632)
  t506 = extract<15:8>(v5632)
  t507 = extract<31:0>(v5386)
  t508 = (v5655 & 0x7fffff)
  t509 = (v5582 & 0x7fffff)
  t510 = (v5587 & 0x7fffff)
  t511 = extract<31:24>(v5674)
  t512 = extract<23:16>(v5674)
  t513 = extract<15:8>(v5674)
  t514 = (v5596 & 0x7fffff)
  t515 = (v5609 & 0x7fffff)
  t516 = (v5619 & 0x7fffff)
  t517 = extract<31:0>(v5715)
  t518 = (v5722 & 0x7fffff)
  t519 = extract<31:24>(v5725)
  t520 = extract<23:16>(v5725)
  t521 = extract<15:8>(v5725)
  t522 = extract<7:0>(v5725)
  t523 = extract<31:0>((v5742 + v5715))
  t524 = (extract<31:0>(v5715) | extract<31:0>(v5742))
  t525 = (v5658 - v5666)
  t526 = (v5749 + extract<31:0>(v5775))
  t527 = (v5777 & 0x7fffff)
  t528 = extract<31:24>(v5788)
  t529 = extract<23:16>(v5788)
  t530 = extract<15:8>(v5788)
  t531 = extract<7:0>(v5788)
  t532 = (v5777 - v5752)
  t533 = (v5689 - 0x1)
  t534 = extract<31:0>(v5742)
  t535 = (v5820 + zext<?>(v5814))
  t536 = (v5823 & 0x1ff)
  t537 = (v5674 - v5666)
  t538 = (((~(v5849) & ~(v5853)) == 1) ? 0x1 : 0x0)
  t539 = extract<31:0>(v5855)
  t540 = (v5689 - v5697)
  t541 = (v5803 - extract<31:0>(v5855))
  t542 = (v5883 & 0x7fffff)
  t543 = extract<31:24>(v5894)
  t544 = extract<23:16>(v5894)
  t545 = extract<15:8>(v5894)
  t546 = extract<7:0>(v5894)
  t547 = extract<31:0>((v5884 + v5881))
  t548 = extract<63:56>(v5910)
  t549 = extract<55:48>(v5910)
  t550 = extract<47:40>(v5910)
  t551 = extract<39:32>(v5910)
  t552 = extract<31:24>((v5884 + v5881))
  t553 = extract<23:16>((v5884 + v5881))
  t554 = extract<15:8>((v5884 + v5881))
  t555 = extract<31:0>((v5910 + v5833))
  t556 = (v5923 & 0x7fffff)
  t557 = extract<31:24>(v5928)
  t558 = extract<23:16>(v5928)
  t559 = extract<15:8>(v5928)
  t560 = extract<7:0>(v5928)
  t561 = (v5883 & v5832)
  t562 = (v5707 - v5697)
  t563 = extract<31:0>(v5966)
  t564 = (v5943 + extract<31:0>(v5966))
  t565 = (v5923 - v5975)
  t566 = (v5984 & 0x7fffff)
  t567 = extract<63:56>(v6019)
  t568 = extract<55:48>(v6019)
  t569 = extract<47:40>(v6019)
  t570 = extract<39:32>(v6019)
  t571 = extract<31:24>(v6019)
  t572 = extract<23:16>(v6019)
  t573 = extract<15:8>(v6019)
  t574 = extract<31:0>(v6037)
  t575 = (v6044 | extract<31:0>(v6019))
  t576 = extract<31:24>(v6047)
  t577 = extract<23:16>(v6047)
  t578 = extract<15:8>(v6047)
  t579 = extract<7:0>(v6047)
  t580 = (v5725 - v5788)
  t581 = (extract<31:0>(v5742) + extract<31:0>(v5775))
  t582 = (v6081 & 0x7fffff)
  t583 = (extract<31:0>(v6104) & extract<31:0>(v5775))
  t584 = (v6106 | extract<31:0>(v6079))
  t585 = (v5832 - v5928)
  t586 = (extract<31:0>((v5884 + v5881)) & 0x7fffff)
  t587 = (extract<31:0>(v6155) & extract<31:0>(v5881))
  t588 = (v6157 | extract<31:0>(v6139))
  t589 = (v5894 - v5788)
  t590 = (v5752 + v6207)
  t591 = -(v6210)
  t592 = (v6219 & 0x7fffff)
  t593 = (extract<31:0>(v6242) & v6207)
  t594 = (v6244 | extract<31:0>(v6188))
  t595 = (v5995 - v5928)
  t596 = extract<63:56>(v6277)
  t597 = extract<55:48>(v6277)
  t598 = extract<47:40>(v6277)
  t599 = extract<39:32>(v6277)
  t600 = extract<31:24>(v6277)
  t601 = extract<23:16>(v6277)
  t602 = extract<15:8>(v6277)
  t603 = extract<63:56>(v6290)
  t604 = extract<55:48>(v6290)
  t605 = extract<47:40>(v6290)
  t606 = extract<39:32>(v6290)
  t607 = extract<31:24>(v6290)
  t608 = extract<23:16>(v6290)
  t609 = extract<15:8>(v6290)
  t610 = extract<63:56>(v6303)
  t611 = extract<55:48>(v6303)
  t612 = extract<47:40>(v6303)
  t613 = extract<39:32>(v6303)
  t614 = extract<31:24>(v6303)
  t615 = extract<23:16>(v6303)
  t616 = extract<15:8>(v6303)
  t617 = (extract<31:0>(v6332) & extract<31:0>(v5966))
  t618 = (v6334 | extract<31:0>(v6316))
  t619 = (v6252 + v6047)
  t620 = (v6350 + v6342)
  t621 = (extract<31:0>(v6037) + extract<31:0>(v6019))
  t622 = (v6368 + v6114)
  t623 = (v6377 + v6165)
  t624 = (v6386 - v6359)
  t625 = extract<63:56>(v6545)
  t626 = extract<55:48>(v6545)
  t627 = extract<47:40>(v6545)
  t628 = extract<39:32>(v6545)
  t629 = extract<31:24>(v6545)
  t630 = extract<23:16>(v6545)
  t631 = extract<15:8>(v6545)
  t632 = extract<63:56>(v6818)
  t633 = extract<55:48>(v6818)
  t634 = extract<47:40>(v6818)
  t635 = extract<39:32>(v6818)
  t636 = extract<31:24>(v6818)
  t637 = extract<23:16>(v6818)
  t638 = extract<15:8>(v6818)
  t639 = extract<63:56>(v6935)
  t640 = extract<55:48>(v6935)
  t641 = extract<47:40>(v6935)
  t642 = extract<39:32>(v6935)
  t643 = extract<31:24>(v6935)
  t644 = extract<23:16>(v6935)
  t645 = extract<15:8>(v6935)
  t646 = (((v4110 == 0) ? 0x1 : 0x0) & 0xc8)
  t647 = zext<?>(v6990)
  t648 = extract<63:56>(v7022)
  t649 = extract<55:48>(v7022)
  t650 = extract<47:40>(v7022)
  t651 = extract<39:32>(v7022)
  t652 = extract<31:24>(v7022)
  t653 = extract<23:16>(v7022)
  t654 = extract<15:8>(v7022)
  t655 = extract<63:56>(v7086)
  t656 = extract<55:48>(v7086)
  t657 = extract<47:40>(v7086)
  t658 = extract<39:32>(v7086)
  t659 = extract<31:24>(v7086)
  t660 = extract<23:16>(v7086)
  t661 = extract<15:8>(v7086)
  t662 = extract<63:56>(v7485)
  t663 = extract<55:48>(v7485)
  t664 = extract<47:40>(v7485)
  t665 = extract<39:32>(v7485)
  t666 = extract<31:24>(v7485)
  t667 = extract<23:16>(v7485)
  t668 = extract<15:8>(v7485)
  t669 = extract<63:56>(v7594)
  t670 = extract<55:48>(v7594)
  t671 = extract<47:40>(v7594)
  t672 = extract<39:32>(v7594)
  t673 = extract<31:24>(v7594)
  t674 = extract<23:16>(v7594)
  t675 = extract<15:8>(v7594)
  t676 = extract<63:56>(v7853)
  t677 = extract<55:48>(v7853)
  t678 = extract<47:40>(v7853)
  t679 = extract<39:32>(v7853)
  t680 = extract<31:24>(v7853)
  t681 = extract<23:16>(v7853)
  t682 = extract<15:8>(v7853)
  t683 = extract<63:56>(v7857)
  t684 = extract<55:48>(v7857)
  t685 = extract<47:40>(v7857)
  t686 = extract<39:32>(v7857)
  t687 = extract<31:24>(v7857)
  t688 = extract<23:16>(v7857)
  t689 = extract<15:8>(v7857)
  t690 = extract<63:56>(v7877)
  t691 = extract<55:48>(v7877)
  t692 = extract<47:40>(v7877)
  t693 = extract<39:32>(v7877)
  t694 = extract<31:24>(v7877)
  t695 = extract<23:16>(v7877)
  t696 = extract<15:8>(v7877)
  t697 = extract<63:56>(v7873)
  t698 = extract<55:48>(v7873)
  t699 = extract<47:40>(v7873)
  t700 = extract<39:32>(v7873)
  t701 = extract<31:24>(v7873)
  t702 = extract<23:16>(v7873)
  t703 = extract<15:8>(v7873)
  t704 = extract<63:56>(v7831)
  t705 = extract<55:48>(v7831)
  t706 = extract<47:40>(v7831)
  t707 = extract<39:32>(v7831)
  t708 = extract<31:24>(v7831)
  t709 = extract<23:16>(v7831)
  t710 = extract<15:8>(v7831)
  t711 = extract<63:56>(v7887)
  t712 = extract<55:48>(v7887)
  t713 = extract<47:40>(v7887)
  t714 = extract<39:32>(v7887)
  t715 = extract<31:24>(v7887)
  t716 = extract<23:16>(v7887)
  t717 = extract<15:8>(v7887)
  t718 = extract<63:56>(v7865)
  t719 = extract<55:48>(v7865)
  t720 = extract<47:40>(v7865)
  t721 = extract<39:32>(v7865)
  t722 = extract<31:24>(v7865)
  t723 = extract<23:16>(v7865)
  t724 = extract<15:8>(v7865)
  t725 = extract<63:56>(v8013)
  t726 = extract<55:48>(v8013)
  t727 = extract<47:40>(v8013)
  t728 = extract<39:32>(v8013)
  t729 = extract<31:24>(v8013)
  t730 = extract<23:16>(v8013)
  t731 = extract<15:8>(v8013)
  t732 = extract<63:56>(v8015)
  t733 = extract<55:48>(v8015)
  t734 = extract<47:40>(v8015)
  t735 = extract<39:32>(v8015)
  t736 = extract<31:24>(v8015)
  t737 = extract<23:16>(v8015)
  t738 = extract<15:8>(v8015)
  t739 = extract<31:0>(v8155)
  t740 = -(v8202)
  t741 = extract<63:56>(v7859)
  t742 = extract<55:48>(v7859)
  t743 = extract<47:40>(v7859)
  t744 = extract<39:32>(v7859)
  t745 = extract<31:24>(v7859)
  t746 = extract<23:16>(v7859)
  t747 = extract<15:8>(v7859)
  t748 = extract<7:0>(v8283)
  t749 = (0x2 * extract<7:0>(v8283))
  t750 = (0x3 * extract<7:0>(v8283))
  t751 = (0x4 * extract<7:0>(v8283))
  t752 = (0x5 * extract<7:0>(v8283))
  t753 = (0x6 * extract<7:0>(v8283))
  t754 = (0x7 * extract<7:0>(v8283))
  t755 = (0x8 * extract<7:0>(v8283))
  t756 = (0x9 * extract<7:0>(v8283))
  t757 = (0xa * extract<7:0>(v8283))
  t758 = (0xb * extract<7:0>(v8283))
  t759 = (0xc * extract<7:0>(v8283))
  t760 = (0xd * extract<7:0>(v8283))
  t761 = (0xe * extract<7:0>(v8283))
  t762 = (0xf * extract<7:0>(v8283))
  t763 = (0x10 * extract<7:0>(v8283))
  t764 = (0x11 * extract<7:0>(v8283))
  t765 = (0x12 * extract<7:0>(v8283))
  t766 = (0x13 * extract<7:0>(v8283))
  t767 = (0x14 * extract<7:0>(v8283))
  t768 = (0x15 * extract<7:0>(v8283))
  t769 = (0x16 * extract<7:0>(v8283))
  t770 = (0x17 * extract<7:0>(v8283))
  t771 = (0x18 * extract<7:0>(v8283))
  t772 = (0x19 * extract<7:0>(v8283))
  t773 = (0x1a * extract<7:0>(v8283))
  t774 = (0x1b * extract<7:0>(v8283))
  t775 = (0x1c * extract<7:0>(v8283))
  t776 = (0x1d * extract<7:0>(v8283))
  t777 = (0x1e * extract<7:0>(v8283))
  t778 = (0x1f * extract<7:0>(v8283))
  t779 = (0x20 * extract<7:0>(v8283))
  t780 = (0x21 * extract<7:0>(v8283))
  t781 = (0x22 * extract<7:0>(v8283))
  t782 = (0x23 * extract<7:0>(v8283))
  t783 = (0x24 * extract<7:0>(v8283))
  t784 = (0x25 * extract<7:0>(v8283))
  t785 = (0x26 * extract<7:0>(v8283))
  t786 = (0x27 * extract<7:0>(v8283))
  t787 = (0x28 * extract<7:0>(v8283))
  t788 = (0x29 * extract<7:0>(v8283))
  t789 = (0x2a * extract<7:0>(v8283))
  t790 = (0x2b * extract<7:0>(v8283))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1817630f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18013f554: mov rbp, rsp
    rbp = v2809;

    // 0x18013f55e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18013f569: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18013f572: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18013f57e: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x18013f583: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18013f592: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x18013f59a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18013f5a2: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x18013f5d2: mov rsi, rax
    rsi = v2887;

    // 0x18013f5e8: imul rdx, r8
    rdx = v2941;

    // 0x18013f5fa: add rsi, qword ptr [r12 + 8]
    rsi = t1;

    // 0x18013f603: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18013f612: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18013f621: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18013f630: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18013f638: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x18013f647: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x18013f656: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x18013f66d: sub rcx, r15
    rcx = t2;

    // 0x18013f6c4: setb bl
    rbx = t3;

    // 0x18013f6ca: or bl, dl
    rbx = t4;

    // 0x18013f6cf: imul rsi, rcx
    rsi = v3071;

    // 0x18013f6e0: sub rax, r15
    rax = t5;

    // 0x18013f6ea: add rax, rcx
    rax = t6;

    // 0x18013f6ed: sub rax, rsi
    rax = t7;

    // 0x18013f6fa: add rcx, rax
    rcx = t8;

    // 0x18013f6fd: mov r12, rcx
    r12 = v3237;

    // 0x18013f724: mov rax, r9
    rax = v3017;

    // 0x18013f72b: add rdi, rax
    rdi = v3258;

    // 0x18013f73f: imul rdi, r8
    rdi = v3274;

    // 0x18013f747: mov r11, rdi
    r11 = v3295;

    // 0x18013f754: mov r10, r9
    r10 = v3017;

    // 0x18013f757: mov rdx, r9
    rdx = v3017;

    // 0x18013f75a: xor r10, rdi
    r10 = v3312;

    // 0x18013f761: mov rcx, r10
    rcx = v3325;

    // 0x18013f768: mov r9, r10
    r9 = v3325;

    // 0x18013f772: add r11, rax
    r11 = v3310;

    // 0x18013f78d: mov r10, rdx
    r10 = v3316;

    // 0x18013f790: xor r10, rax
    r10 = v3384;

    // 0x18013f797: mov rcx, r10
    rcx = v3395;

    // 0x18013f79e: mov rdi, r10
    rdi = v3395;

    // 0x18013f7c9: mov r11, rdx
    r11 = v3316;

    // 0x18013f7cc: xor r11, r10
    r11 = v3452;

    // 0x18013f7d3: mov rcx, r11
    rcx = v3463;

    // 0x18013f7da: mov r9, r11
    r9 = v3463;

    // 0x18013f7f8: mov r11, rdx
    r11 = v3316;

    // 0x18013f802: xor r11, r10
    r11 = v3510;

    // 0x18013f809: mov rcx, r11
    rcx = v3532;

    // 0x18013f810: mov rbx, r11
    rbx = v3532;

    // 0x18013f83e: add rsi, r15
    rsi = t9;

    // 0x18013f848: imul r12, r8
    r12 = v3245;

    // 0x18013f865: mov r10, rdx
    r10 = v3316;

    // 0x18013f868: xor r10, r9
    r10 = v3647;

    // 0x18013f86f: mov rcx, r10
    rcx = v3658;

    // 0x18013f876: mov r11, r10
    r11 = v3658;

    // 0x18013f8a5: mov rdx, rcx
    rdx = v3726;

    // 0x18013f8b2: mov r8, r13
    r8 = v2870;

    // 0x18013f8b5: mov r9, r13
    r9 = v2870;

    // 0x18013f8b8: xor r9, rdi
    r9 = t10;

    // 0x18013f8bb: imul r9, rdi
    r9 = t11;

    // 0x18013f8bf: mov rcx, r9
    rcx = v3745;

    // 0x18013f8c2: shr rcx, 0x3c
    rcx = t12;

    // 0x18013f8c6: mov rax, r9
    rax = v3745;

    // 0x18013f8c9: shr rax, 0x20
    rax = t13;

    // 0x18013f8cd: shr rax, cl
    rax = t14;

    // 0x18013f8da: mov r11, r13
    r11 = v2870;

    // 0x18013f8dd: xor r11, r10
    r11 = t15;

    // 0x18013f8e0: imul r11, r10
    r11 = t16;

    // 0x18013f8e4: mov rcx, r11
    rcx = v3785;

    // 0x18013f8e7: shr rcx, 0x3c
    rcx = t17;

    // 0x18013f8eb: mov rbx, r11
    rbx = v3785;

    // 0x18013f8ee: shr rbx, 0x20
    rbx = t18;

    // 0x18013f8f2: shr rbx, cl
    rbx = t19;

    // 0x18013f8f5: xor rax, r9
    rax = t20;

    // 0x18013f8f8: imul rax, rdi
    rax = t21;

    // 0x18013f8fc: xor rbx, r11
    rbx = t22;

    // 0x18013f8ff: imul rbx, r10
    rbx = t23;

    // 0x18013f903: xor rbx, rax
    rbx = t24;

    // 0x18013f910: xor rdi, rbx
    rdi = t25;

    // 0x18013f91d: mov r10, r13
    r10 = v2870;

    // 0x18013f920: xor r10, r9
    r10 = t26;

    // 0x18013f923: imul r10, r9
    r10 = t27;

    // 0x18013f927: mov rcx, r10
    rcx = v3863;

    // 0x18013f92a: shr rcx, 0x3c
    rcx = t28;

    // 0x18013f92e: mov r11, r10
    r11 = v3863;

    // 0x18013f931: shr r11, 0x20
    r11 = t29;

    // 0x18013f935: shr r11, cl
    r11 = t30;

    // 0x18013f938: xor r11, r10
    r11 = t31;

    // 0x18013f93b: imul r11, r9
    r11 = t32;

    // 0x18013f93f: xor r11, rax
    r11 = t33;

    // 0x18013f94c: xor r9, r11
    r9 = t34;

    // 0x18013f959: mov r11, r13
    r11 = v2870;

    // 0x18013f960: xor r11, r10
    r11 = t35;

    // 0x18013f963: imul r11, r10
    r11 = t36;

    // 0x18013f967: mov rcx, r11
    rcx = v3941;

    // 0x18013f96a: shr rcx, 0x3c
    rcx = t37;

    // 0x18013f96e: mov rbx, r11
    rbx = v3941;

    // 0x18013f971: shr rbx, 0x20
    rbx = t38;

    // 0x18013f975: shr rbx, cl
    rbx = t39;

    // 0x18013f978: or r9, rdi
    r9 = t40;

    // 0x18013f97b: xor rbx, r11
    rbx = t41;

    // 0x18013f97e: imul rbx, r10
    rbx = t42;

    // 0x18013f982: xor rbx, rax
    rbx = t43;

    // 0x18013f98f: xor rcx, rbx
    rcx = t44;

    // 0x18013f992: mov r12, r14
    r12 = v2889;

    // 0x18013f9bb: mov r13, rdx
    r13 = v3730;

    // 0x18013f9d2: sub r11, rdx
    r11 = v4084;

    // 0x18013f9d5: imul r11, rbx
    r11 = v4086;

    // 0x18013f9db: or rcx, r9
    rcx = t45;

    // 0x18013f9de: sete dl
    rdx = t46;

    // 0x18013f9ef: mov r9, r8
    r9 = v3734;

    // 0x18013f9f2: xor r9, rdi
    r9 = t47;

    // 0x18013f9f5: imul r9, rdi
    r9 = t48;

    // 0x18013f9f9: mov rcx, r9
    rcx = v4129;

    // 0x18013f9fc: shr rcx, 0x3c
    rcx = t49;

    // 0x18013fa00: mov r15, r9
    r15 = v4129;

    // 0x18013fa03: shr r15, 0x20
    r15 = t50;

    // 0x18013fa07: shr r15, cl
    r15 = t51;

    // 0x18013fa0a: and edx, esi
    rdx = t52;

    // 0x18013fa0c: mov r8, rdx
    r8 = v4159;

    // 0x18013fa16: xor r15, r9
    r15 = t53;

    // 0x18013fa19: imul r15, rdi
    r15 = t54;

    // 0x18013fa1d: xor r15, rax
    r15 = t55;

    // 0x18013fa31: mov r10, qword ptr [rbp - 0x88]
    r10 = v3019;

    // 0x18013fa38: mov r9, r10
    r9 = v4210;

    // 0x18013fa42: mov rcx, r9
    rcx = v4221;

    // 0x18013fa49: mov rax, r9
    rax = v4221;

    // 0x18013fa5d: mov r14, r10
    r14 = v4210;

    // 0x18013fa67: mov rcx, r14
    rcx = v4261;

    // 0x18013fa6e: mov rdi, r14
    rdi = v4261;

    // 0x18013faa0: mov rsi, r10
    rsi = v4210;

    // 0x18013faaa: mov rcx, rsi
    rcx = v4339;

    // 0x18013fab1: mov rbx, rsi
    rbx = v4339;

    // 0x18013fad2: mov rdx, r13
    rdx = v4065;

    // 0x18013fae2: add r13, r15
    r13 = t56;

    // 0x18013fae5: add r13, rdx
    r13 = t57;

    // 0x18013fae8: imul r13, r8
    r13 = t58;

    // 0x18013faf6: sub rdx, r13
    rdx = t59;

    // 0x18013fb03: add r8, rdx
    r8 = t60;

    // 0x18013fb0d: imul r8, rax
    r8 = v4448;

    // 0x18013fb11: mov r12, r8
    r12 = v4469;

    // 0x18013fb24: mov r14, r10
    r14 = v4210;

    // 0x18013fb2e: mov rcx, r14
    rcx = v4495;

    // 0x18013fb35: mov r15, r14
    r15 = v4495;

    // 0x18013fb5e: mov r8, rax
    r8 = v4566;

    // 0x18013fb6b: mov r9, r10
    r9 = v4210;

    // 0x18013fb75: mov rcx, r9
    rcx = v4581;

    // 0x18013fb7c: mov rsi, r9
    rsi = v4581;

    // 0x18013fb89: mov r10, r8
    r10 = v4568;

    // 0x18013fba4: lea rcx, [rdx + rsi]
    rcx = t61;

    // 0x18013fbac: sub rcx, r12
    rcx = t62;

    // 0x18013fbb9: add r8, rcx
    r8 = t63;

    // 0x18013fbc0: lea rax, [r12 + r8]
    rax = v4473;

    // 0x18013fbc8: mov rbx, rdx
    rbx = v4438;

    // 0x18013fbcb: sub rbx, rax
    rbx = t64;

    // 0x18013fbd8: mov r9, qword ptr [rbp - 0x78]
    r9 = v3058;

    // 0x18013fbdc: mov r12, r9
    r12 = v4721;

    // 0x18013fbdf: xor r12, r14
    r12 = v4719;

    // 0x18013fbe6: mov rcx, r12
    rcx = v4732;

    // 0x18013fbed: mov r15, r12
    r15 = v4732;

    // 0x18013fc01: add rdi, rbx
    rdi = t65;

    // 0x18013fc15: mov r14, r9
    r14 = v4721;

    // 0x18013fc18: xor r14, rbx
    r14 = v4782;

    // 0x18013fc1f: mov rcx, r14
    rcx = v4793;

    // 0x18013fc26: mov r12, r14
    r12 = v4793;

    // 0x18013fc44: mov rax, r9
    rax = v4721;

    // 0x18013fc47: xor rax, rbx
    rax = v4840;

    // 0x18013fc4e: mov rcx, rax
    rcx = v4851;

    // 0x18013fc55: mov r14, rax
    r14 = v4851;

    // 0x18013fc83: mov r10, qword ptr [rbp - 0x90]
    r10 = v2889;

    // 0x18013fc8d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2908;

    // 0x18013fc9c: imul rdi, r10
    rdi = v4763;

    // 0x18013fcb0: mov r14, r9
    r14 = v4721;

    // 0x18013fcb3: xor r14, rbx
    r14 = v4955;

    // 0x18013fcba: mov rcx, r14
    rcx = v4966;

    // 0x18013fcc1: mov r12, r14
    r12 = v4966;

    // 0x18013fcf2: mov r10, rcx
    r10 = v5036;

    // 0x18013fcff: xor r9, rax
    r9 = v5045;

    // 0x18013fd06: mov rcx, r9
    rcx = v5054;

    // 0x18013fd0d: mov r14, r9
    r14 = v5054;

    // 0x18013fd28: add rdx, r14
    rdx = t66;

    // 0x18013fd2b: sub rdx, qword ptr [rbp - 0x48]
    rdx = t67;

    // 0x18013fd2f: sub rdx, r8
    rdx = v5120;

    // 0x18013fd32: sub rdx, rdi
    rdx = t68;

    // 0x18013fd3f: add rax, rdx
    rax = t69;

    // 0x18013fd42: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2831;

    // 0x18013fd49: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3730;

    // 0x18013fd50: add rcx, rdx
    rcx = v5154;

    // 0x18013fd5a: add r11, r13
    r11 = t70;

    // 0x18013fd5d: add r11, qword ptr [rbp - 0x38]
    r11 = t71;

    // 0x18013fd61: add r11, rdi
    r11 = t72;

    // 0x18013fd6e: add rcx, r11
    rcx = t73;

    // 0x18013fd75: add rcx, rax
    rcx = v5211;

    // 0x18013fd86: add rax, qword ptr [rbp - 0x28]
    rax = t74;

    // 0x18013fd95: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3096;

    // 0x18013fd99: or rdi, rcx
    rdi = v5265;

    // 0x18013fdbb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4614;

    // 0x18013fdbf: mov rdx, rsi
    rdx = v5297;

    // 0x18013fdc2: mov r8, qword ptr [rbp - 0x18]
    r8 = v4929;

    // 0x18013fdc6: or rdx, r8
    rdx = v5301;

    // 0x18013fdcd: mov rcx, rdi
    rcx = v5274;

    // 0x18013fdd0: or rcx, rdx
    rcx = v5303;

    // 0x18013fdd3: or rcx, r10
    rcx = v5323;

    // 0x18013fde1: imul rax, rcx
    rax = v5244;

    // 0x18013fde5: add r9, rax
    r9 = t75;

    // 0x18013fdfd: mov r15, qword ptr [rbp - 0x10]
    r15 = v2844;

    // 0x18013fe01: imul rdx, r15
    rdx = t76;

    // 0x18013fe05: or rsi, qword ptr [rbp - 0x80]
    rsi = v4456;

    // 0x18013fe0d: mov rax, qword ptr [rbp - 0xb8]
    rax = v4034;

    // 0x18013fe14: or rax, qword ptr [rbp - 0x98]
    rax = t77;

    // 0x18013fe22: mov r9, rsi
    r9 = v5392;

    // 0x18013fe25: or r9, rax
    r9 = t78;

    // 0x18013fe2f: mov rsi, r9
    rsi = v5432;

    // 0x18013fe32: imul rsi, r15
    rsi = t79;

    // 0x18013fe40: mov rax, rsi
    rax = v5452;

    // 0x18013fe43: imul rax, r9
    rax = t80;

    // 0x18013fe47: add rax, rdx
    rax = t81;

    // 0x18013fe4a: imul rsi, rcx
    rsi = t82;

    // 0x18013fe52: imul rcx, r15
    rcx = t83;

    // 0x18013fe56: add rcx, qword ptr [rbp - 0xc0]
    rcx = t84;

    // 0x18013fe5d: add rcx, rsi
    rcx = t85;

    // 0x18013fe60: imul r9, r15
    r9 = t86;

    // 0x18013fe64: add r9, rsi
    r9 = t87;

    // 0x18013fe67: imul rcx, r8
    rcx = v5490;

    // 0x18013fe6b: add rax, rcx
    rax = t88;

    // 0x18013fe6e: sub r9, rcx
    r9 = t89;

    // 0x18013fe75: add r9, rax
    r9 = v5514;

    // 0x18013fe89: imul r8, qword ptr [rbp - 0xa0]
    r8 = t90;

    // 0x18013fe91: mov eax, r8d
    rax = t91;

    // 0x18013fe94: or eax, r15d
    rax = t92;

    // 0x18013fe97: lea ecx, [r15 + r8*2]
    rcx = t93;

    // 0x18013fe9b: sub ecx, eax
    rcx = t94;

    // 0x18013fe9d: lea esi, [r8 + r15]
    rsi = t95;

    // 0x18013fea1: mov r12d, esi
    r12 = t95;

    // 0x18013fea4: sub esi, eax
    rsi = t96;

    // 0x18013fea6: lea ebx, [r8 + 1]
    rbx = t97;

    // 0x18013feaa: mov eax, esi
    rax = t96;

    // 0x18013feac: and esi, ebx
    rsi = t98;

    // 0x18013feae: inc ecx
    rcx = t99;

    // 0x18013feb0: mov edx, ecx
    rdx = t99;

    // 0x18013feb2: sub ecx, esi
    rcx = t100;

    // 0x18013febe: mov r13, qword ptr [rbp - 0x70]
    r13 = v2870;

    // 0x18013fec2: imul rsi, r13
    rsi = t101;

    // 0x18013fed7: imul r13, r9
    r13 = t102;

    // 0x18013fee1: mov edi, r15d
    rdi = t103;

    // 0x18013fee4: and edi, r11d
    rdi = t104;

    // 0x18013fee7: and r12d, r11d
    r12 = t105;

    // 0x18013feea: and eax, r11d
    rax = t106;

    // 0x18013fef0: and ebx, r11d
    rbx = t107;

    // 0x18013fef3: and edx, r11d
    rdx = t108;

    // 0x18013fef6: mov r10d, edx
    r10 = t108;

    // 0x18013fef9: and ecx, r11d
    rcx = t109;

    // 0x18013fefc: shr r15, 0x17
    r15 = t110;

    // 0x18013ff00: mov eax, r15d
    rax = t111;

    // 0x18013ff03: and eax, r11d
    rax = t112;

    // 0x18013ff09: mov rsi, r8
    rsi = v5555;

    // 0x18013ff0c: shr rsi, 0x17
    rsi = t113;

    // 0x18013ff10: lea edx, [rsi + r15]
    rdx = t114;

    // 0x18013ff14: or r15d, esi
    r15 = t115;

    // 0x18013ff1d: seta r14b
    r14 = t116;

    // 0x18013ff21: add edx, r14d
    rdx = t117;

    // 0x18013ff24: mov eax, edx
    rax = t117;

    // 0x18013ff26: and eax, r11d
    rax = t118;

    // 0x18013ff2c: sub edx, r15d
    rdx = t119;

    // 0x18013ff32: mov edi, esi
    rdi = t120;

    // 0x18013ff34: adc edi, 0
    rdi = t121;

    // 0x18013ff37: and edi, 0x1ff
    rdi = t122;

    // 0x18013ff43: seta al
    rax = t123;

    // 0x18013ff4f: mov ebx, r10d
    rbx = t108;

    // 0x18013ff52: seta r12b
    r12 = t124;

    // 0x18013ff56: sub edx, eax
    rdx = t125;

    // 0x18013ff58: mov eax, edx
    rax = t125;

    // 0x18013ff5a: and eax, r11d
    rax = t126;

    // 0x18013ff60: lea eax, [rdx + r12]
    rax = t127;

    // 0x18013ff6b: lea r10d, [rax + rdi]
    r10 = t128;

    // 0x18013ff6f: mov eax, r10d
    rax = t128;

    // 0x18013ff72: and eax, r11d
    rax = t129;

    // 0x18013ff78: and edx, edi
    rdx = t130;

    // 0x18013ff7e: seta al
    rax = t131;

    // 0x18013ff84: add edx, eax
    rdx = t132;

    // 0x18013ff86: sub r10d, edx
    r10 = t133;

    // 0x18013ff89: mov eax, r10d
    rax = t133;

    // 0x18013ff8c: and eax, r11d
    rax = t134;

    // 0x18013ff8f: shl r10, 0x17
    r10 = t135;

    // 0x18013ff93: or r10, rcx
    r10 = t136;

    // 0x18013ff96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2844;

    // 0x18013ff9a: shr rcx, 0x2e
    rcx = t137;

    // 0x18013ffa2: shr r8, 0x2e
    r8 = t138;

    // 0x18013ffa6: mov ebx, r8d
    rbx = t139;

    // 0x18013ffa9: or ebx, ecx
    rbx = t140;

    // 0x18013ffb0: mov r11d, dword ptr [rbp - 0x58]
    r11 = t118;

    // 0x18013ffb8: seta cl
    rcx = t141;

    // 0x18013ffbb: add esi, r14d
    rsi = t142;

    // 0x18013ffc6: sete bl
    rbx = t143;

    // 0x18013ffc9: and ebx, r14d
    rbx = t144;

    // 0x18013ffcc: or ebx, ecx
    rbx = t145;

    // 0x18013ffd0: mov r14d, dword ptr [rbp - 0x54]
    r14 = t129;

    // 0x18013ffd7: seta cl
    rcx = t146;

    // 0x18013ffe6: sete sil
    rsi = t147;

    // 0x18013ffea: and esi, r12d
    rsi = t148;

    // 0x18013ffed: or esi, ecx
    rsi = t149;

    // 0x18013fff5: seta cl
    rcx = t150;

    // 0x18013fff8: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3354;

    // 0x18013ffff: mov r11, qword ptr [rbp - 0x118]
    r11 = v3597;

    // 0x180140006: mov r12, qword ptr [rbp - 0x110]
    r12 = v3616;

    // 0x180140011: mov r11d, dword ptr [rbp - 0x64]
    r11 = t151;

    // 0x180140015: add r15d, r11d
    r15 = t152;

    // 0x180140018: neg r15d
    r15 = t153;

    // 0x180140024: sete dil
    rdi = t154;

    // 0x180140028: and edi, r11d
    rdi = t155;

    // 0x18014002b: or edi, ecx
    rdi = t156;

    // 0x180140032: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x180140039: mov r11, qword ptr [rbp - 0x30]
    r11 = v5223;

    // 0x180140040: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5363;

    // 0x18014004b: mov rax, qword ptr [rbp - 0xe0]
    rax = v5534;

    // 0x180140056: seta cl
    rcx = t157;

    // 0x18014005e: sete r11b
    r11 = t158;

    // 0x180140062: and r11d, dword ptr [rbp - 8]
    r11 = t159;

    // 0x180140066: or r11d, ecx
    r11 = t160;

    // 0x180140069: add edi, dword ptr [rbp - 0x60]
    rdi = t161;

    // 0x18014006c: add edi, r11d
    rdi = t162;

    // 0x18014006f: add r8d, dword ptr [rbp - 0x10]
    r8 = t163;

    // 0x180140073: add r8d, ebx
    r8 = t164;

    // 0x180140076: add r8d, esi
    r8 = t165;

    // 0x180140079: sub r8d, edi
    r8 = t166;

    // 0x180140086: and rax, r10
    rax = t167;

    // 0x180140089: shl r8, 0x2e
    r8 = t168;

    // 0x18014008d: add rax, r13
    rax = t169;

    // 0x180140090: add rax, r8
    rax = t170;

    // 0x180140096: imul r9, qword ptr [rbp - 0x70]
    r9 = t171;

    // 0x18014009b: add r13, qword ptr [rbp - 0x78]
    r13 = v5649;

    // 0x18014009f: mov r14, qword ptr [rbp - 0x100]
    r14 = v5412;

    // 0x1801400a6: imul rax, r14
    rax = t172;

    // 0x1801400aa: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5632;

    // 0x1801400b1: add rcx, rax
    rcx = t173;

    // 0x1801400b4: sub r9, rax
    r9 = t174;

    // 0x1801400b7: sub r13, rax
    r13 = t175;

    // 0x1801400ba: mov rax, r9
    rax = v6471;

    // 0x1801400bd: imul rax, qword ptr [rbp - 0x28]
    rax = v6487;

    // 0x1801400c2: add rcx, rax
    rcx = t176;

    // 0x1801400c5: sub r13, rax
    r13 = t177;

    // 0x1801400c8: sub r9, rax
    r9 = t178;

    // 0x1801400cb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4929;

    // 0x1801400cf: imul r13, rbx
    r13 = v6501;

    // 0x1801400d3: add rcx, r13
    rcx = t179;

    // 0x1801400d6: sub r9, r13
    r9 = t180;

    // 0x1801400d9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5043;

    // 0x1801400e4: add r9, rcx
    r9 = v6523;

    // 0x1801400eb: mov r13, r15
    r13 = v6275;

    // 0x1801400f8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2872;

    // 0x1801400ff: imul rax, rsi
    rax = t181;

    // 0x180140103: mov rcx, r14
    rcx = v6455;

    // 0x180140106: imul rcx, rsi
    rcx = t182;

    // 0x180140114: imul rdx, rcx
    rdx = t183;

    // 0x180140118: add rdx, rax
    rdx = t184;

    // 0x180140125: imul r11, rcx
    r11 = t185;

    // 0x180140133: mov r15, rsi
    r15 = v6568;

    // 0x180140136: imul r15, rcx
    r15 = t186;

    // 0x18014013d: imul rcx, rsi
    rcx = t187;

    // 0x180140141: mov rax, rsi
    rax = v6568;

    // 0x180140144: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3032;

    // 0x18014014b: sub rax, r8
    rax = t188;

    // 0x180140158: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3045;

    // 0x180140166: add rsi, rdi
    rsi = v6633;

    // 0x180140173: imul rax, rdi
    rax = v6623;

    // 0x180140177: add rax, r8
    rax = t189;

    // 0x180140184: imul r8, rax
    r8 = t190;

    // 0x180140188: add r15, r11
    r15 = t191;

    // 0x18014018b: add r8, r15
    r8 = t192;

    // 0x18014018e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4456;

    // 0x180140192: imul r8, r10
    r8 = v6706;

    // 0x180140196: sub r11, r8
    r11 = t193;

    // 0x180140199: add r11, rcx
    r11 = t194;

    // 0x18014019c: mov r9, qword ptr [rbp - 0x160]
    r9 = v3004;

    // 0x1801401a3: add r15, r9
    r15 = t195;

    // 0x1801401a6: sub r15, r8
    r15 = t196;

    // 0x1801401a9: add r8, rdx
    r8 = t197;

    // 0x1801401ac: mov rax, r11
    rax = v6728;

    // 0x1801401b4: sub r15, rax
    r15 = v6746;

    // 0x1801401b7: sub r11, rax
    r11 = v6728;

    // 0x1801401ba: add r8, rax
    r8 = v6754;

    // 0x1801401bd: imul r15, rbx
    r15 = v6768;

    // 0x1801401c1: sub r11, r15
    r11 = t198;

    // 0x1801401c4: add r8, r15
    r8 = t199;

    // 0x1801401cb: mov rsi, r12
    rsi = v6539;

    // 0x1801401ce: add r8, r11
    r8 = v6804;

    // 0x1801401d1: mov r12, r13
    r12 = v6564;

    // 0x1801401e9: mov r11, qword ptr [rbp - 0x168]
    r11 = v2978;

    // 0x1801401f0: imul rcx, r11
    rcx = t200;

    // 0x1801401f4: mov r15, qword ptr [rbp - 0x108]
    r15 = v5432;

    // 0x1801401fb: imul r15, r11
    r15 = t201;

    // 0x180140209: mov r8, r15
    r8 = v6851;

    // 0x18014020c: imul r8, rdx
    r8 = t202;

    // 0x180140210: add r8, rcx
    r8 = t203;

    // 0x180140213: imul r15, rax
    r15 = t204;

    // 0x18014021b: imul rax, r11
    rax = t205;

    // 0x18014021f: imul r11, rdx
    r11 = t206;

    // 0x180140223: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2991;

    // 0x18014022a: add rax, rcx
    rax = t207;

    // 0x18014022d: add rax, r15
    rax = t208;

    // 0x180140230: add r11, r15
    r11 = t209;

    // 0x180140233: imul rax, rbx
    rax = v6895;

    // 0x180140237: add r8, rax
    r8 = t210;

    // 0x18014023a: sub r11, rax
    r11 = t211;

    // 0x180140241: add r11, r8
    r11 = v6915;

    // 0x18014024b: mov al, byte ptr [rbp - 2]
    rax = t212;

    // 0x18014024e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5252;

    // 0x180140255: mov dl, byte ptr [rbp - 1]
    rdx = t213;

    // 0x180140258: or dl, al
    rdx = t213;

    // 0x18014025a: and dl, r8b
    rdx = t214;

    // 0x18014025d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5392;

    // 0x180140264: movzx eax, dl
    rax = t215;

    // 0x180140267: or r8, rax
    r8 = t216;

    // 0x18014026a: mov rax, qword ptr [rbp - 0xc0]
    rax = v2885;

    // 0x180140271: sub rcx, rax
    rcx = t217;

    // 0x180140274: or r8, rsi
    r8 = v6994;

    // 0x180140277: imul r8, rcx
    r8 = t218;

    // 0x18014027b: add r8, rax
    r8 = t219;

    // 0x18014028f: mov r8, qword ptr [rbp - 0x90]
    r8 = v2889;

    // 0x180140299: mov rdx, r9
    rdx = v6736;

    // 0x18014029c: sub rdx, rax
    rdx = t220;

    // 0x1801402a9: add rcx, rdx
    rcx = t221;

    // 0x1801402ac: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7064;

    // 0x1801402be: add rdx, rcx
    rdx = t222;

    // 0x1801402c8: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3316;

    // 0x1801402cf: mov rdx, rbx
    rdx = v7105;

    // 0x1801402d2: mov r13, qword ptr [rbp - 0x88]
    r13 = v3019;

    // 0x1801402dc: imul rdx, rdi
    rdx = v7111;

    // 0x1801402f7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2857;

    // 0x180140304: mov rdi, r14
    rdi = v6455;

    // 0x180140307: imul rcx, r14
    rcx = t223;

    // 0x180140315: imul rax, r14
    rax = t224;

    // 0x18014032a: imul r14, rdi
    r14 = t225;

    // 0x180140362: sub rdi, rbx
    rdi = v7211;

    // 0x180140365: add rdi, r9
    rdi = v7197;

    // 0x180140368: mov r15, r10
    r15 = v6714;

    // 0x18014036f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5303;

    // 0x180140373: or rdx, rsi
    rdx = v7237;

    // 0x180140376: sub r9, rdi
    r9 = v7197;

    // 0x18014037d: mov rdx, r11
    rdx = v7184;

    // 0x180140380: add rdx, rbx
    rdx = v7105;

    // 0x180140383: add rdx, rdi
    rdx = v7233;

    // 0x180140386: add rdx, r9
    rdx = v7254;

    // 0x180140391: mov rdi, r8
    rdi = v7134;

    // 0x180140394: mov r8, qword ptr [rbp - 0x140]
    r8 = v4190;

    // 0x18014039b: add r8, rdi
    r8 = t226;

    // 0x18014039e: add rax, rdi
    rax = t227;

    // 0x1801403a1: sub rdi, qword ptr [rbp - 0xb0]
    rdi = v7295;

    // 0x1801403b5: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v7325;

    // 0x1801403c7: add rdi, r8
    rdi = t228;

    // 0x1801403ca: mov r9, qword ptr [rbp - 0x148]
    r9 = v4065;

    // 0x1801403d4: add rdi, r9
    rdi = t229;

    // 0x1801403d7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2831;

    // 0x1801403e1: mov r11, r9
    r11 = v7367;

    // 0x1801403e4: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4643;

    // 0x1801403eb: mov r10, qword ptr [rbp - 0x120]
    r10 = v5094;

    // 0x1801403f8: sub r8, rcx
    r8 = t230;

    // 0x180140405: add r9, r8
    r9 = t231;

    // 0x180140408: imul r9, r15
    r9 = v7407;

    // 0x18014040c: add r9, rcx
    r9 = t232;

    // 0x18014040f: mov r8, r13
    r8 = v7109;

    // 0x180140412: sub r8, r9
    r8 = t233;

    // 0x18014041f: add rcx, r8
    rcx = t234;

    // 0x180140422: mov r13, qword ptr [rbp - 0x20]
    r13 = v4614;

    // 0x18014042a: add rcx, r9
    rcx = v7419;

    // 0x180140437: sub r8, rcx
    r8 = t235;

    // 0x180140444: add r9, rcx
    r9 = t236;

    // 0x18014044b: add r9, r8
    r9 = v7473;

    // 0x180140456: imul rdi, qword ptr [rbp - 0x98]
    rdi = t237;

    // 0x18014046f: sub r11, rdi
    r11 = t238;

    // 0x180140472: add rcx, r11
    rcx = t239;

    // 0x180140479: sub r11, rcx
    r11 = v7518;

    // 0x180140486: add r8, r11
    r8 = t240;

    // 0x18014048d: add rdx, rdi
    rdx = t241;

    // 0x180140490: add rdx, rcx
    rdx = v7564;

    // 0x18014049d: add rcx, rdx
    rcx = t242;

    // 0x1801404a4: add rcx, r8
    rcx = v7582;

    // 0x1801404af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6647;

    // 0x1801404d9: mov r9, rsi
    r9 = v6816;

    // 0x1801404dc: add rdx, rcx
    rdx = v7638;

    // 0x1801404f1: mov rdi, r14
    rdi = v7174;

    // 0x1801404f4: add rcx, r14
    rcx = t243;

    // 0x1801404f7: imul rcx, r15
    rcx = v7675;

    // 0x1801404fb: sub rdi, rcx
    rdi = t244;

    // 0x180140508: add rdx, rdi
    rdx = t245;

    // 0x18014050f: sub rdi, rdx
    rdi = v7687;

    // 0x18014051c: add rsi, rdi
    rsi = t246;

    // 0x18014051f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7719;

    // 0x180140524: sub rdi, rsi
    rdi = t247;

    // 0x180140527: mov r8, rdi
    r8 = v7731;

    // 0x180140534: add rdi, r8
    rdi = t248;

    // 0x18014053b: add rax, rcx
    rax = t249;

    // 0x18014053e: add rax, rdx
    rax = v7755;

    // 0x180140541: add rax, rsi
    rax = t250;

    // 0x180140544: add rax, rdi
    rax = v7771;

    // 0x180140551: add rcx, rax
    rcx = t251;

    // 0x180140554: add rcx, qword ptr [rbp - 0x30]
    rcx = t252;

    // 0x18014055f: pop rbp
    rbp = v2057;

    // 0x18040180c: mov rsp, r12
    rsp = v6826;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6290;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6303;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6545;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6818;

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
    r9 = v6935;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7022;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7086;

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
    rax = v7276;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7837;

    // 0x180019c53: mov rbp, rdx
    rbp = v7847;

    // 0x180019c56: mov rsi, rcx
    rsi = v7845;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6190;

    // 0x180019c6b: mov rdi, r9
    rdi = v7859;

    // 0x180019c6e: imul rdi, rdx
    rdi = t253;

    // 0x180019c72: mov r8, rdi
    r8 = v8025;

    // 0x180019c75: shr r8, 0x20
    r8 = t254;

    // 0x180019c79: mov rcx, rdi
    rcx = v8025;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t255;

    // 0x180019c80: shr r8, cl
    r8 = t256;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8064;

    // 0x180019c97: sub rcx, r12
    rcx = v8066;

    // 0x180019ca3: xor rdi, r8
    rdi = t257;

    // 0x180019ca6: imul rdi, rdx
    rdi = t258;

    // 0x180019caa: xor rdi, r9
    rdi = t259;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8062;

    // 0x180019cb8: sub rcx, r13
    rcx = v8116;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8019;

    // 0x180019cc4: sub rax, r13
    rax = v8064;

    // 0x180019cd1: imul rcx, rdi
    rcx = t260;

    // 0x180019cdf: xor r15, rcx
    r15 = t261;

    // 0x180019ce7: mov rbp, rax
    rbp = v8139;

    // 0x180019cea: mov ecx, r15d
    rcx = t262;

    // 0x180019cfa: imul rcx, rdi
    rcx = t263;

    // 0x180019d08: xor rdx, rcx
    rdx = t264;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8193;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8200;

    // 0x180019d11: add rbp, rax
    rbp = v8139;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8137;

    // 0x180019d23: cmova rbp, rdx
    rbp = t265;

    // 0x180019d31: imul rax, rdi
    rax = t266;

    // 0x180019d44: xor rcx, r9
    rcx = t267;

    // 0x180019d47: xor rcx, rax
    rcx = t268;

    // 0x180019d54: imul rax, rdi
    rax = t269;

    // 0x180019d5f: sub r8, rax
    r8 = t270;

    // 0x180019d62: mov rdx, rbp
    rdx = v8246;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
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
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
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
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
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
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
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
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039ea24: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176310a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181763118: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18176312a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18176313c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x181763151: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18013f553: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18013f562: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd0;
    *(uint8_t*)0x7fff001fed66 = 0x22;
    *(uint8_t*)0x7fff001fed65 = 0xf7;
    *(uint8_t*)0x7fff001fed64 = 0x6e;
    *(uint8_t*)0x7fff001fed63 = 0xb8;
    *(uint8_t*)0x7fff001fed62 = 0x62;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x18013f56e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x18013f577: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2857;

    // 0x18013f58b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t362;
    *(uint8_t*)0x7fff001fed96 = t363;
    *(uint8_t*)0x7fff001fed95 = t364;
    *(uint8_t*)0x7fff001fed94 = t365;
    *(uint8_t*)0x7fff001fed93 = t366;
    *(uint8_t*)0x7fff001fed92 = t367;
    *(uint8_t*)0x7fff001fed91 = t368;
    *(uint64_t*)0x7fff001fed90 = v2872;

    // 0x18013f5b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x219d3b8fa354e3d0;

    // 0x18013f5ff: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t369;
    *(uint8_t*)0x7fff001fee0e = t370;
    *(uint8_t*)0x7fff001fee0d = t371;
    *(uint8_t*)0x7fff001fee0c = t372;
    *(uint8_t*)0x7fff001fee0b = t373;
    *(uint8_t*)0x7fff001fee0a = t374;
    *(uint8_t*)0x7fff001fee09 = t375;
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x18013f60b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t376;
    *(uint8_t*)0x7fff001fecce = t377;
    *(uint8_t*)0x7fff001feccd = t378;
    *(uint8_t*)0x7fff001feccc = t379;
    *(uint8_t*)0x7fff001feccb = t380;
    *(uint8_t*)0x7fff001fecca = t381;
    *(uint8_t*)0x7fff001fecc9 = t382;
    *(uint64_t*)0x7fff001fecc8 = v2978;

    // 0x18013f61a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t383;
    *(uint8_t*)0x7fff001fecc6 = t384;
    *(uint8_t*)0x7fff001fecc5 = t385;
    *(uint8_t*)0x7fff001fecc4 = t386;
    *(uint8_t*)0x7fff001fecc3 = t387;
    *(uint8_t*)0x7fff001fecc2 = t388;
    *(uint8_t*)0x7fff001fecc1 = t389;
    *(uint64_t*)0x7fff001fecc0 = v2991;

    // 0x18013f629: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t390;
    *(uint8_t*)0x7fff001fecd6 = t391;
    *(uint8_t*)0x7fff001fecd5 = t392;
    *(uint8_t*)0x7fff001fecd4 = t393;
    *(uint8_t*)0x7fff001fecd3 = t394;
    *(uint8_t*)0x7fff001fecd2 = t395;
    *(uint8_t*)0x7fff001fecd1 = t396;
    *(uint64_t*)0x7fff001fecd0 = v3004;

    // 0x18013f640: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0x85;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0x6b;
    *(uint8_t*)0x7fff001fedaa = 0x97;
    *(uint8_t*)0x7fff001feda9 = 0x20;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x18013f64f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xa7;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0xf2;
    *(uint8_t*)0x7fff001fed8c = 0xde;
    *(uint8_t*)0x7fff001fed8b = 0x7d;
    *(uint8_t*)0x7fff001fed8a = 0x71;
    *(uint8_t*)0x7fff001fed89 = 0x39;
    *(uint64_t*)0x7fff001fed88 = v3032;

    // 0x18013f65e: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xbb;
    *(uint8_t*)0x7fff001fecde = 0xa6;
    *(uint8_t*)0x7fff001fecdd = 0xd1;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x4e;
    *(uint8_t*)0x7fff001fecda = 0xf2;
    *(uint8_t*)0x7fff001fecd9 = 0xc;
    *(uint64_t*)0x7fff001fecd8 = v3045;

    // 0x18013f669: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x18013f67c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x47cf338665128b77;

    // 0x18013f683: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3096;

    // 0x18013f691: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x47cf338665128b78;

    // 0x18013f694: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x18013f6ad: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa38abf2f06c93434;

    // 0x18013f6b4: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x18013f6c1: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa38abf2f06c93433;

    // 0x18013f6c7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18013f6e3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t397;
    *(uint8_t*)0x7fff001fed76 = t398;
    *(uint8_t*)0x7fff001fed75 = t399;
    *(uint8_t*)0x7fff001fed74 = t400;
    *(uint8_t*)0x7fff001fed73 = t401;
    *(uint8_t*)0x7fff001fed72 = t402;
    *(uint8_t*)0x7fff001fed71 = t403;
    *(uint64_t*)0x7fff001fed70 = v2885;

    // 0x18013f743: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2908;

    // 0x18013f775: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3354;

    // 0x18013f7fb: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3316;

    // 0x18013f841: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v3597;

    // 0x18013f84c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t411;
    *(uint8_t*)0x7fff001fed26 = t412;
    *(uint8_t*)0x7fff001fed25 = t413;
    *(uint8_t*)0x7fff001fed24 = t414;
    *(uint8_t*)0x7fff001fed23 = t415;
    *(uint8_t*)0x7fff001fed22 = t416;
    *(uint8_t*)0x7fff001fed21 = t417;
    *(uint64_t*)0x7fff001fed20 = v3616;

    // 0x18013f894: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2cddbc6761720f79;

    // 0x18013f95c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = v2870;

    // 0x18013f9a1: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xfc;
    *(uint8_t*)0x7fff001feda6 = 0xc3;
    *(uint8_t*)0x7fff001feda5 = 0xc3;
    *(uint8_t*)0x7fff001feda4 = 0x1c;
    *(uint8_t*)0x7fff001feda3 = 0xf1;
    *(uint8_t*)0x7fff001feda2 = 0xa7;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v2889;

    // 0x18013f9ad: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4034;

    // 0x18013f9b4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3730;

    // 0x18013f9c1: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4065;

    // 0x18013f9e1: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t425;
    *(uint8_t*)0x7fff001fee2f = t425;

    // 0x18013fa0a: and edx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x18013fa0f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v4159;

    // 0x18013fa20: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t434;
    *(uint8_t*)0x7fff001fecf6 = t435;
    *(uint8_t*)0x7fff001fecf5 = t436;
    *(uint8_t*)0x7fff001fecf4 = t437;
    *(uint8_t*)0x7fff001fecf3 = t438;
    *(uint8_t*)0x7fff001fecf2 = t439;
    *(uint8_t*)0x7fff001fecf1 = t440;
    *(uint64_t*)0x7fff001fecf0 = v4190;

    // 0x18013fb09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4456;

    // 0x18013fb58: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e4767adb54e9eb5;

    // 0x18013fb8f: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4614;

    // 0x18013fb9d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x9b;
    *(uint8_t*)0x7fff001fecfe = 0x55;
    *(uint8_t*)0x7fff001fecfd = 0x5a;
    *(uint8_t*)0x7fff001fecfc = 0x1e;
    *(uint8_t*)0x7fff001fecfb = 0x70;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0xa;
    *(uint64_t*)0x7fff001fecf8 = v4643;

    // 0x18013fba8: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v4473;

    // 0x18013fbc4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t448;
    *(uint8_t*)0x7fff001fedfe = t449;
    *(uint8_t*)0x7fff001fedfd = t450;
    *(uint8_t*)0x7fff001fedfc = t451;
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint64_t*)0x7fff001fedf8 = v4696;

    // 0x18013fc98: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4929;

    // 0x18013fce2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x82ba689c1b0ba086;

    // 0x18013fd21: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x77;
    *(uint8_t*)0x7fff001fed16 = 0x40;
    *(uint8_t*)0x7fff001fed15 = 0x7c;
    *(uint8_t*)0x7fff001fed14 = 0x35;
    *(uint8_t*)0x7fff001fed13 = 0xd3;
    *(uint8_t*)0x7fff001fed12 = 0xfb;
    *(uint8_t*)0x7fff001fed11 = 0x91;
    *(uint64_t*)0x7fff001fed10 = v5094;

    // 0x18013fd53: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xd0;
    *(uint8_t*)0x7fff001fedee = 0x22;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0x6e;
    *(uint8_t*)0x7fff001fedeb = 0xb8;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v5158;

    // 0x18013fd78: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v5223;

    // 0x18013fd8e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5252;

    // 0x18013fdc9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5303;

    // 0x18013fdd6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5330;

    // 0x18013fdda: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5043;

    // 0x18013fde8: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t462;
    *(uint8_t*)0x7fff001fed46 = t463;
    *(uint8_t*)0x7fff001fed45 = t464;
    *(uint8_t*)0x7fff001fed44 = t465;
    *(uint8_t*)0x7fff001fed43 = t466;
    *(uint8_t*)0x7fff001fed42 = t467;
    *(uint8_t*)0x7fff001fed41 = t468;
    *(uint64_t*)0x7fff001fed40 = v5363;

    // 0x18013fe09: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5392;

    // 0x18013fe1b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v5412;

    // 0x18013fe28: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t476;
    *(uint8_t*)0x7fff001fed2e = t477;
    *(uint8_t*)0x7fff001fed2d = t478;
    *(uint8_t*)0x7fff001fed2c = t479;
    *(uint8_t*)0x7fff001fed2b = t480;
    *(uint8_t*)0x7fff001fed2a = t481;
    *(uint8_t*)0x7fff001fed29 = t482;
    *(uint64_t*)0x7fff001fed28 = v5432;

    // 0x18013fe78: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t483;
    *(uint8_t*)0x7fff001fed56 = t484;
    *(uint8_t*)0x7fff001fed55 = t485;
    *(uint8_t*)0x7fff001fed54 = t486;
    *(uint8_t*)0x7fff001fed53 = t487;
    *(uint8_t*)0x7fff001fed52 = t488;
    *(uint8_t*)0x7fff001fed51 = t489;
    *(uint64_t*)0x7fff001fed50 = v5534;

    // 0x18013fe91: mov eax, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x18013fe94: or eax, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x18013fe97: lea ecx, [r15 + r8*2]
    *(bytes<0>*)<sym> = t492;

    // 0x18013fe9b: sub ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x18013fe9d: lea esi, [r8 + r15]
    *(bytes<0>*)<sym> = t494;

    // 0x18013fea4: sub esi, eax
    *(bytes<0>*)<sym> = t495;

    // 0x18013fea6: lea ebx, [r8 + 1]
    *(bytes<0>*)<sym> = t496;

    // 0x18013feac: and esi, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x18013feae: inc ecx
    *(bytes<0>*)<sym> = t498;

    // 0x18013feb2: sub ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x18013fec6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t500;
    *(uint8_t*)0x7fff001fed4e = t501;
    *(uint8_t*)0x7fff001fed4d = t502;
    *(uint8_t*)0x7fff001fed4c = t503;
    *(uint8_t*)0x7fff001fed4b = t504;
    *(uint8_t*)0x7fff001fed4a = t505;
    *(uint8_t*)0x7fff001fed49 = t506;
    *(uint64_t*)0x7fff001fed48 = v5632;

    // 0x18013fee1: mov edi, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x18013fee4: and edi, r11d
    *(bytes<0>*)<sym> = t508;

    // 0x18013fee7: and r12d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x18013feea: and eax, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x18013feed: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t511;
    *(uint8_t*)0x7fff001fee2a = t512;
    *(uint8_t*)0x7fff001fee29 = t513;
    *(uint32_t*)0x7fff001fee28 = v5674;

    // 0x18013fef0: and ebx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x18013fef3: and edx, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x18013fef9: and ecx, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x18013ff00: mov eax, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x18013ff03: and eax, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x18013ff06: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t519;
    *(uint8_t*)0x7fff001fedca = t520;
    *(uint8_t*)0x7fff001fedc9 = t521;
    *(uint8_t*)0x7fff001fedc8 = t522;
    *(uint32_t*)0x7fff001fedc8 = v5725;

    // 0x18013ff10: lea edx, [rsi + r15]
    *(bytes<0>*)<sym> = t523;

    // 0x18013ff14: or r15d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x18013ff1a: cmp edi, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x18013ff21: add edx, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x18013ff26: and eax, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x18013ff29: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t528;
    *(uint8_t*)0x7fff001fedda = t529;
    *(uint8_t*)0x7fff001fedd9 = t530;
    *(uint8_t*)0x7fff001fedd8 = t531;
    *(uint32_t*)0x7fff001fedd8 = v5788;

    // 0x18013ff2c: sub edx, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x18013ff2f: cmp ebx, 1
    *(bytes<0>*)<sym> = t533;

    // 0x18013ff32: mov edi, esi
    *(bytes<0>*)<sym> = t534;

    // 0x18013ff34: adc edi, 0
    *(bytes<0>*)<sym> = t535;

    // 0x18013ff37: and edi, 0x1ff
    *(bytes<0>*)<sym> = t536;

    // 0x18013ff3f: cmp dword ptr [rbp - 8], r12d
    *(bytes<0>*)<sym> = t537;

    // 0x18013ff46: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t538;
    *(uint32_t*)0x7fff001fedcc = t539;

    // 0x18013ff4c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x18013ff56: sub edx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x18013ff5a: and eax, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x18013ff5d: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = t543;
    *(uint8_t*)0x7fff001fedd6 = t544;
    *(uint8_t*)0x7fff001fedd5 = t545;
    *(uint8_t*)0x7fff001fedd4 = t546;
    *(uint32_t*)0x7fff001fedd4 = v5894;

    // 0x18013ff60: lea eax, [rdx + r12]
    *(bytes<0>*)<sym> = t547;

    // 0x18013ff64: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t548;
    *(uint8_t*)0x7fff001fed5e = t549;
    *(uint8_t*)0x7fff001fed5d = t550;
    *(uint8_t*)0x7fff001fed5c = t551;
    *(uint8_t*)0x7fff001fed5b = t552;
    *(uint8_t*)0x7fff001fed5a = t553;
    *(uint8_t*)0x7fff001fed59 = t554;
    *(uint64_t*)0x7fff001fed58 = v5910;

    // 0x18013ff6b: lea r10d, [rax + rdi]
    *(bytes<0>*)<sym> = t555;

    // 0x18013ff72: and eax, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x18013ff75: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint32_t*)0x7fff001feddc = v5928;

    // 0x18013ff78: and edx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x18013ff7c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x18013ff81: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = t563;

    // 0x18013ff84: add edx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x18013ff86: sub r10d, edx
    *(bytes<0>*)<sym> = t565;

    // 0x18013ff8c: and eax, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x18013ff9e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v6019;

    // 0x18013ffa6: mov ebx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x18013ffa9: or ebx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x18013ffab: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t576;
    *(uint8_t*)0x7fff001fedd2 = t577;
    *(uint8_t*)0x7fff001fedd1 = t578;
    *(uint8_t*)0x7fff001fedd0 = t579;
    *(uint32_t*)0x7fff001fedd0 = v6047;

    // 0x18013ffb4: cmp dword ptr [rbp - 0x68], r11d
    *(bytes<0>*)<sym> = t580;

    // 0x18013ffbb: add esi, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x18013ffc0: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t582;

    // 0x18013ffc9: and ebx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x18013ffcc: or ebx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x18013ffd4: cmp edi, r14d
    *(bytes<0>*)<sym> = t585;

    // 0x18013ffdc: test dword ptr [rbp - 0xd8], 0x7fffff
    *(bytes<0>*)<sym> = t586;

    // 0x18013ffea: and esi, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x18013ffed: or esi, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x18013fff1: cmp dword ptr [rbp - 0x5c], r11d
    *(bytes<0>*)<sym> = t589;

    // 0x18014000d: mov qword ptr [r12 + r11], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6190;

    // 0x180140011: mov r11d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t539;

    // 0x180140015: add r15d, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x180140018: neg r15d
    *(bytes<0>*)<sym> = t591;

    // 0x18014001d: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t592;

    // 0x180140028: and edi, r11d
    *(bytes<0>*)<sym> = t593;

    // 0x18014002b: or edi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x18014002f: cmp eax, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x18014003d: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t596;
    *(uint8_t*)0x7fff001fee46 = t597;
    *(uint8_t*)0x7fff001fee45 = t598;
    *(uint8_t*)0x7fff001fee44 = t599;
    *(uint8_t*)0x7fff001fee43 = t600;
    *(uint8_t*)0x7fff001fee42 = t601;
    *(uint8_t*)0x7fff001fee41 = t602;
    *(uint64_t*)0x7fff001fee40 = v6277;

    // 0x180140047: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
    *(uint64_t*)0x7fff001fee48 = v6290;

    // 0x180140052: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t610;
    *(uint8_t*)0x7fff001fee7e = t611;
    *(uint8_t*)0x7fff001fee7d = t612;
    *(uint8_t*)0x7fff001fee7c = t613;
    *(uint8_t*)0x7fff001fee7b = t614;
    *(uint8_t*)0x7fff001fee7a = t615;
    *(uint8_t*)0x7fff001fee79 = t616;
    *(uint64_t*)0x7fff001fee78 = v6303;

    // 0x18014005c: test edx, edx
    *(bytes<0>*)<sym> = v5975;

    // 0x180140062: and r11d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t617;

    // 0x180140066: or r11d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x180140069: add edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t619;

    // 0x18014006c: add edi, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x18014006f: add r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t621;

    // 0x180140073: add r8d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x180140076: add r8d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x180140079: sub r8d, edi
    *(bytes<0>*)<sym> = t624;

    // 0x1801400e7: mov qword ptr [r15 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t625;
    *(uint8_t*)0x7fff001feebe = t626;
    *(uint8_t*)0x7fff001feebd = t627;
    *(uint8_t*)0x7fff001feebc = t628;
    *(uint8_t*)0x7fff001feebb = t629;
    *(uint8_t*)0x7fff001feeba = t630;
    *(uint8_t*)0x7fff001feeb9 = t631;
    *(uint64_t*)0x7fff001feeb8 = v6545;

    // 0x180140169: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xbb;
    *(uint8_t*)0x7fff001fee26 = 0xa6;
    *(uint8_t*)0x7fff001fee25 = 0xd1;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x4e;
    *(uint8_t*)0x7fff001fee22 = 0xf2;
    *(uint8_t*)0x7fff001fee21 = 0xc;
    *(uint64_t*)0x7fff001fee20 = v6647;

    // 0x1801401d4: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t632;
    *(uint8_t*)0x7fff001feec6 = t633;
    *(uint8_t*)0x7fff001feec5 = t634;
    *(uint8_t*)0x7fff001feec4 = t635;
    *(uint8_t*)0x7fff001feec3 = t636;
    *(uint8_t*)0x7fff001feec2 = t637;
    *(uint8_t*)0x7fff001feec1 = t638;
    *(uint64_t*)0x7fff001feec0 = v6818;

    // 0x180140244: mov qword ptr [r13 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t639;
    *(uint8_t*)0x7fff001fef0e = t640;
    *(uint8_t*)0x7fff001fef0d = t641;
    *(uint8_t*)0x7fff001fef0c = t642;
    *(uint8_t*)0x7fff001fef0b = t643;
    *(uint8_t*)0x7fff001fef0a = t644;
    *(uint8_t*)0x7fff001fef09 = t645;
    *(uint64_t*)0x7fff001fef08 = v6935;

    // 0x180140264: movzx eax, dl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x18014027e: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v7022;

    // 0x1801402c1: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t655;
    *(uint8_t*)0x7fff001fef66 = t656;
    *(uint8_t*)0x7fff001fef65 = t657;
    *(uint8_t*)0x7fff001fef64 = t658;
    *(uint8_t*)0x7fff001fef63 = t659;
    *(uint8_t*)0x7fff001fef62 = t660;
    *(uint8_t*)0x7fff001fef61 = t661;
    *(uint64_t*)0x7fff001fef60 = v7086;

    // 0x180140389: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7276;

    // 0x18014044e: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v7485;

    // 0x1801404a7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v7594;

    // 0x1801404b3: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7613;

    // 0x1801404df: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7652;

    // 0x18040180f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x180401814;

    // 0x18040181c: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x180401821;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t676;
    *(uint8_t*)0x7fff001feff6 = t677;
    *(uint8_t*)0x7fff001feff5 = t678;
    *(uint8_t*)0x7fff001feff4 = t679;
    *(uint8_t*)0x7fff001feff3 = t680;
    *(uint8_t*)0x7fff001feff2 = t681;
    *(uint8_t*)0x7fff001feff1 = t682;
    *(uint64_t*)0x7fff001feff0 = v7853;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t683;
    *(uint8_t*)0x7fff001fefee = t684;
    *(uint8_t*)0x7fff001fefed = t685;
    *(uint8_t*)0x7fff001fefec = t686;
    *(uint8_t*)0x7fff001fefeb = t687;
    *(uint8_t*)0x7fff001fefea = t688;
    *(uint8_t*)0x7fff001fefe9 = t689;
    *(uint64_t*)0x7fff001fefe8 = v7857;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t690;
    *(uint8_t*)0x7fff001fefe6 = t691;
    *(uint8_t*)0x7fff001fefe5 = t692;
    *(uint8_t*)0x7fff001fefe4 = t693;
    *(uint8_t*)0x7fff001fefe3 = t694;
    *(uint8_t*)0x7fff001fefe2 = t695;
    *(uint8_t*)0x7fff001fefe1 = t696;
    *(uint64_t*)0x7fff001fefe0 = v7877;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7867;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint64_t*)0x7fff001fefd0 = v7873;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t704;
    *(uint8_t*)0x7fff001fefce = t705;
    *(uint8_t*)0x7fff001fefcd = t706;
    *(uint8_t*)0x7fff001fefcc = t707;
    *(uint8_t*)0x7fff001fefcb = t708;
    *(uint8_t*)0x7fff001fefca = t709;
    *(uint8_t*)0x7fff001fefc9 = t710;
    *(uint64_t*)0x7fff001fefc8 = v7831;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t711;
    *(uint8_t*)0x7fff001fefc6 = t712;
    *(uint8_t*)0x7fff001fefc5 = t713;
    *(uint8_t*)0x7fff001fefc4 = t714;
    *(uint8_t*)0x7fff001fefc3 = t715;
    *(uint8_t*)0x7fff001fefc2 = t716;
    *(uint8_t*)0x7fff001fefc1 = t717;
    *(uint64_t*)0x7fff001fefc0 = v7887;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t718;
    *(uint8_t*)0x7fff001fefbe = t719;
    *(uint8_t*)0x7fff001fefbd = t720;
    *(uint8_t*)0x7fff001fefbc = t721;
    *(uint8_t*)0x7fff001fefbb = t722;
    *(uint8_t*)0x7fff001fefba = t723;
    *(uint8_t*)0x7fff001fefb9 = t724;
    *(uint64_t*)0x7fff001fefb8 = v7865;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8019;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8019;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t725;
    *(uint8_t*)0x7fff001fefb6 = t726;
    *(uint8_t*)0x7fff001fefb5 = t727;
    *(uint8_t*)0x7fff001fefb4 = t728;
    *(uint8_t*)0x7fff001fefb3 = t729;
    *(uint8_t*)0x7fff001fefb2 = t730;
    *(uint8_t*)0x7fff001fefb1 = t731;
    *(uint64_t*)0x7fff001fefb0 = v8013;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8118;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t732;
    *(uint8_t*)0x7fff001fef86 = t733;
    *(uint8_t*)0x7fff001fef85 = t734;
    *(uint8_t*)0x7fff001fef84 = t735;
    *(uint8_t*)0x7fff001fef83 = t736;
    *(uint8_t*)0x7fff001fef82 = t737;
    *(uint8_t*)0x7fff001fef81 = t738;
    *(uint64_t*)0x7fff001fef80 = v8015;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t739;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8137;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t741;
    *(uint8_t*)0x7fff001fefa6 = t742;
    *(uint8_t*)0x7fff001fefa5 = t743;
    *(uint8_t*)0x7fff001fefa4 = t744;
    *(uint8_t*)0x7fff001fefa3 = t745;
    *(uint8_t*)0x7fff001fefa2 = t746;
    *(uint8_t*)0x7fff001fefa1 = t747;
    *(uint64_t*)0x7fff001fefa0 = v7859;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;
```
