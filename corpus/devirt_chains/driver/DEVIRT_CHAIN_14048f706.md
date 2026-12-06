# Devirtualized pseudocode — chain driver_14048f706

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048f706` |
| seed | `0x7f2693b34f161871` |
| insns_emulated | `4000` |
| expected_insns | `1418` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6ca9ea8187211a50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1303 |
| raw mem_writes | 6536 |
| stmts after lifting | 7838 |
| constant-only writes before fold | 6766 |
| constant-only writes after fold  | 6766 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 6040 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x6ca9ea81872106a0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6ca9ea8187211a52
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3738)
    t2 = zext<?>(v3747)
    t3 = zext<?>(v3750)
    t4 = zext<?>(v3759)
    t5 = (v3798 >> 0x17)
    t6 = concat(0x0, (((~(v3816) & ~(v3820)) == 1) ? 0x1 : 0x0))
    t7 = concat(0x0, ((v3836 == 0) ? 0x1 : 0x0))
    t8 = zext<?>(v3840)
    t9 = zext<?>(v3849)
   t10 = zext<?>(v3852)
   t11 = zext<?>(v3861)
   t12 = (v3862 << 0x17)
   t13 = (v3760 | v3872)
   t14 = zext<?>(v3886)
   t15 = zext<?>(v3895)
   t16 = (v3734 >> 0x2e)
   t17 = concat(0x0, (((~(v3930) & ~(v3934)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3950 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3954)
   t20 = zext<?>(v3962)
   t21 = concat(0x0, ((v3989 == 0) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3995)
   t24 = zext<?>(v4003)
   t25 = zext<?>(v4011)
   t26 = zext<?>(v4020)
   t27 = zext<?>(v4029)
   t28 = (v4030 << 0x2e)
   t29 = (v3879 & v4045)
   t30 = (v4047 | v4038)
   t31 = (v4063 ^ v4061)
   t32 = (v4065 * v4061)
   t33 = (v4076 >> 0x3c)
   t34 = (v4085 >> 0x20)
   t35 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t36 = (v4094 ^ v4072)
   t37 = (v4110 ^ v4108)
   t38 = (v4112 * v4108)
   t39 = (v4123 >> 0x3c)
   t40 = (v4132 >> 0x20)
   t41 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
   t42 = (v4101 * v4061)
   t43 = (v4141 ^ v4119)
   t44 = (v4152 * v4108)
   t45 = (v4148 ^ v4159)
   t46 = (v4170 ^ v4163)
   t47 = concat(0x0, ((v4184 == 1) ? 0x1 : 0x0))
   t48 = (v4212 ^ v4199)
   t49 = (v4214 * v4199)
   t50 = (v4225 >> 0x3c)
   t51 = (v4234 >> 0x20)
   t52 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t53 = (v4243 ^ v4221)
   t54 = (v4250 * v4199)
   t55 = (v4257 ^ v4159)
   t56 = (v4279 ^ v4261)
   t57 = concat(0x0, ((v4286 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4303)
   t59 = (v4322 ^ v4320)
   t60 = (v4324 * v4320)
   t61 = (v4335 >> 0x3c)
   t62 = (v4344 >> 0x20)
   t63 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t64 = (v4353 ^ v4331)
   t65 = (v4360 * v4320)
   t66 = (v4367 ^ v4159)
   t67 = concat(0x0, ((v4393 == 0) ? 0x1 : 0x0))
   t68 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4421)
   t70 = (v4422 * v3678)
   t71 = (v4429 + v3713)
   t72 = zext<?>(v4485)
   t73 = zext<?>(v4492)
   t74 = (v4502 ^ v4500)
   t75 = (v4504 * v4500)
   t76 = (v4515 >> 0x3c)
   t77 = (v4524 >> 0x20)
   t78 = (v4526 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t79 = (v4533 ^ v4511)
   t80 = (v4550 * v4500)
   t81 = (v4563 ^ v4561)
   t82 = (v4565 * v4561)
   t83 = (v4576 >> 0x3c)
   t84 = (v4585 >> 0x20)
   t85 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t86 = (v4594 ^ v4572)
   t87 = (v4601 * v4561)
   t88 = (v4608 ^ v4557)
   t89 = concat(0x0, ((v4659 == 1) ? 0x1 : 0x0))
   t90 = (v4683 ^ v4670)
   t91 = (v4685 * v4670)
   t92 = (v4696 >> 0x3c)
   t93 = (v4705 >> 0x20)
   t94 = (v4707 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t95 = (v4714 ^ v4692)
   t96 = (v4721 * v4670)
   t97 = (v4728 ^ v4557)
   t98 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t99 = (v4784 ^ v4782)
  t100 = (v4786 * v4782)
  t101 = (v4797 >> 0x3c)
  t102 = (v4806 >> 0x20)
  t103 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
  t104 = (v4815 ^ v4793)
  t105 = (v4941 * v4782)
  t106 = zext<?>(v4952)
  t107 = concat(extract<63:8>(v4953), (((v4767 == 1) ? 0x1 : 0x0) & ((v4659 == 1) ? 0x1 : 0x0)))
  t108 = (v4948 ^ v4739)
  t109 = concat(0x0, ((v4977 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4991)
  t111 = zext<?>(v4994)
  t112 = (v5009 | v4179)
  t113 = concat(0x0, ((v5016 == 0) ? 0x1 : 0x0))
  t114 = (v4995 | v4395)
  t115 = (v5053 | v5020)
  t116 = (v4542 * v5060)
  t117 = (v5045 + v5067)
  t118 = (v5098 * v5060)
  t119 = (v5116 + v5124)
  t120 = (v5647 | v5060)
  t121 = (v5654 * v5396)
  t122 = (v5661 + v5404)
  t123 = (v6265 ^ v6263)
  t124 = (v6267 * v6263)
  t125 = (v6278 >> 0x3c)
  t126 = (v6287 >> 0x20)
  t127 = (v6289 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t128 = (v6296 ^ v6274)
  t129 = (v6322 * v6263)
  t130 = (v6329 ^ v4159)
  t131 = (v6370 + v6351)
  t132 = (v7269 + v7261)
  t133 = zext<?>(v7379)
  t134 = (v7422 + v7414)
  t135 = (v7467 + v7459)
  t136 = zext<?>(v7479)
  t137 = zext<?>(v7487)
  t138 = zext<?>(v7510)
  t139 = (v7522 ^ v7520)
  t140 = (v7524 * v7520)
  t141 = (v7535 >> 0x3c)
  t142 = (v7544 >> 0x20)
  t143 = (v7546 >> (zext<64>(extract<7:0>(v7537)) & 0x3f))
  t144 = (v7553 ^ v7531)
  t145 = (v7580 * v7520)
  t146 = (v7587 ^ v4557)
  t147 = (v7615 + v7438)
  t148 = (v7697 + v7649)
  t149 = (v8265 - v8246)
  t150 = (v8275 + v8267)
  t151 = (v8310 + v8302)
  t152 = (v8320 | v2835)
  t153 = (v8329 | v4395)
  t154 = -(v8347)
  t155 = zext<?>(v8562)
  t156 = (v8749 - v8747)
  t157 = (v8793 * v8776)
  t158 = zext<?>(v8903)
  t159 = zext<?>(v8920)
  t160 = zext<?>(v8928)
  t161 = concat(extract<63:8>(v8921), 0x45)
  t162 = concat(extract<63:8>(v8921), 0xba)
  t163 = (v9131 * v9123)
  t164 = (v9139 - v9133)
  t165 = (v9166 + v9147)
  t166 = (v9180 + v9188)
  t167 = (v9218 + v9210)
  t168 = (v9228 - v9178)
  t169 = (v9230 + v9188)
  t170 = (v9276 + v9268)
  t171 = (v9137 - v9133)
  t172 = (v9461 * v9288)
  t173 = (v9663 * v9657)
  t174 = (v9822 * v9824)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = (0x400 - extract<31:0>(v3734))
  t260 = extract<31:0>(v3734)
  t261 = -(v3747)
  t262 = (v3738 & 0x7fffff)
  t263 = (0x400 - v3759)
  t264 = (v3750 & 0x7fffff)
  t265 = (extract<31:0>(v3800) + extract<31:0>(v3838))
  t266 = extract<31:0>(v3822)
  t267 = (v3849 - v3840)
  t268 = (0xc00000 + v3852)
  t269 = -(v3840)
  t270 = (v3861 & 0x7fffff)
  t271 = (0x400000 - v3895)
  t272 = (v3852 & 0x7fffff)
  t273 = (extract<31:0>(v3952) & extract<31:0>(v3822))
  t274 = (v3954 | extract<31:0>(v3936))
  t275 = (v3886 & 0x7fffff)
  t276 = (extract<31:0>(v3993) & extract<31:0>(v3838))
  t277 = (v3995 | extract<31:0>(v3991))
  t278 = (v4003 + extract<31:0>(v3912))
  t279 = (v3962 + 0x1)
  t280 = (v4020 - v4011)
  t281 = extract<63:56>(v4179)
  t282 = extract<55:48>(v4179)
  t283 = extract<47:40>(v4179)
  t284 = extract<39:32>(v4179)
  t285 = extract<31:24>(v4179)
  t286 = extract<23:16>(v4179)
  t287 = extract<15:8>(v4179)
  t288 = extract<63:56>(v4054)
  t289 = extract<55:48>(v4054)
  t290 = extract<47:40>(v4054)
  t291 = extract<39:32>(v4054)
  t292 = extract<31:24>(v4054)
  t293 = extract<23:16>(v4054)
  t294 = extract<15:8>(v4054)
  t295 = extract<63:56>(v4159)
  t296 = extract<55:48>(v4159)
  t297 = extract<47:40>(v4159)
  t298 = extract<39:32>(v4159)
  t299 = extract<31:24>(v4159)
  t300 = extract<23:16>(v4159)
  t301 = extract<15:8>(v4159)
  t302 = extract<63:56>(v4281)
  t303 = extract<55:48>(v4281)
  t304 = extract<47:40>(v4281)
  t305 = extract<39:32>(v4281)
  t306 = extract<31:24>(v4281)
  t307 = extract<23:16>(v4281)
  t308 = extract<15:8>(v4281)
  t309 = (extract<31:0>(v4301) & extract<31:0>(v4197))
  t310 = extract<31:24>(v4303)
  t311 = extract<23:16>(v4303)
  t312 = extract<15:8>(v4303)
  t313 = (v4371 - v4378)
  t314 = extract<31:0>(v4410)
  t315 = (v4303 & extract<31:0>(v4410))
  t316 = extract<63:56>(v4472)
  t317 = extract<55:48>(v4472)
  t318 = extract<47:40>(v4472)
  t319 = extract<39:32>(v4472)
  t320 = extract<31:24>(v4472)
  t321 = extract<23:16>(v4472)
  t322 = extract<15:8>(v4472)
  t323 = (extract<31:0>(v4472) * 0x5f7391d1)
  t324 = (v4485 & 0xff)
  t325 = (v4637 - v4644)
  t326 = ((v4659 == 1) ? 0x1 : 0x0)
  t327 = extract<31:0>(v4661)
  t328 = extract<63:56>(v4493)
  t329 = extract<55:48>(v4493)
  t330 = extract<47:40>(v4493)
  t331 = extract<39:32>(v4493)
  t332 = extract<31:24>(v4492)
  t333 = extract<23:16>(v4492)
  t334 = extract<15:8>(v4492)
  t335 = extract<63:56>(v4557)
  t336 = extract<55:48>(v4557)
  t337 = extract<47:40>(v4557)
  t338 = extract<39:32>(v4557)
  t339 = extract<31:24>(v4557)
  t340 = extract<23:16>(v4557)
  t341 = extract<15:8>(v4557)
  t342 = (v4732 - v4752)
  t343 = extract<63:56>(v4846)
  t344 = extract<55:48>(v4846)
  t345 = extract<47:40>(v4846)
  t346 = extract<39:32>(v4846)
  t347 = extract<31:24>(v4846)
  t348 = extract<23:16>(v4846)
  t349 = extract<15:8>(v4846)
  t350 = extract<63:56>(v4859)
  t351 = extract<55:48>(v4859)
  t352 = extract<47:40>(v4859)
  t353 = extract<39:32>(v4859)
  t354 = extract<31:24>(v4859)
  t355 = extract<23:16>(v4859)
  t356 = extract<15:8>(v4859)
  t357 = extract<63:56>(v4872)
  t358 = extract<55:48>(v4872)
  t359 = extract<47:40>(v4872)
  t360 = extract<39:32>(v4872)
  t361 = extract<31:24>(v4872)
  t362 = extract<23:16>(v4872)
  t363 = extract<15:8>(v4872)
  t364 = extract<63:56>(v4885)
  t365 = extract<55:48>(v4885)
  t366 = extract<47:40>(v4885)
  t367 = extract<39:32>(v4885)
  t368 = extract<31:24>(v4885)
  t369 = extract<23:16>(v4885)
  t370 = extract<15:8>(v4885)
  t371 = extract<63:56>(v4898)
  t372 = extract<55:48>(v4898)
  t373 = extract<47:40>(v4898)
  t374 = extract<39:32>(v4898)
  t375 = extract<31:24>(v4898)
  t376 = extract<23:16>(v4898)
  t377 = extract<15:8>(v4898)
  t378 = extract<63:56>(v4911)
  t379 = extract<55:48>(v4911)
  t380 = extract<47:40>(v4911)
  t381 = extract<39:32>(v4911)
  t382 = extract<31:24>(v4911)
  t383 = extract<23:16>(v4911)
  t384 = extract<15:8>(v4911)
  t385 = extract<31:0>(v4769)
  t386 = (v4962 - v4969)
  t387 = extract<31:0>(v4981)
  t388 = (((v4767 == 1) ? 0x1 : 0x0) & ((v4659 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v4990)
  t390 = (v4991 & extract<31:0>(v4981))
  t391 = extract<63:56>(v6333)
  t392 = extract<55:48>(v6333)
  t393 = extract<47:40>(v6333)
  t394 = extract<39:32>(v6333)
  t395 = extract<31:24>(v6333)
  t396 = extract<23:16>(v6333)
  t397 = extract<15:8>(v6333)
  t398 = extract<63:56>(v6351)
  t399 = extract<55:48>(v6351)
  t400 = extract<47:40>(v6351)
  t401 = extract<39:32>(v6351)
  t402 = extract<31:24>(v6351)
  t403 = extract<23:16>(v6351)
  t404 = extract<15:8>(v6351)
  t405 = (extract<31:0>(v7377) & extract<31:0>(v4661))
  t406 = extract<63:56>(v7414)
  t407 = extract<55:48>(v7414)
  t408 = extract<47:40>(v7414)
  t409 = extract<39:32>(v7414)
  t410 = extract<31:24>(v7414)
  t411 = extract<23:16>(v7414)
  t412 = extract<15:8>(v7414)
  t413 = (v7379 & extract<31:0>(v4981))
  t414 = (v7479 & v7487)
  t415 = extract<63:56>(v7591)
  t416 = extract<55:48>(v7591)
  t417 = extract<47:40>(v7591)
  t418 = extract<39:32>(v7591)
  t419 = extract<31:24>(v7591)
  t420 = extract<23:16>(v7591)
  t421 = extract<15:8>(v7591)
  t422 = extract<31:0>(v8331)
  t423 = extract<63:56>(v8884)
  t424 = extract<55:48>(v8884)
  t425 = extract<47:40>(v8884)
  t426 = extract<39:32>(v8884)
  t427 = extract<31:24>(v8884)
  t428 = extract<23:16>(v8884)
  t429 = extract<15:8>(v8884)
  t430 = (extract<31:0>(v8322) | concat(v4402, v4403, v4404, v4405))
  t431 = (0x1 | v8903)
  t432 = (v8562 & v8920)
  t433 = extract<63:56>(v8929)
  t434 = extract<55:48>(v8929)
  t435 = extract<47:40>(v8929)
  t436 = extract<39:32>(v8929)
  t437 = extract<31:24>(v8928)
  t438 = extract<23:16>(v8928)
  t439 = extract<15:8>(v8928)
  t440 = extract<63:56>(v9133)
  t441 = extract<55:48>(v9133)
  t442 = extract<47:40>(v9133)
  t443 = extract<39:32>(v9133)
  t444 = extract<31:24>(v9133)
  t445 = extract<23:16>(v9133)
  t446 = extract<15:8>(v9133)
  t447 = extract<63:56>(v9472)
  t448 = extract<55:48>(v9472)
  t449 = extract<47:40>(v9472)
  t450 = extract<39:32>(v9472)
  t451 = extract<31:24>(v9472)
  t452 = extract<23:16>(v9472)
  t453 = extract<15:8>(v9472)
  t454 = extract<63:56>(v9636)
  t455 = extract<55:48>(v9636)
  t456 = extract<47:40>(v9636)
  t457 = extract<39:32>(v9636)
  t458 = extract<31:24>(v9636)
  t459 = extract<23:16>(v9636)
  t460 = extract<15:8>(v9636)
  t461 = extract<63:56>(v9707)
  t462 = extract<55:48>(v9707)
  t463 = extract<47:40>(v9707)
  t464 = extract<39:32>(v9707)
  t465 = extract<31:24>(v9707)
  t466 = extract<23:16>(v9707)
  t467 = extract<15:8>(v9707)
  t468 = extract<63:56>(v9807)
  t469 = extract<55:48>(v9807)
  t470 = extract<47:40>(v9807)
  t471 = extract<39:32>(v9807)
  t472 = extract<31:24>(v9807)
  t473 = extract<23:16>(v9807)
  t474 = extract<15:8>(v9807)
  t475 = extract<63:56>(v9834)
  t476 = extract<55:48>(v9834)
  t477 = extract<47:40>(v9834)
  t478 = extract<39:32>(v9834)
  t479 = extract<31:24>(v9834)
  t480 = extract<23:16>(v9834)
  t481 = extract<15:8>(v9834)
  t482 = extract<63:56>(v9865)
  t483 = extract<55:48>(v9865)
  t484 = extract<47:40>(v9865)
  t485 = extract<39:32>(v9865)
  t486 = extract<31:24>(v9865)
  t487 = extract<23:16>(v9865)
  t488 = extract<15:8>(v9865)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416ca9ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f362c9: mov rbp, rsp
    rbp = v2770;

    // 0x141f362d3: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141f362db: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141f362e3: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141f36327: mov rsi, rcx
    rsi = v2865;

    // 0x141f36353: add r8, rcx
    r8 = v2912;

    // 0x141f3635f: mov rcx, rdx
    rcx = v2794;

    // 0x141f36362: mov r11, rdx
    r11 = v2794;

    // 0x141f3636f: mov rdx, rsi
    rdx = v2963;

    // 0x141f36376: mov r14, rcx
    r14 = v2952;

    // 0x141f36379: mov r13, rcx
    r13 = v2952;

    // 0x141f3638a: mov rcx, r10
    rcx = v2994;

    // 0x141f36398: add rcx, rdi
    rcx = v3007;

    // 0x141f3639b: mov r8, rcx
    r8 = v3011;

    // 0x141f3639e: add rcx, rdx
    rcx = v2969;

    // 0x141f363bb: mov rbx, rcx
    rbx = v3021;

    // 0x141f363c1: add rcx, rax
    rcx = v3045;

    // 0x141f363c4: add rbx, rbx
    rbx = v3049;

    // 0x141f363c7: mov rax, rcx
    rax = v3056;

    // 0x141f363ca: sub rax, rbx
    rax = v3072;

    // 0x141f363d7: mov r15, rcx
    r15 = v3056;

    // 0x141f36404: mov r11, r13
    r11 = v2978;

    // 0x141f3641c: mov r11, rdx
    r11 = v3038;

    // 0x141f3646d: mov rsi, r13
    rsi = v2978;

    // 0x141f36470: xor rsi, rdx
    rsi = v3316;

    // 0x141f36477: mov rcx, rsi
    rcx = v3327;

    // 0x141f3647e: mov rdi, rsi
    rdi = v3327;

    // 0x141f364a3: mov rdx, r13
    rdx = v2978;

    // 0x141f364a6: xor rdx, rax
    rdx = v3385;

    // 0x141f364ad: mov rcx, rdx
    rcx = v3396;

    // 0x141f364b4: mov rsi, rdx
    rsi = v3396;

    // 0x141f364c8: mov r8, rdi
    r8 = v3381;

    // 0x141f364e2: mov rsi, r13
    rsi = v2978;

    // 0x141f364e9: xor rsi, rax
    rsi = v3454;

    // 0x141f364f0: mov rcx, rsi
    rcx = v3476;

    // 0x141f364f7: mov rdi, rsi
    rdi = v3476;

    // 0x141f3652e: mov rsi, r13
    rsi = v2978;

    // 0x141f36531: xor rsi, rdx
    rsi = v3559;

    // 0x141f36538: mov rcx, rsi
    rcx = v3570;

    // 0x141f3653f: mov rdi, rsi
    rdi = v3570;

    // 0x141f365a4: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f365cd: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141f365d8: sub r13d, eax
    r13 = t1;

    // 0x141f365db: mov r11d, eax
    r11 = t2;

    // 0x141f365de: neg r11d
    r11 = t3;

    // 0x141f365e1: and r13d, r9d
    r13 = t4;

    // 0x141f365e4: mov r10, rcx
    r10 = v3721;

    // 0x141f365e7: mov r14, rcx
    r14 = v3721;

    // 0x141f365fb: mov rcx, rax
    rcx = v3734;

    // 0x141f365fe: shr rcx, 0x17
    rcx = t5;

    // 0x141f36607: seta dil
    rdi = t6;

    // 0x141f36614: setne dl
    rdx = t7;

    // 0x141f36617: add ecx, edx
    rcx = t8;

    // 0x141f36619: mov r11d, edi
    r11 = t9;

    // 0x141f3661c: sub r11d, ecx
    r11 = t10;

    // 0x141f3661f: add r10d, r11d
    r10 = t11;

    // 0x141f36622: mov r15d, r10d
    r15 = t11;

    // 0x141f36625: shl r10, 0x17
    r10 = t12;

    // 0x141f36629: or r13, r10
    r13 = t13;

    // 0x141f3662c: neg ecx
    rcx = t14;

    // 0x141f3662e: and r15d, r9d
    r15 = t15;

    // 0x141f36631: mov r10, r14
    r10 = v3769;

    // 0x141f36638: shr rax, 0x2e
    rax = t16;

    // 0x141f3663c: mov r14, r12
    r14 = v2673;

    // 0x141f36645: seta r12b
    r12 = t17;

    // 0x141f36653: sete r8b
    r8 = t18;

    // 0x141f36657: and r8d, edi
    r8 = t19;

    // 0x141f3665a: or r8d, r12d
    r8 = t20;

    // 0x141f36668: setne dil
    rdi = t21;

    // 0x141f3666c: sete r11b
    r11 = t22;

    // 0x141f36670: and r11d, edx
    r11 = t23;

    // 0x141f36673: or r11d, edi
    r11 = t24;

    // 0x141f36676: add r11d, eax
    r11 = t25;

    // 0x141f36679: add r8d, r10d
    r8 = t26;

    // 0x141f3667c: sub r8d, r11d
    r8 = t27;

    // 0x141f3667f: shl r8, 0x2e
    r8 = t28;

    // 0x141f3668d: and r13, rax
    r13 = t29;

    // 0x141f36690: or r13, r8
    r13 = t30;

    // 0x141f3669d: mov rdi, r13
    rdi = v4054;

    // 0x141f366a0: xor rdi, rdx
    rdi = t31;

    // 0x141f366a3: imul rdi, rdx
    rdi = t32;

    // 0x141f366a7: mov rcx, rdi
    rcx = v4072;

    // 0x141f366aa: shr rcx, 0x3c
    rcx = t33;

    // 0x141f366ae: mov rax, rdi
    rax = v4072;

    // 0x141f366b1: shr rax, 0x20
    rax = t34;

    // 0x141f366b5: shr rax, cl
    rax = t35;

    // 0x141f366b8: xor rax, rdi
    rax = t36;

    // 0x141f366c5: mov r8, r13
    r8 = v4054;

    // 0x141f366c8: xor r8, rdi
    r8 = t37;

    // 0x141f366cb: imul r8, rdi
    r8 = t38;

    // 0x141f366cf: mov rcx, r8
    rcx = v4119;

    // 0x141f366d2: shr rcx, 0x3c
    rcx = t39;

    // 0x141f366d6: mov r9, r8
    r9 = v4119;

    // 0x141f366d9: shr r9, 0x20
    r9 = t40;

    // 0x141f366dd: shr r9, cl
    r9 = t41;

    // 0x141f366e0: imul rax, rdx
    rax = t42;

    // 0x141f366e4: xor r9, r8
    r9 = t43;

    // 0x141f366e7: imul r9, rdi
    r9 = t44;

    // 0x141f366eb: xor rax, r9
    rax = t45;

    // 0x141f366fa: xor rcx, rax
    rcx = t46;

    // 0x141f36701: sete dl
    rdx = t47;

    // 0x141f36712: mov r8, r13
    r8 = v4054;

    // 0x141f36715: xor r8, rax
    r8 = t48;

    // 0x141f36718: imul r8, rax
    r8 = t49;

    // 0x141f3671c: mov rcx, r8
    rcx = v4221;

    // 0x141f3671f: shr rcx, 0x3c
    rcx = t50;

    // 0x141f36723: mov r10, r8
    r10 = v4221;

    // 0x141f36726: shr r10, 0x20
    r10 = t51;

    // 0x141f3672a: shr r10, cl
    r10 = t52;

    // 0x141f3672d: xor r10, r8
    r10 = t53;

    // 0x141f36730: imul r10, rax
    r10 = t54;

    // 0x141f36734: xor r10, r9
    r10 = t55;

    // 0x141f36745: xor rax, r10
    rax = t56;

    // 0x141f36751: sete al
    rax = t57;

    // 0x141f36754: and eax, edx
    rax = t58;

    // 0x141f36756: mov edi, eax
    rdi = t58;

    // 0x141f36765: mov rdx, r13
    rdx = v4054;

    // 0x141f36768: xor rdx, rax
    rdx = t59;

    // 0x141f3676b: imul rdx, rax
    rdx = t60;

    // 0x141f3676f: mov rcx, rdx
    rcx = v4331;

    // 0x141f36772: shr rcx, 0x3c
    rcx = t61;

    // 0x141f36776: mov r8, rdx
    r8 = v4331;

    // 0x141f36779: shr r8, 0x20
    r8 = t62;

    // 0x141f3677d: shr r8, cl
    r8 = t63;

    // 0x141f36780: xor r8, rdx
    r8 = t64;

    // 0x141f36783: imul r8, rax
    r8 = t65;

    // 0x141f36787: xor r8, r9
    r8 = t66;

    // 0x141f36799: setne cl
    rcx = t67;

    // 0x141f367a5: sete al
    rax = t68;

    // 0x141f367ab: mov r15d, edi
    r15 = t58;

    // 0x141f367ae: and r15d, eax
    r15 = t69;

    // 0x141f367b1: imul r15, rsi
    r15 = t70;

    // 0x141f367b5: add r15, rbx
    r15 = t71;

    // 0x141f367cd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x141f367d4: mov rsi, r13
    rsi = v4454;

    // 0x141f367da: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x141f367e8: imul eax, eax, 0x5f7391d1
    rax = t72;

    // 0x141f367f3: and eax, ecx
    rax = t73;

    // 0x141f367ff: mov r10, rax
    r10 = v4493;

    // 0x141f36802: xor r10, r8
    r10 = t74;

    // 0x141f36805: imul r10, r8
    r10 = t75;

    // 0x141f36809: mov rcx, r10
    rcx = v4511;

    // 0x141f3680c: shr rcx, 0x3c
    rcx = t76;

    // 0x141f36810: mov r11, r10
    r11 = v4511;

    // 0x141f36813: shr r11, 0x20
    r11 = t77;

    // 0x141f36817: shr r11, cl
    r11 = t78;

    // 0x141f36827: xor r11, r10
    r11 = t79;

    // 0x141f3682a: imul r11, r8
    r11 = t80;

    // 0x141f36838: mov r8, rax
    r8 = v4493;

    // 0x141f3683b: xor r8, rsi
    r8 = t81;

    // 0x141f3683e: imul r8, rsi
    r8 = t82;

    // 0x141f36842: mov rcx, r8
    rcx = v4572;

    // 0x141f36845: shr rcx, 0x3c
    rcx = t83;

    // 0x141f36849: mov r10, r8
    r10 = v4572;

    // 0x141f3684c: shr r10, 0x20
    r10 = t84;

    // 0x141f36850: shr r10, cl
    r10 = t85;

    // 0x141f36853: xor r10, r8
    r10 = t86;

    // 0x141f36856: imul r10, rsi
    r10 = t87;

    // 0x141f3686d: xor r10, r11
    r10 = t88;

    // 0x141f36880: sete r12b
    r12 = t89;

    // 0x141f36899: mov r8, rax
    r8 = v4493;

    // 0x141f3689c: xor r8, rsi
    r8 = t90;

    // 0x141f3689f: imul r8, rsi
    r8 = t91;

    // 0x141f368a3: mov rcx, r8
    rcx = v4692;

    // 0x141f368a6: shr rcx, 0x3c
    rcx = t92;

    // 0x141f368aa: mov r10, r8
    r10 = v4692;

    // 0x141f368ad: shr r10, 0x20
    r10 = t93;

    // 0x141f368b1: shr r10, cl
    r10 = t94;

    // 0x141f368b4: xor r10, r8
    r10 = t95;

    // 0x141f368b7: imul r10, rsi
    r10 = t96;

    // 0x141f368bb: xor r10, r11
    r10 = t97;

    // 0x141f368be: mov rdx, r11
    rdx = v4557;

    // 0x141f368d7: sete sil
    rsi = t98;

    // 0x141f368ec: mov r8, rax
    r8 = v4493;

    // 0x141f368ef: xor r8, rbx
    r8 = t99;

    // 0x141f368f2: imul r8, rbx
    r8 = t100;

    // 0x141f368f6: mov rcx, r8
    rcx = v4793;

    // 0x141f368f9: shr rcx, 0x3c
    rcx = t101;

    // 0x141f368fd: mov r10, r8
    r10 = v4793;

    // 0x141f36900: shr r10, 0x20
    r10 = t102;

    // 0x141f36904: shr r10, cl
    r10 = t103;

    // 0x141f3690e: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x141f36918: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x141f36923: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x141f3692e: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x141f3693c: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x141f3694a: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x141f36958: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x141f36970: mov r11, qword ptr [rbp - 0x120]
    r11 = v3356;

    // 0x141f36977: mov rax, qword ptr [rbp - 0x70]
    rax = v2931;

    // 0x141f3697f: xor r10, r8
    r10 = t104;

    // 0x141f36982: imul r10, rbx
    r10 = t105;

    // 0x141f36986: mov ecx, esi
    rcx = t106;

    // 0x141f36988: and cl, r12b
    rcx = t107;

    // 0x141f3698b: xor r10, rdx
    r10 = t108;

    // 0x141f369a0: sete al
    rax = t109;

    // 0x141f369a9: movzx esi, cl
    rsi = t110;

    // 0x141f369ac: and esi, eax
    rsi = t111;

    // 0x141f369b0: mov rax, qword ptr [rbp - 0x38]
    rax = v4281;

    // 0x141f369b4: or rax, qword ptr [rbp - 0x68]
    rax = t112;

    // 0x141f369b8: setne cl
    rcx = t113;

    // 0x141f369bb: mov r8, rcx
    r8 = v5018;

    // 0x141f369c2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4618;

    // 0x141f369d6: or rsi, qword ptr [rbp - 0x50]
    rsi = t114;

    // 0x141f369da: or rsi, r8
    rsi = t115;

    // 0x141f369dd: imul rdi, rsi
    rdi = t116;

    // 0x141f369e1: add rcx, rdi
    rcx = t117;

    // 0x141f36a12: imul rdi, rsi
    rdi = t118;

    // 0x141f36a16: add rdx, rdi
    rdx = t119;

    // 0x141f36a2b: mov r13, qword ptr [rbp - 0x28]
    r13 = v2865;

    // 0x141f36a4e: mov rdi, r8
    rdi = v5157;

    // 0x141f36a51: mov r10, r8
    r10 = v5157;

    // 0x141f36a6e: or rax, rdi
    rax = v5176;

    // 0x141f36a74: mov r8, r10
    r8 = v5185;

    // 0x141f36a9c: mov r11, r10
    r11 = v5185;

    // 0x141f36a9f: xor r10, r9
    r10 = v5285;

    // 0x141f36aa6: mov rcx, r10
    rcx = v5296;

    // 0x141f36aad: mov rdi, r10
    rdi = v5296;

    // 0x141f36ab7: or rax, r8
    rax = v5278;

    // 0x141f36acb: mov r9, r11
    r9 = v5287;

    // 0x141f36ace: xor r9, r8
    r9 = v5343;

    // 0x141f36ad5: mov rcx, r9
    rcx = v5354;

    // 0x141f36adc: mov r10, r9
    r10 = v5354;

    // 0x141f36b1f: mov r8, r11
    r8 = v5287;

    // 0x141f36b26: xor r8, rdi
    r8 = v5445;

    // 0x141f36b2d: mov rcx, r8
    rcx = v5467;

    // 0x141f36b34: mov r9, r8
    r9 = v5467;

    // 0x141f36b62: mov r12, rdi
    r12 = v5542;

    // 0x141f36b73: mov r8, r11
    r8 = v5287;

    // 0x141f36b76: xor r8, rdi
    r8 = v5557;

    // 0x141f36b7d: mov rcx, r8
    rcx = v5568;

    // 0x141f36b84: mov r9, r8
    r9 = v5568;

    // 0x141f36bbe: or rcx, rsi
    rcx = t120;

    // 0x141f36bc1: imul rcx, r15
    rcx = t121;

    // 0x141f36bc5: add rcx, rax
    rcx = t122;

    // 0x141f36bf6: mov r14, rsi
    r14 = v5673;

    // 0x141f36cdd: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2978;

    // 0x141f36ce1: xor rsi, rdx
    rsi = v6121;

    // 0x141f36ce8: mov rcx, rsi
    rcx = v6132;

    // 0x141f36cef: mov rdi, rsi
    rdi = v6132;

    // 0x141f36d2e: mov rcx, qword ptr [rbp - 8]
    rcx = v2796;

    // 0x141f36d32: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2865;

    // 0x141f36d49: sub rdx, rax
    rdx = v6247;

    // 0x141f36d50: mov rdi, rdx
    rdi = v6257;

    // 0x141f36d5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v4054;

    // 0x141f36d61: xor r8, rdx
    r8 = t123;

    // 0x141f36d64: imul r8, rdx
    r8 = t124;

    // 0x141f36d68: mov rcx, r8
    rcx = v6274;

    // 0x141f36d6b: shr rcx, 0x3c
    rcx = t125;

    // 0x141f36d6f: mov r9, r8
    r9 = v6274;

    // 0x141f36d72: shr r9, 0x20
    r9 = t126;

    // 0x141f36d76: shr r9, cl
    r9 = t127;

    // 0x141f36d79: add rdi, rax
    rdi = v6221;

    // 0x141f36d80: xor r9, r8
    r9 = t128;

    // 0x141f36d83: imul r9, rdx
    r9 = t129;

    // 0x141f36d87: xor r9, qword ptr [rbp - 0x20]
    r9 = t130;

    // 0x141f36d8f: sub r9, rdi
    r9 = v6333;

    // 0x141f36da3: add rcx, r9
    rcx = t131;

    // 0x141f36da6: mov eax, dword ptr [rbp - 0x48]
    rax = t58;

    // 0x141f36dc0: mov r8, r14
    r8 = v5723;

    // 0x141f36dee: mov r10, r8
    r10 = v6429;

    // 0x141f36e9e: mov rdi, rdx
    rdi = v6727;

    // 0x141f36ed8: or r14, r12
    r14 = v6895;

    // 0x141f36eef: or rdx, rcx
    rdx = v6920;

    // 0x141f36efc: mov r8, rdx
    r8 = v6927;

    // 0x141f36eff: xor r8, rdi
    r8 = v6934;

    // 0x141f36f06: mov rcx, r8
    rcx = v6945;

    // 0x141f36f0d: mov rsi, r8
    rsi = v6945;

    // 0x141f36f21: mov rbx, rdx
    rbx = v6927;

    // 0x141f36f24: xor rbx, r10
    rbx = v6974;

    // 0x141f36f2b: mov rcx, rbx
    rcx = v6985;

    // 0x141f36f32: mov rax, rbx
    rax = v6985;

    // 0x141f36f64: mov r8, rdx
    r8 = v6927;

    // 0x141f36f67: xor r8, rsi
    r8 = v7052;

    // 0x141f36f6e: mov rcx, r8
    rcx = v7063;

    // 0x141f36f75: mov r10, r8
    r10 = v7063;

    // 0x141f36f96: or rsi, rdi
    rsi = v7045;

    // 0x141f36fa3: xor rdx, rdi
    rdx = v7126;

    // 0x141f36faa: mov rcx, rdx
    rcx = v7135;

    // 0x141f36fb1: mov r8, rdx
    r8 = v7135;

    // 0x141f36fea: or rax, rsi
    rax = v7119;

    // 0x141f36ffd: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6414;

    // 0x141f37004: mov rax, qword ptr [rbp - 0xa8]
    rax = v6351;

    // 0x141f3700b: sub rax, r14
    rax = v7259;

    // 0x141f37018: add rdx, rax
    rdx = t132;

    // 0x141f3701b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5542;

    // 0x141f3702f: mov r15, qword ptr [rbp - 0x68]
    r15 = v5287;

    // 0x141f37033: mov rsi, r15
    rsi = v7290;

    // 0x141f37036: xor rsi, rax
    rsi = v7288;

    // 0x141f3703d: mov rcx, rsi
    rcx = v7301;

    // 0x141f37044: mov r8, rsi
    r8 = v7301;

    // 0x141f37072: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4769;

    // 0x141f37079: and esi, dword ptr [rbp - 0x2c]
    rsi = t133;

    // 0x141f37080: mov rcx, qword ptr [rbp - 8]
    rcx = v2796;

    // 0x141f37090: mov rax, qword ptr [rbp - 0x20]
    rax = v6333;

    // 0x141f37097: mov rcx, r8
    rcx = v7359;

    // 0x141f3709a: mov r13, qword ptr [rbp - 0x18]
    r13 = v6303;

    // 0x141f3709e: sub rcx, r13
    rcx = v7418;

    // 0x141f370a1: add rcx, rax
    rcx = t134;

    // 0x141f370a4: mov r9, rax
    r9 = v7414;

    // 0x141f370ae: sub rcx, r14
    rcx = v7430;

    // 0x141f370b1: sub rcx, rdx
    rcx = v7451;

    // 0x141f370be: add rax, rcx
    rax = t135;

    // 0x141f370c1: mov rcx, rsi
    rcx = v7380;

    // 0x141f370c4: and ecx, dword ptr [rbp - 0xe8]
    rcx = t136;

    // 0x141f370ca: mov esi, dword ptr [rbp - 0x60]
    rsi = t137;

    // 0x141f370cf: mov r10, rdi
    r10 = v7490;

    // 0x141f370d6: and ecx, esi
    rcx = t138;

    // 0x141f370d8: mov r8, rcx
    r8 = v7511;

    // 0x141f370e5: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4493;

    // 0x141f370ec: xor rdi, rsi
    rdi = t139;

    // 0x141f370ef: imul rdi, rsi
    rdi = t140;

    // 0x141f370f3: mov rcx, rdi
    rcx = v7531;

    // 0x141f370f6: shr rcx, 0x3c
    rcx = t141;

    // 0x141f370fa: mov rbx, rdi
    rbx = v7531;

    // 0x141f370fd: shr rbx, 0x20
    rbx = t142;

    // 0x141f37101: shr rbx, cl
    rbx = t143;

    // 0x141f37107: mov r11, r8
    r11 = v7560;

    // 0x141f37111: xor rbx, rdi
    rbx = t144;

    // 0x141f37114: imul rbx, rsi
    rbx = t145;

    // 0x141f37118: xor rbx, qword ptr [rbp - 0xf8]
    rbx = t146;

    // 0x141f3712a: mov rsi, rbx
    rsi = v7591;

    // 0x141f3712d: sub rsi, r13
    rsi = v7613;

    // 0x141f37130: add rsi, r9
    rsi = t147;

    // 0x141f37133: sub rsi, r14
    rsi = v7623;

    // 0x141f37136: mov r13, r14
    r13 = v7257;

    // 0x141f37139: sub rsi, rdx
    rsi = v7631;

    // 0x141f3713c: sub rsi, rax
    rsi = v7641;

    // 0x141f37149: mov r8, r15
    r8 = v7290;

    // 0x141f3714c: xor r8, rdi
    r8 = v7657;

    // 0x141f37153: mov rcx, r8
    rcx = v7668;

    // 0x141f3715a: mov r10, r8
    r10 = v7668;

    // 0x141f3716e: add r9, rsi
    r9 = t148;

    // 0x141f37182: mov rdi, r15
    rdi = v7290;

    // 0x141f37185: xor rdi, rsi
    rdi = v7718;

    // 0x141f3718c: mov rcx, rdi
    rcx = v7729;

    // 0x141f37193: mov r8, rdi
    r8 = v7729;

    // 0x141f371be: mov r8, r15
    r8 = v7290;

    // 0x141f371c1: xor r8, rdi
    r8 = v7785;

    // 0x141f371c8: mov rcx, r8
    rcx = v7796;

    // 0x141f371cf: mov rbx, r8
    rbx = v7796;

    // 0x141f37204: mov rdi, r15
    rdi = v7290;

    // 0x141f37207: xor rdi, rsi
    rdi = v7865;

    // 0x141f3720e: mov rcx, rdi
    rcx = v7876;

    // 0x141f37215: mov r8, rdi
    r8 = v7876;

    // 0x141f3721f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5675;

    // 0x141f3723f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2865;

    // 0x141f37265: mov r11, rdi
    r11 = v7961;

    // 0x141f37276: mov rdi, r15
    rdi = v7290;

    // 0x141f37279: xor rdi, rsi
    rdi = v7981;

    // 0x141f37280: mov rcx, rdi
    rcx = v7992;

    // 0x141f37287: mov r8, rdi
    r8 = v7992;

    // 0x141f372a2: mov rcx, r8
    rcx = v8032;

    // 0x141f372a5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6303;

    // 0x141f372a9: sub rcx, r8
    rcx = v8050;

    // 0x141f372ac: sub rcx, r13
    rcx = v8054;

    // 0x141f372af: sub rcx, rdx
    rcx = v8062;

    // 0x141f372b2: sub rcx, rax
    rcx = v8070;

    // 0x141f372b5: sub rcx, r9
    rcx = v8078;

    // 0x141f372c5: mov rcx, r8
    rcx = v8052;

    // 0x141f372c8: add rcx, qword ptr [rbp - 0x150]
    rcx = v4833;

    // 0x141f372cf: add rcx, r13
    rcx = v8106;

    // 0x141f372d2: add rcx, rdx
    rcx = v8114;

    // 0x141f372d5: add rcx, rax
    rcx = v8122;

    // 0x141f372d8: add rcx, r9
    rcx = v8130;

    // 0x141f372ec: add r15, rsi
    r15 = v8148;

    // 0x141f372f6: mov rax, qword ptr [rbp - 0xc8]
    rax = v6789;

    // 0x141f37301: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6677;

    // 0x141f37308: or rcx, rax
    rcx = v8181;

    // 0x141f37318: mov rax, qword ptr [rbp - 0xc0]
    rax = v6858;

    // 0x141f37323: or rcx, rax
    rcx = v8208;

    // 0x141f3733e: mov rax, qword ptr [rbp - 0x110]
    rax = v6193;

    // 0x141f37348: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6229;

    // 0x141f37353: add rcx, rax
    rcx = v8230;

    // 0x141f3735a: mov rax, qword ptr [rbp - 0x20]
    rax = v6333;

    // 0x141f3735e: sub rax, rcx
    rax = t149;

    // 0x141f3736b: add rcx, rax
    rcx = t150;

    // 0x141f3736e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6396;

    // 0x141f3737a: sub rax, rcx
    rax = v8267;

    // 0x141f37387: add rdi, rax
    rdi = t151;

    // 0x141f3738a: mov r13, qword ptr [rbp - 0x38]
    r13 = v5018;

    // 0x141f3738e: or r13, qword ptr [rbp - 0x88]
    r13 = t152;

    // 0x141f37395: mov rsi, r13
    rsi = v8322;

    // 0x141f37398: or rsi, qword ptr [rbp - 0x50]
    rsi = t153;

    // 0x141f3739c: mov rcx, r9
    rcx = v8285;

    // 0x141f3739f: or rcx, rbx
    rcx = v8240;

    // 0x141f373a2: mov rax, qword ptr [rbp - 0x130]
    rax = v4472;

    // 0x141f373b4: sub rdx, rax
    rdx = t154;

    // 0x141f373cc: add rdx, rax
    rdx = v8364;

    // 0x141f373da: mov rax, qword ptr [rbp - 0x120]
    rax = v3356;

    // 0x141f373e1: mov r10, rax
    r10 = v8412;

    // 0x141f373e4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3631;

    // 0x141f373fd: mov r14, qword ptr [rbp - 0x80]
    r14 = v2978;

    // 0x141f37416: add r11, r8
    r11 = v8447;

    // 0x141f3742b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6429;

    // 0x141f37433: add r10, r8
    r10 = v8447;

    // 0x141f37436: sub r10, r11
    r10 = v8486;

    // 0x141f3744f: add rax, r8
    rax = v8447;

    // 0x141f37452: sub rax, r11
    rax = v8523;

    // 0x141f37455: sub rax, r10
    rax = v8531;

    // 0x141f37460: mov r10d, esi
    r10 = t155;

    // 0x141f37463: or rsi, r12
    rsi = v8331;

    // 0x141f37466: mov r11, rsi
    r11 = v8565;

    // 0x141f3747f: mov rsi, rdx
    rsi = v8416;

    // 0x141f3748c: add rax, rcx
    rax = v8597;

    // 0x141f3749a: sub rcx, rax
    rcx = v8591;

    // 0x141f374a7: add rax, rcx
    rax = v8630;

    // 0x141f374b5: sub rcx, rax
    rcx = v8622;

    // 0x141f374c9: add rax, rcx
    rax = v8674;

    // 0x141f374d7: or r12, r9
    r12 = v8285;

    // 0x141f374eb: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3721;

    // 0x141f374fd: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3919;

    // 0x141f37507: mov rax, qword ptr [rbp - 0x140]
    rax = v4898;

    // 0x141f3750e: mov r15, qword ptr [rbp - 0x118]
    r15 = v4846;

    // 0x141f37515: sub r15, rax
    r15 = t156;

    // 0x141f37523: mov rdx, rsi
    rdx = v8595;

    // 0x141f37526: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4872;

    // 0x141f3753f: imul rsi, rcx
    rsi = t157;

    // 0x141f37555: add rsi, rcx
    rsi = v8795;

    // 0x141f37563: or rbx, qword ptr [rbp - 8]
    rbx = v7961;

    // 0x141f37567: or rbx, qword ptr [rbp - 0x90]
    rbx = v7560;

    // 0x141f3756e: or rbx, qword ptr [rbp - 0x10]
    rbx = v7490;

    // 0x141f37572: or rbx, r12
    rbx = v8699;

    // 0x141f3757c: mov rdx, r15
    rdx = v8751;

    // 0x141f37583: add rdx, rax
    rdx = v8747;

    // 0x141f3758a: or r13d, dword ptr [rbp - 0x50]
    r13 = t158;

    // 0x141f3758e: or r13d, dword ptr [rbp - 0x58]
    r13 = t158;

    // 0x141f37598: or eax, r13d
    rax = t159;

    // 0x141f3759b: and r10d, eax
    r10 = t160;

    // 0x141f375bf: add rdi, r8
    rdi = v8447;

    // 0x141f375c2: add rsi, r8
    rsi = v8447;

    // 0x141f375c5: mov al, byte ptr [rbp - 0x2c]
    rax = t161;

    // 0x141f375c8: not al
    rax = t162;

    // 0x141f375d2: or r10, qword ptr [rbp - 0x88]
    r10 = v2835;

    // 0x141f375e3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5287;

    // 0x141f375e7: mov r14, rbx
    r14 = v8997;

    // 0x141f375ea: xor r14, r8
    r14 = v8995;

    // 0x141f375f1: mov rcx, r14
    rcx = v9008;

    // 0x141f375f8: mov r15, r14
    r15 = v9008;

    // 0x141f375ff: shr r15, cl
    r15 = v9023;

    // 0x141f3760c: mov rdx, rbx
    rdx = v8997;

    // 0x141f3760f: xor rdx, r13
    rdx = v9037;

    // 0x141f37616: mov rcx, rdx
    rcx = v9048;

    // 0x141f3761d: mov rax, rdx
    rax = v9048;

    // 0x141f37653: mov r9, qword ptr [rbp - 0x178]
    r9 = v4911;

    // 0x141f3765a: sub r9, rbx
    r9 = v9121;

    // 0x141f3765d: mov r12, r11
    r12 = v8572;

    // 0x141f37660: imul r12, r9
    r12 = t163;

    // 0x141f37664: mov r11, r9
    r11 = v9123;

    // 0x141f37667: sub rax, rbx
    rax = v9117;

    // 0x141f3766a: sub rax, r12
    rax = t164;

    // 0x141f3767b: add r14, rax
    r14 = t165;

    // 0x141f3767e: mov rax, qword ptr [rbp - 0xf0]
    rax = v7359;

    // 0x141f37685: mov r13, qword ptr [rbp - 0x28]
    r13 = v8246;

    // 0x141f3768c: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7414;

    // 0x141f37693: add rax, r9
    rax = t166;

    // 0x141f37696: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8287;

    // 0x141f3769a: sub rax, rcx
    rax = v9190;

    // 0x141f3769d: mov r8, qword ptr [rbp - 0x38]
    r8 = v8574;

    // 0x141f376a1: sub rax, r8
    rax = v9200;

    // 0x141f376ae: add r15, rax
    r15 = t167;

    // 0x141f376b1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7591;

    // 0x141f376b8: sub rdx, r13
    rdx = t168;

    // 0x141f376bb: add rdx, r9
    rdx = t169;

    // 0x141f376be: mov rax, qword ptr [rbp - 0x10]
    rax = v7490;

    // 0x141f376c6: sub rdx, rcx
    rdx = v9238;

    // 0x141f376c9: sub rdx, r8
    rdx = v9252;

    // 0x141f376cc: sub rdx, r15
    rdx = v9260;

    // 0x141f376d9: add r9, rdx
    r9 = t170;

    // 0x141f376dc: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4859;

    // 0x141f376e3: sub rdx, rbx
    rdx = v9286;

    // 0x141f376e6: mov r8, rax
    r8 = v9246;

    // 0x141f376e9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7560;

    // 0x141f376f0: or r8, rcx
    r8 = v9298;

    // 0x141f376f7: mov r8, qword ptr [rbp - 8]
    r8 = v7961;

    // 0x141f376fb: or r10, r8
    r10 = v8988;

    // 0x141f376fe: or r10, rcx
    r10 = v9320;

    // 0x141f3770c: or rcx, r8
    rcx = v9318;

    // 0x141f3770f: mov r8, qword ptr [rbp - 0x20]
    r8 = v8463;

    // 0x141f37713: sub rdi, r8
    rdi = v8959;

    // 0x141f37716: mov r13, qword ptr [rbp - 0x18]
    r13 = v8502;

    // 0x141f3771a: sub rdi, r13
    rdi = v9358;

    // 0x141f3771d: mov r9, qword ptr [rbp - 0x60]
    r9 = v8547;

    // 0x141f37721: sub rdi, r9
    rdi = v9368;

    // 0x141f37728: sub rsi, r8
    rsi = v8967;

    // 0x141f3772b: sub rsi, r13
    rsi = v9390;

    // 0x141f3772e: sub rsi, r9
    rsi = v9398;

    // 0x141f37731: sub rsi, rdi
    rsi = v9406;

    // 0x141f3773c: sub r11, r12
    r11 = t171;

    // 0x141f3773f: sub r11, r14
    r11 = v9430;

    // 0x141f37746: mov r8, rcx
    r8 = v9349;

    // 0x141f37749: or r8, rax
    r8 = v9246;

    // 0x141f3774c: mov rax, qword ptr [rbp - 0x58]
    rax = v8929;

    // 0x141f37750: or rax, r8
    rax = v9459;

    // 0x141f37753: imul rax, rdx
    rax = t172;

    // 0x141f37757: add rax, rbx
    rax = v9468;

    // 0x141f3775a: mov r9, qword ptr [rbp - 0x138]
    r9 = v3919;

    // 0x141f37765: mov r13, qword ptr [rbp - 0x158]
    r13 = v3721;

    // 0x141f3776c: mov rax, qword ptr [rbp - 0x170]
    rax = v5138;

    // 0x141f37776: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8759;

    // 0x141f3777d: sub rax, rcx
    rax = v9497;

    // 0x141f37780: mov r12, qword ptr [rbp - 0x168]
    r12 = v8699;

    // 0x141f37787: mov rdx, r12
    rdx = v9515;

    // 0x141f3778a: or rdx, qword ptr [rbp - 0x50]
    rdx = v9300;

    // 0x141f37792: add rdx, rcx
    rdx = v9505;

    // 0x141f37795: add r13, rdx
    r13 = v9493;

    // 0x141f377a0: add rdx, r13
    rdx = v9538;

    // 0x141f377b6: add rdx, qword ptr [rbp - 0x148]
    rdx = v4872;

    // 0x141f377bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8824;

    // 0x141f377c4: add rdx, rcx
    rdx = v9583;

    // 0x141f377c7: mov rax, qword ptr [rbp - 0x78]
    rax = v8801;

    // 0x141f377cb: sub rax, rcx
    rax = v9601;

    // 0x141f377ce: or r10, qword ptr [rbp - 0x10]
    r10 = v9327;

    // 0x141f377d2: or r10, r12
    r10 = v9611;

    // 0x141f377d5: or r12, r8
    r12 = v9452;

    // 0x141f377dc: add r12, rdx
    r12 = v9593;

    // 0x141f377e6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8349;

    // 0x141f377fb: mov r13, qword ptr [rbp - 0x130]
    r13 = v4472;

    // 0x141f37802: add rdx, r13
    rdx = v9663;

    // 0x141f37805: imul r13, rax
    r13 = t173;

    // 0x141f37809: add r13, qword ptr [rbp - 0xe8]
    r13 = v9673;

    // 0x141f37810: mov rax, qword ptr [rbp - 0xd8]
    rax = v8397;

    // 0x141f37817: add rdx, rax
    rdx = v9665;

    // 0x141f3781a: sub r13, rax
    r13 = v9677;

    // 0x141f37821: add r13, rdx
    r13 = v9687;

    // 0x141f3783d: add rcx, qword ptr [rbp - 0x120]
    rcx = v3356;

    // 0x141f37844: add rcx, qword ptr [rbp - 0x20]
    rcx = v9732;

    // 0x141f37848: add rcx, qword ptr [rbp - 0x18]
    rcx = v9740;

    // 0x141f3784c: add rcx, qword ptr [rbp - 0x60]
    rcx = v9748;

    // 0x141f37850: add rcx, rdi
    rcx = v9756;

    // 0x141f37853: add rsi, rcx
    rsi = v9764;

    // 0x141f37867: imul rcx, r10
    rcx = v9791;

    // 0x141f37878: imul rdx, qword ptr [rbp - 0x188]
    rdx = v4885;

    // 0x141f37891: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4898;

    // 0x141f37898: imul rcx, rdx
    rcx = t174;

    // 0x141f378a4: add rcx, rdx
    rcx = v9824;

    // 0x141f378ae: mov rax, qword ptr [rbp - 0x80]
    rax = v9133;

    // 0x141f378b2: lea rcx, [rax + rbx]
    rcx = v9853;

    // 0x141f378b6: add rcx, r14
    rcx = v9855;

    // 0x141f378b9: add r11, rcx
    r11 = v9857;

    // 0x141f378c3: mov rax, qword ptr [rbp - 0xf8]
    rax = v8032;

    // 0x141f378ca: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8246;

    // 0x141f378d1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8287;

    // 0x141f378d5: sub rax, rdx
    rax = v9888;

    // 0x141f378d8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8574;

    // 0x141f378dc: sub rax, rsi
    rax = v9898;

    // 0x141f378df: sub rax, r15
    rax = v9908;

    // 0x141f378e2: mov r8, qword ptr [rbp - 0x88]
    r8 = v9334;

    // 0x141f378e9: sub rax, r8
    rax = v9916;

    // 0x141f378f9: mov rax, rdi
    rax = v9886;

    // 0x141f37903: add rax, rdx
    rax = v9946;

    // 0x141f37906: add rax, rsi
    rax = v9954;

    // 0x141f37909: add rax, r15
    rax = v9962;

    // 0x141f3790c: add rax, r8
    rax = v9970;

    // 0x141f3790f: mov rdx, rax
    rdx = v9978;

    // 0x141f3791f: mov rdi, qword ptr [rbp - 8]
    rdi = v7961;

    // 0x141f37927: add rax, rcx
    rax = v9990;

    // 0x141f37931: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8684;

    // 0x141f37938: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8655;

    // 0x141f3793f: sub rcx, rsi
    rcx = v10025;

    // 0x141f3794c: add rax, rcx
    rax = v10035;

    // 0x141f37954: sub rcx, rax
    rcx = v10027;

    // 0x141f37957: mov rdx, rcx
    rdx = v10049;

    // 0x141f37964: add rcx, rdx
    rcx = v10059;

    // 0x141f3796b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8607;

    // 0x141f37972: add rdx, qword ptr [rbp - 0x190]
    rdx = v3692;

    // 0x141f37979: add rdx, qword ptr [rbp - 0xc0]
    rdx = v10075;

    // 0x141f37980: add rdx, rsi
    rdx = v10083;

    // 0x141f37983: add rdx, rax
    rdx = v10091;

    // 0x141f37986: add rdx, rcx
    rdx = v10099;

    // 0x141f3799d: mov r12, r9
    r12 = v9480;

    // 0x141f379a7: pop rbp
    rbp = v2057;

    // 0x1404011aa: mov rsp, r12
    rsp = v10133;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8884;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9472;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9558;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9636;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9772;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9807;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v9834;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9865;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404011ba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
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
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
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

    // 0x14048f71d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416ca9bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416ca9d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f362c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f362eb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x141f36308: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6d4561fc806c12e3;

    // 0x141f3630e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2835;

    // 0x141f36321: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6d4561fc806c12e4;

    // 0x141f3632a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x141f3634f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x141f36356: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2931;

    // 0x141f363e6: cmp rax, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36426: cmp rdi, r8
    *(bytes<0>*)<sym> = v3007;

    // 0x141f3642d: cmp rdx, r8
    *(bytes<0>*)<sym> = v3038;

    // 0x141f3644c: cmp ecx, 0xc390835
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3648b: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x6c;
    *(uint8_t*)0x7fff001fed16 = 0xa9;
    *(uint8_t*)0x7fff001fed15 = 0xea;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0x21;
    *(uint8_t*)0x7fff001fed11 = 0x6;
    *(uint64_t*)0x7fff001fed10 = v3356;

    // 0x141f364e5: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2978;

    // 0x141f3650b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3443;

    // 0x141f3655d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x66db2a45a90d594f;

    // 0x141f3656a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3631;

    // 0x141f365ac: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v3692;

    // 0x141f365d8: sub r13d, eax
    *(bytes<0>*)<sym> = t259;

    // 0x141f365db: mov r11d, eax
    *(bytes<0>*)<sym> = t260;

    // 0x141f365de: neg r11d
    *(bytes<0>*)<sym> = t261;

    // 0x141f365e1: and r13d, r9d
    *(bytes<0>*)<sym> = t262;

    // 0x141f365ea: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3721;

    // 0x141f36604: cmp edx, r13d
    *(bytes<0>*)<sym> = t263;

    // 0x141f3660d: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t264;

    // 0x141f36617: add ecx, edx
    *(bytes<0>*)<sym> = t265;

    // 0x141f36619: mov r11d, edi
    *(bytes<0>*)<sym> = t266;

    // 0x141f3661c: sub r11d, ecx
    *(bytes<0>*)<sym> = t267;

    // 0x141f3661f: add r10d, r11d
    *(bytes<0>*)<sym> = t268;

    // 0x141f3662c: neg ecx
    *(bytes<0>*)<sym> = t269;

    // 0x141f3662e: and r15d, r9d
    *(bytes<0>*)<sym> = t270;

    // 0x141f36642: cmp r8d, r15d
    *(bytes<0>*)<sym> = t271;

    // 0x141f3664c: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t272;

    // 0x141f36657: and r8d, edi
    *(bytes<0>*)<sym> = t273;

    // 0x141f3665a: or r8d, r12d
    *(bytes<0>*)<sym> = t274;

    // 0x141f36662: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t275;

    // 0x141f36670: and r11d, edx
    *(bytes<0>*)<sym> = t276;

    // 0x141f36673: or r11d, edi
    *(bytes<0>*)<sym> = t277;

    // 0x141f36676: add r11d, eax
    *(bytes<0>*)<sym> = t278;

    // 0x141f36679: add r8d, r10d
    *(bytes<0>*)<sym> = t279;

    // 0x141f3667c: sub r8d, r11d
    *(bytes<0>*)<sym> = t280;

    // 0x141f366fd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v4179;

    // 0x141f3670e: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t288;
    *(uint8_t*)0x7fff001fee1e = t289;
    *(uint8_t*)0x7fff001fee1d = t290;
    *(uint8_t*)0x7fff001fee1c = t291;
    *(uint8_t*)0x7fff001fee1b = t292;
    *(uint8_t*)0x7fff001fee1a = t293;
    *(uint8_t*)0x7fff001fee19 = t294;
    *(uint64_t*)0x7fff001fee18 = v4054;

    // 0x141f36737: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t295;
    *(uint8_t*)0x7fff001fee16 = t296;
    *(uint8_t*)0x7fff001fee15 = t297;
    *(uint8_t*)0x7fff001fee14 = t298;
    *(uint8_t*)0x7fff001fee13 = t299;
    *(uint8_t*)0x7fff001fee12 = t300;
    *(uint8_t*)0x7fff001fee11 = t301;
    *(uint64_t*)0x7fff001fee10 = v4159;

    // 0x141f36748: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t302;
    *(uint8_t*)0x7fff001fedfe = t303;
    *(uint8_t*)0x7fff001fedfd = t304;
    *(uint8_t*)0x7fff001fedfc = t305;
    *(uint8_t*)0x7fff001fedfb = t306;
    *(uint8_t*)0x7fff001fedfa = t307;
    *(uint8_t*)0x7fff001fedf9 = t308;
    *(uint64_t*)0x7fff001fedf8 = v4281;

    // 0x141f36754: and eax, edx
    *(bytes<0>*)<sym> = t309;

    // 0x141f36758: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t310;
    *(uint8_t*)0x7fff001fedea = t311;
    *(uint8_t*)0x7fff001fede9 = t312;
    *(uint32_t*)0x7fff001fede8 = v4303;

    // 0x141f36796: cmp r8, rax
    *(bytes<0>*)<sym> = t313;

    // 0x141f3679c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4395;

    // 0x141f367a8: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = t314;

    // 0x141f367ae: and r15d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x141f367e1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t316;
    *(uint8_t*)0x7fff001fed06 = t317;
    *(uint8_t*)0x7fff001fed05 = t318;
    *(uint8_t*)0x7fff001fed04 = t319;
    *(uint8_t*)0x7fff001fed03 = t320;
    *(uint8_t*)0x7fff001fed02 = t321;
    *(uint8_t*)0x7fff001fed01 = t322;
    *(uint64_t*)0x7fff001fed00 = v4472;

    // 0x141f367e8: imul eax, eax, 0x5f7391d1
    *(bytes<0>*)<sym> = t323;

    // 0x141f367f3: and eax, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x141f36869: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4618;

    // 0x141f3687d: cmp r10, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x141f36884: mov dword ptr [rbp - 0x2c], r12d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t326;
    *(uint32_t*)0x7fff001fee04 = t327;

    // 0x141f36892: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t328;
    *(uint8_t*)0x7fff001fed36 = t329;
    *(uint8_t*)0x7fff001fed35 = t330;
    *(uint8_t*)0x7fff001fed34 = t331;
    *(uint8_t*)0x7fff001fed33 = t332;
    *(uint8_t*)0x7fff001fed32 = t333;
    *(uint8_t*)0x7fff001fed31 = t334;
    *(uint64_t*)0x7fff001fed30 = v4493;

    // 0x141f368c1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t335;
    *(uint8_t*)0x7fff001fed3e = t336;
    *(uint8_t*)0x7fff001fed3d = t337;
    *(uint8_t*)0x7fff001fed3c = t338;
    *(uint8_t*)0x7fff001fed3b = t339;
    *(uint8_t*)0x7fff001fed3a = t340;
    *(uint8_t*)0x7fff001fed39 = t341;
    *(uint64_t*)0x7fff001fed38 = v4557;

    // 0x141f368d4: cmp r10, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x141f368db: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4769;

    // 0x141f36907: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3919;

    // 0x141f36911: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x78;
    *(uint8_t*)0x7fff001fece6 = 0xa4;
    *(uint8_t*)0x7fff001fece5 = 0x34;
    *(uint8_t*)0x7fff001fece4 = 0xba;
    *(uint8_t*)0x7fff001fece3 = 0xea;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0x66;
    *(uint64_t*)0x7fff001fece0 = v4833;

    // 0x141f3691c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t343;
    *(uint8_t*)0x7fff001fed1e = t344;
    *(uint8_t*)0x7fff001fed1d = t345;
    *(uint8_t*)0x7fff001fed1c = t346;
    *(uint8_t*)0x7fff001fed1b = t347;
    *(uint8_t*)0x7fff001fed1a = t348;
    *(uint8_t*)0x7fff001fed19 = t349;
    *(uint64_t*)0x7fff001fed18 = v4846;

    // 0x141f36927: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t350;
    *(uint8_t*)0x7fff001fecb6 = t351;
    *(uint8_t*)0x7fff001fecb5 = t352;
    *(uint8_t*)0x7fff001fecb4 = t353;
    *(uint8_t*)0x7fff001fecb3 = t354;
    *(uint8_t*)0x7fff001fecb2 = t355;
    *(uint8_t*)0x7fff001fecb1 = t356;
    *(uint64_t*)0x7fff001fecb0 = v4859;

    // 0x141f36935: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t357;
    *(uint8_t*)0x7fff001fecee = t358;
    *(uint8_t*)0x7fff001feced = t359;
    *(uint8_t*)0x7fff001fecec = t360;
    *(uint8_t*)0x7fff001feceb = t361;
    *(uint8_t*)0x7fff001fecea = t362;
    *(uint8_t*)0x7fff001fece9 = t363;
    *(uint64_t*)0x7fff001fece8 = v4872;

    // 0x141f36943: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t364;
    *(uint8_t*)0x7fff001fecae = t365;
    *(uint8_t*)0x7fff001fecad = t366;
    *(uint8_t*)0x7fff001fecac = t367;
    *(uint8_t*)0x7fff001fecab = t368;
    *(uint8_t*)0x7fff001fecaa = t369;
    *(uint8_t*)0x7fff001feca9 = t370;
    *(uint64_t*)0x7fff001feca8 = v4885;

    // 0x141f36951: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t371;
    *(uint8_t*)0x7fff001fecf6 = t372;
    *(uint8_t*)0x7fff001fecf5 = t373;
    *(uint8_t*)0x7fff001fecf4 = t374;
    *(uint8_t*)0x7fff001fecf3 = t375;
    *(uint8_t*)0x7fff001fecf2 = t376;
    *(uint8_t*)0x7fff001fecf1 = t377;
    *(uint64_t*)0x7fff001fecf0 = v4898;

    // 0x141f3695f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t378;
    *(uint8_t*)0x7fff001fecbe = t379;
    *(uint8_t*)0x7fff001fecbd = t380;
    *(uint8_t*)0x7fff001fecbc = t381;
    *(uint8_t*)0x7fff001fecbb = t382;
    *(uint8_t*)0x7fff001fecba = t383;
    *(uint8_t*)0x7fff001fecb9 = t384;
    *(uint64_t*)0x7fff001fecb8 = v4911;

    // 0x141f3697b: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x6c;
    *(uint8_t*)0x7fff001ff00e = 0xa9;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x81;
    *(uint8_t*)0x7fff001ff00b = 0x87;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x6;
    *(uint64_t*)0x7fff001ff008 = v4926;

    // 0x141f36986: mov ecx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x141f36998: cmp r10, rsi
    *(bytes<0>*)<sym> = t386;

    // 0x141f369a3: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = t387;

    // 0x141f369a9: movzx esi, cl
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x141f369ac: and esi, eax
    *(bytes<0>*)<sym> = t390;

    // 0x141f369be: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5018;

    // 0x141f36a24: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5138;

    // 0x141f36a63: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141f36a7b: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36b09: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36b0f: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x141f36b22: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5287;

    // 0x141f36b48: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v5390;

    // 0x141f36b5b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36b65: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5542;

    // 0x141f36ba7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36bb3: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x141f36bd0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5675;

    // 0x141f36c2d: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xf024;

    // 0x141f36c46: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36c5a: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36c8f: cmp r12w, si
    *(bytes<0>*)<sym> = 0xf001;

    // 0x141f36c99: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xfff;

    // 0x141f36ca6: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36cb1: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36d03: mov dword ptr [rbp - 0xb8], r10d
    *(uint32_t*)0x7fff001fed78 = 0xffffffdc;

    // 0x141f36d15: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6193;

    // 0x141f36d38: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6229;

    // 0x141f36d7c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6303;

    // 0x141f36d8b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v6333;

    // 0x141f36d92: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v6351;

    // 0x141f36dab: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141f36db1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6396;

    // 0x141f36db9: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6414;

    // 0x141f36dd5: cmp ecx, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36df1: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6429;

    // 0x141f36e04: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xff800040;

    // 0x141f36e14: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141f36e29: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36e6b: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36e6e: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v6677;

    // 0x141f36e7c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36e95: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141f36ea3: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6789;

    // 0x141f36eaf: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f36eb8: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141f36ec6: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v6858;

    // 0x141f36fd6: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141f36ff4: mov dword ptr [rbp - 0x124], edx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x141f3706b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x4e;
    *(uint8_t*)0x7fff001fed46 = 0xf;
    *(uint8_t*)0x7fff001fed45 = 0x80;
    *(uint8_t*)0x7fff001fed44 = 0x53;
    *(uint8_t*)0x7fff001fed43 = 0xe3;
    *(uint8_t*)0x7fff001fed42 = 0xe3;
    *(uint8_t*)0x7fff001fed41 = 0x26;
    *(uint64_t*)0x7fff001fed40 = v7359;

    // 0x141f37079: and esi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t405;

    // 0x141f37084: mov byte ptr [rbp - 0x2c], cl
    *(uint8_t*)0x7fff001fee04 = 0x45;

    // 0x141f370a7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t406;
    *(uint8_t*)0x7fff001fed56 = t407;
    *(uint8_t*)0x7fff001fed55 = t408;
    *(uint8_t*)0x7fff001fed54 = t409;
    *(uint8_t*)0x7fff001fed53 = t410;
    *(uint8_t*)0x7fff001fed52 = t411;
    *(uint8_t*)0x7fff001fed51 = t412;
    *(uint64_t*)0x7fff001fed50 = v7414;

    // 0x141f370c4: and ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t413;

    // 0x141f370ca: mov esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t314;

    // 0x141f370d2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7490;

    // 0x141f370d6: and ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x141f3710a: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7560;

    // 0x141f3711f: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t415;
    *(uint8_t*)0x7fff001fed36 = t416;
    *(uint8_t*)0x7fff001fed35 = t417;
    *(uint8_t*)0x7fff001fed34 = t418;
    *(uint8_t*)0x7fff001fed33 = t419;
    *(uint8_t*)0x7fff001fed32 = t420;
    *(uint8_t*)0x7fff001fed31 = t421;
    *(uint64_t*)0x7fff001fed30 = v7591;

    // 0x141f37234: mov dword ptr [rcx + r14], r11d
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint8_t*)0x7fff001fed98 = 0xdc;
    *(uint32_t*)0x7fff001fed98 = 0xffffffdc;

    // 0x141f37253: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x200e1e9932c0173b;

    // 0x141f37268: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7961;

    // 0x141f3729b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x6b;
    *(uint8_t*)0x7fff001fed3e = 0xb2;
    *(uint8_t*)0x7fff001fed3d = 0xf;
    *(uint8_t*)0x7fff001fed3c = 0x46;
    *(uint8_t*)0x7fff001fed3b = 0x9;
    *(uint8_t*)0x7fff001fed3a = 0x99;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v8032;

    // 0x141f372ef: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0x5f;
    *(uint8_t*)0x7fff001fed7d = 0x13;
    *(uint8_t*)0x7fff001fed7c = 0x7b;
    *(uint8_t*)0x7fff001fed7b = 0x5f;
    *(uint8_t*)0x7fff001fed7a = 0x79;
    *(uint8_t*)0x7fff001fed79 = 0x82;
    *(uint64_t*)0x7fff001fed78 = v8160;

    // 0x141f37356: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x57;
    *(uint8_t*)0x7fff001fee0e = 0xe9;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0x25;
    *(uint8_t*)0x7fff001fee0b = 0xbb;
    *(uint8_t*)0x7fff001fee0a = 0xe;
    *(uint8_t*)0x7fff001fee09 = 0xb1;
    *(uint64_t*)0x7fff001fee08 = v8246;

    // 0x141f37376: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8287;

    // 0x141f373ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8349;

    // 0x141f373c5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8374;

    // 0x141f373d3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8397;

    // 0x141f373ec: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8418;

    // 0x141f3741d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8463;

    // 0x141f3743d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8502;

    // 0x141f3745c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8547;

    // 0x141f37460: mov r10d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x141f3746d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8574;

    // 0x141f37493: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8607;

    // 0x141f374ae: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8640;

    // 0x141f374b8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8655;

    // 0x141f374d0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8684;

    // 0x141f374da: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8699;

    // 0x141f37504: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0x13;
    *(uint8_t*)0x7fff001fee44 = 0x7b;
    *(uint8_t*)0x7fff001fee43 = 0x5f;
    *(uint8_t*)0x7fff001fee42 = 0x79;
    *(uint8_t*)0x7fff001fee41 = 0x82;
    *(uint64_t*)0x7fff001fee40 = v8160;

    // 0x141f3751c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8759;

    // 0x141f37531: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8778;

    // 0x141f37551: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8801;

    // 0x141f3755c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8824;

    // 0x141f37575: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8860;

    // 0x141f37586: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v8884;

    // 0x141f3758a: or r13d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t430;

    // 0x141f37598: or eax, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x141f3759b: and r10d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x141f3759e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v8929;

    // 0x141f3766d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v9133;

    // 0x141f376f3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9300;

    // 0x141f37705: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9334;

    // 0x141f37761: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v9472;

    // 0x141f377a3: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9558;

    // 0x141f377df: mov qword ptr [r9 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v9636;

    // 0x141f37824: mov qword ptr [r9 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v9707;

    // 0x141f37856: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x6c;
    *(uint8_t*)0x7fff001fef36 = 0xa9;
    *(uint8_t*)0x7fff001fef35 = 0xea;
    *(uint8_t*)0x7fff001fef34 = 0x81;
    *(uint8_t*)0x7fff001fef33 = 0x87;
    *(uint8_t*)0x7fff001fef32 = 0x21;
    *(uint8_t*)0x7fff001fef31 = 0x6;
    *(uint64_t*)0x7fff001fef30 = v9772;

    // 0x141f37880: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v9807;

    // 0x141f378a7: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t475;
    *(uint8_t*)0x7fff001fef96 = t476;
    *(uint8_t*)0x7fff001fef95 = t477;
    *(uint8_t*)0x7fff001fef94 = t478;
    *(uint8_t*)0x7fff001fef93 = t479;
    *(uint8_t*)0x7fff001fef92 = t480;
    *(uint8_t*)0x7fff001fef91 = t481;
    *(uint64_t*)0x7fff001fef90 = v9834;

    // 0x141f378bc: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
    *(uint64_t*)0x7fff001fefb0 = v9865;

    // 0x141f3792a: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0x55;
    *(uint8_t*)0x7fff001fefdd = 0x9c;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0xe;
    *(uint8_t*)0x7fff001fefda = 0x5e;
    *(uint8_t*)0x7fff001fefd9 = 0x66;
    *(uint64_t*)0x7fff001fefd8 = v10004;

    // 0x1404011ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1404011b2;

    // 0x1404011ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1404011be;

    // 0x6ca9ea8187211a50: add byte ptr [rax], al
    *(uint8_t*)0x6ca9ea81872106a0 = 0xa0;
```
