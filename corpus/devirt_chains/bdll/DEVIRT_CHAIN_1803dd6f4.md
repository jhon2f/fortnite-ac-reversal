# Devirtualized pseudocode — chain bdll_1803dd6f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd6f4` |
| seed | `0x41948e38b83f40a4` |
| insns_emulated | `3662` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b17` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6358 |
| stmts after lifting | 2214 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 731 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b19
```

## CSE common sub-expressions

```
    t1 = (v3347 & v3345)
    t2 = (0x8 + v3343)
    t3 = (v3345 & v3356)
    t4 = (v3365 >> 0x28)
    t5 = zext<?>(v3382)
    t6 = (v3383 << 0x28)
    t7 = (v3358 + v3400)
    t8 = (v3408 + v3391)
    t9 = (v3416 - v2792)
   t10 = (v3424 - v3318)
   t11 = (v3493 - v3440)
   t12 = (v3509 + v3440)
   t13 = (v3525 + v3533)
   t14 = zext<?>(v3640)
   t15 = zext<?>(v3643)
   t16 = zext<?>(v3651)
   t17 = zext<?>(v3656)
   t18 = (v3664 >> 0x15)
   t19 = zext<?>(v3673)
   t20 = zext<?>(v3676)
   t21 = zext<?>(v3692)
   t22 = (v3693 << 0x15)
   t23 = (v3657 | v3703)
   t24 = zext<?>(v3717)
   t25 = (v3725 >> 0x2a)
   t26 = zext<?>(v3734)
   t27 = zext<?>(v3737)
   t28 = zext<?>(v3753)
   t29 = (v3754 << 0x2a)
   t30 = (v3710 & v3771)
   t31 = (v3773 | v3764)
   t32 = zext<?>(v3787)
   t33 = (v3795 >> 0x3f)
   t34 = concat(0x3ffffffff, (((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x3ffffffff, ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797)))
   t36 = zext<?>(v3822)
   t37 = (v3823 << 0x3f)
   t38 = ((extract<0:0>((v3780 >> 0x3f)) == 0) ? v3780 : (v3780 & (v3780 - 0x8000000000000000)))
   t39 = (v3833 | v3825)
   t40 = (v3846 & v3842)
   t41 = (v3356 & v3842)
   t42 = (v3343 >> 0x25)
   t43 = zext<?>(v3877)
   t44 = (v3878 << 0x25)
   t45 = (v3886 | v3855)
   t46 = (v3893 - v3835)
   t47 = (v3910 + v3835)
   t48 = (v3941 - v3914)
   t49 = (v3933 + v3943)
   t50 = zext<?>(v3967)
   t51 = zext<?>(v3970)
   t52 = zext<?>(v3978)
   t53 = (v3986 >> 0x1e)
   t54 = zext<?>(v4006)
   t55 = zext<?>(v4009)
   t56 = zext<?>(v4025)
   t57 = zext<?>(v4034)
   t58 = (v4026 << 0x1e)
   t59 = (v3979 | v4042)
   t60 = (v4056 >> 0x3c)
   t61 = concat(extract<63:8>(v4058), (extract<7:0>(v4058) + zext<?>(v4067)))
   t62 = (v4217 & v4049)
   t63 = zext<?>(v4227)
   t64 = (v4228 << 0x3c)
   t65 = (v4219 - v3914)
   t66 = (v4237 + v4230)
   t67 = (v3914 + v3961)
   t68 = (v4245 - v3961)
   t69 = concat(extract<63:8>(v4857), 0x1)
   t70 = concat(extract<63:8>(v4857), 0x0)
   t71 = -(v4982)
   t72 = (v5039 - v5026)
   t73 = (v5055 + v5065)
   t74 = (v5047 - v5065)
   t75 = (v5085 + v5077)
   t76 = (v5137 + v5069)
   t77 = (v6552 - v6550)
   t78 = (v6572 - v6550)
   t79 = (v6595 + v6587)
   t80 = (v6619 - v6611)
   t81 = -(v6828)
   t82 = (v6838 + v6633)
   t83 = (v6842 + v6550)
   t84 = (v7102 - v7094)
   t85 = (v7118 - v7094)
   t86 = (v7104 - v7140)
   t87 = (v7140 + v7094)
   t88 = (v7176 - v7136)
   t89 = (v7212 + v7204)
   t90 = (v7222 + v7196)
   t91 = (v7258 - v7260)
   t92 = (v7276 - v7260)
   t93 = (v7260 + v7298)
   t94 = (v7262 - v7298)
   t95 = -(v7334)
   t96 = (v7350 + v7326)
   t97 = (v7787 * v7785)
   t98 = (v7793 >> 0x20)
   t99 = (v7802 >> 0x3c)
  t100 = (v7795 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t101 = (v7789 ^ v7811)
  t102 = (v7849 * v7785)
  t103 = (v7856 ^ v7623)
  t104 = (v7911 * v7860)
  t105 = (v7917 ^ v7913)
  t106 = zext<?>(v7939)
  t107 = (v7949 * v7860)
  t108 = (v7955 ^ v7951)
  t109 = (((v7983 | v7987) == 1) ? v7901 : v7973)
  t110 = (((~(v8004) & ~(v8008)) == 1) ? v7957 : v8000)
  t111 = (v8012 * v7860)
  t112 = (v8018 ^ v7623)
  t113 = (v8031 ^ v8014)
  t114 = (v8045 * v7860)
  t115 = (v8051 - v8047)
  t116 = extract<63:56>(v2059)
  t117 = extract<55:48>(v2059)
  t118 = extract<47:40>(v2059)
  t119 = extract<39:32>(v2059)
  t120 = extract<31:24>(v2059)
  t121 = extract<23:16>(v2059)
  t122 = extract<15:8>(v2059)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2056)
  t131 = extract<55:48>(v2056)
  t132 = extract<47:40>(v2056)
  t133 = extract<39:32>(v2056)
  t134 = extract<31:24>(v2056)
  t135 = extract<23:16>(v2056)
  t136 = extract<15:8>(v2056)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v2055)
  t152 = extract<55:48>(v2055)
  t153 = extract<47:40>(v2055)
  t154 = extract<39:32>(v2055)
  t155 = extract<31:24>(v2055)
  t156 = extract<23:16>(v2055)
  t157 = extract<15:8>(v2055)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2247)
  t173 = extract<55:48>(v2247)
  t174 = extract<47:40>(v2247)
  t175 = extract<39:32>(v2247)
  t176 = extract<31:24>(v2247)
  t177 = extract<23:16>(v2247)
  t178 = extract<15:8>(v2247)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = (v3358 - v3349)
  t201 = (extract<31:0>(v3367) + zext<?>(v3376))
  t202 = extract<31:0>(v3343)
  t203 = (v3640 & 0x1fffff)
  t204 = extract<31:0>((0x8 + v3343))
  t205 = (v3651 & 0x1fffff)
  t206 = extract<31:0>(v3666)
  t207 = (v3673 & 0x1fffff)
  t208 = (v3656 - v3643)
  t209 = (extract<31:0>(v3666) + zext<?>(v3686))
  t210 = (v3692 & 0x1fffff)
  t211 = extract<31:0>(v3727)
  t212 = (v3734 & 0x1fffff)
  t213 = (v3717 - v3676)
  t214 = (extract<31:0>(v3727) + zext<?>(v3747))
  t215 = (v3753 & 0x1fffff)
  t216 = (v3737 - v3787)
  t217 = ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797))
  t218 = zext<?>(v3821)
  t219 = (v3855 - v3848)
  t220 = (extract<31:0>(v3862) + zext<?>(v3871))
  t221 = extract<31:0>(v3844)
  t222 = (v3967 & 0x3fffffff)
  t223 = (v3651 & 0x3fffffff)
  t224 = extract<63:56>(v3844)
  t225 = extract<55:48>(v3844)
  t226 = extract<47:40>(v3844)
  t227 = extract<39:32>(v3844)
  t228 = extract<31:24>(v3844)
  t229 = extract<23:16>(v3844)
  t230 = extract<15:8>(v3844)
  t231 = extract<31:0>(v3999)
  t232 = (v4006 & 0x3fffffff)
  t233 = (v3978 - v3970)
  t234 = (extract<31:0>(v3999) + zext<?>(v4019))
  t235 = (0x3fffffff & v4025)
  t236 = (v4034 - v4009)
  t237 = extract<63:56>(v4086)
  t238 = extract<55:48>(v4086)
  t239 = extract<47:40>(v4086)
  t240 = extract<39:32>(v4086)
  t241 = extract<31:24>(v4086)
  t242 = extract<23:16>(v4086)
  t243 = extract<15:8>(v4086)
  t244 = extract<63:56>(v4099)
  t245 = extract<55:48>(v4099)
  t246 = extract<47:40>(v4099)
  t247 = extract<39:32>(v4099)
  t248 = extract<31:24>(v4099)
  t249 = extract<23:16>(v4099)
  t250 = extract<15:8>(v4099)
  t251 = extract<63:56>(v4112)
  t252 = extract<55:48>(v4112)
  t253 = extract<47:40>(v4112)
  t254 = extract<39:32>(v4112)
  t255 = extract<31:24>(v4112)
  t256 = extract<23:16>(v4112)
  t257 = extract<15:8>(v4112)
  t258 = extract<63:56>(v4125)
  t259 = extract<55:48>(v4125)
  t260 = extract<47:40>(v4125)
  t261 = extract<39:32>(v4125)
  t262 = extract<31:24>(v4125)
  t263 = extract<23:16>(v4125)
  t264 = extract<15:8>(v4125)
  t265 = extract<63:56>(v4138)
  t266 = extract<55:48>(v4138)
  t267 = extract<47:40>(v4138)
  t268 = extract<39:32>(v4138)
  t269 = extract<31:24>(v4138)
  t270 = extract<23:16>(v4138)
  t271 = extract<15:8>(v4138)
  t272 = extract<63:56>(v4151)
  t273 = extract<55:48>(v4151)
  t274 = extract<47:40>(v4151)
  t275 = extract<39:32>(v4151)
  t276 = extract<31:24>(v4151)
  t277 = extract<23:16>(v4151)
  t278 = extract<15:8>(v4151)
  t279 = extract<63:56>(v4177)
  t280 = extract<55:48>(v4177)
  t281 = extract<47:40>(v4177)
  t282 = extract<39:32>(v4177)
  t283 = extract<31:24>(v4177)
  t284 = extract<23:16>(v4177)
  t285 = extract<15:8>(v4177)
  t286 = (extract<7:0>(v4058) + zext<?>(v4067))
  t287 = zext<?>(v4226)
  t288 = extract<63:56>(v4253)
  t289 = extract<55:48>(v4253)
  t290 = extract<47:40>(v4253)
  t291 = extract<39:32>(v4253)
  t292 = extract<31:24>(v4253)
  t293 = extract<23:16>(v4253)
  t294 = extract<15:8>(v4253)
  t295 = extract<63:56>(v5141)
  t296 = extract<55:48>(v5141)
  t297 = extract<47:40>(v5141)
  t298 = extract<39:32>(v5141)
  t299 = extract<31:24>(v5141)
  t300 = extract<23:16>(v5141)
  t301 = extract<15:8>(v5141)
  t302 = extract<63:56>(v6850)
  t303 = extract<55:48>(v6850)
  t304 = extract<47:40>(v6850)
  t305 = extract<39:32>(v6850)
  t306 = extract<31:24>(v6850)
  t307 = extract<23:16>(v6850)
  t308 = extract<15:8>(v6850)
  t309 = extract<63:56>(v7226)
  t310 = extract<55:48>(v7226)
  t311 = extract<47:40>(v7226)
  t312 = extract<39:32>(v7226)
  t313 = extract<31:24>(v7226)
  t314 = extract<23:16>(v7226)
  t315 = extract<15:8>(v7226)
  t316 = extract<63:56>(v6975)
  t317 = extract<55:48>(v6975)
  t318 = extract<47:40>(v6975)
  t319 = extract<39:32>(v6975)
  t320 = extract<31:24>(v6975)
  t321 = extract<23:16>(v6975)
  t322 = extract<15:8>(v6975)
  t323 = extract<63:56>(v7354)
  t324 = extract<55:48>(v7354)
  t325 = extract<47:40>(v7354)
  t326 = extract<39:32>(v7354)
  t327 = extract<31:24>(v7354)
  t328 = extract<23:16>(v7354)
  t329 = extract<15:8>(v7354)
  t330 = extract<63:56>(v7617)
  t331 = extract<55:48>(v7617)
  t332 = extract<47:40>(v7617)
  t333 = extract<39:32>(v7617)
  t334 = extract<31:24>(v7617)
  t335 = extract<23:16>(v7617)
  t336 = extract<15:8>(v7617)
  t337 = extract<63:56>(v7621)
  t338 = extract<55:48>(v7621)
  t339 = extract<47:40>(v7621)
  t340 = extract<39:32>(v7621)
  t341 = extract<31:24>(v7621)
  t342 = extract<23:16>(v7621)
  t343 = extract<15:8>(v7621)
  t344 = extract<63:56>(v7641)
  t345 = extract<55:48>(v7641)
  t346 = extract<47:40>(v7641)
  t347 = extract<39:32>(v7641)
  t348 = extract<31:24>(v7641)
  t349 = extract<23:16>(v7641)
  t350 = extract<15:8>(v7641)
  t351 = extract<63:56>(v7637)
  t352 = extract<55:48>(v7637)
  t353 = extract<47:40>(v7637)
  t354 = extract<39:32>(v7637)
  t355 = extract<31:24>(v7637)
  t356 = extract<23:16>(v7637)
  t357 = extract<15:8>(v7637)
  t358 = extract<63:56>(v7595)
  t359 = extract<55:48>(v7595)
  t360 = extract<47:40>(v7595)
  t361 = extract<39:32>(v7595)
  t362 = extract<31:24>(v7595)
  t363 = extract<23:16>(v7595)
  t364 = extract<15:8>(v7595)
  t365 = extract<63:56>(v7651)
  t366 = extract<55:48>(v7651)
  t367 = extract<47:40>(v7651)
  t368 = extract<39:32>(v7651)
  t369 = extract<31:24>(v7651)
  t370 = extract<23:16>(v7651)
  t371 = extract<15:8>(v7651)
  t372 = extract<63:56>(v7629)
  t373 = extract<55:48>(v7629)
  t374 = extract<47:40>(v7629)
  t375 = extract<39:32>(v7629)
  t376 = extract<31:24>(v7629)
  t377 = extract<23:16>(v7629)
  t378 = extract<15:8>(v7629)
  t379 = extract<63:56>(v7777)
  t380 = extract<55:48>(v7777)
  t381 = extract<47:40>(v7777)
  t382 = extract<39:32>(v7777)
  t383 = extract<31:24>(v7777)
  t384 = extract<23:16>(v7777)
  t385 = extract<15:8>(v7777)
  t386 = extract<63:56>(v7779)
  t387 = extract<55:48>(v7779)
  t388 = extract<47:40>(v7779)
  t389 = extract<39:32>(v7779)
  t390 = extract<31:24>(v7779)
  t391 = extract<23:16>(v7779)
  t392 = extract<15:8>(v7779)
  t393 = extract<31:0>(v7919)
  t394 = -(v7901)
  t395 = extract<63:56>(v7901)
  t396 = extract<55:48>(v7901)
  t397 = extract<47:40>(v7901)
  t398 = extract<39:32>(v7901)
  t399 = extract<31:24>(v7901)
  t400 = extract<23:16>(v7901)
  t401 = extract<15:8>(v7901)
  t402 = -(v7966)
  t403 = extract<63:56>(v7623)
  t404 = extract<55:48>(v7623)
  t405 = extract<47:40>(v7623)
  t406 = extract<39:32>(v7623)
  t407 = extract<31:24>(v7623)
  t408 = extract<23:16>(v7623)
  t409 = extract<15:8>(v7623)
  t410 = extract<7:0>(v8047)
  t411 = (0x2 * extract<7:0>(v8047))
  t412 = (0x3 * extract<7:0>(v8047))
  t413 = (0x4 * extract<7:0>(v8047))
  t414 = (0x5 * extract<7:0>(v8047))
  t415 = (0x6 * extract<7:0>(v8047))
  t416 = (0x7 * extract<7:0>(v8047))
  t417 = (0x8 * extract<7:0>(v8047))
  t418 = (0x9 * extract<7:0>(v8047))
  t419 = (0xa * extract<7:0>(v8047))
  t420 = (0xb * extract<7:0>(v8047))
  t421 = (0xc * extract<7:0>(v8047))
  t422 = (0xd * extract<7:0>(v8047))
  t423 = (0xe * extract<7:0>(v8047))
  t424 = (0xf * extract<7:0>(v8047))
  t425 = (0x10 * extract<7:0>(v8047))
  t426 = (0x11 * extract<7:0>(v8047))
  t427 = (0x12 * extract<7:0>(v8047))
  t428 = (0x13 * extract<7:0>(v8047))
  t429 = (0x14 * extract<7:0>(v8047))
  t430 = (0x15 * extract<7:0>(v8047))
  t431 = (0x16 * extract<7:0>(v8047))
  t432 = (0x17 * extract<7:0>(v8047))
  t433 = (0x18 * extract<7:0>(v8047))
  t434 = (0x19 * extract<7:0>(v8047))
  t435 = (0x1a * extract<7:0>(v8047))
  t436 = (0x1b * extract<7:0>(v8047))
  t437 = (0x1c * extract<7:0>(v8047))
  t438 = (0x1d * extract<7:0>(v8047))
  t439 = (0x1e * extract<7:0>(v8047))
  t440 = (0x1f * extract<7:0>(v8047))
  t441 = (0x20 * extract<7:0>(v8047))
  t442 = (0x21 * extract<7:0>(v8047))
  t443 = (0x22 * extract<7:0>(v8047))
  t444 = (0x23 * extract<7:0>(v8047))
  t445 = (0x24 * extract<7:0>(v8047))
  t446 = (0x25 * extract<7:0>(v8047))
  t447 = (0x26 * extract<7:0>(v8047))
  t448 = (0x27 * extract<7:0>(v8047))
  t449 = (0x28 * extract<7:0>(v8047))
  t450 = (0x29 * extract<7:0>(v8047))
  t451 = (0x2a * extract<7:0>(v8047))
  t452 = (0x2b * extract<7:0>(v8047))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18156eb48: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181672887: mov rbp, rsp
    rbp = v2770;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816728b6: mov rdx, rax
    rdx = v2800;

    // 0x1816728cc: mov rbx, rdi
    rbx = v2826;

    // 0x1816728e9: mov r8, rdi
    r8 = v2858;

    // 0x1816728f6: mov rax, rsi
    rax = v2864;

    // 0x181672909: imul rdi, r8
    rdi = v2884;

    // 0x18167290d: mov r15, r8
    r15 = v2860;

    // 0x181672921: mov r8, r9
    r8 = v2794;

    // 0x181672924: xor r8, rax
    r8 = v2917;

    // 0x18167292b: mov rcx, r8
    rcx = v2928;

    // 0x181672932: mov r11, r8
    r11 = v2928;

    // 0x181672954: mov rdi, r9
    rdi = v2794;

    // 0x181672957: xor rdi, rax
    rdi = v2987;

    // 0x18167295e: mov rcx, rdi
    rcx = v2998;

    // 0x181672965: mov r8, rdi
    r8 = v2998;

    // 0x181672990: mov r8, r9
    r8 = v2794;

    // 0x181672993: mov r13, r9
    r13 = v2794;

    // 0x18167299a: xor r8, rax
    r8 = v3054;

    // 0x1816729a1: mov rcx, r8
    rcx = v3078;

    // 0x1816729a8: mov r9, r8
    r9 = v3078;

    // 0x1816729df: mov r8, r13
    r8 = v3058;

    // 0x1816729e2: xor r8, rdi
    r8 = v3161;

    // 0x1816729e9: mov rcx, r8
    rcx = v3172;

    // 0x1816729f0: mov r9, r8
    r9 = v3172;

    // 0x181672a1b: mov rdi, rcx
    rdi = v3233;

    // 0x181672a2c: mov rdx, r14
    rdx = v2796;

    // 0x181672a59: mov rcx, rdi
    rcx = v3240;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181672a6c: imul rax, r15
    rax = v3283;

    // 0x181672a83: mov r13, rdi
    r13 = v3339;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181672a95: mov r8, r15
    r8 = v3343;

    // 0x181672a98: and r8, rcx
    r8 = t1;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t2;

    // 0x181672a9f: and rcx, rdi
    rcx = t3;

    // 0x181672aa2: mov r9, r15
    r9 = v3343;

    // 0x181672aa5: shr r9, 0x28
    r9 = t4;

    // 0x181672aac: adc r9d, 0
    r9 = t5;

    // 0x181672ab0: shl r9, 0x28
    r9 = t6;

    // 0x181672ac1: add rcx, r8
    rcx = t7;

    // 0x181672ac4: add rcx, r9
    rcx = t8;

    // 0x181672ac7: sub rcx, r10
    rcx = t9;

    // 0x181672aca: sub rcx, rax
    rcx = t10;

    // 0x181672acd: imul rcx, r13
    rcx = v3432;

    // 0x181672af9: sub r8, rcx
    r8 = t11;

    // 0x181672afc: add r11, rcx
    r11 = t12;

    // 0x181672aff: imul r8, r14
    r8 = v3517;

    // 0x181672b03: add r11, r8
    r11 = t13;

    // 0x181672b27: mov rcx, rbx
    rcx = v2828;

    // 0x181672b2a: or rcx, r13
    rcx = v3341;

    // 0x181672b2d: imul r14, rcx
    r14 = v3575;

    // 0x181672b3e: mov r13, r10
    r13 = v2792;

    // 0x181672b55: mov esi, r15d
    rsi = t14;

    // 0x181672b58: and esi, r8d
    rsi = t15;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t16;

    // 0x181672b5f: mov ecx, eax
    rcx = t16;

    // 0x181672b61: and ecx, r8d
    rcx = t17;

    // 0x181672b64: mov r9, r15
    r9 = v3343;

    // 0x181672b67: shr r9, 0x15
    r9 = t18;

    // 0x181672b6b: mov ebx, r9d
    rbx = t19;

    // 0x181672b6e: and ebx, r8d
    rbx = t20;

    // 0x181672b73: adc r9d, 0
    r9 = t21;

    // 0x181672b77: mov esi, r9d
    rsi = t21;

    // 0x181672b7a: shl r9, 0x15
    r9 = t22;

    // 0x181672b7e: or rcx, r9
    rcx = t23;

    // 0x181672b81: and esi, r8d
    rsi = t24;

    // 0x181672b84: mov r9, r15
    r9 = v3343;

    // 0x181672b87: shr r9, 0x2a
    r9 = t25;

    // 0x181672b8b: mov r10d, r9d
    r10 = t26;

    // 0x181672b8e: and r10d, r8d
    r10 = t27;

    // 0x181672b93: adc r9d, 0
    r9 = t28;

    // 0x181672b97: mov esi, r9d
    rsi = t28;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t29;

    // 0x181672ba8: and rcx, rbx
    rcx = t30;

    // 0x181672bab: or rcx, r9
    rcx = t31;

    // 0x181672bae: and esi, r8d
    rsi = t32;

    // 0x181672bb1: mov r9, r15
    r9 = v3343;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t33;

    // 0x181672bbb: seta bl
    rbx = t34;

    // 0x181672bbe: xor bl, r9b
    rbx = t35;

    // 0x181672bc1: movzx esi, bl
    rsi = t36;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t37;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t38;

    // 0x181672bcd: or rcx, rsi
    rcx = t39;

    // 0x181672bda: mov r10, r15
    r10 = v3343;

    // 0x181672bdd: mov r9, r15
    r9 = v3343;

    // 0x181672be0: and r9, rsi
    r9 = t40;

    // 0x181672be3: and rdi, rsi
    rdi = t41;

    // 0x181672be6: shr r15, 0x25
    r15 = t42;

    // 0x181672bed: adc r15d, 0
    r15 = t43;

    // 0x181672bf1: shl r15, 0x25
    r15 = t44;

    // 0x181672bf5: or r15, rdi
    r15 = t45;

    // 0x181672bf8: sub r15, rcx
    r15 = t46;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2860;

    // 0x181672bff: imul r15, r8
    r15 = v3900;

    // 0x181672c03: add r15, rcx
    r15 = t47;

    // 0x181672c20: mov rsi, r13
    rsi = v3606;

    // 0x181672c23: sub rsi, r15
    rsi = t48;

    // 0x181672c26: add rcx, rsi
    rcx = t49;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v3341;

    // 0x181672c2d: imul rcx, r13
    rcx = v3951;

    // 0x181672c36: mov edi, r10d
    rdi = t50;

    // 0x181672c39: and edi, esi
    rdi = t51;

    // 0x181672c3b: and eax, esi
    rax = t52;

    // 0x181672c3d: mov r9, r10
    r9 = v3844;

    // 0x181672c44: shr r9, 0x1e
    r9 = t53;

    // 0x181672c48: mov ebx, r9d
    rbx = t54;

    // 0x181672c4b: and ebx, esi
    rbx = t55;

    // 0x181672c4f: adc r9d, 0
    r9 = t56;

    // 0x181672c53: and esi, r9d
    rsi = t57;

    // 0x181672c56: shl r9, 0x1e
    r9 = t58;

    // 0x181672c5a: or rax, r9
    rax = t59;

    // 0x181672c5d: mov rdi, r10
    rdi = v3844;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t60;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2957;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3619;

    // 0x181672d08: adc dil, 0
    rdi = t61;

    // 0x181672d16: and r11, rax
    r11 = t62;

    // 0x181672d19: movzx eax, dil
    rax = t63;

    // 0x181672d1d: shl rax, 0x3c
    rax = t64;

    // 0x181672d21: sub r11, r15
    r11 = t65;

    // 0x181672d24: add r11, rax
    r11 = t66;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = t67;

    // 0x181672d2f: sub r11, rcx
    r11 = t68;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3255;

    // 0x181672d60: imul rdi, r8
    rdi = v4304;

    // 0x181672d84: imul rcx, r13
    rcx = v4343;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v3472;

    // 0x181672db3: imul rdx, rax
    rdx = v4382;

    // 0x181672dbe: imul r11, rax
    r11 = v4266;

    // 0x181672dc2: mov rax, r9
    rax = v4198;

    // 0x181672dc8: mov r14, rsi
    r14 = v4194;

    // 0x181672de2: mov rdx, r9
    rdx = v4198;

    // 0x181672ded: mov rax, rsi
    rax = v4194;

    // 0x181672e1b: or r8, rcx
    r8 = v4578;

    // 0x181672e20: mov rcx, r9
    rcx = v4198;

    // 0x181672e88: or r8, rcx
    r8 = v4776;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4198;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4194;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4253;

    // 0x181672ec5: sete dl
    rdx = t69;

    // 0x181672ec8: and dl, r9b
    rdx = t70;

    // 0x181672ed1: or dl, cl
    rdx = t70;

    // 0x181672eec: btr r8, 0x3f
    r8 = v4783;

    // 0x181672ef1: or r8, rax
    r8 = v4953;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4177;

    // 0x181672ef8: sub rcx, r8
    rcx = v4970;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v2860;

    // 0x181672eff: imul rcx, r15
    rcx = v4972;

    // 0x181672f03: mov rax, r11
    rax = v4859;

    // 0x181672f06: sub rax, r8
    rax = v4986;

    // 0x181672f11: sub rax, rcx
    rax = t71;

    // 0x181672f14: mov rdx, rcx
    rdx = v4982;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v3255;

    // 0x181672f28: sub rcx, r8
    rcx = v5032;

    // 0x181672f2b: sub rcx, rdx
    rcx = t72;

    // 0x181672f2e: add rdx, r8
    rdx = v5026;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v3341;

    // 0x181672f35: imul rax, r12
    rax = v5018;

    // 0x181672f39: add rdx, rax
    rdx = t73;

    // 0x181672f3c: sub rcx, rax
    rcx = t74;

    // 0x181672f49: add r8, rcx
    r8 = t75;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v2794;

    // 0x181672f5a: mov rsi, r14
    rsi = v5097;

    // 0x181672f5d: xor rsi, rax
    rsi = v5095;

    // 0x181672f64: mov rcx, rsi
    rcx = v5108;

    // 0x181672f6b: mov rdi, rsi
    rdi = v5108;

    // 0x181672f75: imul r8, qword ptr [rbp - 8]
    r8 = v5087;

    // 0x181672f7a: add r8, rdx
    r8 = t76;

    // 0x181672f9f: mov rdx, r14
    rdx = v5097;

    // 0x181672fa2: xor rdx, rdi
    rdx = v5177;

    // 0x181672fa9: mov rcx, rdx
    rcx = v5188;

    // 0x181672fb0: mov rsi, rdx
    rsi = v5188;

    // 0x181672fc7: mov r10, r14
    r10 = v5097;

    // 0x181672fca: xor r10, r9
    r10 = v5224;

    // 0x181672fd1: mov rcx, r10
    rcx = v5235;

    // 0x181672fd8: mov rdx, r10
    rdx = v5235;

    // 0x181672ffa: mov r9, r14
    r9 = v5097;

    // 0x181672ffd: xor r9, rdi
    r9 = v5286;

    // 0x181673004: mov rcx, r9
    rcx = v5297;

    // 0x18167300b: mov r10, r9
    r10 = v5297;

    // 0x18167304e: sub rsi, rax
    rsi = v5375;

    // 0x181673059: imul rsi, r9
    rsi = v5377;

    // 0x18167306d: mov r9, r14
    r9 = v5097;

    // 0x181673070: xor r9, rdi
    r9 = v5411;

    // 0x181673077: mov rcx, r9
    rcx = v5422;

    // 0x18167307e: mov r10, r9
    r10 = v5422;

    // 0x1816730a8: mov r15, rdi
    r15 = v5493;

    // 0x1816730b5: mov r9, r14
    r9 = v5097;

    // 0x1816730b8: xor r9, rdi
    r9 = v5497;

    // 0x1816730bf: mov rcx, r9
    rcx = v5508;

    // 0x1816730c6: mov r10, r9
    r10 = v5508;

    // 0x1816730e4: add rsi, rax
    rsi = v5398;

    // 0x1816730fb: add rdi, rsi
    rdi = v5575;

    // 0x181673108: mov rsi, r11
    rsi = v4859;

    // 0x18167310b: xor rsi, rdx
    rsi = v5613;

    // 0x181673112: mov rcx, rsi
    rcx = v5624;

    // 0x181673119: mov rax, rsi
    rax = v5624;

    // 0x181673130: mov r10, r11
    r10 = v4859;

    // 0x181673133: xor r10, r9
    r10 = v5660;

    // 0x18167313a: mov rcx, r10
    rcx = v5671;

    // 0x181673141: mov rsi, r10
    rsi = v5671;

    // 0x181673163: mov r9, r11
    r9 = v4859;

    // 0x181673166: xor r9, rdx
    r9 = v5722;

    // 0x18167316d: mov rcx, r9
    rcx = v5733;

    // 0x181673174: mov r10, r9
    r10 = v5733;

    // 0x1816731a2: mov r10, r12
    r10 = v5063;

    // 0x1816731c2: imul r15, rsi
    r15 = v5811;

    // 0x1816731d6: mov rbx, r11
    rbx = v4859;

    // 0x1816731e0: mov r9, r11
    r9 = v4859;

    // 0x1816731e3: xor r9, rsi
    r9 = v5845;

    // 0x1816731ea: mov rcx, r9
    rcx = v5869;

    // 0x1816731f1: mov r11, r9
    r11 = v5869;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v4412;

    // 0x181673241: mov rsi, rbx
    rsi = v5847;

    // 0x181673244: xor rsi, rdx
    rsi = v5961;

    // 0x18167324b: mov rcx, rsi
    rcx = v5972;

    // 0x181673252: mov r8, rsi
    r8 = v5972;

    // 0x18167326a: mov rax, r8
    rax = v6012;

    // 0x18167328a: mov rsi, r14
    rsi = v5097;

    // 0x18167328d: xor rsi, rax
    rsi = v6058;

    // 0x181673294: mov rcx, rsi
    rcx = v6069;

    // 0x18167329b: mov r9, rsi
    r9 = v6069;

    // 0x1816732b2: mov rbx, r14
    rbx = v5097;

    // 0x1816732b5: xor rbx, r11
    rbx = v6105;

    // 0x1816732bc: mov rcx, rbx
    rcx = v6116;

    // 0x1816732c3: mov rsi, rbx
    rsi = v6116;

    // 0x1816732e5: mov r11, r14
    r11 = v5097;

    // 0x1816732e8: xor r11, rax
    r11 = v6167;

    // 0x1816732ef: mov rcx, r11
    rcx = v6178;

    // 0x1816732f6: mov rbx, r11
    rbx = v6178;

    // 0x181673328: mov r8, r13
    r8 = v5030;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v3472;

    // 0x181673335: lea rsi, [r15 + rdx]
    rsi = v5832;

    // 0x181673350: imul rax, rbx
    rax = v6272;

    // 0x181673367: mov r10, r14
    r10 = v5097;

    // 0x18167336a: mov r13, r14
    r13 = v5097;

    // 0x18167336d: xor r13, r11
    r13 = v6313;

    // 0x181673374: mov rcx, r13
    rcx = v6326;

    // 0x18167337b: mov r14, r13
    r14 = v6326;

    // 0x1816733b3: mov rbx, r10
    rbx = v6315;

    // 0x1816733b6: xor rbx, r11
    rbx = v6401;

    // 0x1816733bd: mov rcx, rbx
    rcx = v6412;

    // 0x1816733c4: mov r14, rbx
    r14 = v6412;

    // 0x1816733de: sub r14, rdx
    r14 = v6467;

    // 0x18167340c: add rbx, rcx
    rbx = v6519;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v3844;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4086;

    // 0x18167341e: sub rdi, r11
    rdi = t77;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v5539;

    // 0x181673425: mov rax, r14
    rax = v6562;

    // 0x181673439: sub rcx, r11
    rcx = t78;

    // 0x18167343c: sub rcx, rax
    rcx = v6579;

    // 0x181673449: add rdx, rcx
    rdx = t79;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5819;

    // 0x181673453: imul rdx, r9
    rdx = v6597;

    // 0x181673457: add rdx, rax
    rdx = v6607;

    // 0x18167345a: mov rcx, rdi
    rcx = v6554;

    // 0x18167345d: sub rcx, rdx
    rcx = t80;

    // 0x181673464: add rcx, rdx
    rcx = v6611;

    // 0x181673480: add r8, rdi
    r8 = v6647;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5385;

    // 0x181673487: imul r8, rsi
    r8 = v6649;

    // 0x1816734a3: sub rdi, rax
    rdi = v6663;

    // 0x1816734b3: imul rax, r9
    rax = v6706;

    // 0x1816734cb: mov r10, r12
    r10 = v5954;

    // 0x1816734d6: sub rdi, rax
    rdi = v6729;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v6280;

    // 0x1816734ea: imul r15, rax
    r15 = v6774;

    // 0x181673509: or r13, rax
    r13 = v6782;

    // 0x18167350c: mov rax, rcx
    rax = v6633;

    // 0x18167350f: neg rax
    rax = t81;

    // 0x181673512: imul rax, r13
    rax = v6830;

    // 0x181673516: add rax, rcx
    rax = t82;

    // 0x181673519: add rax, r11
    rax = t83;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v3255;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2826;

    // 0x181673547: or rdi, r9
    rdi = v6605;

    // 0x18167354a: mov r12, r14
    r12 = v6562;

    // 0x18167354d: or rdi, r14
    rdi = v6911;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v4125;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v4198;

    // 0x18167355b: sub rax, r14
    rax = v6927;

    // 0x181673561: or rdi, r10
    rdi = v6939;

    // 0x181673564: imul rdi, rax
    rdi = v6931;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v4099;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4859;

    // 0x181673576: sub rax, rcx
    rax = v6957;

    // 0x181673579: mov rbx, r12
    rbx = v6918;

    // 0x181673580: add rdi, r14
    rdi = v6953;

    // 0x181673583: sub r14, rcx
    r14 = v6929;

    // 0x181673586: sub r14, rbx
    r14 = v6983;

    // 0x18167358d: add r14, rbx
    r14 = v6971;

    // 0x181673590: add rcx, r14
    rcx = v7003;

    // 0x181673593: sub rax, r14
    rax = v6961;

    // 0x18167359a: add rcx, rax
    rcx = v7027;

    // 0x18167359d: add rax, r14
    rax = v7003;

    // 0x1816735a7: add rax, rcx
    rax = v7031;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3619;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v4194;

    // 0x1816735b9: sub rcx, rax
    rcx = v7078;

    // 0x1816735bc: imul rcx, rsi
    rcx = v7082;

    // 0x1816735c0: add rcx, rax
    rcx = v7090;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4112;

    // 0x1816735ca: sub rdx, rcx
    rdx = t84;

    // 0x1816735cd: mov rbx, r12
    rbx = v6918;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3844;

    // 0x1816735d8: sub rsi, rcx
    rsi = t85;

    // 0x1816735db: sub rsi, rbx
    rsi = v7120;

    // 0x1816735de: imul rsi, r9
    rsi = v7128;

    // 0x1816735e2: lea r14, [rbx + rsi]
    r14 = v7136;

    // 0x1816735e6: sub rdx, r14
    rdx = t86;

    // 0x1816735e9: add r14, rcx
    r14 = t87;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1816735f6: sub rax, rbx
    rax = v7168;

    // 0x1816735f9: sub rax, rsi
    rax = t88;

    // 0x181673600: add r14, rdx
    r14 = v7150;

    // 0x181673603: sub rax, rdx
    rax = v7184;

    // 0x181673610: add r11, rax
    r11 = t89;

    // 0x181673613: imul r11, r13
    r11 = v7214;

    // 0x181673617: add r11, r14
    r11 = t90;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4138;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4151;

    // 0x18167363a: sub rax, rcx
    rax = t91;

    // 0x18167363d: mov rdi, r12
    rdi = v6918;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4164;

    // 0x18167364b: sub rsi, rcx
    rsi = t92;

    // 0x18167364e: sub rsi, rdi
    rsi = v7278;

    // 0x181673651: imul rsi, r9
    rsi = v7286;

    // 0x181673655: add rsi, rdi
    rsi = v7294;

    // 0x181673658: add rcx, rsi
    rcx = t93;

    // 0x18167365b: sub rax, rsi
    rax = t94;

    // 0x181673662: add rcx, rax
    rcx = v7306;

    // 0x181673665: add rax, rsi
    rax = v7298;

    // 0x181673668: neg rax
    rax = t95;

    // 0x18167366b: imul rax, r13
    rax = v7342;

    // 0x18167366f: add rax, rcx
    rax = t96;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v5385;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v4963;

    // 0x181673685: sub rdi, rax
    rdi = v7380;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4988;

    // 0x181673690: sub rcx, r12
    rcx = v7396;

    // 0x181673697: or r13, r10
    r13 = v6821;

    // 0x18167369a: add rax, r12
    rax = v7392;

    // 0x18167369d: sub rdi, r12
    rdi = v7384;

    // 0x1816736a0: add rax, rcx
    rax = v7406;

    // 0x1816736a3: sub rdi, rcx
    rdi = v7425;

    // 0x1816736aa: add rdi, rax
    rdi = v7433;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v7501;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v7517;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v7533;

    // 0x181673701: mov r12, rdx
    r12 = v7234;

    // 0x18167370b: pop rbp
    rbp = v2057;

    // 0x1803b5dcb: mov rsp, r12
    rsp = v7567;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6850;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7059;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7226;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6975;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7354;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v7453;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7601;

    // 0x180019c53: mov rbp, rdx
    rbp = v7611;

    // 0x180019c56: mov rsi, rcx
    rsi = v7609;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5141;

    // 0x180019c6b: mov rdi, r9
    rdi = v7623;

    // 0x180019c6e: imul rdi, rdx
    rdi = t97;

    // 0x180019c72: mov r8, rdi
    r8 = v7789;

    // 0x180019c75: shr r8, 0x20
    r8 = t98;

    // 0x180019c79: mov rcx, rdi
    rcx = v7789;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t99;

    // 0x180019c80: shr r8, cl
    r8 = t100;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7828;

    // 0x180019c97: sub rcx, r12
    rcx = v7830;

    // 0x180019ca3: xor rdi, r8
    rdi = t101;

    // 0x180019ca6: imul rdi, rdx
    rdi = t102;

    // 0x180019caa: xor rdi, r9
    rdi = t103;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7826;

    // 0x180019cb8: sub rcx, r13
    rcx = v7880;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7783;

    // 0x180019cc4: sub rax, r13
    rax = v7828;

    // 0x180019cd1: imul rcx, rdi
    rcx = t104;

    // 0x180019cdf: xor r15, rcx
    r15 = t105;

    // 0x180019ce7: mov rbp, rax
    rbp = v7903;

    // 0x180019cea: mov ecx, r15d
    rcx = t106;

    // 0x180019cfa: imul rcx, rdi
    rcx = t107;

    // 0x180019d08: xor rdx, rcx
    rdx = t108;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7957;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7964;

    // 0x180019d11: add rbp, rax
    rbp = v7903;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t109;

    // 0x180019d23: cmova rbp, rdx
    rbp = t110;

    // 0x180019d31: imul rax, rdi
    rax = t111;

    // 0x180019d44: xor rcx, r9
    rcx = t112;

    // 0x180019d47: xor rcx, rax
    rcx = t113;

    // 0x180019d54: imul rax, rdi
    rax = t114;

    // 0x180019d5f: sub r8, rax
    r8 = t115;

    // 0x180019d62: mov rdx, rbp
    rdx = v8010;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee7f = t123;
    *(uint8_t*)0x7fff001fee7e = t124;
    *(uint8_t*)0x7fff001fee7d = t125;
    *(uint8_t*)0x7fff001fee7c = t126;
    *(uint8_t*)0x7fff001fee7b = t127;
    *(uint8_t*)0x7fff001fee7a = t128;
    *(uint8_t*)0x7fff001fee79 = t129;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t130;
    *(uint8_t*)0x7fff001fee26 = t131;
    *(uint8_t*)0x7fff001fee25 = t132;
    *(uint8_t*)0x7fff001fee24 = t133;
    *(uint8_t*)0x7fff001fee23 = t134;
    *(uint8_t*)0x7fff001fee22 = t135;
    *(uint8_t*)0x7fff001fee21 = t136;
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
    *(uint8_t*)0x7fff001feebf = t137;
    *(uint8_t*)0x7fff001feebe = t138;
    *(uint8_t*)0x7fff001feebd = t139;
    *(uint8_t*)0x7fff001feebc = t140;
    *(uint8_t*)0x7fff001feebb = t141;
    *(uint8_t*)0x7fff001feeba = t142;
    *(uint8_t*)0x7fff001feeb9 = t143;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t144;
    *(uint8_t*)0x7fff001feec6 = t145;
    *(uint8_t*)0x7fff001feec5 = t146;
    *(uint8_t*)0x7fff001feec4 = t147;
    *(uint8_t*)0x7fff001feec3 = t148;
    *(uint8_t*)0x7fff001feec2 = t149;
    *(uint8_t*)0x7fff001feec1 = t150;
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
    *(uint8_t*)0x7fff001feee7 = t151;
    *(uint8_t*)0x7fff001feee6 = t152;
    *(uint8_t*)0x7fff001feee5 = t153;
    *(uint8_t*)0x7fff001feee4 = t154;
    *(uint8_t*)0x7fff001feee3 = t155;
    *(uint8_t*)0x7fff001feee2 = t156;
    *(uint8_t*)0x7fff001feee1 = t157;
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
    *(uint8_t*)0x7fff001feeff = t158;
    *(uint8_t*)0x7fff001feefe = t159;
    *(uint8_t*)0x7fff001feefd = t160;
    *(uint8_t*)0x7fff001feefc = t161;
    *(uint8_t*)0x7fff001feefb = t162;
    *(uint8_t*)0x7fff001feefa = t163;
    *(uint8_t*)0x7fff001feef9 = t164;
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
    *(uint8_t*)0x7fff001fef0f = t165;
    *(uint8_t*)0x7fff001fef0e = t166;
    *(uint8_t*)0x7fff001fef0d = t167;
    *(uint8_t*)0x7fff001fef0c = t168;
    *(uint8_t*)0x7fff001fef0b = t169;
    *(uint8_t*)0x7fff001fef0a = t170;
    *(uint8_t*)0x7fff001fef09 = t171;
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
    *(uint8_t*)0x7fff001fef37 = t172;
    *(uint8_t*)0x7fff001fef36 = t173;
    *(uint8_t*)0x7fff001fef35 = t174;
    *(uint8_t*)0x7fff001fef34 = t175;
    *(uint8_t*)0x7fff001fef33 = t176;
    *(uint8_t*)0x7fff001fef32 = t177;
    *(uint8_t*)0x7fff001fef31 = t178;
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
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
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
    *(uint8_t*)0x7fff001fef7f = t186;
    *(uint8_t*)0x7fff001fef7e = t187;
    *(uint8_t*)0x7fff001fef7d = t188;
    *(uint8_t*)0x7fff001fef7c = t189;
    *(uint8_t*)0x7fff001fef7b = t190;
    *(uint8_t*)0x7fff001fef7a = t191;
    *(uint8_t*)0x7fff001fef79 = t192;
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
    *(uint8_t*)0x7fff001fefbf = t193;
    *(uint8_t*)0x7fff001fefbe = t194;
    *(uint8_t*)0x7fff001fefbd = t195;
    *(uint8_t*)0x7fff001fefbc = t196;
    *(uint8_t*)0x7fff001fefbb = t197;
    *(uint8_t*)0x7fff001fefba = t198;
    *(uint8_t*)0x7fff001fefb9 = t199;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dd70b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18156eb59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18156eb6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce7;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2826;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce8;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2957;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3233;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3299;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6ba3419d96480ab0;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t200;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t201;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3341;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x304d4ea4cfd27fc8;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3472;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x19;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0x7f;
    *(uint8_t*)0x7fff001feddb = 0x4;
    *(uint8_t*)0x7fff001fedda = 0x9e;
    *(uint8_t*)0x7fff001fedd9 = 0xb3;
    *(uint64_t*)0x7fff001fedd8 = v3255;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0xfc;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0x90;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x81;
    *(uint64_t*)0x7fff001feda0 = v3619;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t202;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t203;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t204;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t205;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t207;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t208;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t209;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t210;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t211;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t212;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t213;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t214;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t215;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t216;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t217;
    *(bytes<0>*)<sym> = t218;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t219;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t220;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t221;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t222;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t223;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t224;
    *(uint8_t*)0x7fff001fedce = t225;
    *(uint8_t*)0x7fff001fedcd = t226;
    *(uint8_t*)0x7fff001fedcc = t227;
    *(uint8_t*)0x7fff001fedcb = t228;
    *(uint8_t*)0x7fff001fedca = t229;
    *(uint8_t*)0x7fff001fedc9 = t230;
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t231;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t232;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t233;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t234;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t235;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t236;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v4073;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t237;
    *(uint8_t*)0x7fff001fedf6 = t238;
    *(uint8_t*)0x7fff001fedf5 = t239;
    *(uint8_t*)0x7fff001fedf4 = t240;
    *(uint8_t*)0x7fff001fedf3 = t241;
    *(uint8_t*)0x7fff001fedf2 = t242;
    *(uint8_t*)0x7fff001fedf1 = t243;
    *(uint64_t*)0x7fff001fedf0 = v4086;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t244;
    *(uint8_t*)0x7fff001fed76 = t245;
    *(uint8_t*)0x7fff001fed75 = t246;
    *(uint8_t*)0x7fff001fed74 = t247;
    *(uint8_t*)0x7fff001fed73 = t248;
    *(uint8_t*)0x7fff001fed72 = t249;
    *(uint8_t*)0x7fff001fed71 = t250;
    *(uint64_t*)0x7fff001fed70 = v4099;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t251;
    *(uint8_t*)0x7fff001fed6e = t252;
    *(uint8_t*)0x7fff001fed6d = t253;
    *(uint8_t*)0x7fff001fed6c = t254;
    *(uint8_t*)0x7fff001fed6b = t255;
    *(uint8_t*)0x7fff001fed6a = t256;
    *(uint8_t*)0x7fff001fed69 = t257;
    *(uint64_t*)0x7fff001fed68 = v4112;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t258;
    *(uint8_t*)0x7fff001fed7e = t259;
    *(uint8_t*)0x7fff001fed7d = t260;
    *(uint8_t*)0x7fff001fed7c = t261;
    *(uint8_t*)0x7fff001fed7b = t262;
    *(uint8_t*)0x7fff001fed7a = t263;
    *(uint8_t*)0x7fff001fed79 = t264;
    *(uint64_t*)0x7fff001fed78 = v4125;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t265;
    *(uint8_t*)0x7fff001fed5e = t266;
    *(uint8_t*)0x7fff001fed5d = t267;
    *(uint8_t*)0x7fff001fed5c = t268;
    *(uint8_t*)0x7fff001fed5b = t269;
    *(uint8_t*)0x7fff001fed5a = t270;
    *(uint8_t*)0x7fff001fed59 = t271;
    *(uint64_t*)0x7fff001fed58 = v4138;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t272;
    *(uint8_t*)0x7fff001fed66 = t273;
    *(uint8_t*)0x7fff001fed65 = t274;
    *(uint8_t*)0x7fff001fed64 = t275;
    *(uint8_t*)0x7fff001fed63 = t276;
    *(uint8_t*)0x7fff001fed62 = t277;
    *(uint8_t*)0x7fff001fed61 = t278;
    *(uint64_t*)0x7fff001fed60 = v4151;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v4164;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t279;
    *(uint8_t*)0x7fff001fede6 = t280;
    *(uint8_t*)0x7fff001fede5 = t281;
    *(uint8_t*)0x7fff001fede4 = t282;
    *(uint8_t*)0x7fff001fede3 = t283;
    *(uint8_t*)0x7fff001fede2 = t284;
    *(uint8_t*)0x7fff001fede1 = t285;
    *(uint64_t*)0x7fff001fede0 = v4177;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t286;
    *(bytes<0>*)<sym> = t287;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t288;
    *(uint8_t*)0x7fff001fedee = t289;
    *(uint8_t*)0x7fff001feded = t290;
    *(uint8_t*)0x7fff001fedec = t291;
    *(uint8_t*)0x7fff001fedeb = t292;
    *(uint8_t*)0x7fff001fedea = t293;
    *(uint8_t*)0x7fff001fede9 = t294;
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4412;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4198;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4194;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4988;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4963;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5385;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5819;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4859;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff027 = t295;
    *(uint8_t*)0x7fff001ff026 = t296;
    *(uint8_t*)0x7fff001ff025 = t297;
    *(uint8_t*)0x7fff001ff024 = t298;
    *(uint8_t*)0x7fff001ff023 = t299;
    *(uint8_t*)0x7fff001ff022 = t300;
    *(uint8_t*)0x7fff001ff021 = t301;
    *(uint64_t*)0x7fff001ff020 = v5141;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x78;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0x7d;
    *(uint8_t*)0x7fff001fee1b = 0x11;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0x27;
    *(uint64_t*)0x7fff001fee18 = v6012;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6280;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x8c;
    *(uint8_t*)0x7fff001fed9e = 0xda;
    *(uint8_t*)0x7fff001fed9d = 0x74;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x90;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0x50;
    *(uint64_t*)0x7fff001fed98 = v6531;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6681;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x3a;
    *(uint8_t*)0x7fff001fee02 = 0xb9;
    *(uint8_t*)0x7fff001fee01 = 0x6d;
    *(uint64_t*)0x7fff001fee00 = v6714;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6749;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6806;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint8_t*)0x7fff001fee43 = 0x90;
    *(uint8_t*)0x7fff001fee42 = 0xb7;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v6531;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
    *(uint64_t*)0x7fff001fee78 = v6850;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7059;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t309;
    *(uint8_t*)0x7fff001feec6 = t310;
    *(uint8_t*)0x7fff001feec5 = t311;
    *(uint8_t*)0x7fff001feec4 = t312;
    *(uint8_t*)0x7fff001feec3 = t313;
    *(uint8_t*)0x7fff001feec2 = t314;
    *(uint8_t*)0x7fff001feec1 = t315;
    *(uint64_t*)0x7fff001feec0 = v7226;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t316;
    *(uint8_t*)0x7fff001feee6 = t317;
    *(uint8_t*)0x7fff001feee5 = t318;
    *(uint8_t*)0x7fff001feee4 = t319;
    *(uint8_t*)0x7fff001feee3 = t320;
    *(uint8_t*)0x7fff001feee2 = t321;
    *(uint8_t*)0x7fff001feee1 = t322;
    *(uint64_t*)0x7fff001feee0 = v6975;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t323;
    *(uint8_t*)0x7fff001fef0e = t324;
    *(uint8_t*)0x7fff001fef0d = t325;
    *(uint8_t*)0x7fff001fef0c = t326;
    *(uint8_t*)0x7fff001fef0b = t327;
    *(uint8_t*)0x7fff001fef0a = t328;
    *(uint8_t*)0x7fff001fef09 = t329;
    *(uint64_t*)0x7fff001fef08 = v7354;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7453;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x1803b5dce: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5dd3;

    // 0x1803b5ddb: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5de0;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t330;
    *(uint8_t*)0x7fff001feff6 = t331;
    *(uint8_t*)0x7fff001feff5 = t332;
    *(uint8_t*)0x7fff001feff4 = t333;
    *(uint8_t*)0x7fff001feff3 = t334;
    *(uint8_t*)0x7fff001feff2 = t335;
    *(uint8_t*)0x7fff001feff1 = t336;
    *(uint64_t*)0x7fff001feff0 = v7617;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t337;
    *(uint8_t*)0x7fff001fefee = t338;
    *(uint8_t*)0x7fff001fefed = t339;
    *(uint8_t*)0x7fff001fefec = t340;
    *(uint8_t*)0x7fff001fefeb = t341;
    *(uint8_t*)0x7fff001fefea = t342;
    *(uint8_t*)0x7fff001fefe9 = t343;
    *(uint64_t*)0x7fff001fefe8 = v7621;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t344;
    *(uint8_t*)0x7fff001fefe6 = t345;
    *(uint8_t*)0x7fff001fefe5 = t346;
    *(uint8_t*)0x7fff001fefe4 = t347;
    *(uint8_t*)0x7fff001fefe3 = t348;
    *(uint8_t*)0x7fff001fefe2 = t349;
    *(uint8_t*)0x7fff001fefe1 = t350;
    *(uint64_t*)0x7fff001fefe0 = v7641;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7631;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t351;
    *(uint8_t*)0x7fff001fefd6 = t352;
    *(uint8_t*)0x7fff001fefd5 = t353;
    *(uint8_t*)0x7fff001fefd4 = t354;
    *(uint8_t*)0x7fff001fefd3 = t355;
    *(uint8_t*)0x7fff001fefd2 = t356;
    *(uint8_t*)0x7fff001fefd1 = t357;
    *(uint64_t*)0x7fff001fefd0 = v7637;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t358;
    *(uint8_t*)0x7fff001fefce = t359;
    *(uint8_t*)0x7fff001fefcd = t360;
    *(uint8_t*)0x7fff001fefcc = t361;
    *(uint8_t*)0x7fff001fefcb = t362;
    *(uint8_t*)0x7fff001fefca = t363;
    *(uint8_t*)0x7fff001fefc9 = t364;
    *(uint64_t*)0x7fff001fefc8 = v7595;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t365;
    *(uint8_t*)0x7fff001fefc6 = t366;
    *(uint8_t*)0x7fff001fefc5 = t367;
    *(uint8_t*)0x7fff001fefc4 = t368;
    *(uint8_t*)0x7fff001fefc3 = t369;
    *(uint8_t*)0x7fff001fefc2 = t370;
    *(uint8_t*)0x7fff001fefc1 = t371;
    *(uint64_t*)0x7fff001fefc0 = v7651;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v7629;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7783;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7783;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v7777;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7882;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t386;
    *(uint8_t*)0x7fff001fef86 = t387;
    *(uint8_t*)0x7fff001fef85 = t388;
    *(uint8_t*)0x7fff001fef84 = t389;
    *(uint8_t*)0x7fff001fef83 = t390;
    *(uint8_t*)0x7fff001fef82 = t391;
    *(uint8_t*)0x7fff001fef81 = t392;
    *(uint64_t*)0x7fff001fef80 = v7779;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t393;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t394;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t395;
    *(uint8_t*)0x7fff001fefae = t396;
    *(uint8_t*)0x7fff001fefad = t397;
    *(uint8_t*)0x7fff001fefac = t398;
    *(uint8_t*)0x7fff001fefab = t399;
    *(uint8_t*)0x7fff001fefaa = t400;
    *(uint8_t*)0x7fff001fefa9 = t401;
    *(uint64_t*)0x7fff001fefa8 = v7901;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t403;
    *(uint8_t*)0x7fff001fefa6 = t404;
    *(uint8_t*)0x7fff001fefa5 = t405;
    *(uint8_t*)0x7fff001fefa4 = t406;
    *(uint8_t*)0x7fff001fefa3 = t407;
    *(uint8_t*)0x7fff001fefa2 = t408;
    *(uint8_t*)0x7fff001fefa1 = t409;
    *(uint64_t*)0x7fff001fefa0 = v7623;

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
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;
```
