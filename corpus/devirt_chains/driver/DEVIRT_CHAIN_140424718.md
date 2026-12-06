# Devirtualized pseudocode — chain driver_140424718

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424718` |
| seed | `0xb50006ca370dac8d` |
| insns_emulated | `3748` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1436` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6519 |
| stmts after lifting | 2453 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 759 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1438
```

## CSE common sub-expressions

```
    t1 = (v3371 ^ v3369)
    t2 = (v3375 * v3369)
    t3 = (v3386 >> 0x3c)
    t4 = (v3395 >> 0x20)
    t5 = (v3397 >> (zext<64>(extract<7:0>(v3388)) & 0x3f))
    t6 = (v3413 ^ v3411)
    t7 = (v3415 * v3411)
    t8 = (v3426 >> 0x3c)
    t9 = (v3435 >> 0x20)
   t10 = (v3437 >> (zext<64>(extract<7:0>(v3428)) & 0x3f))
   t11 = (v3404 ^ v3382)
   t12 = (v3451 * v3369)
   t13 = (v3444 ^ v3422)
   t14 = (v3462 * v3411)
   t15 = (v3469 ^ v3458)
   t16 = (v3480 ^ v3473)
   t17 = (v3502 ^ v3489)
   t18 = (v3504 * v3489)
   t19 = (v3515 >> 0x3c)
   t20 = (v3524 >> 0x20)
   t21 = (v3526 >> (zext<64>(extract<7:0>(v3517)) & 0x3f))
   t22 = (v3533 ^ v3511)
   t23 = (v3540 * v3489)
   t24 = (v3547 ^ v3458)
   t25 = (v3569 ^ v3551)
   t26 = (v3580 ^ v3578)
   t27 = (v3582 * v3578)
   t28 = (v3593 >> 0x3c)
   t29 = (v3602 >> 0x20)
   t30 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t31 = (v3571 | v3482)
   t32 = (v3611 ^ v3589)
   t33 = (v3625 * v3578)
   t34 = (v3632 ^ v3458)
   t35 = (v3643 ^ v3636)
   t36 = (v3645 | v3618)
   t37 = concat(0x0, ((v3697 == 1) ? 0x1 : 0x0))
   t38 = (v4072 ^ v4070)
   t39 = (v4074 * v4070)
   t40 = (v4085 >> 0x3c)
   t41 = (v4094 >> 0x20)
   t42 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t43 = (v4103 ^ v4081)
   t44 = (v4110 * v4070)
   t45 = (v4123 ^ v4121)
   t46 = (v4125 * v4121)
   t47 = (v4136 >> 0x3c)
   t48 = (v4145 >> 0x20)
   t49 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
   t50 = (v4154 ^ v4132)
   t51 = (v4161 * v4121)
   t52 = (v4168 ^ v4117)
   t53 = (v4181 ^ v4179)
   t54 = (v4194 * v4179)
   t55 = (v4205 >> 0x3c)
   t56 = (v4214 >> 0x20)
   t57 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t58 = (v4230 ^ v4172)
   t59 = (v4223 ^ v4201)
   t60 = (v4239 * v4179)
   t61 = (v4246 ^ v4117)
   t62 = (v4268 ^ v4250)
   t63 = (v4270 | v4232)
   t64 = (v4068 ^ v4284)
   t65 = (v4286 * v4284)
   t66 = (v4297 >> 0x3c)
   t67 = (v4306 >> 0x20)
   t68 = (v4308 >> (zext<64>(extract<7:0>(v4299)) & 0x3f))
   t69 = (v4315 ^ v4293)
   t70 = (v4322 * v4284)
   t71 = (v4329 ^ v4117)
   t72 = (v4340 ^ v4333)
   t73 = (v4342 | v4277)
   t74 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t75 = (v4870 >> 0x22)
   t76 = (v4910 & v4908)
   t77 = (v4857 & v4919)
   t78 = (v4906 >> 0x23)
   t79 = (v4991 & v4908)
   t80 = (v5024 >> 0x24)
   t81 = zext<?>(v5069)
   t82 = (v4993 & v4908)
   t83 = (v5093 << 0x24)
   t84 = (v5101 | v5078)
   t85 = (v5664 - v5666)
   t86 = (v5682 - v5689)
   t87 = (v5705 + v5697)
   t88 = (v5728 - v5689)
   t89 = (v5730 + v5721)
   t90 = (v5754 + v5746)
   t91 = (v6307 * v6288)
   t92 = (v6315 * v6313)
   t93 = (v6309 + v6317)
   t94 = (v6332 + v5554)
   t95 = (v6496 ^ v6494)
   t96 = (v6498 * v6494)
   t97 = (v6509 >> 0x3c)
   t98 = (v6518 >> 0x20)
   t99 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t100 = (v6527 ^ v6505)
  t101 = (v6554 * v6494)
  t102 = (v6561 ^ v3458)
  t103 = (v6606 + v6598)
  t104 = (v6733 ^ v6731)
  t105 = (v6735 * v6731)
  t106 = (v6746 >> 0x3c)
  t107 = (v6755 >> 0x20)
  t108 = (v6757 >> (zext<64>(extract<7:0>(v6748)) & 0x3f))
  t109 = (v6764 ^ v6742)
  t110 = (v6781 * v6731)
  t111 = (v6788 ^ v4117)
  t112 = (v6876 + v6868)
  t113 = (v6993 * v6995)
  t114 = (v7167 - v7165)
  t115 = concat(extract<63:8>(v6742), 0x1)
  t116 = (v7332 * v7339)
  t117 = (v7347 * v7349)
  t118 = (v7351 + v7345)
  t119 = (v7339 * v7349)
  t120 = (v7363 + v6317)
  t121 = (v7422 - v7420)
  t122 = (v7436 - v7420)
  t123 = (v7446 * v7420)
  t124 = -(v7519)
  t125 = (v7555 + v7547)
  t126 = (v7660 - v7662)
  t127 = (v7672 + v7662)
  t128 = (v7710 - v7708)
  t129 = (v7724 * v7708)
  t130 = (v7782 - v7784)
  t131 = (v7794 + v7784)
  t132 = (v7817 - v7819)
  t133 = (v7829 + v7819)
  t134 = (v8097 - v8075)
  t135 = (v8121 + v8119)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v3373)
  t221 = extract<55:48>(v3373)
  t222 = extract<47:40>(v3373)
  t223 = extract<39:32>(v3373)
  t224 = extract<31:24>(v3373)
  t225 = extract<23:16>(v3373)
  t226 = extract<15:8>(v3373)
  t227 = extract<63:56>(v3458)
  t228 = extract<55:48>(v3458)
  t229 = extract<47:40>(v3458)
  t230 = extract<39:32>(v3458)
  t231 = extract<31:24>(v3458)
  t232 = extract<23:16>(v3458)
  t233 = extract<15:8>(v3458)
  t234 = extract<63:56>(v4068)
  t235 = extract<55:48>(v4068)
  t236 = extract<47:40>(v4068)
  t237 = extract<39:32>(v4068)
  t238 = extract<31:24>(v4068)
  t239 = extract<23:16>(v4068)
  t240 = extract<15:8>(v4068)
  t241 = extract<63:56>(v4117)
  t242 = extract<55:48>(v4117)
  t243 = extract<47:40>(v4117)
  t244 = extract<39:32>(v4117)
  t245 = extract<31:24>(v4117)
  t246 = extract<23:16>(v4117)
  t247 = extract<15:8>(v4117)
  t248 = extract<63:56>(v4691)
  t249 = extract<55:48>(v4691)
  t250 = extract<47:40>(v4691)
  t251 = extract<39:32>(v4691)
  t252 = extract<31:24>(v4691)
  t253 = extract<23:16>(v4691)
  t254 = extract<15:8>(v4691)
  t255 = extract<63:56>(v4857)
  t256 = extract<55:48>(v4857)
  t257 = extract<47:40>(v4857)
  t258 = extract<39:32>(v4857)
  t259 = extract<31:24>(v4857)
  t260 = extract<23:16>(v4857)
  t261 = extract<15:8>(v4857)
  t262 = (v5047 - v4912)
  t263 = (extract<31:0>(v5054) + zext<?>(v5063))
  t264 = extract<63:56>(v5108)
  t265 = extract<55:48>(v5108)
  t266 = extract<47:40>(v5108)
  t267 = extract<39:32>(v5108)
  t268 = extract<31:24>(v5108)
  t269 = extract<23:16>(v5108)
  t270 = extract<15:8>(v5108)
  t271 = extract<63:56>(v5476)
  t272 = extract<55:48>(v5476)
  t273 = extract<47:40>(v5476)
  t274 = extract<39:32>(v5476)
  t275 = extract<31:24>(v5476)
  t276 = extract<23:16>(v5476)
  t277 = extract<15:8>(v5476)
  t278 = extract<63:56>(v5489)
  t279 = extract<55:48>(v5489)
  t280 = extract<47:40>(v5489)
  t281 = extract<39:32>(v5489)
  t282 = extract<31:24>(v5489)
  t283 = extract<23:16>(v5489)
  t284 = extract<15:8>(v5489)
  t285 = extract<63:56>(v5515)
  t286 = extract<55:48>(v5515)
  t287 = extract<47:40>(v5515)
  t288 = extract<39:32>(v5515)
  t289 = extract<31:24>(v5515)
  t290 = extract<23:16>(v5515)
  t291 = extract<15:8>(v5515)
  t292 = extract<63:56>(v5528)
  t293 = extract<55:48>(v5528)
  t294 = extract<47:40>(v5528)
  t295 = extract<39:32>(v5528)
  t296 = extract<31:24>(v5528)
  t297 = extract<23:16>(v5528)
  t298 = extract<15:8>(v5528)
  t299 = extract<63:56>(v5541)
  t300 = extract<55:48>(v5541)
  t301 = extract<47:40>(v5541)
  t302 = extract<39:32>(v5541)
  t303 = extract<31:24>(v5541)
  t304 = extract<23:16>(v5541)
  t305 = extract<15:8>(v5541)
  t306 = extract<63:56>(v5778)
  t307 = extract<55:48>(v5778)
  t308 = extract<47:40>(v5778)
  t309 = extract<39:32>(v5778)
  t310 = extract<31:24>(v5778)
  t311 = extract<23:16>(v5778)
  t312 = extract<15:8>(v5778)
  t313 = extract<63:56>(v6290)
  t314 = extract<55:48>(v6290)
  t315 = extract<47:40>(v6290)
  t316 = extract<39:32>(v6290)
  t317 = extract<31:24>(v6290)
  t318 = extract<23:16>(v6290)
  t319 = extract<15:8>(v6290)
  t320 = extract<63:56>(v6317)
  t321 = extract<55:48>(v6317)
  t322 = extract<47:40>(v6317)
  t323 = extract<39:32>(v6317)
  t324 = extract<31:24>(v6317)
  t325 = extract<23:16>(v6317)
  t326 = extract<15:8>(v6317)
  t327 = extract<63:56>(v6792)
  t328 = extract<55:48>(v6792)
  t329 = extract<47:40>(v6792)
  t330 = extract<39:32>(v6792)
  t331 = extract<31:24>(v6792)
  t332 = extract<23:16>(v6792)
  t333 = extract<15:8>(v6792)
  t334 = extract<63:56>(v7196)
  t335 = extract<55:48>(v7196)
  t336 = extract<47:40>(v7196)
  t337 = extract<39:32>(v7196)
  t338 = extract<31:24>(v7196)
  t339 = extract<23:16>(v7196)
  t340 = extract<15:8>(v7196)
  t341 = extract<63:56>(v7401)
  t342 = extract<55:48>(v7401)
  t343 = extract<47:40>(v7401)
  t344 = extract<39:32>(v7401)
  t345 = extract<31:24>(v7401)
  t346 = extract<23:16>(v7401)
  t347 = extract<15:8>(v7401)
  t348 = extract<63:56>(v7500)
  t349 = extract<55:48>(v7500)
  t350 = extract<47:40>(v7500)
  t351 = extract<39:32>(v7500)
  t352 = extract<31:24>(v7500)
  t353 = extract<23:16>(v7500)
  t354 = extract<15:8>(v7500)
  t355 = extract<63:56>(v7641)
  t356 = extract<55:48>(v7641)
  t357 = extract<47:40>(v7641)
  t358 = extract<39:32>(v7641)
  t359 = extract<31:24>(v7641)
  t360 = extract<23:16>(v7641)
  t361 = extract<15:8>(v7641)
  t362 = extract<63:56>(v7676)
  t363 = extract<55:48>(v7676)
  t364 = extract<47:40>(v7676)
  t365 = extract<39:32>(v7676)
  t366 = extract<31:24>(v7676)
  t367 = extract<23:16>(v7676)
  t368 = extract<15:8>(v7676)
  t369 = extract<63:56>(v7750)
  t370 = extract<55:48>(v7750)
  t371 = extract<47:40>(v7750)
  t372 = extract<39:32>(v7750)
  t373 = extract<31:24>(v7750)
  t374 = extract<23:16>(v7750)
  t375 = extract<15:8>(v7750)
  t376 = extract<63:56>(v7798)
  t377 = extract<55:48>(v7798)
  t378 = extract<47:40>(v7798)
  t379 = extract<39:32>(v7798)
  t380 = extract<31:24>(v7798)
  t381 = extract<23:16>(v7798)
  t382 = extract<15:8>(v7798)
  t383 = extract<63:56>(v7833)
  t384 = extract<55:48>(v7833)
  t385 = extract<47:40>(v7833)
  t386 = extract<39:32>(v7833)
  t387 = extract<31:24>(v7833)
  t388 = extract<23:16>(v7833)
  t389 = extract<15:8>(v7833)
  t390 = extract<7:0>(v8499)
  t391 = (0x2 * extract<7:0>(v8499))
  t392 = (0x3 * extract<7:0>(v8499))
  t393 = (0x4 * extract<7:0>(v8499))
  t394 = (0x5 * extract<7:0>(v8499))
  t395 = (0x6 * extract<7:0>(v8499))
  t396 = (0x7 * extract<7:0>(v8499))
  t397 = (0x8 * extract<7:0>(v8499))
  t398 = (0x9 * extract<7:0>(v8499))
  t399 = (0xa * extract<7:0>(v8499))
  t400 = (0xb * extract<7:0>(v8499))
  t401 = (0xc * extract<7:0>(v8499))
  t402 = (0xd * extract<7:0>(v8499))
  t403 = (0xe * extract<7:0>(v8499))
  t404 = (0xf * extract<7:0>(v8499))
  t405 = (0x10 * extract<7:0>(v8499))
  t406 = (0x11 * extract<7:0>(v8499))
  t407 = (0x12 * extract<7:0>(v8499))
  t408 = (0x13 * extract<7:0>(v8499))
  t409 = (0x14 * extract<7:0>(v8499))
  t410 = (0x15 * extract<7:0>(v8499))
  t411 = (0x16 * extract<7:0>(v8499))
  t412 = (0x17 * extract<7:0>(v8499))
  t413 = (0x18 * extract<7:0>(v8499))
  t414 = (0x19 * extract<7:0>(v8499))
  t415 = (0x1a * extract<7:0>(v8499))
  t416 = (0x1b * extract<7:0>(v8499))
  t417 = (0x1c * extract<7:0>(v8499))
  t418 = (0x1d * extract<7:0>(v8499))
  t419 = (0x1e * extract<7:0>(v8499))
  t420 = (0x1f * extract<7:0>(v8499))
  t421 = (0x20 * extract<7:0>(v8499))
  t422 = (0x21 * extract<7:0>(v8499))
  t423 = (0x22 * extract<7:0>(v8499))
  t424 = (0x23 * extract<7:0>(v8499))
  t425 = (0x24 * extract<7:0>(v8499))
  t426 = (0x25 * extract<7:0>(v8499))
  t427 = (0x26 * extract<7:0>(v8499))
  t428 = (0x27 * extract<7:0>(v8499))
  t429 = (0x28 * extract<7:0>(v8499))
  t430 = (0x29 * extract<7:0>(v8499))
  t431 = (0x2a * extract<7:0>(v8499))
  t432 = (0x2b * extract<7:0>(v8499))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d38fb6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14093103e: mov rbp, rsp
    rbp = v2770;

    // 0x140931048: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140931054: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14093105c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140931076: mov rsi, rcx
    rsi = v2826;

    // 0x140931091: mov rcx, rdx
    rcx = v2792;

    // 0x1409310e9: mov r13, rcx
    r13 = v2961;

    // 0x14093110a: mov rdi, r8
    rdi = v2805;

    // 0x14093110d: mov rdx, r8
    rdx = v2805;

    // 0x140931110: xor rdx, rax
    rdx = v2984;

    // 0x140931117: mov rcx, rdx
    rcx = v2997;

    // 0x14093111e: mov rsi, rdx
    rsi = v2997;

    // 0x14093112b: mov r8, rsi
    r8 = v3026;

    // 0x140931138: mov rsi, rdi
    rsi = v2986;

    // 0x14093113b: mov r9, rdi
    r9 = v2986;

    // 0x14093113e: xor rsi, rdx
    rsi = v3035;

    // 0x140931145: mov rcx, rsi
    rcx = v3048;

    // 0x14093114c: mov rdi, rsi
    rdi = v3048;

    // 0x140931188: mov rsi, r9
    rsi = v3039;

    // 0x14093118f: xor rsi, rdx
    rsi = v3139;

    // 0x140931196: mov rcx, rsi
    rcx = v3161;

    // 0x14093119d: mov rdi, rsi
    rdi = v3161;

    // 0x1409311d9: mov rsi, r9
    rsi = v3039;

    // 0x1409311dc: xor rsi, rdx
    rsi = v3259;

    // 0x1409311e3: mov rcx, rsi
    rcx = v3270;

    // 0x1409311ea: mov rdi, rsi
    rdi = v3270;

    // 0x1409311f1: shr rdi, cl
    rdi = v3285;

    // 0x14093121e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140931230: mov rdi, rcx
    rdi = v3367;

    // 0x140931233: mov rbx, rcx
    rbx = v3367;

    // 0x140931236: xor rdi, rsi
    rdi = t1;

    // 0x140931239: imul rdi, rsi
    rdi = t2;

    // 0x14093123d: mov rcx, rdi
    rcx = v3382;

    // 0x140931240: shr rcx, 0x3c
    rcx = t3;

    // 0x140931244: mov r14, rdi
    r14 = v3382;

    // 0x140931247: shr r14, 0x20
    r14 = t4;

    // 0x14093124b: shr r14, cl
    r14 = t5;

    // 0x140931258: mov r9, rbx
    r9 = v3373;

    // 0x14093125b: xor r9, r8
    r9 = t6;

    // 0x14093125e: imul r9, r8
    r9 = t7;

    // 0x140931262: mov rcx, r9
    rcx = v3422;

    // 0x140931265: shr rcx, 0x3c
    rcx = t8;

    // 0x140931269: mov r10, r9
    r10 = v3422;

    // 0x14093126c: shr r10, 0x20
    r10 = t9;

    // 0x140931270: shr r10, cl
    r10 = t10;

    // 0x140931273: xor r14, rdi
    r14 = t11;

    // 0x140931276: imul r14, rsi
    r14 = t12;

    // 0x14093127a: xor r10, r9
    r10 = t13;

    // 0x14093127d: imul r10, r8
    r10 = t14;

    // 0x140931281: xor r10, r14
    r10 = t15;

    // 0x14093128e: xor rsi, r10
    rsi = t16;

    // 0x1409312a2: mov r8, rbx
    r8 = v3373;

    // 0x1409312a5: xor r8, rdi
    r8 = t17;

    // 0x1409312a8: imul r8, rdi
    r8 = t18;

    // 0x1409312ac: mov rcx, r8
    rcx = v3511;

    // 0x1409312af: shr rcx, 0x3c
    rcx = t19;

    // 0x1409312b3: mov r9, r8
    r9 = v3511;

    // 0x1409312b6: shr r9, 0x20
    r9 = t20;

    // 0x1409312ba: shr r9, cl
    r9 = t21;

    // 0x1409312bd: xor r9, r8
    r9 = t22;

    // 0x1409312c0: imul r9, rdi
    r9 = t23;

    // 0x1409312c4: xor r9, r14
    r9 = t24;

    // 0x1409312d8: xor rdi, r9
    rdi = t25;

    // 0x1409312e5: mov r9, rbx
    r9 = v3373;

    // 0x1409312e8: xor r9, r8
    r9 = t26;

    // 0x1409312eb: imul r9, r8
    r9 = t27;

    // 0x1409312ef: mov rcx, r9
    rcx = v3589;

    // 0x1409312f2: shr rcx, 0x3c
    rcx = t28;

    // 0x1409312f6: mov r10, r9
    r10 = v3589;

    // 0x1409312f9: shr r10, 0x20
    r10 = t29;

    // 0x1409312fd: shr r10, cl
    r10 = t30;

    // 0x140931300: or rdi, rsi
    rdi = t31;

    // 0x140931303: xor r10, r9
    r10 = t32;

    // 0x140931306: imul r10, r8
    r10 = t33;

    // 0x14093130a: xor r10, r14
    r10 = t34;

    // 0x140931317: xor rcx, r10
    rcx = t35;

    // 0x14093131d: mov rax, r13
    rax = v2963;

    // 0x140931330: or rcx, rdi
    rcx = t36;

    // 0x140931333: sete r13b
    r13 = t37;

    // 0x140931346: mov rdi, rcx
    rdi = v3701;

    // 0x140931349: mov r9, rcx
    r9 = v3701;

    // 0x140931353: mov rcx, rdi
    rcx = v3716;

    // 0x14093135a: mov r8, rdi
    r8 = v3716;

    // 0x14093136b: mov rbx, r8
    rbx = v3752;

    // 0x140931378: mov r8, r9
    r8 = v3707;

    // 0x14093137b: mov r10, r9
    r10 = v3707;

    // 0x140931385: mov rcx, r8
    rcx = v3771;

    // 0x14093138c: mov rdi, r8
    rdi = v3771;

    // 0x1409313b8: mov rcx, r9
    rcx = v3838;

    // 0x1409313bf: mov rsi, r9
    rsi = v3838;

    // 0x1409313d6: mov r14, rcx
    r14 = v3869;

    // 0x1409313fb: mov r8, r10
    r8 = v3762;

    // 0x140931405: mov rcx, r8
    rcx = v3929;

    // 0x14093140c: mov r9, r8
    r9 = v3929;

    // 0x140931464: mov r10, rsi
    r10 = v4064;

    // 0x140931467: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140931479: mov rdi, rax
    rdi = v4068;

    // 0x14093147c: xor rdi, rsi
    rdi = t38;

    // 0x14093147f: imul rdi, rsi
    rdi = t39;

    // 0x140931483: mov rcx, rdi
    rcx = v4081;

    // 0x140931486: shr rcx, 0x3c
    rcx = t40;

    // 0x14093148a: mov r14, rdi
    r14 = v4081;

    // 0x14093148d: shr r14, 0x20
    r14 = t41;

    // 0x140931491: shr r14, cl
    r14 = t42;

    // 0x140931494: xor r14, rdi
    r14 = t43;

    // 0x140931497: imul r14, rsi
    r14 = t44;

    // 0x1409314a5: mov r8, rax
    r8 = v4068;

    // 0x1409314a8: xor r8, rdi
    r8 = t45;

    // 0x1409314ab: imul r8, rdi
    r8 = t46;

    // 0x1409314af: mov rcx, r8
    rcx = v4132;

    // 0x1409314b2: shr rcx, 0x3c
    rcx = t47;

    // 0x1409314b6: mov rsi, r8
    rsi = v4132;

    // 0x1409314b9: shr rsi, 0x20
    rsi = t48;

    // 0x1409314bd: shr rsi, cl
    rsi = t49;

    // 0x1409314c0: xor rsi, r8
    rsi = t50;

    // 0x1409314c3: imul rsi, rdi
    rsi = t51;

    // 0x1409314c7: xor rsi, r14
    rsi = t52;

    // 0x1409314d4: mov r8, rax
    r8 = v4068;

    // 0x1409314de: xor r8, rdi
    r8 = t53;

    // 0x1409314e1: imul r8, rdi
    r8 = t54;

    // 0x1409314e5: mov rcx, r8
    rcx = v4201;

    // 0x1409314e8: shr rcx, 0x3c
    rcx = t55;

    // 0x1409314ec: mov r9, r8
    r9 = v4201;

    // 0x1409314ef: shr r9, 0x20
    r9 = t56;

    // 0x1409314f3: shr r9, cl
    r9 = t57;

    // 0x140931500: xor rcx, rsi
    rcx = t58;

    // 0x140931503: xor r9, r8
    r9 = t59;

    // 0x140931506: imul r9, rdi
    r9 = t60;

    // 0x14093150a: xor r9, r14
    r9 = t61;

    // 0x14093151e: xor rsi, r9
    rsi = t62;

    // 0x140931521: or rsi, rcx
    rsi = t63;

    // 0x14093152e: xor rax, rdi
    rax = t64;

    // 0x140931531: imul rax, rdi
    rax = t65;

    // 0x140931535: mov rcx, rax
    rcx = v4293;

    // 0x140931538: shr rcx, 0x3c
    rcx = t66;

    // 0x14093153c: mov r9, rax
    r9 = v4293;

    // 0x14093153f: shr r9, 0x20
    r9 = t67;

    // 0x140931543: shr r9, cl
    r9 = t68;

    // 0x140931546: xor r9, rax
    r9 = t69;

    // 0x140931549: imul r9, rdi
    r9 = t70;

    // 0x14093154d: xor r9, r14
    r9 = t71;

    // 0x14093155a: xor rdi, r9
    rdi = t72;

    // 0x14093156e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2826;

    // 0x140931578: or rdi, rsi
    rdi = t73;

    // 0x14093157b: sete r9b
    r9 = t74;

    // 0x14093157f: mov rax, qword ptr [rbp - 0x20]
    rax = v3126;

    // 0x140931587: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3246;

    // 0x1409315a0: or rsi, qword ptr [rbp - 0x90]
    rsi = v3667;

    // 0x1409315b1: or rsi, rax
    rsi = v4472;

    // 0x1409315bb: mov rcx, r10
    rcx = v4349;

    // 0x1409315be: or rcx, r13
    rcx = v4016;

    // 0x1409315c8: mov rax, rdx
    rax = v4416;

    // 0x1409315cb: or rax, rsi
    rax = v4523;

    // 0x1409315ce: or rax, r9
    rax = v4525;

    // 0x1409315d1: or rax, rcx
    rax = v4532;

    // 0x1409315de: imul rcx, rax
    rcx = v4546;

    // 0x1409315f9: imul rcx, rax
    rcx = v4562;

    // 0x14093160a: mov rsi, rax
    rsi = v4570;

    // 0x140931617: mov r13, r11
    r13 = v2807;

    // 0x140931682: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14093168a: add rcx, rdx
    rcx = v4689;

    // 0x140931694: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2925;

    // 0x1409316c3: add r14, rax
    r14 = v4584;

    // 0x1409316f7: sub rax, rcx
    rax = v4803;

    // 0x14093170b: add r14, rcx
    r14 = v4829;

    // 0x140931712: add r14, rdx
    r14 = v4837;

    // 0x140931715: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140931721: mov rax, rcx
    rax = v4857;

    // 0x140931724: shr rax, 0x22
    rax = t75;

    // 0x140931728: mov r15, qword ptr [rbp - 0x80]
    r15 = v3039;

    // 0x140931730: mov rdi, r15
    rdi = v4879;

    // 0x14093173b: add rdi, rax
    rdi = v4881;

    // 0x14093173e: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140931750: mov r10, r11
    r10 = v4906;

    // 0x140931753: and r10, r8
    r10 = t76;

    // 0x140931760: and rcx, rax
    rcx = t77;

    // 0x140931769: mov rcx, rdi
    rcx = v4898;

    // 0x140931774: add rdi, rax
    rdi = v4935;

    // 0x140931779: mov rsi, rdi
    rsi = v4956;

    // 0x14093177f: add rsi, rsi
    rsi = v4974;

    // 0x140931782: lea rax, [rdi + r11]
    rax = v4906;

    // 0x140931786: mov rdx, rax
    rdx = v4989;

    // 0x140931789: sub rax, rsi
    rax = v4989;

    // 0x14093178f: mov rsi, rdi
    rsi = v4956;

    // 0x140931798: mov rcx, r11
    rcx = v4906;

    // 0x14093179b: shr r11, 0x23
    r11 = t78;

    // 0x1409317a6: and rdx, r8
    rdx = t79;

    // 0x1409317a9: shr rcx, 0x24
    rcx = t80;

    // 0x1409317b0: adc esi, ecx
    rsi = t81;

    // 0x1409317b2: and rax, r8
    rax = t82;

    // 0x1409317b8: sbb esi, edi
    rsi = t81;

    // 0x1409317ba: shl rsi, 0x24
    rsi = t83;

    // 0x1409317be: or rsi, rax
    rsi = t84;

    // 0x1409317c8: mov rax, r15
    rax = v4879;

    // 0x1409317f8: add rdx, rcx
    rdx = v5137;

    // 0x140931820: mov r15, rdx
    r15 = v5156;

    // 0x140931827: mov rax, rdx
    rax = v5156;

    // 0x140931868: mov r11, rdx
    r11 = v5156;

    // 0x1409318b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409318be: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409318ca: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409318d6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1409318e5: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1409318f4: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140931903: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140931912: mov rax, qword ptr [rbp - 0x88]
    rax = v2925;

    // 0x140931920: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2880;

    // 0x140931928: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4722;

    // 0x14093195d: mov rax, rdx
    rax = v5646;

    // 0x140931960: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5108;

    // 0x140931967: sub rax, rdx
    rax = t85;

    // 0x14093197c: add rax, rdx
    rax = v5666;

    // 0x14093197f: sub rcx, rax
    rcx = t86;

    // 0x14093198c: add rdx, rcx
    rdx = t87;

    // 0x1409319a1: mov rsi, r10
    rsi = v5502;

    // 0x1409319a4: sub rsi, rax
    rsi = t88;

    // 0x1409319a7: add rsi, rcx
    rsi = t89;

    // 0x1409319aa: sub rsi, rdx
    rsi = v5738;

    // 0x1409319b7: add rcx, rsi
    rcx = t90;

    // 0x1409319ba: add rdx, rax
    rdx = v5689;

    // 0x1409319bd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2826;

    // 0x1409319c5: add rdx, rcx
    rdx = v5764;

    // 0x1409319e9: mov r11, qword ptr [rbp - 0x10]
    r11 = v2792;

    // 0x1409319f0: mov rdx, r9
    rdx = v5819;

    // 0x140931a06: imul rsi, rax
    rsi = v5839;

    // 0x140931a1a: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931a2f: mov rdx, r9
    rdx = v5819;

    // 0x140931a42: imul rsi, rax
    rsi = v5905;

    // 0x140931a56: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931a6b: mov rdx, r9
    rdx = v5819;

    // 0x140931a7e: imul rsi, rax
    rsi = v5969;

    // 0x140931a92: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931aa7: mov rdx, r9
    rdx = v5819;

    // 0x140931aba: imul rsi, rax
    rsi = v6033;

    // 0x140931ace: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931ae6: mov rdx, r9
    rdx = v5819;

    // 0x140931af9: imul rsi, rax
    rsi = v6097;

    // 0x140931b0d: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931b25: mov rdx, r9
    rdx = v5819;

    // 0x140931b38: imul rsi, rax
    rsi = v6161;

    // 0x140931b4c: mov rcx, qword ptr [rdx + rcx]
    rcx = v5554;

    // 0x140931b61: mov r10, r13
    r10 = v4582;

    // 0x140931b6b: mov rdx, r9
    rdx = v5819;

    // 0x140931b7e: imul rsi, rax
    rsi = v6238;

    // 0x140931b88: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4016;

    // 0x140931b8f: mov rdi, r12
    rdi = v6266;

    // 0x140931b92: mov r13, qword ptr [rbp - 0x90]
    r13 = v3667;

    // 0x140931b99: or rdi, r13
    rdi = v6270;

    // 0x140931b9c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4416;

    // 0x140931ba0: or rbx, rdi
    rbx = v6279;

    // 0x140931ba3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4857;

    // 0x140931baa: imul rbx, rdx
    rbx = v6288;

    // 0x140931bc0: imul r8, rdx
    r8 = t91;

    // 0x140931bce: mov rdx, rbx
    rdx = v6290;

    // 0x140931bd1: imul rdx, rsi
    rdx = t92;

    // 0x140931bdc: add r8, rdx
    r8 = t93;

    // 0x140931be9: add r8, qword ptr [rdx + rcx]
    r8 = t94;

    // 0x140931c0a: imul rcx, rax
    rcx = v6369;

    // 0x140931c1e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3039;

    // 0x140931c22: xor rdx, rax
    rdx = v6397;

    // 0x140931c29: mov rcx, rdx
    rcx = v6408;

    // 0x140931c30: mov rsi, rdx
    rsi = v6408;

    // 0x140931c58: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3228;

    // 0x140931c6d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3373;

    // 0x140931c74: xor r11, rsi
    r11 = t95;

    // 0x140931c77: imul r11, rsi
    r11 = t96;

    // 0x140931c7b: mov rcx, r11
    rcx = v6505;

    // 0x140931c7e: shr rcx, 0x3c
    rcx = t97;

    // 0x140931c82: mov r14, r11
    r14 = v6505;

    // 0x140931c85: shr r14, 0x20
    r14 = t98;

    // 0x140931c89: shr r14, cl
    r14 = t99;

    // 0x140931c8c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3341;

    // 0x140931c96: xor r14, r11
    r14 = t100;

    // 0x140931c99: imul r14, rsi
    r14 = t101;

    // 0x140931c9d: xor r14, qword ptr [rbp - 0x170]
    r14 = t102;

    // 0x140931cb2: sub rsi, rax
    rsi = v6576;

    // 0x140931cb9: add rsi, rax
    rsi = v6572;

    // 0x140931cbc: sub r14, rsi
    r14 = v6565;

    // 0x140931cc9: add rdx, r14
    rdx = t103;

    // 0x140931cd6: mov r14, qword ptr [rbp - 0x98]
    r14 = v3707;

    // 0x140931ce4: mov rcx, r14
    rcx = v6627;

    // 0x140931ceb: mov r9, r14
    r9 = v6627;

    // 0x140931cf9: add rdx, rsi
    rdx = v6590;

    // 0x140931d18: sub rax, rdx
    rax = v6697;

    // 0x140931d1b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4452;

    // 0x140931d23: mov r14, r9
    r14 = v6679;

    // 0x140931d26: sub r14, rdx
    r14 = v6713;

    // 0x140931d29: sub r14, rax
    r14 = v6715;

    // 0x140931d36: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4068;

    // 0x140931d3d: xor r13, r12
    r13 = t104;

    // 0x140931d40: imul r13, r12
    r13 = t105;

    // 0x140931d44: mov rcx, r13
    rcx = v6742;

    // 0x140931d47: shr rcx, 0x3c
    rcx = t106;

    // 0x140931d4b: mov rsi, r13
    rsi = v6742;

    // 0x140931d4e: shr rsi, 0x20
    rsi = t107;

    // 0x140931d52: shr rsi, cl
    rsi = t108;

    // 0x140931d62: xor rsi, r13
    rsi = t109;

    // 0x140931d65: imul rsi, r12
    rsi = t110;

    // 0x140931d69: xor rsi, qword ptr [rbp - 0x150]
    rsi = t111;

    // 0x140931d74: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4349;

    // 0x140931d83: add r14, rdx
    r14 = v6660;

    // 0x140931d86: mov r12, rsi
    r12 = v6792;

    // 0x140931d89: sub r12, rdx
    r12 = v6826;

    // 0x140931d8c: sub r12, rax
    r12 = v6828;

    // 0x140931d8f: sub r12, rcx
    r12 = v6836;

    // 0x140931d9c: sub rax, r14
    rax = v6852;

    // 0x140931d9f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4472;

    // 0x140931daa: sub r12, rax
    r12 = v6844;

    // 0x140931db7: add rcx, r12
    rcx = t112;

    // 0x140931dba: add r14, qword ptr [rbp - 0xe8]
    r14 = v5463;

    // 0x140931dc1: add r14, rax
    r14 = v6886;

    // 0x140931dd1: mov r12, qword ptr [rbp - 0x20]
    r12 = v4434;

    // 0x140931dd9: add rax, rcx
    rax = v6904;

    // 0x140931de0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4655;

    // 0x140931de7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5541;

    // 0x140931dee: add rax, r9
    rax = v6939;

    // 0x140931df5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4620;

    // 0x140931dfc: mov r14, qword ptr [rbp - 0x78]
    r14 = v2904;

    // 0x140931e03: sub r14, rax
    r14 = v6957;

    // 0x140931e06: mov rcx, r10
    rcx = v6707;

    // 0x140931e09: or rcx, r15
    rcx = v6810;

    // 0x140931e1a: mov r10, qword ptr [rbp - 0x120]
    r10 = v5476;

    // 0x140931e21: imul rdx, r10
    rdx = t113;

    // 0x140931e25: add rdx, r9
    rdx = v6997;

    // 0x140931e28: sub rdx, rax
    rdx = v7001;

    // 0x140931e2f: sub r14, rdx
    r14 = v6965;

    // 0x140931e32: mov rcx, r14
    rcx = v7021;

    // 0x140931e53: mov rcx, r10
    rcx = v6995;

    // 0x140931e56: add rcx, r9
    rcx = v7062;

    // 0x140931e59: sub rcx, rax
    rcx = v7064;

    // 0x140931e5c: sub rcx, rdx
    rcx = v7072;

    // 0x140931e5f: add rax, r15
    rax = v7043;

    // 0x140931e62: add rax, rdx
    rax = v7017;

    // 0x140931e65: mov rsi, r11
    rsi = v6862;

    // 0x140931e6c: sub rcx, r14
    rcx = v7080;

    // 0x140931e6f: add rax, r14
    rax = v7106;

    // 0x140931e76: add rax, rcx
    rax = v7126;

    // 0x140931e79: mov r9, qword ptr [rbp - 0x158]
    r9 = v4485;

    // 0x140931e80: mov r15, qword ptr [rbp - 0x40]
    r15 = v6536;

    // 0x140931e84: or r9, r15
    r9 = v7140;

    // 0x140931e87: or r9, r12
    r9 = v6912;

    // 0x140931e8a: mov r11, r12
    r11 = v6912;

    // 0x140931e8d: or r9, qword ptr [rbp - 0x160]
    r9 = v4505;

    // 0x140931e94: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5528;

    // 0x140931e9b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5489;

    // 0x140931ea2: sub rdx, rcx
    rdx = t114;

    // 0x140931ea9: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3998;

    // 0x140931eb7: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4582;

    // 0x140931ec4: add r9, rcx
    r9 = v7165;

    // 0x140931ec7: mov r12, qword ptr [rbp - 0x98]
    r12 = v3707;

    // 0x140931ece: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6127;

    // 0x140931ed8: mov r10, r11
    r10 = v7156;

    // 0x140931edb: or r10, rsi
    r10 = v7104;

    // 0x140931ede: mov r13b, byte ptr [rbp - 1]
    r13 = t115;

    // 0x140931ef6: mov rdx, qword ptr [rdx + rbx]
    rdx = v5554;

    // 0x140931efa: mov r11, qword ptr [rbp - 0x130]
    r11 = v2673;

    // 0x140931f01: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6918;

    // 0x140931f1d: or r13, r10
    r13 = v7298;

    // 0x140931f20: imul r12, r13
    r12 = v7208;

    // 0x140931f38: mov rax, qword ptr [rbp - 0xa0]
    rax = v4857;

    // 0x140931f3f: imul rcx, rax
    rcx = t116;

    // 0x140931f43: mov rbx, rcx
    rbx = v7341;

    // 0x140931f46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6290;

    // 0x140931f54: imul rcx, r9
    rcx = t117;

    // 0x140931f58: add rcx, rbx
    rcx = t118;

    // 0x140931f5b: imul rax, r9
    rax = t119;

    // 0x140931f5f: add rax, qword ptr [rbp - 0x108]
    rax = t120;

    // 0x140931f66: mov r12, qword ptr [rbp - 0x18]
    r12 = v6975;

    // 0x140931f6e: add rcx, r8
    rcx = v7355;

    // 0x140931f71: sub rax, r8
    rax = v7367;

    // 0x140931f78: add rax, rcx
    rax = v7381;

    // 0x140931f7f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4068;

    // 0x140931f86: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6063;

    // 0x140931f8d: sub rbx, r8
    rbx = t121;

    // 0x140931f94: mov r9, qword ptr [rbp - 0x88]
    r9 = v2925;

    // 0x140931f9b: sub r9, r8
    r9 = t122;

    // 0x140931fa8: imul rax, r8
    rax = t123;

    // 0x140931fac: add r8, rbx
    r8 = v7420;

    // 0x140931faf: sub r9, rbx
    r9 = v7438;

    // 0x140931fb2: sub rax, rbx
    rax = v7448;

    // 0x140931fb9: add r8, r9
    r8 = v7452;

    // 0x140931fbc: sub rax, r9
    rax = v7468;

    // 0x140931fc4: add rax, r8
    rax = v7480;

    // 0x140931fce: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5108;

    // 0x140931fd5: mov r9, rbx
    r9 = v7519;

    // 0x140931ff8: add rax, rbx
    rax = v7519;

    // 0x140931ffb: sub r8, rbx
    r8 = t124;

    // 0x140931ffe: mov r14, qword ptr [rbp - 0x58]
    r14 = v5646;

    // 0x140932002: add r14, r8
    r14 = t125;

    // 0x14093200f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3039;

    // 0x140932017: add r9, r8
    r9 = v7547;

    // 0x14093201a: add r8, rbx
    r8 = v7547;

    // 0x140932021: add rax, r14
    rax = v7539;

    // 0x140932024: sub r9, r14
    r9 = v7573;

    // 0x140932027: sub r8, r14
    r8 = v7581;

    // 0x14093202e: add rax, r9
    rax = v7593;

    // 0x140932031: sub r8, r9
    r8 = v7609;

    // 0x140932038: add r8, rax
    r8 = v7621;

    // 0x140932042: mov rax, qword ptr [rbp - 0xf8]
    rax = v3373;

    // 0x140932049: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6191;

    // 0x14093204d: sub rax, rcx
    rax = t126;

    // 0x140932050: imul rax, r13
    rax = v7664;

    // 0x140932054: add rax, rcx
    rax = t127;

    // 0x14093205e: mov rax, qword ptr [rbp - 0x178]
    rax = v4638;

    // 0x14093206c: mov r8, qword ptr [rbp - 0x138]
    r8 = v5515;

    // 0x140932073: mov r9, qword ptr [rbp - 0x50]
    r9 = v5935;

    // 0x140932077: sub r9, r8
    r9 = t128;

    // 0x140932088: imul rax, r8
    rax = t129;

    // 0x14093208c: add r8, r9
    r8 = v7708;

    // 0x14093208f: sub rax, r9
    rax = v7726;

    // 0x140932096: add rax, r8
    rax = v7730;

    // 0x1409320a0: mov rax, qword ptr [rbp - 0x180]
    rax = v4674;

    // 0x1409320ae: mov rax, qword ptr [rbp - 0xa8]
    rax = v5528;

    // 0x1409320b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5871;

    // 0x1409320b9: sub rax, rsi
    rax = t130;

    // 0x1409320bc: imul rax, r13
    rax = v7786;

    // 0x1409320c0: add rax, rsi
    rax = t131;

    // 0x1409320ca: mov rax, qword ptr [rbp - 0xc8]
    rax = v5541;

    // 0x1409320d1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5999;

    // 0x1409320d5: sub rax, rsi
    rax = t132;

    // 0x1409320d8: imul rax, r13
    rax = v7821;

    // 0x1409320dc: add rax, rsi
    rax = t133;

    // 0x1409320f0: mov r15, qword ptr [rbp - 0x98]
    r15 = v3707;

    // 0x1409320fa: add r8, r8
    r8 = v7856;

    // 0x14093210b: mov r10, rax
    r10 = v7873;

    // 0x14093210e: sub rax, r8
    rax = v7873;

    // 0x140932111: or rdi, r12
    rdi = v7375;

    // 0x140932114: mov rbx, qword ptr [rbp - 0x188]
    rbx = v4691;

    // 0x14093212c: mov r14, r15
    r14 = v7854;

    // 0x14093214e: add rax, qword ptr [rbp - 0xd0]
    rax = v7946;

    // 0x140932163: sub rax, rdi
    rax = v7992;

    // 0x140932166: mov r8, rbx
    r8 = v7892;

    // 0x140932169: sub r8, rdi
    r8 = v8008;

    // 0x14093216c: add rdi, qword ptr [rbp - 0x78]
    rdi = v7043;

    // 0x140932170: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4472;

    // 0x14093217b: sub r8, rax
    r8 = v8010;

    // 0x14093217e: add rdi, rax
    rdi = v8028;

    // 0x140932181: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4434;

    // 0x140932189: add rdi, r8
    rdi = v8050;

    // 0x140932193: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5463;

    // 0x14093219a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6448;

    // 0x1409321b2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6792;

    // 0x1409321b6: sub rdx, rsi
    rdx = t134;

    // 0x1409321bd: sub rdx, rcx
    rdx = v8099;

    // 0x1409321c0: mov rsi, rdx
    rsi = v8111;

    // 0x1409321cd: add rdx, rsi
    rdx = t135;

    // 0x1409321d0: add rcx, rax
    rcx = v8077;

    // 0x1409321e4: add rax, rdx
    rax = v8141;

    // 0x140932229: mov r10, qword ptr [rbp - 0x148]
    r10 = v5502;

    // 0x140932230: mov rdx, rdi
    rdx = v8073;

    // 0x140932243: add rcx, rax
    rcx = v8230;

    // 0x140932257: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6536;

    // 0x140932277: add rcx, rdx
    rcx = v8271;

    // 0x140932282: sub rdx, rcx
    rdx = v8267;

    // 0x14093228f: add rsi, rdx
    rsi = v8293;

    // 0x14093229a: sub rdx, rsi
    rdx = v8285;

    // 0x1409322a7: add rdi, rdx
    rdi = v8315;

    // 0x1409322ae: sub rdx, rdi
    rdx = v8307;

    // 0x1409322bb: add r8, rdx
    r8 = v8337;

    // 0x1409322c2: sub rdx, r8
    rdx = v8329;

    // 0x1409322cf: add r9, rdx
    r9 = v8359;

    // 0x1409322d6: add rax, r10
    rax = v8216;

    // 0x1409322d9: add rax, rcx
    rax = v8373;

    // 0x1409322dc: add rax, rsi
    rax = v8381;

    // 0x1409322df: add rax, rdi
    rax = v8389;

    // 0x1409322e2: add rax, r8
    rax = v8397;

    // 0x1409322e5: add rax, r9
    rax = v8405;

    // 0x1409322f9: mov r12, r11
    r12 = v7245;

    // 0x140932303: pop rbp
    rbp = v2057;

    // 0x1403b4a55: mov rsp, r12
    rsp = v8439;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7130;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7196;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7311;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7401;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7500;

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
    rax = v7641;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7676;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7695;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7750;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7769;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7798;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7833;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8054;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b4a65: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x14042472f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d38fc7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d38fd8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14093103d: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140931050: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140931070: cmp r11, rax
    *(bytes<0>*)<sym> = 0x503735eb2160620a;

    // 0x140931079: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x1409310ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2880;

    // 0x1409310bf: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2904;

    // 0x1409310d0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x48;
    *(uint8_t*)0x7fff001fedae = 0xce;
    *(uint8_t*)0x7fff001fedad = 0x3a;
    *(uint8_t*)0x7fff001fedac = 0x1b;
    *(uint8_t*)0x7fff001fedab = 0xb5;
    *(uint8_t*)0x7fff001fedaa = 0x53;
    *(uint8_t*)0x7fff001feda9 = 0x92;
    *(uint64_t*)0x7fff001feda8 = v2925;

    // 0x1409310e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe695170ca2d7e9e;

    // 0x1409310f9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8db5705fdfe80728;

    // 0x140931173: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3108;

    // 0x14093117a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3126;

    // 0x14093118b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3039;

    // 0x1409311b1: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3077;

    // 0x1409311c4: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3228;

    // 0x1409311cb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3246;

    // 0x14093120c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8fc0f54ce1707e0b;

    // 0x140931213: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3341;

    // 0x14093121a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x14093129b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t220;
    *(uint8_t*)0x7fff001fed3e = t221;
    *(uint8_t*)0x7fff001fed3d = t222;
    *(uint8_t*)0x7fff001fed3c = t223;
    *(uint8_t*)0x7fff001fed3b = t224;
    *(uint8_t*)0x7fff001fed3a = t225;
    *(uint8_t*)0x7fff001fed39 = t226;
    *(uint64_t*)0x7fff001fed38 = v3373;

    // 0x1409312c7: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t227;
    *(uint8_t*)0x7fff001fecc6 = t228;
    *(uint8_t*)0x7fff001fecc5 = t229;
    *(uint8_t*)0x7fff001fecc4 = t230;
    *(uint8_t*)0x7fff001fecc3 = t231;
    *(uint8_t*)0x7fff001fecc2 = t232;
    *(uint8_t*)0x7fff001fecc1 = t233;
    *(uint64_t*)0x7fff001fecc0 = v3458;

    // 0x140931320: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2963;

    // 0x140931326: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3667;

    // 0x1409313aa: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3707;

    // 0x1409313d9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xae;
    *(uint8_t*)0x7fff001fec9e = 0xba;
    *(uint8_t*)0x7fff001fec9d = 0x59;
    *(uint8_t*)0x7fff001fec9c = 0xba;
    *(uint8_t*)0x7fff001fec9b = 0x44;
    *(uint8_t*)0x7fff001fec9a = 0xb;
    *(uint8_t*)0x7fff001fec99 = 0xec;
    *(uint64_t*)0x7fff001fec98 = v3869;

    // 0x1409313ea: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0xef;
    *(uint8_t*)0x7fff001fecce = 0xba;
    *(uint8_t*)0x7fff001feccd = 0x1d;
    *(uint8_t*)0x7fff001feccc = 0x6b;
    *(uint8_t*)0x7fff001feccb = 0x34;
    *(uint8_t*)0x7fff001fecca = 0xb2;
    *(uint8_t*)0x7fff001fecc9 = 0x20;
    *(uint64_t*)0x7fff001fecc8 = v3756;

    // 0x140931423: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x6f;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0x4a;
    *(uint8_t*)0x7fff001fec94 = 0x8f;
    *(uint8_t*)0x7fff001fec93 = 0x5b;
    *(uint8_t*)0x7fff001fec92 = 0xce;
    *(uint8_t*)0x7fff001fec91 = 0x84;
    *(uint64_t*)0x7fff001fec90 = v3960;

    // 0x140931441: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x1a;
    *(uint8_t*)0x7fff001feca6 = 0x66;
    *(uint8_t*)0x7fff001feca5 = 0x9e;
    *(uint8_t*)0x7fff001feca4 = 0x8c;
    *(uint8_t*)0x7fff001feca3 = 0xd0;
    *(uint8_t*)0x7fff001feca2 = 0x57;
    *(uint8_t*)0x7fff001feca1 = 0x1a;
    *(uint64_t*)0x7fff001feca0 = v3998;

    // 0x14093144b: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4016;

    // 0x1409314d7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t234;
    *(uint8_t*)0x7fff001fed46 = t235;
    *(uint8_t*)0x7fff001fed45 = t236;
    *(uint8_t*)0x7fff001fed44 = t237;
    *(uint8_t*)0x7fff001fed43 = t238;
    *(uint8_t*)0x7fff001fed42 = t239;
    *(uint8_t*)0x7fff001fed41 = t240;
    *(uint64_t*)0x7fff001fed40 = v4068;

    // 0x14093150d: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t241;
    *(uint8_t*)0x7fff001fece6 = t242;
    *(uint8_t*)0x7fff001fece5 = t243;
    *(uint8_t*)0x7fff001fece4 = t244;
    *(uint8_t*)0x7fff001fece3 = t245;
    *(uint8_t*)0x7fff001fece2 = t246;
    *(uint8_t*)0x7fff001fece1 = t247;
    *(uint64_t*)0x7fff001fece0 = v4117;

    // 0x140931560: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4349;

    // 0x140931567: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2982;

    // 0x14093158e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4416;

    // 0x140931595: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4434;

    // 0x14093159c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4452;

    // 0x1409315aa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4472;

    // 0x1409315b4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4485;

    // 0x1409315c1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4505;

    // 0x140931647: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xdb;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x87;
    *(uint8_t*)0x7fff001fecf4 = 0x8f;
    *(uint8_t*)0x7fff001fecf3 = 0x42;
    *(uint8_t*)0x7fff001fecf2 = 0x6b;
    *(uint8_t*)0x7fff001fecf1 = 0xab;
    *(uint64_t*)0x7fff001fecf0 = v4620;

    // 0x140931657: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4638;

    // 0x14093166b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4655;

    // 0x14093167b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4674;

    // 0x14093168d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t248;
    *(uint8_t*)0x7fff001fecae = t249;
    *(uint8_t*)0x7fff001fecad = t250;
    *(uint8_t*)0x7fff001fecac = t251;
    *(uint8_t*)0x7fff001fecab = t252;
    *(uint8_t*)0x7fff001fecaa = t253;
    *(uint8_t*)0x7fff001feca9 = t254;
    *(uint64_t*)0x7fff001feca8 = v4691;

    // 0x1409316a9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4722;

    // 0x1409316bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8db5705fdfe80727;

    // 0x1409316bf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14093171a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t255;
    *(uint8_t*)0x7fff001fed96 = t256;
    *(uint8_t*)0x7fff001fed95 = t257;
    *(uint8_t*)0x7fff001fed94 = t258;
    *(uint8_t*)0x7fff001fed93 = t259;
    *(uint8_t*)0x7fff001fed92 = t260;
    *(uint8_t*)0x7fff001fed91 = t261;
    *(uint64_t*)0x7fff001fed90 = v4857;

    // 0x1409317ad: cmp rdx, r10
    *(bytes<0>*)<sym> = t262;

    // 0x1409317b0: adc esi, ecx
    *(bytes<0>*)<sym> = t263;

    // 0x1409317b5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409317c1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t264;
    *(uint8_t*)0x7fff001fed7e = t265;
    *(uint8_t*)0x7fff001fed7d = t266;
    *(uint8_t*)0x7fff001fed7c = t267;
    *(uint8_t*)0x7fff001fed7b = t268;
    *(uint8_t*)0x7fff001fed7a = t269;
    *(uint8_t*)0x7fff001fed79 = t270;
    *(uint64_t*)0x7fff001fed78 = v5108;

    // 0x140931836: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093183f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093187f: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140931891: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093189e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409318a9: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409318ac: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1409318b7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x7f;
    *(uint8_t*)0x7fff001fed4d = 0xa0;
    *(uint8_t*)0x7fff001fed4c = 0x48;
    *(uint8_t*)0x7fff001fed4b = 0xe4;
    *(uint8_t*)0x7fff001fed4a = 0x62;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v5463;

    // 0x1409318c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t271;
    *(uint8_t*)0x7fff001fed16 = t272;
    *(uint8_t*)0x7fff001fed15 = t273;
    *(uint8_t*)0x7fff001fed14 = t274;
    *(uint8_t*)0x7fff001fed13 = t275;
    *(uint8_t*)0x7fff001fed12 = t276;
    *(uint8_t*)0x7fff001fed11 = t277;
    *(uint64_t*)0x7fff001fed10 = v5476;

    // 0x1409318cf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v5489;

    // 0x1409318de: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v5502;

    // 0x1409318ed: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t285;
    *(uint8_t*)0x7fff001fecfe = t286;
    *(uint8_t*)0x7fff001fecfd = t287;
    *(uint8_t*)0x7fff001fecfc = t288;
    *(uint8_t*)0x7fff001fecfb = t289;
    *(uint8_t*)0x7fff001fecfa = t290;
    *(uint8_t*)0x7fff001fecf9 = t291;
    *(uint64_t*)0x7fff001fecf8 = v5515;

    // 0x1409318fc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t292;
    *(uint8_t*)0x7fff001fed8e = t293;
    *(uint8_t*)0x7fff001fed8d = t294;
    *(uint8_t*)0x7fff001fed8c = t295;
    *(uint8_t*)0x7fff001fed8b = t296;
    *(uint8_t*)0x7fff001fed8a = t297;
    *(uint8_t*)0x7fff001fed89 = t298;
    *(uint64_t*)0x7fff001fed88 = v5528;

    // 0x14093190b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t299;
    *(uint8_t*)0x7fff001fed6e = t300;
    *(uint8_t*)0x7fff001fed6d = t301;
    *(uint8_t*)0x7fff001fed6c = t302;
    *(uint8_t*)0x7fff001fed6b = t303;
    *(uint8_t*)0x7fff001fed6a = t304;
    *(uint8_t*)0x7fff001fed69 = t305;
    *(uint64_t*)0x7fff001fed68 = v5541;

    // 0x140931924: mov qword ptr [rsi + r9], rax
    *(uint64_t*)0x7fff001fed30 = v5554;

    // 0x14093192c: mov qword ptr [rsi + r9], rax
    *(uint8_t*)0x7fff001fed37 = 0x48;
    *(uint8_t*)0x7fff001fed36 = 0xce;
    *(uint8_t*)0x7fff001fed35 = 0x3a;
    *(uint8_t*)0x7fff001fed34 = 0x1b;
    *(uint8_t*)0x7fff001fed33 = 0xb5;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0x92;
    *(uint64_t*)0x7fff001fed30 = v5554;

    // 0x140931959: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x7;
    *(uint8_t*)0x7fff001fedde = 0x4e;
    *(uint8_t*)0x7fff001feddd = 0xd7;
    *(uint8_t*)0x7fff001feddc = 0x7e;
    *(uint8_t*)0x7fff001feddb = 0xd1;
    *(uint8_t*)0x7fff001fedda = 0x9d;
    *(uint8_t*)0x7fff001fedd9 = 0x35;
    *(uint64_t*)0x7fff001fedd8 = v5646;

    // 0x1409319d2: mov qword ptr [rax + r14], rdx
    *(uint8_t*)0x7fff001ff00f = t306;
    *(uint8_t*)0x7fff001ff00e = t307;
    *(uint8_t*)0x7fff001ff00d = t308;
    *(uint8_t*)0x7fff001ff00c = t309;
    *(uint8_t*)0x7fff001ff00b = t310;
    *(uint8_t*)0x7fff001ff00a = t311;
    *(uint8_t*)0x7fff001ff009 = t312;
    *(uint64_t*)0x7fff001ff008 = v5778;

    // 0x140931a1e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0xce;
    *(uint8_t*)0x7fff001fedfd = 0x3a;
    *(uint8_t*)0x7fff001fedfc = 0x1b;
    *(uint8_t*)0x7fff001fedfb = 0xb5;
    *(uint8_t*)0x7fff001fedfa = 0x53;
    *(uint8_t*)0x7fff001fedf9 = 0x92;
    *(uint64_t*)0x7fff001fedf8 = v5871;

    // 0x140931a5a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0xce;
    *(uint8_t*)0x7fff001fede5 = 0x3a;
    *(uint8_t*)0x7fff001fede4 = 0x1b;
    *(uint8_t*)0x7fff001fede3 = 0xb5;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0x92;
    *(uint64_t*)0x7fff001fede0 = v5935;

    // 0x140931a96: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x48;
    *(uint8_t*)0x7fff001fee06 = 0xce;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x1b;
    *(uint8_t*)0x7fff001fee03 = 0xb5;
    *(uint8_t*)0x7fff001fee02 = 0x53;
    *(uint8_t*)0x7fff001fee01 = 0x92;
    *(uint64_t*)0x7fff001fee00 = v5999;

    // 0x140931ad2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x48;
    *(uint8_t*)0x7fff001fed1e = 0xce;
    *(uint8_t*)0x7fff001fed1d = 0x3a;
    *(uint8_t*)0x7fff001fed1c = 0x1b;
    *(uint8_t*)0x7fff001fed1b = 0xb5;
    *(uint8_t*)0x7fff001fed1a = 0x53;
    *(uint8_t*)0x7fff001fed19 = 0x92;
    *(uint64_t*)0x7fff001fed18 = v6063;

    // 0x140931b11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x48;
    *(uint8_t*)0x7fff001fed26 = 0xce;
    *(uint8_t*)0x7fff001fed25 = 0x3a;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xb5;
    *(uint8_t*)0x7fff001fed22 = 0x53;
    *(uint8_t*)0x7fff001fed21 = 0x92;
    *(uint64_t*)0x7fff001fed20 = v6127;

    // 0x140931b50: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x48;
    *(uint8_t*)0x7fff001fedee = 0xce;
    *(uint8_t*)0x7fff001feded = 0x3a;
    *(uint8_t*)0x7fff001fedec = 0x1b;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0x53;
    *(uint8_t*)0x7fff001fede9 = 0x92;
    *(uint64_t*)0x7fff001fede8 = v6191;

    // 0x140931b64: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0xd4;
    *(uint8_t*)0x7fff001fed75 = 0xf;
    *(uint8_t*)0x7fff001fed74 = 0x5e;
    *(uint8_t*)0x7fff001fed73 = 0x5e;
    *(uint8_t*)0x7fff001fed72 = 0x81;
    *(uint8_t*)0x7fff001fed71 = 0x16;
    *(uint64_t*)0x7fff001fed70 = v4582;

    // 0x140931bae: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t313;
    *(uint8_t*)0x7fff001fee0e = t314;
    *(uint8_t*)0x7fff001fee0d = t315;
    *(uint8_t*)0x7fff001fee0c = t316;
    *(uint8_t*)0x7fff001fee0b = t317;
    *(uint8_t*)0x7fff001fee0a = t318;
    *(uint8_t*)0x7fff001fee09 = t319;
    *(uint64_t*)0x7fff001fee08 = v6290;

    // 0x140931bd5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t320;
    *(uint8_t*)0x7fff001fed2e = t321;
    *(uint8_t*)0x7fff001fed2d = t322;
    *(uint8_t*)0x7fff001fed2c = t323;
    *(uint8_t*)0x7fff001fed2b = t324;
    *(uint8_t*)0x7fff001fed2a = t325;
    *(uint8_t*)0x7fff001fed29 = t326;
    *(uint64_t*)0x7fff001fed28 = v6317;

    // 0x140931c45: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x15;
    *(uint8_t*)0x7fff001fedd6 = 0xe2;
    *(uint8_t*)0x7fff001fedd5 = 0xe0;
    *(uint8_t*)0x7fff001fedd4 = 0x4d;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0x4c;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v6448;

    // 0x140931c92: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6536;

    // 0x140931d0a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x56;
    *(uint8_t*)0x7fff001fedc6 = 0x3b;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0xcd;
    *(uint8_t*)0x7fff001fedc3 = 0x19;
    *(uint8_t*)0x7fff001fedc2 = 0x50;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v6679;

    // 0x140931d70: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t327;
    *(uint8_t*)0x7fff001fedce = t328;
    *(uint8_t*)0x7fff001fedcd = t329;
    *(uint8_t*)0x7fff001fedcc = t330;
    *(uint8_t*)0x7fff001fedcb = t331;
    *(uint8_t*)0x7fff001fedca = t332;
    *(uint8_t*)0x7fff001fedc9 = t333;
    *(uint64_t*)0x7fff001fedc8 = v6792;

    // 0x140931ddc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x6;
    *(uint8_t*)0x7fff001fee26 = 0x2f;
    *(uint8_t*)0x7fff001fee25 = 0xe1;
    *(uint8_t*)0x7fff001fee24 = 0x41;
    *(uint8_t*)0x7fff001fee23 = 0x21;
    *(uint8_t*)0x7fff001fee22 = 0xa8;
    *(uint8_t*)0x7fff001fee21 = 0xb5;
    *(uint64_t*)0x7fff001fee20 = v6918;

    // 0x140931e0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6975;

    // 0x140931e4f: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7043;

    // 0x140931f05: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = 0x6;
    *(uint8_t*)0x7fff001fee46 = 0x2f;
    *(uint8_t*)0x7fff001fee45 = 0xe1;
    *(uint8_t*)0x7fff001fee44 = 0x41;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0xa8;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v7247;

    // 0x140931f08: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7130;

    // 0x140931f0c: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
    *(uint64_t*)0x7fff001fee70 = v7196;

    // 0x140931f27: mov qword ptr [r11 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7311;

    // 0x140931f7b: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
    *(uint64_t*)0x7fff001fee90 = v7401;

    // 0x140931fc7: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
    *(uint64_t*)0x7fff001feec8 = v7500;

    // 0x14093203b: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t355;
    *(uint8_t*)0x7fff001fef36 = t356;
    *(uint8_t*)0x7fff001fef35 = t357;
    *(uint8_t*)0x7fff001fef34 = t358;
    *(uint8_t*)0x7fff001fef33 = t359;
    *(uint8_t*)0x7fff001fef32 = t360;
    *(uint8_t*)0x7fff001fef31 = t361;
    *(uint64_t*)0x7fff001fef30 = v7641;

    // 0x140932057: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v7676;

    // 0x140932065: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7695;

    // 0x140932099: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
    *(uint64_t*)0x7fff001fef60 = v7750;

    // 0x1409320a7: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7769;

    // 0x1409320c3: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v7798;

    // 0x1409320df: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
    *(uint64_t*)0x7fff001fef98 = v7833;

    // 0x14093213e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x400;

    // 0x140932148: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093218c: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8054;

    // 0x1409321e7: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0x15;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v8153;

    // 0x14093220c: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xaf;
    *(uint8_t*)0x7fff001fefe6 = 0x91;
    *(uint8_t*)0x7fff001fefe5 = 0x26;
    *(uint8_t*)0x7fff001fefe4 = 0x13;
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0xdd;
    *(uint8_t*)0x7fff001fefe1 = 0x81;
    *(uint64_t*)0x7fff001fefe0 = v8183;

    // 0x140932246: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0x4b;
    *(uint64_t*)0x7fff001fefe8 = v8238;

    // 0x1403b4a58: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4a5d;

    // 0x1403b4a65: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4a69;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;
```
