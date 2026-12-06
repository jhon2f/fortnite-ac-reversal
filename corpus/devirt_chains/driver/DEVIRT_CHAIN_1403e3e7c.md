# Devirtualized pseudocode — chain driver_1403e3e7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3e7c` |
| seed | `0x71e08617a1c6cf97` |
| insns_emulated | `3239` |
| expected_insns | `673` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9dc9cee2918a3f2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 678 |
| raw mem_writes | 5858 |
| stmts after lifting | 1666 |
| constant-only writes before fold | 841 |
| constant-only writes after fold  | 841 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 344 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x2471107bb7ed4a10
   rcx = 0x23c6b70fbbfad3aa
   rdx = 0x9dc9cee2918a2bd0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9dc9cee2918a3f2c
```

## CSE common sub-expressions

```
    t1 = (v3601 ^ v3599)
    t2 = (v3603 * v3599)
    t3 = (v3614 >> 0x3c)
    t4 = (v3623 >> 0x20)
    t5 = (v3625 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
    t6 = (v3632 ^ v3610)
    t7 = (v3658 * v3599)
    t8 = (v3671 ^ v3669)
    t9 = (v3673 * v3669)
   t10 = (v3684 >> 0x3c)
   t11 = (v3693 >> 0x20)
   t12 = (v3695 >> (zext<64>(extract<7:0>(v3686)) & 0x3f))
   t13 = (v3702 ^ v3680)
   t14 = (v3709 * v3669)
   t15 = (v3665 ^ v3716)
   t16 = (v3727 + v3720)
   t17 = (v3739 ^ v3737)
   t18 = (v3741 * v3737)
   t19 = (v3752 >> 0x3c)
   t20 = (v3761 >> 0x20)
   t21 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t22 = (v3770 ^ v3748)
   t23 = (v3777 * v3737)
   t24 = (v3784 ^ v3716)
   t25 = (v3797 ^ v3795)
   t26 = (v3799 * v3795)
   t27 = (v3810 >> 0x3c)
   t28 = (v3819 >> 0x20)
   t29 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
   t30 = (v3835 ^ v3788)
   t31 = (v3828 ^ v3806)
   t32 = (v3844 * v3795)
   t33 = (v3851 ^ v3716)
   t34 = (v3862 ^ v3855)
   t35 = (v3864 | v3837)
   t36 = concat(0x0, ((v3883 == 1) ? 0x1 : 0x0))
   t37 = (v3597 ^ v3887)
   t38 = (v3889 * v3887)
   t39 = (v3900 >> 0x3c)
   t40 = (v3909 >> 0x20)
   t41 = (v3911 >> (zext<64>(extract<7:0>(v3902)) & 0x3f))
   t42 = (v3918 ^ v3896)
   t43 = (v3925 * v3887)
   t44 = (v3932 ^ v3716)
   t45 = concat(0x0, ((v3951 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3957)
   t47 = (v3958 * v3729)
   t48 = (v3975 ^ v3973)
   t49 = (v3977 * v3973)
   t50 = (v3988 >> 0x3c)
   t51 = (v3997 >> 0x20)
   t52 = (v3999 >> (zext<64>(extract<7:0>(v3990)) & 0x3f))
   t53 = (v4015 ^ v4013)
   t54 = (v4017 * v4013)
   t55 = (v4028 >> 0x3c)
   t56 = (v4037 >> 0x20)
   t57 = (v4039 >> (zext<64>(extract<7:0>(v4030)) & 0x3f))
   t58 = (v4006 ^ v3984)
   t59 = (v4053 * v3973)
   t60 = (v4046 ^ v4024)
   t61 = (v4064 * v4013)
   t62 = (v4060 ^ v4071)
   t63 = (v4082 ^ v4075)
   t64 = (v4093 ^ v4091)
   t65 = (v4095 * v4091)
   t66 = (v4106 >> 0x3c)
   t67 = (v4115 >> 0x20)
   t68 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t69 = (v4124 ^ v4102)
   t70 = (v4131 * v4091)
   t71 = (v4138 ^ v4071)
   t72 = (v4149 ^ v4142)
   t73 = (v4158 + v3969)
   t74 = (v4220 - v4160)
   t75 = (v4151 | v4084)
   t76 = concat(0xa9e003, ((v4265 == 1) ? 0x1 : 0x0))
   t77 = (v4271 ^ v4269)
   t78 = (v4273 * v4269)
   t79 = (v4284 >> 0x3c)
   t80 = (v4293 >> 0x20)
   t81 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t82 = (v4302 ^ v4280)
   t83 = (v4309 * v4269)
   t84 = concat(0x0, (0x1 & ((v4265 == 1) ? 0x1 : 0x0)))
   t85 = (v4316 ^ v4071)
   t86 = concat(0x0, ((v4344 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4351)
   t88 = zext<?>(v4354)
   t89 = (v4377 ^ v4375)
   t90 = (v4379 * v4375)
   t91 = (v4390 >> 0x3c)
   t92 = (v4399 >> 0x20)
   t93 = (v4401 >> (zext<64>(extract<7:0>(v4392)) & 0x3f))
   t94 = (v4408 ^ v4386)
   t95 = (v4415 * v4375)
   t96 = (v4422 ^ v4071)
   t97 = (v4230 + v4247)
   t98 = (v4426 - v4433)
   t99 = (v4445 ^ v4443)
  t100 = (v4447 * v4443)
  t101 = (v4458 >> 0x3c)
  t102 = (v4467 >> 0x20)
  t103 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
  t104 = (v4483 + v4435)
  t105 = (v4476 ^ v4454)
  t106 = (v4493 * v4443)
  t107 = (v4506 ^ v4504)
  t108 = (v4508 * v4504)
  t109 = (v4519 >> 0x3c)
  t110 = (v4528 >> 0x20)
  t111 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
  t112 = (v4537 ^ v4515)
  t113 = (v4544 * v4504)
  t114 = (v4500 ^ v4551)
  t115 = (v4564 ^ v4562)
  t116 = (v4566 * v4562)
  t117 = (v4577 >> 0x3c)
  t118 = (v4586 >> 0x20)
  t119 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
  t120 = (v4602 ^ v4555)
  t121 = (v4595 ^ v4573)
  t122 = (v4611 * v4562)
  t123 = (v4618 ^ v4551)
  t124 = (v4629 ^ v4622)
  t125 = (v4485 * v4362)
  t126 = (v4433 + v4638)
  t127 = (v4672 - v4664)
  t128 = (v4631 | v4604)
  t129 = concat(0x0, ((v4706 == 1) ? 0x1 : 0x0))
  t130 = (v4723 ^ v4721)
  t131 = (v4725 * v4721)
  t132 = (v4736 >> 0x3c)
  t133 = (v4745 >> 0x20)
  t134 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
  t135 = concat(0x0, (((v4706 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = (v4754 ^ v4732)
  t137 = (v4768 * v4721)
  t138 = (v4775 ^ v4551)
  t139 = (v4786 ^ v4779)
  t140 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
  t141 = (v3971 ^ v4817)
  t142 = (v4819 * v4817)
  t143 = (v4830 >> 0x3c)
  t144 = (v4839 >> 0x20)
  t145 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t146 = zext<?>(v4856)
  t147 = zext<?>(v4859)
  t148 = (v4848 ^ v4826)
  t149 = (v4878 * v4817)
  t150 = (v4885 ^ v4551)
  t151 = (v4889 - v4664)
  t152 = (v4896 - v4699)
  t153 = (v4923 + v4915)
  t154 = (v4925 * v4860)
  t155 = (v4699 + v4933)
  t156 = (v4664 + v4948)
  t157 = (v4975 ^ v4973)
  t158 = (v4977 * v4973)
  t159 = (v4988 >> 0x3c)
  t160 = (v4997 >> 0x20)
  t161 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
  t162 = (v5013 - v4961)
  t163 = (v5006 ^ v4984)
  t164 = (v5023 * v4973)
  t165 = (v5036 ^ v5034)
  t166 = (v5038 * v5034)
  t167 = (v5049 >> 0x3c)
  t168 = (v5058 >> 0x20)
  t169 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
  t170 = (v5067 ^ v5045)
  t171 = (v5074 * v5034)
  t172 = (v5081 ^ v5030)
  t173 = (v5094 ^ v5092)
  t174 = (v5096 * v5092)
  t175 = (v5107 >> 0x3c)
  t176 = (v5116 >> 0x20)
  t177 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t178 = (v5132 ^ v5085)
  t179 = (v5125 ^ v5103)
  t180 = (v5141 * v5092)
  t181 = (v5148 ^ v5030)
  t182 = (v5159 ^ v5152)
  t183 = (v5161 | v5134)
  t184 = concat(extract<63:8>(v5198), ((v5203 == 1) ? 0x1 : 0x0))
  t185 = (v5209 ^ v5207)
  t186 = (v5211 * v5207)
  t187 = (v5222 >> 0x3c)
  t188 = (v5231 >> 0x20)
  t189 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
  t190 = concat(extract<63:8>(v5198), 0x0)
  t191 = (v5240 ^ v5218)
  t192 = (v5299 * v5207)
  t193 = (v5306 ^ v5030)
  t194 = concat(0x0, ((v5332 == 1) ? 0x1 : 0x0))
  t195 = (v5358 ^ v4971)
  t196 = (v4971 ^ v5373)
  t197 = (v5375 * v5373)
  t198 = (v5386 >> 0x3c)
  t199 = (v5395 >> 0x20)
  t200 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
  t201 = (v5404 ^ v5382)
  t202 = (v5411 * v5373)
  t203 = (v5418 ^ v5030)
  t204 = (v5422 - v4160)
  t205 = (v4638 + v4243)
  t206 = (v5445 - v5437)
  t207 = (v5447 - v4699)
  t208 = (v5455 - v4933)
  t209 = (v5479 + v5471)
  t210 = (v5437 + v4162)
  t211 = (v5489 + v4948)
  t212 = (v5366 - v5247)
  t213 = (v5533 | v4682)
  t214 = (v5535 * v5525)
  t215 = (v5557 - v5247)
  t216 = (v5559 + v5548)
  t217 = (v5567 - v5542)
  t218 = (v5583 + v5575)
  t219 = (v5247 + v5597)
  t220 = -(v5597)
  t221 = (v5684 + v5517)
  t222 = (v5686 + 0x43980)
  t223 = (v5517 + v5684)
  t224 = (v5706 - v5704)
  t225 = concat(extract<63:8>(v5575), 0x0)
  t226 = (v5725 | v4701)
  t227 = (0x43980 + (v5555 + v5696))
  t228 = concat(0x0, ((v5732 == 0) ? 0x1 : 0x0))
  t229 = (v5773 | v4200)
  t230 = (v5782 * v5775)
  t231 = (v5796 + v5790)
  t232 = (v5790 - v5806)
  t233 = (v5818 + v5810)
  t234 = (v5820 * v4860)
  t235 = concat(0x0, (((v5732 == 0) ? 0x1 : 0x0) & 0xfe))
  t236 = (v5810 - v5828)
  t237 = (v5854 + v5846)
  t238 = zext<?>(v5878)
  t239 = (v5881 * v5708)
  t240 = (v5888 + v5704)
  t241 = (v5911 + v5429)
  t242 = (v5921 + v4162)
  t243 = (v5954 * v5794)
  t244 = (v5960 + v5968)
  t245 = (v5806 + v5956)
  t246 = (v5982 + v5828)
  t247 = (v6014 + v6006)
  t248 = (v6016 + v5734)
  t249 = (v6172 * v6170)
  t250 = (v6178 >> 0x20)
  t251 = (v6187 >> 0x3c)
  t252 = (v6180 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
  t253 = (v6196 ^ v6174)
  t254 = (v6203 * v6170)
  t255 = (v6210 ^ v6168)
  t256 = concat(extract<63:8>(v6108), vip_ctx_208)
  t257 = (v6225 * v6214)
  t258 = (v6231 ^ v6168)
  t259 = (v6233 ^ v6227)
  t260 = (v6247 * v6214)
  t261 = (v6253 - v6249)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2054)
  t277 = extract<55:48>(v2054)
  t278 = extract<47:40>(v2054)
  t279 = extract<39:32>(v2054)
  t280 = extract<31:24>(v2054)
  t281 = extract<23:16>(v2054)
  t282 = extract<15:8>(v2054)
  t283 = extract<63:56>(v2058)
  t284 = extract<55:48>(v2058)
  t285 = extract<47:40>(v2058)
  t286 = extract<39:32>(v2058)
  t287 = extract<31:24>(v2058)
  t288 = extract<23:16>(v2058)
  t289 = extract<15:8>(v2058)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2051)
  t298 = extract<55:48>(v2051)
  t299 = extract<47:40>(v2051)
  t300 = extract<39:32>(v2051)
  t301 = extract<31:24>(v2051)
  t302 = extract<23:16>(v2051)
  t303 = extract<15:8>(v2051)
  t304 = extract<63:56>(v2053)
  t305 = extract<55:48>(v2053)
  t306 = extract<47:40>(v2053)
  t307 = extract<39:32>(v2053)
  t308 = extract<31:24>(v2053)
  t309 = extract<23:16>(v2053)
  t310 = extract<15:8>(v2053)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2403)
  t326 = extract<55:48>(v2403)
  t327 = extract<47:40>(v2403)
  t328 = extract<39:32>(v2403)
  t329 = extract<31:24>(v2403)
  t330 = extract<23:16>(v2403)
  t331 = extract<15:8>(v2403)
  t332 = extract<63:56>(v2059)
  t333 = extract<55:48>(v2059)
  t334 = extract<47:40>(v2059)
  t335 = extract<39:32>(v2059)
  t336 = extract<31:24>(v2059)
  t337 = extract<23:16>(v2059)
  t338 = extract<15:8>(v2059)
  t339 = extract<63:56>(v2049)
  t340 = extract<55:48>(v2049)
  t341 = extract<47:40>(v2049)
  t342 = extract<39:32>(v2049)
  t343 = extract<31:24>(v2049)
  t344 = extract<23:16>(v2049)
  t345 = extract<15:8>(v2049)
  t346 = (v3936 - v3943)
  t347 = (extract<31:0>(v3955) & extract<31:0>(v3885))
  t348 = extract<63:56>(v4162)
  t349 = extract<55:48>(v4162)
  t350 = extract<47:40>(v4162)
  t351 = extract<39:32>(v4162)
  t352 = extract<31:24>(v4162)
  t353 = extract<23:16>(v4162)
  t354 = extract<15:8>(v4162)
  t355 = extract<63:56>(v4160)
  t356 = extract<55:48>(v4160)
  t357 = extract<47:40>(v4160)
  t358 = extract<39:32>(v4160)
  t359 = extract<31:24>(v4160)
  t360 = extract<23:16>(v4160)
  t361 = extract<15:8>(v4160)
  t362 = extract<63:56>(v4243)
  t363 = extract<55:48>(v4243)
  t364 = extract<47:40>(v4243)
  t365 = extract<39:32>(v4243)
  t366 = extract<31:24>(v4243)
  t367 = extract<23:16>(v4243)
  t368 = extract<15:8>(v4243)
  t369 = (v4329 - v4336)
  t370 = (0x1 & ((v4265 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v4350)
  t372 = (extract<31:0>(v4348) & v4351)
  t373 = extract<63:56>(v4355)
  t374 = extract<55:48>(v4355)
  t375 = extract<47:40>(v4355)
  t376 = extract<39:32>(v4355)
  t377 = extract<31:24>(v4354)
  t378 = extract<23:16>(v4354)
  t379 = extract<15:8>(v4354)
  t380 = extract<63:56>(v4701)
  t381 = extract<55:48>(v4701)
  t382 = extract<47:40>(v4701)
  t383 = extract<39:32>(v4701)
  t384 = extract<31:24>(v4701)
  t385 = extract<23:16>(v4701)
  t386 = extract<15:8>(v4701)
  t387 = extract<63:56>(v4795)
  t388 = extract<55:48>(v4795)
  t389 = extract<47:40>(v4795)
  t390 = extract<39:32>(v4795)
  t391 = extract<31:24>(v4795)
  t392 = extract<23:16>(v4795)
  t393 = extract<15:8>(v4795)
  t394 = (((v4706 == 1) ? 0x1 : 0x0) & 0x1)
  t395 = zext<?>(v4855)
  t396 = (extract<31:0>(v4815) & v4856)
  t397 = extract<63:56>(v4860)
  t398 = extract<55:48>(v4860)
  t399 = extract<47:40>(v4860)
  t400 = extract<39:32>(v4860)
  t401 = extract<31:24>(v4859)
  t402 = extract<23:16>(v4859)
  t403 = extract<15:8>(v4859)
  t404 = extract<63:56>(v4699)
  t405 = extract<55:48>(v4699)
  t406 = extract<47:40>(v4699)
  t407 = extract<39:32>(v4699)
  t408 = extract<31:24>(v4699)
  t409 = extract<23:16>(v4699)
  t410 = extract<15:8>(v4699)
  t411 = extract<63:56>(v4933)
  t412 = extract<55:48>(v4933)
  t413 = extract<47:40>(v4933)
  t414 = extract<39:32>(v4933)
  t415 = extract<31:24>(v4933)
  t416 = extract<23:16>(v4933)
  t417 = extract<15:8>(v4933)
  t418 = extract<63:56>(v4948)
  t419 = extract<55:48>(v4948)
  t420 = extract<47:40>(v4948)
  t421 = extract<39:32>(v4948)
  t422 = extract<31:24>(v4948)
  t423 = extract<23:16>(v4948)
  t424 = extract<15:8>(v4948)
  t425 = extract<63:56>(v5262)
  t426 = extract<55:48>(v5262)
  t427 = extract<47:40>(v5262)
  t428 = extract<39:32>(v5262)
  t429 = extract<31:24>(v5262)
  t430 = extract<23:16>(v5262)
  t431 = extract<15:8>(v5262)
  t432 = (v5310 - v5317)
  t433 = extract<63:56>(v5688)
  t434 = extract<55:48>(v5688)
  t435 = extract<47:40>(v5688)
  t436 = extract<39:32>(v5688)
  t437 = extract<31:24>(v5688)
  t438 = extract<23:16>(v5688)
  t439 = extract<15:8>(v5688)
  t440 = extract<63:56>(v5625)
  t441 = extract<55:48>(v5625)
  t442 = extract<47:40>(v5625)
  t443 = extract<39:32>(v5625)
  t444 = extract<31:24>(v5625)
  t445 = extract<23:16>(v5625)
  t446 = extract<15:8>(v5625)
  t447 = (((v5732 == 0) ? 0x1 : 0x0) & 0xfe)
  t448 = zext<?>(v5877)
  t449 = extract<63:56>(v5892)
  t450 = extract<55:48>(v5892)
  t451 = extract<47:40>(v5892)
  t452 = extract<39:32>(v5892)
  t453 = extract<31:24>(v5892)
  t454 = extract<23:16>(v5892)
  t455 = extract<15:8>(v5892)
  t456 = extract<63:56>(v5935)
  t457 = extract<55:48>(v5935)
  t458 = extract<47:40>(v5935)
  t459 = extract<39:32>(v5935)
  t460 = extract<31:24>(v5935)
  t461 = extract<23:16>(v5935)
  t462 = extract<15:8>(v5935)
  t463 = extract<63:56>(v6078)
  t464 = extract<55:48>(v6078)
  t465 = extract<47:40>(v6078)
  t466 = extract<39:32>(v6078)
  t467 = extract<31:24>(v6078)
  t468 = extract<23:16>(v6078)
  t469 = extract<15:8>(v6078)
  t470 = extract<63:56>(v6108)
  t471 = extract<55:48>(v6108)
  t472 = extract<47:40>(v6108)
  t473 = extract<39:32>(v6108)
  t474 = extract<31:24>(v6108)
  t475 = extract<23:16>(v6108)
  t476 = extract<15:8>(v6108)
  t477 = extract<7:0>(v6249)
  t478 = (0x2 * extract<7:0>(v6249))
  t479 = (0x3 * extract<7:0>(v6249))
  t480 = (0x4 * extract<7:0>(v6249))
  t481 = (0x5 * extract<7:0>(v6249))
  t482 = (0x6 * extract<7:0>(v6249))
  t483 = (0x7 * extract<7:0>(v6249))
  t484 = (0x8 * extract<7:0>(v6249))
  t485 = (0x9 * extract<7:0>(v6249))
  t486 = (0xa * extract<7:0>(v6249))
  t487 = (0xb * extract<7:0>(v6249))
  t488 = (0xc * extract<7:0>(v6249))
  t489 = (0xd * extract<7:0>(v6249))
  t490 = (0xe * extract<7:0>(v6249))
  t491 = (0xf * extract<7:0>(v6249))
  t492 = (0x10 * extract<7:0>(v6249))
  t493 = (0x11 * extract<7:0>(v6249))
  t494 = (0x12 * extract<7:0>(v6249))
  t495 = (0x13 * extract<7:0>(v6249))
  t496 = (0x14 * extract<7:0>(v6249))
  t497 = (0x15 * extract<7:0>(v6249))
  t498 = (0x16 * extract<7:0>(v6249))
  t499 = (0x17 * extract<7:0>(v6249))
  t500 = (0x18 * extract<7:0>(v6249))
  t501 = (0x19 * extract<7:0>(v6249))
  t502 = (0x1a * extract<7:0>(v6249))
  t503 = (0x1b * extract<7:0>(v6249))
  t504 = (0x1c * extract<7:0>(v6249))
  t505 = (0x1d * extract<7:0>(v6249))
  t506 = (0x1e * extract<7:0>(v6249))
  t507 = (0x1f * extract<7:0>(v6249))
  t508 = (0x20 * extract<7:0>(v6249))
  t509 = (0x21 * extract<7:0>(v6249))
  t510 = (0x22 * extract<7:0>(v6249))
  t511 = (0x23 * extract<7:0>(v6249))
  t512 = (0x24 * extract<7:0>(v6249))
  t513 = (0x25 * extract<7:0>(v6249))
  t514 = (0x26 * extract<7:0>(v6249))
  t515 = (0x27 * extract<7:0>(v6249))
  t516 = (0x28 * extract<7:0>(v6249))
  t517 = (0x29 * extract<7:0>(v6249))
  t518 = (0x2a * extract<7:0>(v6249))
  t519 = (0x2b * extract<7:0>(v6249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f54c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413d7d57: mov rbp, rsp
    rbp = v2770;

    // 0x1413d7d61: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1413d7d69: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1413d7d83: mov rdi, rdx
    rdi = v2813;

    // 0x1413d7db1: imul rcx, rdi
    rcx = v2857;

    // 0x1413d7db8: mov rdi, rsi
    rdi = v2869;

    // 0x1413d7ddf: mov r8, rsi
    r8 = v2910;

    // 0x1413d7e06: imul rsi, r8
    rsi = v2952;

    // 0x1413d7e3c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1413d7e9a: mov rcx, r8
    rcx = v3027;

    // 0x1413d7e9d: mov rbx, r8
    rbx = v3027;

    // 0x1413d7ea3: mov r15, r8
    r15 = v3027;

    // 0x1413d7ebb: mov r10, rsi
    r10 = v3159;

    // 0x1413d7ec9: add r10, r9
    r10 = v3172;

    // 0x1413d7ed3: mov r11, r14
    r11 = v3184;

    // 0x1413d7eda: add r11, r10
    r11 = v3176;

    // 0x1413d7eee: add r12, r12
    r12 = v3218;

    // 0x1413d7efb: add rdx, r11
    rdx = v3233;

    // 0x1413d7efe: mov r8, rdx
    r8 = v3235;

    // 0x1413d7f01: sub rdx, r12
    rdx = v3235;

    // 0x1413d7f30: mov r12, qword ptr [rbp - 0x40]
    r12 = v3014;

    // 0x1413d7f34: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3064;

    // 0x1413d7f40: imul rdi, qword ptr [rbp - 0x10]
    rdi = v3111;

    // 0x1413d7f45: mov rbx, r10
    rbx = v3176;

    // 0x1413d7f58: mov r14, r11
    r14 = v3197;

    // 0x1413d7f6b: mov rcx, r10
    rcx = v3352;

    // 0x1413d7f9d: mov r9, rcx
    r9 = v3379;

    // 0x1413d7fc1: mov r14, qword ptr [rbp - 0x20]
    r14 = v2673;

    // 0x1413d7fc5: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x1413d7fd9: mov rcx, r9
    rcx = v3512;

    // 0x1413d7ff9: mov rdi, rcx
    rdi = v3583;

    // 0x1413d8000: mov rax, qword ptr [r14 + 0x50]
    rax = v2054;

    // 0x1413d800e: mov r9, rax
    r9 = v3597;

    // 0x1413d8011: xor r9, rsi
    r9 = t1;

    // 0x1413d8014: imul r9, rsi
    r9 = t2;

    // 0x1413d8018: mov rcx, r9
    rcx = v3610;

    // 0x1413d801b: shr rcx, 0x3c
    rcx = t3;

    // 0x1413d801f: mov r8, r9
    r8 = v3610;

    // 0x1413d8022: shr r8, 0x20
    r8 = t4;

    // 0x1413d8026: shr r8, cl
    r8 = t5;

    // 0x1413d8029: add rdi, rdx
    rdi = v3591;

    // 0x1413d8033: xor r8, r9
    r8 = t6;

    // 0x1413d8036: imul r8, rsi
    r8 = t7;

    // 0x1413d8044: mov r9, rax
    r9 = v3597;

    // 0x1413d8047: xor r9, rdx
    r9 = t8;

    // 0x1413d804a: imul r9, rdx
    r9 = t9;

    // 0x1413d804e: mov rcx, r9
    rcx = v3680;

    // 0x1413d8051: shr rcx, 0x3c
    rcx = t10;

    // 0x1413d8055: mov rsi, r9
    rsi = v3680;

    // 0x1413d8058: shr rsi, 0x20
    rsi = t11;

    // 0x1413d805c: shr rsi, cl
    rsi = t12;

    // 0x1413d805f: xor rsi, r9
    rsi = t13;

    // 0x1413d8062: imul rsi, rdx
    rsi = t14;

    // 0x1413d8066: xor r8, rsi
    r8 = t15;

    // 0x1413d8073: add rdx, r8
    rdx = t16;

    // 0x1413d8080: mov r10, rax
    r10 = v3597;

    // 0x1413d8083: xor r10, r9
    r10 = t17;

    // 0x1413d8086: imul r10, r9
    r10 = t18;

    // 0x1413d808a: mov rcx, r10
    rcx = v3748;

    // 0x1413d808d: shr rcx, 0x3c
    rcx = t19;

    // 0x1413d8091: mov r8, r10
    r8 = v3748;

    // 0x1413d8094: shr r8, 0x20
    r8 = t20;

    // 0x1413d8098: shr r8, cl
    r8 = t21;

    // 0x1413d809b: xor r8, r10
    r8 = t22;

    // 0x1413d809e: imul r8, r9
    r8 = t23;

    // 0x1413d80a2: xor r8, rsi
    r8 = t24;

    // 0x1413d80af: mov r10, rax
    r10 = v3597;

    // 0x1413d80b2: xor r10, r9
    r10 = t25;

    // 0x1413d80b5: imul r10, r9
    r10 = t26;

    // 0x1413d80b9: mov rcx, r10
    rcx = v3806;

    // 0x1413d80bc: shr rcx, 0x3c
    rcx = t27;

    // 0x1413d80c0: mov r11, r10
    r11 = v3806;

    // 0x1413d80c3: shr r11, 0x20
    r11 = t28;

    // 0x1413d80c7: shr r11, cl
    r11 = t29;

    // 0x1413d80d4: xor rcx, r8
    rcx = t30;

    // 0x1413d80d7: xor r11, r10
    r11 = t31;

    // 0x1413d80da: imul r11, r9
    r11 = t32;

    // 0x1413d80de: xor r11, rsi
    r11 = t33;

    // 0x1413d80eb: xor r8, r11
    r8 = t34;

    // 0x1413d80f0: or r8, rcx
    r8 = t35;

    // 0x1413d80f3: sete bl
    rbx = t36;

    // 0x1413d8100: xor rax, r8
    rax = t37;

    // 0x1413d8103: imul rax, r8
    rax = t38;

    // 0x1413d8107: mov rcx, rax
    rcx = v3896;

    // 0x1413d810a: shr rcx, 0x3c
    rcx = t39;

    // 0x1413d810e: mov r9, rax
    r9 = v3896;

    // 0x1413d8111: shr r9, 0x20
    r9 = t40;

    // 0x1413d8115: shr r9, cl
    r9 = t41;

    // 0x1413d8118: xor r9, rax
    r9 = t42;

    // 0x1413d811b: imul r9, r8
    r9 = t43;

    // 0x1413d811f: xor r9, rsi
    r9 = t44;

    // 0x1413d8134: sete al
    rax = t45;

    // 0x1413d8137: and eax, ebx
    rax = t46;

    // 0x1413d8139: imul rax, rdx
    rax = t47;

    // 0x1413d813d: mov rbx, rax
    rbx = v3965;

    // 0x1413d8140: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x1413d8151: mov r9, rax
    r9 = v3971;

    // 0x1413d8154: xor r9, rsi
    r9 = t48;

    // 0x1413d8157: imul r9, rsi
    r9 = t49;

    // 0x1413d815b: mov rcx, r9
    rcx = v3984;

    // 0x1413d815e: shr rcx, 0x3c
    rcx = t50;

    // 0x1413d8162: mov r8, r9
    r8 = v3984;

    // 0x1413d8165: shr r8, 0x20
    r8 = t51;

    // 0x1413d8169: shr r8, cl
    r8 = t52;

    // 0x1413d8176: mov r11, rax
    r11 = v3971;

    // 0x1413d8179: xor r11, r10
    r11 = t53;

    // 0x1413d817c: imul r11, r10
    r11 = t54;

    // 0x1413d8180: mov rcx, r11
    rcx = v4024;

    // 0x1413d8183: shr rcx, 0x3c
    rcx = t55;

    // 0x1413d8187: mov rdx, r11
    rdx = v4024;

    // 0x1413d818a: shr rdx, 0x20
    rdx = t56;

    // 0x1413d818e: shr rdx, cl
    rdx = t57;

    // 0x1413d8191: xor r8, r9
    r8 = t58;

    // 0x1413d8194: imul r8, rsi
    r8 = t59;

    // 0x1413d8198: xor rdx, r11
    rdx = t60;

    // 0x1413d819b: imul rdx, r10
    rdx = t61;

    // 0x1413d819f: xor r8, rdx
    r8 = t62;

    // 0x1413d81ac: xor rsi, r8
    rsi = t63;

    // 0x1413d81b9: mov r9, rax
    r9 = v3971;

    // 0x1413d81bc: xor r9, r8
    r9 = t64;

    // 0x1413d81bf: imul r9, r8
    r9 = t65;

    // 0x1413d81c3: mov rcx, r9
    rcx = v4102;

    // 0x1413d81c6: shr rcx, 0x3c
    rcx = t66;

    // 0x1413d81ca: mov r10, r9
    r10 = v4102;

    // 0x1413d81cd: shr r10, 0x20
    r10 = t67;

    // 0x1413d81d1: shr r10, cl
    r10 = t68;

    // 0x1413d81d4: xor r10, r9
    r10 = t69;

    // 0x1413d81d7: imul r10, r8
    r10 = t70;

    // 0x1413d81db: xor r10, rdx
    r10 = t71;

    // 0x1413d81e8: xor rcx, r10
    rcx = t72;

    // 0x1413d81eb: mov rdi, qword ptr [r14]
    rdi = v2710;

    // 0x1413d81ee: mov r8, rbx
    r8 = v3969;

    // 0x1413d81f1: add rdi, rbx
    rdi = t73;

    // 0x1413d81f8: mov r12, r13
    r12 = v2794;

    // 0x1413d8207: mov r10, qword ptr [rbp - 0x18]
    r10 = v2813;

    // 0x1413d821f: mov r9, r13
    r9 = v4218;

    // 0x1413d8222: sub r9, r8
    r9 = t74;

    // 0x1413d8225: mov r15, r8
    r15 = v4160;

    // 0x1413d822f: imul r9, rdi
    r9 = v4222;

    // 0x1413d8233: mov r14, r9
    r14 = v4243;

    // 0x1413d823d: or rcx, rsi
    rcx = t75;

    // 0x1413d8240: sete bl
    rbx = t76;

    // 0x1413d824d: mov r8, rax
    r8 = v3971;

    // 0x1413d8250: xor r8, rsi
    r8 = t77;

    // 0x1413d8253: imul r8, rsi
    r8 = t78;

    // 0x1413d8257: mov rcx, r8
    rcx = v4280;

    // 0x1413d825a: shr rcx, 0x3c
    rcx = t79;

    // 0x1413d825e: mov r9, r8
    r9 = v4280;

    // 0x1413d8261: shr r9, 0x20
    r9 = t80;

    // 0x1413d8265: shr r9, cl
    r9 = t81;

    // 0x1413d8268: xor r9, r8
    r9 = t82;

    // 0x1413d826b: imul r9, rsi
    r9 = t83;

    // 0x1413d826f: mov rdi, r10
    rdi = v4198;

    // 0x1413d8272: and dil, bl
    rdi = t84;

    // 0x1413d8275: xor r9, rdx
    r9 = t85;

    // 0x1413d828a: sete sil
    rsi = t86;

    // 0x1413d828e: movzx ecx, dil
    rcx = t87;

    // 0x1413d8292: and esi, ecx
    rsi = t88;

    // 0x1413d8294: mov r11, rsi
    r11 = v4355;

    // 0x1413d82a8: mov rdi, rax
    rdi = v3971;

    // 0x1413d82ab: xor rdi, rsi
    rdi = t89;

    // 0x1413d82ae: imul rdi, rsi
    rdi = t90;

    // 0x1413d82b2: mov rcx, rdi
    rcx = v4386;

    // 0x1413d82b5: shr rcx, 0x3c
    rcx = t91;

    // 0x1413d82b9: mov r8, rdi
    r8 = v4386;

    // 0x1413d82bc: shr r8, 0x20
    r8 = t92;

    // 0x1413d82c0: shr r8, cl
    r8 = t93;

    // 0x1413d82c3: xor r8, rdi
    r8 = t94;

    // 0x1413d82c6: imul r8, rsi
    r8 = t95;

    // 0x1413d82ca: xor r8, rdx
    r8 = t96;

    // 0x1413d82cd: lea rbx, [r15 + r14]
    rbx = t97;

    // 0x1413d82d1: sub r8, rbx
    r8 = t98;

    // 0x1413d82de: mov r9, rax
    r9 = v3971;

    // 0x1413d82e1: xor r9, rdx
    r9 = t99;

    // 0x1413d82e4: imul r9, rdx
    r9 = t100;

    // 0x1413d82e8: mov rcx, r9
    rcx = v4454;

    // 0x1413d82eb: shr rcx, 0x3c
    rcx = t101;

    // 0x1413d82ef: mov rsi, r9
    rsi = v4454;

    // 0x1413d82f2: shr rsi, 0x20
    rsi = t102;

    // 0x1413d82f6: shr rsi, cl
    rsi = t103;

    // 0x1413d8303: add r14, r8
    r14 = t104;

    // 0x1413d8306: xor rsi, r9
    rsi = t105;

    // 0x1413d8309: imul rsi, rdx
    rsi = t106;

    // 0x1413d8317: mov r9, rax
    r9 = v3971;

    // 0x1413d831a: xor r9, r8
    r9 = t107;

    // 0x1413d831d: imul r9, r8
    r9 = t108;

    // 0x1413d8321: mov rcx, r9
    rcx = v4515;

    // 0x1413d8324: shr rcx, 0x3c
    rcx = t109;

    // 0x1413d8328: mov rdx, r9
    rdx = v4515;

    // 0x1413d832b: shr rdx, 0x20
    rdx = t110;

    // 0x1413d832f: shr rdx, cl
    rdx = t111;

    // 0x1413d8332: xor rdx, r9
    rdx = t112;

    // 0x1413d8335: imul rdx, r8
    rdx = t113;

    // 0x1413d8339: xor rsi, rdx
    rsi = t114;

    // 0x1413d8346: mov r9, rax
    r9 = v3971;

    // 0x1413d8349: xor r9, r8
    r9 = t115;

    // 0x1413d834c: imul r9, r8
    r9 = t116;

    // 0x1413d8350: mov rcx, r9
    rcx = v4573;

    // 0x1413d8353: shr rcx, 0x3c
    rcx = t117;

    // 0x1413d8357: mov r10, r9
    r10 = v4573;

    // 0x1413d835a: shr r10, 0x20
    r10 = t118;

    // 0x1413d835e: shr r10, cl
    r10 = t119;

    // 0x1413d836b: xor rcx, rsi
    rcx = t120;

    // 0x1413d836e: xor r10, r9
    r10 = t121;

    // 0x1413d8371: imul r10, r8
    r10 = t122;

    // 0x1413d8375: xor r10, rdx
    r10 = t123;

    // 0x1413d8382: xor rdi, r10
    rdi = t124;

    // 0x1413d8385: imul r14, r11
    r14 = t125;

    // 0x1413d8390: mov r11, qword ptr [rbp - 0x10]
    r11 = v2910;

    // 0x1413d8397: add rbx, r14
    rbx = t126;

    // 0x1413d83a4: sub r8, rbx
    r8 = t127;

    // 0x1413d83af: imul r8, rsi
    r8 = v4674;

    // 0x1413d83b3: mov r15, r8
    r15 = v4695;

    // 0x1413d83b6: or rdi, rcx
    rdi = t128;

    // 0x1413d83bd: sete sil
    rsi = t129;

    // 0x1413d83cb: mov r9, rax
    r9 = v3971;

    // 0x1413d83ce: xor r9, r8
    r9 = t130;

    // 0x1413d83d1: imul r9, r8
    r9 = t131;

    // 0x1413d83d5: mov rcx, r9
    rcx = v4732;

    // 0x1413d83d8: shr rcx, 0x3c
    rcx = t132;

    // 0x1413d83dc: mov r10, r9
    r10 = v4732;

    // 0x1413d83df: shr r10, 0x20
    r10 = t133;

    // 0x1413d83e3: shr r10, cl
    r10 = t134;

    // 0x1413d83e6: and sil, r11b
    rsi = t135;

    // 0x1413d83e9: xor r10, r9
    r10 = t136;

    // 0x1413d83ec: imul r10, r8
    r10 = t137;

    // 0x1413d83f0: xor r10, rdx
    r10 = t138;

    // 0x1413d83ff: xor rdi, r10
    rdi = t139;

    // 0x1413d8406: sete cl
    rcx = t140;

    // 0x1413d8409: mov rdi, rcx
    rdi = v4813;

    // 0x1413d8416: xor rax, r8
    rax = t141;

    // 0x1413d8419: imul rax, r8
    rax = t142;

    // 0x1413d841d: mov rcx, rax
    rcx = v4826;

    // 0x1413d8420: shr rcx, 0x3c
    rcx = t143;

    // 0x1413d8424: mov r9, rax
    r9 = v4826;

    // 0x1413d8427: shr r9, 0x20
    r9 = t144;

    // 0x1413d842b: shr r9, cl
    r9 = t145;

    // 0x1413d842e: movzx ecx, sil
    rcx = t146;

    // 0x1413d8432: and edi, ecx
    rdi = t147;

    // 0x1413d8438: xor r9, rax
    r9 = t148;

    // 0x1413d843b: imul r9, r8
    r9 = t149;

    // 0x1413d843f: xor r9, rdx
    r9 = t150;

    // 0x1413d8442: sub r9, rbx
    r9 = t151;

    // 0x1413d8449: sub r9, r15
    r9 = t152;

    // 0x1413d8456: add rax, r9
    rax = t153;

    // 0x1413d8459: imul rax, rdi
    rax = t154;

    // 0x1413d8461: lea rcx, [r15 + rax]
    rcx = t155;

    // 0x1413d8469: add rbx, rcx
    rbx = t156;

    // 0x1413d846c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x1413d8470: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1413d8482: mov r8, r11
    r8 = v4971;

    // 0x1413d8485: xor r8, rax
    r8 = t157;

    // 0x1413d8488: imul r8, rax
    r8 = t158;

    // 0x1413d848c: mov rcx, r8
    rcx = v4984;

    // 0x1413d848f: shr rcx, 0x3c
    rcx = t159;

    // 0x1413d8493: mov rdx, r8
    rdx = v4984;

    // 0x1413d8496: shr rdx, 0x20
    rdx = t160;

    // 0x1413d849a: shr rdx, cl
    rdx = t161;

    // 0x1413d84a7: sub r15, rbx
    r15 = t162;

    // 0x1413d84aa: xor rdx, r8
    rdx = t163;

    // 0x1413d84ad: imul rdx, rax
    rdx = t164;

    // 0x1413d84bb: mov r9, r11
    r9 = v4971;

    // 0x1413d84be: xor r9, r8
    r9 = t165;

    // 0x1413d84c1: imul r9, r8
    r9 = t166;

    // 0x1413d84c5: mov rcx, r9
    rcx = v5045;

    // 0x1413d84c8: shr rcx, 0x3c
    rcx = t167;

    // 0x1413d84cc: mov rax, r9
    rax = v5045;

    // 0x1413d84cf: shr rax, 0x20
    rax = t168;

    // 0x1413d84d3: shr rax, cl
    rax = t169;

    // 0x1413d84d6: xor rax, r9
    rax = t170;

    // 0x1413d84d9: imul rax, r8
    rax = t171;

    // 0x1413d84dd: xor rax, rdx
    rax = t172;

    // 0x1413d84ea: mov r9, r11
    r9 = v4971;

    // 0x1413d84ed: xor r9, r8
    r9 = t173;

    // 0x1413d84f0: imul r9, r8
    r9 = t174;

    // 0x1413d84f4: mov rcx, r9
    rcx = v5103;

    // 0x1413d84f7: shr rcx, 0x3c
    rcx = t175;

    // 0x1413d84fb: mov rbx, r9
    rbx = v5103;

    // 0x1413d84fe: shr rbx, 0x20
    rbx = t176;

    // 0x1413d8502: shr rbx, cl
    rbx = t177;

    // 0x1413d850f: xor rcx, rax
    rcx = t178;

    // 0x1413d8512: xor rbx, r9
    rbx = t179;

    // 0x1413d8515: imul rbx, r8
    rbx = t180;

    // 0x1413d8519: xor rbx, rdx
    rbx = t181;

    // 0x1413d8526: xor rax, rbx
    rax = t182;

    // 0x1413d8529: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4181;

    // 0x1413d852f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3014;

    // 0x1413d8541: or rax, rcx
    rax = t183;

    // 0x1413d8544: sete al
    rax = t184;

    // 0x1413d8551: mov r10, r11
    r10 = v4971;

    // 0x1413d8554: xor r10, r8
    r10 = t185;

    // 0x1413d8557: imul r10, r8
    r10 = t186;

    // 0x1413d855b: mov rcx, r10
    rcx = v5218;

    // 0x1413d855e: shr rcx, 0x3c
    rcx = t187;

    // 0x1413d8562: mov rsi, r10
    rsi = v5218;

    // 0x1413d8565: shr rsi, 0x20
    rsi = t188;

    // 0x1413d8569: shr rsi, cl
    rsi = t189;

    // 0x1413d856c: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1413d857a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1413d8586: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2964;

    // 0x1413d858d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3322;

    // 0x1413d8591: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3639;

    // 0x1413d859c: and al, dil
    rax = t190;

    // 0x1413d859f: xor rsi, r10
    rsi = t191;

    // 0x1413d85a2: imul rsi, r8
    rsi = t192;

    // 0x1413d85a6: xor rsi, rdx
    rsi = t193;

    // 0x1413d85b9: sete r8b
    r8 = t194;

    // 0x1413d85cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4181;

    // 0x1413d85e1: xor rax, r11
    rax = t195;

    // 0x1413d85ee: xor r11, r10
    r11 = t196;

    // 0x1413d85f1: imul r11, r10
    r11 = t197;

    // 0x1413d85f5: mov rcx, r11
    rcx = v5382;

    // 0x1413d85f8: shr rcx, 0x3c
    rcx = t198;

    // 0x1413d85fc: mov rsi, r11
    rsi = v5382;

    // 0x1413d85ff: shr rsi, 0x20
    rsi = t199;

    // 0x1413d8603: shr rsi, cl
    rsi = t200;

    // 0x1413d8606: xor rsi, r11
    rsi = t201;

    // 0x1413d8609: imul rsi, r10
    rsi = t202;

    // 0x1413d860d: xor rsi, rdx
    rsi = t203;

    // 0x1413d8610: sub rsi, qword ptr [rbp - 0x88]
    rsi = t204;

    // 0x1413d8617: add r14, qword ptr [rbp - 0x90]
    r14 = t205;

    // 0x1413d861e: mov rcx, rsi
    rcx = v5429;

    // 0x1413d8621: sub rcx, r14
    rcx = t206;

    // 0x1413d8624: sub rcx, qword ptr [rbp - 0x60]
    rcx = t207;

    // 0x1413d8628: sub rcx, qword ptr [rbp - 0x68]
    rcx = t208;

    // 0x1413d862c: sub rcx, r15
    rcx = v5463;

    // 0x1413d8639: add rdx, rcx
    rdx = t209;

    // 0x1413d863c: add r14, qword ptr [rbp - 0x48]
    r14 = t210;

    // 0x1413d8640: add r14, qword ptr [rbp - 0x70]
    r14 = t211;

    // 0x1413d8644: add r14, r15
    r14 = v5497;

    // 0x1413d864b: add r14, rdx
    r14 = v5505;

    // 0x1413d864e: sub rax, r9
    rax = t212;

    // 0x1413d8651: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4860;

    // 0x1413d8655: or rdx, qword ptr [rbp - 0x18]
    rdx = t213;

    // 0x1413d8659: imul rdx, rax
    rdx = t214;

    // 0x1413d866a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3532;

    // 0x1413d8671: mov r10, r11
    r10 = v5555;

    // 0x1413d8674: sub r10, r9
    r10 = t215;

    // 0x1413d8677: add r10, rax
    r10 = t216;

    // 0x1413d867a: sub r10, rdx
    r10 = t217;

    // 0x1413d8687: add rcx, r10
    rcx = t218;

    // 0x1413d868f: add rcx, rdx
    rcx = v5542;

    // 0x1413d8692: add r9, rcx
    r9 = t219;

    // 0x1413d8695: neg rcx
    rcx = t220;

    // 0x1413d869c: add rcx, r9
    rcx = v5605;

    // 0x1413d86ad: or rax, r8
    rax = v5646;

    // 0x1413d86b0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3027;

    // 0x1413d86b7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3512;

    // 0x1413d86c1: imul r9, rax
    r9 = v5664;

    // 0x1413d86d2: lea rdx, [rax + r14]
    rdx = t221;

    // 0x1413d86d6: add rdx, 0x43980
    rdx = t222;

    // 0x1413d86dd: add r14, rax
    r14 = t223;

    // 0x1413d86e0: mov r15, qword ptr [rbp - 0x58]
    r15 = v5249;

    // 0x1413d86e4: mov rax, qword ptr [rbp - 0x50]
    rax = v5262;

    // 0x1413d86e8: sub rax, r15
    rax = t224;

    // 0x1413d86eb: mov r10b, byte ptr [rbp - 3]
    r10 = t225;

    // 0x1413d86f2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4795;

    // 0x1413d86f6: or rdi, qword ptr [rbp - 0x80]
    rdi = t226;

    // 0x1413d86fa: lea rdi, [r11 + r14 + 0x43980]
    rdi = t227;

    // 0x1413d8702: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x1413d8717: setne r9b
    r9 = t228;

    // 0x1413d871b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4355;

    // 0x1413d8722: or rcx, qword ptr [rbp - 0xa8]
    rcx = t229;

    // 0x1413d8730: imul r13, rcx
    r13 = t230;

    // 0x1413d8734: mov r11, rcx
    r11 = v5775;

    // 0x1413d8741: add rcx, r13
    rcx = t231;

    // 0x1413d8744: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5798;

    // 0x1413d8749: sub r13, rcx
    r13 = t232;

    // 0x1413d8756: add rdx, r13
    rdx = t233;

    // 0x1413d8759: imul rdx, qword ptr [rbp - 0x10]
    rdx = t234;

    // 0x1413d875e: or r9b, r10b
    r9 = t228;

    // 0x1413d8761: and r9b, bl
    r9 = t235;

    // 0x1413d8764: sub r13, rdx
    r13 = t236;

    // 0x1413d8771: add r10, r13
    r10 = t237;

    // 0x1413d8774: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5181;

    // 0x1413d877c: or bl, r9b
    rbx = t235;

    // 0x1413d877f: movzx r9d, bl
    r9 = t238;

    // 0x1413d8783: or r9, r8
    r9 = v5879;

    // 0x1413d8786: imul r9, rax
    r9 = t239;

    // 0x1413d878a: add r9, r15
    r9 = t240;

    // 0x1413d879f: add r9, rsi
    r9 = t241;

    // 0x1413d87ac: add rsi, qword ptr [rbp - 0x48]
    rsi = t242;

    // 0x1413d87b4: add rsi, r9
    rsi = v5923;

    // 0x1413d87c9: imul rsi, r11
    rsi = t243;

    // 0x1413d87cd: sub r13, r10
    r13 = v5846;

    // 0x1413d87da: add r13, rax
    r13 = t244;

    // 0x1413d87e1: add rcx, rsi
    rcx = t245;

    // 0x1413d87e4: add rcx, rdx
    rcx = t246;

    // 0x1413d87e7: add rcx, r10
    rcx = v5990;

    // 0x1413d87ea: add rcx, r13
    rcx = v5998;

    // 0x1413d87f7: add rax, rcx
    rax = t247;

    // 0x1413d87fa: add rax, rdi
    rax = t248;

    // 0x1413d8804: pop rbp
    rbp = v2057;

    // 0x1403af40a: mov rsp, r12
    rsp = v5736;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5625;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5676;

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
    rdx = v5892;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6058;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6058;

    // 0x140016112: imul r9, r8
    r9 = t249;

    // 0x140016116: mov r10, r9
    r10 = v6174;

    // 0x140016119: shr r10, 0x20
    r10 = t250;

    // 0x14001611d: mov rcx, r9
    rcx = v6174;

    // 0x140016120: shr rcx, 0x3c
    rcx = t251;

    // 0x140016124: shr r10, cl
    r10 = t252;

    // 0x140016127: xor r10, r9
    r10 = t253;

    // 0x14001612a: imul r10, r8
    r10 = t254;

    // 0x14001612e: xor r10, rax
    r10 = t255;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t256;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t257;

    // 0x140016155: xor rcx, rax
    rcx = t258;

    // 0x140016158: xor rcx, rdx
    rcx = t259;

    // 0x140016165: imul rax, r10
    rax = t260;

    // 0x140016170: sub rdx, rax
    rdx = t261;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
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
    *(uint8_t*)0x7fff001fee97 = t276;
    *(uint8_t*)0x7fff001fee96 = t277;
    *(uint8_t*)0x7fff001fee95 = t278;
    *(uint8_t*)0x7fff001fee94 = t279;
    *(uint8_t*)0x7fff001fee93 = t280;
    *(uint8_t*)0x7fff001fee92 = t281;
    *(uint8_t*)0x7fff001fee91 = t282;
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
    *(uint8_t*)0x7fff001feecf = t283;
    *(uint8_t*)0x7fff001feece = t284;
    *(uint8_t*)0x7fff001feecd = t285;
    *(uint8_t*)0x7fff001feecc = t286;
    *(uint8_t*)0x7fff001feecb = t287;
    *(uint8_t*)0x7fff001feeca = t288;
    *(uint8_t*)0x7fff001feec9 = t289;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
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
    *(uint8_t*)0x7fff001fef2f = t297;
    *(uint8_t*)0x7fff001fef2e = t298;
    *(uint8_t*)0x7fff001fef2d = t299;
    *(uint8_t*)0x7fff001fef2c = t300;
    *(uint8_t*)0x7fff001fef2b = t301;
    *(uint8_t*)0x7fff001fef2a = t302;
    *(uint8_t*)0x7fff001fef29 = t303;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t304;
    *(uint8_t*)0x7fff001fef3e = t305;
    *(uint8_t*)0x7fff001fef3d = t306;
    *(uint8_t*)0x7fff001fef3c = t307;
    *(uint8_t*)0x7fff001fef3b = t308;
    *(uint8_t*)0x7fff001fef3a = t309;
    *(uint8_t*)0x7fff001fef39 = t310;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t311;
    *(uint8_t*)0x7fff001fef46 = t312;
    *(uint8_t*)0x7fff001fef45 = t313;
    *(uint8_t*)0x7fff001fef44 = t314;
    *(uint8_t*)0x7fff001fef43 = t315;
    *(uint8_t*)0x7fff001fef42 = t316;
    *(uint8_t*)0x7fff001fef41 = t317;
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
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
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
    *(uint8_t*)0x7fff001fef97 = t325;
    *(uint8_t*)0x7fff001fef96 = t326;
    *(uint8_t*)0x7fff001fef95 = t327;
    *(uint8_t*)0x7fff001fef94 = t328;
    *(uint8_t*)0x7fff001fef93 = t329;
    *(uint8_t*)0x7fff001fef92 = t330;
    *(uint8_t*)0x7fff001fef91 = t331;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t332;
    *(uint8_t*)0x7fff001fef9e = t333;
    *(uint8_t*)0x7fff001fef9d = t334;
    *(uint8_t*)0x7fff001fef9c = t335;
    *(uint8_t*)0x7fff001fef9b = t336;
    *(uint8_t*)0x7fff001fef9a = t337;
    *(uint8_t*)0x7fff001fef99 = t338;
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
    *(uint8_t*)0x7fff001fefb7 = t339;
    *(uint8_t*)0x7fff001fefb6 = t340;
    *(uint8_t*)0x7fff001fefb5 = t341;
    *(uint8_t*)0x7fff001fefb4 = t342;
    *(uint8_t*)0x7fff001fefb3 = t343;
    *(uint8_t*)0x7fff001fefb2 = t344;
    *(uint8_t*)0x7fff001fefb1 = t345;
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

    // 0x1403e3e93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f54d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f54e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413d7d56: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413d7d7d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x556632285618a422;

    // 0x1413d7d86: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2813;

    // 0x1413d7dc5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2be53f68d8af4b0d;

    // 0x1413d7dc8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1413d7dd8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2be53f68d8af4b0e;

    // 0x1413d7de2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x1413d7e0d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2964;

    // 0x1413d7e1e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd8b9746f0f7d3481;

    // 0x1413d7e21: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1413d7e31: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd8b9746f0f7d3482;

    // 0x1413d7e38: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1413d7e67: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x1413d7ea6: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3027;

    // 0x1413d7edd: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1413d7f3c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3322;

    // 0x1413d7f75: cmp r9, rbx
    *(bytes<0>*)<sym> = v3172;

    // 0x1413d7f7c: cmp r10, rbx
    *(bytes<0>*)<sym> = v3352;

    // 0x1413d7f9a: cmp r8, r14
    *(bytes<0>*)<sym> = v3370;

    // 0x1413d7fa6: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d7fba: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0x3f;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v3512;

    // 0x1413d7fcc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3532;

    // 0x1413d802c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0x60;
    *(uint64_t*)0x7fff001fed90 = v3639;

    // 0x1413d812c: cmp r9, rax
    *(bytes<0>*)<sym> = t346;

    // 0x1413d8137: and eax, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x1413d81f4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t348;
    *(uint8_t*)0x7fff001fedee = t349;
    *(uint8_t*)0x7fff001feded = t350;
    *(uint8_t*)0x7fff001fedec = t351;
    *(uint8_t*)0x7fff001fedeb = t352;
    *(uint8_t*)0x7fff001fedea = t353;
    *(uint8_t*)0x7fff001fede9 = t354;
    *(uint64_t*)0x7fff001fede8 = v4162;

    // 0x1413d8201: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xfe;

    // 0x1413d820e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4200;

    // 0x1413d8228: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t355;
    *(uint8_t*)0x7fff001fedae = t356;
    *(uint8_t*)0x7fff001fedad = t357;
    *(uint8_t*)0x7fff001fedac = t358;
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint64_t*)0x7fff001feda8 = v4160;

    // 0x1413d8236: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t362;
    *(uint8_t*)0x7fff001feda6 = t363;
    *(uint8_t*)0x7fff001feda5 = t364;
    *(uint8_t*)0x7fff001feda4 = t365;
    *(uint8_t*)0x7fff001feda3 = t366;
    *(uint8_t*)0x7fff001feda2 = t367;
    *(uint8_t*)0x7fff001feda1 = t368;
    *(uint64_t*)0x7fff001feda0 = v4243;

    // 0x1413d8282: cmp r9, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x1413d828e: movzx ecx, dil
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x1413d8292: and esi, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1413d8297: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v4355;

    // 0x1413d8389: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0x5e;
    *(uint8_t*)0x7fff001fee05 = 0x2b;
    *(uint8_t*)0x7fff001fee04 = 0xa9;
    *(uint8_t*)0x7fff001fee03 = 0xa9;
    *(uint8_t*)0x7fff001fee02 = 0xe0;
    *(uint8_t*)0x7fff001fee01 = 0x3;
    *(uint64_t*)0x7fff001fee00 = v4181;

    // 0x1413d83ab: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4682;

    // 0x1413d83b9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t380;
    *(uint8_t*)0x7fff001fedb6 = t381;
    *(uint8_t*)0x7fff001fedb5 = t382;
    *(uint8_t*)0x7fff001fedb4 = t383;
    *(uint8_t*)0x7fff001fedb3 = t384;
    *(uint8_t*)0x7fff001fedb2 = t385;
    *(uint8_t*)0x7fff001fedb1 = t386;
    *(uint64_t*)0x7fff001fedb0 = v4701;

    // 0x1413d8402: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t387;
    *(uint8_t*)0x7fff001fedbe = t388;
    *(uint8_t*)0x7fff001fedbd = t389;
    *(uint8_t*)0x7fff001fedbc = t390;
    *(uint8_t*)0x7fff001fedbb = t391;
    *(uint8_t*)0x7fff001fedba = t392;
    *(uint8_t*)0x7fff001fedb9 = t393;
    *(uint64_t*)0x7fff001fedb8 = v4795;

    // 0x1413d842e: movzx ecx, sil
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x1413d8432: and edi, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x1413d8434: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x1413d8445: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t404;
    *(uint8_t*)0x7fff001fedd6 = t405;
    *(uint8_t*)0x7fff001fedd5 = t406;
    *(uint8_t*)0x7fff001fedd4 = t407;
    *(uint8_t*)0x7fff001fedd3 = t408;
    *(uint8_t*)0x7fff001fedd2 = t409;
    *(uint8_t*)0x7fff001fedd1 = t410;
    *(uint64_t*)0x7fff001fedd0 = v4699;

    // 0x1413d845d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t411;
    *(uint8_t*)0x7fff001fedce = t412;
    *(uint8_t*)0x7fff001fedcd = t413;
    *(uint8_t*)0x7fff001fedcc = t414;
    *(uint8_t*)0x7fff001fedcb = t415;
    *(uint8_t*)0x7fff001fedca = t416;
    *(uint8_t*)0x7fff001fedc9 = t417;
    *(uint64_t*)0x7fff001fedc8 = v4933;

    // 0x1413d8465: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = v4948;

    // 0x1413d8539: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5181;

    // 0x1413d8576: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v5249;

    // 0x1413d8582: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
    *(uint64_t*)0x7fff001fede0 = v5262;

    // 0x1413d8598: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5279;

    // 0x1413d85b6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x1413d8706: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v5688;

    // 0x1413d870a: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v5625;

    // 0x1413d870f: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5676;

    // 0x1413d877f: movzx r9d, bl
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x1413d878d: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v5892;

    // 0x1413d87b7: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t456;
    *(uint8_t*)0x7fff001fefde = t457;
    *(uint8_t*)0x7fff001fefdd = t458;
    *(uint8_t*)0x7fff001fefdc = t459;
    *(uint8_t*)0x7fff001fefdb = t460;
    *(uint8_t*)0x7fff001fefda = t461;
    *(uint8_t*)0x7fff001fefd9 = t462;
    *(uint64_t*)0x7fff001fefd8 = v5935;

    // 0x1403af40d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1403af412;

    // 0x1403af41a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1403af41e;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t463;
    *(uint8_t*)0x7fff001feff6 = t464;
    *(uint8_t*)0x7fff001feff5 = t465;
    *(uint8_t*)0x7fff001feff4 = t466;
    *(uint8_t*)0x7fff001feff3 = t467;
    *(uint8_t*)0x7fff001feff2 = t468;
    *(uint8_t*)0x7fff001feff1 = t469;
    *(uint64_t*)0x7fff001feff0 = v6078;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t470;
    *(uint8_t*)0x7fff001fefee = t471;
    *(uint8_t*)0x7fff001fefed = t472;
    *(uint8_t*)0x7fff001fefec = t473;
    *(uint8_t*)0x7fff001fefeb = t474;
    *(uint8_t*)0x7fff001fefea = t475;
    *(uint8_t*)0x7fff001fefe9 = t476;
    *(uint64_t*)0x7fff001fefe8 = v6108;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x9dc9cee2918a2bd0: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t477;
    *(uint8_t*)0x2471107bb7ed4a10 = t477;

    // 0x9dc9cee2918a2bd2: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t478;
    *(uint8_t*)0x2471107bb7ed4a10 = t478;

    // 0x9dc9cee2918a2bd4: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t479;
    *(uint8_t*)0x2471107bb7ed4a10 = t479;

    // 0x9dc9cee2918a2bd6: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t480;
    *(uint8_t*)0x2471107bb7ed4a10 = t480;

    // 0x9dc9cee2918a2bd8: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t481;
    *(uint8_t*)0x2471107bb7ed4a10 = t481;

    // 0x9dc9cee2918a2bda: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t482;
    *(uint8_t*)0x2471107bb7ed4a10 = t482;

    // 0x9dc9cee2918a2bdc: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t483;
    *(uint8_t*)0x2471107bb7ed4a10 = t483;

    // 0x9dc9cee2918a2bde: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t484;
    *(uint8_t*)0x2471107bb7ed4a10 = t484;

    // 0x9dc9cee2918a2be0: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t485;
    *(uint8_t*)0x2471107bb7ed4a10 = t485;

    // 0x9dc9cee2918a2be2: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t486;
    *(uint8_t*)0x2471107bb7ed4a10 = t486;

    // 0x9dc9cee2918a2be4: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t487;
    *(uint8_t*)0x2471107bb7ed4a10 = t487;

    // 0x9dc9cee2918a2be6: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t488;
    *(uint8_t*)0x2471107bb7ed4a10 = t488;

    // 0x9dc9cee2918a2be8: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t489;
    *(uint8_t*)0x2471107bb7ed4a10 = t489;

    // 0x9dc9cee2918a2bea: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t490;
    *(uint8_t*)0x2471107bb7ed4a10 = t490;

    // 0x9dc9cee2918a2bec: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t491;
    *(uint8_t*)0x2471107bb7ed4a10 = t491;

    // 0x9dc9cee2918a2bee: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t492;
    *(uint8_t*)0x2471107bb7ed4a10 = t492;

    // 0x9dc9cee2918a2bf0: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t493;
    *(uint8_t*)0x2471107bb7ed4a10 = t493;

    // 0x9dc9cee2918a2bf2: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t494;
    *(uint8_t*)0x2471107bb7ed4a10 = t494;

    // 0x9dc9cee2918a2bf4: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t495;
    *(uint8_t*)0x2471107bb7ed4a10 = t495;

    // 0x9dc9cee2918a2bf6: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t496;
    *(uint8_t*)0x2471107bb7ed4a10 = t496;

    // 0x9dc9cee2918a2bf8: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t497;
    *(uint8_t*)0x2471107bb7ed4a10 = t497;

    // 0x9dc9cee2918a2bfa: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t498;
    *(uint8_t*)0x2471107bb7ed4a10 = t498;

    // 0x9dc9cee2918a2bfc: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t499;
    *(uint8_t*)0x2471107bb7ed4a10 = t499;

    // 0x9dc9cee2918a2bfe: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t500;
    *(uint8_t*)0x2471107bb7ed4a10 = t500;

    // 0x9dc9cee2918a2c00: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t501;
    *(uint8_t*)0x2471107bb7ed4a10 = t501;

    // 0x9dc9cee2918a2c02: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t502;
    *(uint8_t*)0x2471107bb7ed4a10 = t502;

    // 0x9dc9cee2918a2c04: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t503;
    *(uint8_t*)0x2471107bb7ed4a10 = t503;

    // 0x9dc9cee2918a2c06: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t504;
    *(uint8_t*)0x2471107bb7ed4a10 = t504;

    // 0x9dc9cee2918a2c08: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t505;
    *(uint8_t*)0x2471107bb7ed4a10 = t505;

    // 0x9dc9cee2918a2c0a: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t506;
    *(uint8_t*)0x2471107bb7ed4a10 = t506;

    // 0x9dc9cee2918a2c0c: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t507;
    *(uint8_t*)0x2471107bb7ed4a10 = t507;

    // 0x9dc9cee2918a2c0e: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t508;
    *(uint8_t*)0x2471107bb7ed4a10 = t508;

    // 0x9dc9cee2918a2c10: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t509;
    *(uint8_t*)0x2471107bb7ed4a10 = t509;

    // 0x9dc9cee2918a2c12: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t510;
    *(uint8_t*)0x2471107bb7ed4a10 = t510;

    // 0x9dc9cee2918a2c14: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t511;
    *(uint8_t*)0x2471107bb7ed4a10 = t511;

    // 0x9dc9cee2918a2c16: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t512;
    *(uint8_t*)0x2471107bb7ed4a10 = t512;

    // 0x9dc9cee2918a2c18: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t513;
    *(uint8_t*)0x2471107bb7ed4a10 = t513;

    // 0x9dc9cee2918a2c1a: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t514;
    *(uint8_t*)0x2471107bb7ed4a10 = t514;

    // 0x9dc9cee2918a2c1c: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t515;
    *(uint8_t*)0x2471107bb7ed4a10 = t515;

    // 0x9dc9cee2918a2c1e: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t516;
    *(uint8_t*)0x2471107bb7ed4a10 = t516;

    // 0x9dc9cee2918a2c20: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t517;
    *(uint8_t*)0x2471107bb7ed4a10 = t517;

    // 0x9dc9cee2918a2c22: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t518;
    *(uint8_t*)0x2471107bb7ed4a10 = t518;

    // 0x9dc9cee2918a2c24: add byte ptr [rax], al
    *(uint8_t*)0x2471107bb7ed4a10 = t519;
    *(uint8_t*)0x2471107bb7ed4a10 = t519;
```
