# Devirtualized pseudocode — chain bdll_1803b5872

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b5872` |
| seed | `0x50b4d8e8b3726736` |
| insns_emulated | `3621` |
| expected_insns | `2352` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15abc52baa3964f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6206 |
| stmts after lifting | 2444 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xb270c4040a4470fe
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x15abc52baa3964f8
```

## CSE common sub-expressions

```
    t1 = (v2987 - v2813)
    t2 = (v3000 - v2980)
    t3 = (v3016 + v3008)
    t4 = (v2980 + v2813)
    t5 = (v3558 ^ v3556)
    t6 = (v3560 * v3556)
    t7 = (v3571 >> 0x3c)
    t8 = (v3580 >> 0x20)
    t9 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t10 = (v3589 ^ v3567)
   t11 = (v3605 ^ v3603)
   t12 = (v3607 * v3603)
   t13 = (v3618 >> 0x3c)
   t14 = (v3627 >> 0x20)
   t15 = (v3629 >> (zext<64>(extract<7:0>(v3620)) & 0x3f))
   t16 = (v3596 * v3556)
   t17 = (v3636 ^ v3614)
   t18 = (v3647 * v3603)
   t19 = (v3654 ^ v3643)
   t20 = (v3725 ^ v3718)
   t21 = concat(0x0, ((v3739 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3754)
   t23 = (v3766 ^ v3764)
   t24 = (v3768 * v3764)
   t25 = (v3779 >> 0x3c)
   t26 = (v3788 >> 0x20)
   t27 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t28 = (v3797 ^ v3775)
   t29 = (v3962 * v3764)
   t30 = (v3969 ^ v3643)
   t31 = (v3980 ^ v3973)
   t32 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4009)
   t34 = (v4034 ^ v4019)
   t35 = (v4036 * v4019)
   t36 = (v4047 >> 0x3c)
   t37 = (v4056 >> 0x20)
   t38 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t39 = (v4065 ^ v4043)
   t40 = (v4078 * v4019)
   t41 = concat(extract<63:8>(v4089), (((v3739 == 1) ? 0x1 : 0x0) & ((v3994 == 1) ? 0x1 : 0x0)))
   t42 = concat(extract<63:8>(v4089), ((((v3739 == 1) ? 0x1 : 0x0) & ((v3994 == 1) ? 0x1 : 0x0)) & 0x1))
   t43 = (v4085 ^ v3643)
   t44 = (v4112 ^ v4105)
   t45 = concat(0x0, ((v4126 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4141)
   t47 = (v4153 ^ v4151)
   t48 = (v4155 * v4151)
   t49 = (v4166 >> 0x3c)
   t50 = (v4175 >> 0x20)
   t51 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t52 = (v4184 ^ v4162)
   t53 = (v4191 * v4151)
   t54 = (v4198 ^ v3643)
   t55 = (v4228 - v4220)
   t56 = (v4249 + v4230)
   t57 = zext<?>(v4362)
   t58 = zext<?>(v4365)
   t59 = (v4251 * v4366)
   t60 = (v4384 + v4220)
   t61 = (v4707 - v4714)
   t62 = (v4772 + v4722)
   t63 = (v4730 + v4864)
   t64 = (v4894 - v4879)
   t65 = (v5197 - v4881)
   t66 = (v5204 - v4864)
   t67 = (v5228 + v5220)
   t68 = (v5647 - v4730)
   t69 = (v5649 - v4864)
   t70 = (v5681 + v5673)
   t71 = (v4879 + v3804)
   t72 = (v5715 + v5707)
   t73 = (v5957 - v5959)
   t74 = (v5953 - v5959)
   t75 = (v5944 - v6037)
   t76 = (v6033 - v6037)
   t77 = (v6239 & v6241)
   t78 = (v6243 + v6243)
   t79 = (v6231 + v6241)
   t80 = (v6258 - v6250)
   t81 = (v6270 >> 0x25)
   t82 = zext<?>(v6288)
   t83 = (v6296 | v4366)
   t84 = (v6307 & v6305)
   t85 = (v6260 & v6305)
   t86 = (v6323 >> 0x26)
   t87 = zext<?>(v6347)
   t88 = (v6262 & v6305)
   t89 = zext<?>(v6371)
   t90 = (v6372 << 0x26)
   t91 = (v6356 - v6387)
   t92 = (v6389 + v6380)
   t93 = (v6397 * v6298)
   t94 = (v6405 + v6387)
   t95 = (v6441 ^ v6241)
   t96 = (v6460 - v6409)
   t97 = (v6492 * v6494)
   t98 = (v6494 - v6409)
   t99 = (v6496 - v6409)
  t100 = (v6574 - v6581)
  t101 = (v6591 + v6583)
  t102 = (v6593 * v6298)
  t103 = (v6581 + v6601)
  t104 = (v6632 - v6624)
  t105 = (v6616 + v6634)
  t106 = (v6669 & v6241)
  t107 = (v6671 + v6671)
  t108 = (v6661 + v6241)
  t109 = (v6686 - v6678)
  t110 = zext<?>(v6709)
  t111 = (v6688 & v6723)
  t112 = (v6739 >> 0x27)
  t113 = zext<?>(v6763)
  t114 = (v6690 & v6723)
  t115 = zext<?>(v6787)
  t116 = (v6788 << 0x27)
  t117 = (v6772 - v6805)
  t118 = (v6813 + v6796)
  t119 = -(v6843)
  t120 = (v6937 | v4846)
  t121 = (v6951 * v6944)
  t122 = (v6957 + v6953)
  t123 = (v6959 * v3856)
  t124 = (v6971 | v3734)
  t125 = (v6973 | v4121)
  t126 = concat(extract<63:8>(v6992), ((v6997 == 0) ? 0x1 : 0x0))
  t127 = concat(0x0, (0xb4 & ((v6997 == 0) ? 0x1 : 0x0)))
  t128 = concat(extract<63:8>(v7061), 0x0)
  t129 = zext<?>(v7119)
  t130 = (v6241 - v7168)
  t131 = (v7194 + v7168)
  t132 = (v7297 * v7299)
  t133 = zext<?>(v7521)
  t134 = zext<?>(v7524)
  t135 = zext<?>(v7532)
  t136 = zext<?>(v7535)
  t137 = zext<?>(v7543)
  t138 = zext<?>(v7551)
  t139 = zext<?>(v7607)
  t140 = (v7423 * v7608)
  t141 = (v7608 * v7415)
  t142 = extract<127:64>((zext<?>(v7608) * 0x608893c94f8f3697))
  t143 = (v7620 + v7615)
  t144 = (v7619 + v7348)
  t145 = ((v7624 + v7370) + zext<?>(v7634))
  t146 = (v7733 + v7709)
  t147 = (v7735 - v7729)
  t148 = (v7753 + v7751)
  t149 = (v7755 * v7771)
  t150 = (v7777 - v7773)
  t151 = (v7793 + v7785)
  t152 = (v7803 + v7773)
  t153 = (v7819 + v7811)
  t154 = (v7950 * v7771)
  t155 = (v7940 - v7952)
  t156 = (v7964 + v7956)
  t157 = (v7956 - v7974)
  t158 = (v7986 + v7978)
  t159 = (v8008 + v8000)
  t160 = (v8022 + v7948)
  t161 = (v8050 + v7952)
  t162 = (v8058 + v7974)
  t163 = (v8098 + v8090)
  t164 = (v8100 + v5740)
  t165 = zext<?>(v8202)
  t166 = (v8309 * v8307)
  t167 = (v8315 >> 0x20)
  t168 = (v8324 >> 0x3c)
  t169 = (v8317 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t170 = (v8333 ^ v8311)
  t171 = (v8340 * v8307)
  t172 = (v8347 ^ v8305)
  t173 = (v8358 * v8351)
  t174 = -(v8360)
  t175 = (v8376 * v8351)
  t176 = -(v8378)
  t177 = (v8394 * v8351)
  t178 = -(v8396)
  t179 = (v8412 * v8351)
  t180 = -(v8414)
  t181 = (v8430 * v8351)
  t182 = (v8436 ^ v8305)
  t183 = (v8438 ^ v8432)
  t184 = (v8452 * v8351)
  t185 = (v8458 - v8454)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2247)
  t243 = extract<55:48>(v2247)
  t244 = extract<47:40>(v2247)
  t245 = extract<39:32>(v2247)
  t246 = extract<31:24>(v2247)
  t247 = extract<23:16>(v2247)
  t248 = extract<15:8>(v2247)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2813)
  t271 = extract<55:48>(v2813)
  t272 = extract<47:40>(v2813)
  t273 = extract<39:32>(v2813)
  t274 = extract<31:24>(v2813)
  t275 = extract<23:16>(v2813)
  t276 = extract<15:8>(v2813)
  t277 = extract<63:56>(v3051)
  t278 = extract<55:48>(v3051)
  t279 = extract<47:40>(v3051)
  t280 = extract<39:32>(v3051)
  t281 = extract<31:24>(v3051)
  t282 = extract<23:16>(v3051)
  t283 = extract<15:8>(v3051)
  t284 = extract<63:56>(v3734)
  t285 = extract<55:48>(v3734)
  t286 = extract<47:40>(v3734)
  t287 = extract<39:32>(v3734)
  t288 = extract<31:24>(v3734)
  t289 = extract<23:16>(v3734)
  t290 = extract<15:8>(v3734)
  t291 = extract<31:0>(v3752)
  t292 = ((v3739 == 1) ? 0x1 : 0x0)
  t293 = extract<63:56>(v3817)
  t294 = extract<55:48>(v3817)
  t295 = extract<47:40>(v3817)
  t296 = extract<39:32>(v3817)
  t297 = extract<31:24>(v3817)
  t298 = extract<23:16>(v3817)
  t299 = extract<15:8>(v3817)
  t300 = extract<63:56>(v3830)
  t301 = extract<55:48>(v3830)
  t302 = extract<47:40>(v3830)
  t303 = extract<39:32>(v3830)
  t304 = extract<31:24>(v3830)
  t305 = extract<23:16>(v3830)
  t306 = extract<15:8>(v3830)
  t307 = extract<63:56>(v3843)
  t308 = extract<55:48>(v3843)
  t309 = extract<47:40>(v3843)
  t310 = extract<39:32>(v3843)
  t311 = extract<31:24>(v3843)
  t312 = extract<23:16>(v3843)
  t313 = extract<15:8>(v3843)
  t314 = extract<63:56>(v3856)
  t315 = extract<55:48>(v3856)
  t316 = extract<47:40>(v3856)
  t317 = extract<39:32>(v3856)
  t318 = extract<31:24>(v3856)
  t319 = extract<23:16>(v3856)
  t320 = extract<15:8>(v3856)
  t321 = extract<63:56>(v3869)
  t322 = extract<55:48>(v3869)
  t323 = extract<47:40>(v3869)
  t324 = extract<39:32>(v3869)
  t325 = extract<31:24>(v3869)
  t326 = extract<23:16>(v3869)
  t327 = extract<15:8>(v3869)
  t328 = extract<63:56>(v3882)
  t329 = extract<55:48>(v3882)
  t330 = extract<47:40>(v3882)
  t331 = extract<39:32>(v3882)
  t332 = extract<31:24>(v3882)
  t333 = extract<23:16>(v3882)
  t334 = extract<15:8>(v3882)
  t335 = extract<63:56>(v3895)
  t336 = extract<55:48>(v3895)
  t337 = extract<47:40>(v3895)
  t338 = extract<39:32>(v3895)
  t339 = extract<31:24>(v3895)
  t340 = extract<23:16>(v3895)
  t341 = extract<15:8>(v3895)
  t342 = extract<63:56>(v3949)
  t343 = extract<55:48>(v3949)
  t344 = extract<47:40>(v3949)
  t345 = extract<39:32>(v3949)
  t346 = extract<31:24>(v3949)
  t347 = extract<23:16>(v3949)
  t348 = extract<15:8>(v3949)
  t349 = extract<63:56>(v3989)
  t350 = extract<55:48>(v3989)
  t351 = extract<47:40>(v3989)
  t352 = extract<39:32>(v3989)
  t353 = extract<31:24>(v3989)
  t354 = extract<23:16>(v3989)
  t355 = extract<15:8>(v3989)
  t356 = extract<31:0>(v4007)
  t357 = ((v3994 == 1) ? 0x1 : 0x0)
  t358 = extract<63:56>(v3554)
  t359 = extract<55:48>(v3554)
  t360 = extract<47:40>(v3554)
  t361 = extract<39:32>(v3554)
  t362 = extract<31:24>(v3554)
  t363 = extract<23:16>(v3554)
  t364 = extract<15:8>(v3554)
  t365 = extract<63:56>(v4121)
  t366 = extract<55:48>(v4121)
  t367 = extract<47:40>(v4121)
  t368 = extract<39:32>(v4121)
  t369 = extract<31:24>(v4121)
  t370 = extract<23:16>(v4121)
  t371 = extract<15:8>(v4121)
  t372 = extract<31:0>(v4139)
  t373 = ((v4126 == 1) ? 0x1 : 0x0)
  t374 = extract<63:56>(v4202)
  t375 = extract<55:48>(v4202)
  t376 = extract<47:40>(v4202)
  t377 = extract<39:32>(v4202)
  t378 = extract<31:24>(v4202)
  t379 = extract<23:16>(v4202)
  t380 = extract<15:8>(v4202)
  t381 = ((((v3739 == 1) ? 0x1 : 0x0) & ((v3994 == 1) ? 0x1 : 0x0)) & 0x1)
  t382 = zext<?>(v4361)
  t383 = (v4362 & v4141)
  t384 = extract<63:56>(v4366)
  t385 = extract<55:48>(v4366)
  t386 = extract<47:40>(v4366)
  t387 = extract<39:32>(v4366)
  t388 = extract<31:24>(v4365)
  t389 = extract<23:16>(v4365)
  t390 = extract<15:8>(v4365)
  t391 = extract<63:56>(v4730)
  t392 = extract<55:48>(v4730)
  t393 = extract<47:40>(v4730)
  t394 = extract<39:32>(v4730)
  t395 = extract<31:24>(v4730)
  t396 = extract<23:16>(v4730)
  t397 = extract<15:8>(v4730)
  t398 = extract<63:56>(v5740)
  t399 = extract<55:48>(v5740)
  t400 = extract<47:40>(v5740)
  t401 = extract<39:32>(v5740)
  t402 = extract<31:24>(v5740)
  t403 = extract<23:16>(v5740)
  t404 = extract<15:8>(v5740)
  t405 = extract<63:56>(v6012)
  t406 = extract<55:48>(v6012)
  t407 = extract<47:40>(v6012)
  t408 = extract<39:32>(v6012)
  t409 = extract<31:24>(v6012)
  t410 = extract<23:16>(v6012)
  t411 = extract<15:8>(v6012)
  t412 = extract<63:56>(v6092)
  t413 = extract<55:48>(v6092)
  t414 = extract<47:40>(v6092)
  t415 = extract<39:32>(v6092)
  t416 = extract<31:24>(v6092)
  t417 = extract<23:16>(v6092)
  t418 = extract<15:8>(v6092)
  t419 = (extract<31:0>(v6272) & 0x12bdd6f)
  t420 = (v6316 - v6309)
  t421 = ((0x95eeb7 + extract<31:0>(v6325)) + zext<?>(v6341))
  t422 = (v6316 - v6356)
  t423 = (v6347 - (v6288 + zext<?>(v6365)))
  t424 = extract<63:56>(v6460)
  t425 = extract<55:48>(v6460)
  t426 = extract<47:40>(v6460)
  t427 = extract<39:32>(v6460)
  t428 = extract<31:24>(v6460)
  t429 = extract<23:16>(v6460)
  t430 = extract<15:8>(v6460)
  t431 = (0x100edcb & extract<31:0>(v6325))
  t432 = (v6732 - v6725)
  t433 = ((0x8076e5 + extract<31:0>(v6741)) + zext<?>(v6757))
  t434 = (v6732 - v6772)
  t435 = (v6763 - (v6709 + zext<?>(v6781)))
  t436 = extract<63:56>(v7035)
  t437 = extract<55:48>(v7035)
  t438 = extract<47:40>(v7035)
  t439 = extract<39:32>(v7035)
  t440 = extract<31:24>(v7035)
  t441 = extract<23:16>(v7035)
  t442 = extract<15:8>(v7035)
  t443 = extract<63:56>(v7048)
  t444 = extract<55:48>(v7048)
  t445 = extract<47:40>(v7048)
  t446 = extract<39:32>(v7048)
  t447 = extract<31:24>(v7048)
  t448 = extract<23:16>(v7048)
  t449 = extract<15:8>(v7048)
  t450 = extract<63:56>(v7061)
  t451 = extract<55:48>(v7061)
  t452 = extract<47:40>(v7061)
  t453 = extract<39:32>(v7061)
  t454 = extract<31:24>(v7061)
  t455 = extract<23:16>(v7061)
  t456 = extract<15:8>(v7061)
  t457 = extract<63:56>(v6564)
  t458 = extract<55:48>(v6564)
  t459 = extract<47:40>(v6564)
  t460 = extract<39:32>(v6564)
  t461 = extract<31:24>(v6564)
  t462 = extract<23:16>(v6564)
  t463 = extract<15:8>(v6564)
  t464 = extract<63:56>(v6873)
  t465 = extract<55:48>(v6873)
  t466 = extract<47:40>(v6873)
  t467 = extract<39:32>(v6873)
  t468 = extract<31:24>(v6873)
  t469 = extract<23:16>(v6873)
  t470 = extract<15:8>(v6873)
  t471 = extract<63:56>(v6967)
  t472 = extract<55:48>(v6967)
  t473 = extract<47:40>(v6967)
  t474 = extract<39:32>(v6967)
  t475 = extract<31:24>(v6967)
  t476 = extract<23:16>(v6967)
  t477 = extract<15:8>(v6967)
  t478 = (0xb4 & ((v6997 == 0) ? 0x1 : 0x0))
  t479 = zext<?>(v7118)
  t480 = extract<63:56>(v7198)
  t481 = extract<55:48>(v7198)
  t482 = extract<47:40>(v7198)
  t483 = extract<39:32>(v7198)
  t484 = extract<31:24>(v7198)
  t485 = extract<23:16>(v7198)
  t486 = extract<15:8>(v7198)
  t487 = (v7521 & 0x1)
  t488 = (v7532 & extract<31:0>(v4139))
  t489 = (v7535 & v7524)
  t490 = (v7543 | 0x1)
  t491 = (v7551 | 0x1)
  t492 = extract<63:56>(v7309)
  t493 = extract<55:48>(v7309)
  t494 = extract<47:40>(v7309)
  t495 = extract<39:32>(v7309)
  t496 = extract<31:24>(v7309)
  t497 = extract<23:16>(v7309)
  t498 = extract<15:8>(v7309)
  t499 = extract<63:56>(v7632)
  t500 = extract<55:48>(v7632)
  t501 = extract<47:40>(v7632)
  t502 = extract<39:32>(v7632)
  t503 = extract<31:24>(v7632)
  t504 = extract<23:16>(v7632)
  t505 = extract<15:8>(v7632)
  t506 = extract<63:56>(v7640)
  t507 = extract<55:48>(v7640)
  t508 = extract<47:40>(v7640)
  t509 = extract<39:32>(v7640)
  t510 = extract<31:24>(v7640)
  t511 = extract<23:16>(v7640)
  t512 = extract<15:8>(v7640)
  t513 = extract<63:56>(v7835)
  t514 = extract<55:48>(v7835)
  t515 = extract<47:40>(v7835)
  t516 = extract<39:32>(v7835)
  t517 = extract<31:24>(v7835)
  t518 = extract<23:16>(v7835)
  t519 = extract<15:8>(v7835)
  t520 = concat(v7671, v7672, v7673, v7674, v7675, v7676, v7677, v7678, v7660, v7661, v7662, v7663, v7664, v7665, v7666, v7667)
  t521 = extract<63:56>(v8166)
  t522 = extract<55:48>(v8166)
  t523 = extract<47:40>(v8166)
  t524 = extract<39:32>(v8166)
  t525 = extract<31:24>(v8166)
  t526 = extract<23:16>(v8166)
  t527 = extract<15:8>(v8166)
  t528 = extract<63:56>(v8170)
  t529 = extract<55:48>(v8170)
  t530 = extract<47:40>(v8170)
  t531 = extract<39:32>(v8170)
  t532 = extract<31:24>(v8170)
  t533 = extract<23:16>(v8170)
  t534 = extract<15:8>(v8170)
  t535 = extract<63:56>(v8186)
  t536 = extract<55:48>(v8186)
  t537 = extract<47:40>(v8186)
  t538 = extract<39:32>(v8186)
  t539 = extract<31:24>(v8186)
  t540 = extract<23:16>(v8186)
  t541 = extract<15:8>(v8186)
  t542 = extract<63:56>(v8144)
  t543 = extract<55:48>(v8144)
  t544 = extract<47:40>(v8144)
  t545 = extract<39:32>(v8144)
  t546 = extract<31:24>(v8144)
  t547 = extract<23:16>(v8144)
  t548 = extract<15:8>(v8144)
  t549 = extract<7:0>(v8454)
  t550 = (0x2 * extract<7:0>(v8454))
  t551 = (0x3 * extract<7:0>(v8454))
  t552 = (0x4 * extract<7:0>(v8454))
  t553 = (0x5 * extract<7:0>(v8454))
  t554 = (0x6 * extract<7:0>(v8454))
  t555 = (0x7 * extract<7:0>(v8454))
  t556 = (0x8 * extract<7:0>(v8454))
  t557 = (0x9 * extract<7:0>(v8454))
  t558 = (0xa * extract<7:0>(v8454))
  t559 = (0xb * extract<7:0>(v8454))
  t560 = (0xc * extract<7:0>(v8454))
  t561 = (0xd * extract<7:0>(v8454))
  t562 = (0xe * extract<7:0>(v8454))
  t563 = (0xf * extract<7:0>(v8454))
  t564 = (0x10 * extract<7:0>(v8454))
  t565 = (0x11 * extract<7:0>(v8454))
  t566 = (0x12 * extract<7:0>(v8454))
  t567 = (0x13 * extract<7:0>(v8454))
  t568 = (0x14 * extract<7:0>(v8454))
  t569 = (0x15 * extract<7:0>(v8454))
  t570 = (0x16 * extract<7:0>(v8454))
  t571 = (0x17 * extract<7:0>(v8454))
  t572 = (0x18 * extract<7:0>(v8454))
  t573 = (0x19 * extract<7:0>(v8454))
  t574 = (0x1a * extract<7:0>(v8454))
  t575 = (0x1b * extract<7:0>(v8454))
  t576 = (0x1c * extract<7:0>(v8454))
  t577 = (0x1d * extract<7:0>(v8454))
  t578 = (0x1e * extract<7:0>(v8454))
  t579 = (0x1f * extract<7:0>(v8454))
  t580 = (0x20 * extract<7:0>(v8454))
  t581 = (0x21 * extract<7:0>(v8454))
  t582 = (0x22 * extract<7:0>(v8454))
  t583 = (0x23 * extract<7:0>(v8454))
  t584 = (0x24 * extract<7:0>(v8454))
  t585 = (0x25 * extract<7:0>(v8454))
  t586 = (0x26 * extract<7:0>(v8454))
  t587 = (0x27 * extract<7:0>(v8454))
  t588 = (0x28 * extract<7:0>(v8454))
  t589 = (0x29 * extract<7:0>(v8454))
  t590 = (0x2a * extract<7:0>(v8454))
  t591 = (0x2b * extract<7:0>(v8454))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801ab092: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bf3944: mov rbp, rsp
    rbp = v2791;

    // 0x180bf394e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180bf3953: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180bf395f: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2752;

    // 0x180bf397e: mov rdx, rsi
    rdx = v2847;

    // 0x180bf3981: mov r11, rsi
    r11 = v2847;

    // 0x180bf39ef: add rsi, rcx
    rsi = v2839;

    // 0x180bf39ff: mov rcx, r11
    rcx = v2851;

    // 0x180bf3a06: sub rcx, rax
    rcx = t1;

    // 0x180bf3a09: sub rcx, rdx
    rcx = t2;

    // 0x180bf3a16: add r8, rcx
    r8 = t3;

    // 0x180bf3a19: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180bf3a29: add rdx, rax
    rdx = t4;

    // 0x180bf3a2c: add rdx, r8
    rdx = v3043;

    // 0x180bf3a40: mov r8, r10
    r8 = v2828;

    // 0x180bf3a47: mov rdi, r9
    rdi = v3026;

    // 0x180bf3a50: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180bf3a62: mov r11, rax
    r11 = v3110;

    // 0x180bf3a65: xor r11, r10
    r11 = v3112;

    // 0x180bf3a6c: mov rcx, r11
    rcx = v3123;

    // 0x180bf3a73: mov r9, r11
    r9 = v3123;

    // 0x180bf3a7a: shr r9, cl
    r9 = v3138;

    // 0x180bf3a8a: mov rdx, rcx
    rdx = v3154;

    // 0x180bf3a9e: mov r10, rax
    r10 = v3110;

    // 0x180bf3aa1: xor r10, rdi
    r10 = v3175;

    // 0x180bf3aa8: mov rcx, r10
    rcx = v3186;

    // 0x180bf3aaf: mov r15, r10
    r15 = v3186;

    // 0x180bf3ab6: shr r15, cl
    r15 = v3201;

    // 0x180bf3ac3: mov rbx, rax
    rbx = v3110;

    // 0x180bf3ac6: xor rbx, r11
    rbx = v3215;

    // 0x180bf3acd: mov rcx, rbx
    rcx = v3226;

    // 0x180bf3ad4: mov r14, rbx
    r14 = v3226;

    // 0x180bf3adb: shr r14, cl
    r14 = v3241;

    // 0x180bf3b4c: mov r14, rax
    r14 = v3110;

    // 0x180bf3b56: mov r11, rax
    r11 = v3110;

    // 0x180bf3b59: xor r11, r10
    r11 = v3376;

    // 0x180bf3b60: mov rcx, r11
    rcx = v3400;

    // 0x180bf3b67: mov rbx, r11
    rbx = v3400;

    // 0x180bf3b98: mov r11, r14
    r11 = v3378;

    // 0x180bf3b9b: xor r11, r10
    r11 = v3463;

    // 0x180bf3ba2: mov rcx, r11
    rcx = v3474;

    // 0x180bf3ba9: mov r14, r11
    r14 = v3474;

    // 0x180bf3bb0: shr r14, cl
    r14 = v3489;

    // 0x180bf3bd8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180bf3bea: mov r11, rdx
    r11 = v3554;

    // 0x180bf3bed: xor r11, r10
    r11 = t5;

    // 0x180bf3bf0: imul r11, r10
    r11 = t6;

    // 0x180bf3bf4: mov rcx, r11
    rcx = v3567;

    // 0x180bf3bf7: shr rcx, 0x3c
    rcx = t7;

    // 0x180bf3bfb: mov r9, r11
    r9 = v3567;

    // 0x180bf3bfe: shr r9, 0x20
    r9 = t8;

    // 0x180bf3c02: shr r9, cl
    r9 = t9;

    // 0x180bf3c05: xor r9, r11
    r9 = t10;

    // 0x180bf3c12: mov r14, rdx
    r14 = v3554;

    // 0x180bf3c15: xor r14, r11
    r14 = t11;

    // 0x180bf3c18: imul r14, r11
    r14 = t12;

    // 0x180bf3c1c: mov rcx, r14
    rcx = v3614;

    // 0x180bf3c1f: shr rcx, 0x3c
    rcx = t13;

    // 0x180bf3c23: mov r15, r14
    r15 = v3614;

    // 0x180bf3c26: shr r15, 0x20
    r15 = t14;

    // 0x180bf3c2a: shr r15, cl
    r15 = t15;

    // 0x180bf3c2d: imul r9, r10
    r9 = t16;

    // 0x180bf3c31: xor r15, r14
    r15 = t17;

    // 0x180bf3c34: imul r15, r11
    r15 = t18;

    // 0x180bf3c63: sub r10, rdi
    r10 = v3704;

    // 0x180bf3c66: imul r10, rcx
    r10 = v3706;

    // 0x180bf3c6a: xor r15, r9
    r15 = t19;

    // 0x180bf3c79: xor rcx, r15
    rcx = t20;

    // 0x180bf3c83: sete al
    rax = t21;

    // 0x180bf3c86: mov r15d, eax
    r15 = t22;

    // 0x180bf3c99: mov rbx, rdx
    rbx = v3554;

    // 0x180bf3c9c: xor rbx, r11
    rbx = t23;

    // 0x180bf3c9f: imul rbx, r11
    rbx = t24;

    // 0x180bf3ca3: mov rcx, rbx
    rcx = v3775;

    // 0x180bf3ca6: shr rcx, 0x3c
    rcx = t25;

    // 0x180bf3caa: mov r14, rbx
    r14 = v3775;

    // 0x180bf3cad: shr r14, 0x20
    r14 = t26;

    // 0x180bf3cb1: shr r14, cl
    r14 = t27;

    // 0x180bf3cb4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180bf3cbf: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bf3cc8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180bf3cd1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180bf3ce0: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180bf3cef: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180bf3cfe: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180bf3d0d: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180bf3d53: mov rax, qword ptr [rbp - 0x28]
    rax = v2813;

    // 0x180bf3d5b: xor r14, rbx
    r14 = t28;

    // 0x180bf3d5e: imul r14, r11
    r14 = t29;

    // 0x180bf3d62: xor r14, r9
    r14 = t30;

    // 0x180bf3d71: xor rcx, r14
    rcx = t31;

    // 0x180bf3d7b: sete al
    rax = t32;

    // 0x180bf3d7e: mov esi, eax
    rsi = t33;

    // 0x180bf3d8d: mov r14, rdx
    r14 = v3554;

    // 0x180bf3d97: mov r11, rdx
    r11 = v3554;

    // 0x180bf3d9a: xor r11, rax
    r11 = t34;

    // 0x180bf3d9d: imul r11, rax
    r11 = t35;

    // 0x180bf3da1: mov rcx, r11
    rcx = v4043;

    // 0x180bf3da4: shr rcx, 0x3c
    rcx = t36;

    // 0x180bf3da8: mov rbx, r11
    rbx = v4043;

    // 0x180bf3dab: shr rbx, 0x20
    rbx = t37;

    // 0x180bf3daf: shr rbx, cl
    rbx = t38;

    // 0x180bf3dbc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3051;

    // 0x180bf3dc4: xor rbx, r11
    rbx = t39;

    // 0x180bf3dc7: imul rbx, rax
    rbx = t40;

    // 0x180bf3dcb: mov eax, r15d
    rax = t22;

    // 0x180bf3dce: and al, sil
    rax = t41;

    // 0x180bf3dd1: and al, r13b
    rax = t42;

    // 0x180bf3dd4: xor rbx, r9
    rbx = t43;

    // 0x180bf3de3: xor rdx, rbx
    rdx = t44;

    // 0x180bf3ded: sete cl
    rcx = t45;

    // 0x180bf3df0: mov r13d, ecx
    r13 = t46;

    // 0x180bf3e00: mov r11, r14
    r11 = v4021;

    // 0x180bf3e03: xor r11, rdx
    r11 = t47;

    // 0x180bf3e06: imul r11, rdx
    r11 = t48;

    // 0x180bf3e0a: mov rcx, r11
    rcx = v4162;

    // 0x180bf3e0d: shr rcx, 0x3c
    rcx = t49;

    // 0x180bf3e11: mov rsi, r11
    rsi = v4162;

    // 0x180bf3e14: shr rsi, 0x20
    rsi = t50;

    // 0x180bf3e18: shr rsi, cl
    rsi = t51;

    // 0x180bf3e1b: xor rsi, r11
    rsi = t52;

    // 0x180bf3e1e: imul rsi, rdx
    rsi = t53;

    // 0x180bf3e22: xor rsi, r9
    rsi = t54;

    // 0x180bf3e2c: add r10, rdi
    r10 = v3714;

    // 0x180bf3e2f: mov rcx, rsi
    rcx = v4202;

    // 0x180bf3e32: sub rcx, r10
    rcx = t55;

    // 0x180bf3e46: add r12, rcx
    r12 = t56;

    // 0x180bf3e53: mov rbx, r8
    rbx = v4076;

    // 0x180bf3e56: xor rbx, r11
    rbx = v4259;

    // 0x180bf3e5d: mov rcx, rbx
    rcx = v4270;

    // 0x180bf3e64: mov rdi, rbx
    rdi = v4270;

    // 0x180bf3e78: mov r15, r8
    r15 = v4076;

    // 0x180bf3e7b: xor r15, r14
    r15 = v4299;

    // 0x180bf3e82: mov rcx, r15
    rcx = v4310;

    // 0x180bf3e89: mov rdx, r15
    rdx = v4310;

    // 0x180bf3ea1: movzx eax, al
    rax = t57;

    // 0x180bf3ea4: and eax, r13d
    rax = t58;

    // 0x180bf3eab: imul r12, rax
    r12 = t59;

    // 0x180bf3eda: mov rdi, r8
    rdi = v4076;

    // 0x180bf3edd: xor rdi, rax
    rdi = v4433;

    // 0x180bf3ee4: mov rcx, rdi
    rcx = v4444;

    // 0x180bf3eeb: mov r11, rdi
    r11 = v4444;

    // 0x180bf3f28: mov rdi, r8
    rdi = v4076;

    // 0x180bf3f32: xor rdi, rax
    rdi = v4529;

    // 0x180bf3f39: mov rcx, rdi
    rcx = v4551;

    // 0x180bf3f40: mov r11, rdi
    r11 = v4551;

    // 0x180bf3f85: xor r8, rax
    r8 = v4652;

    // 0x180bf3f8c: mov rcx, r8
    rcx = v4661;

    // 0x180bf3f93: mov r11, r8
    r11 = v4661;

    // 0x180bf3fa4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3298;

    // 0x180bf3fb6: add r12, r10
    r12 = t60;

    // 0x180bf3fb9: sub r11, r12
    r11 = t61;

    // 0x180bf3fbc: mov r9, r12
    r9 = v4714;

    // 0x180bf3fc9: mov rsi, rdi
    rsi = v4694;

    // 0x180bf3fcc: xor rsi, rdx
    rsi = v4732;

    // 0x180bf3fd3: mov rcx, rsi
    rcx = v4743;

    // 0x180bf3fda: mov r10, rsi
    r10 = v4743;

    // 0x180bf3fee: add r12, r11
    r12 = t62;

    // 0x180bf4002: mov rsi, rdi
    rsi = v4694;

    // 0x180bf4005: xor rsi, rdx
    rsi = v4793;

    // 0x180bf400c: mov rcx, rsi
    rcx = v4804;

    // 0x180bf4013: mov r8, rsi
    r8 = v4804;

    // 0x180bf402e: imul r12, rax
    r12 = v4774;

    // 0x180bf4032: mov rax, qword ptr [rbp - 0x48]
    rax = v2902;

    // 0x180bf403b: lea rsi, [r9 + r12]
    rsi = t63;

    // 0x180bf403f: mov r15, r9
    r15 = v4730;

    // 0x180bf4050: sub r9, rsi
    r9 = t64;

    // 0x180bf4085: mov r11, rdi
    r11 = v4694;

    // 0x180bf4088: xor r11, r10
    r11 = v4956;

    // 0x180bf408f: mov rcx, r11
    rcx = v4967;

    // 0x180bf4096: mov rbx, r11
    rbx = v4967;

    // 0x180bf40be: mov r13, r10
    r13 = v5031;

    // 0x180bf40d2: mov r11, rdi
    r11 = v4694;

    // 0x180bf40d5: xor r11, r10
    r11 = v5046;

    // 0x180bf40dc: mov rcx, r11
    rcx = v5057;

    // 0x180bf40e3: mov r14, r11
    r14 = v5057;

    // 0x180bf411d: mov r11, rdi
    r11 = v4694;

    // 0x180bf4120: xor r11, r10
    r11 = v5146;

    // 0x180bf4127: mov rcx, r11
    rcx = v5157;

    // 0x180bf412e: mov r14, r11
    r14 = v5157;

    // 0x180bf4142: sub r14, r15
    r14 = t65;

    // 0x180bf4145: sub r14, r12
    r14 = t66;

    // 0x180bf4148: sub r14, r9
    r14 = v5212;

    // 0x180bf4155: add r8, r14
    r8 = t67;

    // 0x180bf4162: mov r14, rdi
    r14 = v4694;

    // 0x180bf4165: xor r14, r11
    r14 = v5238;

    // 0x180bf416c: mov rcx, r14
    rcx = v5249;

    // 0x180bf4173: mov r10, r14
    r10 = v5249;

    // 0x180bf4187: mov rax, rdi
    rax = v4694;

    // 0x180bf418a: xor rax, r15
    rax = v5278;

    // 0x180bf4191: mov rcx, rax
    rcx = v5289;

    // 0x180bf4198: mov r13, rax
    r13 = v5289;

    // 0x180bf41b9: mov r15, rax
    r15 = v5342;

    // 0x180bf41e1: mov r11, rdi
    r11 = v4694;

    // 0x180bf41e4: xor r11, rax
    r11 = v5390;

    // 0x180bf41eb: mov rcx, r11
    rcx = v5401;

    // 0x180bf41f2: mov rbx, r11
    rbx = v5401;

    // 0x180bf4227: mov r11, rdi
    r11 = v4694;

    // 0x180bf422a: xor r11, rax
    r11 = v5476;

    // 0x180bf4231: mov rcx, r11
    rcx = v5487;

    // 0x180bf4238: mov r14, r11
    r14 = v5487;

    // 0x180bf4276: mov r11, rdi
    r11 = v4694;

    // 0x180bf4279: xor r11, rax
    r11 = v5578;

    // 0x180bf4280: mov rcx, r11
    rcx = v5589;

    // 0x180bf4287: mov rdx, r11
    rdx = v5589;

    // 0x180bf42a2: mov rax, rdx
    rax = v5629;

    // 0x180bf42a5: sub rax, qword ptr [rbp - 0x18]
    rax = t68;

    // 0x180bf42a9: sub rax, r12
    rax = t69;

    // 0x180bf42ac: sub rax, r9
    rax = v5657;

    // 0x180bf42af: sub rax, r8
    rax = v5665;

    // 0x180bf42bc: add rcx, rax
    rcx = t70;

    // 0x180bf42bf: add rsi, qword ptr [rbp - 0xb0]
    rsi = t71;

    // 0x180bf42c6: add rsi, r9
    rsi = v5691;

    // 0x180bf42c9: add rsi, r8
    rsi = v5699;

    // 0x180bf42d6: add rax, rsi
    rax = t72;

    // 0x180bf42e3: mov r8, rdx
    r8 = v5727;

    // 0x180bf42e6: add rax, rcx
    rax = v5717;

    // 0x180bf42fa: mov rax, rdi
    rax = v4694;

    // 0x180bf42fd: xor rax, rdx
    rax = v5759;

    // 0x180bf4304: mov rcx, rax
    rcx = v5770;

    // 0x180bf430b: mov rsi, rax
    rsi = v5770;

    // 0x180bf4312: shr rsi, cl
    rsi = v5785;

    // 0x180bf4322: xor rdi, rax
    rdi = v5806;

    // 0x180bf4329: mov rcx, rdi
    rcx = v5815;

    // 0x180bf4330: mov r9, rdi
    r9 = v5815;

    // 0x180bf436c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2815;

    // 0x180bf4370: mov rcx, rsi
    rcx = v5887;

    // 0x180bf439f: mov rcx, rax
    rcx = v5944;

    // 0x180bf43a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2813;

    // 0x180bf43a6: sub rcx, rdx
    rcx = t73;

    // 0x180bf43b1: sub rsi, rdx
    rsi = t74;

    // 0x180bf43b4: add rdx, rcx
    rdx = v5959;

    // 0x180bf43b7: sub rsi, rcx
    rsi = v5984;

    // 0x180bf43be: add rsi, rdx
    rsi = v5992;

    // 0x180bf43d3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3817;

    // 0x180bf43d7: sub rax, rcx
    rax = t75;

    // 0x180bf43de: sub rdx, rcx
    rdx = t76;

    // 0x180bf43e1: add rcx, rax
    rcx = v6037;

    // 0x180bf43e4: sub rdx, rax
    rdx = v6051;

    // 0x180bf43eb: mov r12, r8
    r12 = v5738;

    // 0x180bf43f2: add rdx, rcx
    rdx = v6059;

    // 0x180bf4403: mov r11, qword ptr [rbp - 0x98]
    r11 = v4076;

    // 0x180bf440a: mov r8, r11
    r8 = v6113;

    // 0x180bf440d: xor r8, rax
    r8 = v6111;

    // 0x180bf4414: mov rcx, r8
    rcx = v6124;

    // 0x180bf441b: mov rsi, r8
    rsi = v6124;

    // 0x180bf442f: xor r11, rdi
    r11 = v6153;

    // 0x180bf4436: mov rcx, r11
    rcx = v6162;

    // 0x180bf443d: mov rdx, r11
    rdx = v6162;

    // 0x180bf4472: mov rsi, rdi
    rsi = v6231;

    // 0x180bf4475: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3554;

    // 0x180bf447c: and rsi, r13
    rsi = t77;

    // 0x180bf447f: add rsi, rsi
    rsi = t78;

    // 0x180bf4482: lea rax, [rdi + r13]
    rax = t79;

    // 0x180bf4486: mov rcx, rax
    rcx = v6258;

    // 0x180bf4489: sub rax, rsi
    rax = t80;

    // 0x180bf448c: mov r14, r13
    r14 = v6241;

    // 0x180bf448f: shr r14, 0x25
    r14 = t81;

    // 0x180bf4493: mov rsi, rdi
    rsi = v6231;

    // 0x180bf449a: and r14d, edi
    r14 = t82;

    // 0x180bf449d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4846;

    // 0x180bf44a1: or r8, qword ptr [rbp - 0x20]
    r8 = t83;

    // 0x180bf44af: mov r15, r13
    r15 = v6241;

    // 0x180bf44b2: and r15, rdi
    r15 = t84;

    // 0x180bf44b5: and rcx, rdi
    rcx = t85;

    // 0x180bf44b8: mov r11, r13
    r11 = v6241;

    // 0x180bf44bb: shr r11, 0x26
    r11 = t86;

    // 0x180bf44c6: adc esi, r11d
    rsi = t87;

    // 0x180bf44c9: and rax, rdi
    rax = t88;

    // 0x180bf44cf: sbb esi, r14d
    rsi = t89;

    // 0x180bf44d2: shl rsi, 0x26
    rsi = t90;

    // 0x180bf44d6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3830;

    // 0x180bf44da: sub rax, rcx
    rax = t91;

    // 0x180bf44dd: add rax, rsi
    rax = t92;

    // 0x180bf44e0: imul rax, r8
    rax = t93;

    // 0x180bf44e4: add rax, rcx
    rax = t94;

    // 0x180bf44f1: mov r15, qword ptr [rbp - 0x50]
    r15 = v2828;

    // 0x180bf450d: xor r14, r13
    r14 = t95;

    // 0x180bf4517: sub r14, rax
    r14 = t96;

    // 0x180bf451a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4904;

    // 0x180bf452f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3869;

    // 0x180bf4536: imul rsi, rdi
    rsi = t97;

    // 0x180bf453a: sub rdi, rax
    rdi = t98;

    // 0x180bf453d: sub rdi, r14
    rdi = v6500;

    // 0x180bf4540: sub rsi, rax
    rsi = t99;

    // 0x180bf4543: sub rsi, r14
    rsi = v6516;

    // 0x180bf4546: add r14, rax
    r14 = v6409;

    // 0x180bf454e: sub rsi, rdi
    rsi = v6524;

    // 0x180bf4551: add r14, rdi
    r14 = v6532;

    // 0x180bf4558: add r14, rsi
    r14 = v6552;

    // 0x180bf4568: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3843;

    // 0x180bf456f: sub rax, r10
    rax = t100;

    // 0x180bf457c: add rsi, rax
    rsi = t101;

    // 0x180bf457f: imul rsi, r8
    rsi = t102;

    // 0x180bf459d: add r10, rsi
    r10 = t103;

    // 0x180bf45a0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3026;

    // 0x180bf45a7: sub rax, r10
    rax = t104;

    // 0x180bf45aa: add rdx, rax
    rdx = t105;

    // 0x180bf45c7: mov r8, rdi
    r8 = v6661;

    // 0x180bf45ca: and r8, r13
    r8 = t106;

    // 0x180bf45cd: add r8, r8
    r8 = t107;

    // 0x180bf45d0: lea r9, [rdi + r13]
    r9 = t108;

    // 0x180bf45d4: mov rax, r9
    rax = v6686;

    // 0x180bf45d7: sub r9, r8
    r9 = t109;

    // 0x180bf45da: mov rcx, rdi
    rcx = v6661;

    // 0x180bf45dd: mov r8, rdi
    r8 = v6661;

    // 0x180bf45e4: and edi, r11d
    rdi = t110;

    // 0x180bf45eb: mov r12, rbx
    r12 = v6486;

    // 0x180bf45fb: and rax, rbx
    rax = t111;

    // 0x180bf45fe: mov r11, r13
    r11 = v6241;

    // 0x180bf4601: shr r11, 0x27
    r11 = t112;

    // 0x180bf460c: adc r8d, r11d
    r8 = t113;

    // 0x180bf460f: and r9, rbx
    r9 = t114;

    // 0x180bf4615: sbb r8d, edi
    r8 = t115;

    // 0x180bf4618: shl r8, 0x27
    r8 = t116;

    // 0x180bf461c: mov rcx, r10
    rcx = v6624;

    // 0x180bf461f: add rcx, rdx
    rcx = v6803;

    // 0x180bf4622: sub r9, rcx
    r9 = t117;

    // 0x180bf4625: add r9, r8
    r9 = t118;

    // 0x180bf4628: add rdx, rsi
    rdx = v6601;

    // 0x180bf462b: mov rax, qword ptr [rbp - 0x10]
    rax = v5353;

    // 0x180bf4633: add rdx, r9
    rdx = v6829;

    // 0x180bf4636: add r9, rcx
    r9 = v6805;

    // 0x180bf4639: neg rdx
    rdx = t119;

    // 0x180bf463c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5738;

    // 0x180bf4644: add r9, rdx
    r9 = v6851;

    // 0x180bf4660: mov rdx, rax
    rdx = v6837;

    // 0x180bf4663: or rdx, rsi
    rdx = v6867;

    // 0x180bf4666: mov r10, rdx
    r10 = v6914;

    // 0x180bf4669: or r10, r12
    r10 = v6721;

    // 0x180bf466c: or rcx, qword ptr [rbp - 0x20]
    rcx = v4366;

    // 0x180bf4670: or rcx, r10
    rcx = v6930;

    // 0x180bf4673: or rcx, qword ptr [rbp - 0x58]
    rcx = t120;

    // 0x180bf4681: imul rax, rcx
    rax = t121;

    // 0x180bf468f: add r11, rax
    r11 = t122;

    // 0x180bf4692: imul r11, qword ptr [rbp - 0x120]
    r11 = t123;

    // 0x180bf469a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3989;

    // 0x180bf46a1: or rcx, qword ptr [rbp - 0x130]
    rcx = t124;

    // 0x180bf46a8: mov r8, qword ptr [rbp - 0x128]
    r8 = v3882;

    // 0x180bf46af: mov r12, qword ptr [rbp - 0x98]
    r12 = v4076;

    // 0x180bf46b6: sub r8, r12
    r8 = v6980;

    // 0x180bf46b9: or rcx, qword ptr [rbp - 0x110]
    rcx = t125;

    // 0x180bf46c0: setne cl
    rcx = t126;

    // 0x180bf46c3: mov rax, qword ptr [rbp - 0xd8]
    rax = v4623;

    // 0x180bf46ca: or rax, qword ptr [rbp - 0x100]
    rax = v4404;

    // 0x180bf46d3: or cl, bl
    rcx = t126;

    // 0x180bf46d5: and r15b, cl
    r15 = t127;

    // 0x180bf46d8: or rax, qword ptr [rbp - 0xe8]
    rax = v4500;

    // 0x180bf46df: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2673;

    // 0x180bf46e6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5740;

    // 0x180bf46f0: mov rax, qword ptr [rbp - 0x28]
    rax = v6012;

    // 0x180bf46f8: mov rax, qword ptr [rbp - 0x40]
    rax = v6092;

    // 0x180bf4712: mov r11, rcx
    r11 = v7033;

    // 0x180bf4715: setne al
    rax = t128;

    // 0x180bf4718: or al, sil
    rax = t128;

    // 0x180bf471b: movzx ecx, r15b
    rcx = t129;

    // 0x180bf4724: or rax, r10
    rax = v6923;

    // 0x180bf472b: add rax, r12
    rax = v6982;

    // 0x180bf4739: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6460;

    // 0x180bf4740: sub r13, rcx
    r13 = t130;

    // 0x180bf474a: or rdx, rax
    rdx = v7180;

    // 0x180bf474d: imul rdx, r13
    rdx = v7170;

    // 0x180bf4751: add rdx, rcx
    rdx = t131;

    // 0x180bf4769: or rax, qword ptr [rbp - 0x10]
    rax = v7180;

    // 0x180bf476d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3110;

    // 0x180bf4774: lea rdx, [rcx + rsi]
    rdx = v7219;

    // 0x180bf4778: imul rax, rdx
    rax = v7236;

    // 0x180bf478a: add rdx, rcx
    rdx = v7219;

    // 0x180bf4794: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5738;

    // 0x180bf479c: add rax, rdx
    rax = v7274;

    // 0x180bf47b0: mov rax, qword ptr [rbp - 0x138]
    rax = v3895;

    // 0x180bf47b7: imul rsi, rax
    rsi = t132;

    // 0x180bf47bf: add rsi, rax
    rsi = v7299;

    // 0x180bf47cc: mov r15, qword ptr [rbp - 0x140]
    r15 = v3921;

    // 0x180bf47d6: mov r14, qword ptr [rbp - 0x148]
    r14 = v3934;

    // 0x180bf47e0: or rdi, rax
    rdi = v7330;

    // 0x180bf47ed: mov rax, rdi
    rax = v7332;

    // 0x180bf47f3: mov r13, rax
    r13 = v7343;

    // 0x180bf47f6: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3908;

    // 0x180bf4801: add r8, rdx
    r8 = v7344;

    // 0x180bf482d: mov rax, rdi
    rax = v7332;

    // 0x180bf4833: mov rdi, rax
    rdi = v7388;

    // 0x180bf483a: add r9, rdx
    r9 = v7389;

    // 0x180bf4840: add rdi, r15
    rdi = v7393;

    // 0x180bf4843: adc r9, rbx
    r9 = v7407;

    // 0x180bf4846: mov rax, qword ptr [rbp - 0x48]
    rax = v2902;

    // 0x180bf4887: mov eax, dword ptr [rbp - 0x84]
    rax = t133;

    // 0x180bf488d: and eax, ebx
    rax = t134;

    // 0x180bf488f: mov edx, dword ptr [rbp - 0x80]
    rdx = t135;

    // 0x180bf4892: and edx, dword ptr [rbp - 0x7c]
    rdx = t136;

    // 0x180bf4895: and edx, eax
    rdx = t137;

    // 0x180bf4897: or edx, r10d
    rdx = t138;

    // 0x180bf48a2: or eax, edx
    rax = t138;

    // 0x180bf48a4: mov ecx, eax
    rcx = t138;

    // 0x180bf48a6: mov rax, qword ptr [rbp - 0xf8]
    rax = v5031;

    // 0x180bf48b3: or eax, ecx
    rax = t138;

    // 0x180bf48b5: or eax, r15d
    rax = t139;

    // 0x180bf48b8: imul r9, rax
    r9 = t140;

    // 0x180bf48bc: mul rdi
    rax = t141;
    rdx = t142;

    // 0x180bf48bf: add rdx, r9
    rdx = t143;

    // 0x180bf48c2: add rax, r13
    rax = t144;

    // 0x180bf48c5: adc rdx, r8
    rdx = t145;

    // 0x180bf48ea: mov r10, qword ptr [rbp - 0x168]
    r10 = v3660;

    // 0x180bf48ff: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3804;

    // 0x180bf4909: sub rdx, rax
    rdx = v7699;

    // 0x180bf4919: mov r9, qword ptr [rbp - 0x170]
    r9 = v3686;

    // 0x180bf4920: imul rsi, r9
    rsi = v7719;

    // 0x180bf4924: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4202;

    // 0x180bf492b: add rdi, rdx
    rdi = t146;

    // 0x180bf492e: sub rdi, rsi
    rdi = t147;

    // 0x180bf4931: mov r8, rdi
    r8 = v7743;

    // 0x180bf493e: add rdi, r8
    rdi = t148;

    // 0x180bf4948: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4366;

    // 0x180bf494c: imul rdi, rbx
    rdi = t149;

    // 0x180bf4953: sub rdx, rdi
    rdx = t150;

    // 0x180bf4960: add r8, rdx
    r8 = t151;

    // 0x180bf4963: add rsi, rax
    rsi = v7729;

    // 0x180bf4966: add rsi, rdi
    rsi = t152;

    // 0x180bf4973: add rax, rsi
    rax = t153;

    // 0x180bf4976: mov r14, qword ptr [rbp - 0x18]
    r14 = v5738;

    // 0x180bf497e: add rax, r8
    rax = v7821;

    // 0x180bf4988: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3279;

    // 0x180bf499d: add rax, rdx
    rax = v7860;

    // 0x180bf49bc: add rcx, rax
    rcx = v7701;

    // 0x180bf49ec: add rdx, rcx
    rdx = v7926;

    // 0x180bf49ef: imul rdx, r9
    rdx = v7928;

    // 0x180bf4a04: imul rsi, rbx
    rsi = t154;

    // 0x180bf4a08: sub rcx, rsi
    rcx = t155;

    // 0x180bf4a15: add rdi, rcx
    rdi = t156;

    // 0x180bf4a18: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7966;

    // 0x180bf4a1d: sub rcx, rdi
    rcx = t157;

    // 0x180bf4a2a: add r9, rcx
    r9 = t158;

    // 0x180bf4a35: sub rcx, r9
    rcx = v7978;

    // 0x180bf4a42: add r10, rcx
    r10 = t159;

    // 0x180bf4a4a: sub rcx, r10
    rcx = v8000;

    // 0x180bf4a4d: add rcx, r8
    rcx = t160;

    // 0x180bf4a54: add rax, qword ptr [rbp - 0xb8]
    rax = v3026;

    // 0x180bf4a5e: add rax, rsi
    rax = t161;

    // 0x180bf4a61: add rax, rdi
    rax = t162;

    // 0x180bf4a64: add rax, r9
    rax = v8066;

    // 0x180bf4a67: add rax, r10
    rax = v8074;

    // 0x180bf4a6a: add rax, rcx
    rax = v8082;

    // 0x180bf4a77: add rcx, rax
    rcx = t163;

    // 0x180bf4a7a: add rcx, qword ptr [rbp - 0xa8]
    rcx = t164;

    // 0x180bf4a81: mov r12, r11
    r12 = v7107;

    // 0x180bf4a8b: pop rbp
    rbp = v2057;

    // 0x1803c12a6: mov rsp, r12
    rsp = v8116;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7048;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7061;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6564;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6873;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6967;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7142;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7198;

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
    rax = v7278;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7309;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t165;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8160;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8158;

    // 0x180185aad: mov rdx, rcx
    rdx = v8158;

    // 0x180185ab0: imul rdx, rax
    rdx = t166;

    // 0x180185ab4: mov r15, rdx
    r15 = v8311;

    // 0x180185ab7: shr r15, 0x20
    r15 = t167;

    // 0x180185abb: mov rcx, rdx
    rcx = v8311;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t168;

    // 0x180185ac2: shr r15, cl
    r15 = t169;

    // 0x180185ac5: xor r15, rdx
    r15 = t170;

    // 0x180185ac8: imul r15, rax
    r15 = t171;

    // 0x180185acc: xor r15, rbx
    r15 = t172;

    // 0x180185ad9: imul rax, r15
    rax = t173;

    // 0x180185ae4: neg rax
    rax = t174;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t175;

    // 0x180185b00: neg rax
    rax = t176;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t177;

    // 0x180185b1c: neg rax
    rax = t178;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t179;

    // 0x180185b38: neg rax
    rax = t180;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t181;

    // 0x180185b57: xor r8, rbx
    r8 = t182;

    // 0x180185b5a: xor r8, rax
    r8 = t183;

    // 0x180185b67: imul rax, r15
    rax = t184;

    // 0x180185b72: sub r9, rax
    r9 = t185;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee7f = t193;
    *(uint8_t*)0x7fff001fee7e = t194;
    *(uint8_t*)0x7fff001fee7d = t195;
    *(uint8_t*)0x7fff001fee7c = t196;
    *(uint8_t*)0x7fff001fee7b = t197;
    *(uint8_t*)0x7fff001fee7a = t198;
    *(uint8_t*)0x7fff001fee79 = t199;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t214;
    *(uint8_t*)0x7fff001feec6 = t215;
    *(uint8_t*)0x7fff001feec5 = t216;
    *(uint8_t*)0x7fff001feec4 = t217;
    *(uint8_t*)0x7fff001feec3 = t218;
    *(uint8_t*)0x7fff001feec2 = t219;
    *(uint8_t*)0x7fff001feec1 = t220;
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
    *(uint8_t*)0x7fff001feee7 = t221;
    *(uint8_t*)0x7fff001feee6 = t222;
    *(uint8_t*)0x7fff001feee5 = t223;
    *(uint8_t*)0x7fff001feee4 = t224;
    *(uint8_t*)0x7fff001feee3 = t225;
    *(uint8_t*)0x7fff001feee2 = t226;
    *(uint8_t*)0x7fff001feee1 = t227;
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
    *(uint8_t*)0x7fff001feeff = t228;
    *(uint8_t*)0x7fff001feefe = t229;
    *(uint8_t*)0x7fff001feefd = t230;
    *(uint8_t*)0x7fff001feefc = t231;
    *(uint8_t*)0x7fff001feefb = t232;
    *(uint8_t*)0x7fff001feefa = t233;
    *(uint8_t*)0x7fff001feef9 = t234;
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
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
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
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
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
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef7f = t256;
    *(uint8_t*)0x7fff001fef7e = t257;
    *(uint8_t*)0x7fff001fef7d = t258;
    *(uint8_t*)0x7fff001fef7c = t259;
    *(uint8_t*)0x7fff001fef7b = t260;
    *(uint8_t*)0x7fff001fef7a = t261;
    *(uint8_t*)0x7fff001fef79 = t262;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b5889: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801ab0a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801ab0ae: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x78a7d59d9ea79b524f4a5398589a8f19;

    // 0x1801ab0c4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180bf3943: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bf395b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2815;

    // 0x180bf399e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf79158544fc86ecb;

    // 0x180bf39a1: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180bf39b2: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf79158544fc86ecc;

    // 0x180bf39c5: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x191427a441e63ac0;

    // 0x180bf39cb: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180bf39d8: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x191427a441e63abf;

    // 0x180bf39de: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180bf39e4: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2902;

    // 0x180bf3a02: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t270;
    *(uint8_t*)0x7fff001fee0e = t271;
    *(uint8_t*)0x7fff001fee0d = t272;
    *(uint8_t*)0x7fff001fee0c = t273;
    *(uint8_t*)0x7fff001fee0b = t274;
    *(uint8_t*)0x7fff001fee0a = t275;
    *(uint8_t*)0x7fff001fee09 = t276;
    *(uint64_t*)0x7fff001fee08 = v2813;

    // 0x180bf3a1e: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3026;

    // 0x180bf3a2f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t277;
    *(uint8_t*)0x7fff001fee16 = t278;
    *(uint8_t*)0x7fff001fee15 = t279;
    *(uint8_t*)0x7fff001fee14 = t280;
    *(uint8_t*)0x7fff001fee13 = t281;
    *(uint8_t*)0x7fff001fee12 = t282;
    *(uint8_t*)0x7fff001fee11 = t283;
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x180bf3a43: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x61;
    *(uint8_t*)0x7fff001fede6 = 0xf3;
    *(uint8_t*)0x7fff001fede5 = 0xc2;
    *(uint8_t*)0x7fff001fede4 = 0xe8;
    *(uint8_t*)0x7fff001fede3 = 0x45;
    *(uint8_t*)0x7fff001fede2 = 0x8e;
    *(uint8_t*)0x7fff001fede1 = 0x41;
    *(uint64_t*)0x7fff001fede0 = v2828;

    // 0x180bf3afe: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xd5;
    *(uint8_t*)0x7fff001fecbe = 0x48;
    *(uint8_t*)0x7fff001fecbd = 0x10;
    *(uint8_t*)0x7fff001fecbc = 0x5d;
    *(uint8_t*)0x7fff001fecbb = 0xd1;
    *(uint8_t*)0x7fff001fecba = 0x75;
    *(uint8_t*)0x7fff001fecb9 = 0x3c;
    *(uint64_t*)0x7fff001fecb8 = v3279;

    // 0x180bf3b09: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3298;

    // 0x180bf3b10: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x75;
    *(uint8_t*)0x7fff001fecb6 = 0x38;
    *(uint8_t*)0x7fff001fecb5 = 0xe5;
    *(uint8_t*)0x7fff001fecb4 = 0x78;
    *(uint8_t*)0x7fff001fecb3 = 0x52;
    *(uint8_t*)0x7fff001fecb2 = 0x8d;
    *(uint8_t*)0x7fff001fecb1 = 0x99;
    *(uint64_t*)0x7fff001fecb0 = v3313;

    // 0x180bf3b33: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x48099fc05f9fa9fd;

    // 0x180bf3b3c: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180bf3b4f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3110;

    // 0x180bf3b85: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92a220b1008eafef;

    // 0x180bf3b8b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180bf3bcc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe7a51342dcbc0975;

    // 0x180bf3bd2: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180bf3c3d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3660;

    // 0x180bf3c52: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3686;

    // 0x180bf3c7c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t284;
    *(uint8_t*)0x7fff001fed06 = t285;
    *(uint8_t*)0x7fff001fed05 = t286;
    *(uint8_t*)0x7fff001fed04 = t287;
    *(uint8_t*)0x7fff001fed03 = t288;
    *(uint8_t*)0x7fff001fed02 = t289;
    *(uint8_t*)0x7fff001fed01 = t290;
    *(uint64_t*)0x7fff001fed00 = v3734;

    // 0x180bf3c86: mov r15d, eax
    *(bytes<0>*)<sym> = t291;

    // 0x180bf3c89: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t292;
    *(uint32_t*)0x7fff001fedac = t291;

    // 0x180bf3cb8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xef;
    *(uint8_t*)0x7fff001fed86 = 0x27;
    *(uint8_t*)0x7fff001fed85 = 0xa4;
    *(uint8_t*)0x7fff001fed84 = 0xee;
    *(uint8_t*)0x7fff001fed83 = 0x92;
    *(uint8_t*)0x7fff001fed82 = 0xb1;
    *(uint8_t*)0x7fff001fed81 = 0x3e;
    *(uint64_t*)0x7fff001fed80 = v3804;

    // 0x180bf3cc4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t293;
    *(uint8_t*)0x7fff001fee06 = t294;
    *(uint8_t*)0x7fff001fee05 = t295;
    *(uint8_t*)0x7fff001fee04 = t296;
    *(uint8_t*)0x7fff001fee03 = t297;
    *(uint8_t*)0x7fff001fee02 = t298;
    *(uint8_t*)0x7fff001fee01 = t299;
    *(uint64_t*)0x7fff001fee00 = v3817;

    // 0x180bf3ccd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t300;
    *(uint8_t*)0x7fff001fedfe = t301;
    *(uint8_t*)0x7fff001fedfd = t302;
    *(uint8_t*)0x7fff001fedfc = t303;
    *(uint8_t*)0x7fff001fedfb = t304;
    *(uint8_t*)0x7fff001fedfa = t305;
    *(uint8_t*)0x7fff001fedf9 = t306;
    *(uint64_t*)0x7fff001fedf8 = v3830;

    // 0x180bf3cd9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t307;
    *(uint8_t*)0x7fff001fed46 = t308;
    *(uint8_t*)0x7fff001fed45 = t309;
    *(uint8_t*)0x7fff001fed44 = t310;
    *(uint8_t*)0x7fff001fed43 = t311;
    *(uint8_t*)0x7fff001fed42 = t312;
    *(uint8_t*)0x7fff001fed41 = t313;
    *(uint64_t*)0x7fff001fed40 = v3843;

    // 0x180bf3ce8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t314;
    *(uint8_t*)0x7fff001fed16 = t315;
    *(uint8_t*)0x7fff001fed15 = t316;
    *(uint8_t*)0x7fff001fed14 = t317;
    *(uint8_t*)0x7fff001fed13 = t318;
    *(uint8_t*)0x7fff001fed12 = t319;
    *(uint8_t*)0x7fff001fed11 = t320;
    *(uint64_t*)0x7fff001fed10 = v3856;

    // 0x180bf3cf7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t321;
    *(uint8_t*)0x7fff001fed56 = t322;
    *(uint8_t*)0x7fff001fed55 = t323;
    *(uint8_t*)0x7fff001fed54 = t324;
    *(uint8_t*)0x7fff001fed53 = t325;
    *(uint8_t*)0x7fff001fed52 = t326;
    *(uint8_t*)0x7fff001fed51 = t327;
    *(uint64_t*)0x7fff001fed50 = v3869;

    // 0x180bf3d06: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t328;
    *(uint8_t*)0x7fff001fed0e = t329;
    *(uint8_t*)0x7fff001fed0d = t330;
    *(uint8_t*)0x7fff001fed0c = t331;
    *(uint8_t*)0x7fff001fed0b = t332;
    *(uint8_t*)0x7fff001fed0a = t333;
    *(uint8_t*)0x7fff001fed09 = t334;
    *(uint64_t*)0x7fff001fed08 = v3882;

    // 0x180bf3d15: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t335;
    *(uint8_t*)0x7fff001fecfe = t336;
    *(uint8_t*)0x7fff001fecfd = t337;
    *(uint8_t*)0x7fff001fecfc = t338;
    *(uint8_t*)0x7fff001fecfb = t339;
    *(uint8_t*)0x7fff001fecfa = t340;
    *(uint8_t*)0x7fff001fecf9 = t341;
    *(uint64_t*)0x7fff001fecf8 = v3895;

    // 0x180bf3d24: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3908;

    // 0x180bf3d33: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3921;

    // 0x180bf3d42: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x4f;
    *(uint8_t*)0x7fff001fecee = 0x4a;
    *(uint8_t*)0x7fff001feced = 0x53;
    *(uint8_t*)0x7fff001fecec = 0x98;
    *(uint8_t*)0x7fff001feceb = 0x58;
    *(uint8_t*)0x7fff001fecea = 0x9a;
    *(uint8_t*)0x7fff001fece9 = 0x8f;
    *(uint64_t*)0x7fff001fece8 = v3934;

    // 0x180bf3d57: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff04f = t342;
    *(uint8_t*)0x7fff001ff04e = t343;
    *(uint8_t*)0x7fff001ff04d = t344;
    *(uint8_t*)0x7fff001ff04c = t345;
    *(uint8_t*)0x7fff001ff04b = t346;
    *(uint8_t*)0x7fff001ff04a = t347;
    *(uint8_t*)0x7fff001ff049 = t348;
    *(uint64_t*)0x7fff001ff048 = v3949;

    // 0x180bf3d74: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t349;
    *(uint8_t*)0x7fff001fed1e = t350;
    *(uint8_t*)0x7fff001fed1d = t351;
    *(uint8_t*)0x7fff001fed1c = t352;
    *(uint8_t*)0x7fff001fed1b = t353;
    *(uint8_t*)0x7fff001fed1a = t354;
    *(uint8_t*)0x7fff001fed19 = t355;
    *(uint64_t*)0x7fff001fed18 = v3989;

    // 0x180bf3d7e: mov esi, eax
    *(bytes<0>*)<sym> = t356;

    // 0x180bf3d80: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t357;
    *(uint32_t*)0x7fff001fedb0 = t356;

    // 0x180bf3d90: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t358;
    *(uint8_t*)0x7fff001fed6e = t359;
    *(uint8_t*)0x7fff001fed6d = t360;
    *(uint8_t*)0x7fff001fed6c = t361;
    *(uint8_t*)0x7fff001fed6b = t362;
    *(uint8_t*)0x7fff001fed6a = t363;
    *(uint8_t*)0x7fff001fed69 = t364;
    *(uint64_t*)0x7fff001fed68 = v3554;

    // 0x180bf3de6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t365;
    *(uint8_t*)0x7fff001fed26 = t366;
    *(uint8_t*)0x7fff001fed25 = t367;
    *(uint8_t*)0x7fff001fed24 = t368;
    *(uint8_t*)0x7fff001fed23 = t369;
    *(uint8_t*)0x7fff001fed22 = t370;
    *(uint8_t*)0x7fff001fed21 = t371;
    *(uint64_t*)0x7fff001fed20 = v4121;

    // 0x180bf3df0: mov r13d, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x180bf3df3: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t373;
    *(uint32_t*)0x7fff001fedb4 = t372;

    // 0x180bf3e25: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t374;
    *(uint8_t*)0x7fff001fecd6 = t375;
    *(uint8_t*)0x7fff001fecd5 = t376;
    *(uint8_t*)0x7fff001fecd4 = t377;
    *(uint8_t*)0x7fff001fecd3 = t378;
    *(uint8_t*)0x7fff001fecd2 = t379;
    *(uint8_t*)0x7fff001fecd1 = t380;
    *(uint64_t*)0x7fff001fecd0 = v4202;

    // 0x180bf3e35: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x180bf3ea1: movzx eax, al
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x180bf3ea4: and eax, r13d
    *(bytes<0>*)<sym> = t383;

    // 0x180bf3ea7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v4366;

    // 0x180bf3ec1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4404;

    // 0x180bf3ecd: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x180bf3f0e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4500;

    // 0x180bf3f1b: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x180bf3f2b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4076;

    // 0x180bf3f6b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4623;

    // 0x180bf3f78: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x180bf402a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4846;

    // 0x180bf4042: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v4730;

    // 0x180bf4056: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4904;

    // 0x180bf4070: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bf4078: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x180bf40b7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bf40c1: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5031;

    // 0x180bf410a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bf4110: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180bf41cb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5c295f812ce256ed;

    // 0x180bf41d4: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180bf4212: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb4c9ec52ff893bef;

    // 0x180bf421a: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180bf4260: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4666592da8381765;

    // 0x180bf4269: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180bf429b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x7d;
    *(uint8_t*)0x7fff001fed66 = 0x84;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0x3b;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0xa6;
    *(uint8_t*)0x7fff001fed61 = 0xba;
    *(uint64_t*)0x7fff001fed60 = v5629;

    // 0x180bf42e9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v5740;

    // 0x180bf4385: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180bf43a9: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5353;

    // 0x180bf43c1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t405;
    *(uint8_t*)0x7fff001fee0e = t406;
    *(uint8_t*)0x7fff001fee0d = t407;
    *(uint8_t*)0x7fff001fee0c = t408;
    *(uint8_t*)0x7fff001fee0b = t409;
    *(uint8_t*)0x7fff001fee0a = t410;
    *(uint8_t*)0x7fff001fee09 = t411;
    *(uint64_t*)0x7fff001fee08 = v6012;

    // 0x180bf43ee: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x180bf43f5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v6092;

    // 0x180bf449a: and r14d, edi
    *(bytes<0>*)<sym> = t419;

    // 0x180bf44c3: cmp rcx, r15
    *(bytes<0>*)<sym> = t420;

    // 0x180bf44c6: adc esi, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x180bf44cc: cmp rcx, rax
    *(bytes<0>*)<sym> = t422;

    // 0x180bf44cf: sbb esi, r14d
    *(bytes<0>*)<sym> = t423;

    // 0x180bf44f8: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xfe;
    *(uint8_t*)0x7fff001fee06 = 0x1;
    *(uint8_t*)0x7fff001fee05 = 0x51;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0x5c;
    *(uint8_t*)0x7fff001fee02 = 0x1a;
    *(uint8_t*)0x7fff001fee01 = 0xda;
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x180bf4509: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xf4;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0x14;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x69;
    *(uint8_t*)0x7fff001fedf9 = 0x8e;
    *(uint64_t*)0x7fff001fedf8 = v6441;

    // 0x180bf4510: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t424;
    *(uint8_t*)0x7fff001fed76 = t425;
    *(uint8_t*)0x7fff001fed75 = t426;
    *(uint8_t*)0x7fff001fed74 = t427;
    *(uint8_t*)0x7fff001fed73 = t428;
    *(uint8_t*)0x7fff001fed72 = t429;
    *(uint8_t*)0x7fff001fed71 = t430;
    *(uint64_t*)0x7fff001fed70 = v6460;

    // 0x180bf45e4: and edi, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x180bf4609: cmp rax, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x180bf460c: adc r8d, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x180bf4612: cmp rax, r9
    *(bytes<0>*)<sym> = t434;

    // 0x180bf4615: sbb r8d, edi
    *(bytes<0>*)<sym> = t435;

    // 0x180bf46ed: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v7035;

    // 0x180bf46f4: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v7048;

    // 0x180bf46fc: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v7061;

    // 0x180bf4700: mov qword ptr [rcx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t457;
    *(uint8_t*)0x7fff001feebe = t458;
    *(uint8_t*)0x7fff001feebd = t459;
    *(uint8_t*)0x7fff001feebc = t460;
    *(uint8_t*)0x7fff001feebb = t461;
    *(uint8_t*)0x7fff001feeba = t462;
    *(uint8_t*)0x7fff001feeb9 = t463;
    *(uint64_t*)0x7fff001feeb8 = v6564;

    // 0x180bf4704: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t464;
    *(uint8_t*)0x7fff001feec6 = t465;
    *(uint8_t*)0x7fff001feec5 = t466;
    *(uint8_t*)0x7fff001feec4 = t467;
    *(uint8_t*)0x7fff001feec3 = t468;
    *(uint8_t*)0x7fff001feec2 = t469;
    *(uint8_t*)0x7fff001feec1 = t470;
    *(uint64_t*)0x7fff001feec0 = v6873;

    // 0x180bf470b: mov qword ptr [rcx + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t471;
    *(uint8_t*)0x7fff001feee6 = t472;
    *(uint8_t*)0x7fff001feee5 = t473;
    *(uint8_t*)0x7fff001feee4 = t474;
    *(uint8_t*)0x7fff001feee3 = t475;
    *(uint8_t*)0x7fff001feee2 = t476;
    *(uint8_t*)0x7fff001feee1 = t477;
    *(uint64_t*)0x7fff001feee0 = v6967;

    // 0x180bf471b: movzx ecx, r15b
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x180bf472e: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7142;

    // 0x180bf4754: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
    *(uint64_t*)0x7fff001fef60 = v7198;

    // 0x180bf479f: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7278;

    // 0x180bf4887: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t291;

    // 0x180bf488d: and eax, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x180bf488f: mov edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t356;

    // 0x180bf4892: and edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t488;

    // 0x180bf4895: and edx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x180bf4897: or edx, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x180bf48b5: or eax, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x180bf48c8: mov qword ptr [r11 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t492;
    *(uint8_t*)0x7fff001fefbe = t493;
    *(uint8_t*)0x7fff001fefbd = t494;
    *(uint8_t*)0x7fff001fefbc = t495;
    *(uint8_t*)0x7fff001fefbb = t496;
    *(uint8_t*)0x7fff001fefba = t497;
    *(uint8_t*)0x7fff001fefb9 = t498;
    *(uint64_t*)0x7fff001fefb8 = v7309;

    // 0x180bf48cf: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t499;
    *(uint8_t*)0x7fff001fefc6 = t500;
    *(uint8_t*)0x7fff001fefc5 = t501;
    *(uint8_t*)0x7fff001fefc4 = t502;
    *(uint8_t*)0x7fff001fefc3 = t503;
    *(uint8_t*)0x7fff001fefc2 = t504;
    *(uint8_t*)0x7fff001fefc1 = t505;
    *(uint64_t*)0x7fff001fefc0 = v7632;

    // 0x180bf48d6: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t506;
    *(uint8_t*)0x7fff001fefce = t507;
    *(uint8_t*)0x7fff001fefcd = t508;
    *(uint8_t*)0x7fff001fefcc = t509;
    *(uint8_t*)0x7fff001fefcb = t510;
    *(uint8_t*)0x7fff001fefca = t511;
    *(uint8_t*)0x7fff001fefc9 = t512;
    *(uint64_t*)0x7fff001fefc8 = v7640;

    // 0x180bf4981: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t513;
    *(uint8_t*)0x7fff001fefde = t514;
    *(uint8_t*)0x7fff001fefdd = t515;
    *(uint8_t*)0x7fff001fefdc = t516;
    *(uint8_t*)0x7fff001fefdb = t517;
    *(uint8_t*)0x7fff001fefda = t518;
    *(uint8_t*)0x7fff001fefd9 = t519;
    *(uint64_t*)0x7fff001fefd8 = v7835;

    // 0x180bf49a0: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7862;

    // 0x180bf49bf: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7895;

    // 0x1803c12a9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1803c12ae;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t520;

    // 0x1803c12b6: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1803c12bb;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v8166;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v8170;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8180;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v8186;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t542;
    *(uint8_t*)0x7fff001fefd6 = t543;
    *(uint8_t*)0x7fff001fefd5 = t544;
    *(uint8_t*)0x7fff001fefd4 = t545;
    *(uint8_t*)0x7fff001fefd3 = t546;
    *(uint8_t*)0x7fff001fefd2 = t547;
    *(uint8_t*)0x7fff001fefd1 = t548;
    *(uint64_t*)0x7fff001fefd0 = v8144;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8178;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x15abc52baa3951dc: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t549;
    *(uint8_t*)0xb270c4040a4470fe = t549;

    // 0x15abc52baa3951de: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t550;
    *(uint8_t*)0xb270c4040a4470fe = t550;

    // 0x15abc52baa3951e0: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t551;
    *(uint8_t*)0xb270c4040a4470fe = t551;

    // 0x15abc52baa3951e2: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t552;
    *(uint8_t*)0xb270c4040a4470fe = t552;

    // 0x15abc52baa3951e4: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t553;
    *(uint8_t*)0xb270c4040a4470fe = t553;

    // 0x15abc52baa3951e6: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t554;
    *(uint8_t*)0xb270c4040a4470fe = t554;

    // 0x15abc52baa3951e8: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t555;
    *(uint8_t*)0xb270c4040a4470fe = t555;

    // 0x15abc52baa3951ea: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t556;
    *(uint8_t*)0xb270c4040a4470fe = t556;

    // 0x15abc52baa3951ec: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t557;
    *(uint8_t*)0xb270c4040a4470fe = t557;

    // 0x15abc52baa3951ee: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t558;
    *(uint8_t*)0xb270c4040a4470fe = t558;

    // 0x15abc52baa3951f0: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t559;
    *(uint8_t*)0xb270c4040a4470fe = t559;

    // 0x15abc52baa3951f2: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t560;
    *(uint8_t*)0xb270c4040a4470fe = t560;

    // 0x15abc52baa3951f4: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t561;
    *(uint8_t*)0xb270c4040a4470fe = t561;

    // 0x15abc52baa3951f6: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t562;
    *(uint8_t*)0xb270c4040a4470fe = t562;

    // 0x15abc52baa3951f8: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t563;
    *(uint8_t*)0xb270c4040a4470fe = t563;

    // 0x15abc52baa3951fa: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t564;
    *(uint8_t*)0xb270c4040a4470fe = t564;

    // 0x15abc52baa3951fc: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t565;
    *(uint8_t*)0xb270c4040a4470fe = t565;

    // 0x15abc52baa3951fe: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t566;
    *(uint8_t*)0xb270c4040a4470fe = t566;

    // 0x15abc52baa395200: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t567;
    *(uint8_t*)0xb270c4040a4470fe = t567;

    // 0x15abc52baa395202: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t568;
    *(uint8_t*)0xb270c4040a4470fe = t568;

    // 0x15abc52baa395204: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t569;
    *(uint8_t*)0xb270c4040a4470fe = t569;

    // 0x15abc52baa395206: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t570;
    *(uint8_t*)0xb270c4040a4470fe = t570;

    // 0x15abc52baa395208: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t571;
    *(uint8_t*)0xb270c4040a4470fe = t571;

    // 0x15abc52baa39520a: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t572;
    *(uint8_t*)0xb270c4040a4470fe = t572;

    // 0x15abc52baa39520c: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t573;
    *(uint8_t*)0xb270c4040a4470fe = t573;

    // 0x15abc52baa39520e: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t574;
    *(uint8_t*)0xb270c4040a4470fe = t574;

    // 0x15abc52baa395210: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t575;
    *(uint8_t*)0xb270c4040a4470fe = t575;

    // 0x15abc52baa395212: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t576;
    *(uint8_t*)0xb270c4040a4470fe = t576;

    // 0x15abc52baa395214: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t577;
    *(uint8_t*)0xb270c4040a4470fe = t577;

    // 0x15abc52baa395216: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t578;
    *(uint8_t*)0xb270c4040a4470fe = t578;

    // 0x15abc52baa395218: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t579;
    *(uint8_t*)0xb270c4040a4470fe = t579;

    // 0x15abc52baa39521a: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t580;
    *(uint8_t*)0xb270c4040a4470fe = t580;

    // 0x15abc52baa39521c: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t581;
    *(uint8_t*)0xb270c4040a4470fe = t581;

    // 0x15abc52baa39521e: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t582;
    *(uint8_t*)0xb270c4040a4470fe = t582;

    // 0x15abc52baa395220: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t583;
    *(uint8_t*)0xb270c4040a4470fe = t583;

    // 0x15abc52baa395222: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t584;
    *(uint8_t*)0xb270c4040a4470fe = t584;

    // 0x15abc52baa395224: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t585;
    *(uint8_t*)0xb270c4040a4470fe = t585;

    // 0x15abc52baa395226: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t586;
    *(uint8_t*)0xb270c4040a4470fe = t586;

    // 0x15abc52baa395228: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t587;
    *(uint8_t*)0xb270c4040a4470fe = t587;

    // 0x15abc52baa39522a: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t588;
    *(uint8_t*)0xb270c4040a4470fe = t588;

    // 0x15abc52baa39522c: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t589;
    *(uint8_t*)0xb270c4040a4470fe = t589;

    // 0x15abc52baa39522e: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t590;
    *(uint8_t*)0xb270c4040a4470fe = t590;

    // 0x15abc52baa395230: add byte ptr [rax], al
    *(uint8_t*)0xb270c4040a4470fe = t591;
    *(uint8_t*)0xb270c4040a4470fe = t591;
```
