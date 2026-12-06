# Devirtualized pseudocode — chain driver_1403a03d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a03d5` |
| seed | `0x1836a0b042d22624` |
| insns_emulated | `3580` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25898` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1071 |
| raw mem_writes | 6070 |
| stmts after lifting | 2483 |
| constant-only writes before fold | 1349 |
| constant-only writes after fold  | 1349 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2589a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3124)
    t3 = zext<?>(v3129)
    t4 = (v3137 >> 0x1f)
    t5 = concat(0x0, (((~(v3175) & ~(v3179)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3183)
    t7 = zext<?>(v3192)
    t8 = zext<?>(v3201)
    t9 = (v3193 << 0x1f)
   t10 = (v3130 | v3209)
   t11 = (v3223 >> 0x3e)
   t12 = concat(0x0, (0x3 + extract<7:0>(v3225)))
   t13 = concat(extract<63:8>(v3202), (((~(v3249) & ~(v3253)) == 1) ? 0x1 : 0x0))
   t14 = concat(extract<63:8>(v3184), ((v3262 == 1) ? 0x1 : 0x0))
   t15 = concat(0x0, ((((~(v3175) & ~(v3179)) == 1) ? 0x1 : 0x0) & ((v3262 == 1) ? 0x1 : 0x0)))
   t16 = concat(0x0, (((((~(v3175) & ~(v3179)) == 1) ? 0x1 : 0x0) & ((v3262 == 1) ? 0x1 : 0x0)) | (((~(v3249) & ~(v3253)) == 1) ? 0x1 : 0x0)))
   t17 = concat(0x0, ((((((~(v3175) & ~(v3179)) == 1) ? 0x1 : 0x0) & ((v3262 == 1) ? 0x1 : 0x0)) | (((~(v3249) & ~(v3253)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v3225))))
   t18 = (v3288 & v3216)
   t19 = zext<?>(v3298)
   t20 = (v3299 << 0x3e)
   t21 = (v3290 | v3301)
   t22 = (v3122 + v3337)
   t23 = (v3350 + v3330)
   t24 = (v3366 - v3358)
   t25 = (v3376 + v3368)
   t26 = (v3386 * v3315)
   t27 = (v3388 + v2054)
   t28 = (v3447 * v3455)
   t29 = zext<?>(v3474)
   t30 = zext<?>(v3477)
   t31 = zext<?>(v3606)
   t32 = zext<?>(v3609)
   t33 = (v3626 >> 0x15)
   t34 = zext<?>(v3635)
   t35 = zext<?>(v3638)
   t36 = zext<?>(v3671)
   t37 = (v3672 << 0x15)
   t38 = (v3610 | v3682)
   t39 = zext<?>(v3696)
   t40 = (v3713 >> 0x2a)
   t41 = zext<?>(v3722)
   t42 = zext<?>(v3725)
   t43 = zext<?>(v3790)
   t44 = (v3791 << 0x2a)
   t45 = (v3689 & v3808)
   t46 = (v3810 | v3801)
   t47 = (v3468 >> 0x3f)
   t48 = zext<?>(v3838)
   t49 = zext<?>(v3846)
   t50 = concat(extract<63:8>(v3801), 0x0)
   t51 = concat(extract<63:8>(v3726), 0x1)
   t52 = concat(extract<63:8>(v3726), 0x0)
   t53 = concat(extract<63:8>(v3726), extract<7:0>(v3831))
   t54 = zext<?>(v3909)
   t55 = (v3910 << 0x3f)
   t56 = ((extract<0:0>((v3817 >> 0x3f)) == 0) ? v3817 : (v3817 & (v3817 - 0x8000000000000000)))
   t57 = (v3920 | v3912)
   t58 = (v3931 ^ v3929)
   t59 = (v3933 * v3929)
   t60 = (v3944 >> 0x3c)
   t61 = (v3953 >> 0x20)
   t62 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t63 = (v3971 ^ v3969)
   t64 = (v3973 * v3969)
   t65 = (v3984 >> 0x3c)
   t66 = (v3993 >> 0x20)
   t67 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t68 = (v3962 ^ v3940)
   t69 = (v4002 ^ v3980)
   t70 = (v4016 * v3969)
   t71 = (v4009 * v3929)
   t72 = (v4027 ^ v4023)
   t73 = (v4038 ^ v4031)
   t74 = (v4049 ^ v4047)
   t75 = (v4051 * v4047)
   t76 = (v4062 >> 0x3c)
   t77 = (v4071 >> 0x20)
   t78 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t79 = (v4080 ^ v4058)
   t80 = (v4087 * v4047)
   t81 = (v4094 ^ v4023)
   t82 = (v4105 ^ v4098)
   t83 = (v3922 ^ v4114)
   t84 = (v4116 * v4114)
   t85 = (v4127 >> 0x3c)
   t86 = (v4136 >> 0x20)
   t87 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t88 = (v4107 | v4040)
   t89 = (v4145 ^ v4123)
   t90 = (v4159 * v4114)
   t91 = (v4166 ^ v4023)
   t92 = (v4177 ^ v4170)
   t93 = (v4179 | v4152)
   t94 = concat(0x0, ((v4198 == 0) ? 0x1 : 0x0))
   t95 = zext<?>(v4202)
   t96 = concat(0x0, ((v4217 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4221)
   t98 = zext<?>(v4229)
   t99 = zext<?>(v4232)
  t100 = zext<?>(v4818)
  t101 = zext<?>(v4827)
  t102 = (v5470 ^ v5466)
  t103 = (v5472 * v5466)
  t104 = (v5483 >> 0x3c)
  t105 = (v5492 >> 0x20)
  t106 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t107 = (v5501 ^ v5479)
  t108 = (v5540 * v5466)
  t109 = (v5553 ^ v5551)
  t110 = (v5555 * v5551)
  t111 = (v5566 >> 0x3c)
  t112 = (v5575 >> 0x20)
  t113 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
  t114 = (v5584 ^ v5562)
  t115 = (v5591 * v5551)
  t116 = (v5547 ^ v5598)
  t117 = (v5609 ^ v5602)
  t118 = (v5620 ^ v5618)
  t119 = (v5622 * v5618)
  t120 = (v5633 >> 0x3c)
  t121 = (v5642 >> 0x20)
  t122 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t123 = (v5651 ^ v5629)
  t124 = (v5658 * v5618)
  t125 = (v5665 ^ v5598)
  t126 = (v5676 ^ v5669)
  t127 = (v5678 | v5611)
  t128 = concat(0x3a5202, ((v5718 == 1) ? 0x1 : 0x0))
  t129 = (v5724 ^ v5722)
  t130 = (v5726 * v5722)
  t131 = (v5737 >> 0x3c)
  t132 = (v5746 >> 0x20)
  t133 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t134 = (v5755 ^ v5733)
  t135 = (v5773 * v5722)
  t136 = (v5780 ^ v5598)
  t137 = concat(0x0, ((v5813 == 1) ? 0x1 : 0x0))
  t138 = (v5821 ^ v5819)
  t139 = (v5823 * v5819)
  t140 = (v5834 >> 0x3c)
  t141 = (v5843 >> 0x20)
  t142 = (v5845 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
  t143 = (v5852 ^ v5830)
  t144 = (v5870 * v5819)
  t145 = (v5877 ^ v5598)
  t146 = (v5899 - v5445)
  t147 = (v5973 + v5917)
  t148 = (v6703 * v3308)
  t149 = (v6716 + v6705)
  t150 = (v6739 * v6741)
  t151 = zext<?>(v6774)
  t152 = zext<?>(v6782)
  t153 = (v6799 - v6797)
  t154 = zext<?>(v6832)
  t155 = zext<?>(v6839)
  t156 = zext<?>(v6847)
  t157 = (v6873 >> 0x15)
  t158 = zext<?>(v6884)
  t159 = zext<?>(v6887)
  t160 = zext<?>(v6895)
  t161 = zext<?>(v6898)
  t162 = concat(0x0, (((~(v6932) & ~(v6936)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6965)
  t164 = (v6966 << 0x15)
  t165 = zext<?>(v6992)
  t166 = zext<?>(v7000)
  t167 = (v7008 >> 0x2a)
  t168 = zext<?>(v7019)
  t169 = zext<?>(v7022)
  t170 = zext<?>(v7057)
  t171 = zext<?>(v7060)
  t172 = concat(0x0, (((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7166)
  t174 = zext<?>(v7169)
  t175 = zext<?>(v7178)
  t176 = concat(0x0, ((v7199 == 1) ? 0x1 : 0x0))
  t177 = (v6983 & v7203)
  t178 = zext<?>(v7212)
  t179 = zext<?>(v7215)
  t180 = zext<?>(v7223)
  t181 = zext<?>(v7243)
  t182 = zext<?>(v7259)
  t183 = zext<?>(v7268)
  t184 = (v7260 << 0x2a)
  t185 = (v7205 | v7283)
  t186 = (v7297 >> 0x3f)
  t187 = zext<?>(v7313)
  t188 = concat(extract<63:8>(v7314), extract<7:0>(v7299))
  t189 = concat(extract<63:8>(v7323), (extract<7:0>(v7323) ^ extract<7:0>(v7299)))
  t190 = concat(0x0, (extract<7:0>(v7323) ^ extract<7:0>(v7299)))
  t191 = concat(extract<63:8>(v7323), (((~(v7420) & ~(v7424)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v7199 == 1) ? 0x1 : 0x0) & v6944))
  t193 = concat(0x0, ((((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v6944)))
  t194 = zext<?>(v7520)
  t195 = zext<?>(v7529)
  t196 = concat(extract<63:8>(v7491), ((v7543 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v7491), (((v7543 == 1) ? 0x1 : 0x0) & ((((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v6944))))
  t198 = concat(extract<63:8>(v7491), ((((v7543 == 1) ? 0x1 : 0x0) & ((((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v6944))) | (((~(v7420) & ~(v7424)) == 1) ? 0x1 : 0x0)))
  t199 = concat(extract<63:8>(v7491), (((((v7543 == 1) ? 0x1 : 0x0) & ((((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v6944))) | (((~(v7420) & ~(v7424)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7323) ^ extract<7:0>(v7299))))
  t200 = zext<?>(v7569)
  t201 = (v7570 << 0x3f)
  t202 = ((extract<0:0>((v7290 >> 0x3f)) == 0) ? v7290 : (v7290 & (v7290 - 0x8000000000000000)))
  t203 = (v7580 | v7572)
  t204 = (v7589 * v7591)
  t205 = (v7591 - v7582)
  t206 = (v7593 - v7582)
  t207 = -(v7692)
  t208 = (v7716 - v7706)
  t209 = (v7731 + v7723)
  t210 = -(v7706)
  t211 = (v7984 - v7986)
  t212 = (v8058 * v8038)
  t213 = (v8103 * v7986)
  t214 = (v8237 + v8235)
  t215 = (v8644 * v8642)
  t216 = (v8650 >> 0x20)
  t217 = (v8659 >> 0x3c)
  t218 = (v8652 >> (zext<64>(extract<7:0>(v8661)) & 0x3f))
  t219 = (v8668 ^ v8646)
  t220 = (v8677 * v8642)
  t221 = (v8684 ^ v8638)
  t222 = (v8709 * v8688)
  t223 = -(v8711)
  t224 = (v8727 * v8688)
  t225 = (v8733 ^ v8638)
  t226 = (v8735 ^ v8729)
  t227 = (v8749 * v8688)
  t228 = (v8755 - v8751)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<31:0>((v3122 + v3109))
  t314 = (v3124 & 0x7fffffff)
  t315 = (0x581ee000 - v3129)
  t316 = (extract<31:0>(v3139) + extract<31:0>(v3181))
  t317 = (0x9e2996cb + v3183)
  t318 = (0x7fffffff & v3192)
  t319 = (0x1e2996cb - v3201)
  t320 = (v3183 & 0x7fffffff)
  t321 = ((((((~(v3175) & ~(v3179)) == 1) ? 0x1 : 0x0) & ((v3262 == 1) ? 0x1 : 0x0)) | (((~(v3249) & ~(v3253)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v3225)))
  t322 = zext<?>(v3297)
  t323 = extract<63:56>(v3308)
  t324 = extract<55:48>(v3308)
  t325 = extract<47:40>(v3308)
  t326 = extract<39:32>(v3308)
  t327 = extract<31:24>(v3308)
  t328 = extract<23:16>(v3308)
  t329 = extract<15:8>(v3308)
  t330 = extract<63:56>(v3337)
  t331 = extract<55:48>(v3337)
  t332 = extract<47:40>(v3337)
  t333 = extract<39:32>(v3337)
  t334 = extract<31:24>(v3337)
  t335 = extract<23:16>(v3337)
  t336 = extract<15:8>(v3337)
  t337 = extract<63:56>(v3392)
  t338 = extract<55:48>(v3392)
  t339 = extract<47:40>(v3392)
  t340 = extract<39:32>(v3392)
  t341 = extract<31:24>(v3392)
  t342 = extract<23:16>(v3392)
  t343 = extract<15:8>(v3392)
  t344 = extract<63:56>(v3415)
  t345 = extract<55:48>(v3415)
  t346 = extract<47:40>(v3415)
  t347 = extract<39:32>(v3415)
  t348 = extract<31:24>(v3415)
  t349 = extract<23:16>(v3415)
  t350 = extract<15:8>(v3415)
  t351 = extract<63:56>(v3455)
  t352 = extract<55:48>(v3455)
  t353 = extract<47:40>(v3455)
  t354 = extract<39:32>(v3455)
  t355 = extract<31:24>(v3455)
  t356 = extract<23:16>(v3455)
  t357 = extract<15:8>(v3455)
  t358 = extract<31:0>(v3468)
  t359 = (v3474 & 0x1fffff)
  t360 = extract<63:56>(v3498)
  t361 = extract<55:48>(v3498)
  t362 = extract<47:40>(v3498)
  t363 = extract<39:32>(v3498)
  t364 = extract<31:24>(v3498)
  t365 = extract<23:16>(v3498)
  t366 = extract<15:8>(v3498)
  t367 = extract<63:56>(v3511)
  t368 = extract<55:48>(v3511)
  t369 = extract<47:40>(v3511)
  t370 = extract<39:32>(v3511)
  t371 = extract<31:24>(v3511)
  t372 = extract<23:16>(v3511)
  t373 = extract<15:8>(v3511)
  t374 = extract<63:56>(v3537)
  t375 = extract<55:48>(v3537)
  t376 = extract<47:40>(v3537)
  t377 = extract<39:32>(v3537)
  t378 = extract<31:24>(v3537)
  t379 = extract<23:16>(v3537)
  t380 = extract<15:8>(v3537)
  t381 = extract<63:56>(v3550)
  t382 = extract<55:48>(v3550)
  t383 = extract<47:40>(v3550)
  t384 = extract<39:32>(v3550)
  t385 = extract<31:24>(v3550)
  t386 = extract<23:16>(v3550)
  t387 = extract<15:8>(v3550)
  t388 = extract<63:56>(v3563)
  t389 = extract<55:48>(v3563)
  t390 = extract<47:40>(v3563)
  t391 = extract<39:32>(v3563)
  t392 = extract<31:24>(v3563)
  t393 = extract<23:16>(v3563)
  t394 = extract<15:8>(v3563)
  t395 = extract<63:56>(v3587)
  t396 = extract<55:48>(v3587)
  t397 = extract<47:40>(v3587)
  t398 = extract<39:32>(v3587)
  t399 = extract<31:24>(v3587)
  t400 = extract<23:16>(v3587)
  t401 = extract<15:8>(v3587)
  t402 = (v3606 & 0x1fffff)
  t403 = extract<31:0>(v3628)
  t404 = (v3635 & 0x1fffff)
  t405 = (v3671 & 0x1fffff)
  t406 = extract<31:0>(v3715)
  t407 = (v3722 & 0x1fffff)
  t408 = extract<31:0>(v3831)
  t409 = (v3790 & 0x1fffff)
  t410 = extract<7:0>(v3831)
  t411 = zext<?>(v3908)
  t412 = extract<31:0>((0x1 + (v4200 * 0x2)))
  t413 = (extract<31:0>(v4219) << 0x15)
  t414 = extract<31:0>((v4222 + (v4200 * 0x2)))
  t415 = (v4229 + 0x1)
  t416 = extract<63:56>(v4233)
  t417 = extract<55:48>(v4233)
  t418 = extract<47:40>(v4233)
  t419 = extract<39:32>(v4233)
  t420 = extract<31:24>(v4232)
  t421 = extract<23:16>(v4232)
  t422 = extract<15:8>(v4232)
  t423 = (0xf8d2d071 - v4232)
  t424 = (v4818 + 0x72d2f91)
  t425 = extract<7:0>(v4232)
  t426 = (v5791 - v5798)
  t427 = extract<63:56>(v5881)
  t428 = extract<55:48>(v5881)
  t429 = extract<47:40>(v5881)
  t430 = extract<39:32>(v5881)
  t431 = extract<31:24>(v5881)
  t432 = extract<23:16>(v5881)
  t433 = extract<15:8>(v5881)
  t434 = extract<63:56>(v6720)
  t435 = extract<55:48>(v6720)
  t436 = extract<47:40>(v6720)
  t437 = extract<39:32>(v6720)
  t438 = extract<31:24>(v6720)
  t439 = extract<23:16>(v6720)
  t440 = extract<15:8>(v6720)
  t441 = extract<63:56>(v6751)
  t442 = extract<55:48>(v6751)
  t443 = extract<47:40>(v6751)
  t444 = extract<39:32>(v6751)
  t445 = extract<31:24>(v6751)
  t446 = extract<23:16>(v6751)
  t447 = extract<15:8>(v6751)
  t448 = extract<31:0>(v6772)
  t449 = extract<63:56>(v6813)
  t450 = extract<55:48>(v6813)
  t451 = extract<47:40>(v6813)
  t452 = extract<39:32>(v6813)
  t453 = extract<31:24>(v6813)
  t454 = extract<23:16>(v6813)
  t455 = extract<15:8>(v6813)
  t456 = (v6832 & 0x1fffff)
  t457 = (v6782 & 0x1fffff)
  t458 = extract<31:0>(v6877)
  t459 = (v6884 & 0x1fffff)
  t460 = -(v6847)
  t461 = extract<31:0>(v6938)
  t462 = -(extract<31:0>(v6938))
  t463 = (v6895 & 0x1fffff)
  t464 = (v6965 & 0x1fffff)
  t465 = extract<31:0>(v7012)
  t466 = (v7019 & 0x1fffff)
  t467 = extract<31:24>(v7022)
  t468 = extract<23:16>(v7022)
  t469 = extract<15:8>(v7022)
  t470 = extract<7:0>(v7022)
  t471 = (v7000 - v6992)
  t472 = (v6898 + v7166)
  t473 = -(v7169)
  t474 = (v7178 & 0x1fffff)
  t475 = extract<31:0>(v7201)
  t476 = (v7212 & v7166)
  t477 = (v7215 | extract<31:0>(v7164))
  t478 = (v7057 & 0x1fffff)
  t479 = -(v7223)
  t480 = (0x1fffff & v7259)
  t481 = extract<31:24>(v7268)
  t482 = extract<23:16>(v7268)
  t483 = extract<15:8>(v7268)
  t484 = extract<31:0>(v7299)
  t485 = (v7268 - v7243)
  t486 = extract<63:56>(v7454)
  t487 = extract<55:48>(v7454)
  t488 = extract<47:40>(v7454)
  t489 = extract<39:32>(v7454)
  t490 = extract<31:24>(v7454)
  t491 = extract<23:16>(v7454)
  t492 = extract<15:8>(v7454)
  t493 = extract<63:56>(v7478)
  t494 = extract<55:48>(v7478)
  t495 = extract<47:40>(v7478)
  t496 = extract<39:32>(v7478)
  t497 = extract<31:24>(v7478)
  t498 = extract<23:16>(v7478)
  t499 = extract<15:8>(v7478)
  t500 = extract<63:56>(v7491)
  t501 = extract<55:48>(v7491)
  t502 = extract<47:40>(v7491)
  t503 = extract<39:32>(v7491)
  t504 = extract<31:24>(v7491)
  t505 = extract<23:16>(v7491)
  t506 = extract<15:8>(v7491)
  t507 = (v7223 + v7060)
  t508 = -(v7520)
  t509 = (v7529 & 0x1fffff)
  t510 = (((((v7543 == 1) ? 0x1 : 0x0) & ((((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0) | (((v7199 == 1) ? 0x1 : 0x0) & v6944))) | (((~(v7420) & ~(v7424)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7323) ^ extract<7:0>(v7299)))
  t511 = zext<?>(v7568)
  t512 = extract<63:56>(v7665)
  t513 = extract<55:48>(v7665)
  t514 = extract<47:40>(v7665)
  t515 = extract<39:32>(v7665)
  t516 = extract<31:24>(v7665)
  t517 = extract<23:16>(v7665)
  t518 = extract<15:8>(v7665)
  t519 = extract<63:56>(v7813)
  t520 = extract<55:48>(v7813)
  t521 = extract<47:40>(v7813)
  t522 = extract<39:32>(v7813)
  t523 = extract<63:56>(v8082)
  t524 = extract<55:48>(v8082)
  t525 = extract<47:40>(v8082)
  t526 = extract<39:32>(v8082)
  t527 = extract<31:24>(v8082)
  t528 = extract<23:16>(v8082)
  t529 = extract<15:8>(v8082)
  t530 = extract<63:56>(v8153)
  t531 = extract<55:48>(v8153)
  t532 = extract<47:40>(v8153)
  t533 = extract<39:32>(v8153)
  t534 = extract<31:24>(v8153)
  t535 = extract<23:16>(v8153)
  t536 = extract<15:8>(v8153)
  t537 = extract<63:56>(v8516)
  t538 = extract<55:48>(v8516)
  t539 = extract<47:40>(v8516)
  t540 = extract<39:32>(v8516)
  t541 = extract<31:24>(v8516)
  t542 = extract<23:16>(v8516)
  t543 = extract<15:8>(v8516)
  t544 = extract<63:56>(v8524)
  t545 = extract<55:48>(v8524)
  t546 = extract<47:40>(v8524)
  t547 = extract<39:32>(v8524)
  t548 = extract<31:24>(v8524)
  t549 = extract<23:16>(v8524)
  t550 = extract<15:8>(v8524)
  t551 = extract<63:56>(v8556)
  t552 = extract<55:48>(v8556)
  t553 = extract<47:40>(v8556)
  t554 = extract<39:32>(v8556)
  t555 = extract<31:24>(v8556)
  t556 = extract<23:16>(v8556)
  t557 = extract<15:8>(v8556)
  t558 = extract<63:56>(v8554)
  t559 = extract<55:48>(v8554)
  t560 = extract<47:40>(v8554)
  t561 = extract<39:32>(v8554)
  t562 = extract<31:24>(v8554)
  t563 = extract<23:16>(v8554)
  t564 = extract<15:8>(v8554)
  t565 = extract<7:0>(v8702)
  t566 = (0x2 * extract<7:0>(v8702))
  t567 = (0x3 * extract<7:0>(v8702))
  t568 = (0x4 * extract<7:0>(v8702))
  t569 = (0x5 * extract<7:0>(v8702))
  t570 = (0x6 * extract<7:0>(v8702))
  t571 = (0x7 * extract<7:0>(v8702))
  t572 = (0x8 * extract<7:0>(v8702))
  t573 = (0x9 * extract<7:0>(v8702))
  t574 = (0xa * extract<7:0>(v8702))
  t575 = (0xb * extract<7:0>(v8702))
  t576 = (0xc * extract<7:0>(v8702))
  t577 = (0xd * extract<7:0>(v8702))
  t578 = (0xe * extract<7:0>(v8702))
  t579 = (0xf * extract<7:0>(v8702))
  t580 = (0x10 * extract<7:0>(v8702))
  t581 = (0x11 * extract<7:0>(v8702))
  t582 = (0x12 * extract<7:0>(v8702))
  t583 = (0x13 * extract<7:0>(v8702))
  t584 = (0x14 * extract<7:0>(v8702))
  t585 = (0x15 * extract<7:0>(v8702))
  t586 = (0x16 * extract<7:0>(v8702))
  t587 = (0x17 * extract<7:0>(v8702))
  t588 = (0x18 * extract<7:0>(v8702))
  t589 = (0x19 * extract<7:0>(v8702))
  t590 = (0x1a * extract<7:0>(v8702))
  t591 = (0x1b * extract<7:0>(v8702))
  t592 = (0x1c * extract<7:0>(v8702))
  t593 = (0x1d * extract<7:0>(v8702))
  t594 = (0x1e * extract<7:0>(v8702))
  t595 = (0x1f * extract<7:0>(v8702))
  t596 = (0x20 * extract<7:0>(v8702))
  t597 = (0x21 * extract<7:0>(v8702))
  t598 = (0x22 * extract<7:0>(v8702))
  t599 = (0x23 * extract<7:0>(v8702))
  t600 = (0x24 * extract<7:0>(v8702))
  t601 = (0x25 * extract<7:0>(v8702))
  t602 = (0x26 * extract<7:0>(v8702))
  t603 = (0x27 * extract<7:0>(v8702))
  t604 = (0x28 * extract<7:0>(v8702))
  t605 = (0x29 * extract<7:0>(v8702))
  t606 = (0x2a * extract<7:0>(v8702))
  t607 = (0x2b * extract<7:0>(v8702))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14270e6b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a9f541: mov rbp, rsp
    rbp = v2770;

    // 0x142a9f54b: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142a9f553: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142a9f562: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142a9f57a: mov rdx, rax
    rdx = v2818;

    // 0x142a9f588: mov rax, r11
    rax = v2838;

    // 0x142a9f5ca: seta bl
    rbx = t1;

    // 0x142a9f615: sub rcx, rax
    rcx = v3017;

    // 0x142a9f61b: add r8, rax
    r8 = v3033;

    // 0x142a9f62e: add r8, rcx
    r8 = v3041;

    // 0x142a9f656: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a9f65e: lea r8d, [rcx + rdx]
    r8 = t2;

    // 0x142a9f667: and r8d, eax
    r8 = t3;

    // 0x142a9f66a: mov r14, rcx
    r14 = v3122;

    // 0x142a9f66d: shr r14, 0x1f
    r14 = t4;

    // 0x142a9f671: mov rsi, r12
    rsi = v2673;

    // 0x142a9f674: mov r12, rdx
    r12 = v3109;

    // 0x142a9f686: seta bl
    rbx = t5;

    // 0x142a9f689: add r14d, ebx
    r14 = t6;

    // 0x142a9f68c: add r12d, r14d
    r12 = t7;

    // 0x142a9f68f: and eax, r12d
    rax = t8;

    // 0x142a9f692: shl r12, 0x1f
    r12 = t9;

    // 0x142a9f696: or r8, r12
    r8 = t10;

    // 0x142a9f699: mov r15, rcx
    r15 = v3122;

    // 0x142a9f69c: shr r15, 0x3e
    r15 = t11;

    // 0x142a9f6a4: add dl, r15b
    rdx = t12;

    // 0x142a9f6aa: seta al
    rax = t13;

    // 0x142a9f6b4: sete r14b
    r14 = t14;

    // 0x142a9f6b8: and bl, r14b
    rbx = t15;

    // 0x142a9f6bb: or bl, al
    rbx = t16;

    // 0x142a9f6bd: add bl, dl
    rbx = t17;

    // 0x142a9f6c9: and rdx, r8
    rdx = t18;

    // 0x142a9f6cc: movzx eax, bl
    rax = t19;

    // 0x142a9f6cf: shl rax, 0x3e
    rax = t20;

    // 0x142a9f6d3: or rdx, rax
    rdx = t21;

    // 0x142a9f6d6: mov rdi, rdx
    rdi = v3308;

    // 0x142a9f6ed: mov rdx, qword ptr [rsi + 0x88]
    rdx = v2058;

    // 0x142a9f6fb: add rcx, rdx
    rcx = t22;

    // 0x142a9f6fe: add rcx, rax
    rcx = t23;

    // 0x142a9f708: sub rax, rcx
    rax = t24;

    // 0x142a9f715: add rdx, rax
    rdx = t25;

    // 0x142a9f722: imul rax, rdi
    rax = t26;

    // 0x142a9f726: add rax, qword ptr [rsi + 0x50]
    rax = t27;

    // 0x142a9f735: add rdx, rcx
    rdx = v3358;

    // 0x142a9f749: mov r10, r9
    r10 = v2807;

    // 0x142a9f759: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x142a9f764: imul rax, rcx
    rax = t28;

    // 0x142a9f76e: mov ecx, eax
    rcx = t29;

    // 0x142a9f770: and ecx, r9d
    rcx = t30;

    // 0x142a9f773: mov rdx, qword ptr [rsi]
    rdx = v2710;

    // 0x142a9f77d: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x142a9f788: mov rdx, qword ptr [rsi + 0x30]
    rdx = v2050;

    // 0x142a9f790: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x142a9f79e: mov rdx, qword ptr [rsi + 0xe8]
    rdx = v2051;

    // 0x142a9f7ac: mov rdx, qword ptr [rsi + 0xf8]
    rdx = v2053;

    // 0x142a9f7ba: mov rdx, qword ptr [rsi + 0x150]
    rdx = v2403;

    // 0x142a9f7cf: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2049;

    // 0x142a9f7e7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3075;

    // 0x142a9f7ef: lea r8d, [rdi + rax]
    r8 = t31;

    // 0x142a9f7f3: and r8d, r9d
    r8 = t32;

    // 0x142a9f7f6: mov r13, rdi
    r13 = v3604;

    // 0x142a9f7fd: mov rdx, rax
    rdx = v3468;

    // 0x142a9f800: shr rdx, 0x15
    rdx = t33;

    // 0x142a9f804: mov r12d, edx
    r12 = t34;

    // 0x142a9f807: and r12d, r9d
    r12 = t35;

    // 0x142a9f817: add edx, r13d
    rdx = t36;

    // 0x142a9f81a: mov esi, edx
    rsi = t36;

    // 0x142a9f81c: shl rdx, 0x15
    rdx = t37;

    // 0x142a9f820: or r8, rdx
    r8 = t38;

    // 0x142a9f823: and esi, r9d
    rsi = t39;

    // 0x142a9f826: mov rbx, rdi
    rbx = v3604;

    // 0x142a9f82d: mov rcx, rax
    rcx = v3468;

    // 0x142a9f830: shr rcx, 0x2a
    rcx = t40;

    // 0x142a9f834: mov edx, ecx
    rdx = t41;

    // 0x142a9f836: and edx, r9d
    rdx = t42;

    // 0x142a9f85d: add ecx, r13d
    rcx = t43;

    // 0x142a9f860: mov esi, ecx
    rsi = t43;

    // 0x142a9f862: shl rcx, 0x2a
    rcx = t44;

    // 0x142a9f870: and r8, rbx
    r8 = t45;

    // 0x142a9f873: or r8, rcx
    r8 = t46;

    // 0x142a9f87a: shr rax, 0x3f
    rax = t47;

    // 0x142a9f87e: xor eax, edi
    rax = t48;

    // 0x142a9f880: and esi, r9d
    rsi = t49;

    // 0x142a9f885: seta cl
    rcx = t50;

    // 0x142a9f895: sete dl
    rdx = t51;

    // 0x142a9f898: and dl, r15b
    rdx = t52;

    // 0x142a9f89b: or dl, cl
    rdx = t52;

    // 0x142a9f89d: xor dl, al
    rdx = t53;

    // 0x142a9f89f: movzx eax, dl
    rax = t54;

    // 0x142a9f8a2: shl rax, 0x3f
    rax = t55;

    // 0x142a9f8a6: btr r8, 0x3f
    r8 = t56;

    // 0x142a9f8ab: or r8, rax
    r8 = t57;

    // 0x142a9f8b8: mov rax, r8
    rax = v3922;

    // 0x142a9f8bb: xor rax, rdi
    rax = t58;

    // 0x142a9f8be: imul rax, rdi
    rax = t59;

    // 0x142a9f8c2: mov rcx, rax
    rcx = v3940;

    // 0x142a9f8c5: shr rcx, 0x3c
    rcx = t60;

    // 0x142a9f8c9: mov r14, rax
    r14 = v3940;

    // 0x142a9f8cc: shr r14, 0x20
    r14 = t61;

    // 0x142a9f8d0: shr r14, cl
    r14 = t62;

    // 0x142a9f8dd: mov rsi, r8
    rsi = v3922;

    // 0x142a9f8e0: xor rsi, rdx
    rsi = t63;

    // 0x142a9f8e3: imul rsi, rdx
    rsi = t64;

    // 0x142a9f8e7: mov rcx, rsi
    rcx = v3980;

    // 0x142a9f8ea: shr rcx, 0x3c
    rcx = t65;

    // 0x142a9f8ee: mov rbx, rsi
    rbx = v3980;

    // 0x142a9f8f1: shr rbx, 0x20
    rbx = t66;

    // 0x142a9f8f5: shr rbx, cl
    rbx = t67;

    // 0x142a9f8f8: xor r14, rax
    r14 = t68;

    // 0x142a9f8fb: xor rbx, rsi
    rbx = t69;

    // 0x142a9f8fe: imul rbx, rdx
    rbx = t70;

    // 0x142a9f902: imul r14, rdi
    r14 = t71;

    // 0x142a9f906: xor r14, rbx
    r14 = t72;

    // 0x142a9f913: xor rax, r14
    rax = t73;

    // 0x142a9f920: mov rsi, r8
    rsi = v3922;

    // 0x142a9f923: xor rsi, rdx
    rsi = t74;

    // 0x142a9f926: imul rsi, rdx
    rsi = t75;

    // 0x142a9f92a: mov rcx, rsi
    rcx = v4058;

    // 0x142a9f92d: shr rcx, 0x3c
    rcx = t76;

    // 0x142a9f931: mov rdi, rsi
    rdi = v4058;

    // 0x142a9f934: shr rdi, 0x20
    rdi = t77;

    // 0x142a9f938: shr rdi, cl
    rdi = t78;

    // 0x142a9f93b: xor rdi, rsi
    rdi = t79;

    // 0x142a9f93e: imul rdi, rdx
    rdi = t80;

    // 0x142a9f942: xor rdi, rbx
    rdi = t81;

    // 0x142a9f94f: xor rdx, rdi
    rdx = t82;

    // 0x142a9f95c: xor r8, rsi
    r8 = t83;

    // 0x142a9f95f: imul r8, rsi
    r8 = t84;

    // 0x142a9f963: mov rcx, r8
    rcx = v4123;

    // 0x142a9f966: shr rcx, 0x3c
    rcx = t85;

    // 0x142a9f96a: mov rdi, r8
    rdi = v4123;

    // 0x142a9f96d: shr rdi, 0x20
    rdi = t86;

    // 0x142a9f971: shr rdi, cl
    rdi = t87;

    // 0x142a9f974: or rdx, rax
    rdx = t88;

    // 0x142a9f977: xor rdi, r8
    rdi = t89;

    // 0x142a9f97a: imul rdi, rsi
    rdi = t90;

    // 0x142a9f97e: xor rdi, rbx
    rdi = t91;

    // 0x142a9f98b: xor rax, rdi
    rax = t92;

    // 0x142a9f990: or rax, rdx
    rax = t93;

    // 0x142a9f993: setne cl
    rcx = t94;

    // 0x142a9f996: lea eax, [rcx*2 + 1]
    rax = t95;

    // 0x142a9f9a1: sete dl
    rdx = t96;

    // 0x142a9f9a4: shl edx, 0x15
    rdx = t97;

    // 0x142a9f9a7: lea ebx, [rdx + rcx*2]
    rbx = t98;

    // 0x142a9f9aa: inc ebx
    rbx = t99;

    // 0x142a9f9b9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3524;

    // 0x142a9f9d4: mov r13, qword ptr [rbp - 0x40]
    r13 = v2818;

    // 0x142a9f9e9: sub rax, rcx
    rax = v4287;

    // 0x142a9f9ef: add rsi, rcx
    rsi = v4303;

    // 0x142a9f9f2: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x142a9f9fa: add rsi, rax
    rsi = v4311;

    // 0x142a9fa0b: mov r12, r10
    r12 = v3443;

    // 0x142a9fa28: sub rax, r11
    rax = v4373;

    // 0x142a9fa2e: mov rdi, rdx
    rdi = v4249;

    // 0x142a9fa31: add rcx, r11
    rcx = v4393;

    // 0x142a9fa38: add rcx, rax
    rcx = v4403;

    // 0x142a9fa59: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2842;

    // 0x142a9fa68: sub rax, rdx
    rax = v4463;

    // 0x142a9fa73: add rcx, rdx
    rcx = v4487;

    // 0x142a9fa76: add rcx, rax
    rcx = v4495;

    // 0x142a9fa97: mov r14, qword ptr [rbp - 0x10]
    r14 = v3094;

    // 0x142a9fa9b: mov rsi, r14
    rsi = v4533;

    // 0x142a9faa5: mov rcx, rsi
    rcx = v4544;

    // 0x142a9faac: mov r9, rsi
    r9 = v4544;

    // 0x142a9fade: mov rsi, r14
    rsi = v4533;

    // 0x142a9fae8: mov rcx, rsi
    rcx = v4624;

    // 0x142a9faef: mov r11, rsi
    r11 = v4624;

    // 0x142a9fb03: mov rdi, r14
    rdi = v4533;

    // 0x142a9fb0d: mov rcx, rdi
    rcx = v4664;

    // 0x142a9fb14: mov r10, rdi
    r10 = v4664;

    // 0x142a9fb46: mov rdx, r14
    rdx = v4533;

    // 0x142a9fb50: mov rcx, rdx
    rcx = v4742;

    // 0x142a9fb57: mov rdi, rdx
    rdi = v4742;

    // 0x142a9fb89: sub r8d, ebx
    r8 = t100;

    // 0x142a9fb8c: add r8d, 0x72d2f91
    r8 = t101;

    // 0x142a9fb97: add r8d, ebx
    r8 = t99;

    // 0x142a9fbc0: mov rsi, r14
    rsi = v4533;

    // 0x142a9fbca: mov rcx, rsi
    rcx = v4903;

    // 0x142a9fbd1: mov r10, rsi
    r10 = v4903;

    // 0x142a9fbf7: mov r10, rdx
    r10 = v4967;

    // 0x142a9fc04: mov rsi, r14
    rsi = v4533;

    // 0x142a9fc0e: mov rcx, rsi
    rcx = v4982;

    // 0x142a9fc15: mov r9, rsi
    r9 = v4982;

    // 0x142a9fc22: mov r15, r10
    r15 = v5011;

    // 0x142a9fc3a: mov rsi, r14
    rsi = v4533;

    // 0x142a9fc44: mov rcx, rsi
    rcx = v5053;

    // 0x142a9fc4b: mov r11, rsi
    r11 = v5053;

    // 0x142a9fc52: shr r11, cl
    r11 = v5068;

    // 0x142a9fc76: mov r11, r14
    r11 = v4533;

    // 0x142a9fc80: mov rcx, r11
    rcx = v5120;

    // 0x142a9fc87: mov rdx, r11
    rdx = v5120;

    // 0x142a9fca5: mov r11, r14
    r11 = v4533;

    // 0x142a9fcaf: mov rcx, r11
    rcx = v5178;

    // 0x142a9fcb6: mov rbx, r11
    rbx = v5178;

    // 0x142a9fd0a: sub r10, rax
    r10 = v5287;

    // 0x142a9fd0d: imul r10, rsi
    r10 = v5289;

    // 0x142a9fd25: mov rsi, r14
    rsi = v4533;

    // 0x142a9fd2f: mov rcx, rsi
    rcx = v5328;

    // 0x142a9fd36: mov rbx, rsi
    rbx = v5328;

    // 0x142a9fd51: add r10, rax
    r10 = v5297;

    // 0x142a9fd54: mov rcx, rbx
    rcx = v5368;

    // 0x142a9fd78: add rax, r10
    rax = v5386;

    // 0x142a9fd8d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3455;

    // 0x142a9fd91: mov rsi, rdi
    rsi = v5468;

    // 0x142a9fd94: xor rsi, rdx
    rsi = t102;

    // 0x142a9fd97: imul rsi, rdx
    rsi = t103;

    // 0x142a9fd9b: mov rcx, rsi
    rcx = v5479;

    // 0x142a9fd9e: shr rcx, 0x3c
    rcx = t104;

    // 0x142a9fda2: mov r10, rsi
    r10 = v5479;

    // 0x142a9fda5: shr r10, 0x20
    r10 = t105;

    // 0x142a9fda9: shr r10, cl
    r10 = t106;

    // 0x142a9fdca: sub r9, r13
    r9 = v5524;

    // 0x142a9fdcd: xor r10, rsi
    r10 = t107;

    // 0x142a9fdd0: imul r10, rdx
    r10 = t108;

    // 0x142a9fdde: mov r11, rdi
    r11 = v5468;

    // 0x142a9fde1: xor r11, rdx
    r11 = t109;

    // 0x142a9fde4: imul r11, rdx
    r11 = t110;

    // 0x142a9fde8: mov rcx, r11
    rcx = v5562;

    // 0x142a9fdeb: shr rcx, 0x3c
    rcx = t111;

    // 0x142a9fdef: mov rsi, r11
    rsi = v5562;

    // 0x142a9fdf2: shr rsi, 0x20
    rsi = t112;

    // 0x142a9fdf6: shr rsi, cl
    rsi = t113;

    // 0x142a9fdf9: xor rsi, r11
    rsi = t114;

    // 0x142a9fdfc: imul rsi, rdx
    rsi = t115;

    // 0x142a9fe00: xor r10, rsi
    r10 = t116;

    // 0x142a9fe0d: xor rdx, r10
    rdx = t117;

    // 0x142a9fe1a: mov r11, rdi
    r11 = v5468;

    // 0x142a9fe1d: xor r11, r10
    r11 = t118;

    // 0x142a9fe20: imul r11, r10
    r11 = t119;

    // 0x142a9fe24: mov rcx, r11
    rcx = v5629;

    // 0x142a9fe27: shr rcx, 0x3c
    rcx = t120;

    // 0x142a9fe2b: mov rbx, r11
    rbx = v5629;

    // 0x142a9fe2e: shr rbx, 0x20
    rbx = t121;

    // 0x142a9fe32: shr rbx, cl
    rbx = t122;

    // 0x142a9fe35: xor rbx, r11
    rbx = t123;

    // 0x142a9fe38: imul rbx, r10
    rbx = t124;

    // 0x142a9fe3c: xor rbx, rsi
    rbx = t125;

    // 0x142a9fe49: xor rcx, rbx
    rcx = t126;

    // 0x142a9fe62: or rcx, rdx
    rcx = t127;

    // 0x142a9fe65: sete bl
    rbx = t128;

    // 0x142a9fe72: mov r10, rdi
    r10 = v5468;

    // 0x142a9fe75: xor r10, rdx
    r10 = t129;

    // 0x142a9fe78: imul r10, rdx
    r10 = t130;

    // 0x142a9fe7c: mov rcx, r10
    rcx = v5733;

    // 0x142a9fe7f: shr rcx, 0x3c
    rcx = t131;

    // 0x142a9fe83: mov r11, r10
    r11 = v5733;

    // 0x142a9fe86: shr r11, 0x20
    r11 = t132;

    // 0x142a9fe8a: shr r11, cl
    r11 = t133;

    // 0x142a9fe97: mov r12, qword ptr [rbp - 0x30]
    r12 = v3415;

    // 0x142a9fe9f: xor r11, r10
    r11 = t134;

    // 0x142a9fea2: imul r11, rdx
    r11 = t135;

    // 0x142a9fea9: xor r11, rsi
    r11 = t136;

    // 0x142a9febb: sete dl
    rdx = t137;

    // 0x142a9febe: mov r10, rdx
    r10 = v5815;

    // 0x142a9fecb: mov r11, rdi
    r11 = v5468;

    // 0x142a9fece: xor r11, rdx
    r11 = t138;

    // 0x142a9fed1: imul r11, rdx
    r11 = t139;

    // 0x142a9fed5: mov rcx, r11
    rcx = v5830;

    // 0x142a9fed8: shr rcx, 0x3c
    rcx = t140;

    // 0x142a9fedc: mov rdi, r11
    rdi = v5830;

    // 0x142a9fedf: shr rdi, 0x20
    rdi = t141;

    // 0x142a9fee3: shr rdi, cl
    rdi = t142;

    // 0x142a9feec: mov r12, r10
    r12 = v5861;

    // 0x142a9feef: xor rdi, r11
    rdi = t143;

    // 0x142a9fef2: imul rdi, rdx
    rdi = t144;

    // 0x142a9fef6: xor rdi, rsi
    rdi = t145;

    // 0x142a9fefd: mov rdx, rdi
    rdx = v5881;

    // 0x142a9ff00: sub rdx, rax
    rdx = t146;

    // 0x142a9ff03: sub rdx, r13
    rdx = v5901;

    // 0x142a9ff06: sub rdx, r9
    rdx = v5909;

    // 0x142a9ff25: mov r11, rcx
    r11 = v5927;

    // 0x142a9ff28: mov r8, rcx
    r8 = v5927;

    // 0x142a9ff2b: xor r11, rdi
    r11 = v5931;

    // 0x142a9ff32: mov rcx, r11
    rcx = v5944;

    // 0x142a9ff39: mov rsi, r11
    rsi = v5944;

    // 0x142a9ff40: shr rsi, cl
    rsi = v5959;

    // 0x142a9ff4d: add r10, rdx
    r10 = t147;

    // 0x142a9ff61: mov rdi, r8
    rdi = v5935;

    // 0x142a9ff64: xor rdi, rdx
    rdi = v5994;

    // 0x142a9ff6b: mov rcx, rdi
    rcx = v6005;

    // 0x142a9ff72: mov r11, rdi
    r11 = v6005;

    // 0x142a9ff9d: mov r11, r8
    r11 = v5935;

    // 0x142a9ffa0: xor r11, rdi
    r11 = v6061;

    // 0x142a9ffa7: mov rcx, r11
    rcx = v6072;

    // 0x142a9ffae: mov rbx, r11
    rbx = v6072;

    // 0x142a9ffdd: mov rdx, r8
    rdx = v5935;

    // 0x142a9fff1: xor rdx, r11
    rdx = v6165;

    // 0x142a9fff8: mov rcx, rdx
    rcx = v6174;

    // 0x142a9ffff: mov rdi, rdx
    rdi = v6174;

    // 0x142aa0023: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3075;

    // 0x142aa003f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4325;

    // 0x142aa0055: mov rbx, rdi
    rbx = v6256;

    // 0x142aa0062: xor r8, rdi
    r8 = v6265;

    // 0x142aa0069: mov rcx, r8
    rcx = v6274;

    // 0x142aa0070: mov r11, r8
    r11 = v6274;

    // 0x142aa0088: mov rcx, r11
    rcx = v6314;

    // 0x142aa008e: sub rcx, r13
    rcx = v6334;

    // 0x142aa0091: sub rcx, r9
    rcx = v6342;

    // 0x142aa0094: sub rcx, r10
    rcx = v6350;

    // 0x142aa00ab: add rax, r13
    rax = v6376;

    // 0x142aa00ae: add rax, r9
    rax = v6384;

    // 0x142aa00b1: add rax, r10
    rax = v6392;

    // 0x142aa00c5: mov rdi, rbx
    rdi = v6263;

    // 0x142aa00cc: add rcx, rsi
    rcx = v6410;

    // 0x142aa00d3: mov rax, qword ptr [rbp - 0xb8]
    rax = v4346;

    // 0x142aa00e6: mov rax, r14
    rax = v6248;

    // 0x142aa00f2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2900;

    // 0x142aa00f6: or rsi, rcx
    rsi = v6495;

    // 0x142aa00f9: mov r8, rcx
    r8 = v6488;

    // 0x142aa00fc: or r8, qword ptr [rbp - 0xa0]
    r8 = v2972;

    // 0x142aa0103: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3498;

    // 0x142aa010a: sub rcx, rax
    rcx = v6513;

    // 0x142aa010d: or r8, qword ptr [rbp - 0x50]
    r8 = v5453;

    // 0x142aa0111: mov rbx, r8
    rbx = v6523;

    // 0x142aa0114: mov r11, r8
    r11 = v6523;

    // 0x142aa0117: mov r8, qword ptr [rbp - 0x40]
    r8 = v5696;

    // 0x142aa011b: or rbx, r8
    rbx = v6534;

    // 0x142aa011e: mov r10, r12
    r10 = v5868;

    // 0x142aa0121: or r10, rdi
    r10 = v6422;

    // 0x142aa0124: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5416;

    // 0x142aa0128: or rbx, rdi
    rbx = v6552;

    // 0x142aa0132: mov r9, r10
    r9 = v6545;

    // 0x142aa0135: or r9, rbx
    r9 = v6554;

    // 0x142aa0143: add rcx, rax
    rcx = v6479;

    // 0x142aa0157: mov rax, qword ptr [rbp - 0x10]
    rax = v3094;

    // 0x142aa015f: sub rax, rdx
    rax = v6617;

    // 0x142aa0162: or r11, rdi
    r11 = v6552;

    // 0x142aa0170: sub r15, rdx
    r15 = v6619;

    // 0x142aa0177: sub r15, rax
    r15 = v6653;

    // 0x142aa0181: mov rax, r10
    rax = v6545;

    // 0x142aa0184: or rax, r8
    rax = v6534;

    // 0x142aa018b: add r15, rcx
    r15 = v6661;

    // 0x142aa0198: imul rcx, qword ptr [rbp - 0x88]
    rcx = t148;

    // 0x142aa01a0: or rsi, r10
    rsi = v6497;

    // 0x142aa01a3: imul rsi, qword ptr [rbp - 0x90]
    rsi = v3392;

    // 0x142aa01ab: add rsi, rcx
    rsi = t149;

    // 0x142aa01bc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3337;

    // 0x142aa01c3: imul rdx, rcx
    rdx = t150;

    // 0x142aa01cb: add rdx, rcx
    rdx = v6741;

    // 0x142aa01d8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3550;

    // 0x142aa01df: or ecx, edx
    rcx = t151;

    // 0x142aa01e1: lea esi, [r14 + rdx]
    rsi = t152;

    // 0x142aa01e5: mov r13, r14
    r13 = v6248;

    // 0x142aa01e8: mov eax, esi
    rax = t152;

    // 0x142aa01ec: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3563;

    // 0x142aa01f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3511;

    // 0x142aa01f7: sub rdi, rcx
    rdi = t153;

    // 0x142aa01fe: add rdi, rcx
    rdi = v6797;

    // 0x142aa0205: mov edi, edx
    rdi = t154;

    // 0x142aa0207: mov r8, rdx
    r8 = v6772;

    // 0x142aa020f: and edi, ecx
    rdi = t155;

    // 0x142aa0211: and eax, ecx
    rax = t156;

    // 0x142aa021a: mov rdx, r14
    rdx = v6248;

    // 0x142aa0221: mov rcx, r8
    rcx = v6835;

    // 0x142aa0224: mov r11, r8
    r11 = v6835;

    // 0x142aa0227: shr rcx, 0x15
    rcx = t157;

    // 0x142aa022b: mov r8d, ecx
    r8 = t158;

    // 0x142aa022e: and r8d, ebx
    r8 = t159;

    // 0x142aa0231: lea r9d, [rdx + rcx]
    r9 = t160;

    // 0x142aa0235: or ecx, edx
    rcx = t161;

    // 0x142aa0244: seta dil
    rdi = t162;

    // 0x142aa024b: add r9d, r14d
    r9 = t160;

    // 0x142aa024e: mov ebx, r9d
    rbx = t160;

    // 0x142aa0254: sub r9d, edi
    r9 = t163;

    // 0x142aa0257: mov edi, r9d
    rdi = t163;

    // 0x142aa025a: shl r9, 0x15
    r9 = t164;

    // 0x142aa025e: or rsi, r9
    rsi = v6976;

    // 0x142aa0266: and ebx, eax
    rbx = t165;

    // 0x142aa0268: and edi, eax
    rdi = t166;

    // 0x142aa026a: mov r10, r11
    r10 = v6875;

    // 0x142aa026d: mov r12, r11
    r12 = v6875;

    // 0x142aa0270: shr r10, 0x2a
    r10 = t167;

    // 0x142aa0274: mov r9d, r10d
    r9 = t168;

    // 0x142aa0277: and r9d, eax
    r9 = t169;

    // 0x142aa027e: mov r9, r13
    r9 = v6785;

    // 0x142aa028c: lea eax, [r9 + r10]
    rax = t170;

    // 0x142aa0290: or r10d, r9d
    r10 = t171;

    // 0x142aa02cc: mov r9, qword ptr [rbp - 0x70]
    r9 = v4415;

    // 0x142aa02db: seta r14b
    r14 = t172;

    // 0x142aa02df: mov edi, dword ptr [rbp - 0x10]
    rdi = t173;

    // 0x142aa02e2: add ecx, edi
    rcx = t174;

    // 0x142aa02e4: neg ecx
    rcx = t175;

    // 0x142aa02ef: sete r9b
    r9 = t176;

    // 0x142aa02fd: and rsi, rcx
    rsi = t177;

    // 0x142aa0300: mov ebx, r9d
    rbx = t178;

    // 0x142aa0303: and ebx, edi
    rbx = t179;

    // 0x142aa0305: or ebx, r14d
    rbx = t180;

    // 0x142aa0308: add eax, edx
    rax = t170;

    // 0x142aa030a: mov edi, eax
    rdi = t170;

    // 0x142aa0311: and edi, ecx
    rdi = t181;

    // 0x142aa0316: sub eax, ebx
    rax = t182;

    // 0x142aa0318: and ecx, eax
    rcx = t183;

    // 0x142aa031d: shl rax, 0x2a
    rax = t184;

    // 0x142aa0321: or rsi, rax
    rsi = t185;

    // 0x142aa0324: mov rax, r12
    rax = v7010;

    // 0x142aa0327: shr rax, 0x3f
    rax = t186;

    // 0x142aa032f: mov ecx, eax
    rcx = t187;

    // 0x142aa0331: xor cl, r13b
    rcx = t188;

    // 0x142aa0334: or al, r13b
    rax = v7299;

    // 0x142aa0337: xor al, cl
    rax = t189;

    // 0x142aa034a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4503;

    // 0x142aa0351: mov r12, qword ptr [rbp - 0x120]
    r12 = v4583;

    // 0x142aa037c: xor dl, al
    rdx = t190;

    // 0x142aa0381: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3146;

    // 0x142aa0388: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6435;

    // 0x142aa038f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6596;

    // 0x142aa039a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6813;

    // 0x142aa03a6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6720;

    // 0x142aa03ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6751;

    // 0x142aa03bc: seta al
    rax = t191;

    // 0x142aa03bf: and r9b, byte ptr [rbp - 0x10]
    r9 = t192;

    // 0x142aa03c3: or r14b, r9b
    r14 = t193;

    // 0x142aa03c6: add ebx, r10d
    rbx = t194;

    // 0x142aa03c9: neg ebx
    rbx = t195;

    // 0x142aa03d1: sete cl
    rcx = t196;

    // 0x142aa03d4: and cl, r14b
    rcx = t197;

    // 0x142aa03d7: or cl, al
    rcx = t198;

    // 0x142aa03d9: xor cl, dl
    rcx = t199;

    // 0x142aa03db: movzx eax, cl
    rax = t200;

    // 0x142aa03de: shl rax, 0x3f
    rax = t201;

    // 0x142aa03e2: btr rsi, 0x3f
    rsi = t202;

    // 0x142aa03e7: or rsi, rax
    rsi = t203;

    // 0x142aa03f4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3537;

    // 0x142aa03fb: imul rax, rcx
    rax = t204;

    // 0x142aa03ff: sub rcx, rsi
    rcx = t205;

    // 0x142aa0402: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6554;

    // 0x142aa040d: sub rax, rsi
    rax = t206;

    // 0x142aa0410: lea rdx, [rdi + rsi]
    rdx = v7582;

    // 0x142aa0414: sub rax, rdi
    rax = v7611;

    // 0x142aa0417: sub rcx, rdi
    rcx = v7597;

    // 0x142aa041a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5868;

    // 0x142aa0422: add rdx, rax
    rdx = v7619;

    // 0x142aa0425: sub rcx, rax
    rcx = v7629;

    // 0x142aa0428: mov r8, qword ptr [rbp - 0x38]
    r8 = v6263;

    // 0x142aa0430: add rcx, rdx
    rcx = v7643;

    // 0x142aa0444: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2794;

    // 0x142aa044f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4233;

    // 0x142aa0456: sub rcx, rdx
    rcx = t207;

    // 0x142aa0461: add rcx, rdx
    rcx = v7692;

    // 0x142aa0475: sub rdx, rcx
    rdx = t208;

    // 0x142aa0482: add rsi, rdx
    rsi = t209;

    // 0x142aa0485: mov r14, qword ptr [rbp - 0x40]
    r14 = v5696;

    // 0x142aa048d: sub rax, rcx
    rax = t210;

    // 0x142aa0490: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5935;

    // 0x142aa0497: sub rdx, rcx
    rdx = t210;

    // 0x142aa049a: add rcx, rsi
    rcx = v7706;

    // 0x142aa049d: sub rax, rsi
    rax = v7747;

    // 0x142aa04a0: sub rdx, rsi
    rdx = v7757;

    // 0x142aa04a7: add rcx, rax
    rcx = v7765;

    // 0x142aa04aa: sub rdx, rax
    rdx = v7781;

    // 0x142aa04b1: add rdx, rcx
    rdx = v7793;

    // 0x142aa04c9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5011;

    // 0x142aa04d1: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5368;

    // 0x142aa04d8: sub rsi, rcx
    rsi = v7848;

    // 0x142aa04e8: mov rax, qword ptr [rbp - 0x48]
    rax = v5416;

    // 0x142aa04f0: add rdi, rcx
    rdi = v7844;

    // 0x142aa050b: add rdx, rcx
    rdx = v7888;

    // 0x142aa050e: imul rdx, qword ptr [rbp - 0x78]
    rdx = v7890;

    // 0x142aa0539: sub r9, rdi
    r9 = v7946;

    // 0x142aa053c: mov r8, qword ptr [rbp - 0x50]
    r8 = v5453;

    // 0x142aa0544: sub rcx, rdx
    rcx = v7913;

    // 0x142aa0562: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3563;

    // 0x142aa0569: sub rbx, rdx
    rbx = t211;

    // 0x142aa057e: sub r11, r10
    r11 = v8002;

    // 0x142aa0585: sub rcx, rsi
    rcx = v7962;

    // 0x142aa0599: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3550;

    // 0x142aa05b2: add r15, r13
    r15 = v8038;

    // 0x142aa05bf: imul r12, r13
    r12 = t212;

    // 0x142aa05d1: add r13, r12
    r13 = v8060;

    // 0x142aa05dc: add r13, r15
    r13 = v8050;

    // 0x142aa05df: mov rax, qword ptr [rbp - 0xd0]
    rax = v3146;

    // 0x142aa05f7: imul r14, rdx
    r14 = t213;

    // 0x142aa05fb: sub r14, rbx
    r14 = v8105;

    // 0x142aa05fe: mov r15, qword ptr [rbp - 0x30]
    r15 = v5868;

    // 0x142aa0606: add r14, rbx
    r14 = v7996;

    // 0x142aa0609: add rdx, r14
    rdx = v7986;

    // 0x142aa060f: mov r12, qword ptr [rbp - 0x38]
    r12 = v6263;

    // 0x142aa0617: add r14, rdx
    r14 = v8131;

    // 0x142aa0621: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3587;

    // 0x142aa0628: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7151;

    // 0x142aa062f: sub rbx, rdx
    rbx = v8172;

    // 0x142aa063a: add rbx, rdx
    rbx = v8174;

    // 0x142aa0644: mov rdx, rax
    rdx = v8090;

    // 0x142aa0647: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5881;

    // 0x142aa064b: sub rbx, rdi
    rbx = v8209;

    // 0x142aa064e: sub rbx, r9
    rbx = v8211;

    // 0x142aa0651: sub rbx, r11
    rbx = v8219;

    // 0x142aa0654: mov r14, rbx
    r14 = v8227;

    // 0x142aa0661: add rbx, r14
    rbx = t214;

    // 0x142aa0664: mov r14, qword ptr [rbp - 0x60]
    r14 = v6314;

    // 0x142aa0668: sub r14, rdi
    r14 = v8247;

    // 0x142aa066b: sub r14, r9
    r14 = v8249;

    // 0x142aa0672: sub r14, r11
    r14 = v8257;

    // 0x142aa0675: sub r14, rbx
    r14 = v8269;

    // 0x142aa0685: add r10, qword ptr [rbp - 0xe8]
    r10 = v3485;

    // 0x142aa068c: add r10, r11
    r10 = v8295;

    // 0x142aa068f: add r10, rbx
    r10 = v8303;

    // 0x142aa06a3: add r9, rax
    r9 = v8321;

    // 0x142aa06ad: sub rcx, r8
    rcx = v8016;

    // 0x142aa06cb: mov r10, qword ptr [rbp - 0x58]
    r10 = v5011;

    // 0x142aa06d3: sub rcx, rax
    rcx = v8352;

    // 0x142aa06dd: add r10, qword ptr [rbp - 0xd8]
    r10 = v3524;

    // 0x142aa06e8: add r10, qword ptr [rbp - 0x20]
    r10 = v8410;

    // 0x142aa06ec: add r10, rsi
    r10 = v8418;

    // 0x142aa06ef: add r10, r8
    r10 = v8426;

    // 0x142aa06f2: add r10, rax
    r10 = v8434;

    // 0x142aa06f5: add r10, rcx
    r10 = v8442;

    // 0x142aa0709: mov r12, rdx
    r12 = v8207;

    // 0x142aa0713: pop rbp
    rbp = v2057;

    // 0x14039f45c: mov rsp, r12
    rsp = v8476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7441;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7454;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6695;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7478;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7491;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7665;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7813;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8082;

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
    rbx = v8153;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8188;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8510;

    // 0x14014ff7b: mov rax, rcx
    rax = v8504;

    // 0x14014ff88: mov r10, rsi
    r10 = v8638;

    // 0x14014ff8b: imul r10, r8
    r10 = t215;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8646;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t216;

    // 0x14014ff96: mov rcx, r10
    rcx = v8646;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t217;

    // 0x14014ff9d: shr rbx, cl
    rbx = t218;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8560;

    // 0x14014ffa3: xor rbx, r10
    rbx = t219;

    // 0x14014ffa6: imul rbx, r8
    rbx = t220;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t221;

    // 0x14014ffb1: or rax, r9
    rax = v8534;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t222;

    // 0x14014ffc9: neg rcx
    rcx = t223;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t224;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t225;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t226;

    // 0x14014fff8: imul rdx, rbx
    rdx = t227;

    // 0x140150003: sub r9, rdx
    r9 = t228;

    // 0x140150006: mov rdx, rax
    rdx = v8702;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x1403a03ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14270e6c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14270e6d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a9f540: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a9f55b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x142a9f57d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x142a9f58e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2842;

    // 0x142a9f5b2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xdf52ebdbcaa88ddb;

    // 0x142a9f5b9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2900;

    // 0x142a9f5c7: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xdf52ebdbcaa88ddc;

    // 0x142a9f5dc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1dac3a61aaa8fda4;

    // 0x142a9f5e3: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x142a9f5f2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1dac3a61aaa8fda3;

    // 0x142a9f5f9: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2972;

    // 0x142a9f607: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142a9f60e: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2998;

    // 0x142a9f62a: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x142a9f631: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3075;

    // 0x142a9f63a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3094;

    // 0x142a9f65e: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t313;

    // 0x142a9f667: and r8d, eax
    *(bytes<0>*)<sym> = t314;

    // 0x142a9f683: cmp r15d, r8d
    *(bytes<0>*)<sym> = t315;

    // 0x142a9f689: add r14d, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x142a9f68c: add r12d, r14d
    *(bytes<0>*)<sym> = t317;

    // 0x142a9f68f: and eax, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x142a9f6a7: cmp r13d, eax
    *(bytes<0>*)<sym> = t319;

    // 0x142a9f6ad: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t320;

    // 0x142a9f6cc: movzx eax, bl
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x142a9f6d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v3308;

    // 0x142a9f6f4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t330;
    *(uint8_t*)0x7fff001fed9e = t331;
    *(uint8_t*)0x7fff001fed9d = t332;
    *(uint8_t*)0x7fff001fed9c = t333;
    *(uint8_t*)0x7fff001fed9b = t334;
    *(uint8_t*)0x7fff001fed9a = t335;
    *(uint8_t*)0x7fff001fed99 = t336;
    *(uint64_t*)0x7fff001fed98 = v3337;

    // 0x142a9f72a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v3392;

    // 0x142a9f738: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v3415;

    // 0x142a9f760: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v3455;

    // 0x142a9f76e: mov ecx, eax
    *(bytes<0>*)<sym> = t358;

    // 0x142a9f770: and ecx, r9d
    *(bytes<0>*)<sym> = t359;

    // 0x142a9f776: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xc8;
    *(uint8_t*)0x7fff001fed4e = 0x4a;
    *(uint8_t*)0x7fff001fed4d = 0xe0;
    *(uint8_t*)0x7fff001fed4c = 0xcf;
    *(uint8_t*)0x7fff001fed4b = 0xee;
    *(uint8_t*)0x7fff001fed4a = 0x4d;
    *(uint8_t*)0x7fff001fed49 = 0x61;
    *(uint64_t*)0x7fff001fed48 = v3485;

    // 0x142a9f781: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t360;
    *(uint8_t*)0x7fff001fed8e = t361;
    *(uint8_t*)0x7fff001fed8d = t362;
    *(uint8_t*)0x7fff001fed8c = t363;
    *(uint8_t*)0x7fff001fed8b = t364;
    *(uint8_t*)0x7fff001fed8a = t365;
    *(uint8_t*)0x7fff001fed89 = t366;
    *(uint64_t*)0x7fff001fed88 = v3498;

    // 0x142a9f78c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t367;
    *(uint8_t*)0x7fff001fee16 = t368;
    *(uint8_t*)0x7fff001fee15 = t369;
    *(uint8_t*)0x7fff001fee14 = t370;
    *(uint8_t*)0x7fff001fee13 = t371;
    *(uint8_t*)0x7fff001fee12 = t372;
    *(uint8_t*)0x7fff001fee11 = t373;
    *(uint64_t*)0x7fff001fee10 = v3511;

    // 0x142a9f797: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3524;

    // 0x142a9f7a5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t374;
    *(uint8_t*)0x7fff001fecfe = t375;
    *(uint8_t*)0x7fff001fecfd = t376;
    *(uint8_t*)0x7fff001fecfc = t377;
    *(uint8_t*)0x7fff001fecfb = t378;
    *(uint8_t*)0x7fff001fecfa = t379;
    *(uint8_t*)0x7fff001fecf9 = t380;
    *(uint64_t*)0x7fff001fecf8 = v3537;

    // 0x142a9f7b3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t381;
    *(uint8_t*)0x7fff001fed76 = t382;
    *(uint8_t*)0x7fff001fed75 = t383;
    *(uint8_t*)0x7fff001fed74 = t384;
    *(uint8_t*)0x7fff001fed73 = t385;
    *(uint8_t*)0x7fff001fed72 = t386;
    *(uint8_t*)0x7fff001fed71 = t387;
    *(uint64_t*)0x7fff001fed70 = v3550;

    // 0x142a9f7c1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v3563;

    // 0x142a9f7c8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3146;

    // 0x142a9f7d6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t395;
    *(uint8_t*)0x7fff001fecf6 = t396;
    *(uint8_t*)0x7fff001fecf5 = t397;
    *(uint8_t*)0x7fff001fecf4 = t398;
    *(uint8_t*)0x7fff001fecf3 = t399;
    *(uint8_t*)0x7fff001fecf2 = t400;
    *(uint8_t*)0x7fff001fecf1 = t401;
    *(uint64_t*)0x7fff001fecf0 = v3587;

    // 0x142a9f7ef: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t358;

    // 0x142a9f7f3: and r8d, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x142a9f804: mov r12d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x142a9f807: and r12d, r9d
    *(bytes<0>*)<sym> = t404;

    // 0x142a9f80d: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a9f817: add edx, r13d
    *(bytes<0>*)<sym> = t403;

    // 0x142a9f823: and esi, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x142a9f834: mov edx, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x142a9f836: and edx, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x142a9f83c: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a9f846: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a9f85d: add ecx, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x142a9f87e: xor eax, edi
    *(bytes<0>*)<sym> = t408;

    // 0x142a9f880: and esi, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x142a9f883: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a9f88e: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a9f89f: movzx eax, dl
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x142a9f996: lea eax, [rcx*2 + 1]
    *(bytes<0>*)<sym> = t412;

    // 0x142a9f99f: test eax, eax
    *(bytes<0>*)<sym> = v4202;

    // 0x142a9f9a4: shl edx, 0x15
    *(bytes<0>*)<sym> = t413;

    // 0x142a9f9a7: lea ebx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t414;

    // 0x142a9f9aa: inc ebx
    *(bytes<0>*)<sym> = t415;

    // 0x142a9f9fd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4325;

    // 0x142a9fa3b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xde;
    *(uint8_t*)0x7fff001fedc6 = 0x62;
    *(uint8_t*)0x7fff001fedc5 = 0x80;
    *(uint8_t*)0x7fff001fedc4 = 0xcf;
    *(uint64_t*)0x7fff001fedc0 = v4415;

    // 0x142a9fa79: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb6;
    *(uint8_t*)0x7fff001fed0e = 0x9;
    *(uint8_t*)0x7fff001fed0d = 0x5f;
    *(uint8_t*)0x7fff001fed0c = 0xdf;
    *(uint8_t*)0x7fff001fed0b = 0x28;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0x86;
    *(uint64_t*)0x7fff001fed08 = v4503;

    // 0x142a9fac6: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4583;

    // 0x142a9fb82: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t416;
    *(uint8_t*)0x7fff001fed06 = t417;
    *(uint8_t*)0x7fff001fed05 = t418;
    *(uint8_t*)0x7fff001fed04 = t419;
    *(uint8_t*)0x7fff001fed03 = t420;
    *(uint8_t*)0x7fff001fed02 = t421;
    *(uint8_t*)0x7fff001fed01 = t422;
    *(uint64_t*)0x7fff001fed00 = v4233;

    // 0x142a9fb89: sub r8d, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x142a9fb8c: add r8d, 0x72d2f91
    *(bytes<0>*)<sym> = t424;

    // 0x142a9fb9d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0x42;
    *(uint8_t*)0x7fff001fedb4 = 0xd2;
    *(uint8_t*)0x7fff001fedb3 = 0xce;
    *(uint8_t*)0x7fff001fedb2 = 0x17;
    *(uint8_t*)0x7fff001fedb1 = 0x79;
    *(uint64_t*)0x7fff001fedb0 = v4848;

    // 0x142a9fbf1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x959369d5318c02b9;

    // 0x142a9fc25: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5011;

    // 0x142a9fcee: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x9c;
    *(uint8_t*)0x7fff001fed7d = 0xa7;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0x52;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v4346;

    // 0x142a9fcfc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5269;

    // 0x142a9fd4a: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xfb;
    *(uint8_t*)0x7fff001fed1e = 0x48;
    *(uint8_t*)0x7fff001fed1d = 0x7c;
    *(uint8_t*)0x7fff001fed1c = 0x34;
    *(uint8_t*)0x7fff001fed1b = 0x3c;
    *(uint8_t*)0x7fff001fed1a = 0x3d;
    *(uint8_t*)0x7fff001fed19 = 0xa0;
    *(uint64_t*)0x7fff001fed18 = v5368;

    // 0x142a9fd6d: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5416;

    // 0x142a9fd7f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5453;

    // 0x142a9fe5a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5696;

    // 0x142a9fe9b: mov dword ptr [rcx + r12], r8d
    *(uint8_t*)0x23 = t420;
    *(uint8_t*)0x22 = t421;
    *(uint8_t*)0x21 = t422;
    *(uint8_t*)0x20 = t425;
    *(uint32_t*)0x20 = v4232;

    // 0x142a9feb8: cmp r11, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x142a9fef9: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t427;
    *(uint8_t*)0x7fff001fedce = t428;
    *(uint8_t*)0x7fff001fedcd = t429;
    *(uint8_t*)0x7fff001fedcc = t430;
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint64_t*)0x7fff001fedc8 = v5881;

    // 0x142a9ffd3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5868;

    // 0x142a9ffe0: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5935;

    // 0x142aa0020: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6757c821be043af7;

    // 0x142aa0084: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x75;
    *(uint8_t*)0x7fff001fedd6 = 0xa7;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0x75;
    *(uint8_t*)0x7fff001fedd3 = 0x48;
    *(uint8_t*)0x7fff001fedd2 = 0xba;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v6314;

    // 0x142aa00c8: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6263;

    // 0x142aa00cf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xd5;
    *(uint8_t*)0x7fff001fee1e = 0xf8;
    *(uint8_t*)0x7fff001fee1d = 0x67;
    *(uint8_t*)0x7fff001fee1c = 0xdc;
    *(uint8_t*)0x7fff001fee1b = 0xd3;
    *(uint8_t*)0x7fff001fee1a = 0x3e;
    *(uint8_t*)0x7fff001fee19 = 0xf7;
    *(uint64_t*)0x7fff001fee18 = v6435;

    // 0x142aa012b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6554;

    // 0x142aa013c: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6574;

    // 0x142aa0146: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6596;

    // 0x142aa0165: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6631;

    // 0x142aa017a: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6545;

    // 0x142aa01ae: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t434;
    *(uint8_t*)0x7fff001fee0e = t435;
    *(uint8_t*)0x7fff001fee0d = t436;
    *(uint8_t*)0x7fff001fee0c = t437;
    *(uint8_t*)0x7fff001fee0b = t438;
    *(uint8_t*)0x7fff001fee0a = t439;
    *(uint8_t*)0x7fff001fee09 = t440;
    *(uint64_t*)0x7fff001fee08 = v6720;

    // 0x142aa01ce: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t441;
    *(uint8_t*)0x7fff001feda6 = t442;
    *(uint8_t*)0x7fff001feda5 = t443;
    *(uint8_t*)0x7fff001feda4 = t444;
    *(uint8_t*)0x7fff001feda3 = t445;
    *(uint8_t*)0x7fff001feda2 = t446;
    *(uint8_t*)0x7fff001feda1 = t447;
    *(uint64_t*)0x7fff001feda0 = v6751;

    // 0x142aa01df: or ecx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x142aa01e1: lea esi, [r14 + rdx]
    *(bytes<0>*)<sym> = t448;

    // 0x142aa0201: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t449;
    *(uint8_t*)0x7fff001fee16 = t450;
    *(uint8_t*)0x7fff001fee15 = t451;
    *(uint8_t*)0x7fff001fee14 = t452;
    *(uint8_t*)0x7fff001fee13 = t453;
    *(uint8_t*)0x7fff001fee12 = t454;
    *(uint8_t*)0x7fff001fee11 = t455;
    *(uint64_t*)0x7fff001fee10 = v6813;

    // 0x142aa0205: mov edi, edx
    *(bytes<0>*)<sym> = t448;

    // 0x142aa020f: and edi, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x142aa0211: and eax, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x142aa022b: mov r8d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x142aa022e: and r8d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x142aa0231: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x142aa0235: or ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x142aa023a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0242: cmp esi, eax
    *(bytes<0>*)<sym> = t460;

    // 0x142aa0248: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t461;

    // 0x142aa0254: sub r9d, edi
    *(bytes<0>*)<sym> = t462;

    // 0x142aa0266: and ebx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x142aa0268: and edi, eax
    *(bytes<0>*)<sym> = t464;

    // 0x142aa0274: mov r9d, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x142aa0277: and r9d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x142aa027a: mov dword ptr [rbp - 4], r9d
    *(uint8_t*)0x7fff001fee2f = t467;
    *(uint8_t*)0x7fff001fee2e = t468;
    *(uint8_t*)0x7fff001fee2d = t469;
    *(uint8_t*)0x7fff001fee2c = t470;
    *(uint32_t*)0x7fff001fee2c = v7022;

    // 0x142aa0285: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7039;

    // 0x142aa028c: lea eax, [r9 + r10]
    *(bytes<0>*)<sym> = t465;

    // 0x142aa0290: or r10d, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x142aa0296: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa029d: mov dword ptr [rbp - 0xac], r14d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x142aa02aa: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa02c0: cmp edi, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x142aa02d4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7151;

    // 0x142aa02df: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t461;

    // 0x142aa02e2: add ecx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x142aa02e4: neg ecx
    *(bytes<0>*)<sym> = t473;

    // 0x142aa02e9: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t474;

    // 0x142aa0300: mov ebx, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x142aa0303: and ebx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x142aa0305: or ebx, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x142aa0311: and edi, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x142aa0316: sub eax, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x142aa0318: and ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x142aa031a: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t481;
    *(uint8_t*)0x7fff001fedc2 = t482;
    *(uint8_t*)0x7fff001fedc1 = t483;
    *(uint32_t*)0x7fff001fedc0 = v7268;

    // 0x142aa032f: mov ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x142aa0339: cmp dword ptr [rbp - 4], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa033c: seta byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142aa0358: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7353;

    // 0x142aa036d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa037e: cmp dword ptr [rbp - 0x70], edi
    *(bytes<0>*)<sym> = t485;

    // 0x142aa038c: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0xf8;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0xd3;
    *(uint8_t*)0x7fff001fee42 = 0x3e;
    *(uint8_t*)0x7fff001fee41 = 0xf7;
    *(uint64_t*)0x7fff001fee40 = v7428;

    // 0x142aa0396: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7441;

    // 0x142aa039e: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v7454;

    // 0x142aa03a2: mov qword ptr [r11 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6695;

    // 0x142aa03aa: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
    *(uint64_t*)0x7fff001fee90 = v7478;

    // 0x142aa03b5: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t500;
    *(uint8_t*)0x7fff001feece = t501;
    *(uint8_t*)0x7fff001feecd = t502;
    *(uint8_t*)0x7fff001feecc = t503;
    *(uint8_t*)0x7fff001feecb = t504;
    *(uint8_t*)0x7fff001feeca = t505;
    *(uint8_t*)0x7fff001feec9 = t506;
    *(uint64_t*)0x7fff001feec8 = v7491;

    // 0x142aa03c6: add ebx, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x142aa03c9: neg ebx
    *(bytes<0>*)<sym> = t508;

    // 0x142aa03cb: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t509;

    // 0x142aa03db: movzx eax, cl
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x142aa0433: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v7665;

    // 0x142aa04b4: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t519;
    *(uint8_t*)0x7fff001fef36 = t520;
    *(uint8_t*)0x7fff001fef35 = t521;
    *(uint8_t*)0x7fff001fef34 = t522;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v7813;

    // 0x142aa0513: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xd1;
    *(uint8_t*)0x7fff001fee0e = 0x25;
    *(uint8_t*)0x7fff001fee0d = 0xc6;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xeb;
    *(uint8_t*)0x7fff001fee0a = 0xa3;
    *(uint8_t*)0x7fff001fee09 = 0x3b;
    *(uint64_t*)0x7fff001fee08 = v7898;

    // 0x142aa052b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7931;

    // 0x142aa05e6: mov qword ptr [rax + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t523;
    *(uint8_t*)0x7fff001fef3e = t524;
    *(uint8_t*)0x7fff001fef3d = t525;
    *(uint8_t*)0x7fff001fef3c = t526;
    *(uint8_t*)0x7fff001fef3b = t527;
    *(uint8_t*)0x7fff001fef3a = t528;
    *(uint8_t*)0x7fff001fef39 = t529;
    *(uint64_t*)0x7fff001fef38 = v8082;

    // 0x142aa061a: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t530;
    *(uint8_t*)0x7fff001fef96 = t531;
    *(uint8_t*)0x7fff001fef95 = t532;
    *(uint8_t*)0x7fff001fef94 = t533;
    *(uint8_t*)0x7fff001fef93 = t534;
    *(uint8_t*)0x7fff001fef92 = t535;
    *(uint8_t*)0x7fff001fef91 = t536;
    *(uint64_t*)0x7fff001fef90 = v8153;

    // 0x142aa063d: mov qword ptr [rax + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8188;

    // 0x142aa06a6: mov qword ptr [rdx + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v8333;

    // 0x14039f45f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x14039f464;

    // 0x14039f46c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x14039f470;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t537;
    *(uint8_t*)0x7fff001feff6 = t538;
    *(uint8_t*)0x7fff001feff5 = t539;
    *(uint8_t*)0x7fff001feff4 = t540;
    *(uint8_t*)0x7fff001feff3 = t541;
    *(uint8_t*)0x7fff001feff2 = t542;
    *(uint8_t*)0x7fff001feff1 = t543;
    *(uint64_t*)0x7fff001feff0 = v8516;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v8524;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v8556;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v8554;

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
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;
```
