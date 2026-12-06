# Devirtualized pseudocode — chain driver_1403c5ab3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c5ab3` |
| seed | `0x59c8809e5fb446a1` |
| insns_emulated | `3815` |
| expected_insns | `1292` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xec898f3d6ea83bf8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1202 |
| raw mem_writes | 6519 |
| stmts after lifting | 2937 |
| constant-only writes before fold | 1706 |
| constant-only writes after fold  | 1706 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x4a49786a8406144
   rcx = 0xf0bebb27c65f6408
   rdx = 0xec898f3d6ea828f4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xec898f3d6ea83bfa
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v2896)
    t3 = zext<?>(v2899)
    t4 = (v2929 * v2900)
    t5 = (v2949 - v2931)
    t6 = (v2965 + v2931)
    t7 = zext<?>(v2981)
    t8 = concat(extract<63:8>(v2982), 0x1)
    t9 = (v2973 + v2993)
   t10 = (v3024 * v2900)
   t11 = (v3030 - v3026)
   t12 = (v3046 + v3026)
   t13 = (v3054 + v3062)
   t14 = (v3350 * v2900)
   t15 = (v3356 - v3352)
   t16 = (v3383 + v3352)
   t17 = (v3391 + v3399)
   t18 = (v3434 * v2900)
   t19 = (v3442 - v3450)
   t20 = (v3462 + v3450)
   t21 = (v3470 + v3478)
   t22 = (v3269 & v3494)
   t23 = (0x78 + v3496)
   t24 = (v3505 & v3494)
   t25 = (v3514 >> 0x24)
   t26 = zext<?>(v3533)
   t27 = zext<?>(v3536)
   t28 = (v3537 << 0x24)
   t29 = (v3545 | v3507)
   t30 = (v3561 - v3552)
   t31 = (v3563 * v2900)
   t32 = (v3575 - v3552)
   t33 = (v3552 + v3571)
   t34 = (v3577 - v3571)
   t35 = (0x68 + v3516)
   t36 = (v3605 & v3494)
   t37 = zext<?>(v3622)
   t38 = zext<?>(v3625)
   t39 = (v3626 << 0x24)
   t40 = (v3653 | v3607)
   t41 = (v3667 - v3660)
   t42 = (v3669 * v2900)
   t43 = (v3681 - v3660)
   t44 = (v3677 + v3660)
   t45 = (v3683 - v3677)
   t46 = (0x58 + v3516)
   t47 = (v3724 & v3494)
   t48 = zext<?>(v3754)
   t49 = zext<?>(v3757)
   t50 = (v3758 << 0x24)
   t51 = (v3766 | v3728)
   t52 = (v3780 - v3773)
   t53 = (v3782 * v2900)
   t54 = (v3794 - v3773)
   t55 = (v3773 + v3790)
   t56 = (v3796 - v3790)
   t57 = (0x48 + v3516)
   t58 = (v3845 & v3726)
   t59 = zext<?>(v3862)
   t60 = zext<?>(v3865)
   t61 = (v3866 << 0x24)
   t62 = (v3874 | v3847)
   t63 = (v3890 - v3881)
   t64 = (v3892 * v2900)
   t65 = (v3904 - v3881)
   t66 = (v3881 + v3900)
   t67 = (v3906 - v3900)
   t68 = (0x18 + v3516)
   t69 = (v3953 & v3726)
   t70 = zext<?>(v3972)
   t71 = zext<?>(v3975)
   t72 = (v3976 << 0x24)
   t73 = (v3984 | v3955)
   t74 = (v3998 - v3991)
   t75 = (v4000 * v2900)
   t76 = (v4012 - v3991)
   t77 = (v3991 + v4008)
   t78 = (v4014 - v4008)
   t79 = (0x28 + v3516)
   t80 = (v4101 & v3962)
   t81 = zext<?>(v4118)
   t82 = zext<?>(v4121)
   t83 = (v4122 << 0x24)
   t84 = (v4130 | v4103)
   t85 = (v4144 - v4137)
   t86 = (v4146 * v2900)
   t87 = (v4158 - v4137)
   t88 = (v4160 - v4154)
   t89 = (v4154 + v4137)
   t90 = (0x38 + v3516)
   t91 = (v4201 & v3962)
   t92 = zext<?>(v4229)
   t93 = zext<?>(v4243)
   t94 = (v4244 << 0x24)
   t95 = (v4252 | v4214)
   t96 = (v4266 - v4259)
   t97 = (v4268 * v2900)
   t98 = (v4291 - v4259)
   t99 = (v4259 + v4276)
  t100 = (v4293 - v4276)
  t101 = (0x20 + v3516)
  t102 = (v4368 & v3962)
  t103 = zext<?>(v4385)
  t104 = zext<?>(v4388)
  t105 = (v4389 << 0x24)
  t106 = (v4397 | v4370)
  t107 = (v4411 - v4404)
  t108 = (v4413 * v2900)
  t109 = (v4425 - v4404)
  t110 = (v4404 + v4421)
  t111 = (v4427 - v4421)
  t112 = (v4137 + v4508)
  t113 = (v4516 + v4154)
  t114 = (0x40 + v4840)
  t115 = (v4842 & v4844)
  t116 = zext<?>(v4863)
  t117 = (v4864 << 0x24)
  t118 = (v4872 | v4846)
  t119 = (v4897 - v4879)
  t120 = (v4899 * v2900)
  t121 = (v4924 - v4879)
  t122 = (v4926 - v4907)
  t123 = (v6724 + v6726)
  t124 = concat(extract<63:8>(v6931), 0x0)
  t125 = (v6989 ^ v6985)
  t126 = (v6991 * v6985)
  t127 = (v7002 >> 0x3c)
  t128 = (v7030 >> 0x2e)
  t129 = zext<?>(v7041)
  t130 = (v7034 >> (zext<64>(extract<7:0>(v7004)) & 0x3f))
  t131 = (v7044 ^ v6998)
  t132 = (v7060 ^ v7058)
  t133 = (v7062 * v7058)
  t134 = (v7073 >> 0x3c)
  t135 = (v7082 >> 0x2e)
  t136 = zext<?>(v7093)
  t137 = (v7086 >> (zext<64>(extract<7:0>(v7075)) & 0x3f))
  t138 = (v7051 * v6985)
  t139 = (v7096 ^ v7069)
  t140 = (v7107 * v7058)
  t141 = (v7114 ^ v7103)
  t142 = concat(0x0, ((v7168 == 1) ? 0x1 : 0x0))
  t143 = (v7174 ^ v7172)
  t144 = (v7176 * v7172)
  t145 = (v7187 >> 0x3c)
  t146 = (v7196 >> 0x2e)
  t147 = zext<?>(v7207)
  t148 = (v7200 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
  t149 = (v7210 ^ v7183)
  t150 = (v7217 * v7172)
  t151 = (v7224 ^ v7103)
  t152 = concat(0x0, ((v7243 == 1) ? 0x1 : 0x0))
  t153 = (v7253 ^ v7251)
  t154 = (v7255 * v7251)
  t155 = (v7266 >> 0x3c)
  t156 = (v7275 >> 0x2e)
  t157 = zext<?>(v7286)
  t158 = (v7279 >> (zext<64>(extract<7:0>(v7268)) & 0x3f))
  t159 = (v7289 ^ v7262)
  t160 = (v7296 * v7251)
  t161 = zext<?>(v7307)
  t162 = concat(extract<63:8>(v7308), (((v7168 == 1) ? 0x1 : 0x0) & ((v7243 == 1) ? 0x1 : 0x0)))
  t163 = concat(extract<63:8>(v7308), 0x0)
  t164 = (v7303 ^ v7103)
  t165 = concat(0x0, ((v7346 == 1) ? 0x1 : 0x0))
  t166 = (v7352 ^ v7350)
  t167 = (v7354 * v7350)
  t168 = (v7365 >> 0x3c)
  t169 = (v7374 >> 0x2e)
  t170 = zext<?>(v7387)
  t171 = (v7380 >> (zext<64>(extract<7:0>(v7367)) & 0x3f))
  t172 = (v7390 ^ v7376)
  t173 = (v7397 * v7350)
  t174 = (v7404 ^ v7103)
  t175 = (v7452 + v7444)
  t176 = (v7543 & v7539)
  t177 = (v7545 + v7545)
  t178 = (v7541 + v7539)
  t179 = (v7560 - v7552)
  t180 = (v7564 & v7574)
  t181 = (v7566 & v7574)
  t182 = (v7590 >> 0x24)
  t183 = (v7562 >> 0x23)
  t184 = zext<?>(v7606)
  t185 = concat(0x0, (((~(v7623) & ~(v7627)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7631)
  t187 = zext<?>(v7647)
  t188 = zext<?>(v7656)
  t189 = zext<?>(v7665)
  t190 = (v7666 << 0x24)
  t191 = (v7674 | v7583)
  t192 = (v7688 * v7681)
  t193 = (v7690 - v7694)
  t194 = (v7736 * v7738)
  t195 = (v7738 - v7728)
  t196 = (v7740 - v7728)
  t197 = concat(0x0, (((v7346 == 1) ? 0x1 : 0x0) & ((v7243 == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v7632), 0x1)
  t199 = (v8073 - v8075)
  t200 = (v8069 - v8235)
  t201 = (v8268 * v7694)
  t202 = zext<?>(v8288)
  t203 = (v8005 - v8379)
  t204 = (v8013 - v8412)
  t205 = (v8447 - v8445)
  t206 = zext<?>(v8482)
  t207 = zext<?>(v8485)
  t208 = zext<?>(v8493)
  t209 = zext<?>(v8502)
  t210 = zext<?>(v8507)
  t211 = zext<?>(v8515)
  t212 = zext<?>(v8524)
  t213 = zext<?>(v8527)
  t214 = zext<?>(v8536)
  t215 = (v8544 >> 0x17)
  t216 = (v8553 >> 0x16)
  t217 = zext<?>(v8562)
  t218 = concat(0x0, ((v8579 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((~(v8596) & ~(v8600)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8604)
  t221 = zext<?>(v8615)
  t222 = zext<?>(v8620)
  t223 = zext<?>(v8628)
  t224 = zext<?>(v8637)
  t225 = zext<?>(v8646)
  t226 = (v8638 << 0x17)
  t227 = (v8537 | v8654)
  t228 = (v8668 >> 0x2e)
  t229 = (v8445 >> 0x2d)
  t230 = zext<?>(v8684)
  t231 = concat(0x0, ((v8704 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v8708)
  t233 = concat(0x0, ((v8727 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v8735)
  t235 = zext<?>(v8743)
  t236 = zext<?>(v8751)
  t237 = concat(0x0, ((v8772 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v8776)
  t239 = concat(0x0, (((~(v8793) & ~(v8797)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v9013)
  t241 = zext<?>(v9021)
  t242 = zext<?>(v9029)
  t243 = zext<?>(v9038)
  t244 = (v9047 & v8661)
  t245 = zext<?>(v9056)
  t246 = (v9057 << 0x2e)
  t247 = (v9049 | v9065)
  t248 = (v9086 - v9072)
  t249 = (v9353 + v7408)
  t250 = (v9672 * v9670)
  t251 = (v9678 >> 0x20)
  t252 = (v9687 >> 0x3c)
  t253 = (v9680 >> (zext<64>(extract<7:0>(v9689)) & 0x3f))
  t254 = (v9696 ^ v9674)
  t255 = (v9703 * v9670)
  t256 = (v9710 ^ v9614)
  t257 = concat(extract<63:8>(v9608), 0x0)
  t258 = (v9725 * v9714)
  t259 = (v9731 ^ v9614)
  t260 = (v9733 ^ v9727)
  t261 = (v9747 * v9714)
  t262 = (v9753 - v9749)
  t263 = extract<63:56>(v2048)
  t264 = extract<55:48>(v2048)
  t265 = extract<47:40>(v2048)
  t266 = extract<39:32>(v2048)
  t267 = extract<31:24>(v2048)
  t268 = extract<23:16>(v2048)
  t269 = extract<15:8>(v2048)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2057)
  t320 = extract<55:48>(v2057)
  t321 = extract<47:40>(v2057)
  t322 = extract<39:32>(v2057)
  t323 = extract<31:24>(v2057)
  t324 = extract<23:16>(v2057)
  t325 = extract<15:8>(v2057)
  t326 = extract<63:56>(v2403)
  t327 = extract<55:48>(v2403)
  t328 = extract<47:40>(v2403)
  t329 = extract<39:32>(v2403)
  t330 = extract<31:24>(v2403)
  t331 = extract<23:16>(v2403)
  t332 = extract<15:8>(v2403)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2794)
  t348 = extract<55:48>(v2794)
  t349 = extract<47:40>(v2794)
  t350 = extract<39:32>(v2794)
  t351 = extract<31:24>(v2794)
  t352 = extract<23:16>(v2794)
  t353 = extract<15:8>(v2794)
  t354 = extract<31:0>(v2794)
  t355 = (v2896 >> 0x1f)
  t356 = extract<31:0>(v2849)
  t357 = extract<63:56>(v3087)
  t358 = extract<55:48>(v3087)
  t359 = extract<47:40>(v3087)
  t360 = extract<39:32>(v3087)
  t361 = extract<31:24>(v3087)
  t362 = extract<23:16>(v3087)
  t363 = extract<15:8>(v3087)
  t364 = extract<63:56>(v3126)
  t365 = extract<55:48>(v3126)
  t366 = extract<47:40>(v3126)
  t367 = extract<39:32>(v3126)
  t368 = extract<31:24>(v3126)
  t369 = extract<23:16>(v3126)
  t370 = extract<15:8>(v3126)
  t371 = extract<63:56>(v3152)
  t372 = extract<55:48>(v3152)
  t373 = extract<47:40>(v3152)
  t374 = extract<39:32>(v3152)
  t375 = extract<31:24>(v3152)
  t376 = extract<23:16>(v3152)
  t377 = extract<15:8>(v3152)
  t378 = extract<63:56>(v3191)
  t379 = extract<55:48>(v3191)
  t380 = extract<47:40>(v3191)
  t381 = extract<39:32>(v3191)
  t382 = extract<31:24>(v3191)
  t383 = extract<23:16>(v3191)
  t384 = extract<15:8>(v3191)
  t385 = extract<63:56>(v3230)
  t386 = extract<55:48>(v3230)
  t387 = extract<47:40>(v3230)
  t388 = extract<39:32>(v3230)
  t389 = extract<31:24>(v3230)
  t390 = extract<23:16>(v3230)
  t391 = extract<15:8>(v3230)
  t392 = extract<63:56>(v3243)
  t393 = extract<55:48>(v3243)
  t394 = extract<47:40>(v3243)
  t395 = extract<39:32>(v3243)
  t396 = extract<31:24>(v3243)
  t397 = extract<23:16>(v3243)
  t398 = extract<15:8>(v3243)
  t399 = extract<63:56>(v3256)
  t400 = extract<55:48>(v3256)
  t401 = extract<47:40>(v3256)
  t402 = extract<39:32>(v3256)
  t403 = extract<31:24>(v3256)
  t404 = extract<23:16>(v3256)
  t405 = extract<15:8>(v3256)
  t406 = extract<63:56>(v3271)
  t407 = extract<55:48>(v3271)
  t408 = extract<47:40>(v3271)
  t409 = extract<39:32>(v3271)
  t410 = extract<31:24>(v3271)
  t411 = extract<23:16>(v3271)
  t412 = extract<15:8>(v3271)
  t413 = (v3507 - v3498)
  t414 = extract<31:0>(v3518)
  t415 = (v3533 + zext<?>(v3527))
  t416 = (v3607 - 0x68)
  t417 = (v3622 + zext<?>(v3616))
  t418 = extract<63:56>(v3498)
  t419 = extract<55:48>(v3498)
  t420 = extract<47:40>(v3498)
  t421 = extract<39:32>(v3498)
  t422 = extract<31:24>(v3498)
  t423 = extract<23:16>(v3498)
  t424 = extract<15:8>(v3498)
  t425 = (v3728 - v3498)
  t426 = (v3754 + zext<?>(v3748))
  t427 = (v3847 - v3498)
  t428 = (v3862 + zext<?>(v3856))
  t429 = (v3955 - 0x18)
  t430 = (v3972 + zext<?>(v3966))
  t431 = (v4103 - 0x28)
  t432 = (v4118 + zext<?>(v4112))
  t433 = extract<63:56>(v3516)
  t434 = extract<55:48>(v3516)
  t435 = extract<47:40>(v3516)
  t436 = extract<39:32>(v3516)
  t437 = extract<31:24>(v3516)
  t438 = extract<23:16>(v3516)
  t439 = extract<15:8>(v3516)
  t440 = (v4214 - 0x38)
  t441 = extract<63:56>(v3518)
  t442 = extract<55:48>(v3518)
  t443 = extract<47:40>(v3518)
  t444 = extract<39:32>(v3518)
  t445 = extract<31:24>(v3518)
  t446 = extract<23:16>(v3518)
  t447 = extract<15:8>(v3518)
  t448 = (v4229 + zext<?>(v4223))
  t449 = extract<63:56>(v2900)
  t450 = extract<55:48>(v2900)
  t451 = extract<47:40>(v2900)
  t452 = extract<39:32>(v2900)
  t453 = extract<31:24>(v2899)
  t454 = extract<23:16>(v2899)
  t455 = extract<15:8>(v2899)
  t456 = (v4370 - 0x20)
  t457 = (v4385 + zext<?>(v4379))
  t458 = (v4846 - v3498)
  t459 = (extract<31:0>(v4861) + zext<?>(v4855))
  t460 = extract<63:56>(v4879)
  t461 = extract<55:48>(v4879)
  t462 = extract<47:40>(v4879)
  t463 = extract<39:32>(v4879)
  t464 = extract<31:24>(v4879)
  t465 = extract<23:16>(v4879)
  t466 = extract<15:8>(v4879)
  t467 = extract<63:56>(v4907)
  t468 = extract<55:48>(v4907)
  t469 = extract<47:40>(v4907)
  t470 = extract<39:32>(v4907)
  t471 = extract<31:24>(v4907)
  t472 = extract<23:16>(v4907)
  t473 = extract<15:8>(v4907)
  t474 = extract<63:56>(v4942)
  t475 = extract<55:48>(v4942)
  t476 = extract<47:40>(v4942)
  t477 = extract<39:32>(v4942)
  t478 = extract<31:24>(v4942)
  t479 = extract<23:16>(v4942)
  t480 = extract<15:8>(v4942)
  t481 = extract<31:0>(v7004)
  t482 = extract<31:0>(v7075)
  t483 = (v7146 - v7153)
  t484 = extract<31:0>(v7189)
  t485 = (v7228 - v7235)
  t486 = ((v7243 == 1) ? 0x1 : 0x0)
  t487 = extract<31:0>(v7268)
  t488 = extract<31:0>(v7170)
  t489 = (v7324 - v7331)
  t490 = extract<31:0>(v7367)
  t491 = extract<63:56>(v7408)
  t492 = extract<55:48>(v7408)
  t493 = extract<47:40>(v7408)
  t494 = extract<39:32>(v7408)
  t495 = extract<31:24>(v7408)
  t496 = extract<23:16>(v7408)
  t497 = extract<15:8>(v7408)
  t498 = (extract<31:0>(v7599) & 0x8e2608e)
  t499 = (v7583 - v7576)
  t500 = (extract<31:0>(v7629) | v7606)
  t501 = (v7576 - v7539)
  t502 = (extract<31:0>(v7592) + zext<?>(v7641))
  t503 = (v7647 - v7631)
  t504 = (v7656 + 0xc713047)
  t505 = extract<63:56>(v7795)
  t506 = extract<55:48>(v7795)
  t507 = extract<47:40>(v7795)
  t508 = extract<39:32>(v7795)
  t509 = extract<31:24>(v7795)
  t510 = extract<23:16>(v7795)
  t511 = extract<15:8>(v7795)
  t512 = extract<63:56>(v8089)
  t513 = extract<55:48>(v8089)
  t514 = extract<47:40>(v8089)
  t515 = extract<39:32>(v8089)
  t516 = extract<31:24>(v8089)
  t517 = extract<23:16>(v8089)
  t518 = extract<15:8>(v8089)
  t519 = extract<63:56>(v8249)
  t520 = extract<55:48>(v8249)
  t521 = extract<47:40>(v8249)
  t522 = extract<39:32>(v8249)
  t523 = extract<31:24>(v8249)
  t524 = extract<23:16>(v8249)
  t525 = extract<15:8>(v8249)
  t526 = (extract<31:0>(v8270) * 0x54df6e0d)
  t527 = extract<63:56>(v8393)
  t528 = extract<55:48>(v8393)
  t529 = extract<47:40>(v8393)
  t530 = extract<39:32>(v8393)
  t531 = extract<31:24>(v8393)
  t532 = extract<23:16>(v8393)
  t533 = extract<15:8>(v8393)
  t534 = extract<63:56>(v8426)
  t535 = extract<55:48>(v8426)
  t536 = extract<47:40>(v8426)
  t537 = extract<39:32>(v8426)
  t538 = extract<31:24>(v8426)
  t539 = extract<23:16>(v8426)
  t540 = extract<15:8>(v8426)
  t541 = extract<63:56>(v8461)
  t542 = extract<55:48>(v8461)
  t543 = extract<47:40>(v8461)
  t544 = extract<39:32>(v8461)
  t545 = extract<31:24>(v8461)
  t546 = extract<23:16>(v8461)
  t547 = extract<15:8>(v8461)
  t548 = extract<31:0>(v8445)
  t549 = (v8482 & 0x17db8)
  t550 = (v8485 + v8485)
  t551 = extract<31:0>((v8445 + v8480))
  t552 = (v8502 & 0x7fffff)
  t553 = -(v8493)
  t554 = extract<31:0>((v8445 + v8516))
  t555 = (v8524 + 0x17db8)
  t556 = (v8527 & 0x7fffff)
  t557 = (extract<31:0>(v8555) & 0x6f1594)
  t558 = (v8507 - 0x17db8)
  t559 = (v8536 - v8507)
  t560 = (extract<31:0>(v8546) + extract<31:0>(v8585))
  t561 = extract<31:0>((v8605 + v8613))
  t562 = (v8615 & 0x7fffff)
  t563 = (v8615 - v8562)
  t564 = (v8628 - extract<31:0>(v8602))
  t565 = (0x7fffff & v8637)
  t566 = (extract<31:0>(v8677) & 0xd0ae)
  t567 = (v8604 & 0x7fffff)
  t568 = (extract<31:0>(v8706) & extract<31:0>(v8585))
  t569 = (v8620 - 0x378aca)
  t570 = (extract<31:0>(v8733) | v8708)
  t571 = (v8562 | extract<31:0>(v8602))
  t572 = -(v8743)
  t573 = (v8751 & 0x7fffff)
  t574 = (extract<31:0>(v8774) & extract<31:0>(v8602))
  t575 = (v8646 - v8620)
  t576 = extract<63:56>(v8820)
  t577 = extract<55:48>(v8820)
  t578 = extract<47:40>(v8820)
  t579 = extract<39:32>(v8820)
  t580 = extract<31:24>(v8820)
  t581 = extract<23:16>(v8820)
  t582 = extract<15:8>(v8820)
  t583 = extract<63:56>(v8872)
  t584 = extract<55:48>(v8872)
  t585 = extract<47:40>(v8872)
  t586 = extract<39:32>(v8872)
  t587 = extract<31:24>(v8872)
  t588 = extract<23:16>(v8872)
  t589 = extract<15:8>(v8872)
  t590 = extract<63:56>(v8911)
  t591 = extract<55:48>(v8911)
  t592 = extract<47:40>(v8911)
  t593 = extract<39:32>(v8911)
  t594 = extract<31:24>(v8911)
  t595 = extract<23:16>(v8911)
  t596 = extract<15:8>(v8911)
  t597 = extract<63:56>(v8948)
  t598 = extract<55:48>(v8948)
  t599 = extract<47:40>(v8948)
  t600 = extract<39:32>(v8948)
  t601 = extract<31:24>(v8948)
  t602 = extract<23:16>(v8948)
  t603 = extract<15:8>(v8948)
  t604 = extract<63:56>(v8280)
  t605 = extract<55:48>(v8280)
  t606 = extract<47:40>(v8280)
  t607 = extract<39:32>(v8280)
  t608 = extract<31:24>(v8280)
  t609 = extract<23:16>(v8280)
  t610 = extract<15:8>(v8280)
  t611 = extract<63:56>(v8985)
  t612 = extract<55:48>(v8985)
  t613 = extract<47:40>(v8985)
  t614 = extract<39:32>(v8985)
  t615 = extract<31:24>(v8985)
  t616 = extract<23:16>(v8985)
  t617 = extract<15:8>(v8985)
  t618 = extract<63:56>(v8998)
  t619 = extract<55:48>(v8998)
  t620 = extract<47:40>(v8998)
  t621 = extract<39:32>(v8998)
  t622 = extract<31:24>(v8998)
  t623 = extract<23:16>(v8998)
  t624 = extract<15:8>(v8998)
  t625 = (extract<31:0>(v9011) | v8776)
  t626 = (v9013 | v8684)
  t627 = (v8735 + extract<31:0>(v8670))
  t628 = (v9029 - v9021)
  t629 = (v9038 + 0x6857)
  t630 = extract<63:56>(v9100)
  t631 = extract<55:48>(v9100)
  t632 = extract<47:40>(v9100)
  t633 = extract<39:32>(v9100)
  t634 = extract<31:24>(v9100)
  t635 = extract<23:16>(v9100)
  t636 = extract<15:8>(v9100)
  t637 = extract<63:56>(v9578)
  t638 = extract<55:48>(v9578)
  t639 = extract<47:40>(v9578)
  t640 = extract<39:32>(v9578)
  t641 = extract<31:24>(v9578)
  t642 = extract<23:16>(v9578)
  t643 = extract<15:8>(v9578)
  t644 = extract<63:56>(v9608)
  t645 = extract<55:48>(v9608)
  t646 = extract<47:40>(v9608)
  t647 = extract<39:32>(v9608)
  t648 = extract<31:24>(v9608)
  t649 = extract<23:16>(v9608)
  t650 = extract<15:8>(v9608)
  t651 = extract<7:0>(v9749)
  t652 = (0x2 * extract<7:0>(v9749))
  t653 = (0x3 * extract<7:0>(v9749))
  t654 = (0x4 * extract<7:0>(v9749))
  t655 = (0x5 * extract<7:0>(v9749))
  t656 = (0x6 * extract<7:0>(v9749))
  t657 = (0x7 * extract<7:0>(v9749))
  t658 = (0x8 * extract<7:0>(v9749))
  t659 = (0x9 * extract<7:0>(v9749))
  t660 = (0xa * extract<7:0>(v9749))
  t661 = (0xb * extract<7:0>(v9749))
  t662 = (0xc * extract<7:0>(v9749))
  t663 = (0xd * extract<7:0>(v9749))
  t664 = (0xe * extract<7:0>(v9749))
  t665 = (0xf * extract<7:0>(v9749))
  t666 = (0x10 * extract<7:0>(v9749))
  t667 = (0x11 * extract<7:0>(v9749))
  t668 = (0x12 * extract<7:0>(v9749))
  t669 = (0x13 * extract<7:0>(v9749))
  t670 = (0x14 * extract<7:0>(v9749))
  t671 = (0x15 * extract<7:0>(v9749))
  t672 = (0x16 * extract<7:0>(v9749))
  t673 = (0x17 * extract<7:0>(v9749))
  t674 = (0x18 * extract<7:0>(v9749))
  t675 = (0x19 * extract<7:0>(v9749))
  t676 = (0x1a * extract<7:0>(v9749))
  t677 = (0x1b * extract<7:0>(v9749))
  t678 = (0x1c * extract<7:0>(v9749))
  t679 = (0x1d * extract<7:0>(v9749))
  t680 = (0x1e * extract<7:0>(v9749))
  t681 = (0x1f * extract<7:0>(v9749))
  t682 = (0x20 * extract<7:0>(v9749))
  t683 = (0x21 * extract<7:0>(v9749))
  t684 = (0x22 * extract<7:0>(v9749))
  t685 = (0x23 * extract<7:0>(v9749))
  t686 = (0x24 * extract<7:0>(v9749))
  t687 = (0x25 * extract<7:0>(v9749))
  t688 = (0x26 * extract<7:0>(v9749))
  t689 = (0x27 * extract<7:0>(v9749))
  t690 = (0x28 * extract<7:0>(v9749))
  t691 = (0x29 * extract<7:0>(v9749))
  t692 = (0x2a * extract<7:0>(v9749))
  t693 = (0x2b * extract<7:0>(v9749))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426f8101: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e83ad7: mov rbp, rsp
    rbp = v2770;

    // 0x140e83ae1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e83ae9: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e83af8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140e83b23: setb bl
    rbx = t1;

    // 0x140e83b3e: mov r9, rcx
    r9 = v2872;

    // 0x140e83b52: mov r11d, esi
    r11 = t2;

    // 0x140e83b55: shr r11d, 0x1f
    r11 = t3;

    // 0x140e83b60: mov rcx, r8
    rcx = v2792;

    // 0x140e83b77: imul rax, r11
    rax = t4;

    // 0x140e83b82: mov rdi, r8
    rdi = v2935;

    // 0x140e83b85: mov r15, r8
    r15 = v2935;

    // 0x140e83b8e: sub rdx, rax
    rdx = t5;

    // 0x140e83b94: add r14, rax
    r14 = t6;

    // 0x140e83b97: mov eax, ebx
    rax = t7;

    // 0x140e83b99: or al, r9b
    rax = t8;

    // 0x140e83b9f: imul rdx, rbx
    rdx = v2957;

    // 0x140e83ba3: add r14, rdx
    r14 = t9;

    // 0x140e83bc4: imul r9, r11
    r9 = t10;

    // 0x140e83bcb: sub rdx, r9
    rdx = t11;

    // 0x140e83bd1: add r8, r9
    r8 = t12;

    // 0x140e83bd4: imul rdx, rbx
    rdx = v3038;

    // 0x140e83bd8: add r8, rdx
    r8 = t13;

    // 0x140e83bdb: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e83be6: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140e83c0a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140e83c1c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e83c40: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e83c4f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e83c5e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e83c6a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140e83c79: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140e83c88: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140e83c97: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140e83c9f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e83cf5: mov rdx, r10
    rdx = v2807;

    // 0x140e83d10: imul r10, r11
    r10 = t14;

    // 0x140e83d17: sub r9, r10
    r9 = t15;

    // 0x140e83d21: add r8, r10
    r8 = t16;

    // 0x140e83d24: imul r9, rbx
    r9 = v3364;

    // 0x140e83d28: add r8, r9
    r8 = t17;

    // 0x140e83d5b: imul rsi, r11
    rsi = t18;

    // 0x140e83d5f: sub r9, rsi
    r9 = t19;

    // 0x140e83d65: add r8, rsi
    r8 = t20;

    // 0x140e83d68: imul r9, rbx
    r9 = v3454;

    // 0x140e83d6c: add r8, r9
    r8 = t21;

    // 0x140e83d89: mov r8, rax
    r8 = v3269;

    // 0x140e83d8c: and rax, rcx
    rax = t22;

    // 0x140e83d8f: lea rdi, [r8 + 0x78]
    rdi = t23;

    // 0x140e83d93: and rdi, rcx
    rdi = t24;

    // 0x140e83d96: mov rsi, r8
    rsi = v3496;

    // 0x140e83d99: mov r13, r8
    r13 = v3496;

    // 0x140e83d9c: shr rsi, 0x24
    rsi = t25;

    // 0x140e83da3: mov r8d, esi
    r8 = t26;

    // 0x140e83da6: adc r8d, 0
    r8 = t27;

    // 0x140e83daa: shl r8, 0x24
    r8 = t28;

    // 0x140e83dae: or r8, rdi
    r8 = t29;

    // 0x140e83db8: mov rdi, rdx
    rdi = v3559;

    // 0x140e83dbb: sub rdi, r8
    rdi = t30;

    // 0x140e83dbe: imul rdi, r11
    rdi = t31;

    // 0x140e83dc2: mov r9, r15
    r9 = v2939;

    // 0x140e83dc5: sub r9, r8
    r9 = t32;

    // 0x140e83dc8: add r8, rdi
    r8 = t33;

    // 0x140e83dcb: sub r9, rdi
    r9 = t34;

    // 0x140e83dce: imul r9, rbx
    r9 = v3593;

    // 0x140e83dd2: lea rdi, [r13 + 0x68]
    rdi = t35;

    // 0x140e83dd6: and rdi, rcx
    rdi = t36;

    // 0x140e83ddd: mov r10d, esi
    r10 = t37;

    // 0x140e83de0: adc r10d, 0
    r10 = t38;

    // 0x140e83dea: shl r10, 0x24
    r10 = t39;

    // 0x140e83dee: or r10, rdi
    r10 = t40;

    // 0x140e83df1: mov rdi, rdx
    rdi = v3559;

    // 0x140e83df4: sub rdi, r10
    rdi = t41;

    // 0x140e83df7: imul rdi, r11
    rdi = t42;

    // 0x140e83dfb: mov r8, r15
    r8 = v2939;

    // 0x140e83dfe: sub r8, r10
    r8 = t43;

    // 0x140e83e01: lea r9, [rdi + r10]
    r9 = t44;

    // 0x140e83e05: sub r8, rdi
    r8 = t45;

    // 0x140e83e08: imul r8, rbx
    r8 = v3693;

    // 0x140e83e12: lea rdi, [r13 + 0x58]
    rdi = t46;

    // 0x140e83e16: mov r10, rcx
    r10 = v3494;

    // 0x140e83e19: and rdi, rcx
    rdi = t47;

    // 0x140e83e23: mov r8d, esi
    r8 = t48;

    // 0x140e83e26: adc r8d, 0
    r8 = t49;

    // 0x140e83e2a: shl r8, 0x24
    r8 = t50;

    // 0x140e83e2e: or r8, rdi
    r8 = t51;

    // 0x140e83e31: mov rdi, rdx
    rdi = v3559;

    // 0x140e83e34: sub rdi, r8
    rdi = t52;

    // 0x140e83e37: imul rdi, r11
    rdi = t53;

    // 0x140e83e3b: mov r9, r15
    r9 = v2939;

    // 0x140e83e3e: sub r9, r8
    r9 = t54;

    // 0x140e83e41: add r8, rdi
    r8 = t55;

    // 0x140e83e44: sub r9, rdi
    r9 = t56;

    // 0x140e83e47: imul r9, rbx
    r9 = v3812;

    // 0x140e83e4b: mov rcx, rbx
    rcx = v2991;

    // 0x140e83e54: lea rdi, [r13 + 0x48]
    rdi = t57;

    // 0x140e83e58: and rdi, r10
    rdi = t58;

    // 0x140e83e5e: mov r8d, esi
    r8 = t59;

    // 0x140e83e61: adc r8d, 0
    r8 = t60;

    // 0x140e83e65: shl r8, 0x24
    r8 = t61;

    // 0x140e83e69: or r8, rdi
    r8 = t62;

    // 0x140e83e6c: mov rax, rdx
    rax = v3559;

    // 0x140e83e6f: mov rdi, rdx
    rdi = v3559;

    // 0x140e83e72: sub rdi, r8
    rdi = t63;

    // 0x140e83e75: imul rdi, r11
    rdi = t64;

    // 0x140e83e79: mov r9, r15
    r9 = v2939;

    // 0x140e83e7c: sub r9, r8
    r9 = t65;

    // 0x140e83e7f: add r8, rdi
    r8 = t66;

    // 0x140e83e82: sub r9, rdi
    r9 = t67;

    // 0x140e83e85: imul r9, rbx
    r9 = v3922;

    // 0x140e83e8e: lea rdi, [r13 + 0x18]
    rdi = t68;

    // 0x140e83e92: and rdi, r10
    rdi = t69;

    // 0x140e83e95: mov rdx, r10
    rdx = v3726;

    // 0x140e83e9c: mov r8d, esi
    r8 = t70;

    // 0x140e83e9f: adc r8d, 0
    r8 = t71;

    // 0x140e83ea3: shl r8, 0x24
    r8 = t72;

    // 0x140e83ea7: or r8, rdi
    r8 = t73;

    // 0x140e83eaa: mov rdi, rax
    rdi = v3888;

    // 0x140e83ead: sub rdi, r8
    rdi = t74;

    // 0x140e83eb0: imul rdi, r11
    rdi = t75;

    // 0x140e83eb4: mov r9, r15
    r9 = v2939;

    // 0x140e83eb7: sub r9, r8
    r9 = t76;

    // 0x140e83eba: add r8, rdi
    r8 = t77;

    // 0x140e83ebd: sub r9, rdi
    r9 = t78;

    // 0x140e83ec0: imul r9, rbx
    r9 = v4030;

    // 0x140e83efa: lea rdi, [r13 + 0x28]
    rdi = t79;

    // 0x140e83efe: and rdi, rdx
    rdi = t80;

    // 0x140e83f05: mov r8d, esi
    r8 = t81;

    // 0x140e83f08: adc r8d, 0
    r8 = t82;

    // 0x140e83f0c: shl r8, 0x24
    r8 = t83;

    // 0x140e83f10: or r8, rdi
    r8 = t84;

    // 0x140e83f13: mov rdi, rax
    rdi = v3888;

    // 0x140e83f16: sub rdi, r8
    rdi = t85;

    // 0x140e83f19: imul rdi, r11
    rdi = t86;

    // 0x140e83f1d: mov r9, r15
    r9 = v2939;

    // 0x140e83f20: sub r9, r8
    r9 = t87;

    // 0x140e83f23: sub r9, rdi
    r9 = t88;

    // 0x140e83f26: imul r9, rcx
    r9 = v4168;

    // 0x140e83f2a: lea r10, [rdi + r8]
    r10 = t89;

    // 0x140e83f34: lea r9, [r13 + 0x38]
    r9 = t90;

    // 0x140e83f3c: and r9, rdx
    r9 = t91;

    // 0x140e83f43: mov r10d, esi
    r10 = t92;

    // 0x140e83f4a: adc r10d, 0
    r10 = t93;

    // 0x140e83f4e: shl r10, 0x24
    r10 = t94;

    // 0x140e83f52: or r10, r9
    r10 = t95;

    // 0x140e83f55: mov r9, rax
    r9 = v3888;

    // 0x140e83f58: sub r9, r10
    r9 = t96;

    // 0x140e83f5b: imul r9, r11
    r9 = t97;

    // 0x140e83f63: mov rbx, r15
    rbx = v2939;

    // 0x140e83f66: sub rbx, r10
    rbx = t98;

    // 0x140e83f69: add r10, r9
    r10 = t99;

    // 0x140e83f6c: sub rbx, r9
    rbx = t100;

    // 0x140e83f6f: mov rax, rcx
    rax = v3824;

    // 0x140e83f76: imul rbx, rcx
    rbx = v4309;

    // 0x140e83f92: lea rcx, [r13 + 0x20]
    rcx = t101;

    // 0x140e83f96: and rcx, rdx
    rcx = t102;

    // 0x140e83f9d: mov edx, esi
    rdx = t103;

    // 0x140e83f9f: adc edx, 0
    rdx = t104;

    // 0x140e83fa2: shl rdx, 0x24
    rdx = t105;

    // 0x140e83fa6: or rdx, rcx
    rdx = t106;

    // 0x140e83fb0: sub rcx, rdx
    rcx = t107;

    // 0x140e83fb3: imul rcx, r11
    rcx = t108;

    // 0x140e83fb7: mov r9, r15
    r9 = v2939;

    // 0x140e83fba: sub r9, rdx
    r9 = t109;

    // 0x140e83fbd: add rdx, rcx
    rdx = t110;

    // 0x140e83fc0: sub r9, rcx
    r9 = t111;

    // 0x140e83fcd: mov r11, qword ptr [rbp - 0x28]
    r11 = v2807;

    // 0x140e83fe1: imul r9, rax
    r9 = v4443;

    // 0x140e83ff6: mov r14, qword ptr [rbp - 0x60]
    r14 = v2909;

    // 0x140e8400a: add r8, r15
    r8 = t112;

    // 0x140e8400d: add r8, rdi
    r8 = t113;

    // 0x140e84010: mov rax, qword ptr [rbp - 0x30]
    rax = v2826;

    // 0x140e84046: mov rsi, rdx
    rsi = v4542;

    // 0x140e84068: mov r10, rdx
    r10 = v4542;

    // 0x140e84090: sub r12, r8
    r12 = v4687;

    // 0x140e84093: add r8, r9
    r8 = v4498;

    // 0x140e84096: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2872;

    // 0x140e8409e: add r8, r12
    r8 = v4703;

    // 0x140e840e3: mov rcx, r11
    rcx = v4453;

    // 0x140e840e9: sub r15, r12
    r15 = v4784;

    // 0x140e840f9: add r12, r9
    r12 = v4743;

    // 0x140e8410d: add r9, r13
    r9 = v4820;

    // 0x140e84110: mov r11, qword ptr [rbp - 0x68]
    r11 = v3516;

    // 0x140e84114: lea r15, [r11 + 0x40]
    r15 = t114;

    // 0x140e84122: and r15, rax
    r15 = t115;

    // 0x140e84129: mov rax, qword ptr [rbp - 0x18]
    rax = v3518;

    // 0x140e8412d: adc eax, 0
    rax = t116;

    // 0x140e84130: shl rax, 0x24
    rax = t117;

    // 0x140e84134: or rax, r15
    rax = t118;

    // 0x140e84142: sub r15, rax
    r15 = t119;

    // 0x140e84145: imul r15, qword ptr [rbp - 0x38]
    r15 = t120;

    // 0x140e84155: mov r11, rdi
    r11 = v4922;

    // 0x140e84158: sub r11, rax
    r11 = t121;

    // 0x140e8415b: sub r11, r15
    r11 = t122;

    // 0x140e8415e: imul r11, qword ptr [rbp - 0x80]
    r11 = v4934;

    // 0x140e84194: mov r12, rcx
    r12 = v5011;

    // 0x140e841c8: mov r12, qword ptr [rbp - 0x10]
    r12 = v2872;

    // 0x140e84239: mov r9, rax
    r9 = v5263;

    // 0x140e842c4: mov r9, rax
    r9 = v5498;

    // 0x140e84310: mov r9, rax
    r9 = v5620;

    // 0x140e8435c: mov r9, rax
    r9 = v5742;

    // 0x140e84382: mov r15, rdi
    r15 = v4922;

    // 0x140e843a9: mov rax, rsi
    rax = v5866;

    // 0x140e843d5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3217;

    // 0x140e843d9: mov r10, rbx
    r10 = v5937;

    // 0x140e843dc: xor r10, r8
    r10 = v5935;

    // 0x140e843e3: mov rdx, r10
    rdx = v5948;

    // 0x140e843ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v2807;

    // 0x140e843f5: mov r9, r10
    r9 = v5948;

    // 0x140e84408: mov rsi, r14
    rsi = v6008;

    // 0x140e8441c: mov r10, rbx
    r10 = v5937;

    // 0x140e8441f: xor r10, r8
    r10 = v6029;

    // 0x140e84426: mov rdx, r10
    rdx = v6040;

    // 0x140e8442d: mov rdi, r10
    rdi = v6040;

    // 0x140e8445b: mov r10, rbx
    r10 = v5937;

    // 0x140e8445e: mov r14, rbx
    r14 = v5937;

    // 0x140e84461: xor r10, r9
    r10 = v6101;

    // 0x140e84468: mov rdx, r10
    rdx = v6114;

    // 0x140e8446f: mov rbx, r10
    rbx = v6114;

    // 0x140e8449d: mov rbx, r14
    rbx = v6105;

    // 0x140e844a0: mov r15, r14
    r15 = v6105;

    // 0x140e844a3: xor rbx, r10
    rbx = v6174;

    // 0x140e844aa: mov rdx, rbx
    rdx = v6187;

    // 0x140e844b1: mov r14, rbx
    r14 = v6187;

    // 0x140e844f2: mov r10, r15
    r10 = v6178;

    // 0x140e844f5: xor r10, r9
    r10 = v6278;

    // 0x140e844fc: mov rdx, r10
    rdx = v6289;

    // 0x140e84503: mov r14, r10
    r14 = v6289;

    // 0x140e8452c: mov rsi, rcx
    rsi = v6357;

    // 0x140e84539: mov r12, qword ptr [rbp - 0x58]
    r12 = v3139;

    // 0x140e8453d: mov r10, r12
    r10 = v6363;

    // 0x140e84547: mov rdx, r10
    rdx = v6374;

    // 0x140e8454e: mov r11, r13
    r11 = v5961;

    // 0x140e84558: mov r9, r10
    r9 = v6374;

    // 0x140e84578: mov r15, r12
    r15 = v6363;

    // 0x140e84582: mov rdx, r15
    rdx = v6455;

    // 0x140e84589: mov rbx, r15
    rbx = v6455;

    // 0x140e845b1: mov r15, r12
    r15 = v6363;

    // 0x140e845b4: mov r10, r12
    r10 = v6363;

    // 0x140e845be: mov rdx, r10
    rdx = v6530;

    // 0x140e845c5: mov r14, r10
    r14 = v6530;

    // 0x140e845df: mov rdx, rcx
    rdx = v6565;

    // 0x140e84600: mov r10, rcx
    r10 = v6605;

    // 0x140e8460e: mov r12, qword ptr [rbp - 0x30]
    r12 = v2826;

    // 0x140e84622: sub rdi, r8
    rdi = v6640;

    // 0x140e84630: mov rcx, rdx
    rcx = v6572;

    // 0x140e84643: mov r14, r15
    r14 = v6519;

    // 0x140e84646: mov r13, r15
    r13 = v6519;

    // 0x140e84650: mov rdx, r14
    rdx = v6691;

    // 0x140e84657: mov r15, r14
    r15 = v6691;

    // 0x140e84664: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4879;

    // 0x140e84668: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4907;

    // 0x140e8466c: add rcx, rdx
    rcx = t123;

    // 0x140e84672: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4942;

    // 0x140e846a7: mov r11, rdx
    r11 = v6798;

    // 0x140e846b8: mov r10, r13
    r10 = v6682;

    // 0x140e846c2: mov rdx, r10
    rdx = v6829;

    // 0x140e846c9: mov rbx, r10
    rbx = v6829;

    // 0x140e846e4: add rdi, r8
    rdi = v6625;

    // 0x140e846e7: mov rax, rbx
    rax = v6873;

    // 0x140e846ea: sub rax, rdi
    rax = v6899;

    // 0x140e846fe: add rsi, rdi
    rsi = v6891;

    // 0x140e84701: mov rax, qword ptr [rbp - 0x38]
    rax = v2900;

    // 0x140e84705: and al, r12b
    rax = t124;

    // 0x140e84712: sub r9, rsi
    r9 = v6940;

    // 0x140e8472a: sub r10, rsi
    r10 = v6967;

    // 0x140e8472d: sub r10, r9
    r10 = v6969;

    // 0x140e8473a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3126;

    // 0x140e8473e: mov r8, r12
    r8 = v6987;

    // 0x140e84741: xor r8, r13
    r8 = t125;

    // 0x140e84744: imul r8, r13
    r8 = t126;

    // 0x140e84748: mov rdx, r8
    rdx = v6998;

    // 0x140e8474b: shr rdx, 0x3c
    rdx = t127;

    // 0x140e8474f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2807;

    // 0x140e8475a: mov r15, r8
    r15 = v6998;

    // 0x140e8475f: shr r15, cl
    r15 = t128;

    // 0x140e84762: mov ecx, edx
    rcx = t129;

    // 0x140e84764: shr r15, cl
    r15 = t130;

    // 0x140e84767: xor r15, r8
    r15 = t131;

    // 0x140e84774: mov r11, r12
    r11 = v6987;

    // 0x140e84777: xor r11, r8
    r11 = t132;

    // 0x140e8477a: imul r11, r8
    r11 = t133;

    // 0x140e8477e: mov rdx, r11
    rdx = v7069;

    // 0x140e84781: shr rdx, 0x3c
    rdx = t134;

    // 0x140e84785: mov rbx, r11
    rbx = v7069;

    // 0x140e8478a: shr rbx, cl
    rbx = t135;

    // 0x140e8478d: mov ecx, edx
    rcx = t136;

    // 0x140e8478f: shr rbx, cl
    rbx = t137;

    // 0x140e84792: imul r15, r13
    r15 = t138;

    // 0x140e84796: xor rbx, r11
    rbx = t139;

    // 0x140e84799: imul rbx, r8
    rbx = t140;

    // 0x140e8479d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2872;

    // 0x140e847b5: xor rbx, r15
    rbx = t141;

    // 0x140e847c8: sete r13b
    r13 = t142;

    // 0x140e847d6: mov rbx, r12
    rbx = v6987;

    // 0x140e847d9: xor rbx, r11
    rbx = t143;

    // 0x140e847dc: imul rbx, r11
    rbx = t144;

    // 0x140e847e0: mov rdx, rbx
    rdx = v7183;

    // 0x140e847e3: shr rdx, 0x3c
    rdx = t145;

    // 0x140e847e7: mov r14, rbx
    r14 = v7183;

    // 0x140e847ec: shr r14, cl
    r14 = t146;

    // 0x140e847ef: mov ecx, edx
    rcx = t147;

    // 0x140e847f1: shr r14, cl
    r14 = t148;

    // 0x140e847f4: xor r14, rbx
    r14 = t149;

    // 0x140e847f7: imul r14, r11
    r14 = t150;

    // 0x140e847fb: xor r14, r15
    r14 = t151;

    // 0x140e8480b: sete dil
    rdi = t152;

    // 0x140e8481d: mov r14, r12
    r14 = v6987;

    // 0x140e84820: xor r14, r11
    r14 = t153;

    // 0x140e84823: imul r14, r11
    r14 = t154;

    // 0x140e84827: mov rdx, r14
    rdx = v7262;

    // 0x140e8482a: shr rdx, 0x3c
    rdx = t155;

    // 0x140e8482e: mov rbx, r14
    rbx = v7262;

    // 0x140e84833: shr rbx, cl
    rbx = t156;

    // 0x140e84836: mov ecx, edx
    rcx = t157;

    // 0x140e84838: shr rbx, cl
    rbx = t158;

    // 0x140e8483b: xor rbx, r14
    rbx = t159;

    // 0x140e8483e: imul rbx, r11
    rbx = t160;

    // 0x140e84842: mov r11d, r13d
    r11 = t161;

    // 0x140e84845: and r11b, dil
    r11 = t162;

    // 0x140e84848: and r11b, r8b
    r11 = t163;

    // 0x140e8484b: xor rbx, r15
    rbx = t164;

    // 0x140e8485e: sete r14b
    r14 = t165;

    // 0x140e8486c: mov rcx, r12
    rcx = v6987;

    // 0x140e8486f: xor rcx, rbx
    rcx = t166;

    // 0x140e84872: imul rcx, rbx
    rcx = t167;

    // 0x140e84876: mov rdx, rcx
    rdx = v7361;

    // 0x140e84879: shr rdx, 0x3c
    rdx = t168;

    // 0x140e8487d: mov r12, rcx
    r12 = v7361;

    // 0x140e84880: mov rdi, rcx
    rdi = v7361;

    // 0x140e84885: shr r12, cl
    r12 = t169;

    // 0x140e84888: mov ecx, edx
    rcx = t170;

    // 0x140e8488a: shr r12, cl
    r12 = t171;

    // 0x140e8488d: xor r12, rdi
    r12 = t172;

    // 0x140e84890: imul r12, rbx
    r12 = t173;

    // 0x140e84894: xor r12, r15
    r12 = t174;

    // 0x140e8489b: mov rax, r12
    rax = v7408;

    // 0x140e8489e: sub rax, rsi
    rax = v7426;

    // 0x140e848a1: sub rax, r9
    rax = v7428;

    // 0x140e848a4: sub rax, r10
    rax = v7436;

    // 0x140e848b1: add rcx, rax
    rcx = t175;

    // 0x140e848b4: add rsi, qword ptr [rbp - 0xc8]
    rsi = v3074;

    // 0x140e848bb: add rsi, r9
    rsi = v7462;

    // 0x140e848be: add rsi, r10
    rsi = v7470;

    // 0x140e848e0: add rax, rcx
    rax = v7488;

    // 0x140e848f1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3191;

    // 0x140e848f8: mov rdx, r10
    rdx = v7541;

    // 0x140e848fb: and rdx, rcx
    rdx = t176;

    // 0x140e848fe: add rdx, rdx
    rdx = t177;

    // 0x140e84901: lea rax, [r10 + rcx]
    rax = t178;

    // 0x140e84905: mov r9, r10
    r9 = v7541;

    // 0x140e84908: mov rsi, rax
    rsi = v7560;

    // 0x140e8490b: sub rax, rdx
    rax = t179;

    // 0x140e84918: and rsi, rdx
    rsi = t180;

    // 0x140e8491b: and rax, rdx
    rax = t181;

    // 0x140e8491e: mov rdx, r10
    rdx = v7541;

    // 0x140e84921: shr rdx, 0x24
    rdx = t182;

    // 0x140e84925: shr r9, 0x23
    r9 = t183;

    // 0x140e84929: and r9d, 0x8e2608e
    r9 = t184;

    // 0x140e84935: seta bl
    rbx = t185;

    // 0x140e84938: or ebx, r9d
    rbx = t186;

    // 0x140e8493e: adc edx, 0
    rdx = t187;

    // 0x140e84941: sub edx, ebx
    rdx = t188;

    // 0x140e84943: add edx, 0xc713047
    rdx = t189;

    // 0x140e84949: shl rdx, 0x24
    rdx = t190;

    // 0x140e8494d: or rdx, rax
    rdx = t191;

    // 0x140e8495a: imul rax, rdx
    rax = t192;

    // 0x140e8495e: mov r12, qword ptr [rbp - 0x168]
    r12 = v3243;

    // 0x140e84965: sub rax, r12
    rax = t193;

    // 0x140e84968: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6650;

    // 0x140e8496c: or rcx, qword ptr [rbp - 0x18]
    rcx = v6798;

    // 0x140e84978: add rax, r12
    rax = v7694;

    // 0x140e84985: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3087;

    // 0x140e8498c: imul rcx, rdx
    rcx = t194;

    // 0x140e84990: sub rdx, rax
    rdx = t195;

    // 0x140e84993: mov r9, qword ptr [rbp - 0x40]
    r9 = v6950;

    // 0x140e8499b: sub rcx, rax
    rcx = t196;

    // 0x140e8499e: sub rcx, rdx
    rcx = v7758;

    // 0x140e849a1: add rdx, rax
    rdx = v7728;

    // 0x140e849a4: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7129;

    // 0x140e849ab: or r15, r8
    r15 = v7782;

    // 0x140e849b2: add rdx, rcx
    rdx = v7774;

    // 0x140e849c6: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3113;

    // 0x140e849cd: sub rcx, rdi
    rcx = v7818;

    // 0x140e849d5: mov r11, qword ptr [rbp - 0x178]
    r11 = v3100;

    // 0x140e849dc: sbb r11, rsi
    r11 = v7830;

    // 0x140e849df: mov rax, qword ptr [rbp - 0x38]
    rax = v2900;

    // 0x140e849e6: or rax, r8
    rax = v7782;

    // 0x140e849e9: mov rdx, rax
    rdx = v7849;

    // 0x140e849ec: and r14b, byte ptr [rbp - 1]
    r14 = t197;

    // 0x140e849fb: or r13, rdx
    r13 = v7856;

    // 0x140e849fe: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6774;

    // 0x140e84a0c: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x140e84a12: mov bl, byte ptr [rbp - 0x90]
    rbx = t198;

    // 0x140e84a2b: or rbx, r13
    rbx = v7933;

    // 0x140e84a2e: mov rax, rbx
    rax = v7935;

    // 0x140e84a34: mov rcx, r11
    rcx = v7832;

    // 0x140e84a3b: add rdx, rcx
    rdx = v7951;

    // 0x140e84a3e: add rax, rdi
    rax = v7816;

    // 0x140e84a56: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5094;

    // 0x140e84a5e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5220;

    // 0x140e84a69: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5342;

    // 0x140e84a74: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5455;

    // 0x140e84a83: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5577;

    // 0x140e84a8e: mov rax, qword ptr [rbp - 0x58]
    rax = v3139;

    // 0x140e84a99: add rcx, rax
    rcx = v8034;

    // 0x140e84aa0: mov rax, qword ptr [rbp - 0x128]
    rax = v5699;

    // 0x140e84aab: mov rax, qword ptr [rbp - 0x120]
    rax = v5834;

    // 0x140e84ab6: mov rax, qword ptr [rbp - 0x98]
    rax = v3152;

    // 0x140e84abd: sub rcx, rax
    rcx = t199;

    // 0x140e84ac4: add rcx, rax
    rcx = v8075;

    // 0x140e84ad8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3178;

    // 0x140e84adf: sub rdx, rcx
    rdx = v8112;

    // 0x140e84ae7: mov rax, qword ptr [rbp - 0xa8]
    rax = v3165;

    // 0x140e84aee: sbb rax, rsi
    rax = v8124;

    // 0x140e84af9: mov rdi, rax
    rdi = v8145;

    // 0x140e84afc: mov rax, rbx
    rax = v7935;

    // 0x140e84b02: add rdx, rdi
    rdx = v8149;

    // 0x140e84b05: add rax, rcx
    rax = v8110;

    // 0x140e84b19: mov rax, qword ptr [rbp - 0x60]
    rax = v2909;

    // 0x140e84b2f: add rcx, rax
    rcx = v8204;

    // 0x140e84b36: mov rax, qword ptr [rbp - 0xb0]
    rax = v3230;

    // 0x140e84b3d: sub r14, rax
    r14 = t200;

    // 0x140e84b44: add r14, rax
    r14 = v8235;

    // 0x140e84b58: mov rax, r12
    rax = v7694;

    // 0x140e84b5b: imul r14, r12
    r14 = t201;

    // 0x140e84b63: add r14, r12
    r14 = v7694;

    // 0x140e84b66: imul r13d, eax, 0x54df6e0d
    r13 = t202;

    // 0x140e84b6d: mov rax, qword ptr [rbp - 0x50]
    rax = v3217;

    // 0x140e84b71: sub r13, rax
    r13 = v8289;

    // 0x140e84b78: add r13, rax
    r13 = v8293;

    // 0x140e84b7d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2794;

    // 0x140e84b84: sub rcx, rax
    rcx = v8317;

    // 0x140e84b87: mov r12, qword ptr [rbp - 0x20]
    r12 = v7706;

    // 0x140e84b8b: or r12, r9
    r12 = v7752;

    // 0x140e84b92: add rcx, rax
    rcx = v8315;

    // 0x140e84b95: sub r8, rcx
    r8 = v8009;

    // 0x140e84b9c: add r8, rcx
    r8 = v8340;

    // 0x140e84ba3: mov rax, qword ptr [rbp - 0x180]
    rax = v3256;

    // 0x140e84baa: sub r10, rax
    r10 = t203;

    // 0x140e84bb1: add r10, rax
    r10 = v8379;

    // 0x140e84bbb: mov rax, qword ptr [rbp - 0x68]
    rax = v3516;

    // 0x140e84bbf: sub r11, rax
    r11 = t204;

    // 0x140e84bc6: add r11, rax
    r11 = v8412;

    // 0x140e84bcd: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3191;

    // 0x140e84bd4: mov rax, qword ptr [rbp - 0x10]
    rax = v8017;

    // 0x140e84bd8: sub rax, r10
    rax = t205;

    // 0x140e84bdf: add rax, r10
    rax = v8445;

    // 0x140e84beb: mov eax, r10d
    rax = t206;

    // 0x140e84bee: and eax, ecx
    rax = t207;

    // 0x140e84bf0: add eax, eax
    rax = t208;

    // 0x140e84bf2: lea esi, [r10 + rcx]
    rsi = t209;

    // 0x140e84bfc: and esi, r8d
    rsi = t210;

    // 0x140e84bff: neg eax
    rax = t211;

    // 0x140e84c01: lea r11d, [r10 + rax]
    r11 = t212;

    // 0x140e84c05: add r11d, 0x17db8
    r11 = t213;

    // 0x140e84c0c: and r11d, r8d
    r11 = t214;

    // 0x140e84c0f: mov rax, r10
    rax = v8445;

    // 0x140e84c12: shr rax, 0x17
    rax = t215;

    // 0x140e84c16: mov rdi, r10
    rdi = v8445;

    // 0x140e84c19: shr rdi, 0x16
    rdi = t216;

    // 0x140e84c1d: and edi, 0x6f1594
    rdi = t217;

    // 0x140e84c27: setb dl
    rdx = t218;

    // 0x140e84c2f: seta bl
    rbx = t219;

    // 0x140e84c32: add eax, edx
    rax = t220;

    // 0x140e84c39: lea r9d, [rax + rcx]
    r9 = t221;

    // 0x140e84c3d: mov esi, r9d
    rsi = t221;

    // 0x140e84c40: and esi, r8d
    rsi = t222;

    // 0x140e84c43: sub r9d, edi
    r9 = t223;

    // 0x140e84c46: sub r9d, ebx
    r9 = t224;

    // 0x140e84c49: and r8d, r9d
    r8 = t225;

    // 0x140e84c4c: shl r9, 0x17
    r9 = t226;

    // 0x140e84c50: or r11, r9
    r11 = t227;

    // 0x140e84c53: mov r9, r10
    r9 = v8445;

    // 0x140e84c56: shr r9, 0x2e
    r9 = t228;

    // 0x140e84c5a: shr r10, 0x2d
    r10 = t229;

    // 0x140e84c5e: and r10d, 0xd0ae
    r10 = t230;

    // 0x140e84c6c: sete cl
    rcx = t231;

    // 0x140e84c6f: and ecx, edx
    rcx = t232;

    // 0x140e84c7a: setb al
    rax = t233;

    // 0x140e84c7d: or eax, ecx
    rax = t234;

    // 0x140e84c7f: or edi, ebx
    rdi = t235;

    // 0x140e84c81: neg edi
    rdi = t236;

    // 0x140e84c8b: sete cl
    rcx = t237;

    // 0x140e84c8e: and ecx, ebx
    rcx = t238;

    // 0x140e84c95: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6247;

    // 0x140e84ca7: mov rbx, qword ptr [rbp - 0x160]
    rbx = v2673;

    // 0x140e84cae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7520;

    // 0x140e84cb5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7795;

    // 0x140e84cc0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7982;

    // 0x140e84ccb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7963;

    // 0x140e84cd3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8048;

    // 0x140e84cdb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8089;

    // 0x140e84ce6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8185;

    // 0x140e84cf1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8166;

    // 0x140e84cfc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8461;

    // 0x140e84d07: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8216;

    // 0x140e84d19: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8249;

    // 0x140e84d2e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8360;

    // 0x140e84d39: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8393;

    // 0x140e84d47: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8426;

    // 0x140e84d52: seta dl
    rdx = t239;

    // 0x140e84d55: or edx, ecx
    rdx = t240;

    // 0x140e84d57: or edx, r10d
    rdx = t241;

    // 0x140e84d5a: add eax, r9d
    rax = t242;

    // 0x140e84d5d: sub eax, edx
    rax = t243;

    // 0x140e84d69: and rcx, r11
    rcx = t244;

    // 0x140e84d6c: add eax, 0x6857
    rax = t245;

    // 0x140e84d71: shl rax, 0x2e
    rax = t246;

    // 0x140e84d75: or rcx, rax
    rcx = t247;

    // 0x140e84d78: or r12, r15
    r12 = v7784;

    // 0x140e84d7b: mov rax, qword ptr [rbp - 0x188]
    rax = v3271;

    // 0x140e84d82: sub rax, rcx
    rax = t248;

    // 0x140e84d89: add rax, rcx
    rax = v9072;

    // 0x140e84d9d: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3297;

    // 0x140e84da4: sub rdx, rcx
    rdx = v9123;

    // 0x140e84dac: mov r8, qword ptr [rbp - 0x198]
    r8 = v3284;

    // 0x140e84db3: sbb r8, rsi
    r8 = v9135;

    // 0x140e84db6: mov rax, qword ptr [rbp - 0x38]
    rax = v7935;

    // 0x140e84dc1: add rdx, r8
    rdx = v9147;

    // 0x140e84dc4: add rax, rcx
    rax = v9121;

    // 0x140e84de2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3074;

    // 0x140e84dec: mov r9, qword ptr [rbp - 0x40]
    r9 = v6950;

    // 0x140e84df4: sub rdi, rax
    rdi = v8803;

    // 0x140e84e0e: add rdx, rax
    rdx = v9238;

    // 0x140e84e15: add rdx, rcx
    rdx = v9240;

    // 0x140e84e40: add rax, rsi
    rax = v9204;

    // 0x140e84e64: add rcx, rdx
    rcx = v9322;

    // 0x140e84e78: add rax, qword ptr [rbp - 0x70]
    rax = t249;

    // 0x140e84e84: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3204;

    // 0x140e84e8b: mov rdx, rsi
    rdx = v9204;

    // 0x140e84e9e: add rcx, rax
    rcx = v9381;

    // 0x140e84eb2: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6426;

    // 0x140e84ed5: add rdx, rcx
    rdx = v9422;

    // 0x140e84edd: sub rcx, rdx
    rcx = v9418;

    // 0x140e84eea: add rsi, rcx
    rsi = v9444;

    // 0x140e84ef1: sub rcx, rsi
    rcx = v9436;

    // 0x140e84efe: add rdi, rcx
    rdi = v9466;

    // 0x140e84f05: add rax, r8
    rax = v9367;

    // 0x140e84f08: add rax, rdx
    rax = v9480;

    // 0x140e84f0b: add rax, rsi
    rax = v9488;

    // 0x140e84f0e: add rax, rdi
    rax = v9496;

    // 0x140e84f22: mov r12, rbx
    r12 = v8805;

    // 0x140e84f2c: pop rbp
    rbp = v2057;

    // 0x1404069c7: mov rsp, r12
    rsp = v9530;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8820;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8859;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8872;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8911;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8307;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8948;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8280;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8972;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8985;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8998;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9100;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v9558;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v9614;

    // 0x140023674: imul r9, r8
    r9 = t250;

    // 0x140023678: mov r10, r9
    r10 = v9674;

    // 0x14002367b: shr r10, 0x20
    r10 = t251;

    // 0x14002367f: mov rcx, r9
    rcx = v9674;

    // 0x140023682: shr rcx, 0x3c
    rcx = t252;

    // 0x140023686: shr r10, cl
    r10 = t253;

    // 0x140023689: xor r10, r9
    r10 = t254;

    // 0x14002368c: imul r10, r8
    r10 = t255;

    // 0x140023690: xor r10, rdx
    r10 = t256;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t257;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t258;

    // 0x1400236b7: xor rcx, rdx
    rcx = t259;

    // 0x1400236ba: xor rcx, rax
    rcx = t260;

    // 0x1400236c7: imul rax, r10
    rax = t261;

    // 0x1400236d2: sub rdx, rax
    rdx = t262;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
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
    *(uint8_t*)0x7fff001fee97 = t277;
    *(uint8_t*)0x7fff001fee96 = t278;
    *(uint8_t*)0x7fff001fee95 = t279;
    *(uint8_t*)0x7fff001fee94 = t280;
    *(uint8_t*)0x7fff001fee93 = t281;
    *(uint8_t*)0x7fff001fee92 = t282;
    *(uint8_t*)0x7fff001fee91 = t283;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001fef2f = t298;
    *(uint8_t*)0x7fff001fef2e = t299;
    *(uint8_t*)0x7fff001fef2d = t300;
    *(uint8_t*)0x7fff001fef2c = t301;
    *(uint8_t*)0x7fff001fef2b = t302;
    *(uint8_t*)0x7fff001fef2a = t303;
    *(uint8_t*)0x7fff001fef29 = t304;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t312;
    *(uint8_t*)0x7fff001fef46 = t313;
    *(uint8_t*)0x7fff001fef45 = t314;
    *(uint8_t*)0x7fff001fef44 = t315;
    *(uint8_t*)0x7fff001fef43 = t316;
    *(uint8_t*)0x7fff001fef42 = t317;
    *(uint8_t*)0x7fff001fef41 = t318;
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
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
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
    *(uint8_t*)0x7fff001fef97 = t326;
    *(uint8_t*)0x7fff001fef96 = t327;
    *(uint8_t*)0x7fff001fef95 = t328;
    *(uint8_t*)0x7fff001fef94 = t329;
    *(uint8_t*)0x7fff001fef93 = t330;
    *(uint8_t*)0x7fff001fef92 = t331;
    *(uint8_t*)0x7fff001fef91 = t332;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t333;
    *(uint8_t*)0x7fff001fef9e = t334;
    *(uint8_t*)0x7fff001fef9d = t335;
    *(uint8_t*)0x7fff001fef9c = t336;
    *(uint8_t*)0x7fff001fef9b = t337;
    *(uint8_t*)0x7fff001fef9a = t338;
    *(uint8_t*)0x7fff001fef99 = t339;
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
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403c5aca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426f8112: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426f8123: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e83ad6: push rbp
    *(uint8_t*)0x7fff001fee37 = t319;
    *(uint8_t*)0x7fff001fee36 = t320;
    *(uint8_t*)0x7fff001fee35 = t321;
    *(uint8_t*)0x7fff001fee34 = t322;
    *(uint8_t*)0x7fff001fee33 = t323;
    *(uint8_t*)0x7fff001fee32 = t324;
    *(uint8_t*)0x7fff001fee31 = t325;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e83af1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t347;
    *(uint8_t*)0x7fff001fed7e = t348;
    *(uint8_t*)0x7fff001fed7d = t349;
    *(uint8_t*)0x7fff001fed7c = t350;
    *(uint8_t*)0x7fff001fed7b = t351;
    *(uint8_t*)0x7fff001fed7a = t352;
    *(uint8_t*)0x7fff001fed79 = t353;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x140e83b0c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8b8c1277c1a5dac;

    // 0x140e83b12: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x140e83b20: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8b8c1277c1a5dab;

    // 0x140e83b38: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc4baef1ff6ceed12;

    // 0x140e83b41: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2872;

    // 0x140e83b52: mov r11d, esi
    *(bytes<0>*)<sym> = t354;

    // 0x140e83b55: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t355;

    // 0x140e83b97: mov eax, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x140e83bdf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x46;
    *(uint8_t*)0x7fff001fed6e = 0xec;
    *(uint8_t*)0x7fff001fed6d = 0xae;
    *(uint8_t*)0x7fff001fed6c = 0xee;
    *(uint8_t*)0x7fff001fed6b = 0x20;
    *(uint8_t*)0x7fff001fed6a = 0xdd;
    *(uint8_t*)0x7fff001fed69 = 0x27;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x140e83beb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t357;
    *(uint8_t*)0x7fff001fedae = t358;
    *(uint8_t*)0x7fff001fedad = t359;
    *(uint8_t*)0x7fff001fedac = t360;
    *(uint8_t*)0x7fff001fedab = t361;
    *(uint8_t*)0x7fff001fedaa = t362;
    *(uint8_t*)0x7fff001feda9 = t363;
    *(uint64_t*)0x7fff001feda8 = v3087;

    // 0x140e83bf7: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3100;

    // 0x140e83c03: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3113;

    // 0x140e83c0f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v3126;

    // 0x140e83c18: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3139;

    // 0x140e83c21: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t371;
    *(uint8_t*)0x7fff001fed9e = t372;
    *(uint8_t*)0x7fff001fed9d = t373;
    *(uint8_t*)0x7fff001fed9c = t374;
    *(uint8_t*)0x7fff001fed9b = t375;
    *(uint8_t*)0x7fff001fed9a = t376;
    *(uint8_t*)0x7fff001fed99 = t377;
    *(uint64_t*)0x7fff001fed98 = v3152;

    // 0x140e83c2d: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3165;

    // 0x140e83c39: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3178;

    // 0x140e83c48: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t378;
    *(uint8_t*)0x7fff001fed76 = t379;
    *(uint8_t*)0x7fff001fed75 = t380;
    *(uint8_t*)0x7fff001fed74 = t381;
    *(uint8_t*)0x7fff001fed73 = t382;
    *(uint8_t*)0x7fff001fed72 = t383;
    *(uint8_t*)0x7fff001fed71 = t384;
    *(uint64_t*)0x7fff001fed70 = v3191;

    // 0x140e83c57: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3204;

    // 0x140e83c66: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3217;

    // 0x140e83c72: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v3230;

    // 0x140e83c81: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t392;
    *(uint8_t*)0x7fff001fecce = t393;
    *(uint8_t*)0x7fff001feccd = t394;
    *(uint8_t*)0x7fff001feccc = t395;
    *(uint8_t*)0x7fff001feccb = t396;
    *(uint8_t*)0x7fff001fecca = t397;
    *(uint8_t*)0x7fff001fecc9 = t398;
    *(uint64_t*)0x7fff001fecc8 = v3243;

    // 0x140e83c90: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t399;
    *(uint8_t*)0x7fff001fecb6 = t400;
    *(uint8_t*)0x7fff001fecb5 = t401;
    *(uint8_t*)0x7fff001fecb4 = t402;
    *(uint8_t*)0x7fff001fecb3 = t403;
    *(uint8_t*)0x7fff001fecb2 = t404;
    *(uint8_t*)0x7fff001fecb1 = t405;
    *(uint64_t*)0x7fff001fecb0 = v3256;

    // 0x140e83ca7: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t406;
    *(uint8_t*)0x7fff001fecae = t407;
    *(uint8_t*)0x7fff001fecad = t408;
    *(uint8_t*)0x7fff001fecac = t409;
    *(uint8_t*)0x7fff001fecab = t410;
    *(uint8_t*)0x7fff001fecaa = t411;
    *(uint8_t*)0x7fff001feca9 = t412;
    *(uint64_t*)0x7fff001feca8 = v3271;

    // 0x140e83cb6: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3284;

    // 0x140e83cc5: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3297;

    // 0x140e83cf8: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x6f;
    *(uint8_t*)0x7fff001fee0e = 0xa7;
    *(uint8_t*)0x7fff001fee0d = 0x50;
    *(uint8_t*)0x7fff001fee0c = 0xd4;
    *(uint8_t*)0x7fff001fee0b = 0xdf;
    *(uint8_t*)0x7fff001fee0a = 0x5c;
    *(uint8_t*)0x7fff001fee09 = 0x64;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x140e83d1a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2909;

    // 0x140e83da0: cmp rdi, rax
    *(bytes<0>*)<sym> = t413;

    // 0x140e83da3: mov r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83da6: adc r8d, 0
    *(bytes<0>*)<sym> = t415;

    // 0x140e83dd9: cmp rdi, 0x68
    *(bytes<0>*)<sym> = t416;

    // 0x140e83ddd: mov r10d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83de0: adc r10d, 0
    *(bytes<0>*)<sym> = t417;

    // 0x140e83e1c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t418;
    *(uint8_t*)0x7fff001fee16 = t419;
    *(uint8_t*)0x7fff001fee15 = t420;
    *(uint8_t*)0x7fff001fee14 = t421;
    *(uint8_t*)0x7fff001fee13 = t422;
    *(uint8_t*)0x7fff001fee12 = t423;
    *(uint8_t*)0x7fff001fee11 = t424;
    *(uint64_t*)0x7fff001fee10 = v3498;

    // 0x140e83e20: cmp rdi, rax
    *(bytes<0>*)<sym> = t425;

    // 0x140e83e23: mov r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83e26: adc r8d, 0
    *(bytes<0>*)<sym> = t426;

    // 0x140e83e5b: cmp rdi, rax
    *(bytes<0>*)<sym> = t427;

    // 0x140e83e5e: mov r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83e61: adc r8d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x140e83e98: cmp rdi, 0x18
    *(bytes<0>*)<sym> = t429;

    // 0x140e83e9c: mov r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83e9f: adc r8d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x140e83f01: cmp rdi, 0x28
    *(bytes<0>*)<sym> = t431;

    // 0x140e83f05: mov r8d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83f08: adc r8d, 0
    *(bytes<0>*)<sym> = t432;

    // 0x140e83f38: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3516;

    // 0x140e83f3f: cmp r9, 0x38
    *(bytes<0>*)<sym> = t440;

    // 0x140e83f43: mov r10d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83f46: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t441;
    *(uint8_t*)0x7fff001fee1e = t442;
    *(uint8_t*)0x7fff001fee1d = t443;
    *(uint8_t*)0x7fff001fee1c = t444;
    *(uint8_t*)0x7fff001fee1b = t445;
    *(uint8_t*)0x7fff001fee1a = t446;
    *(uint8_t*)0x7fff001fee19 = t447;
    *(uint64_t*)0x7fff001fee18 = v3518;

    // 0x140e83f4a: adc r10d, 0
    *(bytes<0>*)<sym> = t448;

    // 0x140e83f5f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t449;
    *(uint8_t*)0x7fff001fedfe = t450;
    *(uint8_t*)0x7fff001fedfd = t451;
    *(uint8_t*)0x7fff001fedfc = t452;
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x140e83f72: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3824;

    // 0x140e83f7a: movdqu xmmword ptr [rbx + r10], xmm3
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0xe5293d43f6df078c;

    // 0x140e83f8e: mov qword ptr [rbx + r10], rcx
    *(uint64_t*)0x7fff001fed40 = v4355;

    // 0x140e83f99: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t456;

    // 0x140e83f9d: mov edx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x140e83f9f: adc edx, 0
    *(bytes<0>*)<sym> = t457;

    // 0x140e83fe5: mov qword ptr [r9 + rdx], r10
    *(uint8_t*)0x7fff001fed47 = 0x24;
    *(uint8_t*)0x7fff001fed46 = 0xc6;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0xc5;
    *(uint64_t*)0x7fff001fed40 = v4464;

    // 0x140e84035: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x140e84051: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xe0;

    // 0x140e8406f: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e84125: cmp r15, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t458;

    // 0x140e8412d: adc eax, 0
    *(bytes<0>*)<sym> = t459;

    // 0x140e84137: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x140e8414a: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v4907;

    // 0x140e84163: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t474;
    *(uint8_t*)0x7fff001fedc6 = t475;
    *(uint8_t*)0x7fff001fedc5 = t476;
    *(uint8_t*)0x7fff001fedc4 = t477;
    *(uint8_t*)0x7fff001fedc3 = t478;
    *(uint8_t*)0x7fff001fedc2 = t479;
    *(uint8_t*)0x7fff001fedc1 = t480;
    *(uint64_t*)0x7fff001fedc0 = v4942;

    // 0x140e84173: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0xe8230b76;

    // 0x140e8418a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e841a1: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e841d0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5094;

    // 0x140e841dd: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x120;

    // 0x140e841f2: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e84205: mov qword ptr [r15 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v4832;

    // 0x140e8421a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5220;

    // 0x140e8422f: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e84246: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e84266: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5342;

    // 0x140e84276: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x130;

    // 0x140e8428b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e842a5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5455;

    // 0x140e842ba: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e842d1: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e842f1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5577;

    // 0x140e84306: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e8431d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e8433d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5699;

    // 0x140e84352: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e84369: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e84398: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5834;

    // 0x140e843a1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e843b5: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e844d9: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6247;

    // 0x140e84526: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbc8816320be74b11;

    // 0x140e84567: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6426;

    // 0x140e845e2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x4a;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0xa9;
    *(uint8_t*)0x7fff001fed2c = 0x62;
    *(uint8_t*)0x7fff001fed2b = 0xf2;
    *(uint8_t*)0x7fff001fed2a = 0x38;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v6565;

    // 0x140e84603: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x2f;
    *(uint8_t*)0x7fff001fed26 = 0xc5;
    *(uint8_t*)0x7fff001fed25 = 0x53;
    *(uint8_t*)0x7fff001fed24 = 0x12;
    *(uint8_t*)0x7fff001fed23 = 0x52;
    *(uint8_t*)0x7fff001fed22 = 0xe4;
    *(uint8_t*)0x7fff001fed21 = 0x4c;
    *(uint64_t*)0x7fff001fed20 = v6605;

    // 0x140e84628: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6650;

    // 0x140e84676: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fed43 = 0xe8;
    *(uint8_t*)0x7fff001fed42 = 0x23;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint32_t*)0x7fff001fed40 = 0xe8230b76;

    // 0x140e84693: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x67;
    *(uint8_t*)0x7fff001fed36 = 0xda;
    *(uint8_t*)0x7fff001fed35 = 0xa5;
    *(uint8_t*)0x7fff001fed34 = 0x4;
    *(uint8_t*)0x7fff001fed33 = 0x5a;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0x57;
    *(uint64_t*)0x7fff001fed30 = v6774;

    // 0x140e846aa: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6798;

    // 0x140e846e0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x5a;
    *(uint8_t*)0x7fff001fedbe = 0x97;
    *(uint8_t*)0x7fff001fedbd = 0x75;
    *(uint8_t*)0x7fff001fedbc = 0x40;
    *(uint8_t*)0x7fff001fedbb = 0x9d;
    *(uint8_t*)0x7fff001fedba = 0x95;
    *(uint8_t*)0x7fff001fedb9 = 0x50;
    *(uint64_t*)0x7fff001fedb8 = v6873;

    // 0x140e84718: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6950;

    // 0x140e84762: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x140e8478d: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x140e847aa: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7129;

    // 0x140e847c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x140e847ef: mov ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140e84808: cmp r14, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x140e8480f: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t486;
    *(uint8_t*)0x7fff001fee2f = t486;

    // 0x140e84836: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x140e84842: mov r11d, r13d
    *(bytes<0>*)<sym> = t488;

    // 0x140e8485b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x140e84888: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x140e84897: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t491;
    *(uint8_t*)0x7fff001fedc6 = t492;
    *(uint8_t*)0x7fff001fedc5 = t493;
    *(uint8_t*)0x7fff001fedc4 = t494;
    *(uint8_t*)0x7fff001fedc3 = t495;
    *(uint8_t*)0x7fff001fedc2 = t496;
    *(uint8_t*)0x7fff001fedc1 = t497;
    *(uint64_t*)0x7fff001fedc0 = v7408;

    // 0x140e848d9: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7498;

    // 0x140e848e3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xb6;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0x7c;
    *(uint8_t*)0x7fff001fedec = 0x27;
    *(uint8_t*)0x7fff001fedeb = 0x21;
    *(uint8_t*)0x7fff001fedea = 0x9e;
    *(uint8_t*)0x7fff001fede9 = 0x82;
    *(uint64_t*)0x7fff001fede8 = v7520;

    // 0x140e84929: and r9d, 0x8e2608e
    *(bytes<0>*)<sym> = t498;

    // 0x140e84932: cmp rax, rsi
    *(bytes<0>*)<sym> = t499;

    // 0x140e84938: or ebx, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x140e8493b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x140e8493e: adc edx, 0
    *(bytes<0>*)<sym> = t502;

    // 0x140e84941: sub edx, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x140e84943: add edx, 0xc713047
    *(bytes<0>*)<sym> = t504;

    // 0x140e84970: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7706;

    // 0x140e849b5: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t505;
    *(uint8_t*)0x7fff001fedae = t506;
    *(uint8_t*)0x7fff001fedad = t507;
    *(uint8_t*)0x7fff001fedac = t508;
    *(uint8_t*)0x7fff001fedab = t509;
    *(uint8_t*)0x7fff001fedaa = t510;
    *(uint8_t*)0x7fff001feda9 = t511;
    *(uint64_t*)0x7fff001feda8 = v7795;

    // 0x140e84a41: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7963;

    // 0x140e84a48: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7982;

    // 0x140e84a7f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8017;

    // 0x140e84a9c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v8048;

    // 0x140e84ac7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t512;
    *(uint8_t*)0x7fff001fed9e = t513;
    *(uint8_t*)0x7fff001fed9d = t514;
    *(uint8_t*)0x7fff001fed9c = t515;
    *(uint8_t*)0x7fff001fed9b = t516;
    *(uint8_t*)0x7fff001fed9a = t517;
    *(uint8_t*)0x7fff001fed99 = t518;
    *(uint64_t*)0x7fff001fed98 = v8089;

    // 0x140e84af1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7935;

    // 0x140e84b08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8166;

    // 0x140e84b12: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8185;

    // 0x140e84b32: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v8216;

    // 0x140e84b47: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t519;
    *(uint8_t*)0x7fff001fed86 = t520;
    *(uint8_t*)0x7fff001fed85 = t521;
    *(uint8_t*)0x7fff001fed84 = t522;
    *(uint8_t*)0x7fff001fed83 = t523;
    *(uint8_t*)0x7fff001fed82 = t524;
    *(uint8_t*)0x7fff001fed81 = t525;
    *(uint64_t*)0x7fff001fed80 = v8249;

    // 0x140e84b66: imul r13d, eax, 0x54df6e0d
    *(bytes<0>*)<sym> = t526;

    // 0x140e84b9f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8360;

    // 0x140e84bb4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t527;
    *(uint8_t*)0x7fff001fed7e = t528;
    *(uint8_t*)0x7fff001fed7d = t529;
    *(uint8_t*)0x7fff001fed7c = t530;
    *(uint8_t*)0x7fff001fed7b = t531;
    *(uint8_t*)0x7fff001fed7a = t532;
    *(uint8_t*)0x7fff001fed79 = t533;
    *(uint64_t*)0x7fff001fed78 = v8393;

    // 0x140e84bc9: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t534;
    *(uint8_t*)0x7fff001fedce = t535;
    *(uint8_t*)0x7fff001fedcd = t536;
    *(uint8_t*)0x7fff001fedcc = t537;
    *(uint8_t*)0x7fff001fedcb = t538;
    *(uint8_t*)0x7fff001fedca = t539;
    *(uint8_t*)0x7fff001fedc9 = t540;
    *(uint64_t*)0x7fff001fedc8 = v8426;

    // 0x140e84be2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t541;
    *(uint8_t*)0x7fff001fee26 = t542;
    *(uint8_t*)0x7fff001fee25 = t543;
    *(uint8_t*)0x7fff001fee24 = t544;
    *(uint8_t*)0x7fff001fee23 = t545;
    *(uint8_t*)0x7fff001fee22 = t546;
    *(uint8_t*)0x7fff001fee21 = t547;
    *(uint64_t*)0x7fff001fee20 = v8461;

    // 0x140e84beb: mov eax, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x140e84bee: and eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x140e84bf0: add eax, eax
    *(bytes<0>*)<sym> = t550;

    // 0x140e84bf2: lea esi, [r10 + rcx]
    *(bytes<0>*)<sym> = t551;

    // 0x140e84bfc: and esi, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x140e84bff: neg eax
    *(bytes<0>*)<sym> = t553;

    // 0x140e84c01: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t554;

    // 0x140e84c05: add r11d, 0x17db8
    *(bytes<0>*)<sym> = t555;

    // 0x140e84c0c: and r11d, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140e84c1d: and edi, 0x6f1594
    *(bytes<0>*)<sym> = t557;

    // 0x140e84c25: cmp esi, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x140e84c2c: cmp r11d, esi
    *(bytes<0>*)<sym> = t559;

    // 0x140e84c32: add eax, edx
    *(bytes<0>*)<sym> = t560;

    // 0x140e84c39: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x140e84c40: and esi, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x140e84c43: sub r9d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x140e84c46: sub r9d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x140e84c49: and r8d, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x140e84c5e: and r10d, 0xd0ae
    *(bytes<0>*)<sym> = t566;

    // 0x140e84c67: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t567;

    // 0x140e84c6f: and ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x140e84c78: cmp esi, edx
    *(bytes<0>*)<sym> = t569;

    // 0x140e84c7d: or eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140e84c7f: or edi, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x140e84c81: neg edi
    *(bytes<0>*)<sym> = t572;

    // 0x140e84c85: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t573;

    // 0x140e84c8e: and ecx, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x140e84c92: cmp r8d, esi
    *(bytes<0>*)<sym> = t575;

    // 0x140e84cb2: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0x7c;
    *(uint8_t*)0x7fff001fee44 = 0x27;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0x82;
    *(uint64_t*)0x7fff001fee40 = v8807;

    // 0x140e84cbc: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v8820;

    // 0x140e84cc7: mov qword ptr [rbx + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8833;

    // 0x140e84ccf: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8846;

    // 0x140e84cd7: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8859;

    // 0x140e84ce2: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t583;
    *(uint8_t*)0x7fff001fee96 = t584;
    *(uint8_t*)0x7fff001fee95 = t585;
    *(uint8_t*)0x7fff001fee94 = t586;
    *(uint8_t*)0x7fff001fee93 = t587;
    *(uint8_t*)0x7fff001fee92 = t588;
    *(uint8_t*)0x7fff001fee91 = t589;
    *(uint64_t*)0x7fff001fee90 = v8872;

    // 0x140e84ced: mov qword ptr [rbx + 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8885;

    // 0x140e84cf8: mov qword ptr [rbx + 0x58], rsi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8898;

    // 0x140e84d00: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t590;
    *(uint8_t*)0x7fff001feece = t591;
    *(uint8_t*)0x7fff001feecd = t592;
    *(uint8_t*)0x7fff001feecc = t593;
    *(uint8_t*)0x7fff001feecb = t594;
    *(uint8_t*)0x7fff001feeca = t595;
    *(uint8_t*)0x7fff001feec9 = t596;
    *(uint64_t*)0x7fff001feec8 = v8911;

    // 0x140e84d0b: mov qword ptr [rbx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8924;

    // 0x140e84d12: mov qword ptr [rbx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8307;

    // 0x140e84d20: mov qword ptr [rbx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t597;
    *(uint8_t*)0x7fff001fef3e = t598;
    *(uint8_t*)0x7fff001fef3d = t599;
    *(uint8_t*)0x7fff001fef3c = t600;
    *(uint8_t*)0x7fff001fef3b = t601;
    *(uint8_t*)0x7fff001fef3a = t602;
    *(uint8_t*)0x7fff001fef39 = t603;
    *(uint64_t*)0x7fff001fef38 = v8948;

    // 0x140e84d27: mov qword ptr [rbx + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t604;
    *(uint8_t*)0x7fff001fef46 = t605;
    *(uint8_t*)0x7fff001fef45 = t606;
    *(uint8_t*)0x7fff001fef44 = t607;
    *(uint8_t*)0x7fff001fef43 = t608;
    *(uint8_t*)0x7fff001fef42 = t609;
    *(uint8_t*)0x7fff001fef41 = t610;
    *(uint64_t*)0x7fff001fef40 = v8280;

    // 0x140e84d32: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8972;

    // 0x140e84d40: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v8985;

    // 0x140e84d4b: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t618;
    *(uint8_t*)0x7fff001fef9e = t619;
    *(uint8_t*)0x7fff001fef9d = t620;
    *(uint8_t*)0x7fff001fef9c = t621;
    *(uint8_t*)0x7fff001fef9b = t622;
    *(uint8_t*)0x7fff001fef9a = t623;
    *(uint8_t*)0x7fff001fef99 = t624;
    *(uint64_t*)0x7fff001fef98 = v8998;

    // 0x140e84d55: or edx, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x140e84d57: or edx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x140e84d5a: add eax, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x140e84d5d: sub eax, edx
    *(bytes<0>*)<sym> = t628;

    // 0x140e84d6c: add eax, 0x6857
    *(bytes<0>*)<sym> = t629;

    // 0x140e84d8c: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v9100;

    // 0x140e84dca: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9172;

    // 0x140e84dd1: mov qword ptr [rbx + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9164;

    // 0x140e84e18: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x59;
    *(uint8_t*)0x7fff001fefde = 0x50;
    *(uint8_t*)0x7fff001fefdd = 0x2;
    *(uint8_t*)0x7fff001fefdc = 0xf8;
    *(uint8_t*)0x7fff001fefdb = 0xda;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v9252;

    // 0x140e84e67: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xf8;
    *(uint8_t*)0x7fff001fefe6 = 0xfe;
    *(uint8_t*)0x7fff001fefe5 = 0x46;
    *(uint8_t*)0x7fff001fefe4 = 0x30;
    *(uint8_t*)0x7fff001fefe3 = 0x4f;
    *(uint8_t*)0x7fff001fefe2 = 0xdd;
    *(uint8_t*)0x7fff001fefe1 = 0x92;
    *(uint64_t*)0x7fff001fefe0 = v9334;

    // 0x140e84ea1: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9389;

    // 0x1404069ca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1404069cf;

    // 0x1404069d7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1404069db;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t637;
    *(uint8_t*)0x7fff001feff6 = t638;
    *(uint8_t*)0x7fff001feff5 = t639;
    *(uint8_t*)0x7fff001feff4 = t640;
    *(uint8_t*)0x7fff001feff3 = t641;
    *(uint8_t*)0x7fff001feff2 = t642;
    *(uint8_t*)0x7fff001feff1 = t643;
    *(uint64_t*)0x7fff001feff0 = v9578;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t644;
    *(uint8_t*)0x7fff001fefee = t645;
    *(uint8_t*)0x7fff001fefed = t646;
    *(uint8_t*)0x7fff001fefec = t647;
    *(uint8_t*)0x7fff001fefeb = t648;
    *(uint8_t*)0x7fff001fefea = t649;
    *(uint8_t*)0x7fff001fefe9 = t650;
    *(uint64_t*)0x7fff001fefe8 = v9608;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0xec898f3d6ea828f4: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t651;
    *(uint8_t*)0x4a49786a8406144 = t651;

    // 0xec898f3d6ea828f6: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t652;
    *(uint8_t*)0x4a49786a8406144 = t652;

    // 0xec898f3d6ea828f8: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t653;
    *(uint8_t*)0x4a49786a8406144 = t653;

    // 0xec898f3d6ea828fa: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t654;
    *(uint8_t*)0x4a49786a8406144 = t654;

    // 0xec898f3d6ea828fc: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t655;
    *(uint8_t*)0x4a49786a8406144 = t655;

    // 0xec898f3d6ea828fe: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t656;
    *(uint8_t*)0x4a49786a8406144 = t656;

    // 0xec898f3d6ea82900: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t657;
    *(uint8_t*)0x4a49786a8406144 = t657;

    // 0xec898f3d6ea82902: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t658;
    *(uint8_t*)0x4a49786a8406144 = t658;

    // 0xec898f3d6ea82904: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t659;
    *(uint8_t*)0x4a49786a8406144 = t659;

    // 0xec898f3d6ea82906: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t660;
    *(uint8_t*)0x4a49786a8406144 = t660;

    // 0xec898f3d6ea82908: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t661;
    *(uint8_t*)0x4a49786a8406144 = t661;

    // 0xec898f3d6ea8290a: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t662;
    *(uint8_t*)0x4a49786a8406144 = t662;

    // 0xec898f3d6ea8290c: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t663;
    *(uint8_t*)0x4a49786a8406144 = t663;

    // 0xec898f3d6ea8290e: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t664;
    *(uint8_t*)0x4a49786a8406144 = t664;

    // 0xec898f3d6ea82910: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t665;
    *(uint8_t*)0x4a49786a8406144 = t665;

    // 0xec898f3d6ea82912: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t666;
    *(uint8_t*)0x4a49786a8406144 = t666;

    // 0xec898f3d6ea82914: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t667;
    *(uint8_t*)0x4a49786a8406144 = t667;

    // 0xec898f3d6ea82916: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t668;
    *(uint8_t*)0x4a49786a8406144 = t668;

    // 0xec898f3d6ea82918: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t669;
    *(uint8_t*)0x4a49786a8406144 = t669;

    // 0xec898f3d6ea8291a: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t670;
    *(uint8_t*)0x4a49786a8406144 = t670;

    // 0xec898f3d6ea8291c: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t671;
    *(uint8_t*)0x4a49786a8406144 = t671;

    // 0xec898f3d6ea8291e: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t672;
    *(uint8_t*)0x4a49786a8406144 = t672;

    // 0xec898f3d6ea82920: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t673;
    *(uint8_t*)0x4a49786a8406144 = t673;

    // 0xec898f3d6ea82922: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t674;
    *(uint8_t*)0x4a49786a8406144 = t674;

    // 0xec898f3d6ea82924: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t675;
    *(uint8_t*)0x4a49786a8406144 = t675;

    // 0xec898f3d6ea82926: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t676;
    *(uint8_t*)0x4a49786a8406144 = t676;

    // 0xec898f3d6ea82928: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t677;
    *(uint8_t*)0x4a49786a8406144 = t677;

    // 0xec898f3d6ea8292a: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t678;
    *(uint8_t*)0x4a49786a8406144 = t678;

    // 0xec898f3d6ea8292c: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t679;
    *(uint8_t*)0x4a49786a8406144 = t679;

    // 0xec898f3d6ea8292e: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t680;
    *(uint8_t*)0x4a49786a8406144 = t680;

    // 0xec898f3d6ea82930: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t681;
    *(uint8_t*)0x4a49786a8406144 = t681;

    // 0xec898f3d6ea82932: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t682;
    *(uint8_t*)0x4a49786a8406144 = t682;

    // 0xec898f3d6ea82934: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t683;
    *(uint8_t*)0x4a49786a8406144 = t683;

    // 0xec898f3d6ea82936: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t684;
    *(uint8_t*)0x4a49786a8406144 = t684;

    // 0xec898f3d6ea82938: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t685;
    *(uint8_t*)0x4a49786a8406144 = t685;

    // 0xec898f3d6ea8293a: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t686;
    *(uint8_t*)0x4a49786a8406144 = t686;

    // 0xec898f3d6ea8293c: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t687;
    *(uint8_t*)0x4a49786a8406144 = t687;

    // 0xec898f3d6ea8293e: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t688;
    *(uint8_t*)0x4a49786a8406144 = t688;

    // 0xec898f3d6ea82940: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t689;
    *(uint8_t*)0x4a49786a8406144 = t689;

    // 0xec898f3d6ea82942: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t690;
    *(uint8_t*)0x4a49786a8406144 = t690;

    // 0xec898f3d6ea82944: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t691;
    *(uint8_t*)0x4a49786a8406144 = t691;

    // 0xec898f3d6ea82946: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t692;
    *(uint8_t*)0x4a49786a8406144 = t692;

    // 0xec898f3d6ea82948: add byte ptr [rax], al
    *(uint8_t*)0x4a49786a8406144 = t693;
    *(uint8_t*)0x4a49786a8406144 = t693;
```
