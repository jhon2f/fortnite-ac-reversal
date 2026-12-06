# Devirtualized pseudocode — chain bdll_1803d9938

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9938` |
| seed | `0xf0400678cbbcea7b` |
| insns_emulated | `4000` |
| expected_insns | `3776` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf78b6ba4f057e5da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1333 |
| raw mem_writes | 6691 |
| stmts after lifting | 3173 |
| constant-only writes before fold | 1893 |
| constant-only writes after fold  | 1893 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1144 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4a683c29a622392f
   rdx = 0x9a1d9d8a49bf0094
   r12 = 0x513c22f85a018e8d
   r13 = 0x7a323f321b9af7e4
   rsp = 0x7fff001fef78
   rip = 0xf78b6ba4f057e5dc
```

## CSE common sub-expressions

```
    t1 = (v2848 & v2846)
    t2 = (0x258 + v2844)
    t3 = (v2857 & v2846)
    t4 = (v2866 >> 0x28)
    t5 = zext<?>(v2887)
    t6 = zext<?>(v2892)
    t7 = (v2893 << 0x28)
    t8 = (v2859 - v2908)
    t9 = (v2910 + v2901)
   t10 = (v3461 - v3343)
   t11 = (0x150 + v2868)
   t12 = (v3518 & v3520)
   t13 = zext<?>(v3563)
   t14 = zext<?>(v3566)
   t15 = (v3567 << 0x28)
   t16 = (v3575 | v3522)
   t17 = (v3343 + v2908)
   t18 = (v3591 - v2908)
   t19 = (0x110 + v3505)
   t20 = (v3601 & v3520)
   t21 = zext<?>(v3618)
   t22 = zext<?>(v3621)
   t23 = (v3622 << 0x28)
   t24 = (v3825 | v3603)
   t25 = (v3832 - v3582)
   t26 = (v3858 & v3520)
   t27 = (v3745 >> 0x28)
   t28 = (v3899 & v3520)
   t29 = zext<?>(v3936)
   t30 = zext<?>(v3939)
   t31 = zext<?>(v3956)
   t32 = (v3965 << 0x28)
   t33 = (v3973 | v3921)
   t34 = (v3989 ^ v3987)
   t35 = (v3991 * v3987)
   t36 = (v4002 >> 0x3c)
   t37 = (v4011 >> 0x20)
   t38 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t39 = (v4020 ^ v3998)
   t40 = (v4036 ^ v4034)
   t41 = (v4038 * v4034)
   t42 = (v4049 >> 0x3c)
   t43 = (v4058 >> 0x20)
   t44 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t45 = (v4027 * v3987)
   t46 = (v4067 ^ v4045)
   t47 = (v4078 * v4034)
   t48 = (v4074 ^ v4085)
   t49 = (v4096 ^ v4089)
   t50 = concat(0x0, ((v4110 == 0) ? 0x1 : 0x0))
   t51 = (v4127 ^ v4125)
   t52 = (v4129 * v4125)
   t53 = (v4140 >> 0x3c)
   t54 = (v4149 >> 0x20)
   t55 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t56 = (v4158 ^ v4136)
   t57 = (v4165 * v4125)
   t58 = (v4172 ^ v4085)
   t59 = (v4194 ^ v4176)
   t60 = concat(0x0, ((v4208 == 0) ? 0x1 : 0x0))
   t61 = (v4203 | v4105)
   t62 = concat(0x0, ((v4235 == 1) ? 0x1 : 0x0))
   t63 = (v4241 ^ v4239)
   t64 = (v4243 * v4239)
   t65 = (v4254 >> 0x3c)
   t66 = (v4263 >> 0x20)
   t67 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
   t68 = (v4272 ^ v4250)
   t69 = (v4279 * v4239)
   t70 = (v4286 ^ v4085)
   t71 = concat(0x0, ((v4312 == 0) ? 0x1 : 0x0))
   t72 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4331)
   t74 = (v3839 * v4332)
   t75 = (v4339 + v3593)
   t76 = (v4368 - v4364)
   t77 = (v4364 + v4378)
   t78 = (0x10 + v4405)
   t79 = (v4407 & v4409)
   t80 = zext<?>(v4426)
   t81 = zext<?>(v4429)
   t82 = (v4430 << 0x28)
   t83 = (v4438 | v4411)
   t84 = (v4378 - v4445)
   t85 = (v4452 * v4489)
   t86 = (v4513 - v4445)
   t87 = (v4515 - v4496)
   t88 = (v4548 + v4546)
   t89 = (v4550 & v4409)
   t90 = zext<?>(v4569)
   t91 = zext<?>(v4572)
   t92 = (v4573 << 0x28)
   t93 = (v4581 | v4552)
   t94 = (v4608 - v4588)
   t95 = (v4610 * v4489)
   t96 = (v4622 - v4588)
   t97 = (v4624 - v4618)
   t98 = (v4618 + v4588)
   t99 = (v4674 - v4405)
  t100 = (v4676 * v4489)
  t101 = (v4688 - v4405)
  t102 = (v4690 - v4684)
  t103 = (v4684 + v4405)
  t104 = (0x250 + v4548)
  t105 = (v4740 & v4742)
  t106 = zext<?>(v4759)
  t107 = zext<?>(v4762)
  t108 = (v4763 << 0x28)
  t109 = (v4771 | v4744)
  t110 = (v4606 - v4778)
  t111 = (v4796 * v4489)
  t112 = (v4511 - v4778)
  t113 = (v4819 - v4804)
  t114 = (0x18 + v4405)
  t115 = (v4850 & v4742)
  t116 = zext<?>(v4867)
  t117 = (v4868 << 0x28)
  t118 = (v4876 | v4852)
  t119 = (v5648 + v4445)
  t120 = (v3980 ^ v6207)
  t121 = (v6209 * v6207)
  t122 = (v6220 >> 0x3c)
  t123 = (v6229 >> 0x20)
  t124 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t125 = (v6238 ^ v6216)
  t126 = (v6245 * v6207)
  t127 = (v6252 ^ v4085)
  t128 = (v6362 + v6335)
  t129 = (v6418 + v6410)
  t130 = zext<?>(v6550)
  t131 = (v6420 * v6551)
  t132 = (v6478 + v6569)
  t133 = (v6592 - v6584)
  t134 = (v6936 - v6569)
  t135 = (v6960 + v6952)
  t136 = (v6584 + v3630)
  t137 = (v6986 + v6978)
  t138 = (v7055 + v7053)
  t139 = concat(extract<63:8>(v7057), 0x0)
  t140 = (v7128 * v7121)
  t141 = (v7134 + v7130)
  t142 = (v7136 * v3643)
  t143 = (v7161 + v7168)
  t144 = (v7178 - v7170)
  t145 = (v7180 + v7188)
  t146 = (v7242 - v7170)
  t147 = (v7244 - v7238)
  t148 = (v7252 + v7188)
  t149 = (v7190 - v7238)
  t150 = (v7238 + v7170)
  t151 = (v7260 * v7099)
  t152 = (v7268 - v7284)
  t153 = (v7276 + v7284)
  t154 = (v7304 + v7296)
  t155 = (0x248 + v7168)
  t156 = (v7337 & v7339)
  t157 = zext<?>(v7358)
  t158 = (v7359 << 0x28)
  t159 = (v7367 | v7341)
  t160 = (v7385 | v7387)
  t161 = zext<?>(v7396)
  t162 = (v7415 | v7389)
  t163 = (v7429 - v7381)
  t164 = (v7422 * v7431)
  t165 = (v7439 + v7381)
  t166 = (v7453 - v7451)
  t167 = (v7502 - v7465)
  t168 = (v7455 - v7465)
  t169 = (v7465 + v7451)
  t170 = (v7510 * v6551)
  t171 = (v7526 + v7534)
  t172 = (v7518 - v7534)
  t173 = concat(0x0, (((v4208 == 0) ? 0x1 : 0x0) | ((v4312 == 0) ? 0x1 : 0x0)))
  t174 = zext<?>(v7585)
  t175 = zext<?>(v7588)
  t176 = zext<?>(v7596)
  t177 = (v7611 - v7613)
  t178 = (v7604 * v7615)
  t179 = (v7623 + v7613)
  t180 = zext<?>(v7827)
  t181 = (v8040 + v2868)
  t182 = (v8042 + v8054)
  t183 = zext<?>(v8090)
  t184 = concat(extract<63:8>(v8091), (extract<7:0>(v8061) - 0x16))
  t185 = concat(extract<63:8>(v8091), ((extract<7:0>(v8061) - 0x16) + 0x3e))
  t186 = concat(extract<63:16>(v8091), 0x0)
  t187 = zext<?>(v8113)
  t188 = concat(extract<63:8>(v8114), 0x16)
  t189 = concat(extract<63:8>(v8114), 0xea)
  t190 = zext<?>(v8167)
  t191 = concat(extract<63:16>(v8168), 0x0)
  t192 = zext<?>(v8527)
  t193 = zext<?>(v8530)
  t194 = zext<?>(v8538)
  t195 = zext<?>(v8547)
  t196 = (v8061 >> 0x20)
  t197 = zext<?>(v8827)
  t198 = zext<?>(v8836)
  t199 = (v9873 * v6551)
  t200 = (v9863 - v9881)
  t201 = (v9893 + v9885)
  t202 = (v9913 + v9907)
  t203 = (v9949 + v9881)
  t204 = (v9957 + v8218)
  t205 = (v9981 + v9973)
  t206 = (v10041 * v10211)
  t207 = (v10217 >> 0x20)
  t208 = (v10226 >> 0x3c)
  t209 = (v10219 >> (zext<64>(extract<7:0>(v10228)) & 0x3f))
  t210 = (v10235 ^ v10213)
  t211 = (v10244 * v10211)
  t212 = (v10251 ^ v10207)
  t213 = (v10284 * v10255)
  t214 = (v10290 ^ v10286)
  t215 = extract<63:0>(bvsdiv(0x0, sext<?>(v10292)))
  t216 = extract<63:0>(bvsmod(0x0, sext<?>(v10292)))
  t217 = (v10307 * v10255)
  t218 = (v10313 ^ v10309)
  t219 = (v10338 >> (zext<64>(extract<7:0>(v10315)) & 0x3f))
  t220 = (v10305 + v10315)
  t221 = (v10355 * v10255)
  t222 = (v10361 ^ v10357)
  t223 = (v10370 - v10340)
  t224 = (v10340 + v10335)
  t225 = (((v10390 | v10394) == 1) ? v10347 : v10380)
  t226 = (((~(v10411) & ~(v10415)) == 1) ? v10363 : v10407)
  t227 = (v10430 * v10292)
  t228 = (v10436 * v10255)
  t229 = (v10442 ^ v10207)
  t230 = (v10444 ^ v10438)
  t231 = (v10458 * v10255)
  t232 = (v10464 - v10460)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2247)
  t290 = extract<55:48>(v2247)
  t291 = extract<47:40>(v2247)
  t292 = extract<39:32>(v2247)
  t293 = extract<31:24>(v2247)
  t294 = extract<23:16>(v2247)
  t295 = extract<15:8>(v2247)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = (v2859 - v2850)
  t318 = extract<31:0>(v2870)
  t319 = (v2887 + zext<?>(v2879))
  t320 = extract<63:56>(v2868)
  t321 = extract<55:48>(v2868)
  t322 = extract<47:40>(v2868)
  t323 = extract<39:32>(v2868)
  t324 = extract<31:24>(v2868)
  t325 = extract<23:16>(v2868)
  t326 = extract<15:8>(v2868)
  t327 = extract<63:56>(v2885)
  t328 = extract<55:48>(v2885)
  t329 = extract<47:40>(v2885)
  t330 = extract<39:32>(v2885)
  t331 = extract<31:24>(v2885)
  t332 = extract<23:16>(v2885)
  t333 = extract<15:8>(v2885)
  t334 = (v3522 - v2885)
  t335 = extract<63:56>(v2890)
  t336 = extract<55:48>(v2890)
  t337 = extract<47:40>(v2890)
  t338 = extract<39:32>(v2890)
  t339 = extract<31:24>(v2890)
  t340 = extract<23:16>(v2890)
  t341 = extract<15:8>(v2890)
  t342 = extract<31:0>(v3550)
  t343 = (v3563 + zext<?>(v3544))
  t344 = (v3603 - v3529)
  t345 = (v3618 + zext<?>(v3612))
  t346 = extract<63:56>(v3643)
  t347 = extract<55:48>(v3643)
  t348 = extract<47:40>(v3643)
  t349 = extract<39:32>(v3643)
  t350 = extract<31:24>(v3643)
  t351 = extract<23:16>(v3643)
  t352 = extract<15:8>(v3643)
  t353 = extract<63:56>(v3680)
  t354 = extract<55:48>(v3680)
  t355 = extract<47:40>(v3680)
  t356 = extract<39:32>(v3680)
  t357 = extract<31:24>(v3680)
  t358 = extract<23:16>(v3680)
  t359 = extract<15:8>(v3680)
  t360 = extract<63:56>(v3706)
  t361 = extract<55:48>(v3706)
  t362 = extract<47:40>(v3706)
  t363 = extract<39:32>(v3706)
  t364 = extract<31:24>(v3706)
  t365 = extract<23:16>(v3706)
  t366 = extract<15:8>(v3706)
  t367 = extract<63:56>(v3719)
  t368 = extract<55:48>(v3719)
  t369 = extract<47:40>(v3719)
  t370 = extract<39:32>(v3719)
  t371 = extract<31:24>(v3719)
  t372 = extract<23:16>(v3719)
  t373 = extract<15:8>(v3719)
  t374 = extract<63:56>(v3732)
  t375 = extract<55:48>(v3732)
  t376 = extract<47:40>(v3732)
  t377 = extract<39:32>(v3732)
  t378 = extract<31:24>(v3732)
  t379 = extract<23:16>(v3732)
  t380 = extract<15:8>(v3732)
  t381 = extract<63:56>(v3745)
  t382 = extract<55:48>(v3745)
  t383 = extract<47:40>(v3745)
  t384 = extract<39:32>(v3745)
  t385 = extract<31:24>(v3745)
  t386 = extract<23:16>(v3745)
  t387 = extract<15:8>(v3745)
  t388 = extract<63:56>(v3860)
  t389 = extract<55:48>(v3860)
  t390 = extract<47:40>(v3860)
  t391 = extract<39:32>(v3860)
  t392 = extract<31:24>(v3860)
  t393 = extract<23:16>(v3860)
  t394 = extract<15:8>(v3860)
  t395 = (v3921 - v3867)
  t396 = extract<31:0>(v3907)
  t397 = (v3936 + zext<?>(v3930))
  t398 = ((v3939 + 0xffffffff) + 0x1)
  t399 = extract<63:56>(v4085)
  t400 = extract<55:48>(v4085)
  t401 = extract<47:40>(v4085)
  t402 = extract<39:32>(v4085)
  t403 = extract<31:24>(v4085)
  t404 = extract<23:16>(v4085)
  t405 = extract<15:8>(v4085)
  t406 = (v4290 - v4297)
  t407 = (extract<31:0>(v4329) & extract<31:0>(v4237))
  t408 = extract<63:56>(v4332)
  t409 = extract<55:48>(v4332)
  t410 = extract<47:40>(v4332)
  t411 = extract<39:32>(v4332)
  t412 = extract<31:24>(v4331)
  t413 = extract<23:16>(v4331)
  t414 = extract<15:8>(v4331)
  t415 = (v4411 - 0x10)
  t416 = (v4426 + zext<?>(v4420))
  t417 = extract<63:56>(v4496)
  t418 = extract<55:48>(v4496)
  t419 = extract<47:40>(v4496)
  t420 = extract<39:32>(v4496)
  t421 = extract<31:24>(v4496)
  t422 = extract<23:16>(v4496)
  t423 = extract<15:8>(v4496)
  t424 = (v4552 - v4546)
  t425 = extract<31:0>(v4567)
  t426 = (v4569 + zext<?>(v4561))
  t427 = extract<63:56>(v4588)
  t428 = extract<55:48>(v4588)
  t429 = extract<47:40>(v4588)
  t430 = extract<39:32>(v4588)
  t431 = extract<31:24>(v4588)
  t432 = extract<23:16>(v4588)
  t433 = extract<15:8>(v4588)
  t434 = extract<63:56>(v4640)
  t435 = extract<55:48>(v4640)
  t436 = extract<47:40>(v4640)
  t437 = extract<39:32>(v4640)
  t438 = extract<31:24>(v4640)
  t439 = extract<23:16>(v4640)
  t440 = extract<15:8>(v4640)
  t441 = extract<63:56>(v4706)
  t442 = extract<55:48>(v4706)
  t443 = extract<47:40>(v4706)
  t444 = extract<39:32>(v4706)
  t445 = extract<31:24>(v4706)
  t446 = extract<23:16>(v4706)
  t447 = extract<15:8>(v4706)
  t448 = (v4744 - v2885)
  t449 = (v4759 + zext<?>(v4753))
  t450 = extract<63:56>(v4778)
  t451 = extract<55:48>(v4778)
  t452 = extract<47:40>(v4778)
  t453 = extract<39:32>(v4778)
  t454 = extract<31:24>(v4778)
  t455 = extract<23:16>(v4778)
  t456 = extract<15:8>(v4778)
  t457 = extract<63:56>(v4804)
  t458 = extract<55:48>(v4804)
  t459 = extract<47:40>(v4804)
  t460 = extract<39:32>(v4804)
  t461 = extract<31:24>(v4804)
  t462 = extract<23:16>(v4804)
  t463 = extract<15:8>(v4804)
  t464 = (v4852 - v3860)
  t465 = (extract<31:0>(v3907) + zext<?>(v4861))
  t466 = extract<63:56>(v4883)
  t467 = extract<55:48>(v4883)
  t468 = extract<47:40>(v4883)
  t469 = extract<39:32>(v4883)
  t470 = extract<31:24>(v4883)
  t471 = extract<23:16>(v4883)
  t472 = extract<15:8>(v4883)
  t473 = extract<63:56>(v5650)
  t474 = extract<55:48>(v5650)
  t475 = extract<47:40>(v5650)
  t476 = extract<39:32>(v5650)
  t477 = extract<31:24>(v5650)
  t478 = extract<23:16>(v5650)
  t479 = extract<15:8>(v5650)
  t480 = (0x1 & v4331)
  t481 = extract<63:56>(v6551)
  t482 = extract<55:48>(v6551)
  t483 = extract<47:40>(v6551)
  t484 = extract<39:32>(v6551)
  t485 = extract<31:24>(v6550)
  t486 = extract<23:16>(v6550)
  t487 = extract<15:8>(v6550)
  t488 = extract<63:56>(v7011)
  t489 = extract<55:48>(v7011)
  t490 = extract<47:40>(v7011)
  t491 = extract<39:32>(v7011)
  t492 = extract<31:24>(v7011)
  t493 = extract<23:16>(v7011)
  t494 = extract<15:8>(v7011)
  t495 = extract<63:56>(v7057)
  t496 = extract<55:48>(v7057)
  t497 = extract<47:40>(v7057)
  t498 = extract<39:32>(v7057)
  t499 = extract<31:24>(v7057)
  t500 = extract<23:16>(v7057)
  t501 = extract<15:8>(v7057)
  t502 = extract<63:56>(v7103)
  t503 = extract<55:48>(v7103)
  t504 = extract<47:40>(v7103)
  t505 = extract<39:32>(v7103)
  t506 = extract<63:56>(v7144)
  t507 = extract<55:48>(v7144)
  t508 = extract<47:40>(v7144)
  t509 = extract<39:32>(v7144)
  t510 = extract<31:24>(v7144)
  t511 = extract<23:16>(v7144)
  t512 = extract<15:8>(v7144)
  t513 = extract<63:56>(v7318)
  t514 = extract<55:48>(v7318)
  t515 = extract<47:40>(v7318)
  t516 = extract<39:32>(v7318)
  t517 = extract<31:24>(v7318)
  t518 = extract<23:16>(v7318)
  t519 = extract<15:8>(v7318)
  t520 = (v7341 - v2885)
  t521 = (extract<31:0>(v7356) + zext<?>(v7350))
  t522 = extract<31:0>(v7383)
  t523 = extract<63:56>(v7558)
  t524 = extract<55:48>(v7558)
  t525 = extract<47:40>(v7558)
  t526 = extract<39:32>(v7558)
  t527 = extract<31:24>(v7558)
  t528 = extract<23:16>(v7558)
  t529 = extract<15:8>(v7558)
  t530 = (((v4208 == 0) ? 0x1 : 0x0) | ((v4312 == 0) ? 0x1 : 0x0))
  t531 = zext<?>(v7584)
  t532 = (v7396 | v7585)
  t533 = (0x1 & v7588)
  t534 = extract<63:56>(v7627)
  t535 = extract<55:48>(v7627)
  t536 = extract<47:40>(v7627)
  t537 = extract<39:32>(v7627)
  t538 = extract<31:24>(v7627)
  t539 = extract<23:16>(v7627)
  t540 = extract<15:8>(v7627)
  t541 = (v4331 & 0x1)
  t542 = extract<63:56>(v7892)
  t543 = extract<55:48>(v7892)
  t544 = extract<47:40>(v7892)
  t545 = extract<39:32>(v7892)
  t546 = extract<31:24>(v7892)
  t547 = extract<23:16>(v7892)
  t548 = extract<15:8>(v7892)
  t549 = extract<31:0>(v8061)
  t550 = extract<31:0>(v8109)
  t551 = extract<31:0>(v8159)
  t552 = extract<63:56>(v8218)
  t553 = extract<55:48>(v8218)
  t554 = extract<47:40>(v8218)
  t555 = extract<39:32>(v8218)
  t556 = extract<31:24>(v8218)
  t557 = extract<23:16>(v8218)
  t558 = extract<15:8>(v8218)
  t559 = extract<63:56>(v8231)
  t560 = extract<55:48>(v8231)
  t561 = extract<47:40>(v8231)
  t562 = extract<39:32>(v8231)
  t563 = extract<31:24>(v8231)
  t564 = extract<23:16>(v8231)
  t565 = extract<15:8>(v8231)
  t566 = extract<63:56>(v8244)
  t567 = extract<55:48>(v8244)
  t568 = extract<47:40>(v8244)
  t569 = extract<39:32>(v8244)
  t570 = extract<31:24>(v8244)
  t571 = extract<23:16>(v8244)
  t572 = extract<15:8>(v8244)
  t573 = extract<63:56>(v7443)
  t574 = extract<55:48>(v7443)
  t575 = extract<47:40>(v7443)
  t576 = extract<39:32>(v7443)
  t577 = extract<31:24>(v7443)
  t578 = extract<23:16>(v7443)
  t579 = extract<15:8>(v7443)
  t580 = extract<63:56>(v8268)
  t581 = extract<55:48>(v8268)
  t582 = extract<47:40>(v8268)
  t583 = extract<39:32>(v8268)
  t584 = extract<31:24>(v8268)
  t585 = extract<23:16>(v8268)
  t586 = extract<15:8>(v8268)
  t587 = extract<63:56>(v8281)
  t588 = extract<55:48>(v8281)
  t589 = extract<47:40>(v8281)
  t590 = extract<39:32>(v8281)
  t591 = extract<31:24>(v8281)
  t592 = extract<23:16>(v8281)
  t593 = extract<15:8>(v8281)
  t594 = (v8527 >> 0x8)
  t595 = (v8530 - 0xff9f5964)
  t596 = (v8538 + 0x424f0d)
  t597 = (extract<31:0>(v8820) - 0x752b296e)
  t598 = (v8827 + 0x5b0da1df)
  t599 = extract<63:56>(v10047)
  t600 = extract<55:48>(v10047)
  t601 = extract<47:40>(v10047)
  t602 = extract<39:32>(v10047)
  t603 = extract<31:24>(v10047)
  t604 = extract<23:16>(v10047)
  t605 = extract<15:8>(v10047)
  t606 = extract<63:56>(v10051)
  t607 = extract<55:48>(v10051)
  t608 = extract<47:40>(v10051)
  t609 = extract<39:32>(v10051)
  t610 = extract<31:24>(v10051)
  t611 = extract<23:16>(v10051)
  t612 = extract<15:8>(v10051)
  t613 = extract<63:56>(v10071)
  t614 = extract<55:48>(v10071)
  t615 = extract<47:40>(v10071)
  t616 = extract<39:32>(v10071)
  t617 = extract<31:24>(v10071)
  t618 = extract<23:16>(v10071)
  t619 = extract<15:8>(v10071)
  t620 = extract<63:56>(v10067)
  t621 = extract<55:48>(v10067)
  t622 = extract<47:40>(v10067)
  t623 = extract<39:32>(v10067)
  t624 = extract<31:24>(v10067)
  t625 = extract<23:16>(v10067)
  t626 = extract<15:8>(v10067)
  t627 = extract<63:56>(v10025)
  t628 = extract<55:48>(v10025)
  t629 = extract<47:40>(v10025)
  t630 = extract<39:32>(v10025)
  t631 = extract<31:24>(v10025)
  t632 = extract<23:16>(v10025)
  t633 = extract<15:8>(v10025)
  t634 = extract<63:56>(v10081)
  t635 = extract<55:48>(v10081)
  t636 = extract<47:40>(v10081)
  t637 = extract<39:32>(v10081)
  t638 = extract<31:24>(v10081)
  t639 = extract<23:16>(v10081)
  t640 = extract<15:8>(v10081)
  t641 = extract<63:56>(v10059)
  t642 = extract<55:48>(v10059)
  t643 = extract<47:40>(v10059)
  t644 = extract<39:32>(v10059)
  t645 = extract<31:24>(v10059)
  t646 = extract<23:16>(v10059)
  t647 = extract<15:8>(v10059)
  t648 = (v10380 - v10347)
  t649 = extract<63:56>(v10347)
  t650 = extract<55:48>(v10347)
  t651 = extract<47:40>(v10347)
  t652 = extract<39:32>(v10347)
  t653 = extract<31:24>(v10347)
  t654 = extract<23:16>(v10347)
  t655 = extract<15:8>(v10347)
  t656 = (v10335 - v10372)
  t657 = extract<63:56>(v10031)
  t658 = extract<55:48>(v10031)
  t659 = extract<47:40>(v10031)
  t660 = extract<39:32>(v10031)
  t661 = extract<31:24>(v10031)
  t662 = extract<23:16>(v10031)
  t663 = extract<15:8>(v10031)
  t664 = extract<7:0>(v10460)
  t665 = (0x2 * extract<7:0>(v10460))
  t666 = (0x3 * extract<7:0>(v10460))
  t667 = (0x4 * extract<7:0>(v10460))
  t668 = (0x5 * extract<7:0>(v10460))
  t669 = (0x6 * extract<7:0>(v10460))
  t670 = (0x7 * extract<7:0>(v10460))
  t671 = (0x8 * extract<7:0>(v10460))
  t672 = (0x9 * extract<7:0>(v10460))
  t673 = (0xa * extract<7:0>(v10460))
  t674 = (0xb * extract<7:0>(v10460))
  t675 = (0xc * extract<7:0>(v10460))
  t676 = (0xd * extract<7:0>(v10460))
  t677 = (0xe * extract<7:0>(v10460))
  t678 = (0xf * extract<7:0>(v10460))
  t679 = (0x10 * extract<7:0>(v10460))
  t680 = (0x11 * extract<7:0>(v10460))
  t681 = (0x12 * extract<7:0>(v10460))
  t682 = (0x13 * extract<7:0>(v10460))
  t683 = (0x14 * extract<7:0>(v10460))
  t684 = (0x15 * extract<7:0>(v10460))
  t685 = (0x16 * extract<7:0>(v10460))
  t686 = (0x17 * extract<7:0>(v10460))
  t687 = (0x18 * extract<7:0>(v10460))
  t688 = (0x19 * extract<7:0>(v10460))
  t689 = (0x1a * extract<7:0>(v10460))
  t690 = (0x1b * extract<7:0>(v10460))
  t691 = (0x1c * extract<7:0>(v10460))
  t692 = (0x1d * extract<7:0>(v10460))
  t693 = (0x1e * extract<7:0>(v10460))
  t694 = (0x1f * extract<7:0>(v10460))
  t695 = (0x20 * extract<7:0>(v10460))
  t696 = (0x21 * extract<7:0>(v10460))
  t697 = (0x22 * extract<7:0>(v10460))
  t698 = (0x23 * extract<7:0>(v10460))
  t699 = (0x24 * extract<7:0>(v10460))
  t700 = (0x25 * extract<7:0>(v10460))
  t701 = (0x26 * extract<7:0>(v10460))
  t702 = (0x27 * extract<7:0>(v10460))
  t703 = (0x28 * extract<7:0>(v10460))
  t704 = (0x29 * extract<7:0>(v10460))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c76c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eba962: mov rbp, rsp
    rbp = v2809;

    // 0x180eba96c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180eba978: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180eba98a: mov rdi, rcx
    rdi = v2844;

    // 0x180eba98d: and rdi, rdx
    rdi = t1;

    // 0x180eba990: lea rax, [rcx + 0x258]
    rax = t2;

    // 0x180eba997: and rax, rdx
    rax = t3;

    // 0x180eba99a: mov r9, rcx
    r9 = v2844;

    // 0x180eba99d: mov r8, rcx
    r8 = v2844;

    // 0x180eba9a0: shr r9, 0x28
    r9 = t4;

    // 0x180eba9a7: mov r11, rdi
    r11 = v2850;

    // 0x180eba9aa: mov edx, r9d
    rdx = t5;

    // 0x180eba9ad: mov r10, r9
    r10 = v2870;

    // 0x180eba9b0: adc edx, 0
    rdx = t6;

    // 0x180eba9b3: shl rdx, 0x28
    rdx = t7;

    // 0x180eba9be: sub rax, r13
    rax = t8;

    // 0x180eba9cf: mov rdi, rcx
    rdi = v2918;

    // 0x180eba9d2: mov rbx, rcx
    rbx = v2918;

    // 0x180eba9d5: xor rdi, rsi
    rdi = v2920;

    // 0x180eba9dc: mov rcx, rdi
    rcx = v2933;

    // 0x180eba9e3: mov r9, rdi
    r9 = v2933;

    // 0x180eba9ed: add rax, rdx
    rax = t9;

    // 0x180ebaa01: mov rsi, rbx
    rsi = v2924;

    // 0x180ebaa04: mov r14, rbx
    r14 = v2924;

    // 0x180ebaa07: xor rsi, rdx
    rsi = v2981;

    // 0x180ebaa0e: mov rcx, rsi
    rcx = v2994;

    // 0x180ebaa15: mov rdi, rsi
    rdi = v2994;

    // 0x180ebaa54: mov rsi, r14
    rsi = v2985;

    // 0x180ebaa57: mov r15, r14
    r15 = v2985;

    // 0x180ebaa5e: xor rsi, rdx
    rsi = v3089;

    // 0x180ebaa65: mov rcx, rsi
    rcx = v3113;

    // 0x180ebaa6c: mov rdi, rsi
    rdi = v3113;

    // 0x180ebaa80: mov r14, r9
    r14 = v2977;

    // 0x180ebaab6: mov rsi, r15
    rsi = v3093;

    // 0x180ebaab9: xor rsi, rdx
    rsi = v3221;

    // 0x180ebaac0: mov rcx, rsi
    rcx = v3232;

    // 0x180ebaac7: mov rdi, rsi
    rdi = v3232;

    // 0x180ebab12: imul rax, r14
    rax = v2962;

    // 0x180ebab1a: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x180ebab81: sub rcx, rax
    rcx = t10;

    // 0x180ebab92: mov r9, r8
    r9 = v2868;

    // 0x180ebab99: lea rdx, [r8 + 0x150]
    rdx = t11;

    // 0x180ebabaa: and rdx, rsi
    rdx = t12;

    // 0x180ebabad: mov rbx, r11
    rbx = v2885;

    // 0x180ebabba: mov r11, r10
    r11 = v2890;

    // 0x180ebabc4: mov edi, r11d
    rdi = t13;

    // 0x180ebabc7: adc edi, 0
    rdi = t14;

    // 0x180ebabca: shl rdi, 0x28
    rdi = t15;

    // 0x180ebabce: or rdi, rdx
    rdi = t16;

    // 0x180ebabd1: lea r8, [rax + r13]
    r8 = t17;

    // 0x180ebabd5: mov rax, rdi
    rax = v3582;

    // 0x180ebabd8: sub rax, r13
    rax = t18;

    // 0x180ebabdb: lea r10, [r9 + 0x110]
    r10 = t19;

    // 0x180ebabe2: and r10, rsi
    r10 = t20;

    // 0x180ebabe8: mov r13d, r11d
    r13 = t21;

    // 0x180ebabeb: adc r13d, 0
    r13 = t22;

    // 0x180ebabef: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ebabfa: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ebac0d: mov rdx, qword ptr [r12 + 0x10]
    rdx = v2109;

    // 0x180ebac19: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ebac25: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180ebac31: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ebac3d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ebac49: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ebac58: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180ebac7e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180ebac8d: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x180ebac9c: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2755;

    // 0x180ebacb6: shl r13, 0x28
    r13 = t23;

    // 0x180ebacba: or r13, r10
    r13 = t24;

    // 0x180ebacbd: sub r13, rdi
    r13 = t25;

    // 0x180ebacc7: mov rcx, r15
    rcx = v3745;

    // 0x180ebacca: and rcx, rsi
    rcx = t26;

    // 0x180ebaccd: mov rbx, rcx
    rbx = v3860;

    // 0x180ebacd4: mov rcx, r8
    rcx = v3812;

    // 0x180ebacdd: mov rdi, r15
    rdi = v3745;

    // 0x180ebace0: sub rdi, r8
    rdi = v3897;

    // 0x180ebace3: shr r15, 0x28
    r15 = t27;

    // 0x180ebaceb: and rdi, rsi
    rdi = t28;

    // 0x180ebacf1: mov ebx, r15d
    rbx = t29;

    // 0x180ebacf4: adc ebx, 0
    rbx = t30;

    // 0x180ebacfb: adc ebx, -1
    rbx = t31;

    // 0x180ebacfe: sub ebx, r8d
    rbx = t31;

    // 0x180ebad01: shl rbx, 0x28
    rbx = t32;

    // 0x180ebad05: or rbx, rdi
    rbx = t33;

    // 0x180ebad12: mov r10, rbx
    r10 = v3980;

    // 0x180ebad15: xor r10, r8
    r10 = t34;

    // 0x180ebad18: imul r10, r8
    r10 = t35;

    // 0x180ebad1c: mov rcx, r10
    rcx = v3998;

    // 0x180ebad1f: shr rcx, 0x3c
    rcx = t36;

    // 0x180ebad23: mov rdi, r10
    rdi = v3998;

    // 0x180ebad26: shr rdi, 0x20
    rdi = t37;

    // 0x180ebad2a: shr rdi, cl
    rdi = t38;

    // 0x180ebad2d: xor rdi, r10
    rdi = t39;

    // 0x180ebad3a: mov r11, rbx
    r11 = v3980;

    // 0x180ebad3d: xor r11, r10
    r11 = t40;

    // 0x180ebad40: imul r11, r10
    r11 = t41;

    // 0x180ebad44: mov rcx, r11
    rcx = v4045;

    // 0x180ebad47: shr rcx, 0x3c
    rcx = t42;

    // 0x180ebad4b: mov r12, r11
    r12 = v4045;

    // 0x180ebad4e: shr r12, 0x20
    r12 = t43;

    // 0x180ebad52: shr r12, cl
    r12 = t44;

    // 0x180ebad55: imul rdi, r8
    rdi = t45;

    // 0x180ebad59: xor r12, r11
    r12 = t46;

    // 0x180ebad5c: imul r12, r10
    r12 = t47;

    // 0x180ebad60: xor rdi, r12
    rdi = t48;

    // 0x180ebad6f: xor r8, rdi
    r8 = t49;

    // 0x180ebad72: setne cl
    rcx = t50;

    // 0x180ebad86: mov r10, rbx
    r10 = v3980;

    // 0x180ebad89: xor r10, rdi
    r10 = t51;

    // 0x180ebad8c: imul r10, rdi
    r10 = t52;

    // 0x180ebad90: mov rcx, r10
    rcx = v4136;

    // 0x180ebad93: shr rcx, 0x3c
    rcx = t53;

    // 0x180ebad97: mov r11, r10
    r11 = v4136;

    // 0x180ebad9a: shr r11, 0x20
    r11 = t54;

    // 0x180ebad9e: shr r11, cl
    r11 = t55;

    // 0x180ebada1: xor r11, r10
    r11 = t56;

    // 0x180ebada4: imul r11, rdi
    r11 = t57;

    // 0x180ebada8: xor r11, r12
    r11 = t58;

    // 0x180ebadbb: xor rcx, r11
    rcx = t59;

    // 0x180ebadbe: setne dil
    rdi = t60;

    // 0x180ebadcb: or rcx, r8
    rcx = t61;

    // 0x180ebadce: sete dil
    rdi = t62;

    // 0x180ebaddc: mov r10, rbx
    r10 = v3980;

    // 0x180ebaddf: xor r10, r8
    r10 = t63;

    // 0x180ebade2: imul r10, r8
    r10 = t64;

    // 0x180ebade6: mov rcx, r10
    rcx = v4250;

    // 0x180ebade9: shr rcx, 0x3c
    rcx = t65;

    // 0x180ebaded: mov r11, r10
    r11 = v4250;

    // 0x180ebadf0: shr r11, 0x20
    r11 = t66;

    // 0x180ebadf4: shr r11, cl
    r11 = t67;

    // 0x180ebadf7: xor r11, r10
    r11 = t68;

    // 0x180ebadfa: imul r11, r8
    r11 = t69;

    // 0x180ebadfe: xor r11, r12
    r11 = t70;

    // 0x180ebae11: setne r8b
    r8 = t71;

    // 0x180ebae21: sete cl
    rcx = t72;

    // 0x180ebae24: and ecx, edi
    rcx = t73;

    // 0x180ebae26: imul r13, rcx
    r13 = t74;

    // 0x180ebae2a: mov rdi, rcx
    rdi = v4332;

    // 0x180ebae34: add r13, rax
    r13 = t75;

    // 0x180ebae37: imul r13, r14
    r13 = v4356;

    // 0x180ebae3b: mov rax, qword ptr [rbp - 0x10]
    rax = v3461;

    // 0x180ebae3f: sub rax, r13
    rax = t76;

    // 0x180ebae49: add r13, r8
    r13 = t77;

    // 0x180ebae4c: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3488;

    // 0x180ebae5b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3745;

    // 0x180ebae62: lea rax, [r14 + 0x10]
    rax = t78;

    // 0x180ebae70: and rax, r12
    rax = t79;

    // 0x180ebae77: mov r10d, r15d
    r10 = t80;

    // 0x180ebae7a: adc r10d, 0
    r10 = t81;

    // 0x180ebae7e: shl r10, 0x28
    r10 = t82;

    // 0x180ebae82: or r10, rax
    r10 = t83;

    // 0x180ebae85: sub r8, r10
    r8 = t84;

    // 0x180ebae88: mov rax, qword ptr [rbp - 0x60]
    rax = v3065;

    // 0x180ebae9f: or rcx, rdi
    rcx = v4343;

    // 0x180ebaea2: imul r8, rcx
    r8 = t85;

    // 0x180ebaeb1: mov rax, rsi
    rax = v4511;

    // 0x180ebaeb4: sub rax, r10
    rax = t86;

    // 0x180ebaeb7: sub rax, r8
    rax = t87;

    // 0x180ebaeca: mov r11, qword ptr [rbp - 0x40]
    r11 = v2868;

    // 0x180ebaece: lea r8, [r11 + rax]
    r8 = t88;

    // 0x180ebaed2: and r8, r12
    r8 = t89;

    // 0x180ebaed8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2890;

    // 0x180ebaedf: mov eax, edi
    rax = t90;

    // 0x180ebaee1: adc eax, 0
    rax = t91;

    // 0x180ebaee4: shl rax, 0x28
    rax = t92;

    // 0x180ebaee8: or rax, r8
    rax = t93;

    // 0x180ebaef9: mov r12, rdx
    r12 = v4606;

    // 0x180ebaefc: sub r12, rax
    r12 = t94;

    // 0x180ebaeff: imul r12, rcx
    r12 = t95;

    // 0x180ebaf03: mov r8, rsi
    r8 = v4511;

    // 0x180ebaf06: sub r8, rax
    r8 = t96;

    // 0x180ebaf09: sub r8, r12
    r8 = t97;

    // 0x180ebaf0c: add r12, rax
    r12 = t98;

    // 0x180ebaf21: mov rax, rdx
    rax = v4606;

    // 0x180ebaf24: sub rax, r14
    rax = t99;

    // 0x180ebaf27: imul rax, rcx
    rax = t100;

    // 0x180ebaf2b: mov r8, rsi
    r8 = v4511;

    // 0x180ebaf2e: sub r8, r14
    r8 = t101;

    // 0x180ebaf31: sub r8, rax
    r8 = t102;

    // 0x180ebaf34: add rax, r14
    rax = t103;

    // 0x180ebaf49: lea rax, [r11 + 0x250]
    rax = t104;

    // 0x180ebaf5a: and rax, r8
    rax = t105;

    // 0x180ebaf64: mov r11d, edi
    r11 = t106;

    // 0x180ebaf67: adc r11d, 0
    r11 = t107;

    // 0x180ebaf6b: shl r11, 0x28
    r11 = t108;

    // 0x180ebaf6f: or r11, rax
    r11 = t109;

    // 0x180ebaf79: sub rdx, r11
    rdx = t110;

    // 0x180ebaf7c: imul rdx, rcx
    rdx = t111;

    // 0x180ebaf87: sub rsi, r11
    rsi = t112;

    // 0x180ebaf8a: sub rsi, rdx
    rsi = t113;

    // 0x180ebaf98: lea rax, [r14 + 0x18]
    rax = t114;

    // 0x180ebaf9c: and rax, r8
    rax = t115;

    // 0x180ebafa3: adc r15d, 0
    r15 = t116;

    // 0x180ebafa7: shl r15, 0x28
    r15 = t117;

    // 0x180ebafab: or r15, rax
    r15 = t118;

    // 0x180ebafbf: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3799;

    // 0x180ebafc6: mov r11, rdx
    r11 = v4903;

    // 0x180ebafd0: mov rcx, r11
    rcx = v4914;

    // 0x180ebafd7: mov r8, r11
    r8 = v4914;

    // 0x180ebafeb: mov rsi, rdx
    rsi = v4903;

    // 0x180ebafee: mov r14, rdx
    r14 = v4903;

    // 0x180ebaff8: mov rcx, rsi
    rcx = v4956;

    // 0x180ebafff: mov rdx, rsi
    rdx = v4956;

    // 0x180ebb021: mov rdi, r14
    rdi = v4947;

    // 0x180ebb02b: mov rcx, rdi
    rcx = v5018;

    // 0x180ebb032: mov rax, rdi
    rax = v5018;

    // 0x180ebb050: mov rdi, r14
    rdi = v4947;

    // 0x180ebb05a: mov rcx, rdi
    rcx = v5076;

    // 0x180ebb061: mov r11, rdi
    r11 = v5076;

    // 0x180ebb0a6: mov r12, rsi
    r12 = v5161;

    // 0x180ebb0bd: mov rsi, r14
    rsi = v4947;

    // 0x180ebb0c7: mov rcx, rsi
    rcx = v5198;

    // 0x180ebb0ce: mov rdi, rsi
    rdi = v5198;

    // 0x180ebb100: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3667;

    // 0x180ebb107: mov rsi, r9
    rsi = v5266;

    // 0x180ebb111: mov rcx, rsi
    rcx = v5277;

    // 0x180ebb118: mov rax, rsi
    rax = v5277;

    // 0x180ebb13d: mov rdi, r9
    rdi = v5266;

    // 0x180ebb147: mov rcx, rdi
    rcx = v5346;

    // 0x180ebb14e: mov rsi, rdi
    rsi = v5346;

    // 0x180ebb179: mov rdi, r9
    rdi = v5266;

    // 0x180ebb183: mov rcx, rdi
    rcx = v5413;

    // 0x180ebb18a: mov rax, rdi
    rax = v5413;

    // 0x180ebb1a8: mov r14, r9
    r14 = v5266;

    // 0x180ebb1b2: mov rcx, r14
    rcx = v5471;

    // 0x180ebb1b9: mov rdi, r14
    rdi = v5471;

    // 0x180ebb202: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4390;

    // 0x180ebb22e: mov rcx, r9
    rcx = v5619;

    // 0x180ebb235: mov rdi, r9
    rdi = v5619;

    // 0x180ebb23f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4496;

    // 0x180ebb243: add rcx, r10
    rcx = t119;

    // 0x180ebb25b: mov rax, rdi
    rax = v5680;

    // 0x180ebb25e: sub rax, r12
    rax = v5698;

    // 0x180ebb278: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3812;

    // 0x180ebb27f: mov r9, r13
    r9 = v5720;

    // 0x180ebb282: xor r9, rdi
    r9 = v5718;

    // 0x180ebb289: mov rcx, r9
    rcx = v5731;

    // 0x180ebb290: mov rax, r9
    rax = v5731;

    // 0x180ebb2a4: mov r11, r13
    r11 = v5720;

    // 0x180ebb2a7: xor r11, r10
    r11 = v5760;

    // 0x180ebb2ae: mov rcx, r11
    rcx = v5771;

    // 0x180ebb2b5: mov r14, r11
    r14 = v5771;

    // 0x180ebb309: mov r9, r13
    r9 = v5720;

    // 0x180ebb30c: xor r9, rdi
    r9 = v5891;

    // 0x180ebb313: mov rcx, r9
    rcx = v5902;

    // 0x180ebb31a: mov r10, r9
    r10 = v5902;

    // 0x180ebb324: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4531;

    // 0x180ebb32b: mov r8, qword ptr [rbp - 0x10]
    r8 = v5650;

    // 0x180ebb333: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4640;

    // 0x180ebb33a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4659;

    // 0x180ebb37b: mov r9, r13
    r9 = v5720;

    // 0x180ebb37e: xor r9, rdi
    r9 = v6008;

    // 0x180ebb385: mov rcx, r9
    rcx = v6019;

    // 0x180ebb38c: mov r8, r9
    r8 = v6019;

    // 0x180ebb3cf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2985;

    // 0x180ebb3d3: xor rdx, r8
    rdx = v6113;

    // 0x180ebb3da: mov rcx, rdx
    rcx = v6124;

    // 0x180ebb3e1: mov rax, rdx
    rax = v6124;

    // 0x180ebb3eb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4706;

    // 0x180ebb3f2: mov r9, qword ptr [rbp - 0x138]
    r9 = v4725;

    // 0x180ebb40a: mov r10, rax
    r10 = v6187;

    // 0x180ebb41e: xor rbx, r8
    rbx = t120;

    // 0x180ebb421: imul rbx, r8
    rbx = t121;

    // 0x180ebb425: mov rcx, rbx
    rcx = v6216;

    // 0x180ebb428: shr rcx, 0x3c
    rcx = t122;

    // 0x180ebb42c: mov r14, rbx
    r14 = v6216;

    // 0x180ebb42f: shr r14, 0x20
    r14 = t123;

    // 0x180ebb433: shr r14, cl
    r14 = t124;

    // 0x180ebb436: xor r14, rbx
    r14 = t125;

    // 0x180ebb439: imul r14, r8
    r14 = t126;

    // 0x180ebb43d: xor r14, qword ptr [rbp - 0x70]
    r14 = t127;

    // 0x180ebb44f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5520;

    // 0x180ebb464: sub r8, r11
    r8 = v6294;

    // 0x180ebb467: imul r8, rdi
    r8 = v6296;

    // 0x180ebb46b: sub r10, rcx
    r10 = v6194;

    // 0x180ebb46e: add r12, r8
    r12 = v6304;

    // 0x180ebb47b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3358;

    // 0x180ebb49a: add r14, r10
    r14 = t128;

    // 0x180ebb49d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3336;

    // 0x180ebb4a7: mov rdi, rcx
    rdi = v6386;

    // 0x180ebb4ae: sub r14, r9
    r14 = v6376;

    // 0x180ebb4bb: add r10, r14
    r10 = t129;

    // 0x180ebb4be: add r8, r9
    r8 = v6304;

    // 0x180ebb4cb: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3786;

    // 0x180ebb4d2: mov r14, rdx
    r14 = v6438;

    // 0x180ebb4dc: mov rcx, r14
    rcx = v6449;

    // 0x180ebb4e3: mov r12, r14
    r12 = v6449;

    // 0x180ebb4ed: add r8, r11
    r8 = v6428;

    // 0x180ebb501: mov rbx, rdx
    rbx = v6438;

    // 0x180ebb50b: mov rcx, rbx
    rcx = v6508;

    // 0x180ebb512: mov r14, rbx
    r14 = v6508;

    // 0x180ebb519: shr r14, cl
    r14 = v6523;

    // 0x180ebb525: and eax, dword ptr [rbp - 0xd8]
    rax = t130;

    // 0x180ebb52f: imul r10, rax
    r10 = t131;

    // 0x180ebb53a: add r8, r10
    r8 = t132;

    // 0x180ebb547: sub rbx, r8
    rbx = t133;

    // 0x180ebb57a: mov r12, rdx
    r12 = v6438;

    // 0x180ebb584: mov rcx, r12
    rcx = v6661;

    // 0x180ebb58b: mov r13, r12
    r13 = v6661;

    // 0x180ebb5c6: mov rax, rdx
    rax = v6438;

    // 0x180ebb5d0: mov rcx, rax
    rcx = v6756;

    // 0x180ebb5d7: mov r13, rax
    r13 = v6756;

    // 0x180ebb60d: mov r12, rdx
    r12 = v6438;

    // 0x180ebb617: mov rcx, r12
    rcx = v6842;

    // 0x180ebb61e: mov rdx, r12
    rdx = v6842;

    // 0x180ebb630: mov r15, rcx
    r15 = v6880;

    // 0x180ebb644: mov rax, rdx
    rax = v6900;

    // 0x180ebb64e: sub rax, qword ptr [rbp - 0x88]
    rax = v6920;

    // 0x180ebb655: sub rax, r9
    rax = v6928;

    // 0x180ebb658: sub rax, r10
    rax = t134;

    // 0x180ebb65b: sub rax, rbx
    rax = v6944;

    // 0x180ebb668: add rcx, rax
    rcx = t135;

    // 0x180ebb66b: add r8, qword ptr [rbp - 0xf0]
    r8 = t136;

    // 0x180ebb672: add r8, rbx
    r8 = v6970;

    // 0x180ebb67f: add rax, r8
    rax = t137;

    // 0x180ebb68d: add rax, rcx
    rax = v6988;

    // 0x180ebb697: mov rax, qword ptr [rbp - 0x180]
    rax = v5979;

    // 0x180ebb6a5: or r15, rdi
    r15 = v6577;

    // 0x180ebb6af: mov rax, qword ptr [rbp - 0x108]
    rax = v4778;

    // 0x180ebb6b6: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4804;

    // 0x180ebb6bd: lea rax, [rcx + rax]
    rax = t138;

    // 0x180ebb6c8: sete al
    rax = t139;

    // 0x180ebb6cb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3437;

    // 0x180ebb6d2: or al, cl
    rax = t139;

    // 0x180ebb6d4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4476;

    // 0x180ebb6db: or rsi, rcx
    rsi = v7072;

    // 0x180ebb6e3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6551;

    // 0x180ebb6e7: mov rcx, rdx
    rcx = v7099;

    // 0x180ebb6ea: or rcx, r15
    rcx = v7101;

    // 0x180ebb6f4: or rax, rcx
    rax = v7103;

    // 0x180ebb701: imul rdi, rax
    rdi = t140;

    // 0x180ebb70f: add rax, rdi
    rax = t141;

    // 0x180ebb712: imul rax, qword ptr [rbp - 0x118]
    rax = t142;

    // 0x180ebb72f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2868;

    // 0x180ebb733: add r8, rbx
    r8 = t143;

    // 0x180ebb736: mov r10, qword ptr [rbp - 0x120]
    r10 = v3680;

    // 0x180ebb73d: sub r10, r8
    r10 = t144;

    // 0x180ebb74a: add r10, rax
    r10 = t145;

    // 0x180ebb74d: mov r11, qword ptr [rbp - 0x170]
    r11 = v6272;

    // 0x180ebb754: mov rcx, r11
    rcx = v7198;

    // 0x180ebb762: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5824;

    // 0x180ebb766: or rdi, qword ptr [rbp - 0xe8]
    rdi = v5306;

    // 0x180ebb76d: or rdi, rcx
    rdi = v7202;

    // 0x180ebb770: mov r9, rdi
    r9 = v7229;

    // 0x180ebb773: imul r9, r10
    r9 = v7190;

    // 0x180ebb777: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4588;

    // 0x180ebb77e: sub rcx, r8
    rcx = t146;

    // 0x180ebb781: sub rcx, r9
    rcx = t147;

    // 0x180ebb784: add rcx, rax
    rcx = t148;

    // 0x180ebb787: sub r10, r9
    r10 = t149;

    // 0x180ebb78a: add r9, r8
    r9 = t150;

    // 0x180ebb78d: imul rcx, rdx
    rcx = t151;

    // 0x180ebb791: sub r10, rcx
    r10 = t152;

    // 0x180ebb794: add r9, rcx
    r9 = t153;

    // 0x180ebb7a1: add rax, r9
    rax = t154;

    // 0x180ebb7a8: add rax, r10
    rax = v7306;

    // 0x180ebb7b2: lea rax, [rbx + 0x248]
    rax = t155;

    // 0x180ebb7c3: and rax, rcx
    rax = t156;

    // 0x180ebb7cd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2890;

    // 0x180ebb7d4: adc r8d, 0
    r8 = t157;

    // 0x180ebb7d8: shl r8, 0x28
    r8 = t158;

    // 0x180ebb7dc: or r8, rax
    r8 = t159;

    // 0x180ebb7df: mov rax, r8
    rax = v7374;

    // 0x180ebb7e2: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v4112;

    // 0x180ebb7e9: mov r9, rbx
    r9 = v7383;

    // 0x180ebb7ec: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4210;

    // 0x180ebb7f3: or r9, r13
    r9 = t160;

    // 0x180ebb7f6: or ebx, esi
    rbx = t161;

    // 0x180ebb7f8: mov r8, rsi
    r8 = v7083;

    // 0x180ebb7fb: or r8, r15
    r8 = v7039;

    // 0x180ebb7fe: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4314;

    // 0x180ebb805: or r8, rsi
    r8 = v7413;

    // 0x180ebb808: or r8, r9
    r8 = t162;

    // 0x180ebb80b: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3706;

    // 0x180ebb812: sub rcx, rax
    rcx = t163;

    // 0x180ebb815: imul r8, rcx
    r8 = t164;

    // 0x180ebb819: add r8, rax
    r8 = t165;

    // 0x180ebb81c: mov r14, qword ptr [rbp - 0x158]
    r14 = v3773;

    // 0x180ebb823: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3719;

    // 0x180ebb827: sub rcx, r14
    rcx = t166;

    // 0x180ebb82a: mov r10, rdi
    r10 = v7229;

    // 0x180ebb82d: imul r10, rcx
    r10 = v7455;

    // 0x180ebb831: mov r12, qword ptr [rbp - 0x50]
    r12 = v2831;

    // 0x180ebb835: mov rax, r11
    rax = v7198;

    // 0x180ebb85b: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5586;

    // 0x180ebb869: sub rdx, r10
    rdx = t167;

    // 0x180ebb86c: sub rcx, r10
    rcx = t168;

    // 0x180ebb86f: add r10, r14
    r10 = t169;

    // 0x180ebb872: imul rdx, qword ptr [rbp - 0x80]
    rdx = t170;

    // 0x180ebb877: add r10, rdx
    r10 = t171;

    // 0x180ebb87a: sub rcx, rdx
    rcx = t172;

    // 0x180ebb881: add rcx, r10
    rcx = v7538;

    // 0x180ebb888: or r13b, sil
    r13 = t173;

    // 0x180ebb88b: movzx edx, r13b
    rdx = t174;

    // 0x180ebb88f: or ebx, edx
    rbx = t175;

    // 0x180ebb891: and edi, ebx
    rdi = t176;

    // 0x180ebb893: or rdi, r15
    rdi = v7597;

    // 0x180ebb896: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3732;

    // 0x180ebb89d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3745;

    // 0x180ebb8a4: sub rcx, rdx
    rcx = t177;

    // 0x180ebb8a7: imul rdi, rcx
    rdi = t178;

    // 0x180ebb8ab: add rdi, rdx
    rdi = t179;

    // 0x180ebb8b5: add rax, r12
    rax = v7469;

    // 0x180ebb8b8: sub r11, r12
    r11 = v7498;

    // 0x180ebb8bb: add r11, r9
    r11 = v7479;

    // 0x180ebb8c3: add rax, r11
    rax = v7670;

    // 0x180ebb8c6: sub r9, r11
    r9 = v7479;

    // 0x180ebb8d1: add r9, rax
    r9 = v7674;

    // 0x180ebb8de: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v3760;

    // 0x180ebb8e5: sub r12, rsi
    r12 = v7706;

    // 0x180ebb8ed: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3747;

    // 0x180ebb8f4: sbb rcx, r11
    rcx = v7718;

    // 0x180ebb8f7: mov rax, qword ptr [rbp - 0x70]
    rax = v6577;

    // 0x180ebb8fb: or rax, qword ptr [rbp - 0xc8]
    rax = v3437;

    // 0x180ebb91b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3310;

    // 0x180ebb922: or rdx, rax
    rdx = v7730;

    // 0x180ebb925: mov rax, qword ptr [rbp - 0x58]
    rax = v3197;

    // 0x180ebb929: or rax, qword ptr [rbp - 0x60]
    rax = v3065;

    // 0x180ebb92d: or rax, rdx
    rax = v7768;

    // 0x180ebb930: or rax, r10
    rax = v7759;

    // 0x180ebb94e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4332;

    // 0x180ebb955: and edx, r10d
    rdx = t180;

    // 0x180ebb958: or rdx, rax
    rdx = v7828;

    // 0x180ebb95f: mov rax, rdx
    rax = v7835;

    // 0x180ebb965: mov r14, rdx
    r14 = v7849;

    // 0x180ebb968: add r14, rcx
    r14 = v7842;

    // 0x180ebb96b: add rax, rsi
    rax = v7704;

    // 0x180ebb975: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4835;

    // 0x180ebb97c: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4883;

    // 0x180ebb983: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7057;

    // 0x180ebb9be: mov r15, qword ptr [rbp - 0x158]
    r15 = v3773;

    // 0x180ebba0b: add r12, qword ptr [rbp - 0x40]
    r12 = t181;

    // 0x180ebba19: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3358;

    // 0x180ebba20: add r12, rax
    r12 = t182;

    // 0x180ebba31: mov eax, r12d
    rax = t183;

    // 0x180ebba34: sub al, sil
    rax = t184;

    // 0x180ebba37: add al, 0x3e
    rax = t185;

    // 0x180ebba39: mul cl
    rax = t186;

    // 0x180ebba3b: mov edi, eax
    rdi = t187;

    // 0x180ebba4f: add dil, sil
    rdi = t188;

    // 0x180ebba59: neg dil
    rdi = t189;

    // 0x180ebba5c: mov eax, edi
    rax = t190;

    // 0x180ebba5e: mul bl
    rax = t191;

    // 0x180ebba66: mov rax, qword ptr [rbp - 0x150]
    rax = v3786;

    // 0x180ebba82: mov rax, qword ptr [rbp - 0x1f8]
    rax = v2673;

    // 0x180ebba89: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7011;

    // 0x180ebba93: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7144;

    // 0x180ebba9e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7318;

    // 0x180ebbaad: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7558;

    // 0x180ebbab8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7627;

    // 0x180ebbacd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7863;

    // 0x180ebbadf: mov r14, rax
    r14 = v8216;

    // 0x180ebbaec: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3630;

    // 0x180ebbafd: mov rsi, rax
    rsi = v8343;

    // 0x180ebbb80: mov r11d, r12d
    r11 = t192;

    // 0x180ebbb83: shr r11d, 8
    r11 = t193;

    // 0x180ebbb87: sub r11d, ecx
    r11 = t194;

    // 0x180ebbb8a: add r11d, eax
    r11 = t195;

    // 0x180ebbb8d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6577;

    // 0x180ebbbeb: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3630;

    // 0x180ebbbfc: mov rax, rdi
    rax = v8673;

    // 0x180ebbc03: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3799;

    // 0x180ebbc1b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5824;

    // 0x180ebbc2d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3773;

    // 0x180ebbc49: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8458;

    // 0x180ebbc62: shr r12, 0x20
    r12 = t196;

    // 0x180ebbc66: sub r12d, ebx
    r12 = t197;

    // 0x180ebbc69: add r12d, eax
    r12 = t198;

    // 0x180ebbc80: mov rdx, rsi
    rdx = v8556;

    // 0x180ebbca1: mov rax, qword ptr [rbp - 0x168]
    rax = v3693;

    // 0x180ebbcd0: mov r9, qword ptr [rbp - 0x150]
    r9 = v3786;

    // 0x180ebbce6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5824;

    // 0x180ebbd08: mov r8, rdx
    r8 = v8877;

    // 0x180ebbd11: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6887;

    // 0x180ebbd4b: mov rdx, r9
    rdx = v8986;

    // 0x180ebbd5c: mov r9, rsi
    r9 = v9007;

    // 0x180ebbdd3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3630;

    // 0x180ebbe21: mov r12, r14
    r12 = v8329;

    // 0x180ebbe3b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8724;

    // 0x180ebbe44: mov r9, qword ptr [rbp - 0x28]
    r9 = v8786;

    // 0x180ebbe4f: mov rcx, rdx
    rcx = v9364;

    // 0x180ebbe74: mov r9, qword ptr [rbp - 0x140]
    r9 = v8343;

    // 0x180ebbe89: mov rax, qword ptr [rbp - 0x50]
    rax = v8430;

    // 0x180ebbe94: mov rcx, rax
    rcx = v9626;

    // 0x180ebbea1: mov rax, r14
    rax = v9482;

    // 0x180ebbed1: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8440;

    // 0x180ebbf08: mov rax, r9
    rax = v9591;

    // 0x180ebbf21: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5306;

    // 0x180ebbf36: add rcx, rax
    rcx = v9827;

    // 0x180ebbf3e: sub rax, rcx
    rax = v9823;

    // 0x180ebbf4b: add rdx, rax
    rdx = v9849;

    // 0x180ebbf4e: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9851;

    // 0x180ebbf66: imul rsi, qword ptr [rbp - 0x80]
    rsi = t199;

    // 0x180ebbf6b: sub rax, rsi
    rax = t200;

    // 0x180ebbf78: add rdi, rax
    rdi = t201;

    // 0x180ebbf8e: sub rax, rdi
    rax = v9885;

    // 0x180ebbf91: add rax, r8
    rax = t202;

    // 0x180ebbf98: add r9, qword ptr [rbp - 0x168]
    r9 = v3693;

    // 0x180ebbf9f: add r9, rcx
    r9 = v9933;

    // 0x180ebbfa5: add r9, rsi
    r9 = t203;

    // 0x180ebbfa8: add r9, qword ptr [r12]
    r9 = t204;

    // 0x180ebbfac: add r9, rdi
    r9 = v9965;

    // 0x180ebbfb9: add rcx, r9
    rcx = t205;

    // 0x180ebbfbc: add rcx, rax
    rcx = v9983;

    // 0x180ebbfc6: pop rbp
    rbp = v2057;

    // 0x1803ff1a0: mov rsp, r12
    rsp = v9470;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8231;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8244;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7443;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8268;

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
    r9 = v8281;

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
    rax = v7694;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1802074be: mov rdi, rdx
    rdi = v10041;

    // 0x1802074c1: mov rsi, rcx
    rsi = v10039;

    // 0x1802074ce: imul rdx, rax
    rdx = t206;

    // 0x1802074d2: mov rbp, rdx
    rbp = v10213;

    // 0x1802074d5: shr rbp, 0x20
    rbp = t207;

    // 0x1802074d9: mov rcx, rdx
    rcx = v10213;

    // 0x1802074dc: shr rcx, 0x3c
    rcx = t208;

    // 0x1802074e0: shr rbp, cl
    rbp = t209;

    // 0x1802074e3: mov r14, r9
    r14 = v10053;

    // 0x1802074e6: xor rbp, rdx
    rbp = t210;

    // 0x1802074e9: imul rbp, rax
    rbp = t211;

    // 0x1802074ed: xor rbp, rdi
    rbp = t212;

    // 0x1802074f0: mov r9, qword ptr [rsi]
    r9 = 0x0;

    // 0x1802074f7: mov rbx, r14
    rbx = v10242;

    // 0x1802074fa: sub rbx, r9
    rbx = v10266;

    // 0x1802074fd: sub rax, r9
    rax = v10264;

    // 0x18020750a: imul rcx, rbp
    rcx = t213;

    // 0x180207518: xor r12, rcx
    r12 = t214;

    // 0x18020751d: idiv r12
    rax = t215;
    rdx = t216;

    // 0x180207520: mov r10, rax
    r10 = v10302;

    // 0x18020752d: imul rax, rbp
    rax = t217;

    // 0x18020753b: xor rcx, rax
    rcx = t218;

    // 0x180207542: sub rax, r9
    rax = v10322;

    // 0x180207547: idiv r12
    rax = t215;
    rdx = t216;

    // 0x18020754a: mov r13, rax
    r13 = v10335;

    // 0x18020754d: shr r13, cl
    r13 = t219;

    // 0x180207550: add r10, rcx
    r10 = t220;

    // 0x18020755d: imul rcx, rbp
    rcx = t221;

    // 0x18020756b: xor rdx, rcx
    rdx = t222;

    // 0x18020756e: mov rcx, rdx
    rcx = v10363;

    // 0x180207571: sub rcx, r13
    rcx = t223;

    // 0x180207574: add r13, rax
    r13 = t224;

    // 0x18020757f: cmovbe r13, r10
    r13 = t225;

    // 0x180207586: cmova r13, rdx
    r13 = t226;

    // 0x18020758f: mov rdx, r13
    rdx = v10417;

    // 0x180207592: imul rdx, r12
    rdx = t227;

    // 0x1802075a0: imul rax, rbp
    rax = t228;

    // 0x1802075ae: xor rcx, rdi
    rcx = t229;

    // 0x1802075b1: xor rcx, rax
    rcx = t230;

    // 0x1802075be: imul rax, rbp
    rax = t231;

    // 0x1802075c9: sub r8, rax
    r8 = t232;

    // 0x1802075cc: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee7f = t240;
    *(uint8_t*)0x7fff001fee7e = t241;
    *(uint8_t*)0x7fff001fee7d = t242;
    *(uint8_t*)0x7fff001fee7c = t243;
    *(uint8_t*)0x7fff001fee7b = t244;
    *(uint8_t*)0x7fff001fee7a = t245;
    *(uint8_t*)0x7fff001fee79 = t246;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001feebf = t254;
    *(uint8_t*)0x7fff001feebe = t255;
    *(uint8_t*)0x7fff001feebd = t256;
    *(uint8_t*)0x7fff001feebc = t257;
    *(uint8_t*)0x7fff001feebb = t258;
    *(uint8_t*)0x7fff001feeba = t259;
    *(uint8_t*)0x7fff001feeb9 = t260;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t261;
    *(uint8_t*)0x7fff001feec6 = t262;
    *(uint8_t*)0x7fff001feec5 = t263;
    *(uint8_t*)0x7fff001feec4 = t264;
    *(uint8_t*)0x7fff001feec3 = t265;
    *(uint8_t*)0x7fff001feec2 = t266;
    *(uint8_t*)0x7fff001feec1 = t267;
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
    *(uint8_t*)0x7fff001feee7 = t268;
    *(uint8_t*)0x7fff001feee6 = t269;
    *(uint8_t*)0x7fff001feee5 = t270;
    *(uint8_t*)0x7fff001feee4 = t271;
    *(uint8_t*)0x7fff001feee3 = t272;
    *(uint8_t*)0x7fff001feee2 = t273;
    *(uint8_t*)0x7fff001feee1 = t274;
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
    *(uint8_t*)0x7fff001feeff = t275;
    *(uint8_t*)0x7fff001feefe = t276;
    *(uint8_t*)0x7fff001feefd = t277;
    *(uint8_t*)0x7fff001feefc = t278;
    *(uint8_t*)0x7fff001feefb = t279;
    *(uint8_t*)0x7fff001feefa = t280;
    *(uint8_t*)0x7fff001feef9 = t281;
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
    *(uint8_t*)0x7fff001fef0f = t282;
    *(uint8_t*)0x7fff001fef0e = t283;
    *(uint8_t*)0x7fff001fef0d = t284;
    *(uint8_t*)0x7fff001fef0c = t285;
    *(uint8_t*)0x7fff001fef0b = t286;
    *(uint8_t*)0x7fff001fef0a = t287;
    *(uint8_t*)0x7fff001fef09 = t288;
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
    *(uint8_t*)0x7fff001fef37 = t289;
    *(uint8_t*)0x7fff001fef36 = t290;
    *(uint8_t*)0x7fff001fef35 = t291;
    *(uint8_t*)0x7fff001fef34 = t292;
    *(uint8_t*)0x7fff001fef33 = t293;
    *(uint8_t*)0x7fff001fef32 = t294;
    *(uint8_t*)0x7fff001fef31 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef7f = t303;
    *(uint8_t*)0x7fff001fef7e = t304;
    *(uint8_t*)0x7fff001fef7d = t305;
    *(uint8_t*)0x7fff001fef7c = t306;
    *(uint8_t*)0x7fff001fef7b = t307;
    *(uint8_t*)0x7fff001fef7a = t308;
    *(uint8_t*)0x7fff001fef79 = t309;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t310;
    *(uint8_t*)0x7fff001fefbe = t311;
    *(uint8_t*)0x7fff001fefbd = t312;
    *(uint8_t*)0x7fff001fefbc = t313;
    *(uint8_t*)0x7fff001fefbb = t314;
    *(uint8_t*)0x7fff001fefba = t315;
    *(uint8_t*)0x7fff001fefb9 = t316;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d994f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c76d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c76e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816c76f2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1816c7704: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1816c7719: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180eba961: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eba974: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x180eba9a4: cmp rax, rdi
    *(bytes<0>*)<sym> = t317;

    // 0x180eba9aa: mov edx, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x180eba9b0: adc edx, 0
    *(bytes<0>*)<sym> = t319;

    // 0x180ebaa37: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ebaa3e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3065;

    // 0x180ebaa47: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180ebaa5a: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v2985;

    // 0x180ebaa83: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x4f;
    *(uint8_t*)0x7fff001fedbe = 0x81;
    *(uint8_t*)0x7fff001fedbd = 0x1c;
    *(uint8_t*)0x7fff001fedbc = 0x21;
    *(uint64_t*)0x7fff001fedb8 = v2977;

    // 0x180ebaa95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ebaa9c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3197;

    // 0x180ebaaa6: mov dword ptr [rbp - 0x148], edx
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x180ebaadb: mov dword ptr [rbp - 0x140], r9d
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x180ebaaf1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ebaaf7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3310;

    // 0x180ebab06: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x180ebab16: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3336;

    // 0x180ebab22: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x5f;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0x80;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0x2e;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0xa0;
    *(uint64_t*)0x7fff001fede8 = v3358;

    // 0x180ebab32: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb7899393d8ca683c;

    // 0x180ebab3a: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ebab49: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x766606ce2d0eca6;

    // 0x180ebab5c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x766606ce2d0eca5;

    // 0x180ebab67: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3437;

    // 0x180ebab7d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3461;

    // 0x180ebab87: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3488;

    // 0x180ebab95: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t320;
    *(uint8_t*)0x7fff001fedf6 = t321;
    *(uint8_t*)0x7fff001fedf5 = t322;
    *(uint8_t*)0x7fff001fedf4 = t323;
    *(uint8_t*)0x7fff001fedf3 = t324;
    *(uint8_t*)0x7fff001fedf2 = t325;
    *(uint8_t*)0x7fff001fedf1 = t326;
    *(uint64_t*)0x7fff001fedf0 = v2868;

    // 0x180ebabb0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v2885;

    // 0x180ebabb7: cmp rdx, r11
    *(bytes<0>*)<sym> = t334;

    // 0x180ebabbd: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t335;
    *(uint8_t*)0x7fff001fed8e = t336;
    *(uint8_t*)0x7fff001fed8d = t337;
    *(uint8_t*)0x7fff001fed8c = t338;
    *(uint8_t*)0x7fff001fed8b = t339;
    *(uint8_t*)0x7fff001fed8a = t340;
    *(uint8_t*)0x7fff001fed89 = t341;
    *(uint64_t*)0x7fff001fed88 = v2890;

    // 0x180ebabc4: mov edi, r11d
    *(bytes<0>*)<sym> = t342;

    // 0x180ebabc7: adc edi, 0
    *(bytes<0>*)<sym> = t343;

    // 0x180ebabe5: cmp r10, rbx
    *(bytes<0>*)<sym> = t344;

    // 0x180ebabe8: mov r13d, r11d
    *(bytes<0>*)<sym> = t342;

    // 0x180ebabeb: adc r13d, 0
    *(bytes<0>*)<sym> = t345;

    // 0x180ebabf3: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x60;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x51;
    *(uint8_t*)0x7fff001fed44 = 0x4d;
    *(uint8_t*)0x7fff001fed43 = 0x39;
    *(uint8_t*)0x7fff001fed42 = 0xfe;
    *(uint8_t*)0x7fff001fed41 = 0xe6;
    *(uint64_t*)0x7fff001fed40 = v3630;

    // 0x180ebabff: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t346;
    *(uint8_t*)0x7fff001fed1e = t347;
    *(uint8_t*)0x7fff001fed1d = t348;
    *(uint8_t*)0x7fff001fed1c = t349;
    *(uint8_t*)0x7fff001fed1b = t350;
    *(uint8_t*)0x7fff001fed1a = t351;
    *(uint8_t*)0x7fff001fed19 = t352;
    *(uint64_t*)0x7fff001fed18 = v3643;

    // 0x180ebac06: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xee;
    *(uint64_t*)0x7fff001fec38 = v2673;

    // 0x180ebac12: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3667;

    // 0x180ebac1e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t353;
    *(uint8_t*)0x7fff001fed16 = t354;
    *(uint8_t*)0x7fff001fed15 = t355;
    *(uint8_t*)0x7fff001fed14 = t356;
    *(uint8_t*)0x7fff001fed13 = t357;
    *(uint8_t*)0x7fff001fed12 = t358;
    *(uint8_t*)0x7fff001fed11 = t359;
    *(uint64_t*)0x7fff001fed10 = v3680;

    // 0x180ebac2a: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3693;

    // 0x180ebac36: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t360;
    *(uint8_t*)0x7fff001fec66 = t361;
    *(uint8_t*)0x7fff001fec65 = t362;
    *(uint8_t*)0x7fff001fec64 = t363;
    *(uint8_t*)0x7fff001fec63 = t364;
    *(uint8_t*)0x7fff001fec62 = t365;
    *(uint8_t*)0x7fff001fec61 = t366;
    *(uint64_t*)0x7fff001fec60 = v3706;

    // 0x180ebac45: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v3719;

    // 0x180ebac51: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t374;
    *(uint8_t*)0x7fff001fed06 = t375;
    *(uint8_t*)0x7fff001fed05 = t376;
    *(uint8_t*)0x7fff001fed04 = t377;
    *(uint8_t*)0x7fff001fed03 = t378;
    *(uint8_t*)0x7fff001fed02 = t379;
    *(uint8_t*)0x7fff001fed01 = t380;
    *(uint64_t*)0x7fff001fed00 = v3732;

    // 0x180ebac68: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3747;

    // 0x180ebac77: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3760;

    // 0x180ebac86: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xcb;
    *(uint8_t*)0x7fff001fecde = 0xdb;
    *(uint8_t*)0x7fff001fecdd = 0xd4;
    *(uint8_t*)0x7fff001fecdc = 0xfb;
    *(uint8_t*)0x7fff001fecdb = 0xbe;
    *(uint8_t*)0x7fff001fecda = 0x1d;
    *(uint8_t*)0x7fff001fecd9 = 0x7;
    *(uint64_t*)0x7fff001fecd8 = v3773;

    // 0x180ebac95: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xf2;
    *(uint8_t*)0x7fff001fece6 = 0xd8;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0x71;
    *(uint8_t*)0x7fff001fece3 = 0x18;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0x8b;
    *(uint64_t*)0x7fff001fece0 = v3786;

    // 0x180ebaca4: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3799;

    // 0x180ebacaf: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3812;

    // 0x180ebacc0: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t381;
    *(uint8_t*)0x7fff001fed86 = t382;
    *(uint8_t*)0x7fff001fed85 = t383;
    *(uint8_t*)0x7fff001fed84 = t384;
    *(uint8_t*)0x7fff001fed83 = t385;
    *(uint8_t*)0x7fff001fed82 = t386;
    *(uint8_t*)0x7fff001fed81 = t387;
    *(uint64_t*)0x7fff001fed80 = v3745;

    // 0x180ebacd0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v3860;

    // 0x180ebacee: cmp rdi, rbx
    *(bytes<0>*)<sym> = t395;

    // 0x180ebacf1: mov ebx, r15d
    *(bytes<0>*)<sym> = t396;

    // 0x180ebacf4: adc ebx, 0
    *(bytes<0>*)<sym> = t397;

    // 0x180ebacf7: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ebacfb: adc ebx, -1
    *(bytes<0>*)<sym> = t398;

    // 0x180ebad75: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4112;

    // 0x180ebadab: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v4085;

    // 0x180ebadc2: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4210;

    // 0x180ebae0e: cmp r11, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x180ebae15: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4314;

    // 0x180ebae24: and ecx, edi
    *(bytes<0>*)<sym> = t407;

    // 0x180ebae2d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t408;
    *(uint8_t*)0x7fff001fed5e = t409;
    *(uint8_t*)0x7fff001fed5d = t410;
    *(uint8_t*)0x7fff001fed5c = t411;
    *(uint8_t*)0x7fff001fed5b = t412;
    *(uint8_t*)0x7fff001fed5a = t413;
    *(uint8_t*)0x7fff001fed59 = t414;
    *(uint64_t*)0x7fff001fed58 = v4332;

    // 0x180ebae57: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4390;

    // 0x180ebae73: cmp rax, 0x10
    *(bytes<0>*)<sym> = t415;

    // 0x180ebae77: mov r10d, r15d
    *(bytes<0>*)<sym> = t396;

    // 0x180ebae7a: adc r10d, 0
    *(bytes<0>*)<sym> = t416;

    // 0x180ebae98: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4476;

    // 0x180ebaea6: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v4496;

    // 0x180ebaebe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4531;

    // 0x180ebaed5: cmp r8, rax
    *(bytes<0>*)<sym> = t424;

    // 0x180ebaedf: mov eax, edi
    *(bytes<0>*)<sym> = t425;

    // 0x180ebaee1: adc eax, 0
    *(bytes<0>*)<sym> = t426;

    // 0x180ebaeeb: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t427;
    *(uint8_t*)0x7fff001fec96 = t428;
    *(uint8_t*)0x7fff001fec95 = t429;
    *(uint8_t*)0x7fff001fec94 = t430;
    *(uint8_t*)0x7fff001fec93 = t431;
    *(uint8_t*)0x7fff001fec92 = t432;
    *(uint8_t*)0x7fff001fec91 = t433;
    *(uint64_t*)0x7fff001fec90 = v4588;

    // 0x180ebaf0f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t434;
    *(uint8_t*)0x7fff001fed9e = t435;
    *(uint8_t*)0x7fff001fed9d = t436;
    *(uint8_t*)0x7fff001fed9c = t437;
    *(uint8_t*)0x7fff001fed9b = t438;
    *(uint8_t*)0x7fff001fed9a = t439;
    *(uint8_t*)0x7fff001fed99 = t440;
    *(uint64_t*)0x7fff001fed98 = v4640;

    // 0x180ebaf1a: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v4659;

    // 0x180ebaf37: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t441;
    *(uint8_t*)0x7fff001feda6 = t442;
    *(uint8_t*)0x7fff001feda5 = t443;
    *(uint8_t*)0x7fff001feda4 = t444;
    *(uint8_t*)0x7fff001feda3 = t445;
    *(uint8_t*)0x7fff001feda2 = t446;
    *(uint8_t*)0x7fff001feda1 = t447;
    *(uint64_t*)0x7fff001feda0 = v4706;

    // 0x180ebaf42: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4725;

    // 0x180ebaf5d: cmp rax, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t448;

    // 0x180ebaf64: mov r11d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x180ebaf67: adc r11d, 0
    *(bytes<0>*)<sym> = t449;

    // 0x180ebaf72: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t450;
    *(uint8_t*)0x7fff001fed2e = t451;
    *(uint8_t*)0x7fff001fed2d = t452;
    *(uint8_t*)0x7fff001fed2c = t453;
    *(uint8_t*)0x7fff001fed2b = t454;
    *(uint8_t*)0x7fff001fed2a = t455;
    *(uint8_t*)0x7fff001fed29 = t456;
    *(uint64_t*)0x7fff001fed28 = v4778;

    // 0x180ebaf80: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t457;
    *(uint8_t*)0x7fff001fec9e = t458;
    *(uint8_t*)0x7fff001fec9d = t459;
    *(uint8_t*)0x7fff001fec9c = t460;
    *(uint8_t*)0x7fff001fec9b = t461;
    *(uint8_t*)0x7fff001fec9a = t462;
    *(uint8_t*)0x7fff001fec99 = t463;
    *(uint64_t*)0x7fff001fec98 = v4804;

    // 0x180ebaf91: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4835;

    // 0x180ebaf9f: cmp rax, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t464;

    // 0x180ebafa3: adc r15d, 0
    *(bytes<0>*)<sym> = t465;

    // 0x180ebafae: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = t466;
    *(uint8_t*)0x7fff001fec76 = t467;
    *(uint8_t*)0x7fff001fec75 = t468;
    *(uint8_t*)0x7fff001fec74 = t469;
    *(uint8_t*)0x7fff001fec73 = t470;
    *(uint8_t*)0x7fff001fec72 = t471;
    *(uint8_t*)0x7fff001fec71 = t472;
    *(uint64_t*)0x7fff001fec70 = v4883;

    // 0x180ebb092: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x6b;
    *(uint8_t*)0x7fff001fec46 = 0x81;
    *(uint8_t*)0x7fff001fec45 = 0xa9;
    *(uint8_t*)0x7fff001fec44 = 0x55;
    *(uint8_t*)0x7fff001fec43 = 0xa6;
    *(uint8_t*)0x7fff001fec42 = 0x21;
    *(uint8_t*)0x7fff001fec41 = 0x72;
    *(uint64_t*)0x7fff001fec40 = v5141;

    // 0x180ebb0ef: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7635ea660251ed0;

    // 0x180ebb125: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5306;

    // 0x180ebb1db: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5520;

    // 0x180ebb1f1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5b457f737fef953e;

    // 0x180ebb20a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5586;

    // 0x180ebb217: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x180ebb246: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
    *(uint64_t*)0x7fff001fee20 = v5650;

    // 0x180ebb254: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x67;
    *(uint8_t*)0x7fff001fec4e = 0xfc;
    *(uint8_t*)0x7fff001fec4d = 0x75;
    *(uint8_t*)0x7fff001fec4c = 0xeb;
    *(uint8_t*)0x7fff001fec4b = 0xcf;
    *(uint8_t*)0x7fff001fec4a = 0xde;
    *(uint8_t*)0x7fff001fec49 = 0x87;
    *(uint64_t*)0x7fff001fec48 = v5680;

    // 0x180ebb2d3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5824;

    // 0x180ebb2ed: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xde;
    *(uint8_t*)0x7fff001fecae = 0xb1;
    *(uint8_t*)0x7fff001fecad = 0x80;
    *(uint8_t*)0x7fff001fecac = 0x90;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x13;
    *(uint8_t*)0x7fff001feca9 = 0xe5;
    *(uint64_t*)0x7fff001feca8 = v5862;

    // 0x180ebb2f9: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x180ebb32f: mov qword ptr [rcx + r8], rdx
    *(uint64_t*)0x7fff001fec20 = v5586;

    // 0x180ebb35f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xe4;
    *(uint8_t*)0x7fff001fecb6 = 0x51;
    *(uint8_t*)0x7fff001fecb5 = 0x1e;
    *(uint8_t*)0x7fff001fecb4 = 0x61;
    *(uint8_t*)0x7fff001fecb3 = 0xd9;
    *(uint8_t*)0x7fff001fecb2 = 0x91;
    *(uint8_t*)0x7fff001fecb1 = 0xa7;
    *(uint64_t*)0x7fff001fecb0 = v5979;

    // 0x180ebb36b: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x180ebb3b3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xb8;
    *(uint8_t*)0x7fff001fecbe = 0xd9;
    *(uint8_t*)0x7fff001fecbd = 0x1a;
    *(uint8_t*)0x7fff001fecbc = 0xbd;
    *(uint8_t*)0x7fff001fecbb = 0xb4;
    *(uint8_t*)0x7fff001fecba = 0x9b;
    *(uint8_t*)0x7fff001fecb9 = 0x9b;
    *(uint64_t*)0x7fff001fecb8 = v6084;

    // 0x180ebb3bf: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x180ebb3f9: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x0;

    // 0x180ebb40d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0x5d;
    *(uint8_t*)0x7fff001fecfd = 0x59;
    *(uint8_t*)0x7fff001fecfc = 0x43;
    *(uint8_t*)0x7fff001fecfb = 0x48;
    *(uint8_t*)0x7fff001fecfa = 0x8f;
    *(uint8_t*)0x7fff001fecf9 = 0x78;
    *(uint64_t*)0x7fff001fecf8 = v6187;

    // 0x180ebb448: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6272;

    // 0x180ebb471: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v6316;

    // 0x180ebb4aa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6386;

    // 0x180ebb525: and eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t480;

    // 0x180ebb52b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v6551;

    // 0x180ebb54e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6577;

    // 0x180ebb562: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf37e346d7b3f429e;

    // 0x180ebb569: mov dword ptr [rbp - 0x90], r11d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180ebb5b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd58f01a3c25dbf03;

    // 0x180ebb5f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3759d0c70497d023;

    // 0x180ebb600: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ebb63d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x2;
    *(uint8_t*)0x7fff001fed0e = 0x54;
    *(uint8_t*)0x7fff001fed0d = 0x22;
    *(uint8_t*)0x7fff001fed0c = 0xc2;
    *(uint8_t*)0x7fff001fed0b = 0x5f;
    *(uint8_t*)0x7fff001fed0a = 0x4a;
    *(uint8_t*)0x7fff001fed09 = 0x68;
    *(uint64_t*)0x7fff001fed08 = v6900;

    // 0x180ebb682: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6887;

    // 0x180ebb690: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t488;
    *(uint8_t*)0x7fff001fed36 = t489;
    *(uint8_t*)0x7fff001fed35 = t490;
    *(uint8_t*)0x7fff001fed34 = t491;
    *(uint8_t*)0x7fff001fed33 = t492;
    *(uint8_t*)0x7fff001fed32 = t493;
    *(uint8_t*)0x7fff001fed31 = t494;
    *(uint64_t*)0x7fff001fed30 = v7011;

    // 0x180ebb6c1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t495;
    *(uint8_t*)0x7fff001fed2e = t496;
    *(uint8_t*)0x7fff001fed2d = t497;
    *(uint8_t*)0x7fff001fed2c = t498;
    *(uint8_t*)0x7fff001fed2b = t499;
    *(uint8_t*)0x7fff001fed2a = t500;
    *(uint8_t*)0x7fff001fed29 = t501;
    *(uint64_t*)0x7fff001fed28 = v7057;

    // 0x180ebb6ed: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t502;
    *(uint8_t*)0x7fff001fed26 = t503;
    *(uint8_t*)0x7fff001fed25 = t504;
    *(uint8_t*)0x7fff001fed24 = t505;
    *(uint8_t*)0x7fff001fed23 = t485;
    *(uint8_t*)0x7fff001fed22 = t486;
    *(uint8_t*)0x7fff001fed21 = t487;
    *(uint64_t*)0x7fff001fed20 = v7103;

    // 0x180ebb71a: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t506;
    *(uint8_t*)0x7fff001fed1e = t507;
    *(uint8_t*)0x7fff001fed1d = t508;
    *(uint8_t*)0x7fff001fed1c = t509;
    *(uint8_t*)0x7fff001fed1b = t510;
    *(uint8_t*)0x7fff001fed1a = t511;
    *(uint8_t*)0x7fff001fed19 = t512;
    *(uint64_t*)0x7fff001fed18 = v7144;

    // 0x180ebb75b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7202;

    // 0x180ebb7ab: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t513;
    *(uint8_t*)0x7fff001fed16 = t514;
    *(uint8_t*)0x7fff001fed15 = t515;
    *(uint8_t*)0x7fff001fed14 = t516;
    *(uint8_t*)0x7fff001fed13 = t517;
    *(uint8_t*)0x7fff001fed12 = t518;
    *(uint8_t*)0x7fff001fed11 = t519;
    *(uint64_t*)0x7fff001fed10 = v7318;

    // 0x180ebb7c6: cmp rax, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t520;

    // 0x180ebb7d4: adc r8d, 0
    *(bytes<0>*)<sym> = t521;

    // 0x180ebb7f6: or ebx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x180ebb884: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t523;
    *(uint8_t*)0x7fff001fee0e = t524;
    *(uint8_t*)0x7fff001fee0d = t525;
    *(uint8_t*)0x7fff001fee0c = t526;
    *(uint8_t*)0x7fff001fee0b = t527;
    *(uint8_t*)0x7fff001fee0a = t528;
    *(uint8_t*)0x7fff001fee09 = t529;
    *(uint64_t*)0x7fff001fee08 = v7558;

    // 0x180ebb88b: movzx edx, r13b
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x180ebb88f: or ebx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x180ebb891: and edi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x180ebb8ae: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t534;
    *(uint8_t*)0x7fff001fed06 = t535;
    *(uint8_t*)0x7fff001fed05 = t536;
    *(uint8_t*)0x7fff001fed04 = t537;
    *(uint8_t*)0x7fff001fed03 = t538;
    *(uint8_t*)0x7fff001fed02 = t539;
    *(uint8_t*)0x7fff001fed01 = t540;
    *(uint64_t*)0x7fff001fed00 = v7627;

    // 0x180ebb94a: mov dword ptr [rbp - 0x60], r10d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x180ebb955: and edx, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x180ebb96e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7863;

    // 0x180ebb98a: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fec27 = t542;
    *(uint8_t*)0x7fff001fec26 = t543;
    *(uint8_t*)0x7fff001fec25 = t544;
    *(uint8_t*)0x7fff001fec24 = t545;
    *(uint8_t*)0x7fff001fec23 = t546;
    *(uint8_t*)0x7fff001fec22 = t547;
    *(uint8_t*)0x7fff001fec21 = t548;
    *(uint64_t*)0x7fff001fec20 = v7892;

    // 0x180ebb9b0: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180ebb9ce: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ebba31: mov eax, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x180ebba3b: mov edi, eax
    *(bytes<0>*)<sym> = t550;

    // 0x180ebba5c: mov eax, edi
    *(bytes<0>*)<sym> = t551;

    // 0x180ebba73: mov byte ptr [rbp - 0x34], al
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x180ebba90: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v8218;

    // 0x180ebba9a: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t559;
    *(uint8_t*)0x7fff001fee4e = t560;
    *(uint8_t*)0x7fff001fee4d = t561;
    *(uint8_t*)0x7fff001fee4c = t562;
    *(uint8_t*)0x7fff001fee4b = t563;
    *(uint8_t*)0x7fff001fee4a = t564;
    *(uint8_t*)0x7fff001fee49 = t565;
    *(uint64_t*)0x7fff001fee48 = v8231;

    // 0x180ebbaa5: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t566;
    *(uint8_t*)0x7fff001fee7e = t567;
    *(uint8_t*)0x7fff001fee7d = t568;
    *(uint8_t*)0x7fff001fee7c = t569;
    *(uint8_t*)0x7fff001fee7b = t570;
    *(uint8_t*)0x7fff001fee7a = t571;
    *(uint8_t*)0x7fff001fee79 = t572;
    *(uint64_t*)0x7fff001fee78 = v8244;

    // 0x180ebbaa9: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t573;
    *(uint8_t*)0x7fff001feebe = t574;
    *(uint8_t*)0x7fff001feebd = t575;
    *(uint8_t*)0x7fff001feebc = t576;
    *(uint8_t*)0x7fff001feebb = t577;
    *(uint8_t*)0x7fff001feeba = t578;
    *(uint8_t*)0x7fff001feeb9 = t579;
    *(uint64_t*)0x7fff001feeb8 = v7443;

    // 0x180ebbab1: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t580;
    *(uint8_t*)0x7fff001feec6 = t581;
    *(uint8_t*)0x7fff001feec5 = t582;
    *(uint8_t*)0x7fff001feec4 = t583;
    *(uint8_t*)0x7fff001feec3 = t584;
    *(uint8_t*)0x7fff001feec2 = t585;
    *(uint8_t*)0x7fff001feec1 = t586;
    *(uint64_t*)0x7fff001feec0 = v8268;

    // 0x180ebbabf: mov qword ptr [rax + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t587;
    *(uint8_t*)0x7fff001fef0e = t588;
    *(uint8_t*)0x7fff001fef0d = t589;
    *(uint8_t*)0x7fff001fef0c = t590;
    *(uint8_t*)0x7fff001fef0b = t591;
    *(uint8_t*)0x7fff001fef0a = t592;
    *(uint8_t*)0x7fff001fef09 = t593;
    *(uint64_t*)0x7fff001fef08 = v8281;

    // 0x180ebbac6: mov qword ptr [rax + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v7694;

    // 0x180ebbad1: mov qword ptr [rax + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v8305;

    // 0x180ebbad8: mov qword ptr [rax + 0x188], r14
    *(uint64_t*)0x7fff001fefc8 = v7882;

    // 0x180ebbb00: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xe5;
    *(uint8_t*)0x7fff001fecf6 = 0xda;
    *(uint8_t*)0x7fff001fecf5 = 0xf6;
    *(uint8_t*)0x7fff001fecf4 = 0x94;
    *(uint8_t*)0x7fff001fecf3 = 0x76;
    *(uint8_t*)0x7fff001fecf2 = 0xfb;
    *(uint8_t*)0x7fff001fecf1 = 0xa9;
    *(uint64_t*)0x7fff001fecf0 = v8343;

    // 0x180ebbb57: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x76;
    *(uint8_t*)0x7fff001fece9 = 0xfb;
    *(uint64_t*)0x7fff001fece8 = v8440;

    // 0x180ebbb61: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8458;

    // 0x180ebbb65: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x5a;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0x15;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0x95;
    *(uint8_t*)0x7fff001fede2 = 0xf6;
    *(uint8_t*)0x7fff001fede1 = 0xf;
    *(uint64_t*)0x7fff001fede0 = v8430;

    // 0x180ebbb77: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180ebbb80: mov r11d, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x180ebbb83: shr r11d, 8
    *(bytes<0>*)<sym> = t594;

    // 0x180ebbb87: sub r11d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x180ebbb8a: add r11d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x180ebbbc2: mov word ptr [r14 + 0x199], ax
    *(uint16_t*)0x7fff001fefd9 = 0xa57;

    // 0x180ebbc0e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x48;
    *(uint8_t*)0x7fff001fee2e = 0x4b;
    *(uint8_t*)0x7fff001fee2d = 0x34;
    *(uint8_t*)0x7fff001fee2c = 0x45;
    *(uint32_t*)0x7fff001fee2c = 0x484b3445;

    // 0x180ebbc26: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xfd;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v8724;

    // 0x180ebbc54: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x98;
    *(uint8_t*)0x7fff001fee0a = 0x88;
    *(uint8_t*)0x7fff001fee09 = 0xa;
    *(uint64_t*)0x7fff001fee08 = v8786;

    // 0x180ebbc66: sub r12d, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x180ebbc69: add r12d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x180ebbc7d: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180ebbc9a: mov dword ptr [r14 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x1a1d878f;

    // 0x180ebbd39: mov word ptr [r14 + 0x1a1], cx
    *(uint16_t*)0x7fff001fefe1 = 0xda5;

    // 0x180ebbd8e: mov dword ptr [r14 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe81095b4;

    // 0x180ebbe0f: mov word ptr [r14 + 0x1a9], cx
    *(uint16_t*)0x7fff001fefe9 = 0x96b8;

    // 0x180ebbe68: mov dword ptr [r12 + 0x1ac], ecx
    *(uint32_t*)0x7fff001fefec = 0x95f60fd1;

    // 0x180ebbef1: mov word ptr [r12 + 0x1b1], r14w
    *(uint16_t*)0x7fff001feff1 = 0xe315;

    // 0x180ebbf0f: mov dword ptr [r12 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0xe5daf694;

    // 0x1803ff1a3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff1a8;

    // 0x1803ff1b0: call 0x1802074ae
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ff1b5;

    // 0x1802074ae: push r15
    *(uint8_t*)0x7fff001feff7 = t599;
    *(uint8_t*)0x7fff001feff6 = t600;
    *(uint8_t*)0x7fff001feff5 = t601;
    *(uint8_t*)0x7fff001feff4 = t602;
    *(uint8_t*)0x7fff001feff3 = t603;
    *(uint8_t*)0x7fff001feff2 = t604;
    *(uint8_t*)0x7fff001feff1 = t605;
    *(uint64_t*)0x7fff001feff0 = v10047;

    // 0x1802074b0: push r14
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v10051;

    // 0x1802074b2: push r13
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v10071;

    // 0x1802074b4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10061;

    // 0x1802074b6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v10067;

    // 0x1802074b7: push rdi
    *(uint8_t*)0x7fff001fefcf = t627;
    *(uint8_t*)0x7fff001fefce = t628;
    *(uint8_t*)0x7fff001fefcd = t629;
    *(uint8_t*)0x7fff001fefcc = t630;
    *(uint8_t*)0x7fff001fefcb = t631;
    *(uint8_t*)0x7fff001fefca = t632;
    *(uint8_t*)0x7fff001fefc9 = t633;
    *(uint64_t*)0x7fff001fefc8 = v10025;

    // 0x1802074b8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t634;
    *(uint8_t*)0x7fff001fefc6 = t635;
    *(uint8_t*)0x7fff001fefc5 = t636;
    *(uint8_t*)0x7fff001fefc4 = t637;
    *(uint8_t*)0x7fff001fefc3 = t638;
    *(uint8_t*)0x7fff001fefc2 = t639;
    *(uint8_t*)0x7fff001fefc1 = t640;
    *(uint64_t*)0x7fff001fefc0 = v10081;

    // 0x1802074b9: push rbx
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v10059;

    // 0x18020751b: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180207545: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x180207577: cmp r13, r10
    *(bytes<0>*)<sym> = t648;

    // 0x18020757a: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v10347;

    // 0x180207583: cmp rax, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x18020758a: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fefaf = t657;
    *(uint8_t*)0x7fff001fefae = t658;
    *(uint8_t*)0x7fff001fefad = t659;
    *(uint8_t*)0x7fff001fefac = t660;
    *(uint8_t*)0x7fff001fefab = t661;
    *(uint8_t*)0x7fff001fefaa = t662;
    *(uint8_t*)0x7fff001fefa9 = t663;
    *(uint64_t*)0x7fff001fefa8 = v10031;

    // 0x1802075cc: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x20;
    *(uint8_t*)0x7fff001fef79 = 0x75;
    *(uint64_t*)0x7fff001fef78 = 0x1802075cf;

    // 0xf78b6ba4f057d298: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xf78b6ba4f057d29a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xf78b6ba4f057d29c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xf78b6ba4f057d29e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xf78b6ba4f057d2a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xf78b6ba4f057d2a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xf78b6ba4f057d2a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xf78b6ba4f057d2a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xf78b6ba4f057d2a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xf78b6ba4f057d2aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xf78b6ba4f057d2ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xf78b6ba4f057d2ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xf78b6ba4f057d2b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xf78b6ba4f057d2b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xf78b6ba4f057d2b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xf78b6ba4f057d2b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xf78b6ba4f057d2b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xf78b6ba4f057d2ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xf78b6ba4f057d2bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xf78b6ba4f057d2be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xf78b6ba4f057d2c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xf78b6ba4f057d2c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xf78b6ba4f057d2c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xf78b6ba4f057d2c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xf78b6ba4f057d2c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xf78b6ba4f057d2ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xf78b6ba4f057d2cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xf78b6ba4f057d2ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xf78b6ba4f057d2d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xf78b6ba4f057d2d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xf78b6ba4f057d2d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xf78b6ba4f057d2d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xf78b6ba4f057d2d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xf78b6ba4f057d2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xf78b6ba4f057d2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xf78b6ba4f057d2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xf78b6ba4f057d2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xf78b6ba4f057d2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xf78b6ba4f057d2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xf78b6ba4f057d2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xf78b6ba4f057d2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;
```
