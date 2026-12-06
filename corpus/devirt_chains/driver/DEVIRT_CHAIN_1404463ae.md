# Devirtualized pseudocode — chain driver_1404463ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404463ae` |
| seed | `0xa25de25e2146c363` |
| insns_emulated | `3320` |
| expected_insns | `673` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 651 |
| raw mem_writes | 6050 |
| stmts after lifting | 1615 |
| constant-only writes before fold | 803 |
| constant-only writes after fold  | 803 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 316 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85b3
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
   t76 = concat(0x715e60, ((v4265 == 1) ? 0x1 : 0x0))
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
  t190 = concat(extract<63:8>(v5198), (((v5203 == 1) ? 0x1 : 0x0) & 0x1))
  t191 = (v5240 ^ v5218)
  t192 = (v5299 * v5207)
  t193 = (v5306 ^ v5030)
  t194 = concat(0x0, ((v5332 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v5337)
  t196 = zext<?>(v5340)
  t197 = (v5361 ^ v4971)
  t198 = (v4971 ^ v5376)
  t199 = (v5378 * v5376)
  t200 = (v5389 >> 0x3c)
  t201 = (v5398 >> 0x20)
  t202 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t203 = (v5407 ^ v5385)
  t204 = (v5414 * v5376)
  t205 = (v5421 ^ v5030)
  t206 = (v5425 - v4160)
  t207 = (v4638 + v4243)
  t208 = (v5448 - v5440)
  t209 = (v5450 - v4699)
  t210 = (v5458 - v4933)
  t211 = (v5466 - v5194)
  t212 = (v5482 + v5474)
  t213 = (v5440 + v4162)
  t214 = (v5492 + v4948)
  t215 = (v5500 + v5194)
  t216 = (v5484 * v5341)
  t217 = (v5508 + v5516)
  t218 = (v5369 - v5247)
  t219 = (v5536 | v4682)
  t220 = (v5538 * v5528)
  t221 = (v5560 - v5247)
  t222 = (v5562 + v5551)
  t223 = (v5570 - v5545)
  t224 = (v5586 + v5578)
  t225 = (v5596 + v5545)
  t226 = (v5247 + v5600)
  t227 = -(v5600)
  t228 = (v5616 * v5341)
  t229 = (v5624 + v5608)
  t230 = (v5667 * v5656)
  t231 = (v5675 + v5665)
  t232 = (v5687 + v5520)
  t233 = (v5689 + 0x43980)
  t234 = (v5520 + v5687)
  t235 = (v5709 - v5707)
  t236 = concat(extract<63:8>(v5578), 0x0)
  t237 = (v5728 | v4701)
  t238 = (0x43980 + (v5558 + v5699))
  t239 = concat(extract<63:8>(v5679), ((v5735 == 0) ? 0x1 : 0x0))
  t240 = (v5776 | v4200)
  t241 = (v5785 * v5778)
  t242 = (v5799 + v5793)
  t243 = (v5793 - v5809)
  t244 = (v5821 + v5813)
  t245 = (v5823 * v4860)
  t246 = concat(extract<63:8>(v5679), (((v5735 == 0) ? 0x1 : 0x0) & 0x1c))
  t247 = (v5813 - v5831)
  t248 = (v5857 + v5849)
  t249 = concat(0x0, (0x1 | (((v5735 == 0) ? 0x1 : 0x0) & 0x1c)))
  t250 = zext<?>(v5881)
  t251 = (v5882 | v5341)
  t252 = (v5884 * v5711)
  t253 = (v5891 + v5707)
  t254 = (v5914 + v5432)
  t255 = (v5924 + v4162)
  t256 = (v5916 * v5341)
  t257 = (v5926 + v5934)
  t258 = (v5957 * v5797)
  t259 = (v5849 - v5869)
  t260 = (v5963 + v5971)
  t261 = (v5973 * v5341)
  t262 = (v5809 + v5959)
  t263 = (v5985 + v5831)
  t264 = (v5993 + v5869)
  t265 = (v6001 + v5981)
  t266 = (v6017 + v6009)
  t267 = (v6019 + v5737)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2403)
  t332 = extract<55:48>(v2403)
  t333 = extract<47:40>(v2403)
  t334 = extract<39:32>(v2403)
  t335 = extract<31:24>(v2403)
  t336 = extract<23:16>(v2403)
  t337 = extract<15:8>(v2403)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = (v3936 - v3943)
  t353 = (extract<31:0>(v3955) & extract<31:0>(v3885))
  t354 = extract<63:56>(v4162)
  t355 = extract<55:48>(v4162)
  t356 = extract<47:40>(v4162)
  t357 = extract<39:32>(v4162)
  t358 = extract<31:24>(v4162)
  t359 = extract<23:16>(v4162)
  t360 = extract<15:8>(v4162)
  t361 = extract<63:56>(v4160)
  t362 = extract<55:48>(v4160)
  t363 = extract<47:40>(v4160)
  t364 = extract<39:32>(v4160)
  t365 = extract<31:24>(v4160)
  t366 = extract<23:16>(v4160)
  t367 = extract<15:8>(v4160)
  t368 = extract<63:56>(v4243)
  t369 = extract<55:48>(v4243)
  t370 = extract<47:40>(v4243)
  t371 = extract<39:32>(v4243)
  t372 = extract<31:24>(v4243)
  t373 = extract<23:16>(v4243)
  t374 = extract<15:8>(v4243)
  t375 = (v4329 - v4336)
  t376 = (0x1 & ((v4265 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v4350)
  t378 = (extract<31:0>(v4348) & v4351)
  t379 = extract<63:56>(v4355)
  t380 = extract<55:48>(v4355)
  t381 = extract<47:40>(v4355)
  t382 = extract<39:32>(v4355)
  t383 = extract<31:24>(v4354)
  t384 = extract<23:16>(v4354)
  t385 = extract<15:8>(v4354)
  t386 = extract<63:56>(v4701)
  t387 = extract<55:48>(v4701)
  t388 = extract<47:40>(v4701)
  t389 = extract<39:32>(v4701)
  t390 = extract<31:24>(v4701)
  t391 = extract<23:16>(v4701)
  t392 = extract<15:8>(v4701)
  t393 = extract<63:56>(v4795)
  t394 = extract<55:48>(v4795)
  t395 = extract<47:40>(v4795)
  t396 = extract<39:32>(v4795)
  t397 = extract<31:24>(v4795)
  t398 = extract<23:16>(v4795)
  t399 = extract<15:8>(v4795)
  t400 = (((v4706 == 1) ? 0x1 : 0x0) & 0x1)
  t401 = zext<?>(v4855)
  t402 = (extract<31:0>(v4815) & v4856)
  t403 = extract<63:56>(v4860)
  t404 = extract<55:48>(v4860)
  t405 = extract<47:40>(v4860)
  t406 = extract<39:32>(v4860)
  t407 = extract<31:24>(v4859)
  t408 = extract<23:16>(v4859)
  t409 = extract<15:8>(v4859)
  t410 = extract<63:56>(v4699)
  t411 = extract<55:48>(v4699)
  t412 = extract<47:40>(v4699)
  t413 = extract<39:32>(v4699)
  t414 = extract<31:24>(v4699)
  t415 = extract<23:16>(v4699)
  t416 = extract<15:8>(v4699)
  t417 = extract<63:56>(v4933)
  t418 = extract<55:48>(v4933)
  t419 = extract<47:40>(v4933)
  t420 = extract<39:32>(v4933)
  t421 = extract<31:24>(v4933)
  t422 = extract<23:16>(v4933)
  t423 = extract<15:8>(v4933)
  t424 = extract<63:56>(v4948)
  t425 = extract<55:48>(v4948)
  t426 = extract<47:40>(v4948)
  t427 = extract<39:32>(v4948)
  t428 = extract<31:24>(v4948)
  t429 = extract<23:16>(v4948)
  t430 = extract<15:8>(v4948)
  t431 = extract<63:56>(v5262)
  t432 = extract<55:48>(v5262)
  t433 = extract<47:40>(v5262)
  t434 = extract<39:32>(v5262)
  t435 = extract<31:24>(v5262)
  t436 = extract<23:16>(v5262)
  t437 = extract<15:8>(v5262)
  t438 = (v5310 - v5317)
  t439 = (((v5203 == 1) ? 0x1 : 0x0) & 0x1)
  t440 = zext<?>(v5336)
  t441 = (extract<31:0>(v5334) & v5337)
  t442 = extract<63:56>(v5691)
  t443 = extract<55:48>(v5691)
  t444 = extract<47:40>(v5691)
  t445 = extract<39:32>(v5691)
  t446 = extract<31:24>(v5691)
  t447 = extract<23:16>(v5691)
  t448 = extract<15:8>(v5691)
  t449 = extract<63:56>(v5628)
  t450 = extract<55:48>(v5628)
  t451 = extract<47:40>(v5628)
  t452 = extract<39:32>(v5628)
  t453 = extract<31:24>(v5628)
  t454 = extract<23:16>(v5628)
  t455 = extract<15:8>(v5628)
  t456 = extract<63:56>(v5679)
  t457 = extract<55:48>(v5679)
  t458 = extract<47:40>(v5679)
  t459 = extract<39:32>(v5679)
  t460 = extract<31:24>(v5679)
  t461 = extract<23:16>(v5679)
  t462 = extract<15:8>(v5679)
  t463 = (0x1 | (((v5735 == 0) ? 0x1 : 0x0) & 0x1c))
  t464 = zext<?>(v5880)
  t465 = extract<63:56>(v5895)
  t466 = extract<55:48>(v5895)
  t467 = extract<47:40>(v5895)
  t468 = extract<39:32>(v5895)
  t469 = extract<31:24>(v5895)
  t470 = extract<23:16>(v5895)
  t471 = extract<15:8>(v5895)
  t472 = extract<63:56>(v5938)
  t473 = extract<55:48>(v5938)
  t474 = extract<47:40>(v5938)
  t475 = extract<39:32>(v5938)
  t476 = extract<31:24>(v5938)
  t477 = extract<23:16>(v5938)
  t478 = extract<15:8>(v5938)
  t479 = extract<7:0>(v6093)
  t480 = (0x2 * extract<7:0>(v6093))
  t481 = (0x3 * extract<7:0>(v6093))
  t482 = (0x4 * extract<7:0>(v6093))
  t483 = (0x5 * extract<7:0>(v6093))
  t484 = (0x6 * extract<7:0>(v6093))
  t485 = (0x7 * extract<7:0>(v6093))
  t486 = (0x8 * extract<7:0>(v6093))
  t487 = (0x9 * extract<7:0>(v6093))
  t488 = (0xa * extract<7:0>(v6093))
  t489 = (0xb * extract<7:0>(v6093))
  t490 = (0xc * extract<7:0>(v6093))
  t491 = (0xd * extract<7:0>(v6093))
  t492 = (0xe * extract<7:0>(v6093))
  t493 = (0xf * extract<7:0>(v6093))
  t494 = (0x10 * extract<7:0>(v6093))
  t495 = (0x11 * extract<7:0>(v6093))
  t496 = (0x12 * extract<7:0>(v6093))
  t497 = (0x13 * extract<7:0>(v6093))
  t498 = (0x14 * extract<7:0>(v6093))
  t499 = (0x15 * extract<7:0>(v6093))
  t500 = (0x16 * extract<7:0>(v6093))
  t501 = (0x17 * extract<7:0>(v6093))
  t502 = (0x18 * extract<7:0>(v6093))
  t503 = (0x19 * extract<7:0>(v6093))
  t504 = (0x1a * extract<7:0>(v6093))
  t505 = (0x1b * extract<7:0>(v6093))
  t506 = (0x1c * extract<7:0>(v6093))
  t507 = (0x1d * extract<7:0>(v6093))
  t508 = (0x1e * extract<7:0>(v6093))
  t509 = (0x1f * extract<7:0>(v6093))
  t510 = (0x20 * extract<7:0>(v6093))
  t511 = (0x21 * extract<7:0>(v6093))
  t512 = (0x22 * extract<7:0>(v6093))
  t513 = (0x23 * extract<7:0>(v6093))
  t514 = (0x24 * extract<7:0>(v6093))
  t515 = (0x25 * extract<7:0>(v6093))
  t516 = (0x26 * extract<7:0>(v6093))
  t517 = (0x27 * extract<7:0>(v6093))
  t518 = (0x28 * extract<7:0>(v6093))
  t519 = (0x29 * extract<7:0>(v6093))
  t520 = (0x2a * extract<7:0>(v6093))
  t521 = (0x2b * extract<7:0>(v6093))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411a89eb: mov rax, qword ptr [r12]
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

    // 0x1413d7f38: imul rcx, r12
    rcx = v3320;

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

    // 0x1413d7ffc: imul rdx, r12
    rdx = v3573;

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

    // 0x1413d853d: imul r15, rsi
    r15 = v5015;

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

    // 0x1413d85bd: movzx eax, al
    rax = t195;

    // 0x1413d85c0: and r8d, eax
    r8 = t196;

    // 0x1413d85cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4181;

    // 0x1413d85e1: xor rax, r11
    rax = t197;

    // 0x1413d85ee: xor r11, r10
    r11 = t198;

    // 0x1413d85f1: imul r11, r10
    r11 = t199;

    // 0x1413d85f5: mov rcx, r11
    rcx = v5385;

    // 0x1413d85f8: shr rcx, 0x3c
    rcx = t200;

    // 0x1413d85fc: mov rsi, r11
    rsi = v5385;

    // 0x1413d85ff: shr rsi, 0x20
    rsi = t201;

    // 0x1413d8603: shr rsi, cl
    rsi = t202;

    // 0x1413d8606: xor rsi, r11
    rsi = t203;

    // 0x1413d8609: imul rsi, r10
    rsi = t204;

    // 0x1413d860d: xor rsi, rdx
    rsi = t205;

    // 0x1413d8610: sub rsi, qword ptr [rbp - 0x88]
    rsi = t206;

    // 0x1413d8617: add r14, qword ptr [rbp - 0x90]
    r14 = t207;

    // 0x1413d861e: mov rcx, rsi
    rcx = v5432;

    // 0x1413d8621: sub rcx, r14
    rcx = t208;

    // 0x1413d8624: sub rcx, qword ptr [rbp - 0x60]
    rcx = t209;

    // 0x1413d8628: sub rcx, qword ptr [rbp - 0x68]
    rcx = t210;

    // 0x1413d862c: sub rcx, r15
    rcx = t211;

    // 0x1413d8639: add rdx, rcx
    rdx = t212;

    // 0x1413d863c: add r14, qword ptr [rbp - 0x48]
    r14 = t213;

    // 0x1413d8640: add r14, qword ptr [rbp - 0x70]
    r14 = t214;

    // 0x1413d8644: add r14, r15
    r14 = t215;

    // 0x1413d8647: imul rdx, r8
    rdx = t216;

    // 0x1413d864b: add r14, rdx
    r14 = t217;

    // 0x1413d864e: sub rax, r9
    rax = t218;

    // 0x1413d8651: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4860;

    // 0x1413d8655: or rdx, qword ptr [rbp - 0x18]
    rdx = t219;

    // 0x1413d8659: imul rdx, rax
    rdx = t220;

    // 0x1413d866a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3532;

    // 0x1413d8671: mov r10, r11
    r10 = v5558;

    // 0x1413d8674: sub r10, r9
    r10 = t221;

    // 0x1413d8677: add r10, rax
    r10 = t222;

    // 0x1413d867a: sub r10, rdx
    r10 = t223;

    // 0x1413d8687: add rcx, r10
    rcx = t224;

    // 0x1413d868a: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5588;

    // 0x1413d868f: add rcx, rdx
    rcx = t225;

    // 0x1413d8692: add r9, rcx
    r9 = t226;

    // 0x1413d8695: neg rcx
    rcx = t227;

    // 0x1413d8698: imul rcx, r8
    rcx = t228;

    // 0x1413d869c: add rcx, r9
    rcx = t229;

    // 0x1413d86ad: or rax, r8
    rax = v5341;

    // 0x1413d86b0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3027;

    // 0x1413d86b7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3512;

    // 0x1413d86c1: imul r9, rax
    r9 = t230;

    // 0x1413d86c5: add r9, rdx
    r9 = t231;

    // 0x1413d86d2: lea rdx, [rax + r14]
    rdx = t232;

    // 0x1413d86d6: add rdx, 0x43980
    rdx = t233;

    // 0x1413d86dd: add r14, rax
    r14 = t234;

    // 0x1413d86e0: mov r15, qword ptr [rbp - 0x58]
    r15 = v5249;

    // 0x1413d86e4: mov rax, qword ptr [rbp - 0x50]
    rax = v5262;

    // 0x1413d86e8: sub rax, r15
    rax = t235;

    // 0x1413d86eb: mov r10b, byte ptr [rbp - 3]
    r10 = t236;

    // 0x1413d86f2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4795;

    // 0x1413d86f6: or rdi, qword ptr [rbp - 0x80]
    rdi = t237;

    // 0x1413d86fa: lea rdi, [r11 + r14 + 0x43980]
    rdi = t238;

    // 0x1413d8702: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x1413d8717: setne r9b
    r9 = t239;

    // 0x1413d871b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4355;

    // 0x1413d8722: or rcx, qword ptr [rbp - 0xa8]
    rcx = t240;

    // 0x1413d8730: imul r13, rcx
    r13 = t241;

    // 0x1413d8734: mov r11, rcx
    r11 = v5778;

    // 0x1413d8741: add rcx, r13
    rcx = t242;

    // 0x1413d8744: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5801;

    // 0x1413d8749: sub r13, rcx
    r13 = t243;

    // 0x1413d8756: add rdx, r13
    rdx = t244;

    // 0x1413d8759: imul rdx, qword ptr [rbp - 0x10]
    rdx = t245;

    // 0x1413d875e: or r9b, r10b
    r9 = t239;

    // 0x1413d8761: and r9b, bl
    r9 = t246;

    // 0x1413d8764: sub r13, rdx
    r13 = t247;

    // 0x1413d8771: add r10, r13
    r10 = t248;

    // 0x1413d8774: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5181;

    // 0x1413d8778: imul r10, rbx
    r10 = v5859;

    // 0x1413d877c: or bl, r9b
    rbx = t249;

    // 0x1413d877f: movzx r9d, bl
    r9 = t250;

    // 0x1413d8783: or r9, r8
    r9 = t251;

    // 0x1413d8786: imul r9, rax
    r9 = t252;

    // 0x1413d878a: add r9, r15
    r9 = t253;

    // 0x1413d879f: add r9, rsi
    r9 = t254;

    // 0x1413d87ac: add rsi, qword ptr [rbp - 0x48]
    rsi = t255;

    // 0x1413d87b0: imul r9, r8
    r9 = t256;

    // 0x1413d87b4: add rsi, r9
    rsi = t257;

    // 0x1413d87c9: imul rsi, r11
    rsi = t258;

    // 0x1413d87cd: sub r13, r10
    r13 = t259;

    // 0x1413d87da: add r13, rax
    r13 = t260;

    // 0x1413d87dd: imul r13, r8
    r13 = t261;

    // 0x1413d87e1: add rcx, rsi
    rcx = t262;

    // 0x1413d87e4: add rcx, rdx
    rcx = t263;

    // 0x1413d87e7: add rcx, r10
    rcx = t264;

    // 0x1413d87ea: add rcx, r13
    rcx = t265;

    // 0x1413d87f7: add rax, rcx
    rax = t266;

    // 0x1413d87fa: add rax, rdi
    rax = t267;

    // 0x1413d8804: pop rbp
    rbp = v2057;

    // 0x140434e98: mov rsp, r12
    rsp = v5739;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5628;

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
    rax = v5679;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5895;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434ea8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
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
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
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
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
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
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t310;
    *(uint8_t*)0x7fff001fef3e = t311;
    *(uint8_t*)0x7fff001fef3d = t312;
    *(uint8_t*)0x7fff001fef3c = t313;
    *(uint8_t*)0x7fff001fef3b = t314;
    *(uint8_t*)0x7fff001fef3a = t315;
    *(uint8_t*)0x7fff001fef39 = t316;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t338;
    *(uint8_t*)0x7fff001fef9e = t339;
    *(uint8_t*)0x7fff001fef9d = t340;
    *(uint8_t*)0x7fff001fef9c = t341;
    *(uint8_t*)0x7fff001fef9b = t342;
    *(uint8_t*)0x7fff001fef9a = t343;
    *(uint8_t*)0x7fff001fef99 = t344;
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
    *(uint8_t*)0x7fff001fefb7 = t345;
    *(uint8_t*)0x7fff001fefb6 = t346;
    *(uint8_t*)0x7fff001fefb5 = t347;
    *(uint8_t*)0x7fff001fefb4 = t348;
    *(uint8_t*)0x7fff001fefb3 = t349;
    *(uint8_t*)0x7fff001fefb2 = t350;
    *(uint8_t*)0x7fff001fefb1 = t351;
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

    // 0x1404463c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411a89fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411a8a0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413d7d56: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413d7d7d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9685c8cb1d970040;

    // 0x1413d7d86: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2813;

    // 0x1413d7dc5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6d04d60ba02da72b;

    // 0x1413d7dc8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1413d7dd8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x6d04d60ba02da72c;

    // 0x1413d7de2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x1413d7e0d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x53;
    *(uint8_t*)0x7fff001fed76 = 0x22;
    *(uint8_t*)0x7fff001fed75 = 0xd6;
    *(uint8_t*)0x7fff001fed74 = 0xa4;
    *(uint8_t*)0x7fff001fed73 = 0x57;
    *(uint8_t*)0x7fff001fed72 = 0x62;
    *(uint8_t*)0x7fff001fed71 = 0x50;
    *(uint64_t*)0x7fff001fed70 = v2964;

    // 0x1413d7e1e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x19d90b11d6fb909f;

    // 0x1413d7e21: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1413d7e31: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x19d90b11d6fb90a0;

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
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0xdd;
    *(uint8_t*)0x7fff001fee0d = 0xa9;
    *(uint8_t*)0x7fff001fee0c = 0x5a;
    *(uint8_t*)0x7fff001fee0b = 0xa8;
    *(uint8_t*)0x7fff001fee0a = 0xbd;
    *(uint8_t*)0x7fff001fee09 = 0x9f;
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
    *(uint8_t*)0x7fff001fed97 = 0xfe;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x73;
    *(uint8_t*)0x7fff001fed94 = 0x3f;
    *(uint8_t*)0x7fff001fed93 = 0x51;
    *(uint8_t*)0x7fff001fed92 = 0xdf;
    *(uint8_t*)0x7fff001fed91 = 0x71;
    *(uint64_t*)0x7fff001fed90 = v3639;

    // 0x1413d812c: cmp r9, rax
    *(bytes<0>*)<sym> = t352;

    // 0x1413d8137: and eax, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1413d81f4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t354;
    *(uint8_t*)0x7fff001fedee = t355;
    *(uint8_t*)0x7fff001feded = t356;
    *(uint8_t*)0x7fff001fedec = t357;
    *(uint8_t*)0x7fff001fedeb = t358;
    *(uint8_t*)0x7fff001fedea = t359;
    *(uint8_t*)0x7fff001fede9 = t360;
    *(uint64_t*)0x7fff001fede8 = v4162;

    // 0x1413d8201: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1c;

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
    *(uint8_t*)0x7fff001fedaf = t361;
    *(uint8_t*)0x7fff001fedae = t362;
    *(uint8_t*)0x7fff001fedad = t363;
    *(uint8_t*)0x7fff001fedac = t364;
    *(uint8_t*)0x7fff001fedab = t365;
    *(uint8_t*)0x7fff001fedaa = t366;
    *(uint8_t*)0x7fff001feda9 = t367;
    *(uint64_t*)0x7fff001feda8 = v4160;

    // 0x1413d8236: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v4243;

    // 0x1413d8282: cmp r9, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x1413d828e: movzx ecx, dil
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x1413d8292: and esi, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x1413d8297: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t379;
    *(uint8_t*)0x7fff001fed9e = t380;
    *(uint8_t*)0x7fff001fed9d = t381;
    *(uint8_t*)0x7fff001fed9c = t382;
    *(uint8_t*)0x7fff001fed9b = t383;
    *(uint8_t*)0x7fff001fed9a = t384;
    *(uint8_t*)0x7fff001fed99 = t385;
    *(uint64_t*)0x7fff001fed98 = v4355;

    // 0x1413d8389: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xf0;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0xc2;
    *(uint8_t*)0x7fff001fee04 = 0x4c;
    *(uint8_t*)0x7fff001fee03 = 0x71;
    *(uint8_t*)0x7fff001fee02 = 0x5e;
    *(uint8_t*)0x7fff001fee01 = 0x60;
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
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v4701;

    // 0x1413d8402: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t393;
    *(uint8_t*)0x7fff001fedbe = t394;
    *(uint8_t*)0x7fff001fedbd = t395;
    *(uint8_t*)0x7fff001fedbc = t396;
    *(uint8_t*)0x7fff001fedbb = t397;
    *(uint8_t*)0x7fff001fedba = t398;
    *(uint8_t*)0x7fff001fedb9 = t399;
    *(uint64_t*)0x7fff001fedb8 = v4795;

    // 0x1413d842e: movzx ecx, sil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1413d8432: and edi, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x1413d8434: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x1413d8445: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t410;
    *(uint8_t*)0x7fff001fedd6 = t411;
    *(uint8_t*)0x7fff001fedd5 = t412;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint64_t*)0x7fff001fedd0 = v4699;

    // 0x1413d845d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t417;
    *(uint8_t*)0x7fff001fedce = t418;
    *(uint8_t*)0x7fff001fedcd = t419;
    *(uint8_t*)0x7fff001fedcc = t420;
    *(uint8_t*)0x7fff001fedcb = t421;
    *(uint8_t*)0x7fff001fedca = t422;
    *(uint8_t*)0x7fff001fedc9 = t423;
    *(uint64_t*)0x7fff001fedc8 = v4933;

    // 0x1413d8465: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t424;
    *(uint8_t*)0x7fff001fedc6 = t425;
    *(uint8_t*)0x7fff001fedc5 = t426;
    *(uint8_t*)0x7fff001fedc4 = t427;
    *(uint8_t*)0x7fff001fedc3 = t428;
    *(uint8_t*)0x7fff001fedc2 = t429;
    *(uint8_t*)0x7fff001fedc1 = t430;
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
    *(uint8_t*)0x7fff001fede7 = t431;
    *(uint8_t*)0x7fff001fede6 = t432;
    *(uint8_t*)0x7fff001fede5 = t433;
    *(uint8_t*)0x7fff001fede4 = t434;
    *(uint8_t*)0x7fff001fede3 = t435;
    *(uint8_t*)0x7fff001fede2 = t436;
    *(uint8_t*)0x7fff001fede1 = t437;
    *(uint64_t*)0x7fff001fede0 = v5262;

    // 0x1413d8598: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v5279;

    // 0x1413d85b6: cmp rsi, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x1413d85bd: movzx eax, al
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x1413d85c0: and r8d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1413d8706: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v5691;

    // 0x1413d870a: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v5628;

    // 0x1413d870f: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t456;
    *(uint8_t*)0x7fff001fef36 = t457;
    *(uint8_t*)0x7fff001fef35 = t458;
    *(uint8_t*)0x7fff001fef34 = t459;
    *(uint8_t*)0x7fff001fef33 = t460;
    *(uint8_t*)0x7fff001fef32 = t461;
    *(uint8_t*)0x7fff001fef31 = t462;
    *(uint64_t*)0x7fff001fef30 = v5679;

    // 0x1413d877f: movzx r9d, bl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1413d878d: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v5895;

    // 0x1413d87b7: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v5938;

    // 0x140434e9b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x140434ea0;

    // 0x140434ea8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x140434eac;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t479;
    *(uint8_t*)0xfe35733f51df717f = t479;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t480;
    *(uint8_t*)0xfe35733f51df717f = t480;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t481;
    *(uint8_t*)0xfe35733f51df717f = t481;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t482;
    *(uint8_t*)0xfe35733f51df717f = t482;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t483;
    *(uint8_t*)0xfe35733f51df717f = t483;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t484;
    *(uint8_t*)0xfe35733f51df717f = t484;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t485;
    *(uint8_t*)0xfe35733f51df717f = t485;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t486;
    *(uint8_t*)0xfe35733f51df717f = t486;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t487;
    *(uint8_t*)0xfe35733f51df717f = t487;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t488;
    *(uint8_t*)0xfe35733f51df717f = t488;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t489;
    *(uint8_t*)0xfe35733f51df717f = t489;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t490;
    *(uint8_t*)0xfe35733f51df717f = t490;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t491;
    *(uint8_t*)0xfe35733f51df717f = t491;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t492;
    *(uint8_t*)0xfe35733f51df717f = t492;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t493;
    *(uint8_t*)0xfe35733f51df717f = t493;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t494;
    *(uint8_t*)0xfe35733f51df717f = t494;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t495;
    *(uint8_t*)0xfe35733f51df717f = t495;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t496;
    *(uint8_t*)0xfe35733f51df717f = t496;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t497;
    *(uint8_t*)0xfe35733f51df717f = t497;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t498;
    *(uint8_t*)0xfe35733f51df717f = t498;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t499;
    *(uint8_t*)0xfe35733f51df717f = t499;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t500;
    *(uint8_t*)0xfe35733f51df717f = t500;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t501;
    *(uint8_t*)0xfe35733f51df717f = t501;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t502;
    *(uint8_t*)0xfe35733f51df717f = t502;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t503;
    *(uint8_t*)0xfe35733f51df717f = t503;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t504;
    *(uint8_t*)0xfe35733f51df717f = t504;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t505;
    *(uint8_t*)0xfe35733f51df717f = t505;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t506;
    *(uint8_t*)0xfe35733f51df717f = t506;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t507;
    *(uint8_t*)0xfe35733f51df717f = t507;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t508;
    *(uint8_t*)0xfe35733f51df717f = t508;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t509;
    *(uint8_t*)0xfe35733f51df717f = t509;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t510;
    *(uint8_t*)0xfe35733f51df717f = t510;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t511;
    *(uint8_t*)0xfe35733f51df717f = t511;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t512;
    *(uint8_t*)0xfe35733f51df717f = t512;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t513;
    *(uint8_t*)0xfe35733f51df717f = t513;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t514;
    *(uint8_t*)0xfe35733f51df717f = t514;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t515;
    *(uint8_t*)0xfe35733f51df717f = t515;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t516;
    *(uint8_t*)0xfe35733f51df717f = t516;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t517;
    *(uint8_t*)0xfe35733f51df717f = t517;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t518;
    *(uint8_t*)0xfe35733f51df717f = t518;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t519;
    *(uint8_t*)0xfe35733f51df717f = t519;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t520;
    *(uint8_t*)0xfe35733f51df717f = t520;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t521;
    *(uint8_t*)0xfe35733f51df717f = t521;
```
