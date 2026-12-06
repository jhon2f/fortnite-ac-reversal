# Devirtualized pseudocode — chain driver_14042310f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042310f` |
| seed | `0x8e1081520cdeded0` |
| insns_emulated | `3417` |
| expected_insns | `707` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5f6a480cc59f3ac2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 722 |
| raw mem_writes | 6165 |
| stmts after lifting | 1747 |
| constant-only writes before fold | 941 |
| constant-only writes after fold  | 941 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x5f6a480cc59f265a
   rcx = 0x4965b4ba4d579e8e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x5f6a480cc59f3ac4
```

## CSE common sub-expressions

```
    t1 = (v3731 ^ v3729)
    t2 = (v3733 * v3729)
    t3 = (v3744 >> 0x3c)
    t4 = (v3753 >> 0x20)
    t5 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
    t6 = (v3771 ^ v3769)
    t7 = (v3773 * v3769)
    t8 = (v3784 >> 0x3c)
    t9 = (v3793 >> 0x20)
   t10 = (v3795 >> (zext<64>(extract<7:0>(v3786)) & 0x3f))
   t11 = (v3762 ^ v3740)
   t12 = (v3809 * v3729)
   t13 = (v3802 ^ v3780)
   t14 = (v3820 * v3769)
   t15 = (v3816 ^ v3827)
   t16 = (v3838 + v3831)
   t17 = (v3850 ^ v3848)
   t18 = (v3852 * v3848)
   t19 = (v3863 >> 0x3c)
   t20 = (v3872 >> 0x20)
   t21 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
   t22 = (v3881 ^ v3859)
   t23 = (v3888 * v3848)
   t24 = (v3895 ^ v3827)
   t25 = (v3906 ^ v3899)
   t26 = (v3917 ^ v3915)
   t27 = (v3919 * v3915)
   t28 = (v3930 >> 0x3c)
   t29 = (v3939 >> 0x20)
   t30 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
   t31 = (v3948 ^ v3926)
   t32 = (v3955 * v3915)
   t33 = (v3962 ^ v3827)
   t34 = (v3973 ^ v3966)
   t35 = (v3975 | v3908)
   t36 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
   t37 = (v2945 ^ v3998)
   t38 = (v4000 * v3998)
   t39 = (v4011 >> 0x3c)
   t40 = (v4020 >> 0x20)
   t41 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t42 = (v4029 ^ v4007)
   t43 = (v4036 * v3998)
   t44 = (v4043 ^ v3827)
   t45 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4073)
   t47 = (v4074 * v3840)
   t48 = (v4089 ^ v4085)
   t49 = (v4091 * v4085)
   t50 = (v4102 >> 0x3c)
   t51 = (v4111 >> 0x20)
   t52 = (v4113 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t53 = (v4129 ^ v4127)
   t54 = (v4133 * v4127)
   t55 = (v4144 >> 0x3c)
   t56 = (v4153 >> 0x20)
   t57 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t58 = (v4120 ^ v4098)
   t59 = (v4169 * v4085)
   t60 = (v4162 ^ v4140)
   t61 = (v4180 * v4127)
   t62 = (v4176 ^ v4187)
   t63 = (v4198 ^ v4191)
   t64 = (v4209 ^ v4207)
   t65 = (v4211 * v4207)
   t66 = (v4222 >> 0x3c)
   t67 = (v4231 >> 0x20)
   t68 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t69 = (v4240 ^ v4218)
   t70 = (v4247 * v4207)
   t71 = (v4254 ^ v4187)
   t72 = (v4265 ^ v4258)
   t73 = (v4296 - v4081)
   t74 = (v4267 | v4200)
   t75 = concat(0xf81f8f5ad4678, ((v4315 == 1) ? 0x1 : 0x0))
   t76 = (v4321 ^ v4319)
   t77 = (v4325 * v4319)
   t78 = (v4336 >> 0x3c)
   t79 = (v4345 >> 0x20)
   t80 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
   t81 = (v4354 ^ v4332)
   t82 = (v4361 * v4319)
   t83 = concat(0x0, (0x1 & ((v4315 == 1) ? 0x1 : 0x0)))
   t84 = (v4368 ^ v4187)
   t85 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t86 = (v4323 ^ v4407)
   t87 = (v4409 * v4407)
   t88 = (v4420 >> 0x3c)
   t89 = (v4429 >> 0x20)
   t90 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t91 = zext<?>(v4446)
   t92 = zext<?>(v4449)
   t93 = (v4438 ^ v4416)
   t94 = (v4457 * v4407)
   t95 = (v4464 ^ v4187)
   t96 = (v4306 + v4081)
   t97 = (v4468 - v4475)
   t98 = (v4531 + v4483)
   t99 = (v4533 * v4450)
  t100 = (v4545 - v4475)
  t101 = (v4547 - v4541)
  t102 = (v4618 - v4475)
  t103 = (v4620 - v4541)
  t104 = (v4648 ^ v4644)
  t105 = (v4650 * v4644)
  t106 = (v4661 >> 0x3c)
  t107 = (v4670 >> 0x20)
  t108 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
  t109 = (v4686 + v4636)
  t110 = (v4679 ^ v4657)
  t111 = (v4696 * v4644)
  t112 = (v4709 ^ v4707)
  t113 = (v4713 * v4707)
  t114 = (v4724 >> 0x3c)
  t115 = (v4733 >> 0x20)
  t116 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t117 = (v4742 ^ v4720)
  t118 = (v4749 * v4707)
  t119 = (v4703 ^ v4756)
  t120 = (v4769 ^ v4767)
  t121 = (v4771 * v4767)
  t122 = (v4782 >> 0x3c)
  t123 = (v4791 >> 0x20)
  t124 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
  t125 = (v4807 ^ v4760)
  t126 = (v4800 ^ v4778)
  t127 = (v4816 * v4767)
  t128 = (v4823 ^ v4756)
  t129 = (v4834 ^ v4827)
  t130 = (v4836 | v4809)
  t131 = concat(extract<63:8>(v4856), ((v4861 == 1) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v4856), 0x0)
  t133 = (v4874 ^ v4872)
  t134 = (v4876 * v4872)
  t135 = (v4887 >> 0x3c)
  t136 = (v4896 >> 0x20)
  t137 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
  t138 = (v4905 ^ v4883)
  t139 = (v4912 * v4872)
  t140 = (v4919 ^ v4756)
  t141 = concat(0x0, ((v4938 == 1) ? 0x1 : 0x0))
  t142 = (v4957 ^ v4955)
  t143 = (v4959 * v4955)
  t144 = (v4970 >> 0x3c)
  t145 = (v4979 >> 0x20)
  t146 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
  t147 = (v4988 ^ v4966)
  t148 = (v4995 * v4955)
  t149 = (v5002 ^ v4756)
  t150 = (v5013 - v4475)
  t151 = (v5015 - v4541)
  t152 = (v5047 + v5039)
  t153 = (v4475 + v2805)
  t154 = (v5057 + v4541)
  t155 = (v5089 + v5081)
  t156 = (v5122 & v5124)
  t157 = (v5126 + v5126)
  t158 = (v5124 + v5141)
  t159 = (v5143 - v5133)
  t160 = (v5145 & v5155)
  t161 = (v5164 >> 0x29)
  t162 = (v5173 >> 0x28)
  t163 = zext<?>(v5182)
  t164 = zext<?>(v5198)
  t165 = (v5147 & v5155)
  t166 = zext<?>(v5222)
  t167 = zext<?>(v5231)
  t168 = (v5232 << 0x29)
  t169 = (v5240 | v5207)
  t170 = (v5283 - v5247)
  t171 = (v5285 * v5274)
  t172 = -(v5247)
  t173 = (v5247 + v5293)
  t174 = (v5301 - v5293)
  t175 = (v5272 | v4278)
  t176 = (v5124 - v5397)
  t177 = (v5379 * v5399)
  t178 = (v5411 - v5397)
  t179 = (v5397 + v5407)
  t180 = (v5413 - v5407)
  t181 = (v5399 - v5407)
  t182 = (v5864 & v5866)
  t183 = (v5868 + v5868)
  t184 = (v5866 + v5883)
  t185 = (v5885 - v5875)
  t186 = (v5274 * v5901)
  t187 = (v5887 & v5616)
  t188 = (v5920 >> 0x25)
  t189 = (v5866 >> 0x24)
  t190 = zext<?>(v5936)
  t191 = zext<?>(v5952)
  t192 = (v5889 & v5616)
  t193 = zext<?>(v5976)
  t194 = zext<?>(v5985)
  t195 = (v5986 << 0x25)
  t196 = (v5994 | v5961)
  t197 = (v6008 - v5909)
  t198 = (v6032 - v5909)
  t199 = (v5006 - v6085)
  t200 = (v6095 + v6087)
  t201 = (v6148 * v6150)
  t202 = (v6158 * v6150)
  t203 = (v6170 + v6166)
  t204 = (v6194 + v6192)
  t205 = (v6152 + v2846)
  t206 = (v6232 + v6224)
  t207 = (v6234 + v5114)
  t208 = (v6472 * v6470)
  t209 = (v6478 >> 0x20)
  t210 = (v6487 >> 0x3c)
  t211 = (v6480 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t212 = (v6496 ^ v6474)
  t213 = (v6503 * v6470)
  t214 = (v6510 ^ v6462)
  t215 = (v6468 * v6514)
  t216 = (v6462 ^ v6464)
  t217 = (v6534 ^ v6530)
  t218 = (v6466 * v6514)
  t219 = (v6552 - v6548)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v2818)
  t305 = extract<55:48>(v2818)
  t306 = extract<47:40>(v2818)
  t307 = extract<39:32>(v2818)
  t308 = extract<31:24>(v2818)
  t309 = extract<23:16>(v2818)
  t310 = extract<15:8>(v2818)
  t311 = extract<63:56>(v2831)
  t312 = extract<55:48>(v2831)
  t313 = extract<47:40>(v2831)
  t314 = extract<39:32>(v2831)
  t315 = extract<31:24>(v2831)
  t316 = extract<23:16>(v2831)
  t317 = extract<15:8>(v2831)
  t318 = extract<63:56>(v2951)
  t319 = extract<55:48>(v2951)
  t320 = extract<47:40>(v2951)
  t321 = extract<39:32>(v2951)
  t322 = extract<31:24>(v2951)
  t323 = extract<23:16>(v2951)
  t324 = extract<15:8>(v2951)
  t325 = (v4047 - v4054)
  t326 = (extract<31:0>(v4071) & extract<31:0>(v3996))
  t327 = (v4379 - v4386)
  t328 = (0x1 & ((v4315 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v4445)
  t330 = (extract<31:0>(v4405) & v4446)
  t331 = (v4923 - v4930)
  t332 = (extract<31:0>(v5175) & 0x77a51)
  t333 = (v5157 - v5141)
  t334 = (extract<31:0>(v5166) + zext<?>(v5192))
  t335 = (v5157 - v5207)
  t336 = (v5198 - (v5182 + zext<?>(v5216)))
  t337 = (v5222 + 0x43bd28)
  t338 = extract<63:56>(v5114)
  t339 = extract<55:48>(v5114)
  t340 = extract<47:40>(v5114)
  t341 = extract<39:32>(v5114)
  t342 = extract<31:24>(v5114)
  t343 = extract<23:16>(v5114)
  t344 = extract<15:8>(v5114)
  t345 = extract<63:56>(v5347)
  t346 = extract<55:48>(v5347)
  t347 = extract<47:40>(v5347)
  t348 = extract<39:32>(v5347)
  t349 = extract<31:24>(v5347)
  t350 = extract<23:16>(v5347)
  t351 = extract<15:8>(v5347)
  t352 = extract<63:56>(v5379)
  t353 = extract<55:48>(v5379)
  t354 = extract<47:40>(v5379)
  t355 = extract<39:32>(v5379)
  t356 = extract<31:24>(v5379)
  t357 = extract<23:16>(v5379)
  t358 = extract<15:8>(v5379)
  t359 = extract<63:56>(v5471)
  t360 = extract<55:48>(v5471)
  t361 = extract<47:40>(v5471)
  t362 = extract<39:32>(v5471)
  t363 = extract<31:24>(v5471)
  t364 = extract<23:16>(v5471)
  t365 = extract<15:8>(v5471)
  t366 = (extract<31:0>(v5929) & 0x543dc55)
  t367 = (v5913 - v5883)
  t368 = (extract<31:0>(v5922) + zext<?>(v5946))
  t369 = (v5913 - v5961)
  t370 = (v5952 - (v5936 + zext<?>(v5970)))
  t371 = (v5976 + 0x6a1ee2a)
  t372 = extract<63:56>(v6066)
  t373 = extract<55:48>(v6066)
  t374 = extract<47:40>(v6066)
  t375 = extract<39:32>(v6066)
  t376 = extract<31:24>(v6066)
  t377 = extract<23:16>(v6066)
  t378 = extract<15:8>(v6066)
  t379 = extract<63:56>(v6314)
  t380 = extract<55:48>(v6314)
  t381 = extract<47:40>(v6314)
  t382 = extract<39:32>(v6314)
  t383 = extract<31:24>(v6314)
  t384 = extract<23:16>(v6314)
  t385 = extract<15:8>(v6314)
  t386 = extract<63:56>(v6290)
  t387 = extract<55:48>(v6290)
  t388 = extract<47:40>(v6290)
  t389 = extract<39:32>(v6290)
  t390 = extract<31:24>(v6290)
  t391 = extract<23:16>(v6290)
  t392 = extract<15:8>(v6290)
  t393 = extract<63:56>(v6312)
  t394 = extract<55:48>(v6312)
  t395 = extract<47:40>(v6312)
  t396 = extract<39:32>(v6312)
  t397 = extract<31:24>(v6312)
  t398 = extract<23:16>(v6312)
  t399 = extract<15:8>(v6312)
  t400 = extract<63:56>(v6298)
  t401 = extract<55:48>(v6298)
  t402 = extract<47:40>(v6298)
  t403 = extract<39:32>(v6298)
  t404 = extract<31:24>(v6298)
  t405 = extract<23:16>(v6298)
  t406 = extract<15:8>(v6298)
  t407 = extract<63:56>(v6330)
  t408 = extract<55:48>(v6330)
  t409 = extract<47:40>(v6330)
  t410 = extract<39:32>(v6330)
  t411 = extract<31:24>(v6330)
  t412 = extract<23:16>(v6330)
  t413 = extract<15:8>(v6330)
  t414 = extract<63:56>(v6320)
  t415 = extract<55:48>(v6320)
  t416 = extract<47:40>(v6320)
  t417 = extract<39:32>(v6320)
  t418 = extract<31:24>(v6320)
  t419 = extract<23:16>(v6320)
  t420 = extract<15:8>(v6320)
  t421 = extract<63:56>(v6328)
  t422 = extract<55:48>(v6328)
  t423 = extract<47:40>(v6328)
  t424 = extract<39:32>(v6328)
  t425 = extract<31:24>(v6328)
  t426 = extract<23:16>(v6328)
  t427 = extract<15:8>(v6328)
  t428 = extract<7:0>(v6554)
  t429 = (0x2 * extract<7:0>(v6554))
  t430 = (0x3 * extract<7:0>(v6554))
  t431 = (0x4 * extract<7:0>(v6554))
  t432 = (0x5 * extract<7:0>(v6554))
  t433 = (0x6 * extract<7:0>(v6554))
  t434 = (0x7 * extract<7:0>(v6554))
  t435 = (0x8 * extract<7:0>(v6554))
  t436 = (0x9 * extract<7:0>(v6554))
  t437 = (0xa * extract<7:0>(v6554))
  t438 = (0xb * extract<7:0>(v6554))
  t439 = (0xc * extract<7:0>(v6554))
  t440 = (0xd * extract<7:0>(v6554))
  t441 = (0xe * extract<7:0>(v6554))
  t442 = (0xf * extract<7:0>(v6554))
  t443 = (0x10 * extract<7:0>(v6554))
  t444 = (0x11 * extract<7:0>(v6554))
  t445 = (0x12 * extract<7:0>(v6554))
  t446 = (0x13 * extract<7:0>(v6554))
  t447 = (0x14 * extract<7:0>(v6554))
  t448 = (0x15 * extract<7:0>(v6554))
  t449 = (0x16 * extract<7:0>(v6554))
  t450 = (0x17 * extract<7:0>(v6554))
  t451 = (0x18 * extract<7:0>(v6554))
  t452 = (0x19 * extract<7:0>(v6554))
  t453 = (0x1a * extract<7:0>(v6554))
  t454 = (0x1b * extract<7:0>(v6554))
  t455 = (0x1c * extract<7:0>(v6554))
  t456 = (0x1d * extract<7:0>(v6554))
  t457 = (0x1e * extract<7:0>(v6554))
  t458 = (0x1f * extract<7:0>(v6554))
  t459 = (0x20 * extract<7:0>(v6554))
  t460 = (0x21 * extract<7:0>(v6554))
  t461 = (0x22 * extract<7:0>(v6554))
  t462 = (0x23 * extract<7:0>(v6554))
  t463 = (0x24 * extract<7:0>(v6554))
  t464 = (0x25 * extract<7:0>(v6554))
  t465 = (0x26 * extract<7:0>(v6554))
  t466 = (0x27 * extract<7:0>(v6554))
  t467 = (0x28 * extract<7:0>(v6554))
  t468 = (0x29 * extract<7:0>(v6554))
  t469 = (0x2a * extract<7:0>(v6554))
  t470 = (0x2b * extract<7:0>(v6554))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282b2af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411c8936: mov rbp, rsp
    rbp = v2783;

    // 0x1411c8940: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411c8948: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411c8951: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1411c895d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1411c8965: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1411c8971: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1411c898d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411c89ad: mov r10, rcx
    r10 = v2844;

    // 0x1411c89b0: mov rdx, rcx
    rdx = v2844;

    // 0x1411c89ca: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1411c89d6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1411c89e2: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1411c8a3f: mov rcx, rsi
    rcx = v2846;

    // 0x1411c8ab4: imul r8, rax
    r8 = v3166;

    // 0x1411c8ab8: mov rdx, rax
    rdx = v3145;

    // 0x1411c8b01: mov r14, rax
    r14 = v3238;

    // 0x1411c8b04: xor r14, r8
    r14 = v3267;

    // 0x1411c8b0b: mov rcx, r14
    rcx = v3278;

    // 0x1411c8b12: mov r9, r14
    r9 = v3278;

    // 0x1411c8b19: shr r9, cl
    r9 = v3293;

    // 0x1411c8b2d: mov r12, rax
    r12 = v3238;

    // 0x1411c8b30: xor r12, r15
    r12 = v3314;

    // 0x1411c8b37: mov rcx, r12
    rcx = v3336;

    // 0x1411c8b3e: mov r14, r12
    r14 = v3336;

    // 0x1411c8b60: mov r15, rax
    r15 = v3238;

    // 0x1411c8b67: xor r15, r8
    r15 = v3387;

    // 0x1411c8b6e: mov rcx, r15
    rcx = v3409;

    // 0x1411c8b75: mov r12, r15
    r12 = v3409;

    // 0x1411c8ba7: imul rsi, rdx
    rsi = v3259;

    // 0x1411c8bc0: or r15, rcx
    r15 = v3440;

    // 0x1411c8bd1: xor rax, r15
    rax = v3531;

    // 0x1411c8bd8: mov rcx, rax
    rcx = v3540;

    // 0x1411c8bdf: mov r12, rax
    r12 = v3540;

    // 0x1411c8c0d: imul r8, r15
    r8 = v3507;

    // 0x1411c8c58: add rsi, r8
    rsi = v3681;

    // 0x1411c8c5f: mov r12, r11
    r12 = v2878;

    // 0x1411c8c74: mov r10, rbx
    r10 = v2945;

    // 0x1411c8c77: xor r10, rsi
    r10 = t1;

    // 0x1411c8c7a: imul r10, rsi
    r10 = t2;

    // 0x1411c8c7e: mov rcx, r10
    rcx = v3740;

    // 0x1411c8c81: shr rcx, 0x3c
    rcx = t3;

    // 0x1411c8c85: mov r8, r10
    r8 = v3740;

    // 0x1411c8c88: shr r8, 0x20
    r8 = t4;

    // 0x1411c8c8c: shr r8, cl
    r8 = t5;

    // 0x1411c8c99: mov r14, rbx
    r14 = v2945;

    // 0x1411c8c9c: xor r14, rax
    r14 = t6;

    // 0x1411c8c9f: imul r14, rax
    r14 = t7;

    // 0x1411c8ca3: mov rcx, r14
    rcx = v3780;

    // 0x1411c8ca6: shr rcx, 0x3c
    rcx = t8;

    // 0x1411c8caa: mov rdx, r14
    rdx = v3780;

    // 0x1411c8cad: shr rdx, 0x20
    rdx = t9;

    // 0x1411c8cb1: shr rdx, cl
    rdx = t10;

    // 0x1411c8cb4: xor r8, r10
    r8 = t11;

    // 0x1411c8cb7: imul r8, rsi
    r8 = t12;

    // 0x1411c8cbb: xor rdx, r14
    rdx = t13;

    // 0x1411c8cbe: imul rdx, rax
    rdx = t14;

    // 0x1411c8cc2: xor r8, rdx
    r8 = t15;

    // 0x1411c8ccf: add rsi, r8
    rsi = t16;

    // 0x1411c8cdc: mov r8, rbx
    r8 = v2945;

    // 0x1411c8cdf: xor r8, rax
    r8 = t17;

    // 0x1411c8ce2: imul r8, rax
    r8 = t18;

    // 0x1411c8ce6: mov rcx, r8
    rcx = v3859;

    // 0x1411c8ce9: shr rcx, 0x3c
    rcx = t19;

    // 0x1411c8ced: mov r10, r8
    r10 = v3859;

    // 0x1411c8cf0: shr r10, 0x20
    r10 = t20;

    // 0x1411c8cf4: shr r10, cl
    r10 = t21;

    // 0x1411c8cf7: xor r10, r8
    r10 = t22;

    // 0x1411c8cfa: imul r10, rax
    r10 = t23;

    // 0x1411c8cfe: xor r10, rdx
    r10 = t24;

    // 0x1411c8d0b: xor rax, r10
    rax = t25;

    // 0x1411c8d18: mov r10, rbx
    r10 = v2945;

    // 0x1411c8d1b: xor r10, r8
    r10 = t26;

    // 0x1411c8d1e: imul r10, r8
    r10 = t27;

    // 0x1411c8d22: mov rcx, r10
    rcx = v3926;

    // 0x1411c8d25: shr rcx, 0x3c
    rcx = t28;

    // 0x1411c8d29: mov r14, r10
    r14 = v3926;

    // 0x1411c8d2c: shr r14, 0x20
    r14 = t29;

    // 0x1411c8d30: shr r14, cl
    r14 = t30;

    // 0x1411c8d33: xor r14, r10
    r14 = t31;

    // 0x1411c8d36: imul r14, r8
    r14 = t32;

    // 0x1411c8d3a: xor r14, rdx
    r14 = t33;

    // 0x1411c8d47: xor rcx, r14
    rcx = t34;

    // 0x1411c8d4d: or rcx, rax
    rcx = t35;

    // 0x1411c8d50: sete r8b
    r8 = t36;

    // 0x1411c8d5e: xor rbx, rax
    rbx = t37;

    // 0x1411c8d61: imul rbx, rax
    rbx = t38;

    // 0x1411c8d65: mov rcx, rbx
    rcx = v4007;

    // 0x1411c8d68: shr rcx, 0x3c
    rcx = t39;

    // 0x1411c8d6c: mov r10, rbx
    r10 = v4007;

    // 0x1411c8d6f: shr r10, 0x20
    r10 = t40;

    // 0x1411c8d73: shr r10, cl
    r10 = t41;

    // 0x1411c8d76: xor r10, rbx
    r10 = t42;

    // 0x1411c8d79: imul r10, rax
    r10 = t43;

    // 0x1411c8d7d: xor r10, rdx
    r10 = t44;

    // 0x1411c8d8f: sete dl
    rdx = t45;

    // 0x1411c8d92: and edx, r8d
    rdx = t46;

    // 0x1411c8d95: imul rdx, rsi
    rdx = t47;

    // 0x1411c8da3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2831;

    // 0x1411c8da7: mov r10, rsi
    r10 = v4087;

    // 0x1411c8daa: xor r10, r8
    r10 = t48;

    // 0x1411c8dad: imul r10, r8
    r10 = t49;

    // 0x1411c8db1: mov rcx, r10
    rcx = v4098;

    // 0x1411c8db4: shr rcx, 0x3c
    rcx = t50;

    // 0x1411c8db8: mov rdi, r10
    rdi = v4098;

    // 0x1411c8dbb: shr rdi, 0x20
    rdi = t51;

    // 0x1411c8dbf: shr rdi, cl
    rdi = t52;

    // 0x1411c8dcc: mov r14, rsi
    r14 = v4087;

    // 0x1411c8dcf: mov rbx, rsi
    rbx = v4087;

    // 0x1411c8dd2: xor r14, rax
    r14 = t53;

    // 0x1411c8dd5: imul r14, rax
    r14 = t54;

    // 0x1411c8dd9: mov rcx, r14
    rcx = v4140;

    // 0x1411c8ddc: shr rcx, 0x3c
    rcx = t55;

    // 0x1411c8de0: mov rsi, r14
    rsi = v4140;

    // 0x1411c8de3: shr rsi, 0x20
    rsi = t56;

    // 0x1411c8de7: shr rsi, cl
    rsi = t57;

    // 0x1411c8dea: xor rdi, r10
    rdi = t58;

    // 0x1411c8ded: imul rdi, r8
    rdi = t59;

    // 0x1411c8df1: xor rsi, r14
    rsi = t60;

    // 0x1411c8df4: imul rsi, rax
    rsi = t61;

    // 0x1411c8df8: xor rdi, rsi
    rdi = t62;

    // 0x1411c8e05: xor r8, rdi
    r8 = t63;

    // 0x1411c8e12: mov rdi, rbx
    rdi = v4131;

    // 0x1411c8e15: xor rdi, rax
    rdi = t64;

    // 0x1411c8e18: imul rdi, rax
    rdi = t65;

    // 0x1411c8e1c: mov rcx, rdi
    rcx = v4218;

    // 0x1411c8e1f: shr rcx, 0x3c
    rcx = t66;

    // 0x1411c8e23: mov r10, rdi
    r10 = v4218;

    // 0x1411c8e26: shr r10, 0x20
    r10 = t67;

    // 0x1411c8e2a: shr r10, cl
    r10 = t68;

    // 0x1411c8e2d: xor r10, rdi
    r10 = t69;

    // 0x1411c8e30: imul r10, rax
    r10 = t70;

    // 0x1411c8e34: xor r10, rsi
    r10 = t71;

    // 0x1411c8e41: xor rax, r10
    rax = t72;

    // 0x1411c8e47: mov r11, qword ptr [rbp - 8]
    r11 = v3145;

    // 0x1411c8e5c: sub r10, rdx
    r10 = t73;

    // 0x1411c8e5f: imul r10, rcx
    r10 = v4298;

    // 0x1411c8e63: or rax, r8
    rax = t74;

    // 0x1411c8e66: sete r9b
    r9 = t75;

    // 0x1411c8e74: mov r8, rbx
    r8 = v4131;

    // 0x1411c8e77: mov rax, rbx
    rax = v4131;

    // 0x1411c8e7a: xor r8, rdi
    r8 = t76;

    // 0x1411c8e7d: imul r8, rdi
    r8 = t77;

    // 0x1411c8e81: mov rcx, r8
    rcx = v4332;

    // 0x1411c8e84: shr rcx, 0x3c
    rcx = t78;

    // 0x1411c8e88: mov r14, r8
    r14 = v4332;

    // 0x1411c8e8b: shr r14, 0x20
    r14 = t79;

    // 0x1411c8e8f: shr r14, cl
    r14 = t80;

    // 0x1411c8e92: xor r14, r8
    r14 = t81;

    // 0x1411c8e95: imul r14, rdi
    r14 = t82;

    // 0x1411c8e99: and r11b, r9b
    r11 = t83;

    // 0x1411c8e9c: xor r14, rsi
    r14 = t84;

    // 0x1411c8eae: sete cl
    rcx = t85;

    // 0x1411c8eb1: mov rbx, rcx
    rbx = v4403;

    // 0x1411c8ebe: xor rax, r9
    rax = t86;

    // 0x1411c8ec1: imul rax, r9
    rax = t87;

    // 0x1411c8ec5: mov rcx, rax
    rcx = v4416;

    // 0x1411c8ec8: shr rcx, 0x3c
    rcx = t88;

    // 0x1411c8ecc: mov rdi, rax
    rdi = v4416;

    // 0x1411c8ecf: shr rdi, 0x20
    rdi = t89;

    // 0x1411c8ed3: shr rdi, cl
    rdi = t90;

    // 0x1411c8ed6: movzx ecx, r11b
    rcx = t91;

    // 0x1411c8eda: and ebx, ecx
    rbx = t92;

    // 0x1411c8edc: xor rdi, rax
    rdi = t93;

    // 0x1411c8edf: imul rdi, r9
    rdi = t94;

    // 0x1411c8ee3: xor rdi, rsi
    rdi = t95;

    // 0x1411c8ee6: add r10, rdx
    r10 = t96;

    // 0x1411c8ee9: sub rdi, r10
    rdi = t97;

    // 0x1411c8ef6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3238;

    // 0x1411c8efa: xor rsi, rax
    rsi = v4491;

    // 0x1411c8f01: mov rcx, rsi
    rcx = v4502;

    // 0x1411c8f08: mov rdx, rsi
    rdx = v4502;

    // 0x1411c8f1c: add r8, rdi
    r8 = t98;

    // 0x1411c8f1f: imul r8, rbx
    r8 = t99;

    // 0x1411c8f2d: sub rdi, r10
    rdi = t100;

    // 0x1411c8f30: sub rdi, r8
    rdi = t101;

    // 0x1411c8f54: mov rax, rdx
    rax = v4574;

    // 0x1411c8f57: sub rax, r10
    rax = t102;

    // 0x1411c8f5a: sub rax, r8
    rax = t103;

    // 0x1411c8f5d: sub rax, rdi
    rax = v4628;

    // 0x1411c8f6a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2951;

    // 0x1411c8f6e: mov r12, rdx
    r12 = v4646;

    // 0x1411c8f71: xor r12, r9
    r12 = t104;

    // 0x1411c8f74: imul r12, r9
    r12 = t105;

    // 0x1411c8f78: mov rcx, r12
    rcx = v4657;

    // 0x1411c8f7b: shr rcx, 0x3c
    rcx = t106;

    // 0x1411c8f7f: mov r14, r12
    r14 = v4657;

    // 0x1411c8f82: shr r14, 0x20
    r14 = t107;

    // 0x1411c8f86: shr r14, cl
    r14 = t108;

    // 0x1411c8f93: add rsi, rax
    rsi = t109;

    // 0x1411c8f96: xor r14, r12
    r14 = t110;

    // 0x1411c8f99: imul r14, r9
    r14 = t111;

    // 0x1411c8fa7: mov r12, rdx
    r12 = v4646;

    // 0x1411c8faa: mov r13, rdx
    r13 = v4646;

    // 0x1411c8fad: xor r12, r9
    r12 = t112;

    // 0x1411c8fb0: imul r12, r9
    r12 = t113;

    // 0x1411c8fb4: mov rcx, r12
    rcx = v4720;

    // 0x1411c8fb7: shr rcx, 0x3c
    rcx = t114;

    // 0x1411c8fbb: mov rdx, r12
    rdx = v4720;

    // 0x1411c8fbe: shr rdx, 0x20
    rdx = t115;

    // 0x1411c8fc2: shr rdx, cl
    rdx = t116;

    // 0x1411c8fc5: xor rdx, r12
    rdx = t117;

    // 0x1411c8fc8: imul rdx, r9
    rdx = t118;

    // 0x1411c8fcc: xor r14, rdx
    r14 = t119;

    // 0x1411c8fd9: mov rax, r13
    rax = v4711;

    // 0x1411c8fdc: xor rax, r9
    rax = t120;

    // 0x1411c8fdf: imul rax, r9
    rax = t121;

    // 0x1411c8fe3: mov rcx, rax
    rcx = v4778;

    // 0x1411c8fe6: shr rcx, 0x3c
    rcx = t122;

    // 0x1411c8fea: mov r12, rax
    r12 = v4778;

    // 0x1411c8fed: shr r12, 0x20
    r12 = t123;

    // 0x1411c8ff1: shr r12, cl
    r12 = t124;

    // 0x1411c8ffe: xor rcx, r14
    rcx = t125;

    // 0x1411c9001: xor r12, rax
    r12 = t126;

    // 0x1411c9004: imul r12, r9
    r12 = t127;

    // 0x1411c9008: xor r12, rdx
    r12 = t128;

    // 0x1411c9015: xor rax, r12
    rax = t129;

    // 0x1411c9018: mov r9, qword ptr [rbp - 0x10]
    r9 = v2878;

    // 0x1411c9023: or rax, rcx
    rax = t130;

    // 0x1411c9026: sete al
    rax = t131;

    // 0x1411c9029: and al, r9b
    rax = t132;

    // 0x1411c9036: mov r14, r13
    r14 = v4711;

    // 0x1411c9039: xor r14, r9
    r14 = t133;

    // 0x1411c903c: imul r14, r9
    r14 = t134;

    // 0x1411c9040: mov rcx, r14
    rcx = v4883;

    // 0x1411c9043: shr rcx, 0x3c
    rcx = t135;

    // 0x1411c9047: mov r12, r14
    r12 = v4883;

    // 0x1411c904a: shr r12, 0x20
    r12 = t136;

    // 0x1411c904e: shr r12, cl
    r12 = t137;

    // 0x1411c9051: xor r12, r14
    r12 = t138;

    // 0x1411c9054: imul r12, r9
    r12 = t139;

    // 0x1411c9058: xor r12, rdx
    r12 = t140;

    // 0x1411c906d: sete cl
    rcx = t141;

    // 0x1411c9075: mov r14, rcx
    r14 = v4946;

    // 0x1411c9082: mov r12, r13
    r12 = v4711;

    // 0x1411c9085: xor r12, rax
    r12 = t142;

    // 0x1411c9088: imul r12, rax
    r12 = t143;

    // 0x1411c908c: mov rcx, r12
    rcx = v4966;

    // 0x1411c908f: shr rcx, 0x3c
    rcx = t144;

    // 0x1411c9093: mov r9, r12
    r9 = v4966;

    // 0x1411c9096: shr r9, 0x20
    r9 = t145;

    // 0x1411c909a: shr r9, cl
    r9 = t146;

    // 0x1411c909d: xor r9, r12
    r9 = t147;

    // 0x1411c90a0: imul r9, rax
    r9 = t148;

    // 0x1411c90a4: xor r9, rdx
    r9 = t149;

    // 0x1411c90a7: mov rax, r9
    rax = v5006;

    // 0x1411c90aa: sub rax, r10
    rax = t150;

    // 0x1411c90ad: sub rax, r8
    rax = t151;

    // 0x1411c90b0: sub rax, rdi
    rax = v5023;

    // 0x1411c90b3: sub rax, rsi
    rax = v5031;

    // 0x1411c90c0: add rcx, rax
    rcx = t152;

    // 0x1411c90c3: add r10, qword ptr [rbp - 0x58]
    r10 = t153;

    // 0x1411c90c7: add r10, r8
    r10 = t154;

    // 0x1411c90ca: add r10, rdi
    r10 = v5065;

    // 0x1411c90cd: add r10, rsi
    r10 = v5073;

    // 0x1411c90da: add r13, r10
    r13 = t155;

    // 0x1411c90e5: add r13, rcx
    r13 = v5091;

    // 0x1411c90f2: mov r12, qword ptr [rbp - 0x30]
    r12 = v2831;

    // 0x1411c90f6: and rcx, r12
    rcx = t156;

    // 0x1411c90f9: add rcx, rcx
    rcx = t157;

    // 0x1411c9106: lea rdx, [r12 + rsi]
    rdx = t158;

    // 0x1411c910a: mov rdi, rdx
    rdi = v5143;

    // 0x1411c910d: sub rdx, rcx
    rdx = t159;

    // 0x1411c911a: and rdi, r8
    rdi = t160;

    // 0x1411c911d: mov rcx, r12
    rcx = v5124;

    // 0x1411c9120: shr rcx, 0x29
    rcx = t161;

    // 0x1411c9124: mov r10, r12
    r10 = v5124;

    // 0x1411c9127: shr r10, 0x28
    r10 = t162;

    // 0x1411c912b: and r10d, 0x77a51
    r10 = t163;

    // 0x1411c9135: adc ecx, 0
    rcx = t164;

    // 0x1411c9138: and rdx, r8
    rdx = t165;

    // 0x1411c913e: sbb ecx, r10d
    rcx = t166;

    // 0x1411c9141: add ecx, 0x43bd28
    rcx = t167;

    // 0x1411c9147: shl rcx, 0x29
    rcx = t168;

    // 0x1411c914b: or rcx, rdx
    rcx = t169;

    // 0x1411c915d: mov r8, rbx
    r8 = v4450;

    // 0x1411c9160: or r10, rbx
    r10 = v4450;

    // 0x1411c9163: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x1411c9167: mov rdx, rdi
    rdx = v5281;

    // 0x1411c916a: sub rdx, rcx
    rdx = t170;

    // 0x1411c916d: imul rdx, r10
    rdx = t171;

    // 0x1411c9171: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3238;

    // 0x1411c9175: mov rsi, rbx
    rsi = v5297;

    // 0x1411c9178: sub rsi, rcx
    rsi = t172;

    // 0x1411c917b: add rcx, rdx
    rcx = t173;

    // 0x1411c917e: sub rsi, rdx
    rsi = t174;

    // 0x1411c9181: or r15, r14
    r15 = v4953;

    // 0x1411c9184: mov rdx, r15
    rdx = v5325;

    // 0x1411c9187: mov r11, qword ptr [rbp - 8]
    r11 = v4601;

    // 0x1411c918b: or rdx, r11
    rdx = v5334;

    // 0x1411c9192: add rsi, rcx
    rsi = v5309;

    // 0x1411c9195: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x1411c91a0: or r8, qword ptr [rbp - 0x60]
    r8 = t175;

    // 0x1411c91a8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2964;

    // 0x1411c91ac: sub r12, rsi
    r12 = t176;

    // 0x1411c91af: imul r8, r12
    r8 = t177;

    // 0x1411c91b3: mov rdx, rdi
    rdx = v5281;

    // 0x1411c91b6: sub rdx, rsi
    rdx = t178;

    // 0x1411c91b9: add rsi, r8
    rsi = t179;

    // 0x1411c91bc: sub rdx, r8
    rdx = t180;

    // 0x1411c91bf: sub r12, r8
    r12 = t181;

    // 0x1411c91c6: add rsi, rdx
    rsi = v5421;

    // 0x1411c91c9: mov rcx, r12
    rcx = v5437;

    // 0x1411c91cc: sub rcx, rdx
    rcx = v5457;

    // 0x1411c91d3: add rcx, rsi
    rcx = v5449;

    // 0x1411c91e7: mov r11, rbx
    r11 = v5297;

    // 0x1411c91ea: xor r11, rsi
    r11 = v5490;

    // 0x1411c91f1: mov rcx, r11
    rcx = v5501;

    // 0x1411c91f8: mov rdi, r11
    rdi = v5501;

    // 0x1411c920c: xor rbx, r8
    rbx = v5530;

    // 0x1411c9213: mov rcx, rbx
    rcx = v5539;

    // 0x1411c921a: mov rdx, rbx
    rdx = v5539;

    // 0x1411c9259: mov r12, qword ptr [rbp - 0x40]
    r12 = v2844;

    // 0x1411c925d: mov r8, r12
    r8 = v5618;

    // 0x1411c926a: mov rsi, r12
    rsi = v5618;

    // 0x1411c9296: add r8, r12
    r8 = v5618;

    // 0x1411c92a0: mov r8, qword ptr [rbp - 0x78]
    r8 = v3084;

    // 0x1411c92a4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2880;

    // 0x1411c92a8: sub r8, rdi
    r8 = v5721;

    // 0x1411c92ab: mov rbx, qword ptr [rbp - 8]
    rbx = v4601;

    // 0x1411c92b3: add r8, rdi
    r8 = v5723;

    // 0x1411c92d0: mov rdi, rdx
    rdi = v5758;

    // 0x1411c92fa: sub rsi, r8
    rsi = v5829;

    // 0x1411c9301: add rsi, r8
    rsi = v5739;

    // 0x1411c9315: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x1411c9319: and rdx, r11
    rdx = t182;

    // 0x1411c931c: add rdx, rdx
    rdx = t183;

    // 0x1411c9329: lea rsi, [r11 + rdi]
    rsi = t184;

    // 0x1411c932d: mov r8, rsi
    r8 = v5885;

    // 0x1411c9330: sub rsi, rdx
    rsi = t185;

    // 0x1411c9333: mov r12, qword ptr [rbp - 0x38]
    r12 = v2951;

    // 0x1411c9337: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3238;

    // 0x1411c933b: sub r12, rcx
    r12 = v5897;

    // 0x1411c933e: imul r10, r12
    r10 = t186;

    // 0x1411c9342: and r8, rax
    r8 = t187;

    // 0x1411c9345: mov rdx, r11
    rdx = v5866;

    // 0x1411c9348: shr rdx, 0x25
    rdx = t188;

    // 0x1411c934c: shr r11, 0x24
    r11 = t189;

    // 0x1411c9350: and r11d, 0x543dc55
    r11 = t190;

    // 0x1411c935a: adc edx, 0
    rdx = t191;

    // 0x1411c935d: and rsi, rax
    rsi = t192;

    // 0x1411c9363: sbb edx, r11d
    rdx = t193;

    // 0x1411c9366: add edx, 0x6a1ee2a
    rdx = t194;

    // 0x1411c936c: shl rdx, 0x25
    rdx = t195;

    // 0x1411c9370: or rdx, rsi
    rdx = t196;

    // 0x1411c9373: sub rdx, rcx
    rdx = v6001;

    // 0x1411c9376: add rcx, r10
    rcx = v5909;

    // 0x1411c9379: sub rdx, r10
    rdx = t197;

    // 0x1411c937c: mov rsi, r12
    rsi = v5901;

    // 0x1411c937f: sub rsi, r10
    rsi = t198;

    // 0x1411c9386: add rcx, rdx
    rcx = v6016;

    // 0x1411c9389: sub rsi, rdx
    rsi = v6034;

    // 0x1411c9390: add rsi, rcx
    rsi = v6046;

    // 0x1411c939a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4574;

    // 0x1411c939e: sub r9, rdx
    r9 = t199;

    // 0x1411c93ab: add rcx, r9
    rcx = t200;

    // 0x1411c93b7: mov rsi, rdx
    rsi = v6109;

    // 0x1411c93c7: add rdx, rcx
    rdx = v6121;

    // 0x1411c93db: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5379;

    // 0x1411c93df: imul rcx, rdx
    rcx = t201;

    // 0x1411c93f4: imul rsi, rdx
    rsi = t202;

    // 0x1411c9402: add rdx, rsi
    rdx = t203;

    // 0x1411c9409: sub rsi, rdx
    rsi = v6166;

    // 0x1411c940c: mov rdi, rsi
    rdi = v6184;

    // 0x1411c9419: add rsi, rdi
    rsi = t204;

    // 0x1411c9420: add rcx, qword ptr [rbp - 0x50]
    rcx = t205;

    // 0x1411c9424: add rcx, rdx
    rcx = v6208;

    // 0x1411c9427: add rcx, rsi
    rcx = v6216;

    // 0x1411c9434: add rdx, rcx
    rdx = t206;

    // 0x1411c9437: add rdx, r13
    rdx = t207;

    // 0x1411c943a: mov r12, r14
    r12 = v5355;

    // 0x1411c9444: pop rbp
    rbp = v2057;

    // 0x1403ee194: mov rsp, r12
    rsp = v6250;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5347;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5471;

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
    rax = v5845;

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
    rdx = v6066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004edf7: mov rsi, rdx
    rsi = v6334;

    // 0x14004edfa: mov rdi, rcx
    rdi = v6278;

    // 0x14004edfd: movabs r9, 0xeeffc3ec6e56cfd8
    r9 = 0xeeffc3ec6e56cfd8;

    // 0x14004ee25: mov rdx, rcx
    rdx = v6278;

    // 0x14004ee28: imul rdx, rax
    rdx = t208;

    // 0x14004ee2c: mov rbp, rdx
    rbp = v6474;

    // 0x14004ee2f: shr rbp, 0x20
    rbp = t209;

    // 0x14004ee33: mov rcx, rdx
    rcx = v6474;

    // 0x14004ee36: shr rcx, 0x3c
    rcx = t210;

    // 0x14004ee3a: shr rbp, cl
    rbp = t211;

    // 0x14004ee3d: xor rbp, rdx
    rbp = t212;

    // 0x14004ee40: imul rbp, rax
    rbp = t213;

    // 0x14004ee44: xor rbp, rdi
    rbp = t214;

    // 0x14004efde: imul r10, rbp
    r10 = t215;

    // 0x14004efe2: xor rdi, r9
    rdi = t216;

    // 0x14004efe5: xor rdi, r10
    rdi = t217;

    // 0x14004efe8: imul r8, rbp
    r8 = t218;

    // 0x14004eff3: sub rax, r8
    rax = t219;

    // 0x14004eff6: mov rcx, rdi
    rcx = v6541;

    // 0x14004eff9: mov rdx, rsi
    rdx = v6460;

    // 0x14004effc: call rax
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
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
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140423126: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282b2c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282b2ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14282b2e3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411c8935: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411c8944: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x1f;
    *(uint8_t*)0x7fff001fedde = 0xab;
    *(uint8_t*)0x7fff001feddd = 0xde;
    *(uint8_t*)0x7fff001feddc = 0xe2;
    *(uint8_t*)0x7fff001feddb = 0x8b;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0x69;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1411c894d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t304;
    *(uint8_t*)0x7fff001fedee = t305;
    *(uint8_t*)0x7fff001feded = t306;
    *(uint8_t*)0x7fff001fedec = t307;
    *(uint8_t*)0x7fff001fedeb = t308;
    *(uint8_t*)0x7fff001fedea = t309;
    *(uint8_t*)0x7fff001fede9 = t310;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x1411c8959: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t311;
    *(uint8_t*)0x7fff001fee06 = t312;
    *(uint8_t*)0x7fff001fee05 = t313;
    *(uint8_t*)0x7fff001fee04 = t314;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1411c896d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2846;

    // 0x1411c8986: cmp r13, rax
    *(bytes<0>*)<sym> = 0xafc6d5c5e85a2bb0;

    // 0x1411c8995: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2880;

    // 0x1411c89b3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x1411c89de: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t318;
    *(uint8_t*)0x7fff001fedfe = t319;
    *(uint8_t*)0x7fff001fedfd = t320;
    *(uint8_t*)0x7fff001fedfc = t321;
    *(uint8_t*)0x7fff001fedfb = t322;
    *(uint8_t*)0x7fff001fedfa = t323;
    *(uint8_t*)0x7fff001fedf9 = t324;
    *(uint64_t*)0x7fff001fedf8 = v2951;

    // 0x1411c89ea: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0xd4;
    *(uint8_t*)0x7fff001fedc5 = 0xc8;
    *(uint8_t*)0x7fff001fedc4 = 0x22;
    *(uint8_t*)0x7fff001fedc3 = 0x97;
    *(uint8_t*)0x7fff001fedc2 = 0x2f;
    *(uint8_t*)0x7fff001fedc1 = 0xe1;
    *(uint64_t*)0x7fff001fedc0 = v2964;

    // 0x1411c89ee: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x1411c8a2e: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001feda0 = v3018;

    // 0x1411c8a5c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x83;
    *(uint8_t*)0x7fff001fedbe = 0x23;
    *(uint8_t*)0x7fff001fedbd = 0x83;
    *(uint8_t*)0x7fff001fedbc = 0x86;
    *(uint8_t*)0x7fff001fedbb = 0xa1;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0xf2;
    *(uint64_t*)0x7fff001fedb8 = v3084;

    // 0x1411c8a60: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001feda7 = 0x83;
    *(uint8_t*)0x7fff001feda6 = 0x23;
    *(uint8_t*)0x7fff001feda5 = 0x83;
    *(uint8_t*)0x7fff001feda4 = 0x86;
    *(uint8_t*)0x7fff001feda3 = 0xa1;
    *(uint8_t*)0x7fff001feda2 = 0x3d;
    *(uint8_t*)0x7fff001feda1 = 0xf2;
    *(uint64_t*)0x7fff001feda0 = v3084;

    // 0x1411c8a6e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x17d2d0faa670ccd7;

    // 0x1411c8a81: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x17d2d0faa670ccd8;

    // 0x1411c8abb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3145;

    // 0x1411c8b29: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1411c8b63: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3238;

    // 0x1411c8b96: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3365;

    // 0x1411c8c00: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c8c62: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1411c8c66: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v3693;

    // 0x1411c8d8c: cmp r10, rax
    *(bytes<0>*)<sym> = t325;

    // 0x1411c8d92: and edx, r8d
    *(bytes<0>*)<sym> = t326;

    // 0x1411c8e4e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4278;

    // 0x1411c8eab: cmp r14, rdi
    *(bytes<0>*)<sym> = t327;

    // 0x1411c8ed6: movzx ecx, r11b
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x1411c8eda: and ebx, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x1411c8f3e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x5a;
    *(uint8_t*)0x7fff001fee1e = 0x58;
    *(uint8_t*)0x7fff001fee1d = 0xef;
    *(uint8_t*)0x7fff001fee1c = 0x12;
    *(uint8_t*)0x7fff001fee1b = 0xae;
    *(uint8_t*)0x7fff001fee1a = 0x34;
    *(uint8_t*)0x7fff001fee19 = 0x3f;
    *(uint64_t*)0x7fff001fee18 = v4574;

    // 0x1411c8f4c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4601;

    // 0x1411c9065: cmp r12, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1411c90e1: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4953;

    // 0x1411c912b: and r10d, 0x77a51
    *(bytes<0>*)<sym> = t332;

    // 0x1411c9132: cmp rdi, rsi
    *(bytes<0>*)<sym> = t333;

    // 0x1411c9135: adc ecx, 0
    *(bytes<0>*)<sym> = t334;

    // 0x1411c913b: cmp rdi, rdx
    *(bytes<0>*)<sym> = t335;

    // 0x1411c913e: sbb ecx, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x1411c9141: add ecx, 0x43bd28
    *(bytes<0>*)<sym> = t337;

    // 0x1411c9199: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v5114;

    // 0x1411c919c: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v5347;

    // 0x1411c91a4: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = v5379;

    // 0x1411c91d6: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
    *(uint64_t*)0x7fff001feec8 = v5471;

    // 0x1411c9275: cmp r11, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffa8;

    // 0x1411c9299: mov qword ptr [r14 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5702;

    // 0x1411c92e0: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1411c9304: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5845;

    // 0x1411c9350: and r11d, 0x543dc55
    *(bytes<0>*)<sym> = t366;

    // 0x1411c9357: cmp r8, rdi
    *(bytes<0>*)<sym> = t367;

    // 0x1411c935a: adc edx, 0
    *(bytes<0>*)<sym> = t368;

    // 0x1411c9360: cmp r8, rsi
    *(bytes<0>*)<sym> = t369;

    // 0x1411c9363: sbb edx, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x1411c9366: add edx, 0x6a1ee2a
    *(bytes<0>*)<sym> = t371;

    // 0x1411c9393: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v6066;

    // 0x1411c93ca: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6129;

    // 0x1403ee197: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ee19c;

    // 0x1403ee1a4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1403ee1a8;

    // 0x14004ede7: push r15
    *(uint8_t*)0x7fff001feff7 = t379;
    *(uint8_t*)0x7fff001feff6 = t380;
    *(uint8_t*)0x7fff001feff5 = t381;
    *(uint8_t*)0x7fff001feff4 = t382;
    *(uint8_t*)0x7fff001feff3 = t383;
    *(uint8_t*)0x7fff001feff2 = t384;
    *(uint8_t*)0x7fff001feff1 = t385;
    *(uint64_t*)0x7fff001feff0 = v6314;

    // 0x14004ede9: push r14
    *(uint8_t*)0x7fff001fefef = t386;
    *(uint8_t*)0x7fff001fefee = t387;
    *(uint8_t*)0x7fff001fefed = t388;
    *(uint8_t*)0x7fff001fefec = t389;
    *(uint8_t*)0x7fff001fefeb = t390;
    *(uint8_t*)0x7fff001fefea = t391;
    *(uint8_t*)0x7fff001fefe9 = t392;
    *(uint64_t*)0x7fff001fefe8 = v6290;

    // 0x14004edeb: push r13
    *(uint8_t*)0x7fff001fefe7 = t393;
    *(uint8_t*)0x7fff001fefe6 = t394;
    *(uint8_t*)0x7fff001fefe5 = t395;
    *(uint8_t*)0x7fff001fefe4 = t396;
    *(uint8_t*)0x7fff001fefe3 = t397;
    *(uint8_t*)0x7fff001fefe2 = t398;
    *(uint8_t*)0x7fff001fefe1 = t399;
    *(uint64_t*)0x7fff001fefe0 = v6312;

    // 0x14004eded: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6288;

    // 0x14004edef: push rsi
    *(uint8_t*)0x7fff001fefd7 = t400;
    *(uint8_t*)0x7fff001fefd6 = t401;
    *(uint8_t*)0x7fff001fefd5 = t402;
    *(uint8_t*)0x7fff001fefd4 = t403;
    *(uint8_t*)0x7fff001fefd3 = t404;
    *(uint8_t*)0x7fff001fefd2 = t405;
    *(uint8_t*)0x7fff001fefd1 = t406;
    *(uint64_t*)0x7fff001fefd0 = v6298;

    // 0x14004edf0: push rdi
    *(uint8_t*)0x7fff001fefcf = t407;
    *(uint8_t*)0x7fff001fefce = t408;
    *(uint8_t*)0x7fff001fefcd = t409;
    *(uint8_t*)0x7fff001fefcc = t410;
    *(uint8_t*)0x7fff001fefcb = t411;
    *(uint8_t*)0x7fff001fefca = t412;
    *(uint8_t*)0x7fff001fefc9 = t413;
    *(uint64_t*)0x7fff001fefc8 = v6330;

    // 0x14004edf1: push rbp
    *(uint8_t*)0x7fff001fefc7 = t414;
    *(uint8_t*)0x7fff001fefc6 = t415;
    *(uint8_t*)0x7fff001fefc5 = t416;
    *(uint8_t*)0x7fff001fefc4 = t417;
    *(uint8_t*)0x7fff001fefc3 = t418;
    *(uint8_t*)0x7fff001fefc2 = t419;
    *(uint8_t*)0x7fff001fefc1 = t420;
    *(uint64_t*)0x7fff001fefc0 = v6320;

    // 0x14004edf2: push rbx
    *(uint8_t*)0x7fff001fefbf = t421;
    *(uint8_t*)0x7fff001fefbe = t422;
    *(uint8_t*)0x7fff001fefbd = t423;
    *(uint8_t*)0x7fff001fefbc = t424;
    *(uint8_t*)0x7fff001fefbb = t425;
    *(uint8_t*)0x7fff001fefba = t426;
    *(uint8_t*)0x7fff001fefb9 = t427;
    *(uint64_t*)0x7fff001fefb8 = v6328;

    // 0x14004ee47: cmp qword ptr [rsi + 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004effc: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x4;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = 0x14004effe;

    // 0x5f6a480cc59f265a: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t428;
    *(uint8_t*)0x5f6a480cc59f265a = t428;

    // 0x5f6a480cc59f265c: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t429;
    *(uint8_t*)0x5f6a480cc59f265a = t429;

    // 0x5f6a480cc59f265e: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t430;
    *(uint8_t*)0x5f6a480cc59f265a = t430;

    // 0x5f6a480cc59f2660: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t431;
    *(uint8_t*)0x5f6a480cc59f265a = t431;

    // 0x5f6a480cc59f2662: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t432;
    *(uint8_t*)0x5f6a480cc59f265a = t432;

    // 0x5f6a480cc59f2664: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t433;
    *(uint8_t*)0x5f6a480cc59f265a = t433;

    // 0x5f6a480cc59f2666: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t434;
    *(uint8_t*)0x5f6a480cc59f265a = t434;

    // 0x5f6a480cc59f2668: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t435;
    *(uint8_t*)0x5f6a480cc59f265a = t435;

    // 0x5f6a480cc59f266a: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t436;
    *(uint8_t*)0x5f6a480cc59f265a = t436;

    // 0x5f6a480cc59f266c: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t437;
    *(uint8_t*)0x5f6a480cc59f265a = t437;

    // 0x5f6a480cc59f266e: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t438;
    *(uint8_t*)0x5f6a480cc59f265a = t438;

    // 0x5f6a480cc59f2670: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t439;
    *(uint8_t*)0x5f6a480cc59f265a = t439;

    // 0x5f6a480cc59f2672: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t440;
    *(uint8_t*)0x5f6a480cc59f265a = t440;

    // 0x5f6a480cc59f2674: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t441;
    *(uint8_t*)0x5f6a480cc59f265a = t441;

    // 0x5f6a480cc59f2676: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t442;
    *(uint8_t*)0x5f6a480cc59f265a = t442;

    // 0x5f6a480cc59f2678: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t443;
    *(uint8_t*)0x5f6a480cc59f265a = t443;

    // 0x5f6a480cc59f267a: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t444;
    *(uint8_t*)0x5f6a480cc59f265a = t444;

    // 0x5f6a480cc59f267c: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t445;
    *(uint8_t*)0x5f6a480cc59f265a = t445;

    // 0x5f6a480cc59f267e: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t446;
    *(uint8_t*)0x5f6a480cc59f265a = t446;

    // 0x5f6a480cc59f2680: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t447;
    *(uint8_t*)0x5f6a480cc59f265a = t447;

    // 0x5f6a480cc59f2682: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t448;
    *(uint8_t*)0x5f6a480cc59f265a = t448;

    // 0x5f6a480cc59f2684: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t449;
    *(uint8_t*)0x5f6a480cc59f265a = t449;

    // 0x5f6a480cc59f2686: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t450;
    *(uint8_t*)0x5f6a480cc59f265a = t450;

    // 0x5f6a480cc59f2688: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t451;
    *(uint8_t*)0x5f6a480cc59f265a = t451;

    // 0x5f6a480cc59f268a: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t452;
    *(uint8_t*)0x5f6a480cc59f265a = t452;

    // 0x5f6a480cc59f268c: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t453;
    *(uint8_t*)0x5f6a480cc59f265a = t453;

    // 0x5f6a480cc59f268e: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t454;
    *(uint8_t*)0x5f6a480cc59f265a = t454;

    // 0x5f6a480cc59f2690: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t455;
    *(uint8_t*)0x5f6a480cc59f265a = t455;

    // 0x5f6a480cc59f2692: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t456;
    *(uint8_t*)0x5f6a480cc59f265a = t456;

    // 0x5f6a480cc59f2694: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t457;
    *(uint8_t*)0x5f6a480cc59f265a = t457;

    // 0x5f6a480cc59f2696: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t458;
    *(uint8_t*)0x5f6a480cc59f265a = t458;

    // 0x5f6a480cc59f2698: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t459;
    *(uint8_t*)0x5f6a480cc59f265a = t459;

    // 0x5f6a480cc59f269a: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t460;
    *(uint8_t*)0x5f6a480cc59f265a = t460;

    // 0x5f6a480cc59f269c: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t461;
    *(uint8_t*)0x5f6a480cc59f265a = t461;

    // 0x5f6a480cc59f269e: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t462;
    *(uint8_t*)0x5f6a480cc59f265a = t462;

    // 0x5f6a480cc59f26a0: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t463;
    *(uint8_t*)0x5f6a480cc59f265a = t463;

    // 0x5f6a480cc59f26a2: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t464;
    *(uint8_t*)0x5f6a480cc59f265a = t464;

    // 0x5f6a480cc59f26a4: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t465;
    *(uint8_t*)0x5f6a480cc59f265a = t465;

    // 0x5f6a480cc59f26a6: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t466;
    *(uint8_t*)0x5f6a480cc59f265a = t466;

    // 0x5f6a480cc59f26a8: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t467;
    *(uint8_t*)0x5f6a480cc59f265a = t467;

    // 0x5f6a480cc59f26aa: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t468;
    *(uint8_t*)0x5f6a480cc59f265a = t468;

    // 0x5f6a480cc59f26ac: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t469;
    *(uint8_t*)0x5f6a480cc59f265a = t469;

    // 0x5f6a480cc59f26ae: add byte ptr [rax], al
    *(uint8_t*)0x5f6a480cc59f265a = t470;
    *(uint8_t*)0x5f6a480cc59f265a = t470;
```
