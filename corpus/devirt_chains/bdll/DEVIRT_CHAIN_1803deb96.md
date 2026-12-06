# Devirtualized pseudocode — chain bdll_1803deb96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803deb96` |
| seed | `0xb2832e02f6b3eaae` |
| insns_emulated | `3647` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c26ff91` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6328 |
| stmts after lifting | 2214 |
| constant-only writes before fold | 1285 |
| constant-only writes after fold  | 1285 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 734 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x4
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c26ff93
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
   t13 = zext<?>(v3640)
   t14 = zext<?>(v3643)
   t15 = zext<?>(v3651)
   t16 = zext<?>(v3656)
   t17 = (v3664 >> 0x15)
   t18 = zext<?>(v3673)
   t19 = zext<?>(v3676)
   t20 = zext<?>(v3692)
   t21 = (v3693 << 0x15)
   t22 = (v3657 | v3703)
   t23 = zext<?>(v3717)
   t24 = (v3725 >> 0x2a)
   t25 = zext<?>(v3734)
   t26 = zext<?>(v3737)
   t27 = zext<?>(v3753)
   t28 = (v3754 << 0x2a)
   t29 = (v3710 & v3771)
   t30 = (v3773 | v3764)
   t31 = zext<?>(v3787)
   t32 = (v3795 >> 0x3f)
   t33 = concat(0x3ffffffff, (((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0))
   t34 = concat(0x3ffffffff, ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797)))
   t35 = zext<?>(v3822)
   t36 = (v3823 << 0x3f)
   t37 = ((extract<0:0>((v3780 >> 0x3f)) == 0) ? v3780 : (v3780 & (v3780 - 0x8000000000000000)))
   t38 = (v3833 | v3825)
   t39 = (v3846 & v3842)
   t40 = (v3356 & v3842)
   t41 = (v3343 >> 0x25)
   t42 = zext<?>(v3877)
   t43 = (v3878 << 0x25)
   t44 = (v3886 | v3855)
   t45 = (v3893 - v3835)
   t46 = (v3910 + v3835)
   t47 = (v3941 - v3914)
   t48 = (v3933 + v3943)
   t49 = zext<?>(v3967)
   t50 = zext<?>(v3970)
   t51 = zext<?>(v3978)
   t52 = (v3986 >> 0x1e)
   t53 = zext<?>(v4006)
   t54 = zext<?>(v4009)
   t55 = zext<?>(v4025)
   t56 = zext<?>(v4034)
   t57 = (v4026 << 0x1e)
   t58 = (v3979 | v4042)
   t59 = (v4056 >> 0x3c)
   t60 = concat(extract<63:8>(v4058), (extract<7:0>(v4058) + zext<?>(v4067)))
   t61 = (v4217 & v4049)
   t62 = zext<?>(v4227)
   t63 = (v4228 << 0x3c)
   t64 = (v4219 - v3914)
   t65 = (v4237 + v4230)
   t66 = (v3914 + v3961)
   t67 = (v4245 - v3961)
   t68 = concat(extract<63:8>(v4857), 0x1)
   t69 = concat(extract<63:8>(v4857), 0x0)
   t70 = -(v4982)
   t71 = (v5039 - v5026)
   t72 = (v5055 + v5065)
   t73 = (v5047 - v5065)
   t74 = (v5085 + v5077)
   t75 = (v6552 - v6550)
   t76 = (v6572 - v6550)
   t77 = (v6595 + v6587)
   t78 = (v6619 - v6611)
   t79 = -(v6828)
   t80 = (v6842 + v6550)
   t81 = (v7102 - v7094)
   t82 = (v7118 - v7094)
   t83 = (v7104 - v7140)
   t84 = (v7140 + v7094)
   t85 = (v7176 - v7136)
   t86 = (v7212 + v7204)
   t87 = (v7258 - v7260)
   t88 = (v7276 - v7260)
   t89 = (v7260 + v7298)
   t90 = (v7262 - v7298)
   t91 = -(v7334)
   t92 = (v7785 * v7783)
   t93 = (v7791 >> 0x20)
   t94 = (v7800 >> 0x3c)
   t95 = (v7793 >> (zext<64>(extract<7:0>(v7802)) & 0x3f))
   t96 = (v7787 ^ v7809)
   t97 = (v7849 * v7783)
   t98 = (v7856 ^ v7623)
   t99 = (v7911 * v7860)
  t100 = (v7928 ^ v7913)
  t101 = zext<?>(v7939)
  t102 = (v7949 * v7860)
  t103 = (v7955 ^ v7951)
  t104 = (((v7983 | v7987) == 1) ? v7901 : v7973)
  t105 = (((~(v8004) & ~(v8008)) == 1) ? v7957 : v8000)
  t106 = (v8012 * v7860)
  t107 = (v8018 ^ v7623)
  t108 = (v8031 ^ v8014)
  t109 = (v8045 * v7860)
  t110 = (v8051 - v8047)
  t111 = extract<63:56>(v2059)
  t112 = extract<55:48>(v2059)
  t113 = extract<47:40>(v2059)
  t114 = extract<39:32>(v2059)
  t115 = extract<31:24>(v2059)
  t116 = extract<23:16>(v2059)
  t117 = extract<15:8>(v2059)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2056)
  t126 = extract<55:48>(v2056)
  t127 = extract<47:40>(v2056)
  t128 = extract<39:32>(v2056)
  t129 = extract<31:24>(v2056)
  t130 = extract<23:16>(v2056)
  t131 = extract<15:8>(v2056)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2049)
  t140 = extract<55:48>(v2049)
  t141 = extract<47:40>(v2049)
  t142 = extract<39:32>(v2049)
  t143 = extract<31:24>(v2049)
  t144 = extract<23:16>(v2049)
  t145 = extract<15:8>(v2049)
  t146 = extract<63:56>(v2055)
  t147 = extract<55:48>(v2055)
  t148 = extract<47:40>(v2055)
  t149 = extract<39:32>(v2055)
  t150 = extract<31:24>(v2055)
  t151 = extract<23:16>(v2055)
  t152 = extract<15:8>(v2055)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2247)
  t168 = extract<55:48>(v2247)
  t169 = extract<47:40>(v2247)
  t170 = extract<39:32>(v2247)
  t171 = extract<31:24>(v2247)
  t172 = extract<23:16>(v2247)
  t173 = extract<15:8>(v2247)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = (v3358 - v3349)
  t196 = (extract<31:0>(v3367) + zext<?>(v3376))
  t197 = extract<31:0>(v3343)
  t198 = (v3640 & 0x1fffff)
  t199 = extract<31:0>((0x8 + v3343))
  t200 = (v3651 & 0x1fffff)
  t201 = extract<31:0>(v3666)
  t202 = (v3673 & 0x1fffff)
  t203 = (v3656 - v3643)
  t204 = (extract<31:0>(v3666) + zext<?>(v3686))
  t205 = (v3692 & 0x1fffff)
  t206 = extract<31:0>(v3727)
  t207 = (v3734 & 0x1fffff)
  t208 = (v3717 - v3676)
  t209 = (extract<31:0>(v3727) + zext<?>(v3747))
  t210 = (v3753 & 0x1fffff)
  t211 = (v3737 - v3787)
  t212 = ((((~(v3806) & ~(v3810)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3797))
  t213 = zext<?>(v3821)
  t214 = (v3855 - v3848)
  t215 = (extract<31:0>(v3862) + zext<?>(v3871))
  t216 = extract<31:0>(v3844)
  t217 = (v3967 & 0x3fffffff)
  t218 = (v3651 & 0x3fffffff)
  t219 = extract<63:56>(v3844)
  t220 = extract<55:48>(v3844)
  t221 = extract<47:40>(v3844)
  t222 = extract<39:32>(v3844)
  t223 = extract<31:24>(v3844)
  t224 = extract<23:16>(v3844)
  t225 = extract<15:8>(v3844)
  t226 = extract<31:0>(v3999)
  t227 = (v4006 & 0x3fffffff)
  t228 = (v3978 - v3970)
  t229 = (extract<31:0>(v3999) + zext<?>(v4019))
  t230 = (0x3fffffff & v4025)
  t231 = (v4034 - v4009)
  t232 = extract<63:56>(v4086)
  t233 = extract<55:48>(v4086)
  t234 = extract<47:40>(v4086)
  t235 = extract<39:32>(v4086)
  t236 = extract<31:24>(v4086)
  t237 = extract<23:16>(v4086)
  t238 = extract<15:8>(v4086)
  t239 = extract<63:56>(v4099)
  t240 = extract<55:48>(v4099)
  t241 = extract<47:40>(v4099)
  t242 = extract<39:32>(v4099)
  t243 = extract<31:24>(v4099)
  t244 = extract<23:16>(v4099)
  t245 = extract<15:8>(v4099)
  t246 = extract<63:56>(v4112)
  t247 = extract<55:48>(v4112)
  t248 = extract<47:40>(v4112)
  t249 = extract<39:32>(v4112)
  t250 = extract<31:24>(v4112)
  t251 = extract<23:16>(v4112)
  t252 = extract<15:8>(v4112)
  t253 = extract<63:56>(v4125)
  t254 = extract<55:48>(v4125)
  t255 = extract<47:40>(v4125)
  t256 = extract<39:32>(v4125)
  t257 = extract<31:24>(v4125)
  t258 = extract<23:16>(v4125)
  t259 = extract<15:8>(v4125)
  t260 = extract<63:56>(v4138)
  t261 = extract<55:48>(v4138)
  t262 = extract<47:40>(v4138)
  t263 = extract<39:32>(v4138)
  t264 = extract<31:24>(v4138)
  t265 = extract<23:16>(v4138)
  t266 = extract<15:8>(v4138)
  t267 = extract<63:56>(v4151)
  t268 = extract<55:48>(v4151)
  t269 = extract<47:40>(v4151)
  t270 = extract<39:32>(v4151)
  t271 = extract<31:24>(v4151)
  t272 = extract<23:16>(v4151)
  t273 = extract<15:8>(v4151)
  t274 = extract<63:56>(v4177)
  t275 = extract<55:48>(v4177)
  t276 = extract<47:40>(v4177)
  t277 = extract<39:32>(v4177)
  t278 = extract<31:24>(v4177)
  t279 = extract<23:16>(v4177)
  t280 = extract<15:8>(v4177)
  t281 = (extract<7:0>(v4058) + zext<?>(v4067))
  t282 = zext<?>(v4226)
  t283 = extract<63:56>(v4253)
  t284 = extract<55:48>(v4253)
  t285 = extract<47:40>(v4253)
  t286 = extract<39:32>(v4253)
  t287 = extract<31:24>(v4253)
  t288 = extract<23:16>(v4253)
  t289 = extract<15:8>(v4253)
  t290 = extract<63:56>(v5141)
  t291 = extract<55:48>(v5141)
  t292 = extract<47:40>(v5141)
  t293 = extract<39:32>(v5141)
  t294 = extract<31:24>(v5141)
  t295 = extract<23:16>(v5141)
  t296 = extract<15:8>(v5141)
  t297 = extract<63:56>(v6850)
  t298 = extract<55:48>(v6850)
  t299 = extract<47:40>(v6850)
  t300 = extract<39:32>(v6850)
  t301 = extract<31:24>(v6850)
  t302 = extract<23:16>(v6850)
  t303 = extract<15:8>(v6850)
  t304 = extract<63:56>(v7226)
  t305 = extract<55:48>(v7226)
  t306 = extract<47:40>(v7226)
  t307 = extract<39:32>(v7226)
  t308 = extract<31:24>(v7226)
  t309 = extract<23:16>(v7226)
  t310 = extract<15:8>(v7226)
  t311 = extract<63:56>(v6975)
  t312 = extract<55:48>(v6975)
  t313 = extract<47:40>(v6975)
  t314 = extract<39:32>(v6975)
  t315 = extract<31:24>(v6975)
  t316 = extract<23:16>(v6975)
  t317 = extract<15:8>(v6975)
  t318 = extract<63:56>(v7354)
  t319 = extract<55:48>(v7354)
  t320 = extract<47:40>(v7354)
  t321 = extract<39:32>(v7354)
  t322 = extract<31:24>(v7354)
  t323 = extract<23:16>(v7354)
  t324 = extract<15:8>(v7354)
  t325 = extract<63:56>(v7617)
  t326 = extract<55:48>(v7617)
  t327 = extract<47:40>(v7617)
  t328 = extract<39:32>(v7617)
  t329 = extract<31:24>(v7617)
  t330 = extract<23:16>(v7617)
  t331 = extract<15:8>(v7617)
  t332 = extract<63:56>(v7621)
  t333 = extract<55:48>(v7621)
  t334 = extract<47:40>(v7621)
  t335 = extract<39:32>(v7621)
  t336 = extract<31:24>(v7621)
  t337 = extract<23:16>(v7621)
  t338 = extract<15:8>(v7621)
  t339 = extract<63:56>(v7641)
  t340 = extract<55:48>(v7641)
  t341 = extract<47:40>(v7641)
  t342 = extract<39:32>(v7641)
  t343 = extract<31:24>(v7641)
  t344 = extract<23:16>(v7641)
  t345 = extract<15:8>(v7641)
  t346 = extract<63:56>(v7637)
  t347 = extract<55:48>(v7637)
  t348 = extract<47:40>(v7637)
  t349 = extract<39:32>(v7637)
  t350 = extract<31:24>(v7637)
  t351 = extract<23:16>(v7637)
  t352 = extract<15:8>(v7637)
  t353 = extract<63:56>(v7595)
  t354 = extract<55:48>(v7595)
  t355 = extract<47:40>(v7595)
  t356 = extract<39:32>(v7595)
  t357 = extract<31:24>(v7595)
  t358 = extract<23:16>(v7595)
  t359 = extract<15:8>(v7595)
  t360 = extract<63:56>(v7651)
  t361 = extract<55:48>(v7651)
  t362 = extract<47:40>(v7651)
  t363 = extract<39:32>(v7651)
  t364 = extract<31:24>(v7651)
  t365 = extract<23:16>(v7651)
  t366 = extract<15:8>(v7651)
  t367 = extract<63:56>(v7629)
  t368 = extract<55:48>(v7629)
  t369 = extract<47:40>(v7629)
  t370 = extract<39:32>(v7629)
  t371 = extract<31:24>(v7629)
  t372 = extract<23:16>(v7629)
  t373 = extract<15:8>(v7629)
  t374 = extract<63:56>(v7779)
  t375 = extract<55:48>(v7779)
  t376 = extract<47:40>(v7779)
  t377 = extract<39:32>(v7779)
  t378 = extract<31:24>(v7779)
  t379 = extract<23:16>(v7779)
  t380 = extract<15:8>(v7779)
  t381 = extract<63:56>(v7824)
  t382 = extract<55:48>(v7824)
  t383 = extract<47:40>(v7824)
  t384 = extract<39:32>(v7824)
  t385 = extract<31:24>(v7824)
  t386 = extract<23:16>(v7824)
  t387 = extract<15:8>(v7824)
  t388 = extract<31:0>(v7930)
  t389 = -(v7901)
  t390 = extract<63:56>(v7901)
  t391 = extract<55:48>(v7901)
  t392 = extract<47:40>(v7901)
  t393 = extract<39:32>(v7901)
  t394 = extract<31:24>(v7901)
  t395 = extract<23:16>(v7901)
  t396 = extract<15:8>(v7901)
  t397 = -(v7966)
  t398 = extract<63:56>(v7623)
  t399 = extract<55:48>(v7623)
  t400 = extract<47:40>(v7623)
  t401 = extract<39:32>(v7623)
  t402 = extract<31:24>(v7623)
  t403 = extract<23:16>(v7623)
  t404 = extract<15:8>(v7623)
  t405 = extract<7:0>(v8047)
  t406 = (0x2 * extract<7:0>(v8047))
  t407 = (0x3 * extract<7:0>(v8047))
  t408 = (0x4 * extract<7:0>(v8047))
  t409 = (0x5 * extract<7:0>(v8047))
  t410 = (0x6 * extract<7:0>(v8047))
  t411 = (0x7 * extract<7:0>(v8047))
  t412 = (0x8 * extract<7:0>(v8047))
  t413 = (0x9 * extract<7:0>(v8047))
  t414 = (0xa * extract<7:0>(v8047))
  t415 = (0xb * extract<7:0>(v8047))
  t416 = (0xc * extract<7:0>(v8047))
  t417 = (0xd * extract<7:0>(v8047))
  t418 = (0xe * extract<7:0>(v8047))
  t419 = (0xf * extract<7:0>(v8047))
  t420 = (0x10 * extract<7:0>(v8047))
  t421 = (0x11 * extract<7:0>(v8047))
  t422 = (0x12 * extract<7:0>(v8047))
  t423 = (0x13 * extract<7:0>(v8047))
  t424 = (0x14 * extract<7:0>(v8047))
  t425 = (0x15 * extract<7:0>(v8047))
  t426 = (0x16 * extract<7:0>(v8047))
  t427 = (0x17 * extract<7:0>(v8047))
  t428 = (0x18 * extract<7:0>(v8047))
  t429 = (0x19 * extract<7:0>(v8047))
  t430 = (0x1a * extract<7:0>(v8047))
  t431 = (0x1b * extract<7:0>(v8047))
  t432 = (0x1c * extract<7:0>(v8047))
  t433 = (0x1d * extract<7:0>(v8047))
  t434 = (0x1e * extract<7:0>(v8047))
  t435 = (0x1f * extract<7:0>(v8047))
  t436 = (0x20 * extract<7:0>(v8047))
  t437 = (0x21 * extract<7:0>(v8047))
  t438 = (0x22 * extract<7:0>(v8047))
  t439 = (0x23 * extract<7:0>(v8047))
  t440 = (0x24 * extract<7:0>(v8047))
  t441 = (0x25 * extract<7:0>(v8047))
  t442 = (0x26 * extract<7:0>(v8047))
  t443 = (0x27 * extract<7:0>(v8047))
  t444 = (0x28 * extract<7:0>(v8047))
  t445 = (0x29 * extract<7:0>(v8047))
  t446 = (0x2a * extract<7:0>(v8047))
  t447 = (0x2b * extract<7:0>(v8047))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c59a40: mov rax, qword ptr [r12]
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

    // 0x181672b03: add r11, r8
    r11 = v3525;

    // 0x181672b27: mov rcx, rbx
    rcx = v2828;

    // 0x181672b2a: or rcx, r13
    rcx = v3341;

    // 0x181672b2d: imul r14, rcx
    r14 = v3575;

    // 0x181672b3e: mov r13, r10
    r13 = v2792;

    // 0x181672b55: mov esi, r15d
    rsi = t13;

    // 0x181672b58: and esi, r8d
    rsi = t14;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t15;

    // 0x181672b5f: mov ecx, eax
    rcx = t15;

    // 0x181672b61: and ecx, r8d
    rcx = t16;

    // 0x181672b64: mov r9, r15
    r9 = v3343;

    // 0x181672b67: shr r9, 0x15
    r9 = t17;

    // 0x181672b6b: mov ebx, r9d
    rbx = t18;

    // 0x181672b6e: and ebx, r8d
    rbx = t19;

    // 0x181672b73: adc r9d, 0
    r9 = t20;

    // 0x181672b77: mov esi, r9d
    rsi = t20;

    // 0x181672b7a: shl r9, 0x15
    r9 = t21;

    // 0x181672b7e: or rcx, r9
    rcx = t22;

    // 0x181672b81: and esi, r8d
    rsi = t23;

    // 0x181672b84: mov r9, r15
    r9 = v3343;

    // 0x181672b87: shr r9, 0x2a
    r9 = t24;

    // 0x181672b8b: mov r10d, r9d
    r10 = t25;

    // 0x181672b8e: and r10d, r8d
    r10 = t26;

    // 0x181672b93: adc r9d, 0
    r9 = t27;

    // 0x181672b97: mov esi, r9d
    rsi = t27;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t28;

    // 0x181672ba8: and rcx, rbx
    rcx = t29;

    // 0x181672bab: or rcx, r9
    rcx = t30;

    // 0x181672bae: and esi, r8d
    rsi = t31;

    // 0x181672bb1: mov r9, r15
    r9 = v3343;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t32;

    // 0x181672bbb: seta bl
    rbx = t33;

    // 0x181672bbe: xor bl, r9b
    rbx = t34;

    // 0x181672bc1: movzx esi, bl
    rsi = t35;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t36;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t37;

    // 0x181672bcd: or rcx, rsi
    rcx = t38;

    // 0x181672bda: mov r10, r15
    r10 = v3343;

    // 0x181672bdd: mov r9, r15
    r9 = v3343;

    // 0x181672be0: and r9, rsi
    r9 = t39;

    // 0x181672be3: and rdi, rsi
    rdi = t40;

    // 0x181672be6: shr r15, 0x25
    r15 = t41;

    // 0x181672bed: adc r15d, 0
    r15 = t42;

    // 0x181672bf1: shl r15, 0x25
    r15 = t43;

    // 0x181672bf5: or r15, rdi
    r15 = t44;

    // 0x181672bf8: sub r15, rcx
    r15 = t45;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2860;

    // 0x181672bff: imul r15, r8
    r15 = v3900;

    // 0x181672c03: add r15, rcx
    r15 = t46;

    // 0x181672c20: mov rsi, r13
    rsi = v3606;

    // 0x181672c23: sub rsi, r15
    rsi = t47;

    // 0x181672c26: add rcx, rsi
    rcx = t48;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v3341;

    // 0x181672c2d: imul rcx, r13
    rcx = v3951;

    // 0x181672c36: mov edi, r10d
    rdi = t49;

    // 0x181672c39: and edi, esi
    rdi = t50;

    // 0x181672c3b: and eax, esi
    rax = t51;

    // 0x181672c3d: mov r9, r10
    r9 = v3844;

    // 0x181672c44: shr r9, 0x1e
    r9 = t52;

    // 0x181672c48: mov ebx, r9d
    rbx = t53;

    // 0x181672c4b: and ebx, esi
    rbx = t54;

    // 0x181672c4f: adc r9d, 0
    r9 = t55;

    // 0x181672c53: and esi, r9d
    rsi = t56;

    // 0x181672c56: shl r9, 0x1e
    r9 = t57;

    // 0x181672c5a: or rax, r9
    rax = t58;

    // 0x181672c5d: mov rdi, r10
    rdi = v3844;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t59;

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
    rdi = t60;

    // 0x181672d16: and r11, rax
    r11 = t61;

    // 0x181672d19: movzx eax, dil
    rax = t62;

    // 0x181672d1d: shl rax, 0x3c
    rax = t63;

    // 0x181672d21: sub r11, r15
    r11 = t64;

    // 0x181672d24: add r11, rax
    r11 = t65;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = t66;

    // 0x181672d2f: sub r11, rcx
    r11 = t67;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v3255;

    // 0x181672d60: imul rdi, r8
    rdi = v4304;

    // 0x181672d84: imul rcx, r13
    rcx = v4343;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v3472;

    // 0x181672db7: add rdi, rdx
    rdi = v4398;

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
    rdx = t68;

    // 0x181672ec8: and dl, r9b
    rdx = t69;

    // 0x181672ed1: or dl, cl
    rdx = t69;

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
    rax = t70;

    // 0x181672f14: mov rdx, rcx
    rdx = v4982;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v3255;

    // 0x181672f28: sub rcx, r8
    rcx = v5032;

    // 0x181672f2b: sub rcx, rdx
    rcx = t71;

    // 0x181672f2e: add rdx, r8
    rdx = v5026;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v3341;

    // 0x181672f35: imul rax, r12
    rax = v5018;

    // 0x181672f39: add rdx, rax
    rdx = t72;

    // 0x181672f3c: sub rcx, rax
    rcx = t73;

    // 0x181672f49: add r8, rcx
    r8 = t74;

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

    // 0x181672f7a: add r8, rdx
    r8 = v5069;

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

    // 0x1816733e1: sub r14, rax
    r14 = v6475;

    // 0x1816733f8: add rsi, rax
    rsi = v6501;

    // 0x18167340c: add rbx, rcx
    rbx = v6519;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v3844;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4086;

    // 0x18167341e: sub rdi, r11
    rdi = t75;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v5539;

    // 0x181673425: mov rax, r14
    rax = v6562;

    // 0x181673439: sub rcx, r11
    rcx = t76;

    // 0x18167343c: sub rcx, rax
    rcx = v6579;

    // 0x181673449: add rdx, rcx
    rdx = t77;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5819;

    // 0x181673453: imul rdx, r9
    rdx = v6597;

    // 0x181673457: add rdx, rax
    rdx = v6607;

    // 0x18167345a: mov rcx, rdi
    rcx = v6554;

    // 0x18167345d: sub rcx, rdx
    rcx = t78;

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

    // 0x1816734ee: sub rdi, r15
    rdi = v6764;

    // 0x181673509: or r13, rax
    r13 = v6782;

    // 0x18167350c: mov rax, rcx
    rax = v6633;

    // 0x18167350f: neg rax
    rax = t79;

    // 0x181673516: add rax, rcx
    rax = v6633;

    // 0x181673519: add rax, r11
    rax = t80;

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

    // 0x18167355e: or rdi, r13
    rdi = v6920;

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
    rdx = t81;

    // 0x1816735cd: mov rbx, r12
    rbx = v6918;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3844;

    // 0x1816735d8: sub rsi, rcx
    rsi = t82;

    // 0x1816735db: sub rsi, rbx
    rsi = v7120;

    // 0x1816735de: imul rsi, r9
    rsi = v7128;

    // 0x1816735e2: lea r14, [rbx + rsi]
    r14 = v7136;

    // 0x1816735e6: sub rdx, r14
    rdx = t83;

    // 0x1816735e9: add r14, rcx
    r14 = t84;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1816735f6: sub rax, rbx
    rax = v7168;

    // 0x1816735f9: sub rax, rsi
    rax = t85;

    // 0x181673600: add r14, rdx
    r14 = v7150;

    // 0x181673603: sub rax, rdx
    rax = v7184;

    // 0x181673610: add r11, rax
    r11 = t86;

    // 0x181673617: add r11, r14
    r11 = v7196;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4138;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4151;

    // 0x18167363a: sub rax, rcx
    rax = t87;

    // 0x18167363d: mov rdi, r12
    rdi = v6918;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4164;

    // 0x18167364b: sub rsi, rcx
    rsi = t88;

    // 0x18167364e: sub rsi, rdi
    rsi = v7278;

    // 0x181673651: imul rsi, r9
    rsi = v7286;

    // 0x181673655: add rsi, rdi
    rsi = v7294;

    // 0x181673658: add rcx, rsi
    rcx = t89;

    // 0x18167365b: sub rax, rsi
    rax = t90;

    // 0x181673662: add rcx, rax
    rcx = v7306;

    // 0x181673665: add rax, rsi
    rax = v7298;

    // 0x181673668: neg rax
    rax = t91;

    // 0x18167366f: add rax, rcx
    rax = v7326;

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
    r13 = v6747;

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

    // 0x1816736e3: add r8, r15
    r8 = v7525;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v7533;

    // 0x181673701: mov r12, rdx
    r12 = v7234;

    // 0x18167370b: pop rbp
    rbp = v2057;

    // 0x1803e4ea0: mov rsp, r12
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

    // 0x18006d4e4: mov r14, r8
    r14 = v7601;

    // 0x18006d4e7: mov r12, rdx
    r12 = v7611;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v7609;

    // 0x18006d4f7: mov rdi, r9
    rdi = v7623;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t92;

    // 0x18006d4fe: mov r8, rdi
    r8 = v7787;

    // 0x18006d501: shr r8, 0x20
    r8 = t93;

    // 0x18006d505: mov rcx, rdi
    rcx = v7787;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t94;

    // 0x18006d50c: shr r8, cl
    r8 = t95;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v5141;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v7828;

    // 0x18006d52d: sub rcx, r15
    rcx = v7830;

    // 0x18006d539: xor rdi, r8
    rdi = t96;

    // 0x18006d53c: imul rdi, rdx
    rdi = t97;

    // 0x18006d540: xor rdi, r9
    rdi = t98;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v7826;

    // 0x18006d54f: sub rcx, r12
    rcx = v7880;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v7777;

    // 0x18006d55b: sub rax, r12
    rax = v7828;

    // 0x18006d568: imul rcx, rdi
    rcx = t99;

    // 0x18006d57b: xor r13, rcx
    r13 = t100;

    // 0x18006d57e: mov rbp, rax
    rbp = v7903;

    // 0x18006d581: mov ecx, r13d
    rcx = t101;

    // 0x18006d591: imul rcx, rdi
    rcx = t102;

    // 0x18006d59f: xor rdx, rcx
    rdx = t103;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v7957;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v7964;

    // 0x18006d5a8: add rbp, rax
    rbp = v7903;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t104;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t105;

    // 0x18006d5c8: imul rax, rdi
    rax = t106;

    // 0x18006d5db: xor rcx, r9
    rcx = t107;

    // 0x18006d5de: xor rcx, rax
    rcx = t108;

    // 0x18006d5eb: imul rax, rdi
    rax = t109;

    // 0x18006d5f6: sub r8, rax
    r8 = t110;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8010;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee7f = t118;
    *(uint8_t*)0x7fff001fee7e = t119;
    *(uint8_t*)0x7fff001fee7d = t120;
    *(uint8_t*)0x7fff001fee7c = t121;
    *(uint8_t*)0x7fff001fee7b = t122;
    *(uint8_t*)0x7fff001fee7a = t123;
    *(uint8_t*)0x7fff001fee79 = t124;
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
    *(uint8_t*)0x7fff001fee27 = t125;
    *(uint8_t*)0x7fff001fee26 = t126;
    *(uint8_t*)0x7fff001fee25 = t127;
    *(uint8_t*)0x7fff001fee24 = t128;
    *(uint8_t*)0x7fff001fee23 = t129;
    *(uint8_t*)0x7fff001fee22 = t130;
    *(uint8_t*)0x7fff001fee21 = t131;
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
    *(uint8_t*)0x7fff001feebf = t132;
    *(uint8_t*)0x7fff001feebe = t133;
    *(uint8_t*)0x7fff001feebd = t134;
    *(uint8_t*)0x7fff001feebc = t135;
    *(uint8_t*)0x7fff001feebb = t136;
    *(uint8_t*)0x7fff001feeba = t137;
    *(uint8_t*)0x7fff001feeb9 = t138;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t139;
    *(uint8_t*)0x7fff001feec6 = t140;
    *(uint8_t*)0x7fff001feec5 = t141;
    *(uint8_t*)0x7fff001feec4 = t142;
    *(uint8_t*)0x7fff001feec3 = t143;
    *(uint8_t*)0x7fff001feec2 = t144;
    *(uint8_t*)0x7fff001feec1 = t145;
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
    *(uint8_t*)0x7fff001feee7 = t146;
    *(uint8_t*)0x7fff001feee6 = t147;
    *(uint8_t*)0x7fff001feee5 = t148;
    *(uint8_t*)0x7fff001feee4 = t149;
    *(uint8_t*)0x7fff001feee3 = t150;
    *(uint8_t*)0x7fff001feee2 = t151;
    *(uint8_t*)0x7fff001feee1 = t152;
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
    *(uint8_t*)0x7fff001feeff = t153;
    *(uint8_t*)0x7fff001feefe = t154;
    *(uint8_t*)0x7fff001feefd = t155;
    *(uint8_t*)0x7fff001feefc = t156;
    *(uint8_t*)0x7fff001feefb = t157;
    *(uint8_t*)0x7fff001feefa = t158;
    *(uint8_t*)0x7fff001feef9 = t159;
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
    *(uint8_t*)0x7fff001fef0f = t160;
    *(uint8_t*)0x7fff001fef0e = t161;
    *(uint8_t*)0x7fff001fef0d = t162;
    *(uint8_t*)0x7fff001fef0c = t163;
    *(uint8_t*)0x7fff001fef0b = t164;
    *(uint8_t*)0x7fff001fef0a = t165;
    *(uint8_t*)0x7fff001fef09 = t166;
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
    *(uint8_t*)0x7fff001fef37 = t167;
    *(uint8_t*)0x7fff001fef36 = t168;
    *(uint8_t*)0x7fff001fef35 = t169;
    *(uint8_t*)0x7fff001fef34 = t170;
    *(uint8_t*)0x7fff001fef33 = t171;
    *(uint8_t*)0x7fff001fef32 = t172;
    *(uint8_t*)0x7fff001fef31 = t173;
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
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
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
    *(uint8_t*)0x7fff001fef7f = t181;
    *(uint8_t*)0x7fff001fef7e = t182;
    *(uint8_t*)0x7fff001fef7d = t183;
    *(uint8_t*)0x7fff001fef7c = t184;
    *(uint8_t*)0x7fff001fef7b = t185;
    *(uint8_t*)0x7fff001fef7a = t186;
    *(uint8_t*)0x7fff001fef79 = t187;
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
    *(uint8_t*)0x7fff001fefbf = t188;
    *(uint8_t*)0x7fff001fefbe = t189;
    *(uint8_t*)0x7fff001fefbd = t190;
    *(uint8_t*)0x7fff001fefbc = t191;
    *(uint8_t*)0x7fff001fefbb = t192;
    *(uint8_t*)0x7fff001fefba = t193;
    *(uint8_t*)0x7fff001fefb9 = t194;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803debad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c59a51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c59a62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x49c6c5bcf40c68b5;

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
    *(bytes<0>*)<sym> = 0x49c6c5bcf40c68b6;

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
    *(bytes<0>*)<sym> = 0x31188edb9318067e;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t195;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t196;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3341;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xf5c29be2cca27b96;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3472;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xb0;
    *(uint8_t*)0x7fff001fedde = 0x8e;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0xbd;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x6e;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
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
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0xdd;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x8b;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0x8e;
    *(uint64_t*)0x7fff001feda0 = v3619;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t197;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t198;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t199;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t200;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t201;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t202;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t203;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t204;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t205;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t207;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t208;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t209;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t210;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t211;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t212;
    *(bytes<0>*)<sym> = t213;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t214;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t215;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t216;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t217;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t218;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t219;
    *(uint8_t*)0x7fff001fedce = t220;
    *(uint8_t*)0x7fff001fedcd = t221;
    *(uint8_t*)0x7fff001fedcc = t222;
    *(uint8_t*)0x7fff001fedcb = t223;
    *(uint8_t*)0x7fff001fedca = t224;
    *(uint8_t*)0x7fff001fedc9 = t225;
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t226;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t227;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t228;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t229;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t230;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t231;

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
    *(uint8_t*)0x7fff001fedf7 = t232;
    *(uint8_t*)0x7fff001fedf6 = t233;
    *(uint8_t*)0x7fff001fedf5 = t234;
    *(uint8_t*)0x7fff001fedf4 = t235;
    *(uint8_t*)0x7fff001fedf3 = t236;
    *(uint8_t*)0x7fff001fedf2 = t237;
    *(uint8_t*)0x7fff001fedf1 = t238;
    *(uint64_t*)0x7fff001fedf0 = v4086;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t239;
    *(uint8_t*)0x7fff001fed76 = t240;
    *(uint8_t*)0x7fff001fed75 = t241;
    *(uint8_t*)0x7fff001fed74 = t242;
    *(uint8_t*)0x7fff001fed73 = t243;
    *(uint8_t*)0x7fff001fed72 = t244;
    *(uint8_t*)0x7fff001fed71 = t245;
    *(uint64_t*)0x7fff001fed70 = v4099;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t246;
    *(uint8_t*)0x7fff001fed6e = t247;
    *(uint8_t*)0x7fff001fed6d = t248;
    *(uint8_t*)0x7fff001fed6c = t249;
    *(uint8_t*)0x7fff001fed6b = t250;
    *(uint8_t*)0x7fff001fed6a = t251;
    *(uint8_t*)0x7fff001fed69 = t252;
    *(uint64_t*)0x7fff001fed68 = v4112;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t253;
    *(uint8_t*)0x7fff001fed7e = t254;
    *(uint8_t*)0x7fff001fed7d = t255;
    *(uint8_t*)0x7fff001fed7c = t256;
    *(uint8_t*)0x7fff001fed7b = t257;
    *(uint8_t*)0x7fff001fed7a = t258;
    *(uint8_t*)0x7fff001fed79 = t259;
    *(uint64_t*)0x7fff001fed78 = v4125;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t260;
    *(uint8_t*)0x7fff001fed5e = t261;
    *(uint8_t*)0x7fff001fed5d = t262;
    *(uint8_t*)0x7fff001fed5c = t263;
    *(uint8_t*)0x7fff001fed5b = t264;
    *(uint8_t*)0x7fff001fed5a = t265;
    *(uint8_t*)0x7fff001fed59 = t266;
    *(uint64_t*)0x7fff001fed58 = v4138;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t267;
    *(uint8_t*)0x7fff001fed66 = t268;
    *(uint8_t*)0x7fff001fed65 = t269;
    *(uint8_t*)0x7fff001fed64 = t270;
    *(uint8_t*)0x7fff001fed63 = t271;
    *(uint8_t*)0x7fff001fed62 = t272;
    *(uint8_t*)0x7fff001fed61 = t273;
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
    *(uint8_t*)0x7fff001fede7 = t274;
    *(uint8_t*)0x7fff001fede6 = t275;
    *(uint8_t*)0x7fff001fede5 = t276;
    *(uint8_t*)0x7fff001fede4 = t277;
    *(uint8_t*)0x7fff001fede3 = t278;
    *(uint8_t*)0x7fff001fede2 = t279;
    *(uint8_t*)0x7fff001fede1 = t280;
    *(uint64_t*)0x7fff001fede0 = v4177;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t281;
    *(bytes<0>*)<sym> = t282;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t283;
    *(uint8_t*)0x7fff001fedee = t284;
    *(uint8_t*)0x7fff001feded = t285;
    *(uint8_t*)0x7fff001fedec = t286;
    *(uint8_t*)0x7fff001fedeb = t287;
    *(uint8_t*)0x7fff001fedea = t288;
    *(uint8_t*)0x7fff001fede9 = t289;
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
    *(uint8_t*)0x7fff001ff027 = t290;
    *(uint8_t*)0x7fff001ff026 = t291;
    *(uint8_t*)0x7fff001ff025 = t292;
    *(uint8_t*)0x7fff001ff024 = t293;
    *(uint8_t*)0x7fff001ff023 = t294;
    *(uint8_t*)0x7fff001ff022 = t295;
    *(uint8_t*)0x7fff001ff021 = t296;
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
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x76;
    *(uint8_t*)0x7fff001fed9d = 0x4b;
    *(uint8_t*)0x7fff001fed9c = 0x56;
    *(uint8_t*)0x7fff001fed9b = 0x13;
    *(uint8_t*)0x7fff001fed9a = 0xbf;
    *(uint8_t*)0x7fff001fed99 = 0x7d;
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
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0x76;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0x7d;
    *(uint64_t*)0x7fff001fee40 = v6531;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t297;
    *(uint8_t*)0x7fff001fee7e = t298;
    *(uint8_t*)0x7fff001fee7d = t299;
    *(uint8_t*)0x7fff001fee7c = t300;
    *(uint8_t*)0x7fff001fee7b = t301;
    *(uint8_t*)0x7fff001fee7a = t302;
    *(uint8_t*)0x7fff001fee79 = t303;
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
    *(uint8_t*)0x7fff001feec7 = t304;
    *(uint8_t*)0x7fff001feec6 = t305;
    *(uint8_t*)0x7fff001feec5 = t306;
    *(uint8_t*)0x7fff001feec4 = t307;
    *(uint8_t*)0x7fff001feec3 = t308;
    *(uint8_t*)0x7fff001feec2 = t309;
    *(uint8_t*)0x7fff001feec1 = t310;
    *(uint64_t*)0x7fff001feec0 = v7226;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
    *(uint64_t*)0x7fff001feee0 = v6975;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t318;
    *(uint8_t*)0x7fff001fef0e = t319;
    *(uint8_t*)0x7fff001fef0d = t320;
    *(uint8_t*)0x7fff001fef0c = t321;
    *(uint8_t*)0x7fff001fef0b = t322;
    *(uint8_t*)0x7fff001fef0a = t323;
    *(uint8_t*)0x7fff001fef09 = t324;
    *(uint64_t*)0x7fff001fef08 = v7354;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7453;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x1803e4ea3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4ea8;

    // 0x1803e4eb0: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4eb5;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t325;
    *(uint8_t*)0x7fff001feff6 = t326;
    *(uint8_t*)0x7fff001feff5 = t327;
    *(uint8_t*)0x7fff001feff4 = t328;
    *(uint8_t*)0x7fff001feff3 = t329;
    *(uint8_t*)0x7fff001feff2 = t330;
    *(uint8_t*)0x7fff001feff1 = t331;
    *(uint64_t*)0x7fff001feff0 = v7617;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t332;
    *(uint8_t*)0x7fff001fefee = t333;
    *(uint8_t*)0x7fff001fefed = t334;
    *(uint8_t*)0x7fff001fefec = t335;
    *(uint8_t*)0x7fff001fefeb = t336;
    *(uint8_t*)0x7fff001fefea = t337;
    *(uint8_t*)0x7fff001fefe9 = t338;
    *(uint64_t*)0x7fff001fefe8 = v7621;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t339;
    *(uint8_t*)0x7fff001fefe6 = t340;
    *(uint8_t*)0x7fff001fefe5 = t341;
    *(uint8_t*)0x7fff001fefe4 = t342;
    *(uint8_t*)0x7fff001fefe3 = t343;
    *(uint8_t*)0x7fff001fefe2 = t344;
    *(uint8_t*)0x7fff001fefe1 = t345;
    *(uint64_t*)0x7fff001fefe0 = v7641;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7631;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t346;
    *(uint8_t*)0x7fff001fefd6 = t347;
    *(uint8_t*)0x7fff001fefd5 = t348;
    *(uint8_t*)0x7fff001fefd4 = t349;
    *(uint8_t*)0x7fff001fefd3 = t350;
    *(uint8_t*)0x7fff001fefd2 = t351;
    *(uint8_t*)0x7fff001fefd1 = t352;
    *(uint64_t*)0x7fff001fefd0 = v7637;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t353;
    *(uint8_t*)0x7fff001fefce = t354;
    *(uint8_t*)0x7fff001fefcd = t355;
    *(uint8_t*)0x7fff001fefcc = t356;
    *(uint8_t*)0x7fff001fefcb = t357;
    *(uint8_t*)0x7fff001fefca = t358;
    *(uint8_t*)0x7fff001fefc9 = t359;
    *(uint64_t*)0x7fff001fefc8 = v7595;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t360;
    *(uint8_t*)0x7fff001fefc6 = t361;
    *(uint8_t*)0x7fff001fefc5 = t362;
    *(uint8_t*)0x7fff001fefc4 = t363;
    *(uint8_t*)0x7fff001fefc3 = t364;
    *(uint8_t*)0x7fff001fefc2 = t365;
    *(uint8_t*)0x7fff001fefc1 = t366;
    *(uint64_t*)0x7fff001fefc0 = v7651;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t367;
    *(uint8_t*)0x7fff001fefbe = t368;
    *(uint8_t*)0x7fff001fefbd = t369;
    *(uint8_t*)0x7fff001fefbc = t370;
    *(uint8_t*)0x7fff001fefbb = t371;
    *(uint8_t*)0x7fff001fefba = t372;
    *(uint8_t*)0x7fff001fefb9 = t373;
    *(uint64_t*)0x7fff001fefb8 = v7629;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v7777;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v7777;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v7779;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7882;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t381;
    *(uint8_t*)0x7fff001fef86 = t382;
    *(uint8_t*)0x7fff001fef85 = t383;
    *(uint8_t*)0x7fff001fef84 = t384;
    *(uint8_t*)0x7fff001fef83 = t385;
    *(uint8_t*)0x7fff001fef82 = t386;
    *(uint8_t*)0x7fff001fef81 = t387;
    *(uint64_t*)0x7fff001fef80 = v7824;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t389;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t390;
    *(uint8_t*)0x7fff001fefae = t391;
    *(uint8_t*)0x7fff001fefad = t392;
    *(uint8_t*)0x7fff001fefac = t393;
    *(uint8_t*)0x7fff001fefab = t394;
    *(uint8_t*)0x7fff001fefaa = t395;
    *(uint8_t*)0x7fff001fefa9 = t396;
    *(uint64_t*)0x7fff001fefa8 = v7901;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t398;
    *(uint8_t*)0x7fff001fefa6 = t399;
    *(uint8_t*)0x7fff001fefa5 = t400;
    *(uint8_t*)0x7fff001fefa4 = t401;
    *(uint8_t*)0x7fff001fefa3 = t402;
    *(uint8_t*)0x7fff001fefa2 = t403;
    *(uint8_t*)0x7fff001fefa1 = t404;
    *(uint64_t*)0x7fff001fefa0 = v7623;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c26eb73: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t405;
    *(uint8_t*)0x147b018df2d3b29c = t405;

    // 0x42d739e94c26eb75: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t406;
    *(uint8_t*)0x147b018df2d3b29c = t406;

    // 0x42d739e94c26eb77: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t407;
    *(uint8_t*)0x147b018df2d3b29c = t407;

    // 0x42d739e94c26eb79: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t408;
    *(uint8_t*)0x147b018df2d3b29c = t408;

    // 0x42d739e94c26eb7b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t409;
    *(uint8_t*)0x147b018df2d3b29c = t409;

    // 0x42d739e94c26eb7d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t410;
    *(uint8_t*)0x147b018df2d3b29c = t410;

    // 0x42d739e94c26eb7f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t411;
    *(uint8_t*)0x147b018df2d3b29c = t411;

    // 0x42d739e94c26eb81: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t412;
    *(uint8_t*)0x147b018df2d3b29c = t412;

    // 0x42d739e94c26eb83: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t413;
    *(uint8_t*)0x147b018df2d3b29c = t413;

    // 0x42d739e94c26eb85: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t414;
    *(uint8_t*)0x147b018df2d3b29c = t414;

    // 0x42d739e94c26eb87: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t415;
    *(uint8_t*)0x147b018df2d3b29c = t415;

    // 0x42d739e94c26eb89: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t416;
    *(uint8_t*)0x147b018df2d3b29c = t416;

    // 0x42d739e94c26eb8b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t417;
    *(uint8_t*)0x147b018df2d3b29c = t417;

    // 0x42d739e94c26eb8d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t418;
    *(uint8_t*)0x147b018df2d3b29c = t418;

    // 0x42d739e94c26eb8f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t419;
    *(uint8_t*)0x147b018df2d3b29c = t419;

    // 0x42d739e94c26eb91: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t420;
    *(uint8_t*)0x147b018df2d3b29c = t420;

    // 0x42d739e94c26eb93: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t421;
    *(uint8_t*)0x147b018df2d3b29c = t421;

    // 0x42d739e94c26eb95: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t422;
    *(uint8_t*)0x147b018df2d3b29c = t422;

    // 0x42d739e94c26eb97: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t423;
    *(uint8_t*)0x147b018df2d3b29c = t423;

    // 0x42d739e94c26eb99: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t424;
    *(uint8_t*)0x147b018df2d3b29c = t424;

    // 0x42d739e94c26eb9b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t425;
    *(uint8_t*)0x147b018df2d3b29c = t425;

    // 0x42d739e94c26eb9d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t426;
    *(uint8_t*)0x147b018df2d3b29c = t426;

    // 0x42d739e94c26eb9f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t427;
    *(uint8_t*)0x147b018df2d3b29c = t427;

    // 0x42d739e94c26eba1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t428;
    *(uint8_t*)0x147b018df2d3b29c = t428;

    // 0x42d739e94c26eba3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t429;
    *(uint8_t*)0x147b018df2d3b29c = t429;

    // 0x42d739e94c26eba5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t430;
    *(uint8_t*)0x147b018df2d3b29c = t430;

    // 0x42d739e94c26eba7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t431;
    *(uint8_t*)0x147b018df2d3b29c = t431;

    // 0x42d739e94c26eba9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t432;
    *(uint8_t*)0x147b018df2d3b29c = t432;

    // 0x42d739e94c26ebab: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t433;
    *(uint8_t*)0x147b018df2d3b29c = t433;

    // 0x42d739e94c26ebad: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t434;
    *(uint8_t*)0x147b018df2d3b29c = t434;

    // 0x42d739e94c26ebaf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t435;
    *(uint8_t*)0x147b018df2d3b29c = t435;

    // 0x42d739e94c26ebb1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t436;
    *(uint8_t*)0x147b018df2d3b29c = t436;

    // 0x42d739e94c26ebb3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t437;
    *(uint8_t*)0x147b018df2d3b29c = t437;

    // 0x42d739e94c26ebb5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t438;
    *(uint8_t*)0x147b018df2d3b29c = t438;

    // 0x42d739e94c26ebb7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t439;
    *(uint8_t*)0x147b018df2d3b29c = t439;

    // 0x42d739e94c26ebb9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t440;
    *(uint8_t*)0x147b018df2d3b29c = t440;

    // 0x42d739e94c26ebbb: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t441;
    *(uint8_t*)0x147b018df2d3b29c = t441;

    // 0x42d739e94c26ebbd: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t442;
    *(uint8_t*)0x147b018df2d3b29c = t442;

    // 0x42d739e94c26ebbf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t443;
    *(uint8_t*)0x147b018df2d3b29c = t443;

    // 0x42d739e94c26ebc1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t444;
    *(uint8_t*)0x147b018df2d3b29c = t444;

    // 0x42d739e94c26ebc3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t445;
    *(uint8_t*)0x147b018df2d3b29c = t445;

    // 0x42d739e94c26ebc5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t446;
    *(uint8_t*)0x147b018df2d3b29c = t446;

    // 0x42d739e94c26ebc7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t447;
    *(uint8_t*)0x147b018df2d3b29c = t447;
```
