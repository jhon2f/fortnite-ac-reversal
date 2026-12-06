# Devirtualized pseudocode — chain driver_1403da1b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da1b3` |
| seed | `0xeb7fefd99c584c91` |
| insns_emulated | `3679` |
| expected_insns | `1271` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc79933e5126b0710` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1218 |
| raw mem_writes | 6034 |
| stmts after lifting | 2712 |
| constant-only writes before fold | 1504 |
| constant-only writes after fold  | 1504 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 876 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0xc79933e5126af500
   rcx = 0x4268666a986440ac
   rdx = 0xff51afd7ed558ccd
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc79933e5126b0712
```

## CSE common sub-expressions

```
    t1 = (v4012 & v4033)
    t2 = (v4046 - v3964)
    t3 = (v4061 + v3964)
    t4 = (v4204 ^ v4202)
    t5 = (v4206 * v4202)
    t6 = (v4217 >> 0x3c)
    t7 = (v4226 >> 0x20)
    t8 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
    t9 = (v4244 ^ v4242)
   t10 = (v4246 * v4242)
   t11 = (v4257 >> 0x3c)
   t12 = (v4266 >> 0x20)
   t13 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t14 = (v4235 ^ v4213)
   t15 = (v4282 * v4202)
   t16 = (v4275 ^ v4253)
   t17 = (v4293 * v4242)
   t18 = (v4300 ^ v4289)
   t19 = (v4311 ^ v4304)
   t20 = (v4322 ^ v4320)
   t21 = (v4324 * v4320)
   t22 = (v4335 >> 0x3c)
   t23 = (v4344 >> 0x20)
   t24 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t25 = (v4353 ^ v4331)
   t26 = (v4360 * v4320)
   t27 = (v4367 ^ v4289)
   t28 = (v4378 ^ v4371)
   t29 = (v4380 | v4313)
   t30 = concat(0x0, ((v4445 == 1) ? 0x1 : 0x0))
   t31 = (v4451 ^ v4449)
   t32 = (v4464 * v4449)
   t33 = (v4475 >> 0x3c)
   t34 = (v4484 >> 0x20)
   t35 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t36 = (v4493 ^ v4471)
   t37 = (v4643 * v4449)
   t38 = concat(0x0, (0x1 & ((v4445 == 1) ? 0x1 : 0x0)))
   t39 = (v4650 ^ v4289)
   t40 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4689)
   t42 = zext<?>(v4692)
   t43 = (v4200 ^ v4713)
   t44 = (v4715 * v4713)
   t45 = (v4726 >> 0x3c)
   t46 = (v4735 >> 0x20)
   t47 = (v4737 >> (zext<64>(extract<7:0>(v4728)) & 0x3f))
   t48 = (v4744 ^ v4722)
   t49 = (v4751 * v4713)
   t50 = (v4758 ^ v4289)
   t51 = (v4788 - v4780)
   t52 = (v4798 + v4790)
   t53 = (v4800 * v4700)
   t54 = (v4850 + v4780)
   t55 = (v5044 - v4854)
   t56 = concat(extract<63:8>(v4289), 0x0)
   t57 = (v5269 - v4854)
   t58 = (v5271 - v5067)
   t59 = (v5327 + v5279)
   t60 = (v5512 + v4854)
   t61 = (v5522 - v5514)
   t62 = (v5726 - v4854)
   t63 = (v5728 - v5067)
   t64 = (v5760 + v5752)
   t65 = (v5514 + v4500)
   t66 = (v5786 + v5778)
   t67 = (v5856 - v5849)
   t68 = (v5858 - v5943)
   t69 = (v5959 * v4693)
   t70 = (v6010 - v5961)
   t71 = (v5961 + v6026)
   t72 = (v6030 + v6032)
   t73 = (v5951 - v6032)
   t74 = (v6082 - v5961)
   t75 = (v6090 - v6026)
   t76 = (v6794 - v6768)
   t77 = (v6786 ^ v4604)
   t78 = (v6829 - v6810)
   t79 = (v6796 - v6848)
   t80 = (v7035 * v4693)
   t81 = (v7092 & v7072)
   t82 = (v6985 >> 0x28)
   t83 = (v7221 >> 0x27)
   t84 = zext<?>(v7252)
   t85 = (v7015 & v7269)
   t86 = (v7286 << 0x28)
   t87 = (v7294 | v7271)
   t88 = (v7308 - v7312)
   t89 = (v7322 - v7312)
   t90 = (v7312 + v6844)
   t91 = (v7314 - v6844)
   t92 = (v7324 - v6844)
   t93 = (v7340 - v7356)
   t94 = (v7348 - v7356)
   t95 = (v7356 + v7368)
   t96 = (v7372 - v7368)
   t97 = (v7332 + v7380)
   t98 = (v7398 - v7380)
   t99 = (v7483 | v7490)
  t100 = (v7473 * v7492)
  t101 = (v7471 + v7499)
  t102 = (v7522 - v7516)
  t103 = (v7532 + v7524)
  t104 = (v7556 - v7564)
  t105 = (v7568 - v7518)
  t106 = (v7518 + v3943)
  t107 = (v7584 + v7564)
  t108 = (v7643 - v7457)
  t109 = (v7645 - v5882)
  t110 = (v7663 + v7661)
  t111 = (v7709 | v7366)
  t112 = (v7725 * v7665)
  t113 = (v7740 + v7732)
  t114 = (v7780 ^ v4604)
  t115 = (v7820 - v7219)
  t116 = (v7858 >> 0x2e)
  t117 = (v7867 * v7822)
  t118 = (v7219 + v7869)
  t119 = (v7877 - v7873)
  t120 = (v7810 & v7891)
  t121 = (v7799 >> 0x29)
  t122 = zext<?>(v7925)
  t123 = zext<?>(v7941)
  t124 = zext<?>(v7965)
  t125 = (v7966 << 0x29)
  t126 = -(v7873)
  t127 = (v7981 - v7887)
  t128 = (v7989 + v7974)
  t129 = (v7869 + v7887)
  t130 = (v8013 - v8005)
  t131 = (v7887 + v7873)
  t132 = (v8069 * v7492)
  t133 = (v8077 + v8067)
  t134 = (v7310 - v8081)
  t135 = -(v8081)
  t136 = (v8081 + v8097)
  t137 = (v8107 - v8097)
  t138 = (v7875 - v7860)
  t139 = (v8256 & v7788)
  t140 = (v8271 - v8264)
  t141 = concat(extract<63:8>(v8789), 0x1)
  t142 = (v8914 - v8906)
  t143 = (v8934 + v8264)
  t144 = (v8982 * v8990)
  t145 = (v8990 * v8916)
  t146 = (v8942 - v8998)
  t147 = (v8996 - v8998)
  t148 = (v9016 - v9012)
  t149 = (v8924 - v8998)
  t150 = (v9040 + v8902)
  t151 = (v9064 - v9012)
  t152 = (v9048 + v9012)
  t153 = (v9153 - v9151)
  t154 = (v9163 + v9155)
  t155 = (v9179 - v9151)
  t156 = (v9199 + v9197)
  t157 = (v9151 + v4500)
  t158 = (v9225 + v9217)
  t159 = (v8972 - v8992)
  t160 = (v9272 + v9264)
  t161 = (v9264 - v9282)
  t162 = (v9294 + v9286)
  t163 = (v9316 + v9308)
  t164 = (v9330 + v9338)
  t165 = (v9360 + v8992)
  t166 = (v9368 + v9282)
  t167 = (v9408 + v9400)
  t168 = (v9410 + v5811)
  t169 = (v9588 << 0x39)
  t170 = (v9592 | v4065)
  t171 = (v9484 << 0x2e)
  t172 = (v9606 | v9510)
  t173 = (v9622 * v9620)
  t174 = (v9628 >> 0x20)
  t175 = (v9637 >> 0x3c)
  t176 = (v9630 >> (zext<64>(extract<7:0>(v9639)) & 0x3f))
  t177 = (v9646 ^ v9624)
  t178 = (v9653 * v9620)
  t179 = (v9660 ^ v9613)
  t180 = (v9684 * v9664)
  t181 = (v9690 ^ v9613)
  t182 = (v9692 ^ v9686)
  t183 = (v9664 * v9590)
  t184 = (v9710 - v9706)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v4033)
  t270 = extract<55:48>(v4033)
  t271 = extract<47:40>(v4033)
  t272 = extract<39:32>(v4033)
  t273 = extract<31:24>(v4033)
  t274 = extract<23:16>(v4033)
  t275 = extract<15:8>(v4033)
  t276 = extract<63:56>(v4200)
  t277 = extract<55:48>(v4200)
  t278 = extract<47:40>(v4200)
  t279 = extract<39:32>(v4200)
  t280 = extract<31:24>(v4200)
  t281 = extract<23:16>(v4200)
  t282 = extract<15:8>(v4200)
  t283 = extract<63:56>(v4513)
  t284 = extract<55:48>(v4513)
  t285 = extract<47:40>(v4513)
  t286 = extract<39:32>(v4513)
  t287 = extract<31:24>(v4513)
  t288 = extract<23:16>(v4513)
  t289 = extract<15:8>(v4513)
  t290 = extract<63:56>(v4526)
  t291 = extract<55:48>(v4526)
  t292 = extract<47:40>(v4526)
  t293 = extract<39:32>(v4526)
  t294 = extract<31:24>(v4526)
  t295 = extract<23:16>(v4526)
  t296 = extract<15:8>(v4526)
  t297 = extract<63:56>(v4552)
  t298 = extract<55:48>(v4552)
  t299 = extract<47:40>(v4552)
  t300 = extract<39:32>(v4552)
  t301 = extract<31:24>(v4552)
  t302 = extract<23:16>(v4552)
  t303 = extract<15:8>(v4552)
  t304 = extract<63:56>(v4565)
  t305 = extract<55:48>(v4565)
  t306 = extract<47:40>(v4565)
  t307 = extract<39:32>(v4565)
  t308 = extract<31:24>(v4565)
  t309 = extract<23:16>(v4565)
  t310 = extract<15:8>(v4565)
  t311 = extract<63:56>(v4578)
  t312 = extract<55:48>(v4578)
  t313 = extract<47:40>(v4578)
  t314 = extract<39:32>(v4578)
  t315 = extract<31:24>(v4578)
  t316 = extract<23:16>(v4578)
  t317 = extract<15:8>(v4578)
  t318 = extract<63:56>(v4591)
  t319 = extract<55:48>(v4591)
  t320 = extract<47:40>(v4591)
  t321 = extract<39:32>(v4591)
  t322 = extract<31:24>(v4591)
  t323 = extract<23:16>(v4591)
  t324 = extract<15:8>(v4591)
  t325 = extract<63:56>(v4604)
  t326 = extract<55:48>(v4604)
  t327 = extract<47:40>(v4604)
  t328 = extract<39:32>(v4604)
  t329 = extract<31:24>(v4604)
  t330 = extract<23:16>(v4604)
  t331 = extract<15:8>(v4604)
  t332 = extract<63:56>(v4617)
  t333 = extract<55:48>(v4617)
  t334 = extract<47:40>(v4617)
  t335 = extract<39:32>(v4617)
  t336 = extract<31:24>(v4617)
  t337 = extract<23:16>(v4617)
  t338 = extract<15:8>(v4617)
  t339 = extract<63:56>(v4065)
  t340 = extract<55:48>(v4065)
  t341 = extract<47:40>(v4065)
  t342 = extract<39:32>(v4065)
  t343 = extract<31:24>(v4065)
  t344 = extract<23:16>(v4065)
  t345 = extract<15:8>(v4065)
  t346 = (v4661 - v4668)
  t347 = (0x1 & ((v4445 == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v4688)
  t349 = (extract<31:0>(v4686) & v4689)
  t350 = extract<63:56>(v4693)
  t351 = extract<55:48>(v4693)
  t352 = extract<47:40>(v4693)
  t353 = extract<39:32>(v4693)
  t354 = extract<31:24>(v4692)
  t355 = extract<23:16>(v4692)
  t356 = extract<15:8>(v4692)
  t357 = extract<63:56>(v4762)
  t358 = extract<55:48>(v4762)
  t359 = extract<47:40>(v4762)
  t360 = extract<39:32>(v4762)
  t361 = extract<31:24>(v4762)
  t362 = extract<23:16>(v4762)
  t363 = extract<15:8>(v4762)
  t364 = extract<63:56>(v5811)
  t365 = extract<55:48>(v5811)
  t366 = extract<47:40>(v5811)
  t367 = extract<39:32>(v5811)
  t368 = extract<31:24>(v5811)
  t369 = extract<23:16>(v5811)
  t370 = extract<15:8>(v5811)
  t371 = extract<63:56>(v6162)
  t372 = extract<55:48>(v6162)
  t373 = extract<47:40>(v6162)
  t374 = extract<39:32>(v6162)
  t375 = extract<31:24>(v6162)
  t376 = extract<23:16>(v6162)
  t377 = extract<15:8>(v6162)
  t378 = extract<63:56>(v6856)
  t379 = extract<55:48>(v6856)
  t380 = extract<47:40>(v6856)
  t381 = extract<39:32>(v6856)
  t382 = extract<31:24>(v6856)
  t383 = extract<23:16>(v6856)
  t384 = extract<15:8>(v6856)
  t385 = extract<63:56>(v6987)
  t386 = extract<55:48>(v6987)
  t387 = extract<47:40>(v6987)
  t388 = extract<39:32>(v6987)
  t389 = extract<31:24>(v6987)
  t390 = extract<23:16>(v6987)
  t391 = extract<15:8>(v6987)
  t392 = extract<63:56>(v7037)
  t393 = extract<55:48>(v7037)
  t394 = extract<47:40>(v7037)
  t395 = extract<39:32>(v7037)
  t396 = extract<31:24>(v7037)
  t397 = extract<23:16>(v7037)
  t398 = extract<15:8>(v7037)
  t399 = (extract<31:0>(v7101) + zext<?>(v7246))
  t400 = extract<63:56>(v7436)
  t401 = extract<55:48>(v7436)
  t402 = extract<47:40>(v7436)
  t403 = extract<39:32>(v7436)
  t404 = extract<31:24>(v7436)
  t405 = extract<23:16>(v7436)
  t406 = extract<15:8>(v7436)
  t407 = extract<63:56>(v7492)
  t408 = extract<55:48>(v7492)
  t409 = extract<47:40>(v7492)
  t410 = extract<39:32>(v7492)
  t411 = extract<31:24>(v7492)
  t412 = extract<23:16>(v7492)
  t413 = extract<15:8>(v7492)
  t414 = extract<63:56>(v7624)
  t415 = extract<55:48>(v7624)
  t416 = extract<47:40>(v7624)
  t417 = extract<39:32>(v7624)
  t418 = extract<31:24>(v7624)
  t419 = extract<23:16>(v7624)
  t420 = extract<15:8>(v7624)
  t421 = extract<63:56>(v7748)
  t422 = extract<55:48>(v7748)
  t423 = extract<47:40>(v7748)
  t424 = extract<39:32>(v7748)
  t425 = extract<31:24>(v7748)
  t426 = extract<23:16>(v7748)
  t427 = extract<15:8>(v7748)
  t428 = extract<63:56>(v7822)
  t429 = extract<55:48>(v7822)
  t430 = extract<47:40>(v7822)
  t431 = extract<39:32>(v7822)
  t432 = extract<31:24>(v7822)
  t433 = extract<23:16>(v7822)
  t434 = extract<15:8>(v7822)
  t435 = extract<31:0>(v7916)
  t436 = (extract<31:0>(v7916) + zext<?>(v7935))
  t437 = (v7941 - (v7925 + zext<?>(v7959)))
  t438 = extract<63:56>(v8226)
  t439 = extract<55:48>(v8226)
  t440 = extract<47:40>(v8226)
  t441 = extract<39:32>(v8226)
  t442 = extract<31:24>(v8226)
  t443 = extract<23:16>(v8226)
  t444 = extract<15:8>(v8226)
  t445 = extract<63:56>(v8264)
  t446 = extract<55:48>(v8264)
  t447 = extract<47:40>(v8264)
  t448 = extract<39:32>(v8264)
  t449 = extract<31:24>(v8264)
  t450 = extract<23:16>(v8264)
  t451 = extract<15:8>(v8264)
  t452 = extract<63:56>(v8341)
  t453 = extract<55:48>(v8341)
  t454 = extract<47:40>(v8341)
  t455 = extract<39:32>(v8341)
  t456 = extract<31:24>(v8341)
  t457 = extract<23:16>(v8341)
  t458 = extract<15:8>(v8341)
  t459 = extract<63:56>(v8362)
  t460 = extract<55:48>(v8362)
  t461 = extract<47:40>(v8362)
  t462 = extract<39:32>(v8362)
  t463 = extract<31:24>(v8362)
  t464 = extract<23:16>(v8362)
  t465 = extract<15:8>(v8362)
  t466 = extract<63:56>(v8689)
  t467 = extract<55:48>(v8689)
  t468 = extract<47:40>(v8689)
  t469 = extract<39:32>(v8689)
  t470 = extract<31:24>(v8689)
  t471 = extract<23:16>(v8689)
  t472 = extract<15:8>(v8689)
  t473 = extract<63:56>(v8702)
  t474 = extract<55:48>(v8702)
  t475 = extract<47:40>(v8702)
  t476 = extract<39:32>(v8702)
  t477 = extract<31:24>(v8702)
  t478 = extract<23:16>(v8702)
  t479 = extract<15:8>(v8702)
  t480 = extract<63:56>(v8715)
  t481 = extract<55:48>(v8715)
  t482 = extract<47:40>(v8715)
  t483 = extract<39:32>(v8715)
  t484 = extract<31:24>(v8715)
  t485 = extract<23:16>(v8715)
  t486 = extract<15:8>(v8715)
  t487 = extract<63:56>(v8728)
  t488 = extract<55:48>(v8728)
  t489 = extract<47:40>(v8728)
  t490 = extract<39:32>(v8728)
  t491 = extract<31:24>(v8728)
  t492 = extract<23:16>(v8728)
  t493 = extract<15:8>(v8728)
  t494 = extract<63:56>(v8741)
  t495 = extract<55:48>(v8741)
  t496 = extract<47:40>(v8741)
  t497 = extract<39:32>(v8741)
  t498 = extract<31:24>(v8741)
  t499 = extract<23:16>(v8741)
  t500 = extract<15:8>(v8741)
  t501 = extract<63:56>(v8055)
  t502 = extract<55:48>(v8055)
  t503 = extract<47:40>(v8055)
  t504 = extract<39:32>(v8055)
  t505 = extract<31:24>(v8055)
  t506 = extract<23:16>(v8055)
  t507 = extract<15:8>(v8055)
  t508 = extract<63:56>(v8137)
  t509 = extract<55:48>(v8137)
  t510 = extract<47:40>(v8137)
  t511 = extract<39:32>(v8137)
  t512 = extract<31:24>(v8137)
  t513 = extract<23:16>(v8137)
  t514 = extract<15:8>(v8137)
  t515 = extract<63:56>(v8776)
  t516 = extract<55:48>(v8776)
  t517 = extract<47:40>(v8776)
  t518 = extract<39:32>(v8776)
  t519 = extract<31:24>(v8776)
  t520 = extract<23:16>(v8776)
  t521 = extract<15:8>(v8776)
  t522 = extract<63:56>(v8789)
  t523 = extract<55:48>(v8789)
  t524 = extract<47:40>(v8789)
  t525 = extract<39:32>(v8789)
  t526 = extract<31:24>(v8789)
  t527 = extract<23:16>(v8789)
  t528 = extract<15:8>(v8789)
  t529 = extract<63:56>(v9132)
  t530 = extract<55:48>(v9132)
  t531 = extract<47:40>(v9132)
  t532 = extract<39:32>(v9132)
  t533 = extract<31:24>(v9132)
  t534 = extract<23:16>(v9132)
  t535 = extract<15:8>(v9132)
  t536 = extract<63:56>(v9239)
  t537 = extract<55:48>(v9239)
  t538 = extract<47:40>(v9239)
  t539 = extract<39:32>(v9239)
  t540 = extract<31:24>(v9239)
  t541 = extract<23:16>(v9239)
  t542 = extract<15:8>(v9239)
  t543 = extract<63:56>(v9466)
  t544 = extract<55:48>(v9466)
  t545 = extract<47:40>(v9466)
  t546 = extract<39:32>(v9466)
  t547 = extract<31:24>(v9466)
  t548 = extract<23:16>(v9466)
  t549 = extract<15:8>(v9466)
  t550 = extract<63:56>(v9474)
  t551 = extract<55:48>(v9474)
  t552 = extract<47:40>(v9474)
  t553 = extract<39:32>(v9474)
  t554 = extract<31:24>(v9474)
  t555 = extract<23:16>(v9474)
  t556 = extract<15:8>(v9474)
  t557 = extract<63:56>(v9506)
  t558 = extract<55:48>(v9506)
  t559 = extract<47:40>(v9506)
  t560 = extract<39:32>(v9506)
  t561 = extract<31:24>(v9506)
  t562 = extract<23:16>(v9506)
  t563 = extract<15:8>(v9506)
  t564 = extract<63:56>(v9504)
  t565 = extract<55:48>(v9504)
  t566 = extract<47:40>(v9504)
  t567 = extract<39:32>(v9504)
  t568 = extract<31:24>(v9504)
  t569 = extract<23:16>(v9504)
  t570 = extract<15:8>(v9504)
  t571 = extract<63:56>(v9460)
  t572 = extract<55:48>(v9460)
  t573 = extract<47:40>(v9460)
  t574 = extract<39:32>(v9460)
  t575 = extract<31:24>(v9460)
  t576 = extract<23:16>(v9460)
  t577 = extract<15:8>(v9460)
  t578 = extract<7:0>(v9712)
  t579 = (0x2 * extract<7:0>(v9712))
  t580 = (0x3 * extract<7:0>(v9712))
  t581 = (0x4 * extract<7:0>(v9712))
  t582 = (0x5 * extract<7:0>(v9712))
  t583 = (0x6 * extract<7:0>(v9712))
  t584 = (0x7 * extract<7:0>(v9712))
  t585 = (0x8 * extract<7:0>(v9712))
  t586 = (0x9 * extract<7:0>(v9712))
  t587 = (0xa * extract<7:0>(v9712))
  t588 = (0xb * extract<7:0>(v9712))
  t589 = (0xc * extract<7:0>(v9712))
  t590 = (0xd * extract<7:0>(v9712))
  t591 = (0xe * extract<7:0>(v9712))
  t592 = (0xf * extract<7:0>(v9712))
  t593 = (0x10 * extract<7:0>(v9712))
  t594 = (0x11 * extract<7:0>(v9712))
  t595 = (0x12 * extract<7:0>(v9712))
  t596 = (0x13 * extract<7:0>(v9712))
  t597 = (0x14 * extract<7:0>(v9712))
  t598 = (0x15 * extract<7:0>(v9712))
  t599 = (0x16 * extract<7:0>(v9712))
  t600 = (0x17 * extract<7:0>(v9712))
  t601 = (0x18 * extract<7:0>(v9712))
  t602 = (0x19 * extract<7:0>(v9712))
  t603 = (0x1a * extract<7:0>(v9712))
  t604 = (0x1b * extract<7:0>(v9712))
  t605 = (0x1c * extract<7:0>(v9712))
  t606 = (0x1d * extract<7:0>(v9712))
  t607 = (0x1e * extract<7:0>(v9712))
  t608 = (0x1f * extract<7:0>(v9712))
  t609 = (0x20 * extract<7:0>(v9712))
  t610 = (0x21 * extract<7:0>(v9712))
  t611 = (0x22 * extract<7:0>(v9712))
  t612 = (0x23 * extract<7:0>(v9712))
  t613 = (0x24 * extract<7:0>(v9712))
  t614 = (0x25 * extract<7:0>(v9712))
  t615 = (0x26 * extract<7:0>(v9712))
  t616 = (0x27 * extract<7:0>(v9712))
  t617 = (0x28 * extract<7:0>(v9712))
  t618 = (0x29 * extract<7:0>(v9712))
  t619 = (0x2a * extract<7:0>(v9712))
  t620 = (0x2b * extract<7:0>(v9712))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14251ba0b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415eb924: mov rbp, rsp
    rbp = v2770;

    // 0x1415eb92e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1415eb96f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1415eb97e: mov rax, rcx
    rax = v2854;

    // 0x1415eb981: mov r8, rcx
    r8 = v2854;

    // 0x1415eb987: mov rsi, rax
    rsi = v2860;

    // 0x1415eb99a: mov rsi, rcx
    rsi = v2880;

    // 0x1415eb99d: imul rsi, rdx
    rsi = v2888;

    // 0x1415eb9a1: mov r15, rdx
    r15 = v2850;

    // 0x1415eb9e7: imul r9, rdx
    r9 = v2956;

    // 0x1415eb9eb: mov rbx, rdx
    rbx = v2927;

    // 0x1415eba13: add r11, rcx
    r11 = v3025;

    // 0x1415eba41: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1415eba49: mov r9, r12
    r9 = v2673;

    // 0x1415eba53: mov rsi, rdi
    rsi = v3080;

    // 0x1415eba97: mov rsi, rdi
    rsi = v3080;

    // 0x1415eba9a: mov r8, rdi
    r8 = v3080;

    // 0x1415ebaaa: imul rcx, r15
    rcx = v3153;

    // 0x1415ebacb: add r10, rax
    r10 = v3239;

    // 0x1415ebb03: imul rdi, r15
    rdi = v3298;

    // 0x1415ebb27: mov r12, rbx
    r12 = v2968;

    // 0x1415ebb2a: imul rcx, rbx
    rcx = v3348;

    // 0x1415ebb58: add rdi, rsi
    rdi = v3405;

    // 0x1415ebb8c: imul rax, r15
    rax = v3464;

    // 0x1415ebbb0: imul rsi, rbx
    rsi = v3503;

    // 0x1415ebbeb: mov r8, rcx
    r8 = v3579;

    // 0x1415ebbf6: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x1415ebc07: mov r10, rcx
    r10 = v3604;

    // 0x1415ebc0a: mov rbx, rcx
    rbx = v3604;

    // 0x1415ebc0d: xor r10, rax
    r10 = v3606;

    // 0x1415ebc14: mov rcx, r10
    rcx = v3619;

    // 0x1415ebc1b: mov rsi, r10
    rsi = v3619;

    // 0x1415ebc25: add r8, rdi
    r8 = v3587;

    // 0x1415ebc40: mov rdi, rbx
    rdi = v3610;

    // 0x1415ebc43: mov r8, rbx
    r8 = v3610;

    // 0x1415ebc46: xor rdi, rax
    rdi = v3678;

    // 0x1415ebc4d: mov rcx, rdi
    rcx = v3691;

    // 0x1415ebc54: mov r10, rdi
    r10 = v3691;

    // 0x1415ebc5b: shr r10, cl
    r10 = v3706;

    // 0x1415ebc83: xor rbx, r10
    rbx = v3759;

    // 0x1415ebc8a: mov rcx, rbx
    rcx = v3768;

    // 0x1415ebc91: mov rdi, rbx
    rdi = v3768;

    // 0x1415ebcaf: mov rbx, r8
    rbx = v3682;

    // 0x1415ebcb9: xor rbx, r10
    rbx = v3815;

    // 0x1415ebcc0: mov rcx, rbx
    rcx = v3837;

    // 0x1415ebcc7: mov r15, rbx
    r15 = v3837;

    // 0x1415ebd21: mov r9, qword ptr [rbp - 0x58]
    r9 = v3052;

    // 0x1415ebd54: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x1415ebd5b: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x1415ebd66: and r15, rax
    r15 = t1;

    // 0x1415ebd69: sub r15, r9
    r15 = t2;

    // 0x1415ebd6c: imul r15, r12
    r15 = v4053;

    // 0x1415ebd70: add r15, r9
    r15 = t3;

    // 0x1415ebd73: mov rax, qword ptr [rbp - 0x18]
    rax = v3115;

    // 0x1415ebd91: mov r9, rdi
    r9 = v4031;

    // 0x1415ebd94: mov r12, r8
    r12 = v3682;

    // 0x1415ebd97: xor r12, r10
    r12 = v4106;

    // 0x1415ebd9e: mov rcx, r12
    rcx = v4119;

    // 0x1415ebda5: mov r13, r12
    r13 = v4119;

    // 0x1415ebdd0: mov rdi, rax
    rdi = v4180;

    // 0x1415ebdd7: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x1415ebde8: mov r10, rdx
    r10 = v4200;

    // 0x1415ebdeb: xor r10, rsi
    r10 = t4;

    // 0x1415ebdee: imul r10, rsi
    r10 = t5;

    // 0x1415ebdf2: mov rcx, r10
    rcx = v4213;

    // 0x1415ebdf5: shr rcx, 0x3c
    rcx = t6;

    // 0x1415ebdf9: mov rbx, r10
    rbx = v4213;

    // 0x1415ebdfc: shr rbx, 0x20
    rbx = t7;

    // 0x1415ebe00: shr rbx, cl
    rbx = t8;

    // 0x1415ebe0d: mov rax, rdx
    rax = v4200;

    // 0x1415ebe10: xor rax, r12
    rax = t9;

    // 0x1415ebe13: imul rax, r12
    rax = t10;

    // 0x1415ebe17: mov rcx, rax
    rcx = v4253;

    // 0x1415ebe1a: shr rcx, 0x3c
    rcx = t11;

    // 0x1415ebe1e: mov r13, rax
    r13 = v4253;

    // 0x1415ebe21: shr r13, 0x20
    r13 = t12;

    // 0x1415ebe25: shr r13, cl
    r13 = t13;

    // 0x1415ebe28: xor rbx, r10
    rbx = t14;

    // 0x1415ebe2b: imul rbx, rsi
    rbx = t15;

    // 0x1415ebe2f: xor r13, rax
    r13 = t16;

    // 0x1415ebe32: imul r13, r12
    r13 = t17;

    // 0x1415ebe36: xor r13, rbx
    r13 = t18;

    // 0x1415ebe43: xor rsi, r13
    rsi = t19;

    // 0x1415ebe50: mov r10, rdx
    r10 = v4200;

    // 0x1415ebe53: xor r10, rax
    r10 = t20;

    // 0x1415ebe56: imul r10, rax
    r10 = t21;

    // 0x1415ebe5a: mov rcx, r10
    rcx = v4331;

    // 0x1415ebe5d: shr rcx, 0x3c
    rcx = t22;

    // 0x1415ebe61: mov r12, r10
    r12 = v4331;

    // 0x1415ebe64: shr r12, 0x20
    r12 = t23;

    // 0x1415ebe68: shr r12, cl
    r12 = t24;

    // 0x1415ebe6b: xor r12, r10
    r12 = t25;

    // 0x1415ebe6e: imul r12, rax
    r12 = t26;

    // 0x1415ebe72: xor r12, rbx
    r12 = t27;

    // 0x1415ebe7f: xor rax, r12
    rax = t28;

    // 0x1415ebe82: mov r8, qword ptr [rbp - 0x10]
    r8 = v3740;

    // 0x1415ebe91: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2894;

    // 0x1415ebea5: sub r13, r8
    r13 = v4426;

    // 0x1415ebea8: imul r13, rcx
    r13 = v4428;

    // 0x1415ebeac: or rax, rsi
    rax = t29;

    // 0x1415ebeaf: sete r8b
    r8 = t30;

    // 0x1415ebebd: mov r10, rdx
    r10 = v4200;

    // 0x1415ebec7: xor r10, rax
    r10 = t31;

    // 0x1415ebeca: imul r10, rax
    r10 = t32;

    // 0x1415ebece: mov rcx, r10
    rcx = v4471;

    // 0x1415ebed1: shr rcx, 0x3c
    rcx = t33;

    // 0x1415ebed5: mov r12, r10
    r12 = v4471;

    // 0x1415ebed8: shr r12, 0x20
    r12 = t34;

    // 0x1415ebedc: shr r12, cl
    r12 = t35;

    // 0x1415ebedf: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1415ebee9: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1415ebef4: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x1415ebf04: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1415ebf12: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x1415ebf1d: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1415ebf28: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x1415ebf36: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x1415ebf44: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1415ebf60: xor r12, r10
    r12 = t36;

    // 0x1415ebf63: imul r12, rax
    r12 = t37;

    // 0x1415ebf67: and dil, r8b
    rdi = t38;

    // 0x1415ebf6a: xor r12, rbx
    r12 = t39;

    // 0x1415ebf81: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4075;

    // 0x1415ebf8e: sete cl
    rcx = t40;

    // 0x1415ebf91: movzx eax, dil
    rax = t41;

    // 0x1415ebf95: and ecx, eax
    rcx = t42;

    // 0x1415ebf97: mov rdi, rcx
    rdi = v4693;

    // 0x1415ebfa8: xor rdx, rax
    rdx = t43;

    // 0x1415ebfab: imul rdx, rax
    rdx = t44;

    // 0x1415ebfaf: mov rcx, rdx
    rcx = v4722;

    // 0x1415ebfb2: shr rcx, 0x3c
    rcx = t45;

    // 0x1415ebfb6: mov rsi, rdx
    rsi = v4722;

    // 0x1415ebfb9: shr rsi, 0x20
    rsi = t46;

    // 0x1415ebfbd: shr rsi, cl
    rsi = t47;

    // 0x1415ebfc0: xor rsi, rdx
    rsi = t48;

    // 0x1415ebfc3: imul rsi, rax
    rsi = t49;

    // 0x1415ebfc7: xor rsi, rbx
    rsi = t50;

    // 0x1415ebfd1: add r13, qword ptr [rbp - 0x10]
    r13 = v4436;

    // 0x1415ebfd5: mov rcx, rsi
    rcx = v4762;

    // 0x1415ebfd8: sub rcx, r13
    rcx = t51;

    // 0x1415ebfe5: add rax, rcx
    rax = t52;

    // 0x1415ebff2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3682;

    // 0x1415ebff9: mov r8, r9
    r8 = v4810;

    // 0x1415ebffc: xor r8, rsi
    r8 = v4808;

    // 0x1415ec003: mov rcx, r8
    rcx = v4821;

    // 0x1415ec00a: mov rdx, r8
    rdx = v4821;

    // 0x1415ec014: imul rax, rdi
    rax = t53;

    // 0x1415ec018: add rax, r13
    rax = t54;

    // 0x1415ec02c: mov r8, r9
    r8 = v4810;

    // 0x1415ec02f: mov r15, r9
    r15 = v4810;

    // 0x1415ec032: xor r8, rsi
    r8 = v4873;

    // 0x1415ec039: mov rcx, r8
    rcx = v4886;

    // 0x1415ec040: mov r9, r8
    r9 = v4886;

    // 0x1415ec05e: mov r8, r15
    r8 = v4877;

    // 0x1415ec061: xor r8, rsi
    r8 = v4933;

    // 0x1415ec068: mov rcx, r8
    rcx = v4944;

    // 0x1415ec06f: mov r10, r8
    r10 = v4944;

    // 0x1415ec086: mov r11, rcx
    r11 = v4975;

    // 0x1415ec0b1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2968;

    // 0x1415ec0c2: sub rdx, rax
    rdx = t55;

    // 0x1415ec0cc: imul rdx, rcx
    rdx = v5046;

    // 0x1415ec0d0: mov rcx, r11
    rcx = v4982;

    // 0x1415ec0d6: sete bl
    rbx = t56;

    // 0x1415ec0d9: and bl, dil
    rbx = t56;

    // 0x1415ec0e6: mov r8, r15
    r8 = v4877;

    // 0x1415ec0e9: xor r8, rsi
    r8 = v5089;

    // 0x1415ec0f0: mov rcx, r8
    rcx = v5100;

    // 0x1415ec0f7: mov r10, r8
    r10 = v5100;

    // 0x1415ec124: mov r11, rcx
    r11 = v5174;

    // 0x1415ec131: mov r8, r15
    r8 = v4877;

    // 0x1415ec134: xor r8, rsi
    r8 = v5178;

    // 0x1415ec13b: mov rcx, r8
    rcx = v5189;

    // 0x1415ec142: mov r10, r8
    r10 = v5189;

    // 0x1415ec152: mov r15, r11
    r15 = v5220;

    // 0x1415ec16a: mov rsi, r10
    rsi = v5251;

    // 0x1415ec16d: sub rsi, rax
    rsi = t57;

    // 0x1415ec170: sub rsi, rdx
    rsi = t58;

    // 0x1415ec17d: mov r9, r12
    r9 = v4682;

    // 0x1415ec180: xor r9, r8
    r9 = v5287;

    // 0x1415ec187: mov rcx, r9
    rcx = v5298;

    // 0x1415ec18e: mov r10, r9
    r10 = v5298;

    // 0x1415ec1a2: add r11, rsi
    r11 = t59;

    // 0x1415ec1b6: mov r8, r12
    r8 = v4682;

    // 0x1415ec1b9: xor r8, rsi
    r8 = v5348;

    // 0x1415ec1c0: mov rcx, r8
    rcx = v5359;

    // 0x1415ec1c7: mov r9, r8
    r9 = v5359;

    // 0x1415ec1f2: mov r8, r12
    r8 = v4682;

    // 0x1415ec1f5: xor r8, rsi
    r8 = v5415;

    // 0x1415ec1fc: mov rcx, r8
    rcx = v5426;

    // 0x1415ec203: mov r10, r8
    r10 = v5426;

    // 0x1415ec228: mov r13, r14
    r13 = v2792;

    // 0x1415ec239: mov r14, qword ptr [rbp - 0x30]
    r14 = v2987;

    // 0x1415ec240: lea rsi, [rdx + r11]
    rsi = v5067;

    // 0x1415ec244: add rsi, rax
    rsi = t60;

    // 0x1415ec251: sub r10, rsi
    r10 = t61;

    // 0x1415ec273: mov r14, r12
    r14 = v4682;

    // 0x1415ec276: xor r14, r8
    r14 = v5565;

    // 0x1415ec27d: mov rcx, r14
    rcx = v5576;

    // 0x1415ec284: mov r15, r14
    r15 = v5576;

    // 0x1415ec2bf: mov rbx, r12
    rbx = v4682;

    // 0x1415ec2c9: xor rbx, r8
    rbx = v5646;

    // 0x1415ec2d0: mov rcx, rbx
    rcx = v5668;

    // 0x1415ec2d7: mov r14, rbx
    r14 = v5668;

    // 0x1415ec2f2: mov rcx, r14
    rcx = v5708;

    // 0x1415ec2f5: sub rcx, rax
    rcx = t62;

    // 0x1415ec2f8: sub rcx, rdx
    rcx = t63;

    // 0x1415ec2fb: sub rcx, r11
    rcx = v5736;

    // 0x1415ec2fe: sub rcx, r10
    rcx = v5744;

    // 0x1415ec30b: add rax, rcx
    rax = t64;

    // 0x1415ec30e: add rsi, qword ptr [rbp - 0xe0]
    rsi = t65;

    // 0x1415ec315: add rsi, r10
    rsi = v5770;

    // 0x1415ec322: add rcx, rsi
    rcx = t66;

    // 0x1415ec330: add rcx, rax
    rcx = v5788;

    // 0x1415ec343: mov rax, qword ptr [rbp - 0x70]
    rax = v3943;

    // 0x1415ec34a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4513;

    // 0x1415ec351: sub r10, rax
    r10 = t67;

    // 0x1415ec354: mov rcx, r10
    rcx = v5858;

    // 0x1415ec35c: add rax, rcx
    rax = v5849;

    // 0x1415ec373: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2852;

    // 0x1415ec38e: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5931;

    // 0x1415ec393: add rcx, rdx
    rcx = v5939;

    // 0x1415ec396: sub r10, rcx
    r10 = t68;

    // 0x1415ec399: mov r8, r10
    r8 = v5951;

    // 0x1415ec39c: imul r8, qword ptr [rbp - 0x18]
    r8 = t69;

    // 0x1415ec3b1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4012;

    // 0x1415ec3be: sub rdi, r8
    rdi = t70;

    // 0x1415ec3c1: imul rdi, qword ptr [rbp - 0x48]
    rdi = v6018;

    // 0x1415ec3ca: lea rcx, [r8 + rdi]
    rcx = t71;

    // 0x1415ec3ce: add rsi, rcx
    rsi = t72;

    // 0x1415ec3d1: sub r10, rcx
    r10 = t73;

    // 0x1415ec3e6: sub r12, r8
    r12 = t74;

    // 0x1415ec3e9: sub r12, rdi
    r12 = t75;

    // 0x1415ec3ec: mov rax, r10
    rax = v6042;

    // 0x1415ec3f4: add rsi, rax
    rsi = v6034;

    // 0x1415ec3f7: sub r12, rax
    r12 = v6098;

    // 0x1415ec3fa: sub r10, rax
    r10 = v6042;

    // 0x1415ec402: add rsi, r12
    rsi = v6112;

    // 0x1415ec405: mov rax, r10
    rax = v6128;

    // 0x1415ec408: sub rax, r12
    rax = v6148;

    // 0x1415ec40f: add rax, rsi
    rax = v6140;

    // 0x1415ec41e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3682;

    // 0x1415ec425: mov r14, r9
    r14 = v6183;

    // 0x1415ec432: mov rdx, rsi
    rdx = v6194;

    // 0x1415ec439: mov rdi, r9
    rdi = v6183;

    // 0x1415ec44a: mov r12, rdi
    r12 = v6216;

    // 0x1415ec454: mov rcx, rax
    rcx = v6223;

    // 0x1415ec462: add rcx, r10
    rcx = v6249;

    // 0x1415ec465: mov rdi, rcx
    rdi = v6253;

    // 0x1415ec468: add rcx, rdx
    rcx = v6200;

    // 0x1415ec4e5: mov rdx, rcx
    rdx = v6325;

    // 0x1415ec5b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4526;

    // 0x1415ec5b8: sub rcx, rdx
    rcx = t76;

    // 0x1415ec5bb: mov rax, rcx
    rax = v6796;

    // 0x1415ec5c3: add rdx, rax
    rdx = v6768;

    // 0x1415ec5cd: xor r13, qword ptr [rbp - 0xc8]
    r13 = t77;

    // 0x1415ec5d4: sub r13, rdx
    r13 = t78;

    // 0x1415ec5d7: imul r13, qword ptr [rbp - 0x80]
    r13 = v6836;

    // 0x1415ec5dc: add rax, r13
    rax = v6844;

    // 0x1415ec5df: sub rcx, rax
    rcx = t79;

    // 0x1415ec5e6: mov rax, qword ptr [rbp - 0x38]
    rax = v4539;

    // 0x1415ec5ea: mov r8, rax
    r8 = v6875;

    // 0x1415ec5f5: mov rdi, rax
    rdi = v6875;

    // 0x1415ec5ff: mov rcx, rax
    rcx = v6875;

    // 0x1415ec60a: mov r15, r14
    r15 = v6187;

    // 0x1415ec611: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6216;

    // 0x1415ec61c: mov r10, r8
    r10 = v6925;

    // 0x1415ec623: add r10, r14
    r10 = v6919;

    // 0x1415ec62a: mov rax, r15
    rax = v6946;

    // 0x1415ec631: add rax, r10
    rax = v6938;

    // 0x1415ec644: mov rdx, rax
    rdx = v6959;

    // 0x1415ec647: mov r12, qword ptr [rbp - 0x78]
    r12 = v4578;

    // 0x1415ec64b: lea r9, [rax + r12]
    r9 = v6985;

    // 0x1415ec652: add rax, rax
    rax = v6989;

    // 0x1415ec65c: sub r9, rax
    r9 = v6987;

    // 0x1415ec662: mov rax, qword ptr [rbp - 0x38]
    rax = v4539;

    // 0x1415ec66c: mov rax, qword ptr [rbp - 0x28]
    rax = v6856;

    // 0x1415ec670: imul rax, qword ptr [rbp - 0x18]
    rax = t80;

    // 0x1415ec67c: mov rax, qword ptr [rbp - 0x40]
    rax = v5220;

    // 0x1415ec680: or rax, qword ptr [rbp - 0x48]
    rax = v5054;

    // 0x1415ec69c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6987;

    // 0x1415ec6a3: and rdx, rax
    rdx = t81;

    // 0x1415ec6a6: shr r12, 0x28
    r12 = t82;

    // 0x1415ec6aa: mov rbx, r11
    rbx = v6976;

    // 0x1415ec6de: mov r15, qword ptr [rbp - 0x78]
    r15 = v4578;

    // 0x1415ec6e2: mov rax, r15
    rax = v7219;

    // 0x1415ec6e5: shr rax, 0x27
    rax = t83;

    // 0x1415ec6f6: adc ebx, r12d
    rbx = t84;

    // 0x1415ec6f9: add ebx, ecx
    rbx = t84;

    // 0x1415ec705: and r9, rax
    r9 = t85;

    // 0x1415ec70b: sbb ebx, r11d
    rbx = t84;

    // 0x1415ec70e: shl rbx, 0x28
    rbx = t86;

    // 0x1415ec712: or rbx, r9
    rbx = t87;

    // 0x1415ec715: mov rax, rbx
    rax = v7301;

    // 0x1415ec718: mov r11, rbx
    r11 = v7301;

    // 0x1415ec71b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6810;

    // 0x1415ec722: sub rax, rcx
    rax = t88;

    // 0x1415ec725: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4200;

    // 0x1415ec72c: sub rsi, rcx
    rsi = t89;

    // 0x1415ec72f: add rcx, r13
    rcx = t90;

    // 0x1415ec732: sub rax, r13
    rax = t91;

    // 0x1415ec735: sub rsi, r13
    rsi = t92;

    // 0x1415ec738: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7037;

    // 0x1415ec73f: sub rax, rbx
    rax = t93;

    // 0x1415ec742: mov r12, qword ptr [rbp - 0x20]
    r12 = v7054;

    // 0x1415ec746: imul rax, r12
    rax = v7358;

    // 0x1415ec74a: sub rsi, rbx
    rsi = t94;

    // 0x1415ec74d: lea rdx, [rbx + rax]
    rdx = t95;

    // 0x1415ec751: sub rsi, rax
    rsi = t96;

    // 0x1415ec754: add rcx, rdx
    rcx = t97;

    // 0x1415ec757: mov rax, qword ptr [rbp - 0x28]
    rax = v6856;

    // 0x1415ec75b: sub rax, rdx
    rax = t98;

    // 0x1415ec75e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5532;

    // 0x1415ec766: add rcx, rsi
    rcx = v7390;

    // 0x1415ec769: sub rax, rsi
    rax = v7400;

    // 0x1415ec76c: mov r10, qword ptr [rbp - 0x98]
    r10 = v5639;

    // 0x1415ec777: add rax, rcx
    rax = v7414;

    // 0x1415ec788: mov r9, qword ptr [rbp - 0x68]
    r9 = v2852;

    // 0x1415ec78f: mov r14, qword ptr [rbp - 0x38]
    r14 = v4539;

    // 0x1415ec797: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3904;

    // 0x1415ec7a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4180;

    // 0x1415ec7a5: or rcx, qword ptr [rbp - 0x80]
    rcx = v4408;

    // 0x1415ec7a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4693;

    // 0x1415ec7ad: or rcx, rsi
    rcx = t99;

    // 0x1415ec7b0: imul r8, rcx
    r8 = t100;

    // 0x1415ec7b4: mov r13, rcx
    r13 = v7492;

    // 0x1415ec7be: lea rcx, [rdx + r8]
    rcx = t101;

    // 0x1415ec7c2: mov rbx, r8
    rbx = v7499;

    // 0x1415ec7c5: mov r8, rdx
    r8 = v7471;

    // 0x1415ec7c8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3984;

    // 0x1415ec7cf: sub rdx, rcx
    rdx = t102;

    // 0x1415ec7dc: add rcx, rdx
    rcx = t103;

    // 0x1415ec7f3: imul rcx, r12
    rcx = v7534;

    // 0x1415ec7f7: sub rdx, rcx
    rdx = t104;

    // 0x1415ec7fa: sub rdx, rbx
    rdx = t105;

    // 0x1415ec7fd: add rbx, qword ptr [rbp - 0x70]
    rbx = t106;

    // 0x1415ec801: add rbx, rcx
    rbx = t107;

    // 0x1415ec804: mov rax, r10
    rax = v7430;

    // 0x1415ec807: or rax, rdi
    rax = v7408;

    // 0x1415ec812: add rbx, rdx
    rbx = v7592;

    // 0x1415ec819: mov rax, qword ptr [rbp - 0x148]
    rax = v4033;

    // 0x1415ec820: sub rax, r9
    rax = t108;

    // 0x1415ec823: sub rax, qword ptr [rbp - 0x100]
    rax = t109;

    // 0x1415ec82a: mov rcx, rax
    rcx = v7653;

    // 0x1415ec837: add rax, rcx
    rax = t110;

    // 0x1415ec845: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2820;

    // 0x1415ec84c: or rdx, rcx
    rdx = v7686;

    // 0x1415ec84f: or rdx, rdi
    rdx = v7408;

    // 0x1415ec852: or rdx, rsi
    rdx = v7490;

    // 0x1415ec855: or rdx, r12
    rdx = t111;

    // 0x1415ec858: mov rbx, r12
    rbx = v7366;

    // 0x1415ec85b: or rdx, r10
    rdx = v7716;

    // 0x1415ec85e: imul rdx, rax
    rdx = t112;

    // 0x1415ec862: mov rax, qword ptr [rbp - 0x30]
    rax = v5902;

    // 0x1415ec873: add rax, rdx
    rax = t113;

    // 0x1415ec884: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5486;

    // 0x1415ec89b: xor r14, qword ptr [rbp - 0xc8]
    r14 = t114;

    // 0x1415ec8a2: mov r12, qword ptr [rbp - 0x108]
    r12 = v4682;

    // 0x1415ec8a9: mov rcx, r12
    rcx = v7795;

    // 0x1415ec8ac: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4552;

    // 0x1415ec8b3: or rcx, rdx
    rcx = v7799;

    // 0x1415ec8b6: lea r10, [r12 + rdx]
    r10 = v7799;

    // 0x1415ec8ba: mov rdi, r10
    rdi = v7808;

    // 0x1415ec8c0: mov r8, qword ptr [rbp - 0x50]
    r8 = v4565;

    // 0x1415ec8c4: sub r8, r15
    r8 = t115;

    // 0x1415ec8d3: mov r9, r14
    r9 = v7788;

    // 0x1415ec8d6: shr r9, cl
    r9 = t116;

    // 0x1415ec8d9: mov rcx, r13
    rcx = v7503;

    // 0x1415ec8dc: imul rcx, r8
    rcx = t117;

    // 0x1415ec8e0: lea rsi, [r15 + rcx]
    rsi = t118;

    // 0x1415ec8e4: mov r8, r15
    r8 = v7219;

    // 0x1415ec8e7: mov r15, r9
    r15 = v7860;

    // 0x1415ec8ea: sub r15, rsi
    r15 = t119;

    // 0x1415ec8ed: imul r15, rbx
    r15 = v7879;

    // 0x1415ec8fb: mov rax, r12
    rax = v7795;

    // 0x1415ec901: and rdi, rbx
    rdi = t120;

    // 0x1415ec908: shr rdx, 0x29
    rdx = t121;

    // 0x1415ec90f: or r13d, edx
    r13 = t122;

    // 0x1415ec915: adc r12d, edx
    r12 = t123;

    // 0x1415ec91e: sbb r12d, r13d
    r12 = t124;

    // 0x1415ec921: shl r12, 0x29
    r12 = t125;

    // 0x1415ec925: sub r10, rsi
    r10 = t126;

    // 0x1415ec928: sub r10, r15
    r10 = t127;

    // 0x1415ec92b: add r10, r12
    r10 = t128;

    // 0x1415ec92e: add rcx, r15
    rcx = t129;

    // 0x1415ec931: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7822;

    // 0x1415ec935: sub rdi, rcx
    rdi = t130;

    // 0x1415ec938: add r15, rsi
    r15 = t131;

    // 0x1415ec940: sub rdi, r10
    rdi = v8015;

    // 0x1415ec943: add r15, r10
    r15 = v8023;

    // 0x1415ec94e: add r15, rdi
    r15 = v8043;

    // 0x1415ec951: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3682;

    // 0x1415ec958: mov rcx, rdi
    rcx = v8063;

    // 0x1415ec95b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3964;

    // 0x1415ec962: imul rcx, qword ptr [rbp - 0x90]
    rcx = t132;

    // 0x1415ec96a: add rcx, rsi
    rcx = t133;

    // 0x1415ec96d: sub r11, rcx
    r11 = t134;

    // 0x1415ec970: imul r11, qword ptr [rbp - 0x20]
    r11 = v8089;

    // 0x1415ec983: sub r13, rcx
    r13 = t135;

    // 0x1415ec986: add rcx, r11
    rcx = t136;

    // 0x1415ec989: sub r13, r11
    r13 = t137;

    // 0x1415ec98c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7602;

    // 0x1415ec994: add r13, rcx
    r13 = v8115;

    // 0x1415ec997: mov rax, qword ptr [rbp - 0x110]
    rax = v5156;

    // 0x1415ec9a5: sub r8, r9
    r8 = t138;

    // 0x1415ec9ab: mov r11, qword ptr [rbp - 0x68]
    r11 = v7673;

    // 0x1415ec9c3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3251;

    // 0x1415ec9dd: or rcx, rdx
    rcx = v8131;

    // 0x1415ec9e4: add r8, r9
    r8 = v7860;

    // 0x1415eca09: and rsi, r14
    rsi = t139;

    // 0x1415eca0c: mov rax, qword ptr [rbp - 0xb8]
    rax = v4591;

    // 0x1415eca13: sub rax, rsi
    rax = t140;

    // 0x1415eca16: mov r11, rsi
    r11 = v8264;

    // 0x1415eca21: mov r8, rax
    r8 = v8294;

    // 0x1415eca24: mov rax, rdi
    rax = v8063;

    // 0x1415eca42: mov rsi, rax
    rsi = v8311;

    // 0x1415eca48: mov r9, rax
    r9 = v8322;

    // 0x1415eca53: add r8, r11
    r8 = v8281;

    // 0x1415eca5d: mov rax, qword ptr [rbp - 0xc0]
    rax = v4617;

    // 0x1415eca64: sub rax, r10
    rax = v8360;

    // 0x1415eca6e: mov r8, qword ptr [rbp - 0x60]
    r8 = v4180;

    // 0x1415eca80: mov rax, rdi
    rax = v8304;

    // 0x1415eca86: mov r14, rdx
    r14 = v8392;

    // 0x1415eca89: add rax, r9
    rax = v8327;

    // 0x1415ecab7: mov r11, rax
    r11 = v8398;

    // 0x1415ecabe: mov r9, rax
    r9 = v8398;

    // 0x1415ecae7: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3417;

    // 0x1415ecaee: mov r10, qword ptr [rbp - 0x160]
    r10 = v3648;

    // 0x1415ecb24: mov rdi, rax
    rdi = v8398;

    // 0x1415ecb56: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x1415ecb5d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5811;

    // 0x1415ecb67: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6162;

    // 0x1415ecb72: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7436;

    // 0x1415ecb7a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7624;

    // 0x1415ecb82: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7748;

    // 0x1415ecb98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8226;

    // 0x1415ecba3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8341;

    // 0x1415ecbb1: mov r15, rcx
    r15 = v8687;

    // 0x1415ecbba: sete dl
    rdx = t141;

    // 0x1415ecbe2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8184;

    // 0x1415ecbea: sub rax, rcx
    rax = v8856;

    // 0x1415ecbf0: mov r9, qword ptr [rbp - 0x80]
    r9 = v4408;

    // 0x1415ecbf4: imul rax, r9
    rax = v8892;

    // 0x1415ecbf8: add r8, rax
    r8 = v8902;

    // 0x1415ecbfb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8362;

    // 0x1415ecc02: sub r10, r8
    r10 = t142;

    // 0x1415ecc08: mov rdx, r8
    rdx = v8924;

    // 0x1415ecc0b: sub rdx, rsi
    rdx = v8932;

    // 0x1415ecc0e: add rdx, qword ptr [rbp - 0x50]
    rdx = t143;

    // 0x1415ecc1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v4180;

    // 0x1415ecc2e: add rdi, rsi
    rdi = v8958;

    // 0x1415ecc31: imul rdi, r9
    rdi = v8960;

    // 0x1415ecc45: mov r11, qword ptr [rbp - 0x18]
    r11 = v4693;

    // 0x1415ecc49: imul r9, r11
    r9 = t144;

    // 0x1415ecc4d: mov r12, r10
    r12 = v8916;

    // 0x1415ecc50: imul r11, r10
    r11 = t145;

    // 0x1415ecc54: sub rdx, r11
    rdx = t146;

    // 0x1415ecc57: mov r13, qword ptr [rbp - 0x48]
    r13 = v5054;

    // 0x1415ecc5b: imul rdx, r13
    rdx = v9002;

    // 0x1415ecc5f: sub r12, r11
    r12 = t147;

    // 0x1415ecc62: sub r12, rdx
    r12 = t148;

    // 0x1415ecc65: sub r8, r11
    r8 = t149;

    // 0x1415ecc68: add r11, rcx
    r11 = v8998;

    // 0x1415ecc6b: add r11, rax
    r11 = t150;

    // 0x1415ecc6e: mov rax, r12
    rax = v9024;

    // 0x1415ecc71: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5220;

    // 0x1415ecc79: sub r8, rax
    r8 = v9032;

    // 0x1415ecc7c: sub r8, rdx
    r8 = t151;

    // 0x1415ecc7f: add r11, rdx
    r11 = t152;

    // 0x1415ecc82: sub r12, rax
    r12 = v9024;

    // 0x1415ecc85: add r11, rax
    r11 = v9080;

    // 0x1415ecc88: mov r10, qword ptr [rbp - 0x10]
    r10 = v5532;

    // 0x1415ecc90: sub r12, r8
    r12 = v9088;

    // 0x1415ecc93: add r11, r8
    r11 = v9096;

    // 0x1415ecc96: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5639;

    // 0x1415ecca1: add r11, r12
    r11 = v9118;

    // 0x1415eccab: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4762;

    // 0x1415eccb2: mov r8, qword ptr [rbp - 0x150]
    r8 = v5251;

    // 0x1415eccb9: sub r8, rdx
    r8 = t153;

    // 0x1415eccc6: add rax, r8
    rax = t154;

    // 0x1415ecccd: mov r8, rcx
    r8 = v9058;

    // 0x1415eccd0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5708;

    // 0x1415eccd7: sub rcx, rdx
    rcx = t155;

    // 0x1415eccda: sub rcx, rax
    rcx = v9181;

    // 0x1415eccdd: mov r11, rcx
    r11 = v9189;

    // 0x1415eccea: add rcx, r11
    rcx = t156;

    // 0x1415ecced: add rdx, qword ptr [rbp - 0xe0]
    rdx = t157;

    // 0x1415eccf4: add rdx, rax
    rdx = v9209;

    // 0x1415ecd01: add rax, rdx
    rax = t158;

    // 0x1415ecd08: add rax, rcx
    rax = v9227;

    // 0x1415ecd20: sub rsi, r9
    rsi = t159;

    // 0x1415ecd2d: add rcx, rsi
    rcx = t160;

    // 0x1415ecd30: imul rcx, r13
    rcx = v9274;

    // 0x1415ecd34: sub rsi, rcx
    rsi = t161;

    // 0x1415ecd41: add rdx, rsi
    rdx = t162;

    // 0x1415ecd48: sub rsi, rdx
    rsi = v9286;

    // 0x1415ecd55: add r8, rsi
    r8 = t163;

    // 0x1415ecd5c: sub rsi, r8
    rsi = v9308;

    // 0x1415ecd69: add rsi, r10
    rsi = t164;

    // 0x1415ecd70: add rax, qword ptr [rbp - 0x180]
    rax = v3080;

    // 0x1415ecd7a: add rax, r9
    rax = t165;

    // 0x1415ecd7d: add rax, rcx
    rax = t166;

    // 0x1415ecd80: add rax, rdx
    rax = v9376;

    // 0x1415ecd83: add rax, r8
    rax = v9384;

    // 0x1415ecd86: add rax, rsi
    rax = v9392;

    // 0x1415ecd93: add rcx, rax
    rcx = t167;

    // 0x1415ecd96: add rcx, qword ptr [rbp - 0xd0]
    rcx = t168;

    // 0x1415ecd9d: mov r12, r15
    r12 = v8802;

    // 0x1415ecda7: pop rbp
    rbp = v2057;

    // 0x14045b01a: mov rsp, r12
    rsp = v9426;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8702;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8715;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8728;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8741;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8055;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8137;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8776;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8789;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9132;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015ed3: mov rsi, rcx
    rsi = v9454;

    // 0x140015ee0: shl rsi, 0x39
    rsi = t169;

    // 0x140015ee4: or rsi, qword ptr [rsp + 0x70]
    rsi = t170;

    // 0x140015ee9: shl r9, 0x2e
    r9 = t171;

    // 0x140015eed: or r9, rdx
    r9 = t172;

    // 0x140015ef0: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x140015efa: mov r10, r9
    r10 = v9613;

    // 0x140015efd: imul r10, rdx
    r10 = t173;

    // 0x140015f01: mov rbx, r10
    rbx = v9624;

    // 0x140015f04: shr rbx, 0x20
    rbx = t174;

    // 0x140015f08: mov rcx, r10
    rcx = v9624;

    // 0x140015f0b: shr rcx, 0x3c
    rcx = t175;

    // 0x140015f0f: shr rbx, cl
    rbx = t176;

    // 0x140015f12: xor rbx, r10
    rbx = t177;

    // 0x140015f15: imul rbx, rdx
    rbx = t178;

    // 0x140015f19: xor rbx, r9
    rbx = t179;

    // 0x140015f1f: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140015f32: imul rcx, rbx
    rcx = t180;

    // 0x140015f40: xor rdi, r9
    rdi = t181;

    // 0x140015f43: xor rdi, rcx
    rdi = t182;

    // 0x140015f46: imul rbx, rax
    rbx = t183;

    // 0x140015f51: sub rax, rbx
    rax = t184;

    // 0x140015f54: mov rcx, rdi
    rcx = v9699;

    // 0x140015f57: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x1403da1ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14251ba1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14251ba2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415eb923: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415eb94f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x48ab5f5d70808b8d;

    // 0x1415eb956: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x1415eb969: cmp r14, rax
    *(bytes<0>*)<sym> = 0x48ab5f5d70808b8e;

    // 0x1415eb9ae: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x14e6e4963b1b437b;

    // 0x1415eb9b1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1415eb9c1: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x14e6e4963b1b437c;

    // 0x1415eb9fa: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xdedd7209e4d092f2;

    // 0x1415eba30: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x1415eba4c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1415eba69: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3115;

    // 0x1415eba9d: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3080;

    // 0x1415ebace: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x71;
    *(uint8_t*)0x7fff001fecc6 = 0xc2;
    *(uint8_t*)0x7fff001fecc5 = 0x26;
    *(uint8_t*)0x7fff001fecc4 = 0xa1;
    *(uint8_t*)0x7fff001fecc3 = 0xac;
    *(uint8_t*)0x7fff001fecc2 = 0xf3;
    *(uint8_t*)0x7fff001fecc1 = 0x48;
    *(uint64_t*)0x7fff001fecc0 = v3251;

    // 0x1415ebaff: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2894;

    // 0x1415ebb5b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x42;
    *(uint8_t*)0x7fff001fecbe = 0xa1;
    *(uint8_t*)0x7fff001fecbd = 0x85;
    *(uint8_t*)0x7fff001fecbc = 0x26;
    *(uint8_t*)0x7fff001fecbb = 0x55;
    *(uint8_t*)0x7fff001fecba = 0xdd;
    *(uint8_t*)0x7fff001fecb9 = 0x2c;
    *(uint64_t*)0x7fff001fecb8 = v3417;

    // 0x1415ebbb4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2968;

    // 0x1415ebbf2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x1415ebc28: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x1;
    *(uint8_t*)0x7fff001fecd1 = 0x5e;
    *(uint64_t*)0x7fff001fecd0 = v3648;

    // 0x1415ebc75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3740;

    // 0x1415ebcb2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3682;

    // 0x1415ebd02: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x2a;
    *(uint8_t*)0x7fff001fed06 = 0xcf;
    *(uint8_t*)0x7fff001fed05 = 0x78;
    *(uint8_t*)0x7fff001fed04 = 0x8;
    *(uint8_t*)0x7fff001fed03 = 0x6a;
    *(uint8_t*)0x7fff001fed02 = 0x60;
    *(uint8_t*)0x7fff001fed01 = 0x5;
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x1415ebd13: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2852;

    // 0x1415ebd1d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3943;

    // 0x1415ebd28: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3964;

    // 0x1415ebd39: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x1e;
    *(uint8_t*)0x7fff001fecfe = 0xde;
    *(uint8_t*)0x7fff001fecfd = 0x73;
    *(uint8_t*)0x7fff001fecfc = 0x40;
    *(uint8_t*)0x7fff001fecfb = 0xa2;
    *(uint8_t*)0x7fff001fecfa = 0x29;
    *(uint8_t*)0x7fff001fecf9 = 0x46;
    *(uint64_t*)0x7fff001fecf8 = v3984;

    // 0x1415ebd50: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4012;

    // 0x1415ebd5f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t269;
    *(uint8_t*)0x7fff001fecee = t270;
    *(uint8_t*)0x7fff001feced = t271;
    *(uint8_t*)0x7fff001fecec = t272;
    *(uint8_t*)0x7fff001feceb = t273;
    *(uint8_t*)0x7fff001fecea = t274;
    *(uint8_t*)0x7fff001fece9 = t275;
    *(uint64_t*)0x7fff001fece8 = v4033;

    // 0x1415ebd7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4075;

    // 0x1415ebdc3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe6297234013733d3;

    // 0x1415ebdd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4180;

    // 0x1415ebe8a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4389;

    // 0x1415ebe97: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4408;

    // 0x1415ebec0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t276;
    *(uint8_t*)0x7fff001feda6 = t277;
    *(uint8_t*)0x7fff001feda5 = t278;
    *(uint8_t*)0x7fff001feda4 = t279;
    *(uint8_t*)0x7fff001feda3 = t280;
    *(uint8_t*)0x7fff001feda2 = t281;
    *(uint8_t*)0x7fff001feda1 = t282;
    *(uint64_t*)0x7fff001feda0 = v4200;

    // 0x1415ebee2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x34;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xec;
    *(uint8_t*)0x7fff001fed52 = 0x47;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v4500;

    // 0x1415ebeed: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t283;
    *(uint8_t*)0x7fff001fed86 = t284;
    *(uint8_t*)0x7fff001fed85 = t285;
    *(uint8_t*)0x7fff001fed84 = t286;
    *(uint8_t*)0x7fff001fed83 = t287;
    *(uint8_t*)0x7fff001fed82 = t288;
    *(uint8_t*)0x7fff001fed81 = t289;
    *(uint64_t*)0x7fff001fed80 = v4513;

    // 0x1415ebef8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t290;
    *(uint8_t*)0x7fff001fee0e = t291;
    *(uint8_t*)0x7fff001fee0d = t292;
    *(uint8_t*)0x7fff001fee0c = t293;
    *(uint8_t*)0x7fff001fee0b = t294;
    *(uint8_t*)0x7fff001fee0a = t295;
    *(uint8_t*)0x7fff001fee09 = t296;
    *(uint64_t*)0x7fff001fee08 = v4526;

    // 0x1415ebf00: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4539;

    // 0x1415ebf0b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t297;
    *(uint8_t*)0x7fff001fed0e = t298;
    *(uint8_t*)0x7fff001fed0d = t299;
    *(uint8_t*)0x7fff001fed0c = t300;
    *(uint8_t*)0x7fff001fed0b = t301;
    *(uint8_t*)0x7fff001fed0a = t302;
    *(uint8_t*)0x7fff001fed09 = t303;
    *(uint64_t*)0x7fff001fed08 = v4552;

    // 0x1415ebf19: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v4565;

    // 0x1415ebf24: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v4578;

    // 0x1415ebf2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v4591;

    // 0x1415ebf3d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t325;
    *(uint8_t*)0x7fff001fed6e = t326;
    *(uint8_t*)0x7fff001fed6d = t327;
    *(uint8_t*)0x7fff001fed6c = t328;
    *(uint8_t*)0x7fff001fed6b = t329;
    *(uint8_t*)0x7fff001fed6a = t330;
    *(uint8_t*)0x7fff001fed69 = t331;
    *(uint64_t*)0x7fff001fed68 = v4604;

    // 0x1415ebf4b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t332;
    *(uint8_t*)0x7fff001fed76 = t333;
    *(uint8_t*)0x7fff001fed75 = t334;
    *(uint8_t*)0x7fff001fed74 = t335;
    *(uint8_t*)0x7fff001fed73 = t336;
    *(uint8_t*)0x7fff001fed72 = t337;
    *(uint8_t*)0x7fff001fed71 = t338;
    *(uint64_t*)0x7fff001fed70 = v4617;

    // 0x1415ebf5c: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001ff027 = t339;
    *(uint8_t*)0x7fff001ff026 = t340;
    *(uint8_t*)0x7fff001ff025 = t341;
    *(uint8_t*)0x7fff001ff024 = t342;
    *(uint8_t*)0x7fff001ff023 = t343;
    *(uint8_t*)0x7fff001ff022 = t344;
    *(uint8_t*)0x7fff001ff021 = t345;
    *(uint64_t*)0x7fff001ff020 = v4065;

    // 0x1415ebf77: cmp r12, rax
    *(bytes<0>*)<sym> = t346;

    // 0x1415ebf91: movzx eax, dil
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x1415ebf95: and ecx, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1415ebf9a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t350;
    *(uint8_t*)0x7fff001fee1e = t351;
    *(uint8_t*)0x7fff001fee1d = t352;
    *(uint8_t*)0x7fff001fee1c = t353;
    *(uint8_t*)0x7fff001fee1b = t354;
    *(uint8_t*)0x7fff001fee1a = t355;
    *(uint8_t*)0x7fff001fee19 = t356;
    *(uint64_t*)0x7fff001fee18 = v4693;

    // 0x1415ebfca: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t357;
    *(uint8_t*)0x7fff001fecde = t358;
    *(uint8_t*)0x7fff001fecdd = t359;
    *(uint8_t*)0x7fff001fecdc = t360;
    *(uint8_t*)0x7fff001fecdb = t361;
    *(uint8_t*)0x7fff001fecda = t362;
    *(uint8_t*)0x7fff001fecd9 = t363;
    *(uint64_t*)0x7fff001fecd8 = v4762;

    // 0x1415ec089: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x62;
    *(uint8_t*)0x7fff001fed16 = 0x32;
    *(uint8_t*)0x7fff001fed15 = 0x21;
    *(uint8_t*)0x7fff001fed14 = 0xbb;
    *(uint8_t*)0x7fff001fed13 = 0xcd;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0x7e;
    *(uint64_t*)0x7fff001fed10 = v4975;

    // 0x1415ec0a7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa;
    *(uint8_t*)0x7fff001fed1e = 0x4a;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x10;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0x50;
    *(uint64_t*)0x7fff001fed18 = v5015;

    // 0x1415ec0c8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5054;

    // 0x1415ec11a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0xde;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0x72;
    *(uint8_t*)0x7fff001fed22 = 0x37;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v5156;

    // 0x1415ec155: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5220;

    // 0x1415ec163: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xf6;
    *(uint8_t*)0x7fff001fece6 = 0x97;
    *(uint8_t*)0x7fff001fece5 = 0x4a;
    *(uint8_t*)0x7fff001fece4 = 0x32;
    *(uint8_t*)0x7fff001fece3 = 0xb7;
    *(uint8_t*)0x7fff001fece2 = 0xb3;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v5251;

    // 0x1415ec232: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x1415ec258: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5532;

    // 0x1415ec2a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf59dc168e6760cf2;

    // 0x1415ec2c2: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4682;

    // 0x1415ec2eb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0xbe;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0x43;
    *(uint8_t*)0x7fff001fecf4 = 0x9e;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x4d;
    *(uint8_t*)0x7fff001fecf1 = 0x46;
    *(uint64_t*)0x7fff001fecf0 = v5708;

    // 0x1415ec325: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5639;

    // 0x1415ec333: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t364;
    *(uint8_t*)0x7fff001fed66 = t365;
    *(uint8_t*)0x7fff001fed65 = t366;
    *(uint8_t*)0x7fff001fed64 = t367;
    *(uint8_t*)0x7fff001fed63 = t368;
    *(uint8_t*)0x7fff001fed62 = t369;
    *(uint8_t*)0x7fff001fed61 = t370;
    *(uint64_t*)0x7fff001fed60 = v5811;

    // 0x1415ec36c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x26;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0x69;
    *(uint8_t*)0x7fff001fed34 = 0x56;
    *(uint8_t*)0x7fff001fed33 = 0x5a;
    *(uint8_t*)0x7fff001fed32 = 0x77;
    *(uint8_t*)0x7fff001fed31 = 0x74;
    *(uint64_t*)0x7fff001fed30 = v5882;

    // 0x1415ec37a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5902;

    // 0x1415ec3a4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x6e;
    *(uint8_t*)0x7fff001fed8e = 0x3;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0xdc;
    *(uint8_t*)0x7fff001fed8b = 0x62;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v5486;

    // 0x1415ec412: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t371;
    *(uint8_t*)0x7fff001fed86 = t372;
    *(uint8_t*)0x7fff001fed85 = t373;
    *(uint8_t*)0x7fff001fed84 = t374;
    *(uint8_t*)0x7fff001fed83 = t375;
    *(uint8_t*)0x7fff001fed82 = t376;
    *(uint8_t*)0x7fff001fed81 = t377;
    *(uint64_t*)0x7fff001fed80 = v6162;

    // 0x1415ec44d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6216;

    // 0x1415ec4a8: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4b1: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4bc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6382;

    // 0x1415ec4ee: cmp r10, rdi
    *(bytes<0>*)<sym> = v6249;

    // 0x1415ec4f4: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6325;

    // 0x1415ec549: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec54f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec55e: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec56a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec5c6: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf8;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0xa1;
    *(uint8_t*)0x7fff001fed3b = 0x14;
    *(uint8_t*)0x7fff001fed3a = 0xde;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v6810;

    // 0x1415ec5e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t378;
    *(uint8_t*)0x7fff001fee0e = t379;
    *(uint8_t*)0x7fff001fee0d = t380;
    *(uint8_t*)0x7fff001fee0c = t381;
    *(uint8_t*)0x7fff001fee0b = t382;
    *(uint8_t*)0x7fff001fee0a = t383;
    *(uint8_t*)0x7fff001fee09 = t384;
    *(uint64_t*)0x7fff001fee08 = v6856;

    // 0x1415ec655: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t385;
    *(uint8_t*)0x7fff001fed4e = t386;
    *(uint8_t*)0x7fff001fed4d = t387;
    *(uint8_t*)0x7fff001fed4c = t388;
    *(uint8_t*)0x7fff001fed4b = t389;
    *(uint8_t*)0x7fff001fed4a = t390;
    *(uint8_t*)0x7fff001fed49 = t391;
    *(uint64_t*)0x7fff001fed48 = v6987;

    // 0x1415ec675: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v7037;

    // 0x1415ec684: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7054;

    // 0x1415ec695: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7074;

    // 0x1415ec6bb: cmp r14, r10
    *(bytes<0>*)<sym> = v6919;

    // 0x1415ec6cc: cmp r11, r10
    *(bytes<0>*)<sym> = v6976;

    // 0x1415ec6ef: cmp rdx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v7094;

    // 0x1415ec6f6: adc ebx, r12d
    *(bytes<0>*)<sym> = t399;

    // 0x1415ec708: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec77a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v7436;

    // 0x1415ec7b7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t407;
    *(uint8_t*)0x7fff001feda6 = t408;
    *(uint8_t*)0x7fff001feda5 = t409;
    *(uint8_t*)0x7fff001feda4 = t410;
    *(uint8_t*)0x7fff001feda3 = t411;
    *(uint8_t*)0x7fff001feda2 = t412;
    *(uint8_t*)0x7fff001feda1 = t413;
    *(uint64_t*)0x7fff001feda0 = v7492;

    // 0x1415ec80a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7602;

    // 0x1415ec815: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t414;
    *(uint8_t*)0x7fff001fedfe = t415;
    *(uint8_t*)0x7fff001fedfd = t416;
    *(uint8_t*)0x7fff001fedfc = t417;
    *(uint8_t*)0x7fff001fedfb = t418;
    *(uint8_t*)0x7fff001fedfa = t419;
    *(uint8_t*)0x7fff001fedf9 = t420;
    *(uint64_t*)0x7fff001fedf8 = v7624;

    // 0x1415ec83e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7673;

    // 0x1415ec876: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v7748;

    // 0x1415ec8c7: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t428;
    *(uint8_t*)0x7fff001fede6 = t429;
    *(uint8_t*)0x7fff001fede5 = t430;
    *(uint8_t*)0x7fff001fede4 = t431;
    *(uint8_t*)0x7fff001fede3 = t432;
    *(uint8_t*)0x7fff001fede2 = t433;
    *(uint8_t*)0x7fff001fede1 = t434;
    *(uint64_t*)0x7fff001fede0 = v7822;

    // 0x1415ec90f: or r13d, edx
    *(bytes<0>*)<sym> = t435;

    // 0x1415ec912: cmp rdi, rax
    *(bytes<0>*)<sym> = v7902;

    // 0x1415ec915: adc r12d, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1415ec91b: cmp rdi, r10
    *(bytes<0>*)<sym> = v7902;

    // 0x1415ec91e: sbb r12d, r13d
    *(bytes<0>*)<sym> = t437;

    // 0x1415ec9ce: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8184;

    // 0x1415ec9e7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v8226;

    // 0x1415eca19: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t445;
    *(uint8_t*)0x7fff001fede6 = t446;
    *(uint8_t*)0x7fff001fede5 = t447;
    *(uint8_t*)0x7fff001fede4 = t448;
    *(uint8_t*)0x7fff001fede3 = t449;
    *(uint8_t*)0x7fff001fede2 = t450;
    *(uint8_t*)0x7fff001fede1 = t451;
    *(uint64_t*)0x7fff001fede0 = v8264;

    // 0x1415eca56: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t452;
    *(uint8_t*)0x7fff001fed7e = t453;
    *(uint8_t*)0x7fff001fed7d = t454;
    *(uint8_t*)0x7fff001fed7c = t455;
    *(uint8_t*)0x7fff001fed7b = t456;
    *(uint8_t*)0x7fff001fed7a = t457;
    *(uint8_t*)0x7fff001fed79 = t458;
    *(uint64_t*)0x7fff001fed78 = v8341;

    // 0x1415eca67: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t459;
    *(uint8_t*)0x7fff001fed76 = t460;
    *(uint8_t*)0x7fff001fed75 = t461;
    *(uint8_t*)0x7fff001fed74 = t462;
    *(uint8_t*)0x7fff001fed73 = t463;
    *(uint8_t*)0x7fff001fed72 = t464;
    *(uint8_t*)0x7fff001fed71 = t465;
    *(uint64_t*)0x7fff001fed70 = v8362;

    // 0x1415ecace: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecad7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecaf5: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5e;
    *(uint64_t*)0x7fff001ff008 = v8532;

    // 0x1415ecb3d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb43: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb54: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb64: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v8689;

    // 0x1415ecb6e: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v8702;

    // 0x1415ecb76: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v8715;

    // 0x1415ecb7e: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t487;
    *(uint8_t*)0x7fff001fee8e = t488;
    *(uint8_t*)0x7fff001fee8d = t489;
    *(uint8_t*)0x7fff001fee8c = t490;
    *(uint8_t*)0x7fff001fee8b = t491;
    *(uint8_t*)0x7fff001fee8a = t492;
    *(uint8_t*)0x7fff001fee89 = t493;
    *(uint64_t*)0x7fff001fee88 = v8728;

    // 0x1415ecb86: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t494;
    *(uint8_t*)0x7fff001fee96 = t495;
    *(uint8_t*)0x7fff001fee95 = t496;
    *(uint8_t*)0x7fff001fee94 = t497;
    *(uint8_t*)0x7fff001fee93 = t498;
    *(uint8_t*)0x7fff001fee92 = t499;
    *(uint8_t*)0x7fff001fee91 = t500;
    *(uint64_t*)0x7fff001fee90 = v8741;

    // 0x1415ecb8a: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t501;
    *(uint8_t*)0x7fff001fef2e = t502;
    *(uint8_t*)0x7fff001fef2d = t503;
    *(uint8_t*)0x7fff001fef2c = t504;
    *(uint8_t*)0x7fff001fef2b = t505;
    *(uint8_t*)0x7fff001fef2a = t506;
    *(uint8_t*)0x7fff001fef29 = t507;
    *(uint64_t*)0x7fff001fef28 = v8055;

    // 0x1415ecb91: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v8137;

    // 0x1415ecb9c: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t515;
    *(uint8_t*)0x7fff001fef46 = t516;
    *(uint8_t*)0x7fff001fef45 = t517;
    *(uint8_t*)0x7fff001fef44 = t518;
    *(uint8_t*)0x7fff001fef43 = t519;
    *(uint8_t*)0x7fff001fef42 = t520;
    *(uint8_t*)0x7fff001fef41 = t521;
    *(uint64_t*)0x7fff001fef40 = v8776;

    // 0x1415ecbaa: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t522;
    *(uint8_t*)0x7fff001fef66 = t523;
    *(uint8_t*)0x7fff001fef65 = t524;
    *(uint8_t*)0x7fff001fef64 = t525;
    *(uint8_t*)0x7fff001fef63 = t526;
    *(uint8_t*)0x7fff001fef62 = t527;
    *(uint8_t*)0x7fff001fef61 = t528;
    *(uint64_t*)0x7fff001fef60 = v8789;

    // 0x1415ecca4: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v9132;

    // 0x1415ecd0b: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v9239;

    // 0x14045b01d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14045b022;

    // 0x14045b02a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14045b02e;

    // 0x140015eca: push r14
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v9466;

    // 0x140015ecc: push rsi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v9474;

    // 0x140015ecd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v9506;

    // 0x140015ece: push rbx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v9504;

    // 0x140015f1c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7 = t571;
    *(uint8_t*)0x6 = t572;
    *(uint8_t*)0x5 = t573;
    *(uint8_t*)0x4 = t574;
    *(uint8_t*)0x3 = t575;
    *(uint8_t*)0x2 = t576;
    *(uint8_t*)0x1 = t577;
    *(uint64_t*)0x0 = v9460;

    // 0x140015f57: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x5f;
    *(uint64_t*)0x7fff001fefa8 = 0x140015f59;

    // 0xc79933e5126af500: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t578;
    *(uint8_t*)0xc79933e5126af500 = t578;

    // 0xc79933e5126af502: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t579;
    *(uint8_t*)0xc79933e5126af500 = t579;

    // 0xc79933e5126af504: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t580;
    *(uint8_t*)0xc79933e5126af500 = t580;

    // 0xc79933e5126af506: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t581;
    *(uint8_t*)0xc79933e5126af500 = t581;

    // 0xc79933e5126af508: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t582;
    *(uint8_t*)0xc79933e5126af500 = t582;

    // 0xc79933e5126af50a: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t583;
    *(uint8_t*)0xc79933e5126af500 = t583;

    // 0xc79933e5126af50c: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t584;
    *(uint8_t*)0xc79933e5126af500 = t584;

    // 0xc79933e5126af50e: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t585;
    *(uint8_t*)0xc79933e5126af500 = t585;

    // 0xc79933e5126af510: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t586;
    *(uint8_t*)0xc79933e5126af500 = t586;

    // 0xc79933e5126af512: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t587;
    *(uint8_t*)0xc79933e5126af500 = t587;

    // 0xc79933e5126af514: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t588;
    *(uint8_t*)0xc79933e5126af500 = t588;

    // 0xc79933e5126af516: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t589;
    *(uint8_t*)0xc79933e5126af500 = t589;

    // 0xc79933e5126af518: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t590;
    *(uint8_t*)0xc79933e5126af500 = t590;

    // 0xc79933e5126af51a: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t591;
    *(uint8_t*)0xc79933e5126af500 = t591;

    // 0xc79933e5126af51c: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t592;
    *(uint8_t*)0xc79933e5126af500 = t592;

    // 0xc79933e5126af51e: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t593;
    *(uint8_t*)0xc79933e5126af500 = t593;

    // 0xc79933e5126af520: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t594;
    *(uint8_t*)0xc79933e5126af500 = t594;

    // 0xc79933e5126af522: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t595;
    *(uint8_t*)0xc79933e5126af500 = t595;

    // 0xc79933e5126af524: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t596;
    *(uint8_t*)0xc79933e5126af500 = t596;

    // 0xc79933e5126af526: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t597;
    *(uint8_t*)0xc79933e5126af500 = t597;

    // 0xc79933e5126af528: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t598;
    *(uint8_t*)0xc79933e5126af500 = t598;

    // 0xc79933e5126af52a: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t599;
    *(uint8_t*)0xc79933e5126af500 = t599;

    // 0xc79933e5126af52c: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t600;
    *(uint8_t*)0xc79933e5126af500 = t600;

    // 0xc79933e5126af52e: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t601;
    *(uint8_t*)0xc79933e5126af500 = t601;

    // 0xc79933e5126af530: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t602;
    *(uint8_t*)0xc79933e5126af500 = t602;

    // 0xc79933e5126af532: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t603;
    *(uint8_t*)0xc79933e5126af500 = t603;

    // 0xc79933e5126af534: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t604;
    *(uint8_t*)0xc79933e5126af500 = t604;

    // 0xc79933e5126af536: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t605;
    *(uint8_t*)0xc79933e5126af500 = t605;

    // 0xc79933e5126af538: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t606;
    *(uint8_t*)0xc79933e5126af500 = t606;

    // 0xc79933e5126af53a: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t607;
    *(uint8_t*)0xc79933e5126af500 = t607;

    // 0xc79933e5126af53c: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t608;
    *(uint8_t*)0xc79933e5126af500 = t608;

    // 0xc79933e5126af53e: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t609;
    *(uint8_t*)0xc79933e5126af500 = t609;

    // 0xc79933e5126af540: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t610;
    *(uint8_t*)0xc79933e5126af500 = t610;

    // 0xc79933e5126af542: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t611;
    *(uint8_t*)0xc79933e5126af500 = t611;

    // 0xc79933e5126af544: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t612;
    *(uint8_t*)0xc79933e5126af500 = t612;

    // 0xc79933e5126af546: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t613;
    *(uint8_t*)0xc79933e5126af500 = t613;

    // 0xc79933e5126af548: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t614;
    *(uint8_t*)0xc79933e5126af500 = t614;

    // 0xc79933e5126af54a: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t615;
    *(uint8_t*)0xc79933e5126af500 = t615;

    // 0xc79933e5126af54c: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t616;
    *(uint8_t*)0xc79933e5126af500 = t616;

    // 0xc79933e5126af54e: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t617;
    *(uint8_t*)0xc79933e5126af500 = t617;

    // 0xc79933e5126af550: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t618;
    *(uint8_t*)0xc79933e5126af500 = t618;

    // 0xc79933e5126af552: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t619;
    *(uint8_t*)0xc79933e5126af500 = t619;

    // 0xc79933e5126af554: add byte ptr [rax], al
    *(uint8_t*)0xc79933e5126af500 = t620;
    *(uint8_t*)0xc79933e5126af500 = t620;
```
