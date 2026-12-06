# Devirtualized pseudocode — chain bdll_1803e7802

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7802` |
| seed | `0xc484a0675027289b` |
| insns_emulated | `3601` |
| expected_insns | `902` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc529e6f2868df594` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6477 |
| stmts after lifting | 2221 |
| constant-only writes before fold | 977 |
| constant-only writes after fold  | 977 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xb41c880b0f0613ec
   rcx = 0x7fff001fefd0
   rdx = 0x532fa96dbad87c5c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc529e6f2868df596
```

## CSE common sub-expressions

```
    t1 = (v3851 ^ v3847)
    t2 = (v3853 * v3847)
    t3 = (v3864 >> 0x3c)
    t4 = (v3873 >> 0x20)
    t5 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
    t6 = (v3891 ^ v3889)
    t7 = (v3893 * v3889)
    t8 = (v3904 >> 0x3c)
    t9 = (v3913 >> 0x20)
   t10 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t11 = (v3882 ^ v3860)
   t12 = (v3929 * v3847)
   t13 = (v3922 ^ v3900)
   t14 = (v3940 * v3889)
   t15 = (v3953 ^ v3951)
   t16 = (v3955 * v3951)
   t17 = (v3966 >> 0x3c)
   t18 = (v3975 >> 0x20)
   t19 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t20 = (v3984 ^ v3962)
   t21 = (v3991 * v3951)
   t22 = (v3998 ^ v3947)
   t23 = (v4011 ^ v4009)
   t24 = (v4013 * v4009)
   t25 = (v4024 >> 0x3c)
   t26 = (v4033 >> 0x20)
   t27 = (v4035 >> (zext<64>(extract<7:0>(v4026)) & 0x3f))
   t28 = (v4049 ^ v4002)
   t29 = (v4042 ^ v4020)
   t30 = (v4058 * v4009)
   t31 = (v4065 ^ v3947)
   t32 = (v4076 ^ v4069)
   t33 = (v3936 ^ v3947)
   t34 = (v4103 + v4085)
   t35 = (v4078 | v4051)
   t36 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t37 = (v4131 ^ v4129)
   t38 = (v4133 * v4129)
   t39 = (v4144 >> 0x3c)
   t40 = (v4153 >> 0x20)
   t41 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t42 = (v4162 ^ v4140)
   t43 = (v4169 * v4129)
   t44 = (v4176 ^ v3947)
   t45 = concat(0x0, ((v4195 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4201)
   t47 = (v4224 ^ v4220)
   t48 = (v4226 * v4220)
   t49 = (v4237 >> 0x3c)
   t50 = (v4246 >> 0x20)
   t51 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
   t52 = (v4275 ^ v4262)
   t53 = (v4277 * v4262)
   t54 = (v4288 >> 0x3c)
   t55 = (v4297 >> 0x20)
   t56 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t57 = (v4255 ^ v4233)
   t58 = (v4313 * v4220)
   t59 = (v4306 ^ v4284)
   t60 = (v4324 * v4262)
   t61 = (v4320 ^ v4331)
   t62 = (v4342 ^ v4335)
   t63 = (v4353 ^ v4351)
   t64 = (v4355 * v4351)
   t65 = (v4366 >> 0x3c)
   t66 = (v4375 >> 0x20)
   t67 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t68 = (v4384 ^ v4362)
   t69 = (v4391 * v4351)
   t70 = (v4398 ^ v4331)
   t71 = (v4409 ^ v4402)
   t72 = (v4420 ^ v4418)
   t73 = (v4422 * v4418)
   t74 = (v4433 >> 0x3c)
   t75 = (v4442 >> 0x20)
   t76 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t77 = (v4411 | v4344)
   t78 = (v4451 ^ v4429)
   t79 = (v4465 * v4418)
   t80 = (v4472 ^ v4331)
   t81 = (v4483 ^ v4476)
   t82 = (v4105 * v4202)
   t83 = (v4518 - v4492)
   t84 = (v4485 | v4458)
   t85 = concat(0x0, ((v4537 == 1) ? 0x1 : 0x0))
   t86 = (v4222 ^ v4563)
   t87 = (v4565 * v4563)
   t88 = (v4576 >> 0x3c)
   t89 = (v4585 >> 0x20)
   t90 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t91 = (v4594 ^ v4572)
   t92 = (v4601 * v4563)
   t93 = (v4608 ^ v4331)
   t94 = (v4612 - v4619)
   t95 = (v4635 + v4627)
   t96 = (v4655 ^ v4651)
   t97 = (v4657 * v4651)
   t98 = (v4668 >> 0x3c)
   t99 = (v4677 >> 0x20)
  t100 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
  t101 = (v4686 ^ v4664)
  t102 = (v4701 * v4651)
  t103 = (v4714 ^ v4712)
  t104 = (v4716 * v4712)
  t105 = (v4727 >> 0x3c)
  t106 = (v4736 >> 0x20)
  t107 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
  t108 = (v4745 ^ v4723)
  t109 = (v4752 * v4712)
  t110 = (v4759 ^ v4708)
  t111 = (v4770 ^ v4763)
  t112 = (v4781 ^ v4779)
  t113 = (v4783 * v4779)
  t114 = (v4794 >> 0x3c)
  t115 = (v4803 >> 0x20)
  t116 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
  t117 = (v4812 ^ v4790)
  t118 = (v4819 * v4779)
  t119 = (v4826 ^ v4708)
  t120 = (v4839 ^ v4837)
  t121 = (v4843 * v4837)
  t122 = (v4854 >> 0x3c)
  t123 = (v4863 >> 0x20)
  t124 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
  t125 = (v4879 ^ v4830)
  t126 = (v4881 | v4772)
  t127 = (v4872 ^ v4850)
  t128 = (v4895 * v4837)
  t129 = (v4902 ^ v4708)
  t130 = (v4913 ^ v4906)
  t131 = (v4933 - v4693)
  t132 = (v4915 | v4888)
  t133 = concat(0x0, ((v4985 == 1) ? 0x1 : 0x0))
  t134 = (v5024 ^ v5022)
  t135 = (v5026 * v5022)
  t136 = (v5037 >> 0x3c)
  t137 = (v5046 >> 0x20)
  t138 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
  t139 = (v5055 ^ v5033)
  t140 = (v5062 * v5022)
  t141 = (v5069 ^ v4708)
  t142 = (v5073 - v4935)
  t143 = (v5096 + v5088)
  t144 = (v5133 ^ v5131)
  t145 = (v5135 * v5131)
  t146 = (v5146 >> 0x3c)
  t147 = (v5155 >> 0x20)
  t148 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
  t149 = (v5164 ^ v5142)
  t150 = (v5188 * v5131)
  t151 = (v5201 ^ v5199)
  t152 = (v5203 * v5199)
  t153 = (v5214 >> 0x3c)
  t154 = (v5223 >> 0x20)
  t155 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t156 = (v5232 ^ v5210)
  t157 = (v5239 * v5199)
  t158 = (v5195 ^ v5246)
  t159 = (v5257 ^ v5250)
  t160 = (v5268 ^ v5266)
  t161 = (v5270 * v5266)
  t162 = (v5281 >> 0x3c)
  t163 = (v5290 >> 0x20)
  t164 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t165 = (v5299 ^ v5277)
  t166 = (v5306 * v5266)
  t167 = (v5313 ^ v5246)
  t168 = (v5326 ^ v5324)
  t169 = (v5339 * v5324)
  t170 = (v5350 >> 0x3c)
  t171 = (v5359 >> 0x20)
  t172 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t173 = (v5375 ^ v5317)
  t174 = (v5377 | v5259)
  t175 = (v5368 ^ v5346)
  t176 = (v5391 * v5324)
  t177 = (v5398 ^ v5246)
  t178 = (v5409 ^ v5402)
  t179 = (v5441 - v5433)
  t180 = (v5411 | v5384)
  t181 = concat(0x0, ((v5460 == 1) ? 0x1 : 0x0))
  t182 = (v3849 ^ v5473)
  t183 = (v5475 * v5473)
  t184 = (v5486 >> 0x3c)
  t185 = (v5495 >> 0x20)
  t186 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
  t187 = (v5504 ^ v5482)
  t188 = (v5511 * v5473)
  t189 = (v5518 ^ v5246)
  t190 = (v5522 - v5431)
  t191 = (v5561 + v5553)
  t192 = (v5433 + v3019)
  t193 = (v5587 + v5579)
  t194 = (v5629 - v5622)
  t195 = (v5639 + v5631)
  t196 = (v5702 + v5751)
  t197 = zext<?>(v5793)
  t198 = zext<?>(v5796)
  t199 = zext<?>(v5804)
  t200 = zext<?>(v5815)
  t201 = zext<?>(v5820)
  t202 = zext<?>(v5828)
  t203 = zext<?>(v5837)
  t204 = zext<?>(v5840)
  t205 = zext<?>(v5849)
  t206 = (v5857 >> 0x1b)
  t207 = (v5866 >> 0x1a)
  t208 = zext<?>(v5877)
  t209 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v5911) & ~(v5915)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v5919)
  t212 = zext<?>(v5930)
  t213 = zext<?>(v5935)
  t214 = zext<?>(v5944)
  t215 = (v5945 << 0x1b)
  t216 = (v5850 | v5955)
  t217 = zext<?>(v5969)
  t218 = zext<?>(v5977)
  t219 = (v5987 >> 0x36)
  t220 = (v5985 >> 0x35)
  t221 = zext<?>(v6003)
  t222 = concat(0x0, ((v6023 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v6027)
  t224 = concat(0x0, ((v6044 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6052)
  t226 = concat(0x0, (((~(v6069) & ~(v6073)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v6094)
  t228 = zext<?>(v6103)
  t229 = concat(0x0, ((v6124 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6128)
  t231 = zext<?>(v6136)
  t232 = zext<?>(v6144)
  t233 = zext<?>(v6152)
  t234 = zext<?>(v6161)
  t235 = zext<?>(v6170)
  t236 = (v6171 << 0x36)
  t237 = (v5962 & v6186)
  t238 = (v6188 | v6179)
  t239 = (v6224 + v6195)
  t240 = (v6224 + v6292)
  t241 = (v6335 ^ v3140)
  t242 = zext<?>(v6350)
  t243 = zext<?>(v6353)
  t244 = zext<?>(v6361)
  t245 = zext<?>(v6364)
  t246 = (v6372 >> 0x1b)
  t247 = zext<?>(v6381)
  t248 = zext<?>(v6384)
  t249 = zext<?>(v6400)
  t250 = (v6401 << 0x1b)
  t251 = (v6365 | v6411)
  t252 = zext<?>(v6425)
  t253 = (v6433 >> 0x36)
  t254 = concat(extract<63:16>(v6435), (extract<15:0>(v6435) + zext<?>(v6444)))
  t255 = zext<?>(v6459)
  t256 = (v6460 << 0x36)
  t257 = (v6418 & v6469)
  t258 = (v6471 | v6462)
  t259 = (v6485 - v6343)
  t260 = (v6499 - v6343)
  t261 = (v6544 - v6195)
  t262 = (v6558 - v6195)
  t263 = (v6554 + v6195)
  t264 = (v6560 - v6554)
  t265 = (v6546 - v6554)
  t266 = zext<?>(v6631)
  t267 = zext<?>(v6634)
  t268 = zext<?>(v6642)
  t269 = zext<?>(v6645)
  t270 = (v6629 >> 0x1a)
  t271 = zext<?>(v6655)
  t272 = zext<?>(v6663)
  t273 = zext<?>(v6671)
  t274 = (v6679 + v6224)
  t275 = (v6691 * v6681)
  t276 = zext<?>(v6697)
  t277 = zext<?>(v6705)
  t278 = zext<?>(v6713)
  t279 = zext<?>(v6721)
  t280 = zext<?>(v6729)
  t281 = (v6739 >> 0x1b)
  t282 = zext<?>(v6750)
  t283 = zext<?>(v6766)
  t284 = zext<?>(v6777)
  t285 = zext<?>(v6785)
  t286 = zext<?>(v6795)
  t287 = zext<?>(v6798)
  t288 = zext<?>(v6808)
  t289 = zext<?>(v6817)
  t290 = zext<?>(v6825)
  t291 = (v6809 << 0x1b)
  t292 = zext<?>(v6840)
  t293 = zext<?>(v6843)
  t294 = (v6844 | v6833)
  t295 = zext<?>(v6858)
  t296 = (v6737 >> 0x36)
  t297 = zext<?>(v6873)
  t298 = zext<?>(v6883)
  t299 = concat(extract<63:16>(v6884), (extract<15:0>(v6883) + zext<?>(v6893)))
  t300 = concat(extract<63:16>(v6874), ((extract<15:0>(v6873) + extract<15:0>(v6866)) + zext<?>(v6909)))
  t301 = zext<?>(v6986)
  t302 = (v6851 & v6995)
  t303 = (v6987 << 0x36)
  t304 = (v6997 + v7004)
  t305 = (v6224 - v6693)
  t306 = (v7019 + v7011)
  t307 = (v7041 - v6693)
  t308 = (v6693 + v6234)
  t309 = (v7098 - v7100)
  t310 = (v7112 + v7100)
  t311 = (v7135 - v7137)
  t312 = (v7147 + v7137)
  t313 = (v7170 - v6478)
  t314 = (v7180 + v6478)
  t315 = zext<?>(v7230)
  t316 = (v7233 - v7231)
  t317 = (v7243 + v7231)
  t318 = (v7268 + v4085)
  t319 = (v7295 * v6689)
  t320 = (v7301 * v6689)
  t321 = (v7307 + v7303)
  t322 = (v7329 + v7321)
  t323 = (v7351 + v7343)
  t324 = (v7373 + v7365)
  t325 = (v7297 + v3058)
  t326 = (v7427 + v7419)
  t327 = (v7429 + v6917)
  t328 = (v7489 * v7611)
  t329 = (v7617 >> 0x20)
  t330 = (v7626 >> 0x3c)
  t331 = (v7619 >> (zext<64>(extract<7:0>(v7628)) & 0x3f))
  t332 = (v7635 ^ v7613)
  t333 = (v7642 * v7611)
  t334 = (v7649 ^ v7607)
  t335 = (v7660 * v7653)
  t336 = (v7666 ^ v7607)
  t337 = (v7668 ^ v7662)
  t338 = (v7682 * v7653)
  t339 = (v7688 - v7684)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v3032)
  t425 = extract<55:48>(v3032)
  t426 = extract<47:40>(v3032)
  t427 = extract<39:32>(v3032)
  t428 = extract<31:24>(v3032)
  t429 = extract<23:16>(v3032)
  t430 = extract<15:8>(v3032)
  t431 = extract<63:56>(v3045)
  t432 = extract<55:48>(v3045)
  t433 = extract<47:40>(v3045)
  t434 = extract<39:32>(v3045)
  t435 = extract<31:24>(v3045)
  t436 = extract<23:16>(v3045)
  t437 = extract<15:8>(v3045)
  t438 = extract<63:56>(v3071)
  t439 = extract<55:48>(v3071)
  t440 = extract<47:40>(v3071)
  t441 = extract<39:32>(v3071)
  t442 = extract<31:24>(v3071)
  t443 = extract<23:16>(v3071)
  t444 = extract<15:8>(v3071)
  t445 = extract<63:56>(v3084)
  t446 = extract<55:48>(v3084)
  t447 = extract<47:40>(v3084)
  t448 = extract<39:32>(v3084)
  t449 = extract<31:24>(v3084)
  t450 = extract<23:16>(v3084)
  t451 = extract<15:8>(v3084)
  t452 = extract<63:56>(v3097)
  t453 = extract<55:48>(v3097)
  t454 = extract<47:40>(v3097)
  t455 = extract<39:32>(v3097)
  t456 = extract<31:24>(v3097)
  t457 = extract<23:16>(v3097)
  t458 = extract<15:8>(v3097)
  t459 = extract<63:56>(v3112)
  t460 = extract<55:48>(v3112)
  t461 = extract<47:40>(v3112)
  t462 = extract<39:32>(v3112)
  t463 = extract<31:24>(v3112)
  t464 = extract<23:16>(v3112)
  t465 = extract<15:8>(v3112)
  t466 = extract<63:56>(v3125)
  t467 = extract<55:48>(v3125)
  t468 = extract<47:40>(v3125)
  t469 = extract<39:32>(v3125)
  t470 = extract<31:24>(v3125)
  t471 = extract<23:16>(v3125)
  t472 = extract<15:8>(v3125)
  t473 = extract<63:56>(v3140)
  t474 = extract<55:48>(v3140)
  t475 = extract<47:40>(v3140)
  t476 = extract<39:32>(v3140)
  t477 = extract<31:24>(v3140)
  t478 = extract<23:16>(v3140)
  t479 = extract<15:8>(v3140)
  t480 = extract<63:56>(v3153)
  t481 = extract<55:48>(v3153)
  t482 = extract<47:40>(v3153)
  t483 = extract<39:32>(v3153)
  t484 = extract<31:24>(v3153)
  t485 = extract<23:16>(v3153)
  t486 = extract<15:8>(v3153)
  t487 = extract<63:56>(v3166)
  t488 = extract<55:48>(v3166)
  t489 = extract<47:40>(v3166)
  t490 = extract<39:32>(v3166)
  t491 = extract<31:24>(v3166)
  t492 = extract<23:16>(v3166)
  t493 = extract<15:8>(v3166)
  t494 = extract<63:56>(v3110)
  t495 = extract<55:48>(v3110)
  t496 = extract<47:40>(v3110)
  t497 = extract<39:32>(v3110)
  t498 = extract<31:24>(v3110)
  t499 = extract<23:16>(v3110)
  t500 = extract<15:8>(v3110)
  t501 = extract<63:56>(v3566)
  t502 = extract<55:48>(v3566)
  t503 = extract<47:40>(v3566)
  t504 = extract<39:32>(v3566)
  t505 = extract<31:24>(v3566)
  t506 = extract<23:16>(v3566)
  t507 = extract<15:8>(v3566)
  t508 = extract<63:56>(v3630)
  t509 = extract<55:48>(v3630)
  t510 = extract<47:40>(v3630)
  t511 = extract<39:32>(v3630)
  t512 = extract<31:24>(v3630)
  t513 = extract<23:16>(v3630)
  t514 = extract<15:8>(v3630)
  t515 = extract<63:56>(v4085)
  t516 = extract<55:48>(v4085)
  t517 = extract<47:40>(v4085)
  t518 = extract<39:32>(v4085)
  t519 = extract<31:24>(v4085)
  t520 = extract<23:16>(v4085)
  t521 = extract<15:8>(v4085)
  t522 = (v4180 - v4187)
  t523 = (extract<31:0>(v4199) & extract<31:0>(v4127))
  t524 = extract<63:56>(v4202)
  t525 = extract<55:48>(v4202)
  t526 = extract<47:40>(v4202)
  t527 = extract<39:32>(v4202)
  t528 = extract<31:24>(v4201)
  t529 = extract<23:16>(v4201)
  t530 = extract<15:8>(v4201)
  t531 = extract<63:56>(v4693)
  t532 = extract<55:48>(v4693)
  t533 = extract<47:40>(v4693)
  t534 = extract<39:32>(v4693)
  t535 = extract<31:24>(v4693)
  t536 = extract<23:16>(v4693)
  t537 = extract<15:8>(v4693)
  t538 = extract<63:56>(v4989)
  t539 = extract<55:48>(v4989)
  t540 = extract<47:40>(v4989)
  t541 = extract<39:32>(v4989)
  t542 = extract<31:24>(v4989)
  t543 = extract<23:16>(v4989)
  t544 = extract<15:8>(v4989)
  t545 = extract<63:56>(v3849)
  t546 = extract<55:48>(v3849)
  t547 = extract<47:40>(v3849)
  t548 = extract<39:32>(v3849)
  t549 = extract<31:24>(v3849)
  t550 = extract<23:16>(v3849)
  t551 = extract<15:8>(v3849)
  t552 = extract<63:56>(v5601)
  t553 = extract<55:48>(v5601)
  t554 = extract<47:40>(v5601)
  t555 = extract<39:32>(v5601)
  t556 = extract<31:24>(v5601)
  t557 = extract<23:16>(v5601)
  t558 = extract<15:8>(v5601)
  t559 = extract<63:56>(v5755)
  t560 = extract<55:48>(v5755)
  t561 = extract<47:40>(v5755)
  t562 = extract<39:32>(v5755)
  t563 = extract<31:24>(v5755)
  t564 = extract<23:16>(v5755)
  t565 = extract<15:8>(v5755)
  t566 = extract<31:0>(v5791)
  t567 = (v5793 & 0x18d4dcb)
  t568 = (v5796 + v5796)
  t569 = extract<31:0>((v5791 + v5813))
  t570 = (v5815 & 0x7ffffff)
  t571 = -(v5804)
  t572 = extract<31:0>((v5791 + v5829))
  t573 = (v5837 + 0x58d4dcb)
  t574 = (v5840 & 0x7ffffff)
  t575 = (extract<31:0>(v5870) & 0x3bf5547)
  t576 = (v5820 - 0x58d4dcb)
  t577 = (v5849 - v5820)
  t578 = (extract<31:0>(v5859) + extract<31:0>(v5900))
  t579 = extract<31:0>((v5920 + v5928))
  t580 = (v5930 - v5877)
  t581 = (v5935 - extract<31:0>(v5917))
  t582 = (v5930 & 0x7ffffff)
  t583 = (v5944 & 0x7ffffff)
  t584 = (extract<31:0>(v5996) & 0x310)
  t585 = (v5919 & 0x7ffffff)
  t586 = (extract<31:0>(v6025) & extract<31:0>(v5900))
  t587 = (v5969 - 0x1dfaaa3)
  t588 = (extract<31:0>(v6050) | v6027)
  t589 = (v5977 - v5969)
  t590 = (v5877 + extract<31:0>(v5917))
  t591 = -(v6094)
  t592 = (v6103 & 0x7ffffff)
  t593 = (extract<31:0>(v6126) & extract<31:0>(v5917))
  t594 = (v6128 | extract<31:0>(v6075))
  t595 = (v6136 | v6003)
  t596 = (v6052 + extract<31:0>(v5989))
  t597 = (v6152 - v6144)
  t598 = (v6161 + 0x188)
  t599 = extract<31:0>(v6292)
  t600 = (v6350 & 0x7ffffff)
  t601 = extract<31:0>((0x15f0 + v6292))
  t602 = (v6361 & 0x7ffffff)
  t603 = extract<31:0>(v6374)
  t604 = (v6381 & 0x7ffffff)
  t605 = (v6364 - v6353)
  t606 = (extract<31:0>(v6374) + zext<?>(v6394))
  t607 = (v6400 & 0x7ffffff)
  t608 = (v6425 - v6384)
  t609 = (extract<15:0>(v6435) + zext<?>(v6444))
  t610 = zext<?>(v6458)
  t611 = extract<63:56>(v6610)
  t612 = extract<55:48>(v6610)
  t613 = extract<47:40>(v6610)
  t614 = extract<39:32>(v6610)
  t615 = extract<31:24>(v6610)
  t616 = extract<23:16>(v6610)
  t617 = extract<15:8>(v6610)
  t618 = extract<31:0>(v6629)
  t619 = (v6631 & 0x3fe0000)
  t620 = (extract<31:0>(v6648) << 0x9)
  t621 = (v6634 >> 0x11)
  t622 = (v6663 | v6655)
  t623 = (v6642 & 0x1fff)
  t624 = (v6697 << 0x9)
  t625 = (v6645 << 0x9)
  t626 = (v6713 & 0x3c00000)
  t627 = (v6721 | v6705)
  t628 = (v6729 >> 0x1)
  t629 = (v6729 - v6705)
  t630 = (v6671 + zext<?>(v6760))
  t631 = (v6766 << 0x19)
  t632 = (v6777 | v6750)
  t633 = extract<31:0>((v6786 + v6741))
  t634 = (v6785 & extract<31:0>(v6741))
  t635 = (v6795 - v6798)
  t636 = (v6795 & 0x7ffffff)
  t637 = (0x7ffffff & v6808)
  t638 = extract<31:0>(v6737)
  t639 = (v6840 & 0x7ffffff)
  t640 = (v6785 & 0x7ffff00)
  t641 = (v6766 >> 0x2)
  t642 = (v6873 & extract<31:0>(v6866))
  t643 = (v6817 - v6825)
  t644 = (v6817 - v6858)
  t645 = extract<63:56>(v6917)
  t646 = extract<55:48>(v6917)
  t647 = extract<47:40>(v6917)
  t648 = extract<39:32>(v6917)
  t649 = extract<31:24>(v6917)
  t650 = extract<23:16>(v6917)
  t651 = extract<15:8>(v6917)
  t652 = extract<63:56>(v6930)
  t653 = extract<55:48>(v6930)
  t654 = extract<47:40>(v6930)
  t655 = extract<39:32>(v6930)
  t656 = extract<31:24>(v6930)
  t657 = extract<23:16>(v6930)
  t658 = extract<15:8>(v6930)
  t659 = extract<63:56>(v6529)
  t660 = extract<55:48>(v6529)
  t661 = extract<47:40>(v6529)
  t662 = extract<39:32>(v6529)
  t663 = extract<31:24>(v6529)
  t664 = extract<23:16>(v6529)
  t665 = extract<15:8>(v6529)
  t666 = extract<63:56>(v6965)
  t667 = extract<55:48>(v6965)
  t668 = extract<47:40>(v6965)
  t669 = extract<39:32>(v6965)
  t670 = extract<31:24>(v6965)
  t671 = extract<23:16>(v6965)
  t672 = extract<15:8>(v6965)
  t673 = (extract<31:0>(v6978) - extract<31:0>(v6899))
  t674 = extract<63:56>(v7079)
  t675 = extract<55:48>(v7079)
  t676 = extract<47:40>(v7079)
  t677 = extract<39:32>(v7079)
  t678 = extract<31:24>(v7079)
  t679 = extract<23:16>(v7079)
  t680 = extract<15:8>(v7079)
  t681 = extract<63:56>(v7116)
  t682 = extract<55:48>(v7116)
  t683 = extract<47:40>(v7116)
  t684 = extract<39:32>(v7116)
  t685 = extract<31:24>(v7116)
  t686 = extract<23:16>(v7116)
  t687 = extract<15:8>(v7116)
  t688 = extract<63:56>(v7151)
  t689 = extract<55:48>(v7151)
  t690 = extract<47:40>(v7151)
  t691 = extract<39:32>(v7151)
  t692 = extract<31:24>(v7151)
  t693 = extract<23:16>(v7151)
  t694 = extract<15:8>(v7151)
  t695 = extract<63:56>(v7184)
  t696 = extract<55:48>(v7184)
  t697 = extract<47:40>(v7184)
  t698 = extract<39:32>(v7184)
  t699 = extract<31:24>(v7184)
  t700 = extract<23:16>(v7184)
  t701 = extract<15:8>(v7184)
  t702 = extract<31:0>(v3084)
  t703 = extract<63:56>(v7247)
  t704 = extract<55:48>(v7247)
  t705 = extract<47:40>(v7247)
  t706 = extract<39:32>(v7247)
  t707 = extract<31:24>(v7247)
  t708 = extract<23:16>(v7247)
  t709 = extract<15:8>(v7247)
  t710 = extract<63:56>(v7276)
  t711 = extract<55:48>(v7276)
  t712 = extract<47:40>(v7276)
  t713 = extract<39:32>(v7276)
  t714 = extract<31:24>(v7276)
  t715 = extract<23:16>(v7276)
  t716 = extract<15:8>(v7276)
  t717 = extract<63:56>(v7499)
  t718 = extract<55:48>(v7499)
  t719 = extract<47:40>(v7499)
  t720 = extract<39:32>(v7499)
  t721 = extract<31:24>(v7499)
  t722 = extract<23:16>(v7499)
  t723 = extract<15:8>(v7499)
  t724 = extract<63:56>(v7515)
  t725 = extract<55:48>(v7515)
  t726 = extract<47:40>(v7515)
  t727 = extract<39:32>(v7515)
  t728 = extract<31:24>(v7515)
  t729 = extract<23:16>(v7515)
  t730 = extract<15:8>(v7515)
  t731 = extract<63:56>(v7473)
  t732 = extract<55:48>(v7473)
  t733 = extract<47:40>(v7473)
  t734 = extract<39:32>(v7473)
  t735 = extract<31:24>(v7473)
  t736 = extract<23:16>(v7473)
  t737 = extract<15:8>(v7473)
  t738 = extract<63:56>(v7507)
  t739 = extract<55:48>(v7507)
  t740 = extract<47:40>(v7507)
  t741 = extract<39:32>(v7507)
  t742 = extract<31:24>(v7507)
  t743 = extract<23:16>(v7507)
  t744 = extract<15:8>(v7507)
  t745 = extract<7:0>(v7684)
  t746 = (0x2 * extract<7:0>(v7684))
  t747 = (0x3 * extract<7:0>(v7684))
  t748 = (0x4 * extract<7:0>(v7684))
  t749 = (0x5 * extract<7:0>(v7684))
  t750 = (0x6 * extract<7:0>(v7684))
  t751 = (0x7 * extract<7:0>(v7684))
  t752 = (0x8 * extract<7:0>(v7684))
  t753 = (0x9 * extract<7:0>(v7684))
  t754 = (0xa * extract<7:0>(v7684))
  t755 = (0xb * extract<7:0>(v7684))
  t756 = (0xc * extract<7:0>(v7684))
  t757 = (0xd * extract<7:0>(v7684))
  t758 = (0xe * extract<7:0>(v7684))
  t759 = (0xf * extract<7:0>(v7684))
  t760 = (0x10 * extract<7:0>(v7684))
  t761 = (0x11 * extract<7:0>(v7684))
  t762 = (0x12 * extract<7:0>(v7684))
  t763 = (0x13 * extract<7:0>(v7684))
  t764 = (0x14 * extract<7:0>(v7684))
  t765 = (0x15 * extract<7:0>(v7684))
  t766 = (0x16 * extract<7:0>(v7684))
  t767 = (0x17 * extract<7:0>(v7684))
  t768 = (0x18 * extract<7:0>(v7684))
  t769 = (0x19 * extract<7:0>(v7684))
  t770 = (0x1a * extract<7:0>(v7684))
  t771 = (0x1b * extract<7:0>(v7684))
  t772 = (0x1c * extract<7:0>(v7684))
  t773 = (0x1d * extract<7:0>(v7684))
  t774 = (0x1e * extract<7:0>(v7684))
  t775 = (0x1f * extract<7:0>(v7684))
  t776 = (0x20 * extract<7:0>(v7684))
  t777 = (0x21 * extract<7:0>(v7684))
  t778 = (0x22 * extract<7:0>(v7684))
  t779 = (0x23 * extract<7:0>(v7684))
  t780 = (0x24 * extract<7:0>(v7684))
  t781 = (0x25 * extract<7:0>(v7684))
  t782 = (0x26 * extract<7:0>(v7684))
  t783 = (0x27 * extract<7:0>(v7684))
  t784 = (0x28 * extract<7:0>(v7684))
  t785 = (0x29 * extract<7:0>(v7684))
  t786 = (0x2a * extract<7:0>(v7684))
  t787 = (0x2b * extract<7:0>(v7684))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180900374: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808e1cec: mov rbp, rsp
    rbp = v2783;

    // 0x1808e1cf6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1808e1cfe: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1808e1d25: mov rsi, rcx
    rsi = v2835;

    // 0x1808e1d6d: mov rsi, rbx
    rsi = v2914;

    // 0x1808e1d80: imul r8, r9
    r8 = v2934;

    // 0x1808e1da8: add rsi, qword ptr [r12 + 0x170]
    rsi = v2984;

    // 0x1808e1dba: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1808e1dc5: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x1808e1dce: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808e1dda: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808e1de3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808e1dec: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808e1dfb: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x1808e1e07: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1808e1e0f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1808e1e1e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1808e1e32: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1808e1e41: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1808e1e50: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1808e1e5c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1808e1e86: mov r10, rbx
    r10 = v2914;

    // 0x1808e1e99: imul r15, r9
    r15 = v3226;

    // 0x1808e1ebe: mov r10, rbx
    r10 = v2914;

    // 0x1808e1ed1: imul r15, r9
    r15 = v3288;

    // 0x1808e1ef6: mov r10, rbx
    r10 = v2914;

    // 0x1808e1f09: imul r15, r9
    r15 = v3350;

    // 0x1808e1f2e: mov r10, rbx
    r10 = v2914;

    // 0x1808e1f41: imul r14, r9
    r14 = v3412;

    // 0x1808e1f66: mov r10, rbx
    r10 = v2914;

    // 0x1808e1f79: imul r14, r9
    r14 = v3474;

    // 0x1808e1f9e: mov r10, rbx
    r10 = v2914;

    // 0x1808e1fb1: imul r14, r9
    r14 = v3536;

    // 0x1808e1fc5: mov rax, qword ptr [rbp - 0x80]
    rax = v3166;

    // 0x1808e1fda: mov r10, rbx
    r10 = v2914;

    // 0x1808e1fed: imul r14, r9
    r14 = v3600;

    // 0x1808e2001: mov rax, qword ptr [rbp - 0x70]
    rax = v3125;

    // 0x1808e2016: mov r8, qword ptr [rbp - 0x18]
    r8 = v2965;

    // 0x1808e202d: imul rsi, r9
    rsi = v3672;

    // 0x1808e205c: mov r13, rdx
    r13 = v2807;

    // 0x1808e209b: imul r8, r9
    r8 = v3654;

    // 0x1808e20a3: imul rax, r9
    rax = v3801;

    // 0x1808e20b8: mov r8, rcx
    r8 = v3110;

    // 0x1808e20bb: mov r9, rcx
    r9 = v3110;

    // 0x1808e20be: xor r9, rsi
    r9 = t1;

    // 0x1808e20c1: imul r9, rsi
    r9 = t2;

    // 0x1808e20c5: mov rcx, r9
    rcx = v3860;

    // 0x1808e20c8: shr rcx, 0x3c
    rcx = t3;

    // 0x1808e20cc: mov rdi, r9
    rdi = v3860;

    // 0x1808e20cf: shr rdi, 0x20
    rdi = t4;

    // 0x1808e20d3: shr rdi, cl
    rdi = t5;

    // 0x1808e20e0: mov r14, r8
    r14 = v3849;

    // 0x1808e20e3: xor r14, rbx
    r14 = t6;

    // 0x1808e20e6: imul r14, rbx
    r14 = t7;

    // 0x1808e20ea: mov rcx, r14
    rcx = v3900;

    // 0x1808e20ed: shr rcx, 0x3c
    rcx = t8;

    // 0x1808e20f1: mov r11, r14
    r11 = v3900;

    // 0x1808e20f4: shr r11, 0x20
    r11 = t9;

    // 0x1808e20f8: shr r11, cl
    r11 = t10;

    // 0x1808e20fb: xor rdi, r9
    rdi = t11;

    // 0x1808e20fe: imul rdi, rsi
    rdi = t12;

    // 0x1808e2102: xor r11, r14
    r11 = t13;

    // 0x1808e2105: imul r11, rbx
    r11 = t14;

    // 0x1808e2113: mov rbx, r8
    rbx = v3849;

    // 0x1808e2116: xor rbx, r9
    rbx = t15;

    // 0x1808e2119: imul rbx, r9
    rbx = t16;

    // 0x1808e211d: mov rcx, rbx
    rcx = v3962;

    // 0x1808e2120: shr rcx, 0x3c
    rcx = t17;

    // 0x1808e2124: mov rsi, rbx
    rsi = v3962;

    // 0x1808e2127: shr rsi, 0x20
    rsi = t18;

    // 0x1808e212b: shr rsi, cl
    rsi = t19;

    // 0x1808e212e: xor rsi, rbx
    rsi = t20;

    // 0x1808e2131: imul rsi, r9
    rsi = t21;

    // 0x1808e2135: xor rsi, r11
    rsi = t22;

    // 0x1808e2142: mov rbx, r8
    rbx = v3849;

    // 0x1808e2145: xor rbx, r9
    rbx = t23;

    // 0x1808e2148: imul rbx, r9
    rbx = t24;

    // 0x1808e214c: mov rcx, rbx
    rcx = v4020;

    // 0x1808e214f: shr rcx, 0x3c
    rcx = t25;

    // 0x1808e2153: mov r14, rbx
    r14 = v4020;

    // 0x1808e2156: shr r14, 0x20
    r14 = t26;

    // 0x1808e215a: shr r14, cl
    r14 = t27;

    // 0x1808e2167: xor rcx, rsi
    rcx = t28;

    // 0x1808e216a: xor r14, rbx
    r14 = t29;

    // 0x1808e216d: imul r14, r9
    r14 = t30;

    // 0x1808e2171: xor r14, r11
    r14 = t31;

    // 0x1808e217e: xor rbx, r14
    rbx = t32;

    // 0x1808e2181: xor rdi, r11
    rdi = t33;

    // 0x1808e2195: add r9, rdi
    r9 = t34;

    // 0x1808e219a: or rbx, rcx
    rbx = t35;

    // 0x1808e219d: sete sil
    rsi = t36;

    // 0x1808e21ab: mov r14, r8
    r14 = v3849;

    // 0x1808e21ae: xor r14, rbx
    r14 = t37;

    // 0x1808e21b1: imul r14, rbx
    r14 = t38;

    // 0x1808e21b5: mov rcx, r14
    rcx = v4140;

    // 0x1808e21b8: shr rcx, 0x3c
    rcx = t39;

    // 0x1808e21bc: mov r15, r14
    r15 = v4140;

    // 0x1808e21bf: shr r15, 0x20
    r15 = t40;

    // 0x1808e21c3: shr r15, cl
    r15 = t41;

    // 0x1808e21c6: xor r15, r14
    r15 = t42;

    // 0x1808e21c9: imul r15, rbx
    r15 = t43;

    // 0x1808e21cd: xor r15, r11
    r15 = t44;

    // 0x1808e21e2: sete al
    rax = t45;

    // 0x1808e21e5: and eax, esi
    rax = t46;

    // 0x1808e21f8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3071;

    // 0x1808e21fc: mov r14, rdx
    r14 = v4222;

    // 0x1808e21ff: xor r14, rsi
    r14 = t47;

    // 0x1808e2202: imul r14, rsi
    r14 = t48;

    // 0x1808e2206: mov rcx, r14
    rcx = v4233;

    // 0x1808e2209: shr rcx, 0x3c
    rcx = t49;

    // 0x1808e220d: mov rbx, r14
    rbx = v4233;

    // 0x1808e2210: shr rbx, 0x20
    rbx = t50;

    // 0x1808e2214: shr rbx, cl
    rbx = t51;

    // 0x1808e2228: mov r12, rdx
    r12 = v4222;

    // 0x1808e222b: xor r12, r15
    r12 = t52;

    // 0x1808e222e: imul r12, r15
    r12 = t53;

    // 0x1808e2232: mov rcx, r12
    rcx = v4284;

    // 0x1808e2235: shr rcx, 0x3c
    rcx = t54;

    // 0x1808e2239: mov r11, r12
    r11 = v4284;

    // 0x1808e223c: shr r11, 0x20
    r11 = t55;

    // 0x1808e2240: shr r11, cl
    r11 = t56;

    // 0x1808e2243: xor rbx, r14
    rbx = t57;

    // 0x1808e2246: imul rbx, rsi
    rbx = t58;

    // 0x1808e224a: xor r11, r12
    r11 = t59;

    // 0x1808e224d: imul r11, r15
    r11 = t60;

    // 0x1808e2251: xor rbx, r11
    rbx = t61;

    // 0x1808e225e: xor rsi, rbx
    rsi = t62;

    // 0x1808e226b: mov r14, rdx
    r14 = v4222;

    // 0x1808e226e: xor r14, rbx
    r14 = t63;

    // 0x1808e2271: imul r14, rbx
    r14 = t64;

    // 0x1808e2275: mov rcx, r14
    rcx = v4362;

    // 0x1808e2278: shr rcx, 0x3c
    rcx = t65;

    // 0x1808e227c: mov r15, r14
    r15 = v4362;

    // 0x1808e227f: shr r15, 0x20
    r15 = t66;

    // 0x1808e2283: shr r15, cl
    r15 = t67;

    // 0x1808e2286: xor r15, r14
    r15 = t68;

    // 0x1808e2289: imul r15, rbx
    r15 = t69;

    // 0x1808e228d: xor r15, r11
    r15 = t70;

    // 0x1808e229a: xor r14, r15
    r14 = t71;

    // 0x1808e22a7: mov r15, rdx
    r15 = v4222;

    // 0x1808e22aa: xor r15, rbx
    r15 = t72;

    // 0x1808e22ad: imul r15, rbx
    r15 = t73;

    // 0x1808e22b1: mov rcx, r15
    rcx = v4429;

    // 0x1808e22b4: shr rcx, 0x3c
    rcx = t74;

    // 0x1808e22b8: mov r12, r15
    r12 = v4429;

    // 0x1808e22bb: shr r12, 0x20
    r12 = t75;

    // 0x1808e22bf: shr r12, cl
    r12 = t76;

    // 0x1808e22c2: or r14, rsi
    r14 = t77;

    // 0x1808e22c5: xor r12, r15
    r12 = t78;

    // 0x1808e22c8: imul r12, rbx
    r12 = t79;

    // 0x1808e22cc: xor r12, r11
    r12 = t80;

    // 0x1808e22d9: xor rcx, r12
    rcx = t81;

    // 0x1808e22dc: imul r9, rax
    r9 = t82;

    // 0x1808e22f6: sub rbx, r9
    rbx = t83;

    // 0x1808e22fd: or rcx, r14
    rcx = t84;

    // 0x1808e2305: sete al
    rax = t85;

    // 0x1808e230a: mov rdi, rax
    rdi = v4543;

    // 0x1808e231b: xor rdx, rax
    rdx = t86;

    // 0x1808e231e: imul rdx, rax
    rdx = t87;

    // 0x1808e2322: mov rcx, rdx
    rcx = v4572;

    // 0x1808e2325: shr rcx, 0x3c
    rcx = t88;

    // 0x1808e2329: mov r14, rdx
    r14 = v4572;

    // 0x1808e232c: shr r14, 0x20
    r14 = t89;

    // 0x1808e2330: shr r14, cl
    r14 = t90;

    // 0x1808e2333: xor r14, rdx
    r14 = t91;

    // 0x1808e2336: imul r14, rax
    r14 = t92;

    // 0x1808e233a: xor r14, r11
    r14 = t93;

    // 0x1808e233d: add rbx, r9
    rbx = v4492;

    // 0x1808e2340: sub r14, rbx
    r14 = t94;

    // 0x1808e234d: add rax, r14
    rax = t95;

    // 0x1808e2354: mov r9, rax
    r9 = v4645;

    // 0x1808e2361: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3032;

    // 0x1808e2365: mov rsi, rdi
    rsi = v4653;

    // 0x1808e2368: xor rsi, rax
    rsi = t96;

    // 0x1808e236b: imul rsi, rax
    rsi = t97;

    // 0x1808e236f: mov rcx, rsi
    rcx = v4664;

    // 0x1808e2372: shr rcx, 0x3c
    rcx = t98;

    // 0x1808e2376: mov r11, rsi
    r11 = v4664;

    // 0x1808e2379: shr r11, 0x20
    r11 = t99;

    // 0x1808e237d: shr r11, cl
    r11 = t100;

    // 0x1808e2380: add r9, rbx
    r9 = v4619;

    // 0x1808e2383: xor r11, rsi
    r11 = t101;

    // 0x1808e2386: imul r11, rax
    r11 = t102;

    // 0x1808e2394: mov rsi, rdi
    rsi = v4653;

    // 0x1808e2397: xor rsi, rax
    rsi = t103;

    // 0x1808e239a: imul rsi, rax
    rsi = t104;

    // 0x1808e239e: mov rcx, rsi
    rcx = v4723;

    // 0x1808e23a1: shr rcx, 0x3c
    rcx = t105;

    // 0x1808e23a5: mov rbx, rsi
    rbx = v4723;

    // 0x1808e23a8: shr rbx, 0x20
    rbx = t106;

    // 0x1808e23ac: shr rbx, cl
    rbx = t107;

    // 0x1808e23af: xor rbx, rsi
    rbx = t108;

    // 0x1808e23b2: imul rbx, rax
    rbx = t109;

    // 0x1808e23b6: xor rbx, r11
    rbx = t110;

    // 0x1808e23c3: xor rax, rbx
    rax = t111;

    // 0x1808e23d0: mov r14, rdi
    r14 = v4653;

    // 0x1808e23d3: xor r14, rbx
    r14 = t112;

    // 0x1808e23d6: imul r14, rbx
    r14 = t113;

    // 0x1808e23da: mov rcx, r14
    rcx = v4790;

    // 0x1808e23dd: shr rcx, 0x3c
    rcx = t114;

    // 0x1808e23e1: mov rsi, r14
    rsi = v4790;

    // 0x1808e23e4: shr rsi, 0x20
    rsi = t115;

    // 0x1808e23e8: shr rsi, cl
    rsi = t116;

    // 0x1808e23eb: xor rsi, r14
    rsi = t117;

    // 0x1808e23ee: imul rsi, rbx
    rsi = t118;

    // 0x1808e23f2: xor rsi, r11
    rsi = t119;

    // 0x1808e23ff: mov r14, rdi
    r14 = v4653;

    // 0x1808e2402: mov r12, rdi
    r12 = v4653;

    // 0x1808e2405: xor r14, rbx
    r14 = t120;

    // 0x1808e2408: imul r14, rbx
    r14 = t121;

    // 0x1808e240c: mov rcx, r14
    rcx = v4850;

    // 0x1808e240f: shr rcx, 0x3c
    rcx = t122;

    // 0x1808e2413: mov r15, r14
    r15 = v4850;

    // 0x1808e2416: shr r15, 0x20
    r15 = t123;

    // 0x1808e241a: shr r15, cl
    r15 = t124;

    // 0x1808e2427: xor rcx, rsi
    rcx = t125;

    // 0x1808e242a: or rcx, rax
    rcx = t126;

    // 0x1808e242d: xor r15, r14
    r15 = t127;

    // 0x1808e2430: imul r15, rbx
    r15 = t128;

    // 0x1808e2434: xor r15, r11
    r15 = t129;

    // 0x1808e2441: xor rsi, r15
    rsi = t130;

    // 0x1808e2447: mov rdi, qword ptr [rbp - 8]
    rdi = v2835;

    // 0x1808e2458: mov r14, r9
    r14 = v4693;

    // 0x1808e2462: sub rax, r9
    rax = t131;

    // 0x1808e2473: or rsi, rcx
    rsi = t132;

    // 0x1808e2480: mov rcx, qword ptr [rcx + r10]
    rcx = v3630;

    // 0x1808e2488: sete bl
    rbx = t133;

    // 0x1808e249b: mov r10, r12
    r10 = v4841;

    // 0x1808e249e: xor r10, rsi
    r10 = t134;

    // 0x1808e24a1: imul r10, rsi
    r10 = t135;

    // 0x1808e24a5: mov rcx, r10
    rcx = v5033;

    // 0x1808e24a8: shr rcx, 0x3c
    rcx = t136;

    // 0x1808e24ac: mov rbx, r10
    rbx = v5033;

    // 0x1808e24af: shr rbx, 0x20
    rbx = t137;

    // 0x1808e24b3: shr rbx, cl
    rbx = t138;

    // 0x1808e24b6: xor rbx, r10
    rbx = t139;

    // 0x1808e24b9: imul rbx, rsi
    rbx = t140;

    // 0x1808e24bd: xor rbx, r11
    rbx = t141;

    // 0x1808e24c0: sub rbx, r14
    rbx = t142;

    // 0x1808e24c3: sub rbx, rax
    rbx = v5080;

    // 0x1808e24d0: add r10, rbx
    r10 = t143;

    // 0x1808e24e6: mov rdx, r13
    rdx = v3742;

    // 0x1808e24f6: mov r14, r8
    r14 = v3849;

    // 0x1808e24f9: xor r14, rsi
    r14 = t144;

    // 0x1808e24fc: imul r14, rsi
    r14 = t145;

    // 0x1808e2500: mov rcx, r14
    rcx = v5142;

    // 0x1808e2503: shr rcx, 0x3c
    rcx = t146;

    // 0x1808e2507: mov r11, r14
    r11 = v5142;

    // 0x1808e250a: shr r11, 0x20
    r11 = t147;

    // 0x1808e250e: shr r11, cl
    r11 = t148;

    // 0x1808e2511: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3721;

    // 0x1808e2515: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3753;

    // 0x1808e2519: mov r9, qword ptr [rbp - 0x18]
    r9 = v3809;

    // 0x1808e2521: xor r11, r14
    r11 = t149;

    // 0x1808e2524: imul r11, rsi
    r11 = t150;

    // 0x1808e2532: mov r14, r8
    r14 = v3849;

    // 0x1808e2535: xor r14, rsi
    r14 = t151;

    // 0x1808e2538: imul r14, rsi
    r14 = t152;

    // 0x1808e253c: mov rcx, r14
    rcx = v5210;

    // 0x1808e253f: shr rcx, 0x3c
    rcx = t153;

    // 0x1808e2543: mov rdi, r14
    rdi = v5210;

    // 0x1808e2546: shr rdi, 0x20
    rdi = t154;

    // 0x1808e254a: shr rdi, cl
    rdi = t155;

    // 0x1808e254d: xor rdi, r14
    rdi = t156;

    // 0x1808e2550: imul rdi, rsi
    rdi = t157;

    // 0x1808e2554: xor r11, rdi
    r11 = t158;

    // 0x1808e2561: xor rsi, r11
    rsi = t159;

    // 0x1808e256e: mov r15, r8
    r15 = v3849;

    // 0x1808e2571: xor r15, r14
    r15 = t160;

    // 0x1808e2574: imul r15, r14
    r15 = t161;

    // 0x1808e2578: mov rcx, r15
    rcx = v5277;

    // 0x1808e257b: shr rcx, 0x3c
    rcx = t162;

    // 0x1808e257f: mov r11, r15
    r11 = v5277;

    // 0x1808e2582: shr r11, 0x20
    r11 = t163;

    // 0x1808e2586: shr r11, cl
    r11 = t164;

    // 0x1808e2589: xor r11, r15
    r11 = t165;

    // 0x1808e258c: imul r11, r14
    r11 = t166;

    // 0x1808e2590: xor r11, rdi
    r11 = t167;

    // 0x1808e259d: mov r15, r8
    r15 = v3849;

    // 0x1808e25a7: xor r15, r14
    r15 = t168;

    // 0x1808e25aa: imul r15, r14
    r15 = t169;

    // 0x1808e25ae: mov rcx, r15
    rcx = v5346;

    // 0x1808e25b1: shr rcx, 0x3c
    rcx = t170;

    // 0x1808e25b5: mov r12, r15
    r12 = v5346;

    // 0x1808e25b8: shr r12, 0x20
    r12 = t171;

    // 0x1808e25bc: shr r12, cl
    r12 = t172;

    // 0x1808e25c9: xor rcx, r11
    rcx = t173;

    // 0x1808e25cc: or rcx, rsi
    rcx = t174;

    // 0x1808e25cf: xor r12, r15
    r12 = t175;

    // 0x1808e25d2: imul r12, r14
    r12 = t176;

    // 0x1808e25d6: xor r12, rdi
    r12 = t177;

    // 0x1808e25e3: xor r11, r12
    r11 = t178;

    // 0x1808e25f2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4693;

    // 0x1808e25f9: add r13, r12
    r13 = v5431;

    // 0x1808e2606: sub rsi, r13
    rsi = t179;

    // 0x1808e260d: or r11, rcx
    r11 = t180;

    // 0x1808e2616: sete r9b
    r9 = t181;

    // 0x1808e2627: xor r8, r11
    r8 = t182;

    // 0x1808e262a: imul r8, r11
    r8 = t183;

    // 0x1808e262e: mov rcx, r8
    rcx = v5482;

    // 0x1808e2631: shr rcx, 0x3c
    rcx = t184;

    // 0x1808e2635: mov r15, r8
    r15 = v5482;

    // 0x1808e2638: shr r15, 0x20
    r15 = t185;

    // 0x1808e263c: shr r15, cl
    r15 = t186;

    // 0x1808e263f: xor r15, r8
    r15 = t187;

    // 0x1808e2642: imul r15, r11
    r15 = t188;

    // 0x1808e2646: xor r15, rdi
    r15 = t189;

    // 0x1808e2649: sub r15, r12
    r15 = t190;

    // 0x1808e264c: sub r15, rax
    r15 = v5529;

    // 0x1808e264f: sub r15, r10
    r15 = v5537;

    // 0x1808e2652: sub r15, rsi
    r15 = v5545;

    // 0x1808e265f: add rax, r15
    rax = t191;

    // 0x1808e2662: add r13, qword ptr [rbp - 0x98]
    r13 = t192;

    // 0x1808e2669: add r13, rsi
    r13 = v5571;

    // 0x1808e2676: add rcx, r13
    rcx = t193;

    // 0x1808e267d: add rcx, rax
    rcx = v5589;

    // 0x1808e2691: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3032;

    // 0x1808e2695: sub rsi, rcx
    rsi = t194;

    // 0x1808e26a2: add rax, rsi
    rax = t195;

    // 0x1808e26a7: mov rsi, rdx
    rsi = v5127;

    // 0x1808e26bb: or r12, qword ptr [rbp - 0x38]
    r12 = v2888;

    // 0x1808e26bf: or r9, r14
    r9 = v5427;

    // 0x1808e26d3: mov rcx, r12
    rcx = v5675;

    // 0x1808e26d6: or rcx, qword ptr [rbp - 0x10]
    rcx = v5710;

    // 0x1808e26da: or rcx, qword ptr [rbp - 8]
    rcx = v5712;

    // 0x1808e26de: or rcx, r9
    rcx = v5719;

    // 0x1808e26e1: or rcx, qword ptr [rbp - 0x40]
    rcx = v5726;

    // 0x1808e26e9: imul rax, rcx
    rax = v5641;

    // 0x1808e26ed: add rdx, rax
    rdx = t196;

    // 0x1808e2708: mov r8, qword ptr [rbp - 0x60]
    r8 = v4989;

    // 0x1808e270c: mov eax, r8d
    rax = t197;

    // 0x1808e270f: and eax, 0x18d4dcb
    rax = t198;

    // 0x1808e2714: add eax, eax
    rax = t199;

    // 0x1808e271b: lea edi, [r8 + rcx]
    rdi = t200;

    // 0x1808e2725: and edi, r13d
    rdi = t201;

    // 0x1808e2728: neg eax
    rax = t202;

    // 0x1808e272a: lea r10d, [r8 + rax]
    r10 = t203;

    // 0x1808e272e: add r10d, 0x58d4dcb
    r10 = t204;

    // 0x1808e2735: and r10d, r13d
    r10 = t205;

    // 0x1808e2738: mov rsi, r8
    rsi = v5791;

    // 0x1808e273b: shr rsi, 0x1b
    rsi = t206;

    // 0x1808e273f: mov rdx, r8
    rdx = v5791;

    // 0x1808e2742: mov rax, r8
    rax = v5791;

    // 0x1808e2745: shr rdx, 0x1a
    rdx = t207;

    // 0x1808e2749: and edx, 0x3bf5547
    rdx = t208;

    // 0x1808e2753: setb bl
    rbx = t209;

    // 0x1808e275c: seta r9b
    r9 = t210;

    // 0x1808e2760: add esi, ebx
    rsi = t211;

    // 0x1808e2768: lea ecx, [rsi + r15]
    rcx = t212;

    // 0x1808e276c: mov edi, ecx
    rdi = t212;

    // 0x1808e276e: sub ecx, edx
    rcx = t213;

    // 0x1808e2770: sub ecx, r9d
    rcx = t214;

    // 0x1808e2773: mov r8d, ecx
    r8 = t214;

    // 0x1808e2776: shl rcx, 0x1b
    rcx = t215;

    // 0x1808e277a: or r10, rcx
    r10 = t216;

    // 0x1808e277d: and edi, r13d
    rdi = t217;

    // 0x1808e2780: and r8d, r13d
    r8 = t218;

    // 0x1808e2783: mov rcx, rax
    rcx = v5868;

    // 0x1808e2786: mov r14, rax
    r14 = v5868;

    // 0x1808e2789: shr r14, 0x36
    r14 = t219;

    // 0x1808e278d: shr rcx, 0x35
    rcx = t220;

    // 0x1808e2791: and ecx, 0x310
    rcx = t221;

    // 0x1808e279f: sete al
    rax = t222;

    // 0x1808e27a2: and eax, ebx
    rax = t223;

    // 0x1808e27a9: setb sil
    rsi = t224;

    // 0x1808e27ad: or esi, eax
    rsi = t225;

    // 0x1808e27b4: seta al
    rax = t226;

    // 0x1808e27c1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3828;

    // 0x1808e27c5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3721;

    // 0x1808e27cd: add edx, r9d
    rdx = t227;

    // 0x1808e27d0: neg edx
    rdx = t228;

    // 0x1808e27da: sete dil
    rdi = t229;

    // 0x1808e27de: and edi, r9d
    rdi = t230;

    // 0x1808e27e1: or edi, eax
    rdi = t231;

    // 0x1808e27e3: or edi, ecx
    rdi = t232;

    // 0x1808e27e5: add esi, r14d
    rsi = t233;

    // 0x1808e27e8: sub esi, edi
    rsi = t234;

    // 0x1808e27ea: add esi, 0x188
    rsi = t235;

    // 0x1808e27f0: shl rsi, 0x36
    rsi = t236;

    // 0x1808e27fe: and r10, rax
    r10 = t237;

    // 0x1808e2801: or r10, rsi
    r10 = t238;

    // 0x1808e2804: mov rax, qword ptr [rbp - 0x10]
    rax = v4956;

    // 0x1808e2808: or rax, qword ptr [rbp - 8]
    rax = v5004;

    // 0x1808e282e: lea r14, [rdi + r10]
    r14 = t239;

    // 0x1808e2832: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4500;

    // 0x1808e283a: mov r9, qword ptr [rbp - 0x18]
    r9 = v5682;

    // 0x1808e283e: mov rdx, r9
    rdx = v6261;

    // 0x1808e2841: or rdx, rax
    rdx = v6204;

    // 0x1808e2844: mov r8, qword ptr [rbp - 0x40]
    r8 = v4543;

    // 0x1808e2848: or rdx, r8
    rdx = v6272;

    // 0x1808e284f: mov r11, qword ptr [rbp - 0x48]
    r11 = v3071;

    // 0x1808e2853: lea rax, [rdi + r11]
    rax = t240;

    // 0x1808e2857: sub rax, r14
    rax = v6294;

    // 0x1808e285e: add r14, rcx
    r14 = v6234;

    // 0x1808e2861: add r14, rax
    r14 = v6308;

    // 0x1808e2882: xor rax, qword ptr [rbp - 0x88]
    rax = t241;

    // 0x1808e2889: mov ecx, r11d
    rcx = t242;

    // 0x1808e288c: and ecx, r13d
    rcx = t243;

    // 0x1808e288f: lea r15d, [r11 + 0x15f0]
    r15 = t244;

    // 0x1808e2896: and r15d, r13d
    r15 = t245;

    // 0x1808e2899: mov rdx, r11
    rdx = v6292;

    // 0x1808e289c: shr rdx, 0x1b
    rdx = t246;

    // 0x1808e28a0: mov ebx, edx
    rbx = t247;

    // 0x1808e28a2: and ebx, r13d
    rbx = t248;

    // 0x1808e28a8: adc edx, 0
    rdx = t249;

    // 0x1808e28ab: mov ecx, edx
    rcx = t249;

    // 0x1808e28ad: shl rdx, 0x1b
    rdx = t250;

    // 0x1808e28b1: or r15, rdx
    r15 = t251;

    // 0x1808e28b4: and ecx, r13d
    rcx = t252;

    // 0x1808e28b7: mov rdx, r11
    rdx = v6292;

    // 0x1808e28ba: shr rdx, 0x36
    rdx = t253;

    // 0x1808e28c0: adc dx, 0
    rdx = t254;

    // 0x1808e28c4: movzx ecx, dx
    rcx = t255;

    // 0x1808e28c7: shl rcx, 0x36
    rcx = t256;

    // 0x1808e28d5: and r15, rdx
    r15 = t257;

    // 0x1808e28d8: or r15, rcx
    r15 = t258;

    // 0x1808e28db: mov rcx, r15
    rcx = v6478;

    // 0x1808e28de: sub rcx, rax
    rcx = t259;

    // 0x1808e28e5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3084;

    // 0x1808e28ec: sub rsi, rax
    rsi = t260;

    // 0x1808e28ef: add rax, rcx
    rax = v6343;

    // 0x1808e28f2: sub rsi, rcx
    rsi = v6501;

    // 0x1808e28fa: add rsi, rax
    rsi = v6509;

    // 0x1808e28fd: or r12, r8
    r12 = v5675;

    // 0x1808e2900: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3097;

    // 0x1808e2904: sub rcx, r10
    rcx = t261;

    // 0x1808e2907: imul r12, rcx
    r12 = v6546;

    // 0x1808e290b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3179;

    // 0x1808e2912: sub rdx, r10
    rdx = t262;

    // 0x1808e2915: lea rax, [r12 + r10]
    rax = t263;

    // 0x1808e2919: sub rdx, r12
    rdx = t264;

    // 0x1808e291c: sub rcx, r12
    rcx = t265;

    // 0x1808e2924: add rax, rdx
    rax = v6568;

    // 0x1808e2927: sub rcx, rdx
    rcx = v6578;

    // 0x1808e292e: add rcx, rax
    rcx = v6590;

    // 0x1808e2935: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3045;

    // 0x1808e293c: mov ecx, edx
    rcx = t266;

    // 0x1808e293e: and ecx, 0x3fe0000
    rcx = t267;

    // 0x1808e2944: mov eax, edx
    rax = t268;

    // 0x1808e2946: mov ebx, edx
    rbx = t269;

    // 0x1808e2948: shr rdx, 0x1a
    rdx = t270;

    // 0x1808e294c: shl edx, 9
    rdx = t271;

    // 0x1808e294f: shr ecx, 0x11
    rcx = t272;

    // 0x1808e2952: or ecx, edx
    rcx = t273;

    // 0x1808e2954: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3849;

    // 0x1808e295b: add r12, rdi
    r12 = t274;

    // 0x1808e295e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4202;

    // 0x1808e2965: mov r8, r11
    r8 = v6689;

    // 0x1808e2968: imul r8, r12
    r8 = t275;

    // 0x1808e296c: and eax, 0x1fff
    rax = t276;

    // 0x1808e2971: shl eax, 9
    rax = t277;

    // 0x1808e2974: shl ebx, 9
    rbx = t278;

    // 0x1808e2977: and ebx, 0x3c00000
    rbx = t279;

    // 0x1808e297d: or ebx, eax
    rbx = t280;

    // 0x1808e297f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3112;

    // 0x1808e2986: mov r9, rdx
    r9 = v6737;

    // 0x1808e2989: shr r9, 0x1b
    r9 = t281;

    // 0x1808e298d: mov r10d, ebx
    r10 = t280;

    // 0x1808e2990: shr r10d, 1
    r10 = t282;

    // 0x1808e2995: adc ecx, 0
    rcx = t283;

    // 0x1808e2998: mov eax, ecx
    rax = t283;

    // 0x1808e299a: shl eax, 0x19
    rax = t284;

    // 0x1808e299d: or eax, r10d
    rax = t285;

    // 0x1808e29a0: mov ebx, eax
    rbx = t285;

    // 0x1808e29a2: lea r10d, [rax + r9]
    r10 = t286;

    // 0x1808e29a6: and eax, r9d
    rax = t287;

    // 0x1808e29a9: mov r9d, r10d
    r9 = t286;

    // 0x1808e29ac: sub r10d, eax
    r10 = t288;

    // 0x1808e29af: and r9d, r13d
    r9 = t289;

    // 0x1808e29b2: and r13d, r10d
    r13 = t290;

    // 0x1808e29b5: shl r10, 0x1b
    r10 = t291;

    // 0x1808e29b9: mov eax, edx
    rax = t292;

    // 0x1808e29bb: and eax, 0x7ffffff
    rax = t293;

    // 0x1808e29c0: or rax, r10
    rax = t294;

    // 0x1808e29c3: and ebx, 0x7ffff00
    rbx = t295;

    // 0x1808e29c9: shr rdx, 0x36
    rdx = t296;

    // 0x1808e29cd: shr ecx, 2
    rcx = t297;

    // 0x1808e29d0: mov r10d, ecx
    r10 = t297;

    // 0x1808e29d3: and r10d, edx
    r10 = t298;

    // 0x1808e29d9: adc r10w, 0
    r10 = t299;

    // 0x1808e29e1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x1808e29e8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5601;

    // 0x1808e29ef: mov r13, qword ptr [rbp - 0x38]
    r13 = v5755;

    // 0x1808e2a02: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6610;

    // 0x1808e2a0d: adc cx, dx
    rcx = t300;

    // 0x1808e2a10: sub ecx, r10d
    rcx = t301;

    // 0x1808e2a1d: and rax, rdx
    rax = t302;

    // 0x1808e2a20: shl rcx, 0x36
    rcx = t303;

    // 0x1808e2a24: add rax, rcx
    rax = t304;

    // 0x1808e2a27: sub rdi, r8
    rdi = t305;

    // 0x1808e2a2a: add rdi, rax
    rdi = t306;

    // 0x1808e2a2d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4500;

    // 0x1808e2a35: mov rax, r12
    rax = v6681;

    // 0x1808e2a38: sub rax, r8
    rax = t307;

    // 0x1808e2a3b: sub rax, rdi
    rax = v7043;

    // 0x1808e2a43: add r8, qword ptr [rbp - 0x30]
    r8 = t308;

    // 0x1808e2a47: add r8, rdi
    r8 = v7063;

    // 0x1808e2a4a: add r8, rax
    r8 = v7071;

    // 0x1808e2a54: mov rax, qword ptr [rbp - 0x70]
    rax = v3125;

    // 0x1808e2a58: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3071;

    // 0x1808e2a5c: sub rax, rdx
    rax = t309;

    // 0x1808e2a5f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5733;

    // 0x1808e2a63: imul rax, rcx
    rax = v7102;

    // 0x1808e2a67: add rax, rdx
    rax = t310;

    // 0x1808e2a71: mov rax, qword ptr [rbp - 0x88]
    rax = v3140;

    // 0x1808e2a78: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4989;

    // 0x1808e2a7c: sub rax, rdx
    rax = t311;

    // 0x1808e2a7f: imul rax, rcx
    rax = v7139;

    // 0x1808e2a83: add rax, rdx
    rax = t312;

    // 0x1808e2a8d: mov rax, qword ptr [rbp - 0xf0]
    rax = v3153;

    // 0x1808e2a94: sub rax, r15
    rax = t313;

    // 0x1808e2a97: imul rax, rcx
    rax = v7172;

    // 0x1808e2a9b: add rax, r15
    rax = t314;

    // 0x1808e2aa5: mov rax, qword ptr [rbp - 0xf8]
    rax = v2992;

    // 0x1808e2aac: imul rax, rcx
    rax = v7203;

    // 0x1808e2ab0: mov rdx, rcx
    rdx = v7110;

    // 0x1808e2abe: mov eax, dword ptr [rbp - 0x90]
    rax = t315;

    // 0x1808e2ac4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3166;

    // 0x1808e2ac8: sub rcx, rax
    rcx = t316;

    // 0x1808e2acb: imul rcx, rdx
    rcx = v7235;

    // 0x1808e2acf: add rcx, rax
    rcx = t317;

    // 0x1808e2aea: add rax, qword ptr [rbp - 0xd0]
    rax = t318;

    // 0x1808e2b02: imul rax, r11
    rax = t319;

    // 0x1808e2b10: imul rdx, r11
    rdx = t320;

    // 0x1808e2b1e: add rcx, rdx
    rcx = t321;

    // 0x1808e2b25: sub rdx, rcx
    rdx = v7303;

    // 0x1808e2b32: add rsi, rdx
    rsi = t322;

    // 0x1808e2b3a: sub rdx, rsi
    rdx = v7321;

    // 0x1808e2b47: add rdi, rdx
    rdi = t323;

    // 0x1808e2b4f: sub rdx, rdi
    rdx = v7343;

    // 0x1808e2b5c: add r8, rdx
    r8 = t324;

    // 0x1808e2b64: add rax, qword ptr [rbp - 0x78]
    rax = t325;

    // 0x1808e2b68: add rax, rcx
    rax = v7387;

    // 0x1808e2b6b: add rax, rsi
    rax = v7395;

    // 0x1808e2b6e: add rax, rdi
    rax = v7403;

    // 0x1808e2b71: add rax, r8
    rax = v7411;

    // 0x1808e2b7e: add rcx, rax
    rcx = t326;

    // 0x1808e2b81: add rcx, rbx
    rcx = t327;

    // 0x1808e2b84: mov r12, r9
    r12 = v6915;

    // 0x1808e2b8e: pop rbp
    rbp = v2057;

    // 0x1803c40d8: mov rsp, r12
    rsp = v7445;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6930;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6316;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6529;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6965;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7079;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7116;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7151;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7184;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7211;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7247;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180014911: mov rdi, rdx
    rdi = v7489;

    // 0x180014914: mov rsi, rcx
    rsi = v7487;

    // 0x180014921: imul rdx, rax
    rdx = t328;

    // 0x180014925: mov r14, rdx
    r14 = v7613;

    // 0x180014928: shr r14, 0x20
    r14 = t329;

    // 0x18001492c: mov rcx, rdx
    rcx = v7613;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t330;

    // 0x180014933: shr r14, cl
    r14 = t331;

    // 0x180014936: xor r14, rdx
    r14 = t332;

    // 0x180014939: imul r14, rax
    r14 = t333;

    // 0x18001493d: xor r14, rdi
    r14 = t334;

    // 0x18001494a: imul rax, r14
    rax = t335;

    // 0x180014958: xor rdx, rdi
    rdx = t336;

    // 0x18001495b: xor rdx, rax
    rdx = t337;

    // 0x180014968: imul rax, r14
    rax = t338;

    // 0x180014973: sub r8, rax
    r8 = t339;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v7698;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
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
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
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
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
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
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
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
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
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
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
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
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e7819: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180900385: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180900393: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1809003a8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1808e1ceb: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808e1d1f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd86d6fa6a38b681e;

    // 0x1808e1d28: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2835;

    // 0x1808e1d38: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xef37e48ab6e1e610;

    // 0x1808e1d3e: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1808e1d4b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xef37e48ab6e1e60f;

    // 0x1808e1d56: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2888;

    // 0x1808e1da1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x1808e1db0: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x1e;
    *(uint8_t*)0x7fff001fed3e = 0xb6;
    *(uint8_t*)0x7fff001fed3d = 0x9e;
    *(uint8_t*)0x7fff001fed3c = 0x5d;
    *(uint8_t*)0x7fff001fed3b = 0x54;
    *(uint8_t*)0x7fff001fed3a = 0xa9;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v2992;

    // 0x1808e1dbe: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xca;
    *(uint8_t*)0x7fff001fed9e = 0x39;
    *(uint8_t*)0x7fff001fed9d = 0x8c;
    *(uint8_t*)0x7fff001fed9c = 0x56;
    *(uint8_t*)0x7fff001fed9b = 0x4f;
    *(uint8_t*)0x7fff001fed9a = 0x2a;
    *(uint8_t*)0x7fff001fed99 = 0xa8;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x1808e1dca: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x1808e1dd3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v3045;

    // 0x1808e1ddf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x1808e1de8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t438;
    *(uint8_t*)0x7fff001fedee = t439;
    *(uint8_t*)0x7fff001feded = t440;
    *(uint8_t*)0x7fff001fedec = t441;
    *(uint8_t*)0x7fff001fedeb = t442;
    *(uint8_t*)0x7fff001fedea = t443;
    *(uint8_t*)0x7fff001fede9 = t444;
    *(uint64_t*)0x7fff001fede8 = v3071;

    // 0x1808e1df4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t445;
    *(uint8_t*)0x7fff001feda6 = t446;
    *(uint8_t*)0x7fff001feda5 = t447;
    *(uint8_t*)0x7fff001feda4 = t448;
    *(uint8_t*)0x7fff001feda3 = t449;
    *(uint8_t*)0x7fff001feda2 = t450;
    *(uint8_t*)0x7fff001feda1 = t451;
    *(uint64_t*)0x7fff001feda0 = v3084;

    // 0x1808e1e03: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t452;
    *(uint8_t*)0x7fff001fedde = t453;
    *(uint8_t*)0x7fff001feddd = t454;
    *(uint8_t*)0x7fff001feddc = t455;
    *(uint8_t*)0x7fff001feddb = t456;
    *(uint8_t*)0x7fff001fedda = t457;
    *(uint8_t*)0x7fff001fedd9 = t458;
    *(uint64_t*)0x7fff001fedd8 = v3097;

    // 0x1808e1e17: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t459;
    *(uint8_t*)0x7fff001fed4e = t460;
    *(uint8_t*)0x7fff001fed4d = t461;
    *(uint8_t*)0x7fff001fed4c = t462;
    *(uint8_t*)0x7fff001fed4b = t463;
    *(uint8_t*)0x7fff001fed4a = t464;
    *(uint8_t*)0x7fff001fed49 = t465;
    *(uint64_t*)0x7fff001fed48 = v3112;

    // 0x1808e1e26: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v3125;

    // 0x1808e1e3a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t473;
    *(uint8_t*)0x7fff001fedae = t474;
    *(uint8_t*)0x7fff001fedad = t475;
    *(uint8_t*)0x7fff001fedac = t476;
    *(uint8_t*)0x7fff001fedab = t477;
    *(uint8_t*)0x7fff001fedaa = t478;
    *(uint8_t*)0x7fff001feda9 = t479;
    *(uint64_t*)0x7fff001feda8 = v3140;

    // 0x1808e1e49: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t480;
    *(uint8_t*)0x7fff001fed46 = t481;
    *(uint8_t*)0x7fff001fed45 = t482;
    *(uint8_t*)0x7fff001fed44 = t483;
    *(uint8_t*)0x7fff001fed43 = t484;
    *(uint8_t*)0x7fff001fed42 = t485;
    *(uint8_t*)0x7fff001fed41 = t486;
    *(uint64_t*)0x7fff001fed40 = v3153;

    // 0x1808e1e58: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v3166;

    // 0x1808e1e64: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0xaa;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0xc5;
    *(uint8_t*)0x7fff001fed5a = 0x7;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v3179;

    // 0x1808e1e75: mov qword ptr [rsi + r10], r15
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v3097;

    // 0x1808e1ead: mov qword ptr [r10 + rsi], rcx
    *(uint8_t*)0x7fff001fed37 = t494;
    *(uint8_t*)0x7fff001fed36 = t495;
    *(uint8_t*)0x7fff001fed35 = t496;
    *(uint8_t*)0x7fff001fed34 = t497;
    *(uint8_t*)0x7fff001fed33 = t498;
    *(uint8_t*)0x7fff001fed32 = t499;
    *(uint8_t*)0x7fff001fed31 = t500;
    *(uint64_t*)0x7fff001fed30 = v3110;

    // 0x1808e1ee5: mov qword ptr [r10 + rsi], rax
    *(uint8_t*)0x7fff001fed37 = t480;
    *(uint8_t*)0x7fff001fed36 = t481;
    *(uint8_t*)0x7fff001fed35 = t482;
    *(uint8_t*)0x7fff001fed34 = t483;
    *(uint8_t*)0x7fff001fed33 = t484;
    *(uint8_t*)0x7fff001fed32 = t485;
    *(uint8_t*)0x7fff001fed31 = t486;
    *(uint64_t*)0x7fff001fed30 = v3153;

    // 0x1808e1f1d: mov qword ptr [r10 + rsi], r14
    *(uint64_t*)0x7fff001fed30 = v3138;

    // 0x1808e1f55: mov qword ptr [r10 + rsi], r8
    *(uint8_t*)0x7fff001fed37 = t473;
    *(uint8_t*)0x7fff001fed36 = t474;
    *(uint8_t*)0x7fff001fed35 = t475;
    *(uint8_t*)0x7fff001fed34 = t476;
    *(uint8_t*)0x7fff001fed33 = t477;
    *(uint8_t*)0x7fff001fed32 = t478;
    *(uint8_t*)0x7fff001fed31 = t479;
    *(uint64_t*)0x7fff001fed30 = v3140;

    // 0x1808e1f8d: mov qword ptr [r10 + rsi], r13
    *(uint8_t*)0x7fff001fed37 = t424;
    *(uint8_t*)0x7fff001fed36 = t425;
    *(uint8_t*)0x7fff001fed35 = t426;
    *(uint8_t*)0x7fff001fed34 = t427;
    *(uint8_t*)0x7fff001fed33 = t428;
    *(uint8_t*)0x7fff001fed32 = t429;
    *(uint8_t*)0x7fff001fed31 = t430;
    *(uint64_t*)0x7fff001fed30 = v3032;

    // 0x1808e1fc9: mov qword ptr [r10 + rsi], rax
    *(uint8_t*)0x7fff001fed37 = t501;
    *(uint8_t*)0x7fff001fed36 = t502;
    *(uint8_t*)0x7fff001fed35 = t503;
    *(uint8_t*)0x7fff001fed34 = t504;
    *(uint8_t*)0x7fff001fed33 = t505;
    *(uint8_t*)0x7fff001fed32 = t506;
    *(uint8_t*)0x7fff001fed31 = t507;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x1808e2005: mov qword ptr [r10 + rsi], rax
    *(uint8_t*)0x7fff001fed37 = t508;
    *(uint8_t*)0x7fff001fed36 = t509;
    *(uint8_t*)0x7fff001fed35 = t510;
    *(uint8_t*)0x7fff001fed34 = t511;
    *(uint8_t*)0x7fff001fed33 = t512;
    *(uint8_t*)0x7fff001fed32 = t513;
    *(uint8_t*)0x7fff001fed31 = t514;
    *(uint64_t*)0x7fff001fed30 = v3630;

    // 0x1808e2031: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1808e204e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xe1;
    *(uint8_t*)0x7fff001fede6 = 0x49;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xa2;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0x56;
    *(uint8_t*)0x7fff001fede1 = 0xab;
    *(uint64_t*)0x7fff001fede0 = v3721;

    // 0x1808e206f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3753;

    // 0x1808e209f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3809;

    // 0x1808e20aa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3828;

    // 0x1808e2184: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t515;
    *(uint8_t*)0x7fff001fed66 = t516;
    *(uint8_t*)0x7fff001fed65 = t517;
    *(uint8_t*)0x7fff001fed64 = t518;
    *(uint8_t*)0x7fff001fed63 = t519;
    *(uint8_t*)0x7fff001fed62 = t520;
    *(uint8_t*)0x7fff001fed61 = t521;
    *(uint64_t*)0x7fff001fed60 = v4085;

    // 0x1808e21da: cmp r15, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x1808e21e5: and eax, esi
    *(bytes<0>*)<sym> = t523;

    // 0x1808e21e7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t524;
    *(uint8_t*)0x7fff001fed76 = t525;
    *(uint8_t*)0x7fff001fed75 = t526;
    *(uint8_t*)0x7fff001fed74 = t527;
    *(uint8_t*)0x7fff001fed73 = t528;
    *(uint8_t*)0x7fff001fed72 = t529;
    *(uint8_t*)0x7fff001fed71 = t530;
    *(uint64_t*)0x7fff001fed70 = v4202;

    // 0x1808e2221: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1808e22e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4500;

    // 0x1808e230d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4543;

    // 0x1808e245b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t531;
    *(uint8_t*)0x7fff001fed96 = t532;
    *(uint8_t*)0x7fff001fed95 = t533;
    *(uint8_t*)0x7fff001fed94 = t534;
    *(uint8_t*)0x7fff001fed93 = t535;
    *(uint8_t*)0x7fff001fed92 = t536;
    *(uint8_t*)0x7fff001fed91 = t537;
    *(uint64_t*)0x7fff001fed90 = v4693;

    // 0x1808e2469: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4956;

    // 0x1808e2484: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t542;
    *(uint8_t*)0x7fff001fedd2 = t543;
    *(uint8_t*)0x7fff001fedd1 = t544;
    *(uint64_t*)0x7fff001fedd0 = v4989;

    // 0x1808e248d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5004;

    // 0x1808e24e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbad8fc5895a6e746;

    // 0x1808e251d: mov qword ptr [r9 + rcx], rdi
    *(uint64_t*)0x7fff001fed30 = v5173;

    // 0x1808e25a0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t545;
    *(uint8_t*)0x7fff001fed86 = t546;
    *(uint8_t*)0x7fff001fed85 = t547;
    *(uint8_t*)0x7fff001fed84 = t548;
    *(uint8_t*)0x7fff001fed83 = t549;
    *(uint8_t*)0x7fff001fed82 = t550;
    *(uint8_t*)0x7fff001fed81 = t551;
    *(uint64_t*)0x7fff001fed80 = v3849;

    // 0x1808e2680: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t552;
    *(uint8_t*)0x7fff001fee0e = t553;
    *(uint8_t*)0x7fff001fee0d = t554;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint8_t*)0x7fff001fee0b = t556;
    *(uint8_t*)0x7fff001fee0a = t557;
    *(uint8_t*)0x7fff001fee09 = t558;
    *(uint64_t*)0x7fff001fee08 = v5601;

    // 0x1808e26aa: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x64;
    *(uint8_t*)0x7fff001fed8e = 0xd3;
    *(uint8_t*)0x7fff001fed8d = 0x54;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0xd;
    *(uint8_t*)0x7fff001fed8a = 0x3;
    *(uint8_t*)0x7fff001fed89 = 0xaa;
    *(uint64_t*)0x7fff001fed88 = v5127;

    // 0x1808e26c2: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x1808e26e5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5733;

    // 0x1808e26f0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v5755;

    // 0x1808e270c: mov eax, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x1808e270f: and eax, 0x18d4dcb
    *(bytes<0>*)<sym> = t567;

    // 0x1808e2714: add eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1808e271b: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x1808e2725: and edi, r13d
    *(bytes<0>*)<sym> = t570;

    // 0x1808e2728: neg eax
    *(bytes<0>*)<sym> = t571;

    // 0x1808e272a: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t572;

    // 0x1808e272e: add r10d, 0x58d4dcb
    *(bytes<0>*)<sym> = t573;

    // 0x1808e2735: and r10d, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x1808e2749: and edx, 0x3bf5547
    *(bytes<0>*)<sym> = t575;

    // 0x1808e2751: cmp edi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1808e2759: cmp r10d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1808e2760: add esi, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1808e2768: lea ecx, [rsi + r15]
    *(bytes<0>*)<sym> = t579;

    // 0x1808e276e: sub ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1808e2770: sub ecx, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x1808e277d: and edi, r13d
    *(bytes<0>*)<sym> = t582;

    // 0x1808e2780: and r8d, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x1808e2791: and ecx, 0x310
    *(bytes<0>*)<sym> = t584;

    // 0x1808e2799: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t585;

    // 0x1808e27a2: and eax, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1808e27a6: cmp edi, r15d
    *(bytes<0>*)<sym> = t587;

    // 0x1808e27ad: or esi, eax
    *(bytes<0>*)<sym> = t588;

    // 0x1808e27b1: cmp r8d, edi
    *(bytes<0>*)<sym> = t589;

    // 0x1808e27c9: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x7fff001fed37 = 0xe1;
    *(uint8_t*)0x7fff001fed36 = 0x49;
    *(uint8_t*)0x7fff001fed35 = 0x61;
    *(uint8_t*)0x7fff001fed34 = 0xa2;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0x56;
    *(uint8_t*)0x7fff001fed31 = 0xab;
    *(uint64_t*)0x7fff001fed30 = v6081;

    // 0x1808e27cd: add edx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1808e27d0: neg edx
    *(bytes<0>*)<sym> = t591;

    // 0x1808e27d4: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t592;

    // 0x1808e27de: and edi, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x1808e27e1: or edi, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1808e27e3: or edi, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1808e27e5: add esi, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x1808e27e8: sub esi, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1808e27ea: add esi, 0x188
    *(bytes<0>*)<sym> = t598;

    // 0x1808e280c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6204;

    // 0x1808e282a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v6234;

    // 0x1808e284b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6274;

    // 0x1808e2889: mov ecx, r11d
    *(bytes<0>*)<sym> = t599;

    // 0x1808e288c: and ecx, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x1808e288f: lea r15d, [r11 + 0x15f0]
    *(bytes<0>*)<sym> = t601;

    // 0x1808e2896: and r15d, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x1808e28a0: mov ebx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1808e28a2: and ebx, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x1808e28a5: cmp r15d, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1808e28a8: adc edx, 0
    *(bytes<0>*)<sym> = t606;

    // 0x1808e28b4: and ecx, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x1808e28be: cmp ecx, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x1808e28c4: movzx ecx, dx
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x1808e2931: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t611;
    *(uint8_t*)0x7fff001fedde = t612;
    *(uint8_t*)0x7fff001feddd = t613;
    *(uint8_t*)0x7fff001feddc = t614;
    *(uint8_t*)0x7fff001feddb = t615;
    *(uint8_t*)0x7fff001fedda = t616;
    *(uint8_t*)0x7fff001fedd9 = t617;
    *(uint64_t*)0x7fff001fedd8 = v6610;

    // 0x1808e293c: mov ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1808e293e: and ecx, 0x3fe0000
    *(bytes<0>*)<sym> = t619;

    // 0x1808e2944: mov eax, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1808e2946: mov ebx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1808e294c: shl edx, 9
    *(bytes<0>*)<sym> = t620;

    // 0x1808e294f: shr ecx, 0x11
    *(bytes<0>*)<sym> = t621;

    // 0x1808e2952: or ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1808e296c: and eax, 0x1fff
    *(bytes<0>*)<sym> = t623;

    // 0x1808e2971: shl eax, 9
    *(bytes<0>*)<sym> = t624;

    // 0x1808e2974: shl ebx, 9
    *(bytes<0>*)<sym> = t625;

    // 0x1808e2977: and ebx, 0x3c00000
    *(bytes<0>*)<sym> = t626;

    // 0x1808e297d: or ebx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x1808e2990: shr r10d, 1
    *(bytes<0>*)<sym> = t628;

    // 0x1808e2993: cmp ebx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1808e2995: adc ecx, 0
    *(bytes<0>*)<sym> = t630;

    // 0x1808e299a: shl eax, 0x19
    *(bytes<0>*)<sym> = t631;

    // 0x1808e299d: or eax, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x1808e29a2: lea r10d, [rax + r9]
    *(bytes<0>*)<sym> = t633;

    // 0x1808e29a6: and eax, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x1808e29ac: sub r10d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1808e29af: and r9d, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x1808e29b2: and r13d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x1808e29b9: mov eax, edx
    *(bytes<0>*)<sym> = t638;

    // 0x1808e29bb: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t639;

    // 0x1808e29c3: and ebx, 0x7ffff00
    *(bytes<0>*)<sym> = t640;

    // 0x1808e29cd: shr ecx, 2
    *(bytes<0>*)<sym> = t641;

    // 0x1808e29d3: and r10d, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1808e29d6: cmp r9d, r13d
    *(bytes<0>*)<sym> = t643;

    // 0x1808e29de: cmp r9d, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x1808e29ec: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v6917;

    // 0x1808e29f3: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t652;
    *(uint8_t*)0x7fff001fee4e = t653;
    *(uint8_t*)0x7fff001fee4d = t654;
    *(uint8_t*)0x7fff001fee4c = t655;
    *(uint8_t*)0x7fff001fee4b = t656;
    *(uint8_t*)0x7fff001fee4a = t657;
    *(uint8_t*)0x7fff001fee49 = t658;
    *(uint64_t*)0x7fff001fee48 = v6930;

    // 0x1808e29f7: mov qword ptr [r9 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v6316;

    // 0x1808e29fb: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t659;
    *(uint8_t*)0x7fff001feec6 = t660;
    *(uint8_t*)0x7fff001feec5 = t661;
    *(uint8_t*)0x7fff001feec4 = t662;
    *(uint8_t*)0x7fff001feec3 = t663;
    *(uint8_t*)0x7fff001feec2 = t664;
    *(uint8_t*)0x7fff001feec1 = t665;
    *(uint64_t*)0x7fff001feec0 = v6529;

    // 0x1808e2a06: mov qword ptr [r9 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t666;
    *(uint8_t*)0x7fff001feee6 = t667;
    *(uint8_t*)0x7fff001feee5 = t668;
    *(uint8_t*)0x7fff001feee4 = t669;
    *(uint8_t*)0x7fff001feee3 = t670;
    *(uint8_t*)0x7fff001feee2 = t671;
    *(uint8_t*)0x7fff001feee1 = t672;
    *(uint64_t*)0x7fff001feee0 = v6965;

    // 0x1808e2a10: sub ecx, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x1808e2a4d: mov qword ptr [r9 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t674;
    *(uint8_t*)0x7fff001feefe = t675;
    *(uint8_t*)0x7fff001feefd = t676;
    *(uint8_t*)0x7fff001feefc = t677;
    *(uint8_t*)0x7fff001feefb = t678;
    *(uint8_t*)0x7fff001feefa = t679;
    *(uint8_t*)0x7fff001feef9 = t680;
    *(uint64_t*)0x7fff001feef8 = v7079;

    // 0x1808e2a6a: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t681;
    *(uint8_t*)0x7fff001fef36 = t682;
    *(uint8_t*)0x7fff001fef35 = t683;
    *(uint8_t*)0x7fff001fef34 = t684;
    *(uint8_t*)0x7fff001fef33 = t685;
    *(uint8_t*)0x7fff001fef32 = t686;
    *(uint8_t*)0x7fff001fef31 = t687;
    *(uint64_t*)0x7fff001fef30 = v7116;

    // 0x1808e2a86: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t688;
    *(uint8_t*)0x7fff001fef66 = t689;
    *(uint8_t*)0x7fff001fef65 = t690;
    *(uint8_t*)0x7fff001fef64 = t691;
    *(uint8_t*)0x7fff001fef63 = t692;
    *(uint8_t*)0x7fff001fef62 = t693;
    *(uint8_t*)0x7fff001fef61 = t694;
    *(uint64_t*)0x7fff001fef60 = v7151;

    // 0x1808e2a9e: mov qword ptr [r9 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t695;
    *(uint8_t*)0x7fff001fef7e = t696;
    *(uint8_t*)0x7fff001fef7d = t697;
    *(uint8_t*)0x7fff001fef7c = t698;
    *(uint8_t*)0x7fff001fef7b = t699;
    *(uint8_t*)0x7fff001fef7a = t700;
    *(uint8_t*)0x7fff001fef79 = t701;
    *(uint64_t*)0x7fff001fef78 = v7184;

    // 0x1808e2ab7: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7211;

    // 0x1808e2abe: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t702;

    // 0x1808e2ad2: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t703;
    *(uint8_t*)0x7fff001fefbe = t704;
    *(uint8_t*)0x7fff001fefbd = t705;
    *(uint8_t*)0x7fff001fefbc = t706;
    *(uint8_t*)0x7fff001fefbb = t707;
    *(uint8_t*)0x7fff001fefba = t708;
    *(uint8_t*)0x7fff001fefb9 = t709;
    *(uint64_t*)0x7fff001fefb8 = v7247;

    // 0x1808e2af1: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t710;
    *(uint8_t*)0x7fff001fefde = t711;
    *(uint8_t*)0x7fff001fefdd = t712;
    *(uint8_t*)0x7fff001fefdc = t713;
    *(uint8_t*)0x7fff001fefdb = t714;
    *(uint8_t*)0x7fff001fefda = t715;
    *(uint8_t*)0x7fff001fefd9 = t716;
    *(uint64_t*)0x7fff001fefd8 = v7276;

    // 0x1803c40db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803c40e0;

    // 0x1803c40e8: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803c40ed;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v7499;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v7515;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v7473;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v7507;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0xc529e6f2868de134: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t745;
    *(uint8_t*)0xb41c880b0f0613ec = t745;

    // 0xc529e6f2868de136: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t746;
    *(uint8_t*)0xb41c880b0f0613ec = t746;

    // 0xc529e6f2868de138: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t747;
    *(uint8_t*)0xb41c880b0f0613ec = t747;

    // 0xc529e6f2868de13a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t748;
    *(uint8_t*)0xb41c880b0f0613ec = t748;

    // 0xc529e6f2868de13c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t749;
    *(uint8_t*)0xb41c880b0f0613ec = t749;

    // 0xc529e6f2868de13e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t750;
    *(uint8_t*)0xb41c880b0f0613ec = t750;

    // 0xc529e6f2868de140: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t751;
    *(uint8_t*)0xb41c880b0f0613ec = t751;

    // 0xc529e6f2868de142: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t752;
    *(uint8_t*)0xb41c880b0f0613ec = t752;

    // 0xc529e6f2868de144: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t753;
    *(uint8_t*)0xb41c880b0f0613ec = t753;

    // 0xc529e6f2868de146: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t754;
    *(uint8_t*)0xb41c880b0f0613ec = t754;

    // 0xc529e6f2868de148: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t755;
    *(uint8_t*)0xb41c880b0f0613ec = t755;

    // 0xc529e6f2868de14a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t756;
    *(uint8_t*)0xb41c880b0f0613ec = t756;

    // 0xc529e6f2868de14c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t757;
    *(uint8_t*)0xb41c880b0f0613ec = t757;

    // 0xc529e6f2868de14e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t758;
    *(uint8_t*)0xb41c880b0f0613ec = t758;

    // 0xc529e6f2868de150: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t759;
    *(uint8_t*)0xb41c880b0f0613ec = t759;

    // 0xc529e6f2868de152: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t760;
    *(uint8_t*)0xb41c880b0f0613ec = t760;

    // 0xc529e6f2868de154: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t761;
    *(uint8_t*)0xb41c880b0f0613ec = t761;

    // 0xc529e6f2868de156: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t762;
    *(uint8_t*)0xb41c880b0f0613ec = t762;

    // 0xc529e6f2868de158: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t763;
    *(uint8_t*)0xb41c880b0f0613ec = t763;

    // 0xc529e6f2868de15a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t764;
    *(uint8_t*)0xb41c880b0f0613ec = t764;

    // 0xc529e6f2868de15c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t765;
    *(uint8_t*)0xb41c880b0f0613ec = t765;

    // 0xc529e6f2868de15e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t766;
    *(uint8_t*)0xb41c880b0f0613ec = t766;

    // 0xc529e6f2868de160: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t767;
    *(uint8_t*)0xb41c880b0f0613ec = t767;

    // 0xc529e6f2868de162: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t768;
    *(uint8_t*)0xb41c880b0f0613ec = t768;

    // 0xc529e6f2868de164: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t769;
    *(uint8_t*)0xb41c880b0f0613ec = t769;

    // 0xc529e6f2868de166: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t770;
    *(uint8_t*)0xb41c880b0f0613ec = t770;

    // 0xc529e6f2868de168: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t771;
    *(uint8_t*)0xb41c880b0f0613ec = t771;

    // 0xc529e6f2868de16a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t772;
    *(uint8_t*)0xb41c880b0f0613ec = t772;

    // 0xc529e6f2868de16c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t773;
    *(uint8_t*)0xb41c880b0f0613ec = t773;

    // 0xc529e6f2868de16e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t774;
    *(uint8_t*)0xb41c880b0f0613ec = t774;

    // 0xc529e6f2868de170: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t775;
    *(uint8_t*)0xb41c880b0f0613ec = t775;

    // 0xc529e6f2868de172: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t776;
    *(uint8_t*)0xb41c880b0f0613ec = t776;

    // 0xc529e6f2868de174: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t777;
    *(uint8_t*)0xb41c880b0f0613ec = t777;

    // 0xc529e6f2868de176: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t778;
    *(uint8_t*)0xb41c880b0f0613ec = t778;

    // 0xc529e6f2868de178: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t779;
    *(uint8_t*)0xb41c880b0f0613ec = t779;

    // 0xc529e6f2868de17a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t780;
    *(uint8_t*)0xb41c880b0f0613ec = t780;

    // 0xc529e6f2868de17c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t781;
    *(uint8_t*)0xb41c880b0f0613ec = t781;

    // 0xc529e6f2868de17e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t782;
    *(uint8_t*)0xb41c880b0f0613ec = t782;

    // 0xc529e6f2868de180: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t783;
    *(uint8_t*)0xb41c880b0f0613ec = t783;

    // 0xc529e6f2868de182: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t784;
    *(uint8_t*)0xb41c880b0f0613ec = t784;

    // 0xc529e6f2868de184: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t785;
    *(uint8_t*)0xb41c880b0f0613ec = t785;

    // 0xc529e6f2868de186: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t786;
    *(uint8_t*)0xb41c880b0f0613ec = t786;

    // 0xc529e6f2868de188: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t787;
    *(uint8_t*)0xb41c880b0f0613ec = t787;
```
