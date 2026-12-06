# Devirtualized pseudocode — chain driver_1403c54fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c54fb` |
| seed | `0x151242be2f1ee554` |
| insns_emulated | `3031` |
| expected_insns | `539` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df847b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 522 |
| raw mem_writes | 5734 |
| stmts after lifting | 1480 |
| constant-only writes before fold | 800 |
| constant-only writes after fold  | 800 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 334 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df847d
```

## CSE common sub-expressions

```
    t1 = (v2948 ^ v2053)
    t2 = (v3053 + v3078)
    t3 = (v4026 ^ v4022)
    t4 = (v4028 * v4022)
    t5 = (v4039 >> 0x3c)
    t6 = (v4048 >> 0x20)
    t7 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
    t8 = (v4066 ^ v4064)
    t9 = (v4068 * v4064)
   t10 = (v4079 >> 0x3c)
   t11 = (v4088 >> 0x20)
   t12 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t13 = (v4057 ^ v4035)
   t14 = (v4104 * v4022)
   t15 = (v4097 ^ v4075)
   t16 = (v4115 * v4064)
   t17 = (v4111 ^ v4122)
   t18 = (v4133 + v4126)
   t19 = (v4145 ^ v4143)
   t20 = (v4147 * v4143)
   t21 = (v4158 >> 0x3c)
   t22 = (v4167 >> 0x20)
   t23 = (v4169 >> (zext<64>(extract<7:0>(v4160)) & 0x3f))
   t24 = (v4176 ^ v4154)
   t25 = (v4183 * v4143)
   t26 = (v4190 ^ v4122)
   t27 = (v4201 ^ v4194)
   t28 = (v4212 ^ v4210)
   t29 = (v4214 * v4210)
   t30 = (v4225 >> 0x3c)
   t31 = (v4234 >> 0x20)
   t32 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t33 = (v4243 ^ v4221)
   t34 = (v4250 * v4210)
   t35 = (v4257 ^ v4122)
   t36 = (v4268 ^ v4261)
   t37 = (v4270 | v4203)
   t38 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t39 = (v4295 ^ v4293)
   t40 = (v4297 * v4293)
   t41 = (v4308 >> 0x3c)
   t42 = (v4317 >> 0x20)
   t43 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t44 = (v4326 ^ v4304)
   t45 = (v4333 * v4293)
   t46 = (v4340 ^ v4122)
   t47 = concat(0x0, ((v4366 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4370)
   t49 = (v4380 ^ v4378)
   t50 = (v4382 * v4378)
   t51 = (v4393 >> 0x3c)
   t52 = (v4402 >> 0x20)
   t53 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t54 = (v4420 ^ v4418)
   t55 = (v4422 * v4418)
   t56 = (v4433 >> 0x3c)
   t57 = (v4442 >> 0x20)
   t58 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t59 = (v4411 ^ v4389)
   t60 = (v4458 * v4378)
   t61 = (v4451 ^ v4429)
   t62 = (v4469 * v4418)
   t63 = (v4465 ^ v4476)
   t64 = (v4487 ^ v4480)
   t65 = (v4498 ^ v4496)
   t66 = (v4500 * v4496)
   t67 = (v4511 >> 0x3c)
   t68 = (v4520 >> 0x20)
   t69 = (v4522 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
   t70 = (v4529 ^ v4507)
   t71 = (v4536 * v4496)
   t72 = (v4543 ^ v4476)
   t73 = (v4554 ^ v4547)
   t74 = (v4135 * v4371)
   t75 = (v4578 - v4563)
   t76 = (v4556 | v4489)
   t77 = concat(0xb28db19ae8e38b, ((v4597 == 1) ? 0x1 : 0x0))
   t78 = (v4603 ^ v4601)
   t79 = (v4605 * v4601)
   t80 = (v4616 >> 0x3c)
   t81 = (v4625 >> 0x20)
   t82 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t83 = (v4634 ^ v4612)
   t84 = (v4641 * v4601)
   t85 = concat(0x0, (0x1 & ((v4597 == 1) ? 0x1 : 0x0)))
   t86 = (v4648 ^ v4476)
   t87 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4688)
   t89 = (v4691 + v4024)
   t90 = (v4712 ^ v4733)
   t91 = (v4735 * v4733)
   t92 = (v4746 >> 0x3c)
   t93 = (v4755 >> 0x20)
   t94 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t95 = zext<?>(v4771)
   t96 = (v4764 ^ v4742)
   t97 = (v4779 * v4733)
   t98 = (v4786 ^ v4476)
   t99 = (v4801 + v4790)
  t100 = (v4790 - v4563)
  t101 = (v4817 - v4588)
  t102 = (v4833 + v4825)
  t103 = (v4563 + v4799)
  t104 = (v4843 + v4588)
  t105 = (v4859 + v4851)
  t106 = (v4835 * v4772)
  t107 = (v4861 + v4869)
  t108 = (v4881 - v4883)
  t109 = (v4893 * v4885)
  t110 = (v4899 - v4883)
  t111 = (v4895 + v4883)
  t112 = (v4901 - v4895)
  t113 = (v4885 - v4895)
  t114 = (v4909 + v4927)
  t115 = (v4919 - v4927)
  t116 = (v4939 * v4772)
  t117 = (v4949 + v4931)
  t118 = (v4985 | v4571)
  t119 = (v4987 | v4772)
  t120 = (v5001 * v4994)
  t121 = (v5003 + v5007)
  t122 = (v5060 & v5056)
  t123 = (v5062 | v5069)
  t124 = (v5058 - v5071)
  t125 = (v5078 * v4994)
  t126 = (v5086 + v5071)
  t127 = (v5056 & v5109)
  t128 = (v5111 | v5069)
  t129 = (v5109 - v5118)
  t130 = (v5125 * v4994)
  t131 = (v5133 + v5118)
  t132 = (v5156 * v4371)
  t133 = (v5162 * v4371)
  t134 = (v4371 * v5168)
  t135 = (v4710 - v5170)
  t136 = (v5174 + v3935)
  t137 = (v5168 - v5170)
  t138 = (v5194 - v5190)
  t139 = (v5170 + v5007)
  t140 = (v5210 + v5190)
  t141 = (v5202 * v4947)
  t142 = (v5218 + v5226)
  t143 = (v5249 * v4994)
  t144 = (v5251 + v5007)
  t145 = (v5274 - v5032)
  t146 = (v5284 + v5276)
  t147 = (v5286 * v4994)
  t148 = (v5300 + v5294)
  t149 = (v5338 + v5164)
  t150 = (v5164 - v5348)
  t151 = (v5360 + v5352)
  t152 = (v5362 * v4947)
  t153 = (v5158 + v2865)
  t154 = (v5374 + v5348)
  t155 = (v5382 + v5370)
  t156 = (v5390 + v4873)
  t157 = (v5406 + v5398)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2805)
  t243 = extract<55:48>(v2805)
  t244 = extract<47:40>(v2805)
  t245 = extract<39:32>(v2805)
  t246 = extract<31:24>(v2805)
  t247 = extract<23:16>(v2805)
  t248 = extract<15:8>(v2805)
  t249 = extract<63:56>(v2818)
  t250 = extract<55:48>(v2818)
  t251 = extract<47:40>(v2818)
  t252 = extract<39:32>(v2818)
  t253 = extract<31:24>(v2818)
  t254 = extract<23:16>(v2818)
  t255 = extract<15:8>(v2818)
  t256 = extract<63:56>(v2979)
  t257 = extract<55:48>(v2979)
  t258 = extract<47:40>(v2979)
  t259 = extract<39:32>(v2979)
  t260 = extract<31:24>(v2979)
  t261 = extract<23:16>(v2979)
  t262 = extract<15:8>(v2979)
  t263 = extract<63:56>(v2997)
  t264 = extract<55:48>(v2997)
  t265 = extract<47:40>(v2997)
  t266 = extract<39:32>(v2997)
  t267 = extract<31:24>(v2997)
  t268 = extract<23:16>(v2997)
  t269 = extract<15:8>(v2997)
  t270 = extract<63:56>(v3012)
  t271 = extract<55:48>(v3012)
  t272 = extract<47:40>(v3012)
  t273 = extract<39:32>(v3012)
  t274 = extract<31:24>(v3012)
  t275 = extract<23:16>(v3012)
  t276 = extract<15:8>(v3012)
  t277 = extract<63:56>(v3027)
  t278 = extract<55:48>(v3027)
  t279 = extract<47:40>(v3027)
  t280 = extract<39:32>(v3027)
  t281 = extract<31:24>(v3027)
  t282 = extract<23:16>(v3027)
  t283 = extract<15:8>(v3027)
  t284 = extract<63:56>(v3040)
  t285 = extract<55:48>(v3040)
  t286 = extract<47:40>(v3040)
  t287 = extract<39:32>(v3040)
  t288 = extract<31:24>(v3040)
  t289 = extract<23:16>(v3040)
  t290 = extract<15:8>(v3040)
  t291 = extract<63:56>(v3319)
  t292 = extract<55:48>(v3319)
  t293 = extract<47:40>(v3319)
  t294 = extract<39:32>(v3319)
  t295 = extract<31:24>(v3319)
  t296 = extract<23:16>(v3319)
  t297 = extract<15:8>(v3319)
  t298 = extract<63:56>(v3025)
  t299 = extract<55:48>(v3025)
  t300 = extract<47:40>(v3025)
  t301 = extract<39:32>(v3025)
  t302 = extract<31:24>(v3025)
  t303 = extract<23:16>(v3025)
  t304 = extract<15:8>(v3025)
  t305 = (v4344 - v4351)
  t306 = (extract<31:0>(v4368) & extract<31:0>(v4291))
  t307 = (v4661 - v4668)
  t308 = (0x1 & ((v4597 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v4687)
  t310 = extract<63:56>(v4714)
  t311 = extract<55:48>(v4714)
  t312 = extract<47:40>(v4714)
  t313 = extract<39:32>(v4714)
  t314 = extract<31:24>(v4714)
  t315 = extract<23:16>(v4714)
  t316 = extract<15:8>(v4714)
  t317 = (extract<31:0>(v4685) & v4688)
  t318 = extract<63:56>(v4873)
  t319 = extract<55:48>(v4873)
  t320 = extract<47:40>(v4873)
  t321 = extract<39:32>(v4873)
  t322 = extract<31:24>(v4873)
  t323 = extract<23:16>(v4873)
  t324 = extract<15:8>(v4873)
  t325 = extract<63:56>(v4953)
  t326 = extract<55:48>(v4953)
  t327 = extract<47:40>(v4953)
  t328 = extract<39:32>(v4953)
  t329 = extract<31:24>(v4953)
  t330 = extract<23:16>(v4953)
  t331 = extract<15:8>(v4953)
  t332 = extract<63:56>(v5009)
  t333 = extract<55:48>(v5009)
  t334 = extract<47:40>(v5009)
  t335 = extract<39:32>(v5009)
  t336 = extract<31:24>(v5009)
  t337 = extract<23:16>(v5009)
  t338 = extract<15:8>(v5009)
  t339 = extract<63:56>(v5090)
  t340 = extract<55:48>(v5090)
  t341 = extract<47:40>(v5090)
  t342 = extract<39:32>(v5090)
  t343 = extract<31:24>(v5090)
  t344 = extract<23:16>(v5090)
  t345 = extract<15:8>(v5090)
  t346 = extract<63:56>(v5137)
  t347 = extract<55:48>(v5137)
  t348 = extract<47:40>(v5137)
  t349 = extract<39:32>(v5137)
  t350 = extract<31:24>(v5137)
  t351 = extract<23:16>(v5137)
  t352 = extract<15:8>(v5137)
  t353 = extract<63:56>(v5230)
  t354 = extract<55:48>(v5230)
  t355 = extract<47:40>(v5230)
  t356 = extract<39:32>(v5230)
  t357 = extract<31:24>(v5230)
  t358 = extract<23:16>(v5230)
  t359 = extract<15:8>(v5230)
  t360 = extract<63:56>(v5255)
  t361 = extract<55:48>(v5255)
  t362 = extract<47:40>(v5255)
  t363 = extract<39:32>(v5255)
  t364 = extract<31:24>(v5255)
  t365 = extract<23:16>(v5255)
  t366 = extract<15:8>(v5255)
  t367 = extract<63:56>(v5308)
  t368 = extract<55:48>(v5308)
  t369 = extract<47:40>(v5308)
  t370 = extract<39:32>(v5308)
  t371 = extract<31:24>(v5308)
  t372 = extract<23:16>(v5308)
  t373 = extract<15:8>(v5308)
  t374 = extract<63:56>(v4809)
  t375 = extract<55:48>(v4809)
  t376 = extract<47:40>(v4809)
  t377 = extract<39:32>(v4809)
  t378 = extract<31:24>(v4809)
  t379 = extract<23:16>(v4809)
  t380 = extract<15:8>(v4809)
  t381 = extract<7:0>(v5476)
  t382 = (0x2 * extract<7:0>(v5476))
  t383 = (0x3 * extract<7:0>(v5476))
  t384 = (0x4 * extract<7:0>(v5476))
  t385 = (0x5 * extract<7:0>(v5476))
  t386 = (0x6 * extract<7:0>(v5476))
  t387 = (0x7 * extract<7:0>(v5476))
  t388 = (0x8 * extract<7:0>(v5476))
  t389 = (0x9 * extract<7:0>(v5476))
  t390 = (0xa * extract<7:0>(v5476))
  t391 = (0xb * extract<7:0>(v5476))
  t392 = (0xc * extract<7:0>(v5476))
  t393 = (0xd * extract<7:0>(v5476))
  t394 = (0xe * extract<7:0>(v5476))
  t395 = (0xf * extract<7:0>(v5476))
  t396 = (0x10 * extract<7:0>(v5476))
  t397 = (0x11 * extract<7:0>(v5476))
  t398 = (0x12 * extract<7:0>(v5476))
  t399 = (0x13 * extract<7:0>(v5476))
  t400 = (0x14 * extract<7:0>(v5476))
  t401 = (0x15 * extract<7:0>(v5476))
  t402 = (0x16 * extract<7:0>(v5476))
  t403 = (0x17 * extract<7:0>(v5476))
  t404 = (0x18 * extract<7:0>(v5476))
  t405 = (0x19 * extract<7:0>(v5476))
  t406 = (0x1a * extract<7:0>(v5476))
  t407 = (0x1b * extract<7:0>(v5476))
  t408 = (0x1c * extract<7:0>(v5476))
  t409 = (0x1d * extract<7:0>(v5476))
  t410 = (0x1e * extract<7:0>(v5476))
  t411 = (0x1f * extract<7:0>(v5476))
  t412 = (0x20 * extract<7:0>(v5476))
  t413 = (0x21 * extract<7:0>(v5476))
  t414 = (0x22 * extract<7:0>(v5476))
  t415 = (0x23 * extract<7:0>(v5476))
  t416 = (0x24 * extract<7:0>(v5476))
  t417 = (0x25 * extract<7:0>(v5476))
  t418 = (0x26 * extract<7:0>(v5476))
  t419 = (0x27 * extract<7:0>(v5476))
  t420 = (0x28 * extract<7:0>(v5476))
  t421 = (0x29 * extract<7:0>(v5476))
  t422 = (0x2a * extract<7:0>(v5476))
  t423 = (0x2b * extract<7:0>(v5476))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e0565: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a818a2: mov rbp, rsp
    rbp = v2770;

    // 0x141a818ac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a818b4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a818c0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a818cf: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141a818d7: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141a818ff: mov r15, rsi
    r15 = v2861;

    // 0x141a81902: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a81918: mov rsi, rcx
    rsi = v2880;

    // 0x141a8192b: imul rdi, r15
    rdi = v2900;

    // 0x141a81969: mov r9, rdi
    r9 = v2958;

    // 0x141a81970: xor r10, qword ptr [r12 + 0xf8]
    r10 = t1;

    // 0x141a8197c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141a81988: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141a81990: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141a8199c: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141a819a4: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141a819b0: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141a819bf: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x141a819df: mov rdi, rdx
    rdi = v3070;

    // 0x141a819f3: mov rdx, rcx
    rdx = v2880;

    // 0x141a81a06: imul rsi, r15
    rsi = v3112;

    // 0x141a81a2d: imul rdx, r15
    rdx = v3159;

    // 0x141a81a6c: imul rdx, r15
    rdx = v3237;

    // 0x141a81a7b: mov rcx, rbx
    rcx = v3010;

    // 0x141a81a8c: mov rax, rcx
    rax = v3289;

    // 0x141a81a92: mov rsi, rax
    rsi = v3300;

    // 0x141a81a9c: add r9, rdx
    r9 = v3301;

    // 0x141a81a9f: add r14, rdi
    r14 = t2;

    // 0x141a81ac1: mov rax, rbx
    rax = v3010;

    // 0x141a81ad4: mov r8, rdx
    r8 = v3372;

    // 0x141a81ad7: mov rcx, rax
    rcx = v3371;

    // 0x141a81ada: add rcx, rsi
    rcx = v3305;

    // 0x141a81b15: mov rax, rcx
    rax = v3380;

    // 0x141a81b22: mov r9, rcx
    r9 = v3380;

    // 0x141a81b51: mov rdx, rcx
    rdx = v3380;

    // 0x141a81b6f: mov rbx, rcx
    rbx = v3380;

    // 0x141a81bba: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2958;

    // 0x141a81be0: mov rax, r8
    rax = v3388;

    // 0x141a81c31: btr rdi, 0x3f
    rdi = v3781;

    // 0x141a81c3d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3340;

    // 0x141a81c48: mov rdx, rcx
    rdx = v3955;

    // 0x141a81c65: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2863;

    // 0x141a81c69: imul rcx, rbx
    rcx = v3975;

    // 0x141a81c7a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3257;

    // 0x141a81c8c: mov r14, qword ptr [rbp - 0x48]
    r14 = v3027;

    // 0x141a81c90: mov rdi, r14
    rdi = v4024;

    // 0x141a81c93: xor rdi, rsi
    rdi = t3;

    // 0x141a81c96: imul rdi, rsi
    rdi = t4;

    // 0x141a81c9a: mov rcx, rdi
    rcx = v4035;

    // 0x141a81c9d: shr rcx, 0x3c
    rcx = t5;

    // 0x141a81ca1: mov rdx, rdi
    rdx = v4035;

    // 0x141a81ca4: shr rdx, 0x20
    rdx = t6;

    // 0x141a81ca8: shr rdx, cl
    rdx = t7;

    // 0x141a81cb5: mov r9, r14
    r9 = v4024;

    // 0x141a81cb8: xor r9, r8
    r9 = t8;

    // 0x141a81cbb: imul r9, r8
    r9 = t9;

    // 0x141a81cbf: mov rcx, r9
    rcx = v4075;

    // 0x141a81cc2: shr rcx, 0x3c
    rcx = t10;

    // 0x141a81cc6: mov rax, r9
    rax = v4075;

    // 0x141a81cc9: shr rax, 0x20
    rax = t11;

    // 0x141a81ccd: shr rax, cl
    rax = t12;

    // 0x141a81cd0: xor rdx, rdi
    rdx = t13;

    // 0x141a81cd3: imul rdx, rsi
    rdx = t14;

    // 0x141a81cd7: xor rax, r9
    rax = t15;

    // 0x141a81cda: imul rax, r8
    rax = t16;

    // 0x141a81cde: xor rdx, rax
    rdx = t17;

    // 0x141a81ceb: add rsi, rdx
    rsi = t18;

    // 0x141a81cf8: mov rdi, r14
    rdi = v4024;

    // 0x141a81cfb: xor rdi, rdx
    rdi = t19;

    // 0x141a81cfe: imul rdi, rdx
    rdi = t20;

    // 0x141a81d02: mov rcx, rdi
    rcx = v4154;

    // 0x141a81d05: shr rcx, 0x3c
    rcx = t21;

    // 0x141a81d09: mov r8, rdi
    r8 = v4154;

    // 0x141a81d0c: shr r8, 0x20
    r8 = t22;

    // 0x141a81d10: shr r8, cl
    r8 = t23;

    // 0x141a81d13: xor r8, rdi
    r8 = t24;

    // 0x141a81d16: imul r8, rdx
    r8 = t25;

    // 0x141a81d1a: xor r8, rax
    r8 = t26;

    // 0x141a81d27: xor rdi, r8
    rdi = t27;

    // 0x141a81d34: mov r8, r14
    r8 = v4024;

    // 0x141a81d37: xor r8, rdx
    r8 = t28;

    // 0x141a81d3a: imul r8, rdx
    r8 = t29;

    // 0x141a81d3e: mov rcx, r8
    rcx = v4221;

    // 0x141a81d41: shr rcx, 0x3c
    rcx = t30;

    // 0x141a81d45: mov r9, r8
    r9 = v4221;

    // 0x141a81d48: shr r9, 0x20
    r9 = t31;

    // 0x141a81d4c: shr r9, cl
    r9 = t32;

    // 0x141a81d4f: xor r9, r8
    r9 = t33;

    // 0x141a81d52: imul r9, rdx
    r9 = t34;

    // 0x141a81d56: xor r9, rax
    r9 = t35;

    // 0x141a81d63: xor rcx, r9
    rcx = t36;

    // 0x141a81d68: or rcx, rdi
    rcx = t37;

    // 0x141a81d6b: sete dl
    rdx = t38;

    // 0x141a81d78: mov r8, r14
    r8 = v4024;

    // 0x141a81d7b: xor r8, rdi
    r8 = t39;

    // 0x141a81d7e: imul r8, rdi
    r8 = t40;

    // 0x141a81d82: mov rcx, r8
    rcx = v4304;

    // 0x141a81d85: shr rcx, 0x3c
    rcx = t41;

    // 0x141a81d89: mov r9, r8
    r9 = v4304;

    // 0x141a81d8c: shr r9, 0x20
    r9 = t42;

    // 0x141a81d90: shr r9, cl
    r9 = t43;

    // 0x141a81d93: xor r9, r8
    r9 = t44;

    // 0x141a81d96: imul r9, rdi
    r9 = t45;

    // 0x141a81d9a: xor r9, rax
    r9 = t46;

    // 0x141a81dad: sete r8b
    r8 = t47;

    // 0x141a81db1: and r8d, edx
    r8 = t48;

    // 0x141a81dbe: mov r9, r14
    r9 = v4024;

    // 0x141a81dc1: xor r9, rdi
    r9 = t49;

    // 0x141a81dc4: imul r9, rdi
    r9 = t50;

    // 0x141a81dc8: mov rcx, r9
    rcx = v4389;

    // 0x141a81dcb: shr rcx, 0x3c
    rcx = t51;

    // 0x141a81dcf: mov rdx, r9
    rdx = v4389;

    // 0x141a81dd2: shr rdx, 0x20
    rdx = t52;

    // 0x141a81dd6: shr rdx, cl
    rdx = t53;

    // 0x141a81de3: mov r11, r14
    r11 = v4024;

    // 0x141a81de6: xor r11, r10
    r11 = t54;

    // 0x141a81de9: imul r11, r10
    r11 = t55;

    // 0x141a81ded: mov rcx, r11
    rcx = v4429;

    // 0x141a81df0: shr rcx, 0x3c
    rcx = t56;

    // 0x141a81df4: mov rax, r11
    rax = v4429;

    // 0x141a81df7: shr rax, 0x20
    rax = t57;

    // 0x141a81dfb: shr rax, cl
    rax = t58;

    // 0x141a81dfe: xor rdx, r9
    rdx = t59;

    // 0x141a81e01: imul rdx, rdi
    rdx = t60;

    // 0x141a81e05: xor rax, r11
    rax = t61;

    // 0x141a81e08: imul rax, r10
    rax = t62;

    // 0x141a81e0c: xor rdx, rax
    rdx = t63;

    // 0x141a81e19: xor r9, rdx
    r9 = t64;

    // 0x141a81e26: mov rdi, r14
    rdi = v4024;

    // 0x141a81e29: xor rdi, rdx
    rdi = t65;

    // 0x141a81e2c: imul rdi, rdx
    rdi = t66;

    // 0x141a81e30: mov rcx, rdi
    rcx = v4507;

    // 0x141a81e33: shr rcx, 0x3c
    rcx = t67;

    // 0x141a81e37: mov r10, rdi
    r10 = v4507;

    // 0x141a81e3a: shr r10, 0x20
    r10 = t68;

    // 0x141a81e3e: shr r10, cl
    r10 = t69;

    // 0x141a81e41: xor r10, rdi
    r10 = t70;

    // 0x141a81e44: imul r10, rdx
    r10 = t71;

    // 0x141a81e48: xor r10, rax
    r10 = t72;

    // 0x141a81e55: xor rcx, r10
    rcx = t73;

    // 0x141a81e58: imul rsi, r8
    rsi = t74;

    // 0x141a81e5c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2833;

    // 0x141a81e60: mov r10, rbx
    r10 = v3993;

    // 0x141a81e70: sub rdi, rsi
    rdi = t75;

    // 0x141a81e73: imul rdi, r15
    rdi = v4580;

    // 0x141a81e77: or rcx, r9
    rcx = t76;

    // 0x141a81e7a: sete dl
    rdx = t77;

    // 0x141a81e87: mov r11, r14
    r11 = v4024;

    // 0x141a81e8a: xor r11, r9
    r11 = t78;

    // 0x141a81e8d: imul r11, r9
    r11 = t79;

    // 0x141a81e91: mov rcx, r11
    rcx = v4612;

    // 0x141a81e94: shr rcx, 0x3c
    rcx = t80;

    // 0x141a81e98: mov rbx, r11
    rbx = v4612;

    // 0x141a81e9b: shr rbx, 0x20
    rbx = t81;

    // 0x141a81e9f: shr rbx, cl
    rbx = t82;

    // 0x141a81ea2: xor rbx, r11
    rbx = t83;

    // 0x141a81ea5: imul rbx, r9
    rbx = t84;

    // 0x141a81ea9: mov r9, r10
    r9 = v4569;

    // 0x141a81eac: and r9b, dl
    r9 = t85;

    // 0x141a81eaf: xor rbx, rax
    rbx = t86;

    // 0x141a81ec2: sete r10b
    r10 = t87;

    // 0x141a81ec6: movzx ebx, r9b
    rbx = t88;

    // 0x141a81eca: mov r12, qword ptr [rbp - 8]
    r12 = v3070;

    // 0x141a81ed2: mov r13, r12
    r13 = v4691;

    // 0x141a81ed5: mov r11, r14
    r11 = v4024;

    // 0x141a81ed8: add r12, r14
    r12 = t89;

    // 0x141a81ee9: xor r11, r14
    r11 = t90;

    // 0x141a81eec: imul r11, r14
    r11 = t91;

    // 0x141a81ef0: mov rcx, r11
    rcx = v4742;

    // 0x141a81ef3: shr rcx, 0x3c
    rcx = t92;

    // 0x141a81ef7: mov r9, r11
    r9 = v4742;

    // 0x141a81efa: shr r9, 0x20
    r9 = t93;

    // 0x141a81efe: shr r9, cl
    r9 = t94;

    // 0x141a81f01: and r10d, ebx
    r10 = t95;

    // 0x141a81f04: xor r9, r11
    r9 = t96;

    // 0x141a81f07: imul r9, r14
    r9 = t97;

    // 0x141a81f0b: xor r9, rax
    r9 = t98;

    // 0x141a81f18: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x141a81f1f: add rcx, r9
    rcx = t99;

    // 0x141a81f22: sub r9, rsi
    r9 = t100;

    // 0x141a81f25: sub r9, rdi
    r9 = t101;

    // 0x141a81f32: add r11, r9
    r11 = t102;

    // 0x141a81f35: add rsi, rax
    rsi = t103;

    // 0x141a81f38: add rsi, rdi
    rsi = t104;

    // 0x141a81f45: add rax, rsi
    rax = t105;

    // 0x141a81f48: imul r11, r10
    r11 = t106;

    // 0x141a81f4c: add rax, r11
    rax = t107;

    // 0x141a81f4f: mov r9, qword ptr [rbp - 0x88]
    r9 = v2805;

    // 0x141a81f56: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2979;

    // 0x141a81f5a: sub r9, rdx
    r9 = t108;

    // 0x141a81f5d: mov rsi, r8
    rsi = v4371;

    // 0x141a81f60: imul rsi, r9
    rsi = t109;

    // 0x141a81f64: mov r11, qword ptr [rbp - 0x70]
    r11 = v3012;

    // 0x141a81f68: sub r11, rdx
    r11 = t110;

    // 0x141a81f6b: lea rdi, [rsi + rdx]
    rdi = t111;

    // 0x141a81f6f: sub r11, rsi
    r11 = t112;

    // 0x141a81f72: sub r9, rsi
    r9 = t113;

    // 0x141a81f75: imul r11, r15
    r11 = v4911;

    // 0x141a81f79: add rdi, r11
    rdi = t114;

    // 0x141a81f7c: sub r9, r11
    r9 = t115;

    // 0x141a81f7f: mov r12, r10
    r12 = v4772;

    // 0x141a81f82: imul r9, r10
    r9 = t116;

    // 0x141a81f86: add r9, rdi
    r9 = t117;

    // 0x141a81f89: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x141a81f94: mov rdi, r8
    rdi = v4371;

    // 0x141a81f97: or rdi, r15
    rdi = t118;

    // 0x141a81f9a: or rdi, r10
    rdi = t119;

    // 0x141a81f9d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3319;

    // 0x141a81fa1: imul rsi, rdi
    rsi = t120;

    // 0x141a81fa5: mov r10, qword ptr [rbp - 0x20]
    r10 = v2958;

    // 0x141a81fa9: add rsi, r10
    rsi = t121;

    // 0x141a81fba: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2833;

    // 0x141a81fd0: mov r14, qword ptr [rbp - 0x98]
    r14 = v2818;

    // 0x141a81fd7: mov r11, r14
    r11 = v5058;

    // 0x141a81fda: and r11, rsi
    r11 = t122;

    // 0x141a81fe0: or r11, rbx
    r11 = t123;

    // 0x141a81fe3: sub r14, r11
    r14 = t124;

    // 0x141a81fe6: imul r14, rdi
    r14 = t125;

    // 0x141a81fea: add r14, r11
    r14 = t126;

    // 0x141a81ff4: mov r11, qword ptr [rbp - 0x78]
    r11 = v2997;

    // 0x141a81ff8: and rsi, r11
    rsi = t127;

    // 0x141a81ffb: or rsi, rbx
    rsi = t128;

    // 0x141a81ffe: sub r11, rsi
    r11 = t129;

    // 0x141a82001: imul r11, rdi
    r11 = t130;

    // 0x141a82005: add r11, rsi
    r11 = t131;

    // 0x141a82019: imul rsi, r8
    rsi = t132;

    // 0x141a82027: imul r11, r8
    r11 = t133;

    // 0x141a8202b: mov r14, qword ptr [rbp - 0x18]
    r14 = v4691;

    // 0x141a8202f: imul r8, r14
    r8 = t134;

    // 0x141a82033: sub r13, r8
    r13 = t135;

    // 0x141a82036: add r13, qword ptr [rbp - 0x50]
    r13 = t136;

    // 0x141a8203a: imul r13, r15
    r13 = v5182;

    // 0x141a8203e: sub r14, r8
    r14 = t137;

    // 0x141a82041: sub r14, r13
    r14 = t138;

    // 0x141a82044: add r8, r10
    r8 = t139;

    // 0x141a82047: add r8, r13
    r8 = t140;

    // 0x141a8204a: imul r14, r12
    r14 = t141;

    // 0x141a8204e: add r8, r14
    r8 = t142;

    // 0x141a82058: mov r8, qword ptr [rbp - 8]
    r8 = v4714;

    // 0x141a8205c: imul r8, rdi
    r8 = t143;

    // 0x141a82060: add r8, r10
    r8 = t144;

    // 0x141a8206a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3040;

    // 0x141a82071: sub rbx, r9
    rbx = t145;

    // 0x141a8207e: add r8, rbx
    r8 = t146;

    // 0x141a82081: imul r8, rdi
    r8 = t147;

    // 0x141a82092: add rdi, r8
    rdi = t148;

    // 0x141a820ad: add rcx, r11
    rcx = t149;

    // 0x141a820b0: imul rcx, r15
    rcx = v5340;

    // 0x141a820b4: sub r11, rcx
    r11 = t150;

    // 0x141a820c1: add rdi, r11
    rdi = t151;

    // 0x141a820c4: imul rdi, r12
    rdi = t152;

    // 0x141a820c8: add rsi, qword ptr [rbp - 0x28]
    rsi = t153;

    // 0x141a820cc: add rsi, rcx
    rsi = t154;

    // 0x141a820cf: add rsi, rdi
    rsi = t155;

    // 0x141a820d2: add rsi, rax
    rsi = t156;

    // 0x141a820df: add rax, rsi
    rax = t157;

    // 0x141a820e2: mov r12, rdx
    r12 = v4961;

    // 0x141a820ec: pop rbp
    rbp = v2057;

    // 0x1403af229: mov rsp, r12
    rsp = v5416;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4953;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5009;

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
    rsi = v5090;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5137;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5230;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5255;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5308;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403af239: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403c5512: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e0576: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e0587: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a818a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a818b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x11;
    *(uint8_t*)0x7fff001fedb6 = 0x5;
    *(uint8_t*)0x7fff001fedb5 = 0x1f;
    *(uint8_t*)0x7fff001fedb4 = 0x7;
    *(uint8_t*)0x7fff001fedb3 = 0x9;
    *(uint8_t*)0x7fff001fedb2 = 0x4;
    *(uint8_t*)0x7fff001fedb1 = 0x7c;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141a818b9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t242;
    *(uint8_t*)0x7fff001fedae = t243;
    *(uint8_t*)0x7fff001fedad = t244;
    *(uint8_t*)0x7fff001fedac = t245;
    *(uint8_t*)0x7fff001fedab = t246;
    *(uint8_t*)0x7fff001fedaa = t247;
    *(uint8_t*)0x7fff001feda9 = t248;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141a818c8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t249;
    *(uint8_t*)0x7fff001fed9e = t250;
    *(uint8_t*)0x7fff001fed9d = t251;
    *(uint8_t*)0x7fff001fed9c = t252;
    *(uint8_t*)0x7fff001fed9b = t253;
    *(uint8_t*)0x7fff001fed9a = t254;
    *(uint8_t*)0x7fff001fed99 = t255;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x141a818f8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x355cf75c36fef0b2;

    // 0x141a8190a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x141a8196c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x68;
    *(uint8_t*)0x7fff001fee16 = 0x50;
    *(uint8_t*)0x7fff001fee15 = 0x38;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x5a;
    *(uint8_t*)0x7fff001fee12 = 0xc7;
    *(uint8_t*)0x7fff001fee11 = 0xba;
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x141a81978: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t256;
    *(uint8_t*)0x7fff001fedce = t257;
    *(uint8_t*)0x7fff001fedcd = t258;
    *(uint8_t*)0x7fff001fedcc = t259;
    *(uint8_t*)0x7fff001fedcb = t260;
    *(uint8_t*)0x7fff001fedca = t261;
    *(uint8_t*)0x7fff001fedc9 = t262;
    *(uint64_t*)0x7fff001fedc8 = v2979;

    // 0x141a81984: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t263;
    *(uint8_t*)0x7fff001fedbe = t264;
    *(uint8_t*)0x7fff001fedbd = t265;
    *(uint8_t*)0x7fff001fedbc = t266;
    *(uint8_t*)0x7fff001fedbb = t267;
    *(uint8_t*)0x7fff001fedba = t268;
    *(uint8_t*)0x7fff001fedb9 = t269;
    *(uint64_t*)0x7fff001fedb8 = v2997;

    // 0x141a81998: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t270;
    *(uint8_t*)0x7fff001fedc6 = t271;
    *(uint8_t*)0x7fff001fedc5 = t272;
    *(uint8_t*)0x7fff001fedc4 = t273;
    *(uint8_t*)0x7fff001fedc3 = t274;
    *(uint8_t*)0x7fff001fedc2 = t275;
    *(uint8_t*)0x7fff001fedc1 = t276;
    *(uint64_t*)0x7fff001fedc0 = v3012;

    // 0x141a819ac: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t277;
    *(uint8_t*)0x7fff001fedee = t278;
    *(uint8_t*)0x7fff001feded = t279;
    *(uint8_t*)0x7fff001fedec = t280;
    *(uint8_t*)0x7fff001fedeb = t281;
    *(uint8_t*)0x7fff001fedea = t282;
    *(uint8_t*)0x7fff001fede9 = t283;
    *(uint64_t*)0x7fff001fede8 = v3027;

    // 0x141a819b8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t284;
    *(uint8_t*)0x7fff001feda6 = t285;
    *(uint8_t*)0x7fff001feda5 = t286;
    *(uint8_t*)0x7fff001feda4 = t287;
    *(uint8_t*)0x7fff001feda3 = t288;
    *(uint8_t*)0x7fff001feda2 = t289;
    *(uint8_t*)0x7fff001feda1 = t290;
    *(uint64_t*)0x7fff001feda0 = v3040;

    // 0x141a819ce: mov qword ptr [rdi + rdx], r9
    *(uint64_t*)0x7fff001fed90 = v2966;

    // 0x141a819e2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3070;

    // 0x141a81a31: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2863;

    // 0x141a81a55: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xbe;
    *(uint8_t*)0x7fff001fee26 = 0x55;
    *(uint8_t*)0x7fff001fee25 = 0x5f;
    *(uint8_t*)0x7fff001fee24 = 0x26;
    *(uint8_t*)0x7fff001fee23 = 0x51;
    *(uint8_t*)0x7fff001fee22 = 0x72;
    *(uint8_t*)0x7fff001fee21 = 0xe4;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x141a81a73: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xd;
    *(uint8_t*)0x7fff001fedf6 = 0x8c;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0xa8;
    *(uint8_t*)0x7fff001fedf3 = 0x59;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0x34;
    *(uint64_t*)0x7fff001fedf0 = v3257;

    // 0x141a81a77: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x141a81aa2: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t291;
    *(uint8_t*)0x7fff001fedd6 = t292;
    *(uint8_t*)0x7fff001fedd5 = t293;
    *(uint8_t*)0x7fff001fedd4 = t294;
    *(uint8_t*)0x7fff001fedd3 = t295;
    *(uint8_t*)0x7fff001fedd2 = t296;
    *(uint8_t*)0x7fff001fedd1 = t297;
    *(uint64_t*)0x7fff001fedd0 = v3319;

    // 0x141a81ab3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x72;
    *(uint8_t*)0x7fff001fee06 = 0x5c;
    *(uint8_t*)0x7fff001fee05 = 0xf4;
    *(uint8_t*)0x7fff001fee04 = 0x8d;
    *(uint8_t*)0x7fff001fee03 = 0x9;
    *(uint8_t*)0x7fff001fee02 = 0x60;
    *(uint8_t*)0x7fff001fee01 = 0xcb;
    *(uint64_t*)0x7fff001fee00 = v3340;

    // 0x141a81aea: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x7fff001fed97 = t298;
    *(uint8_t*)0x7fff001fed96 = t299;
    *(uint8_t*)0x7fff001fed95 = t300;
    *(uint8_t*)0x7fff001fed94 = t301;
    *(uint8_t*)0x7fff001fed93 = t302;
    *(uint8_t*)0x7fff001fed92 = t303;
    *(uint8_t*)0x7fff001fed91 = t304;
    *(uint64_t*)0x7fff001fed90 = v3025;

    // 0x141a81b33: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a81b39: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x141a81b7e: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141a81b85: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a81b93: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a81ba6: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x19fa8e;

    // 0x141a81bbe: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fed97 = 0x68;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x38;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x5a;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v3732;

    // 0x141a81bff: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xffe072a4;

    // 0x141a81c07: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a81c19: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a81c39: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xfe;
    *(uint8_t*)0x7fff001fede6 = 0x35;
    *(uint8_t*)0x7fff001fede5 = 0x73;
    *(uint8_t*)0x7fff001fede4 = 0x3f;
    *(uint8_t*)0x7fff001fede3 = 0x51;
    *(uint8_t*)0x7fff001fede2 = 0xdf;
    *(uint8_t*)0x7fff001fede1 = 0x71;
    *(uint64_t*)0x7fff001fede0 = v3935;

    // 0x141a81c7e: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v3999;

    // 0x141a81daa: cmp r9, rax
    *(bytes<0>*)<sym> = t305;

    // 0x141a81db1: and r8d, edx
    *(bytes<0>*)<sym> = t306;

    // 0x141a81ebf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x141a81ec6: movzx ebx, r9b
    *(bytes<0>*)<sym> = t308;
    *(bytes<0>*)<sym> = t309;

    // 0x141a81ece: add qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x97;
    *(uint8_t*)0x7fff001fee1e = 0xaf;
    *(uint8_t*)0x7fff001fee1d = 0xc7;
    *(uint8_t*)0x7fff001fee1c = 0xfe;
    *(uint8_t*)0x7fff001fee1b = 0xa5;
    *(uint8_t*)0x7fff001fee1a = 0x38;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v4691;

    // 0x141a81edb: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t310;
    *(uint8_t*)0x7fff001fee2e = t311;
    *(uint8_t*)0x7fff001fee2d = t312;
    *(uint8_t*)0x7fff001fee2c = t313;
    *(uint8_t*)0x7fff001fee2b = t314;
    *(uint8_t*)0x7fff001fee2a = t315;
    *(uint8_t*)0x7fff001fee29 = t316;
    *(uint64_t*)0x7fff001fee28 = v4714;

    // 0x141a81f01: and r10d, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x141a81f8d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t318;
    *(uint8_t*)0x7fff001fee46 = t319;
    *(uint8_t*)0x7fff001fee45 = t320;
    *(uint8_t*)0x7fff001fee44 = t321;
    *(uint8_t*)0x7fff001fee43 = t322;
    *(uint8_t*)0x7fff001fee42 = t323;
    *(uint8_t*)0x7fff001fee41 = t324;
    *(uint64_t*)0x7fff001fee40 = v4873;

    // 0x141a81f90: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v4953;

    // 0x141a81fac: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
    *(uint64_t*)0x7fff001fee70 = v5009;

    // 0x141a81fed: mov qword ptr [rdx + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t339;
    *(uint8_t*)0x7fff001feece = t340;
    *(uint8_t*)0x7fff001feecd = t341;
    *(uint8_t*)0x7fff001feecc = t342;
    *(uint8_t*)0x7fff001feecb = t343;
    *(uint8_t*)0x7fff001feeca = t344;
    *(uint8_t*)0x7fff001feec9 = t345;
    *(uint64_t*)0x7fff001feec8 = v5090;

    // 0x141a82008: mov qword ptr [rdx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v5137;

    // 0x141a82051: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v5230;

    // 0x141a82063: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
    *(uint64_t*)0x7fff001fef98 = v5255;

    // 0x141a82095: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v5308;

    // 0x141a8209c: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t374;
    *(uint8_t*)0x7fff001fefde = t375;
    *(uint8_t*)0x7fff001fefdd = t376;
    *(uint8_t*)0x7fff001fefdc = t377;
    *(uint8_t*)0x7fff001fefdb = t378;
    *(uint8_t*)0x7fff001fefda = t379;
    *(uint8_t*)0x7fff001fefd9 = t380;
    *(uint64_t*)0x7fff001fefd8 = v4809;

    // 0x1403af22c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1403af231;

    // 0x1403af239: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1403af23d;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t381;
    *(uint8_t*)0xfe35733f51df717f = t381;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t382;
    *(uint8_t*)0xfe35733f51df717f = t382;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t383;
    *(uint8_t*)0xfe35733f51df717f = t383;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t384;
    *(uint8_t*)0xfe35733f51df717f = t384;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t385;
    *(uint8_t*)0xfe35733f51df717f = t385;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t386;
    *(uint8_t*)0xfe35733f51df717f = t386;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t387;
    *(uint8_t*)0xfe35733f51df717f = t387;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t388;
    *(uint8_t*)0xfe35733f51df717f = t388;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t389;
    *(uint8_t*)0xfe35733f51df717f = t389;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t390;
    *(uint8_t*)0xfe35733f51df717f = t390;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t391;
    *(uint8_t*)0xfe35733f51df717f = t391;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t392;
    *(uint8_t*)0xfe35733f51df717f = t392;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t393;
    *(uint8_t*)0xfe35733f51df717f = t393;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t394;
    *(uint8_t*)0xfe35733f51df717f = t394;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t395;
    *(uint8_t*)0xfe35733f51df717f = t395;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t396;
    *(uint8_t*)0xfe35733f51df717f = t396;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t397;
    *(uint8_t*)0xfe35733f51df717f = t397;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t398;
    *(uint8_t*)0xfe35733f51df717f = t398;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t399;
    *(uint8_t*)0xfe35733f51df717f = t399;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t400;
    *(uint8_t*)0xfe35733f51df717f = t400;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t401;
    *(uint8_t*)0xfe35733f51df717f = t401;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t402;
    *(uint8_t*)0xfe35733f51df717f = t402;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t403;
    *(uint8_t*)0xfe35733f51df717f = t403;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t404;
    *(uint8_t*)0xfe35733f51df717f = t404;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t405;
    *(uint8_t*)0xfe35733f51df717f = t405;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t406;
    *(uint8_t*)0xfe35733f51df717f = t406;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t407;
    *(uint8_t*)0xfe35733f51df717f = t407;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t408;
    *(uint8_t*)0xfe35733f51df717f = t408;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t409;
    *(uint8_t*)0xfe35733f51df717f = t409;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t410;
    *(uint8_t*)0xfe35733f51df717f = t410;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t411;
    *(uint8_t*)0xfe35733f51df717f = t411;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t412;
    *(uint8_t*)0xfe35733f51df717f = t412;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t413;
    *(uint8_t*)0xfe35733f51df717f = t413;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t414;
    *(uint8_t*)0xfe35733f51df717f = t414;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t415;
    *(uint8_t*)0xfe35733f51df717f = t415;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t416;
    *(uint8_t*)0xfe35733f51df717f = t416;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t417;
    *(uint8_t*)0xfe35733f51df717f = t417;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t418;
    *(uint8_t*)0xfe35733f51df717f = t418;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t419;
    *(uint8_t*)0xfe35733f51df717f = t419;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t420;
    *(uint8_t*)0xfe35733f51df717f = t420;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t421;
    *(uint8_t*)0xfe35733f51df717f = t421;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t422;
    *(uint8_t*)0xfe35733f51df717f = t422;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t423;
    *(uint8_t*)0xfe35733f51df717f = t423;
```
