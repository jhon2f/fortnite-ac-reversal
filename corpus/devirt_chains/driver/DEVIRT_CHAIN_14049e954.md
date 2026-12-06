# Devirtualized pseudocode — chain driver_14049e954

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049e954` |
| seed | `0x630bc4f06bed3deb` |
| insns_emulated | `3704` |
| expected_insns | `813` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x161a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 781 |
| raw mem_writes | 6648 |
| stmts after lifting | 1855 |
| constant-only writes before fold | 1028 |
| constant-only writes after fold  | 1028 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x161c
```

## CSE common sub-expressions

```
    t1 = (v3458 & v3480)
    t2 = (v3480 >> 0x2a)
    t3 = (v3529 & v3527)
    t4 = (v3525 >> 0x25)
    t5 = (v3594 & v3527)
    t6 = (v3627 >> 0x26)
    t7 = zext<?>(v3672)
    t8 = (v3596 & v3527)
    t9 = (v3696 << 0x26)
   t10 = (v3704 | v3681)
   t11 = (v3758 - v3750)
   t12 = (v3768 + v3760)
   t13 = (v3780 + v3788)
   t14 = (v3826 ^ v3824)
   t15 = (v3830 * v3824)
   t16 = (v3841 >> 0x3c)
   t17 = (v3850 >> 0x20)
   t18 = (v3852 >> (zext<64>(extract<7:0>(v3843)) & 0x3f))
   t19 = (v3868 ^ v3866)
   t20 = (v3870 * v3866)
   t21 = (v3881 >> 0x3c)
   t22 = (v3890 >> 0x20)
   t23 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t24 = (v3859 ^ v3837)
   t25 = (v3906 * v3824)
   t26 = (v3899 ^ v3877)
   t27 = (v3917 * v3866)
   t28 = (v3930 ^ v3928)
   t29 = (v3932 * v3928)
   t30 = (v3943 >> 0x3c)
   t31 = (v3952 >> 0x20)
   t32 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t33 = (v3961 ^ v3939)
   t34 = (v3968 * v3928)
   t35 = (v3975 ^ v3924)
   t36 = (v3988 ^ v3986)
   t37 = (v4001 * v3986)
   t38 = (v4012 >> 0x3c)
   t39 = (v4021 >> 0x20)
   t40 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
   t41 = (v4037 ^ v3979)
   t42 = (v4030 ^ v4008)
   t43 = (v4046 * v3986)
   t44 = (v4053 ^ v3924)
   t45 = (v4064 ^ v4057)
   t46 = (v3913 ^ v3924)
   t47 = (v4091 + v4073)
   t48 = (v4066 | v4039)
   t49 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t50 = (v4119 ^ v4117)
   t51 = (v4121 * v4117)
   t52 = (v4132 >> 0x3c)
   t53 = (v4141 >> 0x20)
   t54 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t55 = (v4150 ^ v4128)
   t56 = (v4157 * v4117)
   t57 = (v4164 ^ v3924)
   t58 = concat(0x0, ((v4190 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4238)
   t60 = (v4093 * v4246)
   t61 = (v4506 - v4478)
   t62 = (v4516 + v4478)
   t63 = (v4607 - v4614)
   t64 = (v4630 + v4622)
   t65 = (v4752 - v4644)
   t66 = (v4710 - v4644)
   t67 = (v4779 - v4775)
   t68 = (v4848 + v4787)
   t69 = (v4795 + v5077)
   t70 = (v5103 + v4644)
   t71 = (v5113 - v5105)
   t72 = (v5339 - v4644)
   t73 = (v5357 - v4775)
   t74 = (v5365 - v5077)
   t75 = (v5373 - v5136)
   t76 = (v5389 + v5381)
   t77 = (v5105 + v5207)
   t78 = (v5399 + v5136)
   t79 = (v5407 + v5460)
   t80 = (v5489 * v5220)
   t81 = (v5513 * v4239)
   t82 = -(v5515)
   t83 = (v5220 + v5543)
   t84 = (v5683 + v5543)
   t85 = (v5691 - v5561)
   t86 = (v5561 + v5709)
   t87 = (v5561 + v5515)
   t88 = (v5505 - v5715)
   t89 = (v5723 - v5709)
   t90 = (v5741 + v5713)
   t91 = (v5551 - v5713)
   t92 = (v5749 + v5767)
   t93 = (v5757 - v5767)
   t94 = (v5796 + v5771)
   t95 = (v5222 - v5834)
   t96 = (v5853 | v4488)
   t97 = (v5862 * v5836)
   t98 = (v5872 - v5834)
   t99 = (v5879 - v5864)
  t100 = (v5895 + v5887)
  t101 = (v5864 + v5834)
  t102 = (v5836 - v5864)
  t103 = (v5905 + v5915)
  t104 = (v5907 - v5915)
  t105 = (v5957 + v5921)
  t106 = (v6161 | v6152)
  t107 = (v6170 | v5789)
  t108 = (v6187 | v6021)
  t109 = (v6194 * v6179)
  t110 = (v6226 | v5846)
  t111 = (v6316 ^ v6324)
  t112 = (v6324 - v6326)
  t113 = (v6341 * v6159)
  t114 = (v6349 - v6326)
  t115 = (v6351 - v6345)
  t116 = (v6343 - v6345)
  t117 = (v6345 + v6326)
  t118 = (v6375 + v6379)
  t119 = (v6367 - v6379)
  t120 = (v6408 - v6326)
  t121 = (v5855 * v6410)
  t122 = (v6401 - v6326)
  t123 = (v6422 - v6418)
  t124 = (v6438 + v6430)
  t125 = (v6454 - v6418)
  t126 = (v6456 - v6450)
  t127 = (v6485 + v6383)
  t128 = (v6418 + v6326)
  t129 = (v6508 + v6450)
  t130 = (v6474 + v6510)
  t131 = (v6539 - v6537)
  t132 = (v6549 + v6541)
  t133 = (v6537 + v6563)
  t134 = (v6565 + v6559)
  t135 = (v6581 - v6573)
  t136 = (v6593 + v6591)
  t137 = (v6646 * v6159)
  t138 = (v6665 + v6650)
  t139 = (v6650 - v6675)
  t140 = (v6687 + v6679)
  t141 = (v6648 * v6701)
  t142 = (v6679 - v6697)
  t143 = (v6701 + v6707)
  t144 = (v6707 - v6723)
  t145 = (v6735 + v6727)
  t146 = (v6727 - v6745)
  t147 = (v6749 + v6757)
  t148 = (v6759 + 0x5fa58)
  t149 = (v6703 + v3729)
  t150 = (v6779 + v6675)
  t151 = (v6787 + v6697)
  t152 = (v6795 + v6723)
  t153 = (v6803 + v6745)
  t154 = (v6827 + v6819)
  t155 = (v6829 + v5470)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = (v3650 - v3531)
  t241 = (extract<31:0>(v3657) + zext<?>(v3666))
  t242 = extract<63:56>(v3711)
  t243 = extract<55:48>(v3711)
  t244 = extract<47:40>(v3711)
  t245 = extract<39:32>(v3711)
  t246 = extract<31:24>(v3711)
  t247 = extract<23:16>(v3711)
  t248 = extract<15:8>(v3711)
  t249 = extract<63:56>(v3792)
  t250 = extract<55:48>(v3792)
  t251 = extract<47:40>(v3792)
  t252 = extract<39:32>(v3792)
  t253 = extract<31:24>(v3792)
  t254 = extract<23:16>(v3792)
  t255 = extract<15:8>(v3792)
  t256 = extract<63:56>(v3828)
  t257 = extract<55:48>(v3828)
  t258 = extract<47:40>(v3828)
  t259 = extract<39:32>(v3828)
  t260 = extract<31:24>(v3828)
  t261 = extract<23:16>(v3828)
  t262 = extract<15:8>(v3828)
  t263 = extract<63:56>(v4073)
  t264 = extract<55:48>(v4073)
  t265 = extract<47:40>(v4073)
  t266 = extract<39:32>(v4073)
  t267 = extract<31:24>(v4073)
  t268 = extract<23:16>(v4073)
  t269 = extract<15:8>(v4073)
  t270 = (v4168 - v4175)
  t271 = (extract<31:0>(v4194) & extract<31:0>(v4115))
  t272 = extract<63:56>(v4239)
  t273 = extract<55:48>(v4239)
  t274 = extract<47:40>(v4239)
  t275 = extract<39:32>(v4239)
  t276 = extract<31:24>(v4238)
  t277 = extract<23:16>(v4238)
  t278 = extract<15:8>(v4238)
  t279 = extract<63:56>(v4775)
  t280 = extract<55:48>(v4775)
  t281 = extract<47:40>(v4775)
  t282 = extract<39:32>(v4775)
  t283 = extract<31:24>(v4775)
  t284 = extract<23:16>(v4775)
  t285 = extract<15:8>(v4775)
  t286 = extract<63:56>(v5224)
  t287 = extract<55:48>(v5224)
  t288 = extract<47:40>(v5224)
  t289 = extract<39:32>(v5224)
  t290 = extract<31:24>(v5224)
  t291 = extract<23:16>(v5224)
  t292 = extract<15:8>(v5224)
  t293 = extract<63:56>(v5237)
  t294 = extract<55:48>(v5237)
  t295 = extract<47:40>(v5237)
  t296 = extract<39:32>(v5237)
  t297 = extract<31:24>(v5237)
  t298 = extract<23:16>(v5237)
  t299 = extract<15:8>(v5237)
  t300 = extract<63:56>(v5250)
  t301 = extract<55:48>(v5250)
  t302 = extract<47:40>(v5250)
  t303 = extract<39:32>(v5250)
  t304 = extract<31:24>(v5250)
  t305 = extract<23:16>(v5250)
  t306 = extract<15:8>(v5250)
  t307 = extract<63:56>(v5263)
  t308 = extract<55:48>(v5263)
  t309 = extract<47:40>(v5263)
  t310 = extract<39:32>(v5263)
  t311 = extract<31:24>(v5263)
  t312 = extract<23:16>(v5263)
  t313 = extract<15:8>(v5263)
  t314 = extract<63:56>(v5291)
  t315 = extract<55:48>(v5291)
  t316 = extract<47:40>(v5291)
  t317 = extract<39:32>(v5291)
  t318 = extract<31:24>(v5291)
  t319 = extract<23:16>(v5291)
  t320 = extract<15:8>(v5291)
  t321 = extract<63:56>(v5470)
  t322 = extract<55:48>(v5470)
  t323 = extract<47:40>(v5470)
  t324 = extract<39:32>(v5470)
  t325 = extract<31:24>(v5470)
  t326 = extract<23:16>(v5470)
  t327 = extract<15:8>(v5470)
  t328 = extract<63:56>(v5810)
  t329 = extract<55:48>(v5810)
  t330 = extract<47:40>(v5810)
  t331 = extract<39:32>(v5810)
  t332 = extract<31:24>(v5810)
  t333 = extract<23:16>(v5810)
  t334 = extract<15:8>(v5810)
  t335 = extract<63:56>(v5800)
  t336 = extract<55:48>(v5800)
  t337 = extract<47:40>(v5800)
  t338 = extract<39:32>(v5800)
  t339 = extract<31:24>(v5800)
  t340 = extract<23:16>(v5800)
  t341 = extract<15:8>(v5800)
  t342 = extract<63:56>(v5961)
  t343 = extract<55:48>(v5961)
  t344 = extract<47:40>(v5961)
  t345 = extract<39:32>(v5961)
  t346 = extract<31:24>(v5961)
  t347 = extract<23:16>(v5961)
  t348 = extract<15:8>(v5961)
  t349 = extract<63:56>(v6042)
  t350 = extract<55:48>(v6042)
  t351 = extract<47:40>(v6042)
  t352 = extract<39:32>(v6042)
  t353 = extract<31:24>(v6042)
  t354 = extract<23:16>(v6042)
  t355 = extract<15:8>(v6042)
  t356 = extract<63:56>(v6205)
  t357 = extract<55:48>(v6205)
  t358 = extract<47:40>(v6205)
  t359 = extract<39:32>(v6205)
  t360 = extract<31:24>(v6205)
  t361 = extract<23:16>(v6205)
  t362 = extract<15:8>(v6205)
  t363 = extract<63:56>(v6282)
  t364 = extract<55:48>(v6282)
  t365 = extract<47:40>(v6282)
  t366 = extract<39:32>(v6282)
  t367 = extract<31:24>(v6282)
  t368 = extract<23:16>(v6282)
  t369 = extract<15:8>(v6282)
  t370 = extract<63:56>(v6489)
  t371 = extract<55:48>(v6489)
  t372 = extract<47:40>(v6489)
  t373 = extract<39:32>(v6489)
  t374 = extract<31:24>(v6489)
  t375 = extract<23:16>(v6489)
  t376 = extract<15:8>(v6489)
  t377 = extract<63:56>(v6518)
  t378 = extract<55:48>(v6518)
  t379 = extract<47:40>(v6518)
  t380 = extract<39:32>(v6518)
  t381 = extract<31:24>(v6518)
  t382 = extract<23:16>(v6518)
  t383 = extract<15:8>(v6518)
  t384 = extract<63:56>(v6609)
  t385 = extract<55:48>(v6609)
  t386 = extract<47:40>(v6609)
  t387 = extract<39:32>(v6609)
  t388 = extract<31:24>(v6609)
  t389 = extract<23:16>(v6609)
  t390 = extract<15:8>(v6609)
  t391 = extract<7:0>(v6903)
  t392 = (0x2 * extract<7:0>(v6903))
  t393 = (0x3 * extract<7:0>(v6903))
  t394 = (0x4 * extract<7:0>(v6903))
  t395 = (0x5 * extract<7:0>(v6903))
  t396 = (0x6 * extract<7:0>(v6903))
  t397 = (0x7 * extract<7:0>(v6903))
  t398 = (0x8 * extract<7:0>(v6903))
  t399 = (0x9 * extract<7:0>(v6903))
  t400 = (0xa * extract<7:0>(v6903))
  t401 = (0xb * extract<7:0>(v6903))
  t402 = (0xc * extract<7:0>(v6903))
  t403 = (0xd * extract<7:0>(v6903))
  t404 = (0xe * extract<7:0>(v6903))
  t405 = (0xf * extract<7:0>(v6903))
  t406 = (0x10 * extract<7:0>(v6903))
  t407 = (0x11 * extract<7:0>(v6903))
  t408 = (0x12 * extract<7:0>(v6903))
  t409 = (0x13 * extract<7:0>(v6903))
  t410 = (0x14 * extract<7:0>(v6903))
  t411 = (0x15 * extract<7:0>(v6903))
  t412 = (0x16 * extract<7:0>(v6903))
  t413 = (0x17 * extract<7:0>(v6903))
  t414 = (0x18 * extract<7:0>(v6903))
  t415 = (0x19 * extract<7:0>(v6903))
  t416 = (0x1a * extract<7:0>(v6903))
  t417 = (0x1b * extract<7:0>(v6903))
  t418 = (0x1c * extract<7:0>(v6903))
  t419 = (0x1d * extract<7:0>(v6903))
  t420 = (0x1e * extract<7:0>(v6903))
  t421 = (0x1f * extract<7:0>(v6903))
  t422 = (0x20 * extract<7:0>(v6903))
  t423 = (0x21 * extract<7:0>(v6903))
  t424 = (0x22 * extract<7:0>(v6903))
  t425 = (0x23 * extract<7:0>(v6903))
  t426 = (0x24 * extract<7:0>(v6903))
  t427 = (0x25 * extract<7:0>(v6903))
  t428 = (0x26 * extract<7:0>(v6903))
  t429 = (0x27 * extract<7:0>(v6903))
  t430 = (0x28 * extract<7:0>(v6903))
  t431 = (0x29 * extract<7:0>(v6903))
  t432 = (0x2a * extract<7:0>(v6903))
  t433 = (0x2b * extract<7:0>(v6903))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410532e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab599f: mov rbp, rsp
    rbp = v2783;

    // 0x142ab59a9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142ab59b1: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x142ab59b9: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142ab59ff: imul r14, rsi
    r14 = v2870;

    // 0x142ab5a58: mov r11, r13
    r11 = v2807;

    // 0x142ab5a5b: xor r11, r10
    r11 = v2969;

    // 0x142ab5a62: mov rcx, r11
    rcx = v2980;

    // 0x142ab5a69: mov r9, r11
    r9 = v2980;

    // 0x142ab5a91: mov r11, r13
    r11 = v2807;

    // 0x142ab5a94: xor r11, r10
    r11 = v3030;

    // 0x142ab5a9b: mov rcx, r11
    rcx = v3041;

    // 0x142ab5aa2: mov rsi, r11
    rsi = v3041;

    // 0x142ab5acd: mov r11, r13
    r11 = v2807;

    // 0x142ab5ad0: xor r11, r9
    r11 = v3097;

    // 0x142ab5ad7: mov rcx, r11
    rcx = v3108;

    // 0x142ab5ade: mov rbx, r11
    rbx = v3108;

    // 0x142ab5b01: or rcx, r10
    rcx = v3090;

    // 0x142ab5b11: mov r10, r13
    r10 = v2807;

    // 0x142ab5b14: xor r10, r9
    r10 = v3180;

    // 0x142ab5b1b: mov rcx, r10
    rcx = v3191;

    // 0x142ab5b22: mov r11, r10
    r11 = v3191;

    // 0x142ab5b51: imul r8, rcx
    r8 = v3011;

    // 0x142ab5b6b: mov r10, qword ptr [rbp - 8]
    r10 = v2929;

    // 0x142ab5b6f: imul rcx, r10
    rcx = v3300;

    // 0x142ab5b86: mov r8, rdi
    r8 = v3331;

    // 0x142ab5bad: imul rdi, r8
    rdi = v3373;

    // 0x142ab5bd8: mov r14, r15
    r14 = v2809;

    // 0x142ab5bf9: mov rdx, r13
    rdx = v2807;

    // 0x142ab5bff: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142ab5c07: and rax, r9
    rax = t1;

    // 0x142ab5c0a: mov r8, r13
    r8 = v2807;

    // 0x142ab5c15: shr r9, 0x2a
    r9 = t2;

    // 0x142ab5c1d: add r8, r9
    r8 = v3509;

    // 0x142ab5c20: imul rdi, r10
    rdi = v3450;

    // 0x142ab5c24: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142ab5c36: mov r10, r11
    r10 = v3525;

    // 0x142ab5c39: and r10, r9
    r10 = t3;

    // 0x142ab5c3f: mov rbx, r8
    rbx = v3513;

    // 0x142ab5c4a: add r8, rax
    r8 = v3538;

    // 0x142ab5c4f: mov r15, r8
    r15 = v3559;

    // 0x142ab5c55: add r15, r15
    r15 = v3577;

    // 0x142ab5c58: lea rax, [r8 + r11]
    rax = v3525;

    // 0x142ab5c5c: mov rdx, rax
    rdx = v3592;

    // 0x142ab5c5f: sub rax, r15
    rax = v3592;

    // 0x142ab5c65: mov r15, r8
    r15 = v3559;

    // 0x142ab5c6f: mov rbx, r11
    rbx = v3525;

    // 0x142ab5c72: shr r11, 0x25
    r11 = t4;

    // 0x142ab5c7d: and rdx, r9
    rdx = t5;

    // 0x142ab5c80: shr rbx, 0x26
    rbx = t6;

    // 0x142ab5c87: adc r15d, ebx
    r15 = t7;

    // 0x142ab5c8a: and rax, r9
    rax = t8;

    // 0x142ab5c90: sbb r15d, r8d
    r15 = t7;

    // 0x142ab5c93: shl r15, 0x26
    r15 = t9;

    // 0x142ab5c97: or r15, rax
    r15 = t10;

    // 0x142ab5ca1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142ab5cb6: mov rax, r15
    rax = v3711;

    // 0x142ab5cb9: sub rax, rcx
    rax = t11;

    // 0x142ab5cc6: add rdx, rax
    rdx = t12;

    // 0x142ab5cd6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3770;

    // 0x142ab5cdb: add rax, rdx
    rax = t13;

    // 0x142ab5ce2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142ab5cf5: mov rdi, rcx
    rdi = v3811;

    // 0x142ab5cf8: mov r11, rcx
    r11 = v3811;

    // 0x142ab5cfb: xor rdi, rax
    rdi = t14;

    // 0x142ab5cfe: imul rdi, rax
    rdi = t15;

    // 0x142ab5d02: mov rcx, rdi
    rcx = v3837;

    // 0x142ab5d05: shr rcx, 0x3c
    rcx = t16;

    // 0x142ab5d09: mov r10, rdi
    r10 = v3837;

    // 0x142ab5d0c: shr r10, 0x20
    r10 = t17;

    // 0x142ab5d10: shr r10, cl
    r10 = t18;

    // 0x142ab5d1d: mov r9, r11
    r9 = v3828;

    // 0x142ab5d20: xor r9, r8
    r9 = t19;

    // 0x142ab5d23: imul r9, r8
    r9 = t20;

    // 0x142ab5d27: mov rcx, r9
    rcx = v3877;

    // 0x142ab5d2a: shr rcx, 0x3c
    rcx = t21;

    // 0x142ab5d2e: mov rdx, r9
    rdx = v3877;

    // 0x142ab5d31: shr rdx, 0x20
    rdx = t22;

    // 0x142ab5d35: shr rdx, cl
    rdx = t23;

    // 0x142ab5d38: xor r10, rdi
    r10 = t24;

    // 0x142ab5d3b: imul r10, rax
    r10 = t25;

    // 0x142ab5d3f: xor rdx, r9
    rdx = t26;

    // 0x142ab5d42: imul rdx, r8
    rdx = t27;

    // 0x142ab5d50: mov r8, r11
    r8 = v3828;

    // 0x142ab5d53: xor r8, rdi
    r8 = t28;

    // 0x142ab5d56: imul r8, rdi
    r8 = t29;

    // 0x142ab5d5a: mov rcx, r8
    rcx = v3939;

    // 0x142ab5d5d: shr rcx, 0x3c
    rcx = t30;

    // 0x142ab5d61: mov rax, r8
    rax = v3939;

    // 0x142ab5d64: shr rax, 0x20
    rax = t31;

    // 0x142ab5d68: shr rax, cl
    rax = t32;

    // 0x142ab5d6b: xor rax, r8
    rax = t33;

    // 0x142ab5d6e: imul rax, rdi
    rax = t34;

    // 0x142ab5d72: xor rax, rdx
    rax = t35;

    // 0x142ab5d7f: mov r8, r11
    r8 = v3828;

    // 0x142ab5d89: xor r8, rdi
    r8 = t36;

    // 0x142ab5d8c: imul r8, rdi
    r8 = t37;

    // 0x142ab5d90: mov rcx, r8
    rcx = v4008;

    // 0x142ab5d93: shr rcx, 0x3c
    rcx = t38;

    // 0x142ab5d97: mov r9, r8
    r9 = v4008;

    // 0x142ab5d9a: shr r9, 0x20
    r9 = t39;

    // 0x142ab5d9e: shr r9, cl
    r9 = t40;

    // 0x142ab5dab: xor rcx, rax
    rcx = t41;

    // 0x142ab5dae: xor r9, r8
    r9 = t42;

    // 0x142ab5db1: imul r9, rdi
    r9 = t43;

    // 0x142ab5db5: xor r9, rdx
    r9 = t44;

    // 0x142ab5dc2: xor r8, r9
    r8 = t45;

    // 0x142ab5dc5: xor r10, rdx
    r10 = t46;

    // 0x142ab5dd9: add rax, r10
    rax = t47;

    // 0x142ab5dde: or r8, rcx
    r8 = t48;

    // 0x142ab5de1: sete dil
    rdi = t49;

    // 0x142ab5def: mov r9, r11
    r9 = v3828;

    // 0x142ab5df2: xor r9, r8
    r9 = t50;

    // 0x142ab5df5: imul r9, r8
    r9 = t51;

    // 0x142ab5df9: mov rcx, r9
    rcx = v4128;

    // 0x142ab5dfc: shr rcx, 0x3c
    rcx = t52;

    // 0x142ab5e00: mov r10, r9
    r10 = v4128;

    // 0x142ab5e03: shr r10, 0x20
    r10 = t53;

    // 0x142ab5e07: shr r10, cl
    r10 = t54;

    // 0x142ab5e0a: xor r10, r9
    r10 = t55;

    // 0x142ab5e0d: imul r10, r8
    r10 = t56;

    // 0x142ab5e11: xor r10, rdx
    r10 = t57;

    // 0x142ab5e23: sete dl
    rdx = t58;

    // 0x142ab5e26: mov r10, rdx
    r10 = v4192;

    // 0x142ab5e38: mov r9, r12
    r9 = v4196;

    // 0x142ab5e42: mov rcx, r9
    rcx = v4209;

    // 0x142ab5e49: mov rdx, r9
    rdx = v4209;

    // 0x142ab5e53: and r10d, edi
    r10 = t59;

    // 0x142ab5e56: mov rbx, r10
    rbx = v4239;

    // 0x142ab5e6e: mov r8, r12
    r8 = v4196;

    // 0x142ab5e78: mov rcx, r8
    rcx = v4281;

    // 0x142ab5e7f: mov r9, r8
    r9 = v4281;

    // 0x142ab5eaa: mov r10, r12
    r10 = v4196;

    // 0x142ab5eb4: mov rcx, r10
    rcx = v4348;

    // 0x142ab5ebb: mov r8, r10
    r8 = v4348;

    // 0x142ab5ed9: mov r10, r12
    r10 = v4196;

    // 0x142ab5ee3: mov rcx, r10
    rcx = v4406;

    // 0x142ab5eea: mov r11, r10
    r11 = v4406;

    // 0x142ab5f1b: imul rax, rbx
    rax = t60;

    // 0x142ab5f1f: mov rbx, r14
    rbx = v3438;

    // 0x142ab5f25: mov r11, qword ptr [rbp - 0x20]
    r11 = v2837;

    // 0x142ab5f3a: sub rdi, rax
    rdi = t61;

    // 0x142ab5f3d: imul rdi, r9
    rdi = v4508;

    // 0x142ab5f4b: mov r14, r9
    r14 = v4534;

    // 0x142ab5f58: mov r9, r12
    r9 = v4196;

    // 0x142ab5f62: mov rcx, r9
    rcx = v4549;

    // 0x142ab5f69: mov r10, r9
    r10 = v4549;

    // 0x142ab5f84: add rdi, rax
    rdi = t62;

    // 0x142ab5f87: sub r10, rdi
    r10 = t63;

    // 0x142ab5f94: add r13, r10
    r13 = t64;

    // 0x142ab5f9b: add r13, rdi
    r13 = v4614;

    // 0x142ab5fa8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2807;

    // 0x142ab5fac: xor rdx, rax
    rdx = v4652;

    // 0x142ab5fb3: mov rcx, rdx
    rcx = v4663;

    // 0x142ab5fba: mov rdi, rdx
    rdi = v4663;

    // 0x142ab5fce: mov rdx, rdi
    rdx = v4703;

    // 0x142ab5fd8: mov r9, qword ptr [rbp - 0x50]
    r9 = v3252;

    // 0x142ab5fdc: mov rax, qword ptr [rbp - 8]
    rax = v2929;

    // 0x142ab5ff3: sub rcx, r13
    rcx = t65;

    // 0x142ab5ffd: imul rcx, rax
    rcx = v4754;

    // 0x142ab6001: sub rdx, r13
    rdx = t66;

    // 0x142ab6004: sub rdx, rcx
    rdx = t67;

    // 0x142ab6007: mov r14, rcx
    r14 = v4775;

    // 0x142ab6018: mov r8, r12
    r8 = v4196;

    // 0x142ab6022: mov rcx, r8
    rcx = v4819;

    // 0x142ab6029: mov rax, r8
    rax = v4819;

    // 0x142ab603d: add rdi, rdx
    rdi = t68;

    // 0x142ab6051: mov r8, r12
    r8 = v4196;

    // 0x142ab605b: mov rcx, r8
    rcx = v4880;

    // 0x142ab6062: mov rdx, r8
    rdx = v4880;

    // 0x142ab6080: mov r8, r12
    r8 = v4196;

    // 0x142ab608a: mov rcx, r8
    rcx = v4938;

    // 0x142ab6091: mov r10, r8
    r10 = v4938;

    // 0x142ab60cc: mov r8, r12
    r8 = v4196;

    // 0x142ab60d6: mov rcx, r8
    rcx = v5021;

    // 0x142ab60dd: mov r10, r8
    r10 = v5021;

    // 0x142ab60fe: imul rdi, r9
    rdi = v4850;

    // 0x142ab6102: mov r11, qword ptr [rbp - 0x10]
    r11 = v3331;

    // 0x142ab6110: lea rdx, [r14 + rdi]
    rdx = t69;

    // 0x142ab6114: add rdx, r13
    rdx = t70;

    // 0x142ab6121: sub r9, rdx
    r9 = t71;

    // 0x142ab612c: imul r9, r8
    r9 = v5115;

    // 0x142ab614f: mov rcx, r12
    rcx = v5176;

    // 0x142ab6156: mov r15, r12
    r15 = v5176;

    // 0x142ab6160: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142ab6164: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x142ab616e: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x142ab6172: mov rbx, qword ptr [rcx + 0x30]
    rbx = v2050;

    // 0x142ab6176: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x142ab6181: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x142ab618f: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x142ab619a: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x142ab61a8: mov rsi, qword ptr [rcx + 0x198]
    rsi = v2729;

    // 0x142ab61c0: mov r14, qword ptr [rbp - 0x18]
    r14 = v3792;

    // 0x142ab61c4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3401;

    // 0x142ab61cc: mov rcx, qword ptr [rbp - 8]
    rcx = v5154;

    // 0x142ab61ef: sub r15, r13
    r15 = t72;

    // 0x142ab61f2: sub r15, qword ptr [rbp - 0x30]
    r15 = t73;

    // 0x142ab61f6: sub r15, rdi
    r15 = t74;

    // 0x142ab61f9: sub r15, r9
    r15 = t75;

    // 0x142ab6206: add rdi, r15
    rdi = t76;

    // 0x142ab6209: add rdx, r10
    rdx = t77;

    // 0x142ab620c: add rdx, r9
    rdx = t78;

    // 0x142ab6213: mov rax, qword ptr [rbp - 0x40]
    rax = v4482;

    // 0x142ab621f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2807;

    // 0x142ab6223: mov r9, rsi
    r9 = v5438;

    // 0x142ab6237: add rdx, rax
    rdx = t79;

    // 0x142ab623a: add rdx, rdi
    rdx = v5462;

    // 0x142ab624b: imul rdi, r8
    rdi = t80;

    // 0x142ab624f: mov r13, r9
    r13 = v5442;

    // 0x142ab6255: sub rdi, r9
    rdi = v5491;

    // 0x142ab6258: mov r10, rdi
    r10 = v5505;

    // 0x142ab625b: imul r10, qword ptr [rbp - 0x58]
    r10 = t81;

    // 0x142ab6260: mov r12, qword ptr [rbp - 0x80]
    r12 = v4578;

    // 0x142ab6264: mov rax, r12
    rax = v5519;

    // 0x142ab6267: or rax, qword ptr [rbp - 0x48]
    rax = v4488;

    // 0x142ab626f: mov r14, r13
    r14 = v5497;

    // 0x142ab6272: sub r14, r10
    r14 = t82;

    // 0x142ab6275: add r8, r14
    r8 = t83;

    // 0x142ab6278: mov rdx, r8
    rdx = v5551;

    // 0x142ab627b: imul rdx, rax
    rdx = v5559;

    // 0x142ab6291: mov rax, rsi
    rax = v5438;

    // 0x142ab6294: mov r9, rsi
    r9 = v5438;

    // 0x142ab62ad: or r15, rax
    r15 = v5578;

    // 0x142ab62d0: add rcx, rax
    rcx = v5667;

    // 0x142ab62d3: add rcx, r14
    rcx = t84;

    // 0x142ab62d6: sub rcx, rdx
    rcx = t85;

    // 0x142ab62d9: mov r11, qword ptr [rbp - 0x68]
    r11 = v4762;

    // 0x142ab62dd: imul rcx, r11
    rcx = v5699;

    // 0x142ab62e1: lea rax, [rdx + rcx]
    rax = t86;

    // 0x142ab62e5: add rdx, r10
    rdx = t87;

    // 0x142ab62e8: sub rdi, rdx
    rdi = t88;

    // 0x142ab62eb: sub rdi, rcx
    rdi = t89;

    // 0x142ab62ee: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5442;

    // 0x142ab62f2: add rcx, r10
    rcx = v5515;

    // 0x142ab62f5: add rcx, rax
    rcx = t90;

    // 0x142ab62f8: sub r8, rax
    r8 = t91;

    // 0x142ab62fb: mov r9, qword ptr [rbp - 0x50]
    r9 = v4727;

    // 0x142ab62ff: imul rdi, r9
    rdi = v5731;

    // 0x142ab6303: add rcx, rdi
    rcx = t92;

    // 0x142ab6306: sub r8, rdi
    r8 = t93;

    // 0x142ab6309: mov rdi, qword ptr [rbp - 8]
    rdi = v5308;

    // 0x142ab630d: or rdi, qword ptr [rbp - 0x20]
    rdi = v5123;

    // 0x142ab6311: imul r8, rdi
    r8 = v5779;

    // 0x142ab6315: add r8, rcx
    r8 = t94;

    // 0x142ab6318: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x142ab631c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5470;

    // 0x142ab6327: mov r10, qword ptr [rbp - 0x28]
    r10 = v5250;

    // 0x142ab632b: sub rbx, r10
    rbx = t95;

    // 0x142ab632e: mov rdx, r12
    rdx = v5519;

    // 0x142ab6331: or rdx, qword ptr [rbp - 0x58]
    rdx = v4239;

    // 0x142ab6335: mov rsi, rdx
    rsi = v5846;

    // 0x142ab6338: or rsi, qword ptr [rbp - 0x48]
    rsi = t96;

    // 0x142ab633c: mov rax, rsi
    rax = v5855;

    // 0x142ab633f: imul rax, rbx
    rax = t97;

    // 0x142ab634d: mov r15, qword ptr [rbp - 0x40]
    r15 = v4482;

    // 0x142ab6354: sub rcx, r10
    rcx = t98;

    // 0x142ab6357: sub rcx, rax
    rcx = t99;

    // 0x142ab6364: add r8, rcx
    r8 = t100;

    // 0x142ab6367: lea rcx, [rax + r10]
    rcx = t101;

    // 0x142ab636b: sub rbx, rax
    rbx = t102;

    // 0x142ab636e: imul r8, r11
    r8 = v5897;

    // 0x142ab6372: mov rax, r11
    rax = v5707;

    // 0x142ab6375: add rcx, r8
    rcx = t103;

    // 0x142ab6378: sub rbx, r8
    rbx = t104;

    // 0x142ab637b: mov r8, rdi
    r8 = v5789;

    // 0x142ab6385: imul rbx, r8
    rbx = v5929;

    // 0x142ab6389: add rbx, rcx
    rbx = t105;

    // 0x142ab639b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2899;

    // 0x142ab63a2: or r8, rcx
    r8 = v5986;

    // 0x142ab63a5: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x142ab63a9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3828;

    // 0x142ab63b0: sub rcx, r11
    rcx = v6004;

    // 0x142ab63b3: or r8, r9
    r8 = v5765;

    // 0x142ab63b6: mov r15, r9
    r15 = v5765;

    // 0x142ab63bc: imul r8, rcx
    r8 = v6006;

    // 0x142ab63c0: add r8, r11
    r8 = v6030;

    // 0x142ab63c3: mov rbx, r8
    rbx = v6034;

    // 0x142ab63cf: mov r8, rcx
    r8 = v6044;

    // 0x142ab63d2: or r8, r9
    r8 = v6046;

    // 0x142ab63d8: lea r10, [rcx + r8]
    r10 = v6057;

    // 0x142ab63e3: add rcx, r9
    rcx = v6046;

    // 0x142ab640c: or r8, r9
    r8 = v6102;

    // 0x142ab640f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4488;

    // 0x142ab6416: mov r10, qword ptr [rbp - 0x58]
    r10 = v4239;

    // 0x142ab641a: mov rcx, r10
    rcx = v6159;

    // 0x142ab641d: or rcx, rbx
    rcx = t106;

    // 0x142ab6420: or rcx, r12
    rcx = v6163;

    // 0x142ab6423: mov r12, qword ptr [rbp - 0x78]
    r12 = v5224;

    // 0x142ab6427: sub r12, r8
    r12 = v6177;

    // 0x142ab642a: or rcx, rdi
    rcx = t107;

    // 0x142ab642d: or rcx, r15
    rcx = t108;

    // 0x142ab6430: imul rcx, r12
    rcx = t109;

    // 0x142ab6434: add rcx, r8
    rcx = v6201;

    // 0x142ab643e: mov rcx, rbx
    rcx = v6152;

    // 0x142ab6444: or rcx, rdx
    rcx = t110;

    // 0x142ab6447: mov rax, qword ptr [rbp - 0x18]
    rax = v5442;

    // 0x142ab644b: sub r11, rax
    r11 = v6002;

    // 0x142ab6452: add rax, rcx
    rax = v6250;

    // 0x142ab6455: sub r13, rcx
    r13 = v5497;

    // 0x142ab6458: add r13, qword ptr [rbp - 0xc0]
    r13 = v3711;

    // 0x142ab645f: imul r13, rdi
    r13 = v6270;

    // 0x142ab6463: add r13, rax
    r13 = v6278;

    // 0x142ab646d: mov r12, r14
    r12 = v5808;

    // 0x142ab647a: mov rax, qword ptr [rbp - 0x40]
    rax = v4482;

    // 0x142ab648e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5237;

    // 0x142ab6495: xor rdx, rdi
    rdx = t111;

    // 0x142ab6498: sub rdi, rdx
    rdi = t112;

    // 0x142ab649b: mov rcx, rdi
    rcx = v6333;

    // 0x142ab649e: mov rbx, rdi
    rbx = v6333;

    // 0x142ab64a1: imul rcx, r10
    rcx = t113;

    // 0x142ab64a5: mov r8, qword ptr [rbp - 0x90]
    r8 = v5276;

    // 0x142ab64ac: sub r8, rdx
    r8 = t114;

    // 0x142ab64af: sub r8, rcx
    r8 = t115;

    // 0x142ab64b2: sub rbx, rcx
    rbx = t116;

    // 0x142ab64b5: lea rdi, [rcx + rdx]
    rdi = t117;

    // 0x142ab64b9: mov r13, qword ptr [rbp - 0x30]
    r13 = v5523;

    // 0x142ab64bd: imul r8, r13
    r8 = v6359;

    // 0x142ab64c1: add rdi, r8
    rdi = t118;

    // 0x142ab64c4: sub rbx, r8
    rbx = t119;

    // 0x142ab64d4: mov r14, qword ptr [rbp - 0x98]
    r14 = v5263;

    // 0x142ab64db: sub r14, rdx
    r14 = t120;

    // 0x142ab64de: imul rsi, r14
    rsi = t121;

    // 0x142ab64e2: sub rcx, rdx
    rcx = t122;

    // 0x142ab64e5: sub rcx, rsi
    rcx = t123;

    // 0x142ab64f2: add r8, rcx
    r8 = t124;

    // 0x142ab64f5: mov r11, qword ptr [rbp - 0x68]
    r11 = v4762;

    // 0x142ab64f9: imul r8, r11
    r8 = v6440;

    // 0x142ab64fd: mov rcx, r14
    rcx = v6410;

    // 0x142ab6500: sub rcx, rsi
    rcx = t125;

    // 0x142ab6503: sub rcx, r8
    rcx = t126;

    // 0x142ab6506: mov rax, qword ptr [rbp - 0x28]
    rax = v5939;

    // 0x142ab650a: imul rcx, rax
    rcx = v6464;

    // 0x142ab650e: or rax, r11
    rax = v6472;

    // 0x142ab6511: imul rbx, rax
    rbx = v6391;

    // 0x142ab6515: add rbx, rdi
    rbx = t127;

    // 0x142ab6520: lea rax, [rsi + rdx]
    rax = t128;

    // 0x142ab6524: add rax, r8
    rax = t129;

    // 0x142ab6527: add rcx, rax
    rcx = t130;

    // 0x142ab6532: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4073;

    // 0x142ab6539: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4703;

    // 0x142ab6540: sub rdx, rcx
    rdx = t131;

    // 0x142ab654d: add rax, rdx
    rax = t132;

    // 0x142ab6550: imul rax, r15
    rax = v6551;

    // 0x142ab6554: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5207;

    // 0x142ab655b: add rcx, rsi
    rcx = t133;

    // 0x142ab655e: add rcx, rax
    rcx = t134;

    // 0x142ab656b: sub rax, rcx
    rax = t135;

    // 0x142ab656e: mov rdx, rcx
    rdx = v6573;

    // 0x142ab657b: add rcx, rdx
    rcx = t136;

    // 0x142ab657e: mov rbx, qword ptr [rbp - 8]
    rbx = v5308;

    // 0x142ab6586: add rcx, rax
    rcx = v6595;

    // 0x142ab65ac: mov rax, r10
    rax = v6159;

    // 0x142ab65af: imul rsi, r10
    rsi = t137;

    // 0x142ab65c5: add rdx, rsi
    rdx = t138;

    // 0x142ab65c8: imul rdx, r13
    rdx = v6667;

    // 0x142ab65cc: sub rsi, rdx
    rsi = t139;

    // 0x142ab65d9: add rcx, rsi
    rcx = t140;

    // 0x142ab65dc: imul rcx, r11
    rcx = v6689;

    // 0x142ab65ea: imul rax, rdi
    rax = t141;

    // 0x142ab65ee: sub rsi, rcx
    rsi = t142;

    // 0x142ab65f1: add rdi, rsi
    rdi = t143;

    // 0x142ab65f4: imul rdi, r15
    rdi = v6715;

    // 0x142ab65f8: sub rsi, rdi
    rsi = t144;

    // 0x142ab6605: add r8, rsi
    r8 = t145;

    // 0x142ab6608: imul r8, qword ptr [rbp - 0x20]
    r8 = v6737;

    // 0x142ab660d: sub rsi, r8
    rsi = t146;

    // 0x142ab661a: add rsi, r9
    rsi = t147;

    // 0x142ab661d: add rsi, 0x5fa58
    rsi = t148;

    // 0x142ab6628: add rax, qword ptr [rbp - 0xc8]
    rax = t149;

    // 0x142ab662f: add rax, rdx
    rax = t150;

    // 0x142ab6632: add rax, rcx
    rax = t151;

    // 0x142ab6635: add rax, rdi
    rax = t152;

    // 0x142ab6638: add rax, r8
    rax = t153;

    // 0x142ab663b: add rax, rsi
    rax = v6811;

    // 0x142ab6648: add rcx, rax
    rcx = t154;

    // 0x142ab664b: add rcx, qword ptr [rbp - 0x10]
    rcx = t155;

    // 0x142ab6656: pop rbp
    rbp = v2057;

    // 0x1403bb1af: mov rsp, r12
    rsp = v6301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5800;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5961;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6042;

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
    r9 = v6205;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6282;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6489;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6518;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bb1bf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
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
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x14049e96b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410532f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410532ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141053314: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142ab599e: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab59da: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8f44f57e5cd77b88;

    // 0x142ab59e1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x142ab5a0f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6ab8d64e89644cad;

    // 0x142ab5a16: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2899;

    // 0x142ab5a29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6ab8d64e89644cae;

    // 0x142ab5a30: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2929;

    // 0x142ab5b40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab5b4d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3252;

    // 0x142ab5b7f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x15f99a1c713e3276;

    // 0x142ab5b89: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3331;

    // 0x142ab5bba: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3401;

    // 0x142ab5bf5: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x142ab5c84: cmp rdx, r10
    *(bytes<0>*)<sym> = t240;

    // 0x142ab5c87: adc r15d, ebx
    *(bytes<0>*)<sym> = t241;

    // 0x142ab5c8d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab5c9a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t242;
    *(uint8_t*)0x7fff001fed76 = t243;
    *(uint8_t*)0x7fff001fed75 = t244;
    *(uint8_t*)0x7fff001fed74 = t245;
    *(uint8_t*)0x7fff001fed73 = t246;
    *(uint8_t*)0x7fff001fed72 = t247;
    *(uint8_t*)0x7fff001fed71 = t248;
    *(uint64_t*)0x7fff001fed70 = v3711;

    // 0x142ab5ca9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3729;

    // 0x142ab5cde: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t249;
    *(uint8_t*)0x7fff001fee1e = t250;
    *(uint8_t*)0x7fff001fee1d = t251;
    *(uint8_t*)0x7fff001fee1c = t252;
    *(uint8_t*)0x7fff001fee1b = t253;
    *(uint8_t*)0x7fff001fee1a = t254;
    *(uint8_t*)0x7fff001fee19 = t255;
    *(uint64_t*)0x7fff001fee18 = v3792;

    // 0x142ab5ce7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142ab5d82: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t256;
    *(uint8_t*)0x7fff001fed86 = t257;
    *(uint8_t*)0x7fff001fed85 = t258;
    *(uint8_t*)0x7fff001fed84 = t259;
    *(uint8_t*)0x7fff001fed83 = t260;
    *(uint8_t*)0x7fff001fed82 = t261;
    *(uint8_t*)0x7fff001fed81 = t262;
    *(uint64_t*)0x7fff001fed80 = v3828;

    // 0x142ab5dc8: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t263;
    *(uint8_t*)0x7fff001fed7e = t264;
    *(uint8_t*)0x7fff001fed7d = t265;
    *(uint8_t*)0x7fff001fed7c = t266;
    *(uint8_t*)0x7fff001fed7b = t267;
    *(uint8_t*)0x7fff001fed7a = t268;
    *(uint8_t*)0x7fff001fed79 = t269;
    *(uint64_t*)0x7fff001fed78 = v4073;

    // 0x142ab5e20: cmp r10, rcx
    *(bytes<0>*)<sym> = t270;

    // 0x142ab5e53: and r10d, edi
    *(bytes<0>*)<sym> = t271;

    // 0x142ab5e59: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t272;
    *(uint8_t*)0x7fff001fedde = t273;
    *(uint8_t*)0x7fff001feddd = t274;
    *(uint8_t*)0x7fff001feddc = t275;
    *(uint8_t*)0x7fff001feddb = t276;
    *(uint8_t*)0x7fff001fedda = t277;
    *(uint8_t*)0x7fff001fedd9 = t278;
    *(uint64_t*)0x7fff001fedd8 = v4239;

    // 0x142ab5f2c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4488;

    // 0x142ab5f76: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4578;

    // 0x142ab5fd1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x16;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0xb8;
    *(uint8_t*)0x7fff001fed8c = 0x6e;
    *(uint8_t*)0x7fff001fed8b = 0x8c;
    *(uint8_t*)0x7fff001fed8a = 0x3e;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v4703;

    // 0x142ab5fe3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4727;

    // 0x142ab5ff9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4762;

    // 0x142ab600a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t279;
    *(uint8_t*)0x7fff001fee06 = t280;
    *(uint8_t*)0x7fff001fee05 = t281;
    *(uint8_t*)0x7fff001fee04 = t282;
    *(uint8_t*)0x7fff001fee03 = t283;
    *(uint8_t*)0x7fff001fee02 = t284;
    *(uint8_t*)0x7fff001fee01 = t285;
    *(uint64_t*)0x7fff001fee00 = v4775;

    // 0x142ab6109: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xe2;
    *(uint8_t*)0x7fff001fedf6 = 0x6c;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0xaa;
    *(uint8_t*)0x7fff001fedf3 = 0x5a;
    *(uint8_t*)0x7fff001fedf2 = 0x34;
    *(uint8_t*)0x7fff001fedf1 = 0x43;
    *(uint64_t*)0x7fff001fedf0 = v4482;

    // 0x142ab6128: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5123;

    // 0x142ab613a: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5154;

    // 0x142ab6167: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x1a;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0x20;
    *(uint8_t*)0x7fff001fed92 = 0x42;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v5207;

    // 0x142ab617d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t286;
    *(uint8_t*)0x7fff001fedbe = t287;
    *(uint8_t*)0x7fff001fedbd = t288;
    *(uint8_t*)0x7fff001fedbc = t289;
    *(uint8_t*)0x7fff001fedbb = t290;
    *(uint8_t*)0x7fff001fedba = t291;
    *(uint8_t*)0x7fff001fedb9 = t292;
    *(uint64_t*)0x7fff001fedb8 = v5224;

    // 0x142ab6188: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t293;
    *(uint8_t*)0x7fff001fedae = t294;
    *(uint8_t*)0x7fff001fedad = t295;
    *(uint8_t*)0x7fff001fedac = t296;
    *(uint8_t*)0x7fff001fedab = t297;
    *(uint8_t*)0x7fff001fedaa = t298;
    *(uint8_t*)0x7fff001feda9 = t299;
    *(uint64_t*)0x7fff001feda8 = v5237;

    // 0x142ab6196: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t300;
    *(uint8_t*)0x7fff001fee0e = t301;
    *(uint8_t*)0x7fff001fee0d = t302;
    *(uint8_t*)0x7fff001fee0c = t303;
    *(uint8_t*)0x7fff001fee0b = t304;
    *(uint8_t*)0x7fff001fee0a = t305;
    *(uint8_t*)0x7fff001fee09 = t306;
    *(uint64_t*)0x7fff001fee08 = v5250;

    // 0x142ab61a1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t307;
    *(uint8_t*)0x7fff001fed9e = t308;
    *(uint8_t*)0x7fff001fed9d = t309;
    *(uint8_t*)0x7fff001fed9c = t310;
    *(uint8_t*)0x7fff001fed9b = t311;
    *(uint8_t*)0x7fff001fed9a = t312;
    *(uint8_t*)0x7fff001fed99 = t313;
    *(uint64_t*)0x7fff001fed98 = v5263;

    // 0x142ab61af: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xb2;
    *(uint8_t*)0x7fff001feda6 = 0xa4;
    *(uint8_t*)0x7fff001feda5 = 0x51;
    *(uint8_t*)0x7fff001feda4 = 0xae;
    *(uint8_t*)0x7fff001feda3 = 0xe2;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x48;
    *(uint64_t*)0x7fff001feda0 = v5276;

    // 0x142ab61c8: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff00f = t314;
    *(uint8_t*)0x7fff001ff00e = t315;
    *(uint8_t*)0x7fff001ff00d = t316;
    *(uint8_t*)0x7fff001ff00c = t317;
    *(uint8_t*)0x7fff001ff00b = t318;
    *(uint8_t*)0x7fff001ff00a = t319;
    *(uint8_t*)0x7fff001ff009 = t320;
    *(uint64_t*)0x7fff001ff008 = v5291;

    // 0x142ab61d3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5308;

    // 0x142ab61eb: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x83;
    *(uint8_t*)0x7fff001fedfe = 0x15;
    *(uint8_t*)0x7fff001fedfd = 0x84;
    *(uint8_t*)0x7fff001fedfc = 0xc3;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0x8f;
    *(uint64_t*)0x7fff001fedf8 = v5339;

    // 0x142ab6229: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5442;

    // 0x142ab623d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v5470;

    // 0x142ab626b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5523;

    // 0x142ab62a0: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x142ab62b4: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab6320: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v5810;

    // 0x142ab6323: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v5800;

    // 0x142ab6381: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x142ab638c: mov qword ptr [r14 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v5961;

    // 0x142ab63e9: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab63fd: cmp rcx, r9
    *(bytes<0>*)<sym> = v6075;

    // 0x142ab6404: mov qword ptr [r14 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
    *(uint64_t*)0x7fff001fee90 = v6042;

    // 0x142ab6437: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v6205;

    // 0x142ab6466: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t363;
    *(uint8_t*)0x7fff001fef36 = t364;
    *(uint8_t*)0x7fff001fef35 = t365;
    *(uint8_t*)0x7fff001fef34 = t366;
    *(uint8_t*)0x7fff001fef33 = t367;
    *(uint8_t*)0x7fff001fef32 = t368;
    *(uint8_t*)0x7fff001fef31 = t369;
    *(uint64_t*)0x7fff001fef30 = v6282;

    // 0x142ab6518: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
    *(uint64_t*)0x7fff001fef40 = v6489;

    // 0x142ab652a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v6518;

    // 0x142ab6589: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v6609;

    // 0x142ab65b3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa4;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0x6a;
    *(uint8_t*)0x7fff001fefe4 = 0x26;
    *(uint8_t*)0x7fff001fefe3 = 0x49;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v6638;

    // 0x1403bb1b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb1b7;

    // 0x1403bb1bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb1c3;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;
```
