# Devirtualized pseudocode — chain driver_14047ee30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ee30` |
| seed | `0x52d8b210d66c4816` |
| insns_emulated | `3695` |
| expected_insns | `1020` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0b8359e0e82be3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6448 |
| stmts after lifting | 2258 |
| constant-only writes before fold | 1162 |
| constant-only writes after fold  | 1162 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xc0b8359e0e82a9d2
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc0b8359e0e82be3e
```

## CSE common sub-expressions

```
    t1 = (v3313 ^ v3311)
    t2 = (v3315 * v3311)
    t3 = (v3326 >> 0x3c)
    t4 = (v3335 >> 0x20)
    t5 = (v3337 >> (zext<64>(extract<7:0>(v3328)) & 0x3f))
    t6 = (v3344 ^ v3322)
    t7 = (v3351 * v3311)
    t8 = (v3366 ^ v3364)
    t9 = (v3370 * v3364)
   t10 = (v3381 >> 0x3c)
   t11 = (v3390 >> 0x20)
   t12 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t13 = (v3399 ^ v3377)
   t14 = (v3406 * v3364)
   t15 = (v3413 ^ v3362)
   t16 = (v3468 ^ v3461)
   t17 = concat(0x1d91199396d92e, ((v3475 == 1) ? 0x1 : 0x0))
   t18 = (v3496 ^ v3494)
   t19 = (v3509 * v3494)
   t20 = (v3520 >> 0x3c)
   t21 = (v3529 >> 0x20)
   t22 = (v3531 >> (zext<64>(extract<7:0>(v3522)) & 0x3f))
   t23 = (v3538 ^ v3516)
   t24 = (v3545 * v3494)
   t25 = (v3552 ^ v3362)
   t26 = (v3574 ^ v3556)
   t27 = concat(0x0, ((v3581 == 1) ? 0x1 : 0x0))
   t28 = (v3602 ^ v3600)
   t29 = (v3604 * v3600)
   t30 = (v3615 >> 0x3c)
   t31 = (v3624 >> 0x20)
   t32 = (v3626 >> (zext<64>(extract<7:0>(v3617)) & 0x3f))
   t33 = (v3633 ^ v3611)
   t34 = (v3640 * v3600)
   t35 = (v3647 ^ v3362)
   t36 = (v3658 ^ v3651)
   t37 = concat(extract<63:8>(v3362), ((v3665 == 1) ? 0x1 : 0x0))
   t38 = (v3688 ^ v3686)
   t39 = (v3690 * v3686)
   t40 = (v3701 >> 0x3c)
   t41 = (v3710 >> 0x20)
   t42 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t43 = (v3719 ^ v3697)
   t44 = (v3726 * v3686)
   t45 = (v3739 ^ v3737)
   t46 = (v3741 * v3737)
   t47 = (v3752 >> 0x3c)
   t48 = (v3761 >> 0x20)
   t49 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t50 = (v3770 ^ v3748)
   t51 = (v3777 * v3737)
   t52 = concat(0x0, (((v3581 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, ((((v3581 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)) & ((v3665 == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v3805)
   t55 = zext<?>(v3808)
   t56 = (v3733 ^ v3788)
   t57 = concat(0x725c7555162e95, ((v3857 == 1) ? 0x1 : 0x0))
   t58 = (v3867 ^ v3865)
   t59 = (v3880 * v3865)
   t60 = (v3891 >> 0x3c)
   t61 = (v3900 >> 0x20)
   t62 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t63 = (v3909 ^ v3887)
   t64 = (v3916 * v3865)
   t65 = (v3923 ^ v3847)
   t66 = concat(0x0, ((v3960 == 1) ? 0x1 : 0x0))
   t67 = (v3684 ^ v3977)
   t68 = (v3979 * v3977)
   t69 = (v3990 >> 0x3c)
   t70 = (v3999 >> 0x20)
   t71 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t72 = (v4008 ^ v3986)
   t73 = (v4015 * v3977)
   t74 = concat(0x725c7555162e95, (((v3857 == 1) ? 0x1 : 0x0) & ((v3960 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x725c7555162e95, ((((v3857 == 1) ? 0x1 : 0x0) & ((v3960 == 1) ? 0x1 : 0x0)) & 0x1))
   t76 = (v4022 ^ v3847)
   t77 = concat(0x0, ((v4057 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4071)
   t79 = zext<?>(v4074)
   t80 = (v3816 | v4095)
   t81 = (v4108 | v4126)
   t82 = (v4177 | v4082)
   t83 = (v4179 | v4139)
   t84 = (v4204 * v4186)
   t85 = (v4210 + v4206)
   t86 = (v4212 * v2057)
   t87 = (v4235 + v2403)
   t88 = (v5937 ^ v5933)
   t89 = (v5939 * v5933)
   t90 = (v5950 >> 0x3c)
   t91 = (v5959 >> 0x20)
   t92 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t93 = (v5968 ^ v5946)
   t94 = (v5975 * v5933)
   t95 = (v5982 ^ v3362)
   t96 = (v6004 - v5911)
   t97 = (v6006 - v5929)
   t98 = (v6022 + v6014)
   t99 = (v6034 ^ v6032)
  t100 = (v6036 * v6032)
  t101 = (v6047 >> 0x3c)
  t102 = (v6056 >> 0x20)
  t103 = (v6058 >> (zext<64>(extract<7:0>(v6049)) & 0x3f))
  t104 = (v6065 ^ v6043)
  t105 = (v6072 * v6032)
  t106 = (v6079 ^ v3847)
  t107 = (v6024 * v3809)
  t108 = (v5929 + v6101)
  t109 = (v6105 + v5911)
  t110 = (v6115 - v5911)
  t111 = (v6117 - v5929)
  t112 = (v6125 - v6101)
  t113 = (v6141 - v6107)
  t114 = (v6133 - v6153)
  t115 = (v6165 + v6157)
  t116 = (v6107 + v4256)
  t117 = (v6175 + v6153)
  t118 = (v6191 + v6183)
  t119 = (v6167 * v6201)
  t120 = (v6193 + v6203)
  t121 = (v6275 - v6267)
  t122 = (v6277 * v4108)
  t123 = (v6291 * v6293)
  t124 = (v6293 - v6267)
  t125 = (v6295 - v6267)
  t126 = (v6267 + v6289)
  t127 = (v6299 - v6289)
  t128 = (v6307 - v6289)
  t129 = (v6315 + v6339)
  t130 = (v6331 - v6339)
  t131 = (v6351 * v6201)
  t132 = (v6359 + v6343)
  t133 = (v6380 - v6373)
  t134 = (v6390 + v6382)
  t135 = concat(extract<63:8>(v6382), 0x1)
  t136 = concat(extract<63:8>(v6382), 0x0)
  t137 = (v6458 | v4139)
  t138 = (v6465 * v6392)
  t139 = (v6478 + v6472)
  t140 = zext<?>(v6498)
  t141 = zext<?>(v6501)
  t142 = zext<?>(v6509)
  t143 = zext<?>(v6512)
  t144 = zext<?>(v6520)
  t145 = zext<?>(v6529)
  t146 = zext<?>(v6532)
  t147 = zext<?>(v6540)
  t148 = zext<?>(v6549)
  t149 = zext<?>(v6552)
  t150 = zext<?>(v6561)
  t151 = (v5935 >> 0x1b)
  t152 = zext<?>(v6576)
  t153 = zext<?>(v6579)
  t154 = (v6587 >> 0x1a)
  t155 = zext<?>(v6596)
  t156 = concat(0x0, (((~(v6613) & ~(v6617)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6629)
  t158 = zext<?>(v6655)
  t159 = zext<?>(v6664)
  t160 = (v6665 << 0x1b)
  t161 = (v6562 | v6675)
  t162 = zext<?>(v6689)
  t163 = zext<?>(v6697)
  t164 = (v6705 >> 0x36)
  t165 = (v6714 >> 0x35)
  t166 = zext<?>(v6723)
  t167 = zext<?>(v6738)
  t168 = concat(0x0, ((v6745 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6749)
  t170 = concat(0x0, (((~(v6766) & ~(v6770)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6774)
  t172 = zext<?>(v6782)
  t173 = concat(extract<63:16>(v6707), (extract<15:0>(v6707) + zext<?>(v6793)))
  t174 = zext<?>(v6807)
  t175 = (v6816 & v6682)
  t176 = zext<?>(v6825)
  t177 = (v6826 << 0x36)
  t178 = (v6818 | v6834)
  t179 = (v6848 | v3470)
  t180 = (v6857 * v6841)
  t181 = (v6863 | v6865)
  t182 = concat(extract<63:8>(v6690), 0x0)
  t183 = (v6850 | v3576)
  t184 = concat(extract<63:8>(v6892), ((v6888 == 0) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6892), (((v6888 == 0) ? 0x1 : 0x0) & 0x7c))
  t186 = zext<?>(v6944)
  t187 = (v6945 | v6867)
  t188 = (v6954 * v6841)
  t189 = (v6956 + v6496)
  t190 = (v6960 * v6947)
  t191 = (v6968 + v6859)
  t192 = (v7043 * v7051)
  t193 = -(v7053)
  t194 = (v7075 + v7065)
  t195 = (v7077 + v7065)
  t196 = (v7057 + v7097)
  t197 = (v7089 - v7097)
  t198 = (v7111 * v6201)
  t199 = (v7119 + v7103)
  t200 = (v6947 * v4237)
  t201 = (v7159 + v7155)
  t202 = (v7180 & v6496)
  t203 = (v7182 + v7182)
  t204 = (v6496 + v7197)
  t205 = (v7199 - v7189)
  t206 = (v7201 & v7211)
  t207 = (v7220 >> 0x26)
  t208 = (v6496 >> 0x25)
  t209 = zext<?>(v7236)
  t210 = zext<?>(v7252)
  t211 = (v7203 & v7211)
  t212 = zext<?>(v7276)
  t213 = zext<?>(v7285)
  t214 = (v7286 << 0x26)
  t215 = (v7294 | v7261)
  t216 = (v7308 - v7301)
  t217 = (v7310 * v4186)
  t218 = (v7318 + v7301)
  t219 = zext<?>(v7383)
  t220 = concat(extract<63:8>(v7384), (((v4057 == 1) ? 0x1 : 0x0) & ((v3857 == 1) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v7384), ((((v4057 == 1) ? 0x1 : 0x0) & ((v3857 == 1) ? 0x1 : 0x0)) & 0x1))
  t222 = zext<?>(v7403)
  t223 = zext<?>(v7408)
  t224 = concat(0x0, ((v3665 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((v3665 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((((v3665 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)) & ((v3581 == 1) ? 0x1 : 0x0)))
  t227 = zext<?>(v7444)
  t228 = zext<?>(v7447)
  t229 = zext<?>(v7466)
  t230 = concat(extract<63:8>(v6690), 0x1)
  t231 = (v7467 | v7508)
  t232 = (v7522 * v7356)
  t233 = extract<127:64>((zext<?>(v7522) * 0xac99a7a26e308c04))
  t234 = (v7364 * v7515)
  t235 = (v7525 + v7529)
  t236 = (v7524 + v4486)
  t237 = (v7533 + zext<?>(v7543))
  t238 = (v7581 - v7301)
  t239 = (v7596 + v7588)
  t240 = (v7606 + v7301)
  t241 = (v7629 - v7610)
  t242 = (v7635 + v7620)
  t243 = (v7651 - v7610)
  t244 = (v7653 * v7051)
  t245 = (v7643 - v7661)
  t246 = (v7673 + v7665)
  t247 = (v7631 - v7610)
  t248 = (v7610 + v7661)
  t249 = (v7683 - v7661)
  t250 = (v7691 + v7707)
  t251 = (v7699 - v7707)
  t252 = (v7727 + v7719)
  t253 = (v7729 * v6201)
  t254 = (v7737 + v7711)
  t255 = (v7760 + v5986)
  t256 = (v7762 * v3809)
  t257 = (v7774 - v7770)
  t258 = (v7784 + v7776)
  t259 = (v7770 + v4256)
  t260 = (v7802 + v7794)
  t261 = (v7786 * v6201)
  t262 = (v7804 + v7812)
  t263 = (v7895 * v7051)
  t264 = (v7885 - v7903)
  t265 = (v7915 + v7907)
  t266 = (v7907 - v7925)
  t267 = (v7937 + v7929)
  t268 = (v7939 * v6201)
  t269 = (v7967 + v7903)
  t270 = (v7975 + v7925)
  t271 = (v7983 + v7947)
  t272 = (v7999 + v7991)
  t273 = (v8001 + v6207)
  t274 = zext<?>(v8097)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v3470)
  t360 = extract<55:48>(v3470)
  t361 = extract<47:40>(v3470)
  t362 = extract<39:32>(v3470)
  t363 = extract<31:24>(v3470)
  t364 = extract<23:16>(v3470)
  t365 = extract<15:8>(v3470)
  t366 = extract<63:56>(v3368)
  t367 = extract<55:48>(v3368)
  t368 = extract<47:40>(v3368)
  t369 = extract<39:32>(v3368)
  t370 = extract<31:24>(v3368)
  t371 = extract<23:16>(v3368)
  t372 = extract<15:8>(v3368)
  t373 = extract<63:56>(v3362)
  t374 = extract<55:48>(v3362)
  t375 = extract<47:40>(v3362)
  t376 = extract<39:32>(v3362)
  t377 = extract<31:24>(v3362)
  t378 = extract<23:16>(v3362)
  t379 = extract<15:8>(v3362)
  t380 = extract<63:56>(v3576)
  t381 = extract<55:48>(v3576)
  t382 = extract<47:40>(v3576)
  t383 = extract<39:32>(v3576)
  t384 = extract<31:24>(v3576)
  t385 = extract<23:16>(v3576)
  t386 = extract<15:8>(v3576)
  t387 = ((v3581 == 1) ? 0x1 : 0x0)
  t388 = extract<63:56>(v3660)
  t389 = extract<55:48>(v3660)
  t390 = extract<47:40>(v3660)
  t391 = extract<39:32>(v3660)
  t392 = extract<31:24>(v3660)
  t393 = extract<23:16>(v3660)
  t394 = extract<15:8>(v3660)
  t395 = ((v3665 == 1) ? 0x1 : 0x0)
  t396 = ((((v3581 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)) & ((v3665 == 1) ? 0x1 : 0x0))
  t397 = zext<?>(v3804)
  t398 = (v3805 & 0x1)
  t399 = extract<63:56>(v3809)
  t400 = extract<55:48>(v3809)
  t401 = extract<47:40>(v3809)
  t402 = extract<39:32>(v3809)
  t403 = extract<31:24>(v3808)
  t404 = extract<23:16>(v3808)
  t405 = extract<15:8>(v3808)
  t406 = (v3840 - v3849)
  t407 = ((v3857 == 1) ? 0x1 : 0x0)
  t408 = extract<63:56>(v3684)
  t409 = extract<55:48>(v3684)
  t410 = extract<47:40>(v3684)
  t411 = extract<39:32>(v3684)
  t412 = extract<31:24>(v3684)
  t413 = extract<23:16>(v3684)
  t414 = extract<15:8>(v3684)
  t415 = extract<63:56>(v3847)
  t416 = extract<55:48>(v3847)
  t417 = extract<47:40>(v3847)
  t418 = extract<39:32>(v3847)
  t419 = extract<31:24>(v3847)
  t420 = extract<23:16>(v3847)
  t421 = extract<15:8>(v3847)
  t422 = (v3927 - v3945)
  t423 = (v4042 - v4049)
  t424 = ((v4057 == 1) ? 0x1 : 0x0)
  t425 = extract<31:0>(v4061)
  t426 = ((((v3857 == 1) ? 0x1 : 0x0) & ((v3960 == 1) ? 0x1 : 0x0)) & 0x1)
  t427 = zext<?>(v4070)
  t428 = (v4071 & extract<31:0>(v4061))
  t429 = extract<63:56>(v4075)
  t430 = extract<55:48>(v4075)
  t431 = extract<47:40>(v4075)
  t432 = extract<39:32>(v4075)
  t433 = extract<31:24>(v4074)
  t434 = extract<23:16>(v4074)
  t435 = extract<15:8>(v4074)
  t436 = extract<63:56>(v4108)
  t437 = extract<55:48>(v4108)
  t438 = extract<47:40>(v4108)
  t439 = extract<39:32>(v4108)
  t440 = extract<31:24>(v4108)
  t441 = extract<23:16>(v4108)
  t442 = extract<15:8>(v4108)
  t443 = extract<63:56>(v4139)
  t444 = extract<55:48>(v4139)
  t445 = extract<47:40>(v4139)
  t446 = extract<39:32>(v4139)
  t447 = extract<31:24>(v4139)
  t448 = extract<23:16>(v4139)
  t449 = extract<15:8>(v4139)
  t450 = extract<63:56>(v4186)
  t451 = extract<55:48>(v4186)
  t452 = extract<47:40>(v4186)
  t453 = extract<39:32>(v4186)
  t454 = extract<31:24>(v4186)
  t455 = extract<23:16>(v4186)
  t456 = extract<15:8>(v4186)
  t457 = extract<63:56>(v4220)
  t458 = extract<55:48>(v4220)
  t459 = extract<47:40>(v4220)
  t460 = extract<39:32>(v4220)
  t461 = extract<31:24>(v4220)
  t462 = extract<23:16>(v4220)
  t463 = extract<15:8>(v4220)
  t464 = extract<63:56>(v4237)
  t465 = extract<55:48>(v4237)
  t466 = extract<47:40>(v4237)
  t467 = extract<39:32>(v4237)
  t468 = extract<31:24>(v4237)
  t469 = extract<23:16>(v4237)
  t470 = extract<15:8>(v4237)
  t471 = extract<63:56>(v4269)
  t472 = extract<55:48>(v4269)
  t473 = extract<47:40>(v4269)
  t474 = extract<39:32>(v4269)
  t475 = extract<31:24>(v4269)
  t476 = extract<23:16>(v4269)
  t477 = extract<15:8>(v4269)
  t478 = extract<63:56>(v4282)
  t479 = extract<55:48>(v4282)
  t480 = extract<47:40>(v4282)
  t481 = extract<39:32>(v4282)
  t482 = extract<31:24>(v4282)
  t483 = extract<23:16>(v4282)
  t484 = extract<15:8>(v4282)
  t485 = extract<63:56>(v4310)
  t486 = extract<55:48>(v4310)
  t487 = extract<47:40>(v4310)
  t488 = extract<39:32>(v4310)
  t489 = extract<31:24>(v4310)
  t490 = extract<23:16>(v4310)
  t491 = extract<15:8>(v4310)
  t492 = extract<63:56>(v4349)
  t493 = extract<55:48>(v4349)
  t494 = extract<47:40>(v4349)
  t495 = extract<39:32>(v4349)
  t496 = extract<31:24>(v4349)
  t497 = extract<23:16>(v4349)
  t498 = extract<15:8>(v4349)
  t499 = extract<63:56>(v5986)
  t500 = extract<55:48>(v5986)
  t501 = extract<47:40>(v5986)
  t502 = extract<39:32>(v5986)
  t503 = extract<31:24>(v5986)
  t504 = extract<23:16>(v5986)
  t505 = extract<15:8>(v5986)
  t506 = extract<63:56>(v6083)
  t507 = extract<55:48>(v6083)
  t508 = extract<47:40>(v6083)
  t509 = extract<39:32>(v6083)
  t510 = extract<31:24>(v6083)
  t511 = extract<23:16>(v6083)
  t512 = extract<15:8>(v6083)
  t513 = extract<63:56>(v6207)
  t514 = extract<55:48>(v6207)
  t515 = extract<47:40>(v6207)
  t516 = extract<39:32>(v6207)
  t517 = extract<31:24>(v6207)
  t518 = extract<23:16>(v6207)
  t519 = extract<15:8>(v6207)
  t520 = extract<31:0>(v6496)
  t521 = (v6498 & 0x7ffffff)
  t522 = (v6509 & 0x3995a2e)
  t523 = (v6512 + v6512)
  t524 = extract<31:0>((0x7995a2e + v5935))
  t525 = (v6529 & 0x7ffffff)
  t526 = -(v6520)
  t527 = extract<31:0>((v5935 + v6541))
  t528 = (v6549 + 0x7995a2e)
  t529 = (v6552 & 0x7ffffff)
  t530 = extract<31:0>(v6569)
  t531 = (v6576 & 0x7ffffff)
  t532 = (extract<31:0>(v6589) & 0xbc7d1b)
  t533 = (v6561 - v6532)
  t534 = (v6532 - v6501)
  t535 = ((extract<31:0>(v6569) + 0x45e3e8d) + zext<?>(v6623))
  t536 = (v6629 - v6596)
  t537 = (v6655 - extract<31:0>(v6619))
  t538 = (v6664 & 0x7ffffff)
  t539 = (v6629 & 0x7ffffff)
  t540 = (extract<31:0>(v6716) & 0x267)
  t541 = (v6596 + extract<31:0>(v6619))
  t542 = (extract<31:0>(v6747) & extract<31:0>(v6619))
  t543 = (v6689 - v6697)
  t544 = (extract<31:0>(v6772) | v6749)
  t545 = (v6774 + v6723)
  t546 = (v6697 - v6579)
  t547 = (extract<31:0>(v6799) - v6782)
  t548 = (v6807 + 0x133)
  t549 = extract<63:56>(v6892)
  t550 = extract<55:48>(v6892)
  t551 = extract<47:40>(v6892)
  t552 = extract<39:32>(v6892)
  t553 = extract<31:24>(v6892)
  t554 = extract<23:16>(v6892)
  t555 = extract<15:8>(v6892)
  t556 = extract<63:56>(v6363)
  t557 = extract<55:48>(v6363)
  t558 = extract<47:40>(v6363)
  t559 = extract<39:32>(v6363)
  t560 = extract<31:24>(v6363)
  t561 = extract<23:16>(v6363)
  t562 = extract<15:8>(v6363)
  t563 = extract<63:56>(v6486)
  t564 = extract<55:48>(v6486)
  t565 = extract<47:40>(v6486)
  t566 = extract<39:32>(v6486)
  t567 = extract<31:24>(v6486)
  t568 = extract<23:16>(v6486)
  t569 = extract<15:8>(v6486)
  t570 = (((v6888 == 0) ? 0x1 : 0x0) & 0x7c)
  t571 = zext<?>(v6943)
  t572 = extract<63:56>(v6972)
  t573 = extract<55:48>(v6972)
  t574 = extract<47:40>(v6972)
  t575 = extract<39:32>(v6972)
  t576 = extract<31:24>(v6972)
  t577 = extract<23:16>(v6972)
  t578 = extract<15:8>(v6972)
  t579 = extract<63:56>(v7123)
  t580 = extract<55:48>(v7123)
  t581 = extract<47:40>(v7123)
  t582 = extract<39:32>(v7123)
  t583 = extract<31:24>(v7123)
  t584 = extract<23:16>(v7123)
  t585 = extract<15:8>(v7123)
  t586 = extract<63:56>(v7142)
  t587 = extract<55:48>(v7142)
  t588 = extract<47:40>(v7142)
  t589 = extract<39:32>(v7142)
  t590 = extract<31:24>(v7142)
  t591 = extract<23:16>(v7142)
  t592 = extract<15:8>(v7142)
  t593 = extract<63:56>(v7161)
  t594 = extract<55:48>(v7161)
  t595 = extract<47:40>(v7161)
  t596 = extract<39:32>(v7161)
  t597 = extract<31:24>(v7161)
  t598 = extract<23:16>(v7161)
  t599 = extract<15:8>(v7161)
  t600 = (extract<31:0>(v7229) & 0x1a36207)
  t601 = (v7213 - v7197)
  t602 = (extract<31:0>(v7222) + zext<?>(v7246))
  t603 = (v7213 - v7261)
  t604 = (v7252 - (v7236 + zext<?>(v7270)))
  t605 = (v7276 + 0x2d1b103)
  t606 = extract<63:56>(v7330)
  t607 = extract<55:48>(v7330)
  t608 = extract<47:40>(v7330)
  t609 = extract<39:32>(v7330)
  t610 = extract<31:24>(v7330)
  t611 = extract<23:16>(v7330)
  t612 = extract<15:8>(v7330)
  t613 = ((((v4057 == 1) ? 0x1 : 0x0) & ((v3857 == 1) ? 0x1 : 0x0)) & 0x1)
  t614 = zext<?>(v7402)
  t615 = (extract<31:0>(v7406) & v7403)
  t616 = ((((v3665 == 1) ? 0x1 : 0x0) & ((v3475 == 1) ? 0x1 : 0x0)) & ((v3581 == 1) ? 0x1 : 0x0))
  t617 = zext<?>(v7443)
  t618 = (v7444 & 0x1)
  t619 = (v7447 | 0x1)
  t620 = extract<63:56>(v7549)
  t621 = extract<55:48>(v7549)
  t622 = extract<47:40>(v7549)
  t623 = extract<39:32>(v7549)
  t624 = extract<31:24>(v7549)
  t625 = extract<23:16>(v7549)
  t626 = extract<15:8>(v7549)
  t627 = extract<63:56>(v7541)
  t628 = extract<55:48>(v7541)
  t629 = extract<47:40>(v7541)
  t630 = extract<39:32>(v7541)
  t631 = extract<31:24>(v7541)
  t632 = extract<23:16>(v7541)
  t633 = extract<15:8>(v7541)
  t634 = extract<63:56>(v7741)
  t635 = extract<55:48>(v7741)
  t636 = extract<47:40>(v7741)
  t637 = extract<39:32>(v7741)
  t638 = extract<31:24>(v7741)
  t639 = extract<23:16>(v7741)
  t640 = extract<15:8>(v7741)
  t641 = extract<63:56>(v7816)
  t642 = extract<55:48>(v7816)
  t643 = extract<47:40>(v7816)
  t644 = extract<39:32>(v7816)
  t645 = extract<31:24>(v7816)
  t646 = extract<23:16>(v7816)
  t647 = extract<15:8>(v7816)
  t648 = concat(v7558, v7559, v7560, v7561, v7562, v7563, v7564, v7565, v7569, v7570, v7571, v7572, v7573, v7574, v7575, v7576)
  t649 = extract<7:0>(v8075)
  t650 = (0x2 * extract<7:0>(v8075))
  t651 = (0x3 * extract<7:0>(v8075))
  t652 = (0x4 * extract<7:0>(v8075))
  t653 = (0x5 * extract<7:0>(v8075))
  t654 = (0x6 * extract<7:0>(v8075))
  t655 = (0x7 * extract<7:0>(v8075))
  t656 = (0x8 * extract<7:0>(v8075))
  t657 = (0x9 * extract<7:0>(v8075))
  t658 = (0xa * extract<7:0>(v8075))
  t659 = (0xb * extract<7:0>(v8075))
  t660 = (0xc * extract<7:0>(v8075))
  t661 = (0xd * extract<7:0>(v8075))
  t662 = (0xe * extract<7:0>(v8075))
  t663 = (0xf * extract<7:0>(v8075))
  t664 = (0x10 * extract<7:0>(v8075))
  t665 = (0x11 * extract<7:0>(v8075))
  t666 = (0x12 * extract<7:0>(v8075))
  t667 = (0x13 * extract<7:0>(v8075))
  t668 = (0x14 * extract<7:0>(v8075))
  t669 = (0x15 * extract<7:0>(v8075))
  t670 = (0x16 * extract<7:0>(v8075))
  t671 = (0x17 * extract<7:0>(v8075))
  t672 = (0x18 * extract<7:0>(v8075))
  t673 = (0x19 * extract<7:0>(v8075))
  t674 = (0x1a * extract<7:0>(v8075))
  t675 = (0x1b * extract<7:0>(v8075))
  t676 = (0x1c * extract<7:0>(v8075))
  t677 = (0x1d * extract<7:0>(v8075))
  t678 = (0x1e * extract<7:0>(v8075))
  t679 = (0x1f * extract<7:0>(v8075))
  t680 = (0x20 * extract<7:0>(v8075))
  t681 = (0x21 * extract<7:0>(v8075))
  t682 = (0x22 * extract<7:0>(v8075))
  t683 = (0x23 * extract<7:0>(v8075))
  t684 = (0x24 * extract<7:0>(v8075))
  t685 = (0x25 * extract<7:0>(v8075))
  t686 = (0x26 * extract<7:0>(v8075))
  t687 = (0x27 * extract<7:0>(v8075))
  t688 = (0x28 * extract<7:0>(v8075))
  t689 = (0x29 * extract<7:0>(v8075))
  t690 = (0x2a * extract<7:0>(v8075))
  t691 = (0x2b * extract<7:0>(v8075))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e5ba2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14242d214: mov rbp, rsp
    rbp = v2770;

    // 0x14242d223: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14242d25c: mov rax, rsi
    rax = v2836;

    // 0x14242d25f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14242d289: imul rsi, rax
    rsi = v2884;

    // 0x14242d28d: mov r11, rax
    r11 = v2838;

    // 0x14242d2a9: mov rbx, rsi
    rbx = v2931;

    // 0x14242d2cc: mov rax, rdx
    rax = v2792;

    // 0x14242d2cf: mov rdi, rdx
    rdi = v2792;

    // 0x14242d2d9: mov rcx, rdi
    rcx = v2978;

    // 0x14242d2e0: mov rdx, rdi
    rdx = v2978;

    // 0x14242d2e7: shr rdx, cl
    rdx = v2993;

    // 0x14242d2fb: mov rdi, rax
    rdi = v2967;

    // 0x14242d305: mov rcx, rdi
    rcx = v3029;

    // 0x14242d30c: mov rsi, rdi
    rsi = v3029;

    // 0x14242d323: mov r10, rax
    r10 = v2967;

    // 0x14242d331: mov rcx, r10
    rcx = v3087;

    // 0x14242d338: mov rdi, r10
    rdi = v3087;

    // 0x14242d357: mov r9, rax
    r9 = v2967;

    // 0x14242d361: mov rcx, r9
    rcx = v3142;

    // 0x14242d368: mov r10, r9
    r10 = v3142;

    // 0x14242d36f: shr r10, cl
    r10 = v3157;

    // 0x14242d3d3: mov r9, rsi
    r9 = v3305;

    // 0x14242d3d6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14242d3e8: mov rdi, rax
    rdi = v3309;

    // 0x14242d3eb: xor rdi, rsi
    rdi = t1;

    // 0x14242d3ee: imul rdi, rsi
    rdi = t2;

    // 0x14242d3f2: mov rcx, rdi
    rcx = v3322;

    // 0x14242d3f5: shr rcx, 0x3c
    rcx = t3;

    // 0x14242d3f9: mov rdx, rdi
    rdx = v3322;

    // 0x14242d3fc: shr rdx, 0x20
    rdx = t4;

    // 0x14242d400: shr rdx, cl
    rdx = t5;

    // 0x14242d403: xor rdx, rdi
    rdx = t6;

    // 0x14242d406: imul rdx, rsi
    rdx = t7;

    // 0x14242d40a: mov r10, rdx
    r10 = v3358;

    // 0x14242d417: mov rdi, rax
    rdi = v3309;

    // 0x14242d41a: mov rdx, rax
    rdx = v3309;

    // 0x14242d41d: xor rdi, rsi
    rdi = t8;

    // 0x14242d420: imul rdi, rsi
    rdi = t9;

    // 0x14242d424: mov rcx, rdi
    rcx = v3377;

    // 0x14242d427: shr rcx, 0x3c
    rcx = t10;

    // 0x14242d42b: mov r8, rdi
    r8 = v3377;

    // 0x14242d42e: shr r8, 0x20
    r8 = t11;

    // 0x14242d432: shr r8, cl
    r8 = t12;

    // 0x14242d435: xor r8, rdi
    r8 = t13;

    // 0x14242d438: imul r8, rsi
    r8 = t14;

    // 0x14242d446: mov r11, rbx
    r11 = v2933;

    // 0x14242d456: xor r8, r10
    r8 = t15;

    // 0x14242d463: xor rax, r8
    rax = t16;

    // 0x14242d46d: sete sil
    rsi = t17;

    // 0x14242d47f: mov r8, rdx
    r8 = v3368;

    // 0x14242d489: xor r8, rdi
    r8 = t18;

    // 0x14242d48c: imul r8, rdi
    r8 = t19;

    // 0x14242d490: mov rcx, r8
    rcx = v3516;

    // 0x14242d493: shr rcx, 0x3c
    rcx = t20;

    // 0x14242d497: mov r9, r8
    r9 = v3516;

    // 0x14242d49a: shr r9, 0x20
    r9 = t21;

    // 0x14242d49e: shr r9, cl
    r9 = t22;

    // 0x14242d4a1: xor r9, r8
    r9 = t23;

    // 0x14242d4a4: imul r9, rdi
    r9 = t24;

    // 0x14242d4a8: xor r9, r10
    r9 = t25;

    // 0x14242d4b9: xor rax, r9
    rax = t26;

    // 0x14242d4c3: sete bl
    rbx = t27;

    // 0x14242d4d3: mov r8, rdx
    r8 = v3368;

    // 0x14242d4d6: xor r8, rdi
    r8 = t28;

    // 0x14242d4d9: imul r8, rdi
    r8 = t29;

    // 0x14242d4dd: mov rcx, r8
    rcx = v3611;

    // 0x14242d4e0: shr rcx, 0x3c
    rcx = t30;

    // 0x14242d4e4: mov r9, r8
    r9 = v3611;

    // 0x14242d4e7: shr r9, 0x20
    r9 = t31;

    // 0x14242d4eb: shr r9, cl
    r9 = t32;

    // 0x14242d4ee: xor r9, r8
    r9 = t33;

    // 0x14242d4f1: imul r9, rdi
    r9 = t34;

    // 0x14242d4f5: xor r9, r10
    r9 = t35;

    // 0x14242d502: xor rax, r9
    rax = t36;

    // 0x14242d50c: sete r10b
    r10 = t37;

    // 0x14242d514: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14242d526: mov r9, rdx
    r9 = v3684;

    // 0x14242d529: xor r9, rdi
    r9 = t38;

    // 0x14242d52c: imul r9, rdi
    r9 = t39;

    // 0x14242d530: mov rcx, r9
    rcx = v3697;

    // 0x14242d533: shr rcx, 0x3c
    rcx = t40;

    // 0x14242d537: mov r8, r9
    r8 = v3697;

    // 0x14242d53a: shr r8, 0x20
    r8 = t41;

    // 0x14242d53e: shr r8, cl
    r8 = t42;

    // 0x14242d541: xor r8, r9
    r8 = t43;

    // 0x14242d544: imul r8, rdi
    r8 = t44;

    // 0x14242d552: mov r9, rdx
    r9 = v3684;

    // 0x14242d555: xor r9, rdi
    r9 = t45;

    // 0x14242d558: imul r9, rdi
    r9 = t46;

    // 0x14242d55c: mov rcx, r9
    rcx = v3748;

    // 0x14242d55f: shr rcx, 0x3c
    rcx = t47;

    // 0x14242d563: mov rax, r9
    rax = v3748;

    // 0x14242d566: shr rax, 0x20
    rax = t48;

    // 0x14242d56a: shr rax, cl
    rax = t49;

    // 0x14242d56d: xor rax, r9
    rax = t50;

    // 0x14242d570: imul rax, rdi
    rax = t51;

    // 0x14242d574: mov r9, rax
    r9 = v3784;

    // 0x14242d577: and bl, sil
    rbx = t52;

    // 0x14242d57a: and bl, r10b
    rbx = t53;

    // 0x14242d57d: movzx eax, bl
    rax = t54;

    // 0x14242d580: and eax, r11d
    rax = t55;

    // 0x14242d583: mov r11, rax
    r11 = v3809;

    // 0x14242d590: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2952;

    // 0x14242d597: xor r8, r9
    r8 = t56;

    // 0x14242d59a: mov rax, r9
    rax = v3788;

    // 0x14242d5aa: sete dil
    rdi = t57;

    // 0x14242d5bc: mov r9, rdx
    r9 = v3684;

    // 0x14242d5c6: xor r9, r8
    r9 = t58;

    // 0x14242d5c9: imul r9, r8
    r9 = t59;

    // 0x14242d5cd: mov rcx, r9
    rcx = v3887;

    // 0x14242d5d0: shr rcx, 0x3c
    rcx = t60;

    // 0x14242d5d4: mov r10, r9
    r10 = v3887;

    // 0x14242d5d7: shr r10, 0x20
    r10 = t61;

    // 0x14242d5db: shr r10, cl
    r10 = t62;

    // 0x14242d5de: xor r10, r9
    r10 = t63;

    // 0x14242d5e1: imul r10, r8
    r10 = t64;

    // 0x14242d5e5: xor r10, rax
    r10 = t65;

    // 0x14242d5ff: sete r8b
    r8 = t66;

    // 0x14242d603: mov rbx, r8
    rbx = v3962;

    // 0x14242d617: xor rdx, r8
    rdx = t67;

    // 0x14242d61a: imul rdx, r8
    rdx = t68;

    // 0x14242d61e: mov rcx, rdx
    rcx = v3986;

    // 0x14242d621: shr rcx, 0x3c
    rcx = t69;

    // 0x14242d625: mov r10, rdx
    r10 = v3986;

    // 0x14242d628: shr r10, 0x20
    r10 = t70;

    // 0x14242d62c: shr r10, cl
    r10 = t71;

    // 0x14242d62f: xor r10, rdx
    r10 = t72;

    // 0x14242d632: imul r10, r8
    r10 = t73;

    // 0x14242d636: and dil, bl
    rdi = t74;

    // 0x14242d639: and dil, sil
    rdi = t75;

    // 0x14242d63c: mov r9, rsi
    r9 = v3831;

    // 0x14242d63f: xor r10, rax
    r10 = t76;

    // 0x14242d654: sete dl
    rdx = t77;

    // 0x14242d65a: movzx eax, dil
    rax = t78;

    // 0x14242d65e: and eax, edx
    rax = t79;

    // 0x14242d660: mov rcx, rax
    rcx = v4075;

    // 0x14242d675: or r11, rax
    r11 = t80;

    // 0x14242d687: or r11, rax
    r11 = t81;

    // 0x14242d691: mov rax, qword ptr [rbp - 0x60]
    rax = v3184;

    // 0x14242d695: or rax, qword ptr [rbp - 0x68]
    rax = v4157;

    // 0x14242d6a0: mov rdx, rax
    rdx = v4159;

    // 0x14242d6a3: or rdx, rcx
    rdx = t82;

    // 0x14242d6a6: or rdx, r11
    rdx = t83;

    // 0x14242d6ba: imul rcx, rdx
    rcx = t84;

    // 0x14242d6c8: add rax, rcx
    rax = t85;

    // 0x14242d6cb: imul rax, qword ptr [r12 + 0x120]
    rax = t86;

    // 0x14242d6e5: add rax, qword ptr [r12 + 0x150]
    rax = t87;

    // 0x14242d6f4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14242d6ff: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14242d70b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14242d714: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14242d720: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14242d728: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14242d755: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14242d786: mov r14, qword ptr [rbp - 0x30]
    r14 = v2855;

    // 0x14242d78a: mov rcx, r14
    rcx = v4386;

    // 0x14242d7b1: mov r8, qword ptr [rbp - 0x88]
    r8 = v2933;

    // 0x14242d7be: imul rsi, rcx
    rsi = v4400;

    // 0x14242d7c2: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2840;

    // 0x14242d82b: mov rsi, r14
    rsi = v4386;

    // 0x14242d83e: imul rdi, rcx
    rdi = v4572;

    // 0x14242d871: mov rsi, r14
    rsi = v4386;

    // 0x14242d884: imul rdi, rcx
    rdi = v4647;

    // 0x14242d8c5: mov r11, r15
    r11 = v2794;

    // 0x14242d8d8: mov r15, qword ptr [rbp - 0x28]
    r15 = v2896;

    // 0x14242d8dc: imul rax, r15
    rax = v4729;

    // 0x14242d8e3: mov rdx, r14
    rdx = v4386;

    // 0x14242d8e9: mov rsi, rax
    rsi = v4743;

    // 0x14242d8f9: imul rcx, r8
    rcx = v4765;

    // 0x14242d923: imul rdx, r9
    rdx = v4804;

    // 0x14242d966: mov rcx, r10
    rcx = v4308;

    // 0x14242d977: mov rax, rcx
    rax = v4911;

    // 0x14242d97d: mov rdi, rax
    rdi = v4922;

    // 0x14242d980: imul r14, r15
    r14 = v4890;

    // 0x14242d9a6: mov r8, rdx
    r8 = v4957;

    // 0x14242d9a9: mov r10, rax
    r10 = v4956;

    // 0x14242d9ac: add r10, rdi
    r10 = v4927;

    // 0x14242d9d8: mov rdx, r10
    rdx = v4965;

    // 0x14242d9df: mov rdi, r10
    rdi = v4965;

    // 0x14242da25: mov rax, r10
    rax = v4965;

    // 0x14242daa5: mov rax, rdx
    rax = v5366;

    // 0x14242dac5: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5412;

    // 0x14242dad7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4364;

    // 0x14242dade: mov rdx, rbx
    rdx = v5444;

    // 0x14242dae1: xor rdx, rax
    rdx = v5442;

    // 0x14242dae8: mov rcx, rdx
    rcx = v5455;

    // 0x14242daef: mov rsi, rdx
    rsi = v5455;

    // 0x14242db03: mov r8, rbx
    r8 = v5444;

    // 0x14242db06: xor r8, rdi
    r8 = v5484;

    // 0x14242db0d: mov rcx, r8
    rcx = v5495;

    // 0x14242db14: mov r9, r8
    r9 = v5495;

    // 0x14242db46: mov rdx, rbx
    rdx = v5444;

    // 0x14242db49: xor rdx, rax
    rdx = v5563;

    // 0x14242db50: mov rcx, rdx
    rcx = v5574;

    // 0x14242db57: mov r8, rdx
    r8 = v5574;

    // 0x14242db82: mov r8, rbx
    r8 = v5444;

    // 0x14242db85: xor r8, rax
    r8 = v5630;

    // 0x14242db8c: mov rcx, r8
    rcx = v5641;

    // 0x14242db93: mov r9, r8
    r9 = v5641;

    // 0x14242dbc6: mov r8, rbx
    r8 = v5444;

    // 0x14242dbc9: xor r8, rdx
    r8 = v5713;

    // 0x14242dbd0: mov rcx, r8
    rcx = v5724;

    // 0x14242dbd7: mov r9, r8
    r9 = v5724;

    // 0x14242dc02: mov r8, rcx
    r8 = v5785;

    // 0x14242dc13: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2967;

    // 0x14242dc1e: mov rcx, rsi
    rcx = v5816;

    // 0x14242dc25: mov rdx, rsi
    rdx = v5816;

    // 0x14242dc48: sub rcx, rdi
    rcx = v5867;

    // 0x14242dc4b: imul rcx, qword ptr [rbp - 0x60]
    rcx = v5869;

    // 0x14242dc50: add rcx, rdi
    rcx = v5877;

    // 0x14242dc68: add rax, rcx
    rax = v5881;

    // 0x14242dc78: imul rdi, qword ptr [rbp - 0xc0]
    rdi = v5921;

    // 0x14242dc8a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3368;

    // 0x14242dc91: mov rsi, r10
    rsi = v5935;

    // 0x14242dc94: xor rsi, rdx
    rsi = t88;

    // 0x14242dc97: imul rsi, rdx
    rsi = t89;

    // 0x14242dc9b: mov rcx, rsi
    rcx = v5946;

    // 0x14242dc9e: shr rcx, 0x3c
    rcx = t90;

    // 0x14242dca2: mov r8, rsi
    r8 = v5946;

    // 0x14242dca5: shr r8, 0x20
    r8 = t91;

    // 0x14242dca9: shr r8, cl
    r8 = t92;

    // 0x14242dcac: xor r8, rsi
    r8 = t93;

    // 0x14242dcaf: imul r8, rdx
    r8 = t94;

    // 0x14242dcb3: xor r8, qword ptr [rbp - 0x40]
    r8 = t95;

    // 0x14242dcbb: mov rcx, r8
    rcx = v5986;

    // 0x14242dcbe: sub rcx, rax
    rcx = t96;

    // 0x14242dcc1: sub rcx, rdi
    rcx = t97;

    // 0x14242dcce: add rdx, rcx
    rdx = t98;

    // 0x14242dcdb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3684;

    // 0x14242dce2: xor r9, rsi
    r9 = t99;

    // 0x14242dce5: imul r9, rsi
    r9 = t100;

    // 0x14242dce9: mov rcx, r9
    rcx = v6043;

    // 0x14242dcec: shr rcx, 0x3c
    rcx = t101;

    // 0x14242dcf0: mov r8, r9
    r8 = v6043;

    // 0x14242dcf3: shr r8, 0x20
    r8 = t102;

    // 0x14242dcf7: shr r8, cl
    r8 = t103;

    // 0x14242dcfa: xor r8, r9
    r8 = t104;

    // 0x14242dcfd: imul r8, rsi
    r8 = t105;

    // 0x14242dd01: xor r8, qword ptr [rbp - 0xd8]
    r8 = t106;

    // 0x14242dd0c: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t107;

    // 0x14242dd14: lea rcx, [rdi + rdx]
    rcx = t108;

    // 0x14242dd18: add rcx, rax
    rcx = t109;

    // 0x14242dd1b: mov rsi, r8
    rsi = v6083;

    // 0x14242dd1e: sub rsi, rax
    rsi = t110;

    // 0x14242dd21: sub rsi, rdi
    rsi = t111;

    // 0x14242dd24: sub rsi, rdx
    rsi = t112;

    // 0x14242dd31: sub rax, rcx
    rax = t113;

    // 0x14242dd34: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4126;

    // 0x14242dd38: imul rax, rdi
    rax = v6143;

    // 0x14242dd3c: sub rsi, rax
    rsi = t114;

    // 0x14242dd49: add rdx, rsi
    rdx = t115;

    // 0x14242dd4c: add rcx, qword ptr [rbp - 0xa8]
    rcx = t116;

    // 0x14242dd53: add rcx, rax
    rcx = t117;

    // 0x14242dd60: add rax, rcx
    rax = t118;

    // 0x14242dd63: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4075;

    // 0x14242dd6a: imul rdx, r13
    rdx = t119;

    // 0x14242dd6e: add rax, rdx
    rax = t120;

    // 0x14242dd7f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4717;

    // 0x14242dd8a: sub rax, rbx
    rax = v6237;

    // 0x14242dd9a: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6255;

    // 0x14242dda2: add rdx, rbx
    rdx = v6263;

    // 0x14242dda5: mov rax, qword ptr [rbp - 0xe8]
    rax = v4269;

    // 0x14242ddac: sub rax, rdx
    rax = t121;

    // 0x14242ddaf: imul rax, qword ptr [rbp - 0x98]
    rax = t122;

    // 0x14242ddb7: mov r9, rax
    r9 = v6285;

    // 0x14242ddc4: mov rax, qword ptr [rbp - 0xf0]
    rax = v4310;

    // 0x14242ddcb: imul rcx, rax
    rcx = t123;

    // 0x14242ddcf: sub rax, rdx
    rax = t124;

    // 0x14242ddd2: sub rcx, rdx
    rcx = t125;

    // 0x14242ddd5: add rdx, r9
    rdx = t126;

    // 0x14242ddd8: sub rax, r9
    rax = t127;

    // 0x14242dddb: sub rcx, r9
    rcx = t128;

    // 0x14242ddde: imul rax, rdi
    rax = v6323;

    // 0x14242dde2: add rdx, rax
    rdx = t129;

    // 0x14242dde5: sub rcx, rax
    rcx = t130;

    // 0x14242dde8: imul rcx, r13
    rcx = t131;

    // 0x14242ddec: add rcx, rdx
    rcx = t132;

    // 0x14242ddfc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4282;

    // 0x14242de00: sub rsi, rax
    rsi = t133;

    // 0x14242de0d: add rdx, rsi
    rdx = t134;

    // 0x14242de16: mov sil, byte ptr [rbp - 2]
    rsi = t135;

    // 0x14242de1e: or sil, dil
    rsi = t135;

    // 0x14242de21: or sil, bl
    rsi = t135;

    // 0x14242de33: and sil, bl
    rsi = t136;

    // 0x14242de3a: or rsi, r13
    rsi = v6201;

    // 0x14242de3d: or rsi, qword ptr [rbp - 0x108]
    rsi = t137;

    // 0x14242de44: imul rsi, rdx
    rsi = t138;

    // 0x14242de55: add r11, rsi
    r11 = t139;

    // 0x14242de5d: mov r8, r10
    r8 = v5935;

    // 0x14242de60: mov ebx, r8d
    rbx = t140;

    // 0x14242de63: and ebx, edi
    rbx = t141;

    // 0x14242de65: mov eax, r8d
    rax = t142;

    // 0x14242de68: and eax, 0x3995a2e
    rax = t143;

    // 0x14242de6d: add eax, eax
    rax = t144;

    // 0x14242de6f: lea r9d, [r10 + 0x7995a2e]
    r9 = t145;

    // 0x14242de76: and r9d, edi
    r9 = t146;

    // 0x14242de79: neg eax
    rax = t147;

    // 0x14242de7b: lea edx, [r10 + rax]
    rdx = t148;

    // 0x14242de7f: add edx, 0x7995a2e
    rdx = t149;

    // 0x14242de85: and edx, edi
    rdx = t150;

    // 0x14242de87: shr r10, 0x1b
    r10 = t151;

    // 0x14242de8b: mov esi, r10d
    rsi = t152;

    // 0x14242de8e: and esi, edi
    rsi = t153;

    // 0x14242de90: mov r12, r8
    r12 = v6496;

    // 0x14242de93: shr r12, 0x1a
    r12 = t154;

    // 0x14242de97: and r12d, 0xbc7d1b
    r12 = t155;

    // 0x14242dea3: seta al
    rax = t156;

    // 0x14242dea9: adc r10d, 0x45e3e8d
    r10 = t157;

    // 0x14242deba: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4832;

    // 0x14242dec5: mov r9d, r10d
    r9 = t157;

    // 0x14242dec8: sub r9d, r12d
    r9 = t158;

    // 0x14242decb: sub r9d, eax
    r9 = t159;

    // 0x14242dece: mov ebx, r9d
    rbx = t159;

    // 0x14242ded1: shl r9, 0x1b
    r9 = t160;

    // 0x14242ded5: or rdx, r9
    rdx = t161;

    // 0x14242ded8: and ebx, edi
    rbx = t162;

    // 0x14242deda: and r10d, edi
    r10 = t163;

    // 0x14242dedd: mov rdi, r8
    rdi = v6496;

    // 0x14242dee0: shr rdi, 0x36
    rdi = t164;

    // 0x14242dee4: mov r9, r8
    r9 = v6496;

    // 0x14242dee7: shr r9, 0x35
    r9 = t165;

    // 0x14242deeb: and r9d, 0x267
    r9 = t166;

    // 0x14242def5: add r12d, eax
    r12 = t167;

    // 0x14242def8: sete r14b
    r14 = t168;

    // 0x14242defc: and r14d, eax
    r14 = t169;

    // 0x14242df04: seta al
    rax = t170;

    // 0x14242df07: or eax, r14d
    rax = t171;

    // 0x14242df0a: add eax, r9d
    rax = t172;

    // 0x14242df10: adc di, 0
    rdi = t173;

    // 0x14242df14: sub edi, eax
    rdi = t174;

    // 0x14242df20: and rsi, rdx
    rsi = t175;

    // 0x14242df23: add edi, 0x133
    rdi = t176;

    // 0x14242df29: shl rdi, 0x36
    rdi = t177;

    // 0x14242df2d: or rsi, rdi
    rsi = t178;

    // 0x14242df30: mov rax, qword ptr [rbp - 0x140]
    rax = v3660;

    // 0x14242df37: or rax, qword ptr [rbp - 0x160]
    rax = t179;

    // 0x14242df48: imul rdx, rsi
    rdx = t180;

    // 0x14242df4c: mov rdi, r13
    rdi = v6201;

    // 0x14242df4f: mov r9, qword ptr [rbp - 0x80]
    r9 = v4126;

    // 0x14242df53: or rdi, r9
    rdi = t181;

    // 0x14242df56: mov bl, byte ptr [rbp - 5]
    rbx = t182;

    // 0x14242df5c: or rax, qword ptr [rbp - 0x158]
    rax = t183;

    // 0x14242df63: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x14242df67: mov rax, qword ptr [rbp - 0x18]
    rax = v6207;

    // 0x14242df79: setne al
    rax = t184;

    // 0x14242df7c: or al, bl
    rax = t184;

    // 0x14242df7e: and al, r15b
    rax = t185;

    // 0x14242df81: movzx eax, al
    rax = t186;

    // 0x14242df84: or rax, rdi
    rax = t187;

    // 0x14242df91: imul rcx, rsi
    rcx = t188;

    // 0x14242df95: add rcx, r8
    rcx = t189;

    // 0x14242df98: imul rcx, rax
    rcx = t190;

    // 0x14242df9c: add rcx, rdx
    rcx = t191;

    // 0x14242dfb1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4308;

    // 0x14242dfbc: mov r14, qword ptr [rbp - 0x90]
    r14 = v4159;

    // 0x14242dfc3: mov rsi, r14
    rsi = v6999;

    // 0x14242dfd8: add rcx, rdx
    rcx = v6995;

    // 0x14242dff7: add rdi, rdx
    rdi = v7023;

    // 0x14242e004: add rdx, rdi
    rdx = v7041;

    // 0x14242e007: mov r10, qword ptr [rbp - 0x98]
    r10 = v4108;

    // 0x14242e00e: imul rdx, r10
    rdx = t192;

    // 0x14242e012: add rcx, rdx
    rcx = v7053;

    // 0x14242e015: sub rdi, rdx
    rdi = t193;

    // 0x14242e022: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5366;

    // 0x14242e02d: add rsi, rdi
    rsi = t194;

    // 0x14242e030: add rdx, rdi
    rdx = t195;

    // 0x14242e033: imul rsi, r9
    rsi = v7081;

    // 0x14242e037: mov r15, r9
    r15 = v6865;

    // 0x14242e03a: add rcx, rsi
    rcx = t196;

    // 0x14242e03d: sub rdx, rsi
    rdx = t197;

    // 0x14242e040: imul rdx, r13
    rdx = t198;

    // 0x14242e044: add rdx, rcx
    rdx = t199;

    // 0x14242e04f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4220;

    // 0x14242e05e: imul rax, qword ptr [rbp - 0x110]
    rax = t200;

    // 0x14242e070: add rcx, rax
    rcx = t201;

    // 0x14242e085: and rcx, r8
    rcx = t202;

    // 0x14242e088: add rcx, rcx
    rcx = t203;

    // 0x14242e095: lea rax, [r8 + rdx]
    rax = t204;

    // 0x14242e099: mov rsi, rax
    rsi = v7199;

    // 0x14242e09c: sub rax, rcx
    rax = t205;

    // 0x14242e0a9: and rsi, rcx
    rsi = t206;

    // 0x14242e0ac: mov r9, r8
    r9 = v6496;

    // 0x14242e0af: shr r9, 0x26
    r9 = t207;

    // 0x14242e0b3: shr r8, 0x25
    r8 = t208;

    // 0x14242e0b7: and r8d, 0x1a36207
    r8 = t209;

    // 0x14242e0c1: adc r9d, 0
    r9 = t210;

    // 0x14242e0c5: and rax, rcx
    rax = t211;

    // 0x14242e0cb: sbb r9d, r8d
    r9 = t212;

    // 0x14242e0ce: add r9d, 0x2d1b103
    r9 = t213;

    // 0x14242e0d5: shl r9, 0x26
    r9 = t214;

    // 0x14242e0d9: or r9, rax
    r9 = t215;

    // 0x14242e0dc: mov rax, qword ptr [rbp - 0xa0]
    rax = v3684;

    // 0x14242e0e3: sub rax, r9
    rax = t216;

    // 0x14242e0e6: imul rax, qword ptr [rbp - 0x138]
    rax = t217;

    // 0x14242e0ee: add rax, r9
    rax = t218;

    // 0x14242e0f1: mov rcx, rax
    rcx = v7322;

    // 0x14242e0f4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4336;

    // 0x14242e10c: mov r8, qword ptr [rbp - 0x130]
    r8 = v4323;

    // 0x14242e12e: mov eax, dword ptr [rbp - 0x6c]
    rax = t219;

    // 0x14242e131: and al, byte ptr [rbp - 6]
    rax = t220;

    // 0x14242e134: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2952;

    // 0x14242e138: and al, cl
    rax = t221;

    // 0x14242e13a: movzx eax, al
    rax = t222;

    // 0x14242e13d: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3962;

    // 0x14242e144: and edi, eax
    rdi = t223;

    // 0x14242e148: mov cl, byte ptr [rbp - 7]
    rcx = t224;

    // 0x14242e14b: and cl, byte ptr [rbp - 8]
    rcx = t225;

    // 0x14242e14e: and cl, byte ptr [rbp - 9]
    rcx = t226;

    // 0x14242e151: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2933;

    // 0x14242e15b: movzx ecx, cl
    rcx = t227;

    // 0x14242e15e: and ecx, esi
    rcx = t228;

    // 0x14242e163: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4717;

    // 0x14242e169: or ecx, eax
    rcx = t229;

    // 0x14242e16b: mov bl, byte ptr [rbp - 3]
    rbx = t230;

    // 0x14242e16e: or bl, byte ptr [rbp - 2]
    rbx = t230;

    // 0x14242e17f: or rax, rdi
    rax = v7409;

    // 0x14242e182: or rcx, rax
    rcx = t231;

    // 0x14242e185: mov rax, rcx
    rax = v7515;

    // 0x14242e188: mul rdx
    rax = t232;
    rdx = t233;

    // 0x14242e18b: imul r8, rcx
    r8 = t234;

    // 0x14242e18f: add rdx, r8
    rdx = t235;

    // 0x14242e192: add rax, qword ptr [rbp - 0x148]
    rax = t236;

    // 0x14242e199: adc rdx, qword ptr [rbp - 0x150]
    rdx = t237;

    // 0x14242e1bd: sub rcx, r9
    rcx = t238;

    // 0x14242e1ca: add rax, rcx
    rax = t239;

    // 0x14242e1cd: imul rax, r14
    rax = v7598;

    // 0x14242e1d1: add rax, r9
    rax = t240;

    // 0x14242e1eb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2840;

    // 0x14242e1f3: sub rsi, rax
    rsi = t241;

    // 0x14242e1f6: add rsi, rcx
    rsi = t242;

    // 0x14242e1f9: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4349;

    // 0x14242e200: sub rdi, rax
    rdi = t243;

    // 0x14242e203: imul rdi, r10
    rdi = t244;

    // 0x14242e207: sub rsi, rdi
    rsi = t245;

    // 0x14242e214: add rcx, rsi
    rcx = t246;

    // 0x14242e217: sub rdx, rax
    rdx = t247;

    // 0x14242e21a: add rax, rdi
    rax = t248;

    // 0x14242e21d: sub rdx, rdi
    rdx = t249;

    // 0x14242e220: imul rcx, r15
    rcx = v7675;

    // 0x14242e224: add rax, rcx
    rax = t250;

    // 0x14242e227: sub rdx, rcx
    rdx = t251;

    // 0x14242e234: add rcx, rdx
    rcx = t252;

    // 0x14242e237: imul rcx, r13
    rcx = t253;

    // 0x14242e23b: add rcx, rax
    rcx = t254;

    // 0x14242e250: add rax, qword ptr [rbp - 0x48]
    rax = t255;

    // 0x14242e254: imul rax, qword ptr [rbp - 0xb0]
    rax = t256;

    // 0x14242e25c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6083;

    // 0x14242e260: sub rdx, rax
    rdx = t257;

    // 0x14242e26d: add rcx, rdx
    rcx = t258;

    // 0x14242e270: add rax, qword ptr [rbp - 0xa8]
    rax = t259;

    // 0x14242e281: add rdx, rax
    rdx = t260;

    // 0x14242e284: imul rcx, r13
    rcx = t261;

    // 0x14242e288: add rdx, rcx
    rdx = t262;

    // 0x14242e29d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5785;

    // 0x14242e2bd: add rcx, rdx
    rcx = v7849;

    // 0x14242e2c0: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7851;

    // 0x14242e2da: sub rdx, rsi
    rdx = v7863;

    // 0x14242e2ea: imul rdi, r10
    rdi = t263;

    // 0x14242e2ee: sub rdx, rdi
    rdx = t264;

    // 0x14242e2fb: add r8, rdx
    r8 = t265;

    // 0x14242e2fe: imul r8, r15
    r8 = v7917;

    // 0x14242e302: sub rdx, r8
    rdx = t266;

    // 0x14242e30f: add r9, rdx
    r9 = t267;

    // 0x14242e312: imul r9, r13
    r9 = t268;

    // 0x14242e316: add rax, qword ptr [rbp - 0x20]
    rax = v4295;

    // 0x14242e31d: add rax, rsi
    rax = v7959;

    // 0x14242e320: add rax, rdi
    rax = t269;

    // 0x14242e323: add rax, r8
    rax = t270;

    // 0x14242e326: add rax, r9
    rax = t271;

    // 0x14242e333: add rcx, rax
    rcx = t272;

    // 0x14242e336: add rcx, qword ptr [rbp - 0x18]
    rcx = t273;

    // 0x14242e341: pop rbp
    rbp = v2057;

    // 0x14042db8a: mov rsp, r12
    rsp = v6890;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6363;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6486;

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
    rsi = v6972;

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
    rax = v7123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7142;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7161;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7330;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t274;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7741;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042db9a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x14047ee47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e5bb3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e5bc4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14242d213: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14242d242: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4eccb313ff846fef;

    // 0x14242d245: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14242d255: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4eccb313ff846ff0;

    // 0x14242d267: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2840;

    // 0x14242d275: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2855;

    // 0x14242d2a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x41c7d453e4e6c352;

    // 0x14242d2b8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c5a211fa8a21798;

    // 0x14242d2be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2952;

    // 0x14242d326: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2967;

    // 0x14242d37f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3184;

    // 0x14242d383: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2896;

    // 0x14242d387: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3014;

    // 0x14242d3a1: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14242d3b2: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14242d3c3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14242d43f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3417;

    // 0x14242d449: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2933;

    // 0x14242d466: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t359;
    *(uint8_t*)0x7fff001fecd6 = t360;
    *(uint8_t*)0x7fff001fecd5 = t361;
    *(uint8_t*)0x7fff001fecd4 = t362;
    *(uint8_t*)0x7fff001fecd3 = t363;
    *(uint8_t*)0x7fff001fecd2 = t364;
    *(uint8_t*)0x7fff001fecd1 = t365;
    *(uint64_t*)0x7fff001fecd0 = v3470;

    // 0x14242d482: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
    *(uint64_t*)0x7fff001fed30 = v3368;

    // 0x14242d4ab: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v3362;

    // 0x14242d4bc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t380;
    *(uint8_t*)0x7fff001fecde = t381;
    *(uint8_t*)0x7fff001fecdd = t382;
    *(uint8_t*)0x7fff001fecdc = t383;
    *(uint8_t*)0x7fff001fecdb = t384;
    *(uint8_t*)0x7fff001fecda = t385;
    *(uint8_t*)0x7fff001fecd9 = t386;
    *(uint64_t*)0x7fff001fecd8 = v3576;

    // 0x14242d4c6: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee27 = t387;

    // 0x14242d505: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v3660;

    // 0x14242d510: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t395;
    *(uint8_t*)0x7fff001fee29 = t395;

    // 0x14242d57d: movzx eax, bl
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x14242d580: and eax, r11d
    *(bytes<0>*)<sym> = t398;

    // 0x14242d586: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t399;
    *(uint8_t*)0x7fff001fed86 = t400;
    *(uint8_t*)0x7fff001fed85 = t401;
    *(uint8_t*)0x7fff001fed84 = t402;
    *(uint8_t*)0x7fff001fed83 = t403;
    *(uint8_t*)0x7fff001fed82 = t404;
    *(uint8_t*)0x7fff001fed81 = t405;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x14242d5a7: cmp r8, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x14242d5ae: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = t407;
    *(uint8_t*)0x7fff001fee2a = t407;

    // 0x14242d5bf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v3684;

    // 0x14242d5e8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v3847;

    // 0x14242d5fc: cmp r10, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x14242d606: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3962;

    // 0x14242d64c: cmp r10, r8
    *(bytes<0>*)<sym> = t423;

    // 0x14242d657: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t424;
    *(uint32_t*)0x7fff001fedc4 = t425;

    // 0x14242d65a: movzx eax, dil
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x14242d65e: and eax, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14242d663: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t429;
    *(uint8_t*)0x7fff001fed56 = t430;
    *(uint8_t*)0x7fff001fed55 = t431;
    *(uint8_t*)0x7fff001fed54 = t432;
    *(uint8_t*)0x7fff001fed53 = t433;
    *(uint8_t*)0x7fff001fed52 = t434;
    *(uint8_t*)0x7fff001fed51 = t435;
    *(uint64_t*)0x7fff001fed50 = v4075;

    // 0x14242d66e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4095;

    // 0x14242d678: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t436;
    *(uint8_t*)0x7fff001fed9e = t437;
    *(uint8_t*)0x7fff001fed9d = t438;
    *(uint8_t*)0x7fff001fed9c = t439;
    *(uint8_t*)0x7fff001fed9b = t440;
    *(uint8_t*)0x7fff001fed9a = t441;
    *(uint8_t*)0x7fff001fed99 = t442;
    *(uint64_t*)0x7fff001fed98 = v4108;

    // 0x14242d683: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4126;

    // 0x14242d68a: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t443;
    *(uint8_t*)0x7fff001fed2e = t444;
    *(uint8_t*)0x7fff001fed2d = t445;
    *(uint8_t*)0x7fff001fed2c = t446;
    *(uint8_t*)0x7fff001fed2b = t447;
    *(uint8_t*)0x7fff001fed2a = t448;
    *(uint8_t*)0x7fff001fed29 = t449;
    *(uint64_t*)0x7fff001fed28 = v4139;

    // 0x14242d699: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4159;

    // 0x14242d6a9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t450;
    *(uint8_t*)0x7fff001fecfe = t451;
    *(uint8_t*)0x7fff001fecfd = t452;
    *(uint8_t*)0x7fff001fecfc = t453;
    *(uint8_t*)0x7fff001fecfb = t454;
    *(uint8_t*)0x7fff001fecfa = t455;
    *(uint8_t*)0x7fff001fecf9 = t456;
    *(uint64_t*)0x7fff001fecf8 = v4186;

    // 0x14242d6d4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t457;
    *(uint8_t*)0x7fff001fed1e = t458;
    *(uint8_t*)0x7fff001fed1d = t459;
    *(uint8_t*)0x7fff001fed1c = t460;
    *(uint8_t*)0x7fff001fed1b = t461;
    *(uint8_t*)0x7fff001fed1a = t462;
    *(uint8_t*)0x7fff001fed19 = t463;
    *(uint64_t*)0x7fff001fed18 = v4220;

    // 0x14242d6ed: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t464;
    *(uint8_t*)0x7fff001fed26 = t465;
    *(uint8_t*)0x7fff001fed25 = t466;
    *(uint8_t*)0x7fff001fed24 = t467;
    *(uint8_t*)0x7fff001fed23 = t468;
    *(uint8_t*)0x7fff001fed22 = t469;
    *(uint8_t*)0x7fff001fed21 = t470;
    *(uint64_t*)0x7fff001fed20 = v4237;

    // 0x14242d6f8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa0;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0xba;
    *(uint8_t*)0x7fff001fed8a = 0xfd;
    *(uint8_t*)0x7fff001fed89 = 0x1d;
    *(uint64_t*)0x7fff001fed88 = v4256;

    // 0x14242d704: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t471;
    *(uint8_t*)0x7fff001fed4e = t472;
    *(uint8_t*)0x7fff001fed4d = t473;
    *(uint8_t*)0x7fff001fed4c = t474;
    *(uint8_t*)0x7fff001fed4b = t475;
    *(uint8_t*)0x7fff001fed4a = t476;
    *(uint8_t*)0x7fff001fed49 = t477;
    *(uint64_t*)0x7fff001fed48 = v4269;

    // 0x14242d710: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v4282;

    // 0x14242d71c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v4295;

    // 0x14242d730: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t485;
    *(uint8_t*)0x7fff001fed46 = t486;
    *(uint8_t*)0x7fff001fed45 = t487;
    *(uint8_t*)0x7fff001fed44 = t488;
    *(uint8_t*)0x7fff001fed43 = t489;
    *(uint8_t*)0x7fff001fed42 = t490;
    *(uint8_t*)0x7fff001fed41 = t491;
    *(uint64_t*)0x7fff001fed40 = v4310;

    // 0x14242d73f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4323;

    // 0x14242d74e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4336;

    // 0x14242d75d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t492;
    *(uint8_t*)0x7fff001fecc6 = t493;
    *(uint8_t*)0x7fff001fecc5 = t494;
    *(uint8_t*)0x7fff001fecc4 = t495;
    *(uint8_t*)0x7fff001fecc3 = t496;
    *(uint8_t*)0x7fff001fecc2 = t497;
    *(uint8_t*)0x7fff001fecc1 = t498;
    *(uint64_t*)0x7fff001fecc0 = v4349;

    // 0x14242d772: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4364;

    // 0x14242d7a7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x41c7d453e4e6c351;

    // 0x14242d7aa: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14242d7d9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe5;
    *(uint8_t*)0x7fff001fed16 = 0x59;
    *(uint8_t*)0x7fff001fed15 = 0xbd;
    *(uint8_t*)0x7fff001fed14 = 0x80;
    *(uint8_t*)0x7fff001fed13 = 0xa5;
    *(uint8_t*)0x7fff001fed12 = 0x21;
    *(uint8_t*)0x7fff001fed11 = 0xa0;
    *(uint64_t*)0x7fff001fed10 = v4459;

    // 0x14242d7ef: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x53;
    *(uint8_t*)0x7fff001fecee = 0x66;
    *(uint8_t*)0x7fff001feced = 0x58;
    *(uint8_t*)0x7fff001fecec = 0x5d;
    *(uint8_t*)0x7fff001feceb = 0x91;
    *(uint8_t*)0x7fff001fecea = 0xcf;
    *(uint8_t*)0x7fff001fece9 = 0x73;
    *(uint64_t*)0x7fff001fece8 = v4486;

    // 0x14242d7fa: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4505;

    // 0x14242d819: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x53;
    *(uint8_t*)0x7fff001fecb6 = 0x66;
    *(uint8_t*)0x7fff001fecb5 = 0x58;
    *(uint8_t*)0x7fff001fecb4 = 0x5d;
    *(uint128_t*)0x7fff001fecb0 = 0x5366585d91cf73fc;

    // 0x14242d861: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x7fff001fecb3 = 0x75;
    *(uint8_t*)0x7fff001fecb2 = 0x8f;
    *(uint32_t*)0x7fff001fecb0 = 0x758f7bdc;

    // 0x14242d8a7: mov word ptr [rsi + rdx], cx
    *(uint8_t*)0x7fff001fecb1 = 0x8c;
    *(uint16_t*)0x7fff001fecb0 = 0x8c1c;

    // 0x14242d92a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xc6;
    *(uint8_t*)0x7fff001fed66 = 0x9d;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0xb4;
    *(uint8_t*)0x7fff001fed63 = 0x53;
    *(uint8_t*)0x7fff001fed62 = 0xda;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4832;

    // 0x14242d93b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xe3;
    *(uint8_t*)0x7fff001fedbe = 0xc0;
    *(uint8_t*)0x7fff001fedbd = 0x89;
    *(uint8_t*)0x7fff001fedbc = 0x6f;
    *(uint8_t*)0x7fff001fedbb = 0x12;
    *(uint8_t*)0x7fff001fedba = 0x9f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4717;

    // 0x14242d95f: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4308;

    // 0x14242d9ec: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x14242d9f3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242d9fc: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da41: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da4a: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da5b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da67: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14242da97: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xc0;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0x35;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0xe;
    *(uint8_t*)0x7fff001fed6a = 0x82;
    *(uint8_t*)0x7fff001fed69 = 0xa9;
    *(uint64_t*)0x7fff001fed68 = v5366;

    // 0x14242dbf5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x87b97deef9b65b7;

    // 0x14242dc05: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5785;

    // 0x14242dcb7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v5986;

    // 0x14242dd08: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t506;
    *(uint8_t*)0x7fff001fedf6 = t507;
    *(uint8_t*)0x7fff001fedf5 = t508;
    *(uint8_t*)0x7fff001fedf4 = t509;
    *(uint8_t*)0x7fff001fedf3 = t510;
    *(uint8_t*)0x7fff001fedf2 = t511;
    *(uint8_t*)0x7fff001fedf1 = t512;
    *(uint64_t*)0x7fff001fedf0 = v6083;

    // 0x14242dd71: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t513;
    *(uint8_t*)0x7fff001fee1e = t514;
    *(uint8_t*)0x7fff001fee1d = t515;
    *(uint8_t*)0x7fff001fee1c = t516;
    *(uint8_t*)0x7fff001fee1b = t517;
    *(uint8_t*)0x7fff001fee1a = t518;
    *(uint8_t*)0x7fff001fee19 = t519;
    *(uint64_t*)0x7fff001fee18 = v6207;

    // 0x14242de60: mov ebx, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x14242de63: and ebx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x14242de65: mov eax, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x14242de68: and eax, 0x3995a2e
    *(bytes<0>*)<sym> = t522;

    // 0x14242de6d: add eax, eax
    *(bytes<0>*)<sym> = t523;

    // 0x14242de6f: lea r9d, [r10 + 0x7995a2e]
    *(bytes<0>*)<sym> = t524;

    // 0x14242de76: and r9d, edi
    *(bytes<0>*)<sym> = t525;

    // 0x14242de79: neg eax
    *(bytes<0>*)<sym> = t526;

    // 0x14242de7b: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x14242de7f: add edx, 0x7995a2e
    *(bytes<0>*)<sym> = t528;

    // 0x14242de85: and edx, edi
    *(bytes<0>*)<sym> = t529;

    // 0x14242de8b: mov esi, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x14242de8e: and esi, edi
    *(bytes<0>*)<sym> = t531;

    // 0x14242de97: and r12d, 0xbc7d1b
    *(bytes<0>*)<sym> = t532;

    // 0x14242dea0: cmp edx, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x14242dea6: cmp r9d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x14242dea9: adc r10d, 0x45e3e8d
    *(bytes<0>*)<sym> = t535;

    // 0x14242dec1: mov qword ptr [r9 + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0xc0;
    *(uint8_t*)0x7fff001ff00e = 0xb8;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x9e;
    *(uint8_t*)0x7fff001ff00b = 0xe;
    *(uint8_t*)0x7fff001ff00a = 0x82;
    *(uint8_t*)0x7fff001ff009 = 0xa9;
    *(uint64_t*)0x7fff001ff008 = v5434;

    // 0x14242dec8: sub r9d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x14242decb: sub r9d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x14242ded8: and ebx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x14242deda: and r10d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x14242deeb: and r9d, 0x267
    *(bytes<0>*)<sym> = t540;

    // 0x14242def5: add r12d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x14242defc: and r14d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x14242df01: cmp ebx, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x14242df07: or eax, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x14242df0a: add eax, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x14242df0d: cmp r10d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14242df14: sub edi, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14242df23: add edi, 0x133
    *(bytes<0>*)<sym> = t548;

    // 0x14242df6b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t549;
    *(uint8_t*)0x7fff001fee46 = t550;
    *(uint8_t*)0x7fff001fee45 = t551;
    *(uint8_t*)0x7fff001fee44 = t552;
    *(uint8_t*)0x7fff001fee43 = t553;
    *(uint8_t*)0x7fff001fee42 = t554;
    *(uint8_t*)0x7fff001fee41 = t555;
    *(uint64_t*)0x7fff001fee40 = v6892;

    // 0x14242df6f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t556;
    *(uint8_t*)0x7fff001fee4e = t557;
    *(uint8_t*)0x7fff001fee4d = t558;
    *(uint8_t*)0x7fff001fee4c = t559;
    *(uint8_t*)0x7fff001fee4b = t560;
    *(uint8_t*)0x7fff001fee4a = t561;
    *(uint8_t*)0x7fff001fee49 = t562;
    *(uint64_t*)0x7fff001fee48 = v6363;

    // 0x14242df74: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t563;
    *(uint8_t*)0x7fff001fee76 = t564;
    *(uint8_t*)0x7fff001fee75 = t565;
    *(uint8_t*)0x7fff001fee74 = t566;
    *(uint8_t*)0x7fff001fee73 = t567;
    *(uint8_t*)0x7fff001fee72 = t568;
    *(uint8_t*)0x7fff001fee71 = t569;
    *(uint64_t*)0x7fff001fee70 = v6486;

    // 0x14242df81: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14242df9f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t572;
    *(uint8_t*)0x7fff001feece = t573;
    *(uint8_t*)0x7fff001feecd = t574;
    *(uint8_t*)0x7fff001feecc = t575;
    *(uint8_t*)0x7fff001feecb = t576;
    *(uint8_t*)0x7fff001feeca = t577;
    *(uint8_t*)0x7fff001feec9 = t578;
    *(uint64_t*)0x7fff001feec8 = v6972;

    // 0x14242e047: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v7123;

    // 0x14242e056: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t586;
    *(uint8_t*)0x7fff001fef66 = t587;
    *(uint8_t*)0x7fff001fef65 = t588;
    *(uint8_t*)0x7fff001fef64 = t589;
    *(uint8_t*)0x7fff001fef63 = t590;
    *(uint8_t*)0x7fff001fef62 = t591;
    *(uint8_t*)0x7fff001fef61 = t592;
    *(uint64_t*)0x7fff001fef60 = v7142;

    // 0x14242e073: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t593;
    *(uint8_t*)0x7fff001fef96 = t594;
    *(uint8_t*)0x7fff001fef95 = t595;
    *(uint8_t*)0x7fff001fef94 = t596;
    *(uint8_t*)0x7fff001fef93 = t597;
    *(uint8_t*)0x7fff001fef92 = t598;
    *(uint8_t*)0x7fff001fef91 = t599;
    *(uint64_t*)0x7fff001fef90 = v7161;

    // 0x14242e0b7: and r8d, 0x1a36207
    *(bytes<0>*)<sym> = t600;

    // 0x14242e0be: cmp rsi, rdx
    *(bytes<0>*)<sym> = t601;

    // 0x14242e0c1: adc r9d, 0
    *(bytes<0>*)<sym> = t602;

    // 0x14242e0c8: cmp rsi, rax
    *(bytes<0>*)<sym> = t603;

    // 0x14242e0cb: sbb r9d, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x14242e0ce: add r9d, 0x2d1b103
    *(bytes<0>*)<sym> = t605;

    // 0x14242e126: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t606;
    *(uint8_t*)0x7fff001fef9e = t607;
    *(uint8_t*)0x7fff001fef9d = t608;
    *(uint8_t*)0x7fff001fef9c = t609;
    *(uint8_t*)0x7fff001fef9b = t610;
    *(uint8_t*)0x7fff001fef9a = t611;
    *(uint8_t*)0x7fff001fef99 = t612;
    *(uint64_t*)0x7fff001fef98 = v7330;

    // 0x14242e12e: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t425;

    // 0x14242e13a: movzx eax, al
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x14242e144: and edi, eax
    *(bytes<0>*)<sym> = t615;

    // 0x14242e15b: movzx ecx, cl
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x14242e15e: and ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14242e169: or ecx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x14242e1a0: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t620;
    *(uint8_t*)0x7fff001fefae = t621;
    *(uint8_t*)0x7fff001fefad = t622;
    *(uint8_t*)0x7fff001fefac = t623;
    *(uint8_t*)0x7fff001fefab = t624;
    *(uint8_t*)0x7fff001fefaa = t625;
    *(uint8_t*)0x7fff001fefa9 = t626;
    *(uint64_t*)0x7fff001fefa8 = v7549;

    // 0x14242e1a8: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t627;
    *(uint8_t*)0x7fff001fefa6 = t628;
    *(uint8_t*)0x7fff001fefa5 = t629;
    *(uint8_t*)0x7fff001fefa4 = t630;
    *(uint8_t*)0x7fff001fefa3 = t631;
    *(uint8_t*)0x7fff001fefa2 = t632;
    *(uint8_t*)0x7fff001fefa1 = t633;
    *(uint64_t*)0x7fff001fefa0 = v7541;

    // 0x14242e23e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v7741;

    // 0x14242e28b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7816;

    // 0x14042db8d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14042db92;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t648;

    // 0x14042db9a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14042db9e;

    // 0xc0b8359e0e82a9d2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t649;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t649;

    // 0xc0b8359e0e82a9d4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t650;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t650;

    // 0xc0b8359e0e82a9d6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t651;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t651;

    // 0xc0b8359e0e82a9d8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t652;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t652;

    // 0xc0b8359e0e82a9da: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t653;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t653;

    // 0xc0b8359e0e82a9dc: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t654;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t654;

    // 0xc0b8359e0e82a9de: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t655;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t655;

    // 0xc0b8359e0e82a9e0: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t656;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t656;

    // 0xc0b8359e0e82a9e2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t657;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t657;

    // 0xc0b8359e0e82a9e4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t658;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t658;

    // 0xc0b8359e0e82a9e6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t659;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t659;

    // 0xc0b8359e0e82a9e8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t660;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t660;

    // 0xc0b8359e0e82a9ea: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t661;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t661;

    // 0xc0b8359e0e82a9ec: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t662;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t662;

    // 0xc0b8359e0e82a9ee: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t663;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t663;

    // 0xc0b8359e0e82a9f0: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t664;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t664;

    // 0xc0b8359e0e82a9f2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t665;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t665;

    // 0xc0b8359e0e82a9f4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t666;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t666;

    // 0xc0b8359e0e82a9f6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t667;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t667;

    // 0xc0b8359e0e82a9f8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t668;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t668;

    // 0xc0b8359e0e82a9fa: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t669;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t669;

    // 0xc0b8359e0e82a9fc: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t670;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t670;

    // 0xc0b8359e0e82a9fe: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t671;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t671;

    // 0xc0b8359e0e82aa00: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t672;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t672;

    // 0xc0b8359e0e82aa02: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t673;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t673;

    // 0xc0b8359e0e82aa04: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t674;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t674;

    // 0xc0b8359e0e82aa06: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t675;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t675;

    // 0xc0b8359e0e82aa08: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t676;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t676;

    // 0xc0b8359e0e82aa0a: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t677;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t677;

    // 0xc0b8359e0e82aa0c: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t678;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t678;

    // 0xc0b8359e0e82aa0e: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t679;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t679;

    // 0xc0b8359e0e82aa10: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t680;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t680;

    // 0xc0b8359e0e82aa12: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t681;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t681;

    // 0xc0b8359e0e82aa14: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t682;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t682;

    // 0xc0b8359e0e82aa16: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t683;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t683;

    // 0xc0b8359e0e82aa18: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t684;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t684;

    // 0xc0b8359e0e82aa1a: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t685;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t685;

    // 0xc0b8359e0e82aa1c: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t686;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t686;

    // 0xc0b8359e0e82aa1e: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t687;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t687;

    // 0xc0b8359e0e82aa20: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t688;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t688;

    // 0xc0b8359e0e82aa22: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t689;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t689;

    // 0xc0b8359e0e82aa24: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t690;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t690;

    // 0xc0b8359e0e82aa26: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t691;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t691;
```
