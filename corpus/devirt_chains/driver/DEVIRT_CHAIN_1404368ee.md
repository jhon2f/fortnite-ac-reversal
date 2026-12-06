# Devirtualized pseudocode — chain driver_1404368ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404368ee` |
| seed | `0x5f9947f11cbc4eb1` |
| insns_emulated | `4000` |
| expected_insns | `798` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7b7886b87ac9c72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 768 |
| raw mem_writes | 7237 |
| stmts after lifting | 8005 |
| constant-only writes before fold | 7199 |
| constant-only writes after fold  | 7199 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 6708 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb7b7886b87ac83ea
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb7b7886b87ac9c74
```

## CSE common sub-expressions

```
    t1 = (v3827 ^ v3825)
    t2 = (v3829 * v3825)
    t3 = (v3840 >> 0x3c)
    t4 = (v3849 >> 0x20)
    t5 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
    t6 = (v3867 ^ v3865)
    t7 = (v3869 * v3865)
    t8 = (v3880 >> 0x3c)
    t9 = (v3889 >> 0x20)
   t10 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t11 = (v3858 ^ v3836)
   t12 = (v3905 * v3825)
   t13 = (v3898 ^ v3876)
   t14 = (v3916 * v3865)
   t15 = (v3912 ^ v3923)
   t16 = (v3934 ^ v3927)
   t17 = (v3967 ^ v3954)
   t18 = (v3969 * v3954)
   t19 = (v3980 >> 0x3c)
   t20 = (v3989 >> 0x20)
   t21 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t22 = (v3998 ^ v3976)
   t23 = (v4005 * v3954)
   t24 = (v4012 ^ v3923)
   t25 = (v4023 ^ v4016)
   t26 = (v4045 ^ v4043)
   t27 = (v4047 * v4043)
   t28 = (v4058 >> 0x3c)
   t29 = (v4067 >> 0x20)
   t30 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t31 = (v4076 ^ v4054)
   t32 = (v4083 * v4043)
   t33 = (v4090 ^ v3923)
   t34 = (v4101 ^ v4094)
   t35 = concat(0x0, ((v4115 == 1) ? 0x1 : 0x0))
   t36 = (v4134 ^ v4132)
   t37 = (v4136 * v4132)
   t38 = (v4147 >> 0x3c)
   t39 = (v4156 >> 0x20)
   t40 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t41 = (v4174 ^ v4172)
   t42 = (v4176 * v4172)
   t43 = (v4187 >> 0x3c)
   t44 = (v4196 >> 0x20)
   t45 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t46 = (v4165 ^ v4143)
   t47 = (v4212 * v4132)
   t48 = (v4205 ^ v4183)
   t49 = (v4223 * v4172)
   t50 = (v4219 ^ v4230)
   t51 = (v4241 ^ v4234)
   t52 = (v4252 ^ v4250)
   t53 = (v4254 * v4250)
   t54 = (v4265 >> 0x3c)
   t55 = (v4274 >> 0x20)
   t56 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t57 = (v4283 ^ v4261)
   t58 = (v4290 * v4250)
   t59 = (v4297 ^ v4230)
   t60 = (v4308 ^ v4301)
   t61 = (v4319 ^ v4317)
   t62 = (v4321 * v4317)
   t63 = (v4332 >> 0x3c)
   t64 = (v4341 >> 0x20)
   t65 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t66 = (v4310 | v4243)
   t67 = (v4350 ^ v4328)
   t68 = (v4364 * v4317)
   t69 = (v4371 ^ v4230)
   t70 = (v4382 ^ v4375)
   t71 = (v4384 | v4357)
   t72 = concat(0x0, ((v4407 == 1) ? 0x1 : 0x0))
   t73 = (v4110 | v3936)
   t74 = (v4477 | v4025)
   t75 = concat(0x0, ((v4489 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, (((v4489 == 0) ? 0x1 : 0x0) | 0x1))
   t77 = concat(0x0, ((((v4489 == 0) ? 0x1 : 0x0) | 0x1) & 0x15))
   t78 = zext<?>(v4508)
   t79 = (v4529 * v4522)
   t80 = (v4535 + v4531)
   t81 = (v4537 * v2058)
   t82 = (v4642 ^ v4640)
   t83 = (v4644 * v4640)
   t84 = (v4655 >> 0x3c)
   t85 = (v4664 >> 0x20)
   t86 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t87 = (v4673 ^ v4651)
   t88 = (v4689 ^ v4687)
   t89 = (v4691 * v4687)
   t90 = (v4702 >> 0x3c)
   t91 = (v4711 >> 0x20)
   t92 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t93 = (v4680 * v4640)
   t94 = (v4720 ^ v4698)
   t95 = (v4731 * v4687)
   t96 = (v4744 ^ v4742)
   t97 = (v4746 * v4742)
   t98 = (v4757 >> 0x3c)
   t99 = (v4766 >> 0x20)
  t100 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
  t101 = (v4775 ^ v4753)
  t102 = (v4782 * v4742)
  t103 = (v4789 ^ v4727)
  t104 = (v4800 ^ v4793)
  t105 = (v4811 ^ v4809)
  t106 = (v4813 * v4809)
  t107 = (v4824 >> 0x3c)
  t108 = (v4833 >> 0x20)
  t109 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
  t110 = (v4842 ^ v4820)
  t111 = (v4849 * v4809)
  t112 = (v4856 ^ v4727)
  t113 = (v4867 ^ v4860)
  t114 = (v4738 ^ v4727)
  t115 = (v4883 + v4876)
  t116 = (v4869 | v4802)
  t117 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
  t118 = (v4911 ^ v4909)
  t119 = (v4913 * v4909)
  t120 = (v4924 >> 0x3c)
  t121 = (v4933 >> 0x20)
  t122 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
  t123 = (v4942 ^ v4920)
  t124 = (v4949 * v4909)
  t125 = (v4956 ^ v4727)
  t126 = concat(0x0, ((v4975 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4981)
  t128 = (v5004 ^ v5002)
  t129 = (v5006 * v5002)
  t130 = (v5017 >> 0x3c)
  t131 = (v5026 >> 0x20)
  t132 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
  t133 = (v5035 ^ v5013)
  t134 = (v5051 ^ v5049)
  t135 = (v5053 * v5049)
  t136 = (v5064 >> 0x3c)
  t137 = (v5073 >> 0x20)
  t138 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t139 = (v5042 * v5002)
  t140 = (v5082 ^ v5060)
  t141 = (v5093 * v5049)
  t142 = (v5089 ^ v5100)
  t143 = (v5113 ^ v5111)
  t144 = (v5115 * v5111)
  t145 = (v5126 >> 0x3c)
  t146 = (v5135 >> 0x20)
  t147 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
  t148 = (v5151 ^ v5104)
  t149 = (v5144 ^ v5122)
  t150 = (v5160 * v5111)
  t151 = (v5167 ^ v5100)
  t152 = (v5178 ^ v5171)
  t153 = (v5180 | v5153)
  t154 = (v5196 ^ v5194)
  t155 = (v5198 * v5194)
  t156 = (v5209 >> 0x3c)
  t157 = (v5218 >> 0x20)
  t158 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
  t159 = (v5227 ^ v5205)
  t160 = (v5234 * v5194)
  t161 = (v5241 ^ v5100)
  t162 = (v5252 ^ v5245)
  t163 = (v4885 * v4989)
  t164 = (v5278 - v5261)
  t165 = (v5254 | v5187)
  t166 = concat(0x0, ((v5317 == 1) ? 0x1 : 0x0))
  t167 = (v5323 ^ v5321)
  t168 = (v5325 * v5321)
  t169 = (v5336 >> 0x3c)
  t170 = (v5345 >> 0x20)
  t171 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t172 = (v5354 ^ v5332)
  t173 = (v5368 * v5321)
  t174 = (v5375 ^ v5100)
  t175 = (v5394 - v5386)
  t176 = (v5404 + v5396)
  t177 = (v5437 - v5418)
  t178 = (v5464 | v3936)
  t179 = concat(extract<63:8>(v5100), ((v5471 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v5100), 0x0)
  t181 = (v5484 - v5491)
  t182 = (v5501 + v5493)
  t183 = (v5491 ^ v5534)
  t184 = (v5536 * v5534)
  t185 = (v5547 >> 0x3c)
  t186 = (v5556 >> 0x20)
  t187 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
  t188 = (v5565 ^ v5543)
  t189 = (v5583 * v5534)
  t190 = (v5590 ^ v3923)
  t191 = (v5594 - v5418)
  t192 = (v5617 + v5609)
  t193 = (v5629 ^ v5627)
  t194 = (v5631 * v5627)
  t195 = (v5642 >> 0x3c)
  t196 = (v5651 >> 0x20)
  t197 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
  t198 = (v5660 ^ v5638)
  t199 = (v5667 * v5627)
  t200 = (v5674 ^ v4230)
  t201 = (v5701 - v5418)
  t202 = (v5727 - v5693)
  t203 = (v5751 + v5743)
  t204 = (v5693 + v4562)
  t205 = (v5777 + v5769)
  t206 = (v5812 - v4876)
  t207 = (v5379 - v5828)
  t208 = (v5844 + v5836)
  t209 = (v5880 * v5871)
  t210 = (v5905 + v5888)
  t211 = (v5939 - v4130)
  t212 = (v5951 * v4130)
  t213 = (v5975 * v4130)
  t214 = (v5997 * v4130)
  t215 = (v6017 - v6009)
  t216 = (v6047 * v5903)
  t217 = (v6049 + v6066)
  t218 = (v6066 - v6009)
  t219 = (v6080 + v6057)
  t220 = (v6116 + v6108)
  t221 = (v6068 - v6009)
  t222 = (v6162 + v6154)
  t223 = (v6238 - v6245)
  t224 = (v6255 + v6247)
  t225 = (v6290 * v6292)
  t226 = (v6294 + v5958)
  t227 = (v6292 * v6306)
  t228 = (v6308 + v5999)
  t229 = (v6368 + v6360)
  t230 = (v6392 + v6384)
  t231 = (v6542 * v6544)
  t232 = (v5678 - v5828)
  t233 = (v6604 + v6596)
  t234 = (v5828 + v4562)
  t235 = (v6630 + v6622)
  t236 = (v6671 + v6663)
  t237 = (v6693 + v6685)
  t238 = (v6747 + v6739)
  t239 = (v6749 + v5793)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v3936)
  t325 = extract<55:48>(v3936)
  t326 = extract<47:40>(v3936)
  t327 = extract<39:32>(v3936)
  t328 = extract<31:24>(v3936)
  t329 = extract<23:16>(v3936)
  t330 = extract<15:8>(v3936)
  t331 = extract<63:56>(v3614)
  t332 = extract<55:48>(v3614)
  t333 = extract<47:40>(v3614)
  t334 = extract<39:32>(v3614)
  t335 = extract<31:24>(v3614)
  t336 = extract<23:16>(v3614)
  t337 = extract<15:8>(v3614)
  t338 = extract<63:56>(v4025)
  t339 = extract<55:48>(v4025)
  t340 = extract<47:40>(v4025)
  t341 = extract<39:32>(v4025)
  t342 = extract<31:24>(v4025)
  t343 = extract<23:16>(v4025)
  t344 = extract<15:8>(v4025)
  t345 = ((((v4489 == 0) ? 0x1 : 0x0) | 0x1) & 0x15)
  t346 = zext<?>(v4507)
  t347 = extract<63:56>(v4509)
  t348 = extract<55:48>(v4509)
  t349 = extract<47:40>(v4509)
  t350 = extract<39:32>(v4509)
  t351 = extract<31:24>(v4508)
  t352 = extract<23:16>(v4508)
  t353 = extract<15:8>(v4508)
  t354 = extract<63:56>(v4547)
  t355 = extract<55:48>(v4547)
  t356 = extract<47:40>(v4547)
  t357 = extract<39:32>(v4547)
  t358 = extract<31:24>(v4547)
  t359 = extract<23:16>(v4547)
  t360 = extract<15:8>(v4547)
  t361 = extract<63:56>(v4575)
  t362 = extract<55:48>(v4575)
  t363 = extract<47:40>(v4575)
  t364 = extract<39:32>(v4575)
  t365 = extract<31:24>(v4575)
  t366 = extract<23:16>(v4575)
  t367 = extract<15:8>(v4575)
  t368 = extract<63:56>(v4588)
  t369 = extract<55:48>(v4588)
  t370 = extract<47:40>(v4588)
  t371 = extract<39:32>(v4588)
  t372 = extract<31:24>(v4588)
  t373 = extract<23:16>(v4588)
  t374 = extract<15:8>(v4588)
  t375 = extract<63:56>(v4601)
  t376 = extract<55:48>(v4601)
  t377 = extract<47:40>(v4601)
  t378 = extract<39:32>(v4601)
  t379 = extract<31:24>(v4601)
  t380 = extract<23:16>(v4601)
  t381 = extract<15:8>(v4601)
  t382 = extract<63:56>(v4614)
  t383 = extract<55:48>(v4614)
  t384 = extract<47:40>(v4614)
  t385 = extract<39:32>(v4614)
  t386 = extract<31:24>(v4614)
  t387 = extract<23:16>(v4614)
  t388 = extract<15:8>(v4614)
  t389 = (v4960 - v4967)
  t390 = (extract<31:0>(v4979) & extract<31:0>(v4907))
  t391 = extract<63:56>(v4982)
  t392 = extract<55:48>(v4982)
  t393 = extract<47:40>(v4982)
  t394 = extract<39:32>(v4982)
  t395 = extract<31:24>(v4981)
  t396 = extract<23:16>(v4981)
  t397 = extract<15:8>(v4981)
  t398 = extract<63:56>(v5515)
  t399 = extract<55:48>(v5515)
  t400 = extract<47:40>(v5515)
  t401 = extract<39:32>(v5515)
  t402 = extract<31:24>(v5515)
  t403 = extract<23:16>(v5515)
  t404 = extract<15:8>(v5515)
  t405 = extract<63:56>(v5793)
  t406 = extract<55:48>(v5793)
  t407 = extract<47:40>(v5793)
  t408 = extract<39:32>(v5793)
  t409 = extract<31:24>(v5793)
  t410 = extract<23:16>(v5793)
  t411 = extract<15:8>(v5793)
  t412 = extract<63:56>(v5888)
  t413 = extract<55:48>(v5888)
  t414 = extract<47:40>(v5888)
  t415 = extract<39:32>(v5888)
  t416 = extract<31:24>(v5888)
  t417 = extract<23:16>(v5888)
  t418 = extract<15:8>(v5888)
  t419 = extract<63:56>(v5958)
  t420 = extract<55:48>(v5958)
  t421 = extract<47:40>(v5958)
  t422 = extract<39:32>(v5958)
  t423 = extract<31:24>(v5958)
  t424 = extract<23:16>(v5958)
  t425 = extract<15:8>(v5958)
  t426 = extract<63:56>(v5982)
  t427 = extract<55:48>(v5982)
  t428 = extract<47:40>(v5982)
  t429 = extract<39:32>(v5982)
  t430 = extract<31:24>(v5982)
  t431 = extract<23:16>(v5982)
  t432 = extract<15:8>(v5982)
  t433 = extract<63:56>(v6212)
  t434 = extract<55:48>(v6212)
  t435 = extract<47:40>(v6212)
  t436 = extract<39:32>(v6212)
  t437 = extract<31:24>(v6212)
  t438 = extract<23:16>(v6212)
  t439 = extract<15:8>(v6212)
  t440 = extract<63:56>(v6208)
  t441 = extract<55:48>(v6208)
  t442 = extract<47:40>(v6208)
  t443 = extract<39:32>(v6208)
  t444 = extract<31:24>(v6208)
  t445 = extract<23:16>(v6208)
  t446 = extract<15:8>(v6208)
  t447 = extract<63:56>(v6271)
  t448 = extract<55:48>(v6271)
  t449 = extract<47:40>(v6271)
  t450 = extract<39:32>(v6271)
  t451 = extract<31:24>(v6271)
  t452 = extract<23:16>(v6271)
  t453 = extract<15:8>(v6271)
  t454 = extract<63:56>(v6324)
  t455 = extract<55:48>(v6324)
  t456 = extract<47:40>(v6324)
  t457 = extract<39:32>(v6324)
  t458 = extract<31:24>(v6324)
  t459 = extract<23:16>(v6324)
  t460 = extract<15:8>(v6324)
  t461 = extract<63:56>(v6343)
  t462 = extract<55:48>(v6343)
  t463 = extract<47:40>(v6343)
  t464 = extract<39:32>(v6343)
  t465 = extract<31:24>(v6343)
  t466 = extract<23:16>(v6343)
  t467 = extract<15:8>(v6343)
  t468 = extract<63:56>(v6554)
  t469 = extract<55:48>(v6554)
  t470 = extract<47:40>(v6554)
  t471 = extract<39:32>(v6554)
  t472 = extract<31:24>(v6554)
  t473 = extract<23:16>(v6554)
  t474 = extract<15:8>(v6554)
  t475 = extract<63:56>(v6573)
  t476 = extract<55:48>(v6573)
  t477 = extract<47:40>(v6573)
  t478 = extract<39:32>(v6573)
  t479 = extract<31:24>(v6573)
  t480 = extract<23:16>(v6573)
  t481 = extract<15:8>(v6573)
  t482 = extract<63:56>(v6644)
  t483 = extract<55:48>(v6644)
  t484 = extract<47:40>(v6644)
  t485 = extract<39:32>(v6644)
  t486 = extract<31:24>(v6644)
  t487 = extract<23:16>(v6644)
  t488 = extract<15:8>(v6644)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420ba7e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b062f8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b06300: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141b0630d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141b06339: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141b0639f: mov r10, r8
    r10 = v2805;

    // 0x141b063a7: add r9, rax
    r9 = v2809;

    // 0x141b063d1: mov r8, rdi
    r8 = v3008;

    // 0x141b063e9: sub rdx, rax
    rdx = v3032;

    // 0x141b06400: add r9, rax
    r9 = v3062;

    // 0x141b06403: add r9, rdi
    r9 = v3070;

    // 0x141b06415: mov r12, r14
    r12 = v2846;

    // 0x141b06435: mov r11, r8
    r11 = v3148;

    // 0x141b0643c: add r11, rcx
    r11 = v3119;

    // 0x141b06446: mov rdi, r15
    rdi = v3169;

    // 0x141b0644d: add rdi, r11
    rdi = v3161;

    // 0x141b06487: mov r10, rdx
    r10 = v3199;

    // 0x141b064ec: mov rcx, qword ptr [rsp + 0x78]
    rcx = v2846;

    // 0x141b06514: mov rcx, rdx
    rcx = v3199;

    // 0x141b06551: mov rbp, qword ptr [rsp + 0x58]
    rbp = v2673;

    // 0x141b06556: mov r11, qword ptr [rbp + 0x170]
    r11 = v2049;

    // 0x141b06589: mov r8, qword ptr [rsp + 0x50]
    r8 = v2805;

    // 0x141b065b3: mov rdx, qword ptr [rsp + 0x70]
    rdx = v2792;

    // 0x141b065c6: sub rcx, rax
    rcx = v3728;

    // 0x141b065e6: lea rdx, [rax + rdi]
    rdx = v3658;

    // 0x141b065f0: add rdx, rsi
    rdx = v3771;

    // 0x141b065f3: sub rcx, rax
    rcx = v3763;

    // 0x141b065f6: sub rcx, rsi
    rcx = v3785;

    // 0x141b06606: mov rbx, qword ptr [rsp + 0x28]
    rbx = v3008;

    // 0x141b0660f: add rdi, rdx
    rdi = v3777;

    // 0x141b0661c: mov rsi, r11
    rsi = v3614;

    // 0x141b0661f: xor rsi, rdx
    rsi = t1;

    // 0x141b06622: imul rsi, rdx
    rsi = t2;

    // 0x141b06626: mov rcx, rsi
    rcx = v3836;

    // 0x141b06629: shr rcx, 0x3c
    rcx = t3;

    // 0x141b0662d: mov rax, rsi
    rax = v3836;

    // 0x141b06630: shr rax, 0x20
    rax = t4;

    // 0x141b06634: shr rax, cl
    rax = t5;

    // 0x141b06641: mov r10, r11
    r10 = v3614;

    // 0x141b06644: xor r10, r8
    r10 = t6;

    // 0x141b06647: imul r10, r8
    r10 = t7;

    // 0x141b0664b: mov rcx, r10
    rcx = v3876;

    // 0x141b0664e: shr rcx, 0x3c
    rcx = t8;

    // 0x141b06652: mov r13, r10
    r13 = v3876;

    // 0x141b06655: shr r13, 0x20
    r13 = t9;

    // 0x141b06659: shr r13, cl
    r13 = t10;

    // 0x141b0665c: xor rax, rsi
    rax = t11;

    // 0x141b0665f: imul rax, rdx
    rax = t12;

    // 0x141b06663: xor r13, r10
    r13 = t13;

    // 0x141b06666: imul r13, r8
    r13 = t14;

    // 0x141b0666a: xor rax, r13
    rax = t15;

    // 0x141b06677: xor r12, rax
    r12 = t16;

    // 0x141b0668e: mov rdx, r11
    rdx = v3614;

    // 0x141b06691: xor rdx, rax
    rdx = t17;

    // 0x141b06694: imul rdx, rax
    rdx = t18;

    // 0x141b06698: mov rcx, rdx
    rcx = v3976;

    // 0x141b0669b: shr rcx, 0x3c
    rcx = t19;

    // 0x141b0669f: mov rsi, rdx
    rsi = v3976;

    // 0x141b066a2: shr rsi, 0x20
    rsi = t20;

    // 0x141b066a6: shr rsi, cl
    rsi = t21;

    // 0x141b066a9: xor rsi, rdx
    rsi = t22;

    // 0x141b066ac: imul rsi, rax
    rsi = t23;

    // 0x141b066b0: xor rsi, r13
    rsi = t24;

    // 0x141b066bd: xor r15, rsi
    r15 = t25;

    // 0x141b066d2: mov rdx, r11
    rdx = v3614;

    // 0x141b066d5: xor rdx, rax
    rdx = t26;

    // 0x141b066d8: imul rdx, rax
    rdx = t27;

    // 0x141b066dc: mov rcx, rdx
    rcx = v4054;

    // 0x141b066df: shr rcx, 0x3c
    rcx = t28;

    // 0x141b066e3: mov rsi, rdx
    rsi = v4054;

    // 0x141b066e6: shr rsi, 0x20
    rsi = t29;

    // 0x141b066ea: shr rsi, cl
    rsi = t30;

    // 0x141b066ed: xor rsi, rdx
    rsi = t31;

    // 0x141b066f0: imul rsi, rax
    rsi = t32;

    // 0x141b066f4: xor rsi, r13
    rsi = t33;

    // 0x141b06703: xor r8, rsi
    r8 = t34;

    // 0x141b06706: sete al
    rax = t35;

    // 0x141b0670e: mov r14, qword ptr [rbp + 0x50]
    r14 = v2054;

    // 0x141b0671c: mov rsi, r14
    rsi = v4130;

    // 0x141b0671f: xor rsi, rax
    rsi = t36;

    // 0x141b06722: imul rsi, rax
    rsi = t37;

    // 0x141b06726: mov rcx, rsi
    rcx = v4143;

    // 0x141b06729: shr rcx, 0x3c
    rcx = t38;

    // 0x141b0672d: mov rdx, rsi
    rdx = v4143;

    // 0x141b06730: shr rdx, 0x20
    rdx = t39;

    // 0x141b06734: shr rdx, cl
    rdx = t40;

    // 0x141b06741: mov r11, r14
    r11 = v4130;

    // 0x141b06744: xor r11, r10
    r11 = t41;

    // 0x141b06747: imul r11, r10
    r11 = t42;

    // 0x141b0674b: mov rcx, r11
    rcx = v4183;

    // 0x141b0674e: shr rcx, 0x3c
    rcx = t43;

    // 0x141b06752: mov rbp, r11
    rbp = v4183;

    // 0x141b06755: shr rbp, 0x20
    rbp = t44;

    // 0x141b06759: shr rbp, cl
    rbp = t45;

    // 0x141b0675c: xor rdx, rsi
    rdx = t46;

    // 0x141b0675f: imul rdx, rax
    rdx = t47;

    // 0x141b06763: xor rbp, r11
    rbp = t48;

    // 0x141b06766: imul rbp, r10
    rbp = t49;

    // 0x141b0676a: xor rdx, rbp
    rdx = t50;

    // 0x141b06777: xor rax, rdx
    rax = t51;

    // 0x141b06784: mov rsi, r14
    rsi = v4130;

    // 0x141b06787: xor rsi, rdx
    rsi = t52;

    // 0x141b0678a: imul rsi, rdx
    rsi = t53;

    // 0x141b0678e: mov rcx, rsi
    rcx = v4261;

    // 0x141b06791: shr rcx, 0x3c
    rcx = t54;

    // 0x141b06795: mov r10, rsi
    r10 = v4261;

    // 0x141b06798: shr r10, 0x20
    r10 = t55;

    // 0x141b0679c: shr r10, cl
    r10 = t56;

    // 0x141b0679f: xor r10, rsi
    r10 = t57;

    // 0x141b067a2: imul r10, rdx
    r10 = t58;

    // 0x141b067a6: xor r10, rbp
    r10 = t59;

    // 0x141b067b3: xor rdx, r10
    rdx = t60;

    // 0x141b067c0: mov r10, r14
    r10 = v4130;

    // 0x141b067c3: xor r10, rsi
    r10 = t61;

    // 0x141b067c6: imul r10, rsi
    r10 = t62;

    // 0x141b067ca: mov rcx, r10
    rcx = v4328;

    // 0x141b067cd: shr rcx, 0x3c
    rcx = t63;

    // 0x141b067d1: mov r11, r10
    r11 = v4328;

    // 0x141b067d4: shr r11, 0x20
    r11 = t64;

    // 0x141b067d8: shr r11, cl
    r11 = t65;

    // 0x141b067db: or rdx, rax
    rdx = t66;

    // 0x141b067de: xor r11, r10
    r11 = t67;

    // 0x141b067e1: imul r11, rsi
    r11 = t68;

    // 0x141b067e5: xor r11, rbp
    r11 = t69;

    // 0x141b067f2: xor rax, r11
    rax = t70;

    // 0x141b067f7: mov r10, qword ptr [rsp + 0x50]
    r10 = v2805;

    // 0x141b067ff: or rax, rdx
    rax = t71;

    // 0x141b06807: sete al
    rax = t72;

    // 0x141b06819: mov rdx, rax
    rdx = v4413;

    // 0x141b0681c: or rdx, rcx
    rdx = v4431;

    // 0x141b0682f: or r8, r12
    r8 = t73;

    // 0x141b06832: or r8, r15
    r8 = t74;

    // 0x141b06835: setne cl
    rcx = t75;

    // 0x141b06838: or cl, bl
    rcx = t76;

    // 0x141b0683a: and cl, al
    rcx = t77;

    // 0x141b0683c: movzx eax, cl
    rax = t78;

    // 0x141b06844: or rax, rdx
    rax = v4509;

    // 0x141b06851: imul rcx, rax
    rcx = t79;

    // 0x141b0685f: add rdx, rcx
    rdx = t80;

    // 0x141b06862: mov rax, qword ptr [rsp + 0x58]
    rax = v2673;

    // 0x141b06867: imul rdx, qword ptr [rax + 0x88]
    rdx = t81;

    // 0x141b06877: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141b0687f: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141b06888: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141b06894: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141b068a3: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x141b068ca: mov rsi, r14
    rsi = v4130;

    // 0x141b068cd: xor rsi, rdx
    rsi = t82;

    // 0x141b068d0: imul rsi, rdx
    rsi = t83;

    // 0x141b068d4: mov rcx, rsi
    rcx = v4651;

    // 0x141b068d7: shr rcx, 0x3c
    rcx = t84;

    // 0x141b068db: mov rax, rsi
    rax = v4651;

    // 0x141b068de: shr rax, 0x20
    rax = t85;

    // 0x141b068e2: shr rax, cl
    rax = t86;

    // 0x141b068e5: xor rax, rsi
    rax = t87;

    // 0x141b068f2: mov rdi, r14
    rdi = v4130;

    // 0x141b068f5: xor rdi, rsi
    rdi = t88;

    // 0x141b068f8: imul rdi, rsi
    rdi = t89;

    // 0x141b068fc: mov rcx, rdi
    rcx = v4698;

    // 0x141b068ff: shr rcx, 0x3c
    rcx = t90;

    // 0x141b06903: mov r11, rdi
    r11 = v4698;

    // 0x141b06906: shr r11, 0x20
    r11 = t91;

    // 0x141b0690a: shr r11, cl
    r11 = t92;

    // 0x141b0690d: imul rax, rdx
    rax = t93;

    // 0x141b06911: xor r11, rdi
    r11 = t94;

    // 0x141b06914: imul r11, rsi
    r11 = t95;

    // 0x141b06922: mov rsi, r14
    rsi = v4130;

    // 0x141b06925: xor rsi, rdx
    rsi = t96;

    // 0x141b06928: imul rsi, rdx
    rsi = t97;

    // 0x141b0692c: mov rcx, rsi
    rcx = v4753;

    // 0x141b0692f: shr rcx, 0x3c
    rcx = t98;

    // 0x141b06933: mov rdi, rsi
    rdi = v4753;

    // 0x141b06936: shr rdi, 0x20
    rdi = t99;

    // 0x141b0693a: shr rdi, cl
    rdi = t100;

    // 0x141b0693d: xor rdi, rsi
    rdi = t101;

    // 0x141b06940: imul rdi, rdx
    rdi = t102;

    // 0x141b06944: xor rdi, rax
    rdi = t103;

    // 0x141b06951: xor r8, rdi
    r8 = t104;

    // 0x141b0695e: mov rsi, r14
    rsi = v4130;

    // 0x141b06961: xor rsi, rdx
    rsi = t105;

    // 0x141b06964: imul rsi, rdx
    rsi = t106;

    // 0x141b06968: mov rcx, rsi
    rcx = v4820;

    // 0x141b0696b: shr rcx, 0x3c
    rcx = t107;

    // 0x141b0696f: mov rdi, rsi
    rdi = v4820;

    // 0x141b06972: shr rdi, 0x20
    rdi = t108;

    // 0x141b06976: shr rdi, cl
    rdi = t109;

    // 0x141b06979: xor rdi, rsi
    rdi = t110;

    // 0x141b0697c: imul rdi, rdx
    rdi = t111;

    // 0x141b06980: xor rdi, rax
    rdi = t112;

    // 0x141b0698d: xor rcx, rdi
    rcx = t113;

    // 0x141b06990: xor r11, rax
    r11 = t114;

    // 0x141b0699d: add rdx, r11
    rdx = t115;

    // 0x141b069a2: or rcx, r8
    rcx = t116;

    // 0x141b069a5: sete sil
    rsi = t117;

    // 0x141b069b3: mov r8, r14
    r8 = v4130;

    // 0x141b069b6: xor r8, rdi
    r8 = t118;

    // 0x141b069b9: imul r8, rdi
    r8 = t119;

    // 0x141b069bd: mov rcx, r8
    rcx = v4920;

    // 0x141b069c0: shr rcx, 0x3c
    rcx = t120;

    // 0x141b069c4: mov r10, r8
    r10 = v4920;

    // 0x141b069c7: shr r10, 0x20
    r10 = t121;

    // 0x141b069cb: shr r10, cl
    r10 = t122;

    // 0x141b069ce: xor r10, r8
    r10 = t123;

    // 0x141b069d1: imul r10, rdi
    r10 = t124;

    // 0x141b069d5: xor r10, rax
    r10 = t125;

    // 0x141b069ea: sete al
    rax = t126;

    // 0x141b069ed: and eax, esi
    rax = t127;

    // 0x141b069ef: mov r9, rax
    r9 = v4982;

    // 0x141b06a01: mov rdi, r14
    rdi = v4130;

    // 0x141b06a04: xor rdi, rsi
    rdi = t128;

    // 0x141b06a07: imul rdi, rsi
    rdi = t129;

    // 0x141b06a0b: mov rcx, rdi
    rcx = v5013;

    // 0x141b06a0e: shr rcx, 0x3c
    rcx = t130;

    // 0x141b06a12: mov rax, rdi
    rax = v5013;

    // 0x141b06a15: shr rax, 0x20
    rax = t131;

    // 0x141b06a19: shr rax, cl
    rax = t132;

    // 0x141b06a1c: xor rax, rdi
    rax = t133;

    // 0x141b06a29: mov r10, r14
    r10 = v4130;

    // 0x141b06a2c: xor r10, r8
    r10 = t134;

    // 0x141b06a2f: imul r10, r8
    r10 = t135;

    // 0x141b06a33: mov rcx, r10
    rcx = v5060;

    // 0x141b06a36: shr rcx, 0x3c
    rcx = t136;

    // 0x141b06a3a: mov rdi, r10
    rdi = v5060;

    // 0x141b06a3d: shr rdi, 0x20
    rdi = t137;

    // 0x141b06a41: shr rdi, cl
    rdi = t138;

    // 0x141b06a44: imul rax, rsi
    rax = t139;

    // 0x141b06a48: xor rdi, r10
    rdi = t140;

    // 0x141b06a4b: imul rdi, r8
    rdi = t141;

    // 0x141b06a4f: xor rax, rdi
    rax = t142;

    // 0x141b06a5c: mov r8, r14
    r8 = v4130;

    // 0x141b06a5f: xor r8, rsi
    r8 = t143;

    // 0x141b06a62: imul r8, rsi
    r8 = t144;

    // 0x141b06a66: mov rcx, r8
    rcx = v5122;

    // 0x141b06a69: shr rcx, 0x3c
    rcx = t145;

    // 0x141b06a6d: mov r10, r8
    r10 = v5122;

    // 0x141b06a70: shr r10, 0x20
    r10 = t146;

    // 0x141b06a74: shr r10, cl
    r10 = t147;

    // 0x141b06a81: xor rcx, rax
    rcx = t148;

    // 0x141b06a84: xor r10, r8
    r10 = t149;

    // 0x141b06a87: imul r10, rsi
    r10 = t150;

    // 0x141b06a8b: xor r10, rdi
    r10 = t151;

    // 0x141b06a98: xor rax, r10
    rax = t152;

    // 0x141b06a9b: or rax, rcx
    rax = t153;

    // 0x141b06aa8: mov r8, r14
    r8 = v4130;

    // 0x141b06aab: xor r8, rsi
    r8 = t154;

    // 0x141b06aae: imul r8, rsi
    r8 = t155;

    // 0x141b06ab2: mov rcx, r8
    rcx = v5205;

    // 0x141b06ab5: shr rcx, 0x3c
    rcx = t156;

    // 0x141b06ab9: mov r10, r8
    r10 = v5205;

    // 0x141b06abc: shr r10, 0x20
    r10 = t157;

    // 0x141b06ac0: shr r10, cl
    r10 = t158;

    // 0x141b06ac3: xor r10, r8
    r10 = t159;

    // 0x141b06ac6: imul r10, rsi
    r10 = t160;

    // 0x141b06aca: xor r10, rdi
    r10 = t161;

    // 0x141b06ad7: xor rcx, r10
    rcx = t162;

    // 0x141b06ada: imul rdx, r9
    rdx = t163;

    // 0x141b06ade: mov r10, qword ptr [rsp]
    r10 = v2833;

    // 0x141b06ae5: mov r12, qword ptr [rsp + 0x50]
    r12 = v2805;

    // 0x141b06af7: sub r8, rdx
    r8 = t164;

    // 0x141b06b0c: or rcx, rax
    rcx = t165;

    // 0x141b06b0f: sete bl
    rbx = t166;

    // 0x141b06b1c: mov r15, r14
    r15 = v4130;

    // 0x141b06b1f: xor r15, rsi
    r15 = t167;

    // 0x141b06b22: imul r15, rsi
    r15 = t168;

    // 0x141b06b26: mov rcx, r15
    rcx = v5332;

    // 0x141b06b29: shr rcx, 0x3c
    rcx = t169;

    // 0x141b06b2d: mov r9, r15
    r9 = v5332;

    // 0x141b06b30: shr r9, 0x20
    r9 = t170;

    // 0x141b06b34: shr r9, cl
    r9 = t171;

    // 0x141b06b3a: xor r9, r15
    r9 = t172;

    // 0x141b06b3d: imul r9, rsi
    r9 = t173;

    // 0x141b06b41: xor r9, rdi
    r9 = t174;

    // 0x141b06b44: add r8, rdx
    r8 = v5261;

    // 0x141b06b47: mov rcx, r9
    rcx = v5379;

    // 0x141b06b4a: sub rcx, r8
    rcx = t175;

    // 0x141b06b57: add rdx, rcx
    rdx = t176;

    // 0x141b06b5e: add rdx, r8
    rdx = v5386;

    // 0x141b06b61: mov rax, qword ptr [rsp + 8]
    rax = v2926;

    // 0x141b06b75: sub r8, rdx
    r8 = t177;

    // 0x141b06b83: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4025;

    // 0x141b06b8b: or rcx, qword ptr [rsp + 0x30]
    rcx = t178;

    // 0x141b06b90: sete dil
    rdi = t179;

    // 0x141b06b94: and dil, al
    rdi = t180;

    // 0x141b06ba4: mov rax, qword ptr [rsp + 0x18]
    rax = v3614;

    // 0x141b06ba9: sub rcx, rax
    rcx = t181;

    // 0x141b06bb6: add rsi, rcx
    rsi = t182;

    // 0x141b06bbf: add rsi, rax
    rsi = v5491;

    // 0x141b06bd1: xor rax, r15
    rax = t183;

    // 0x141b06bd4: imul rax, r15
    rax = t184;

    // 0x141b06bd8: mov rcx, rax
    rcx = v5543;

    // 0x141b06bdb: shr rcx, 0x3c
    rcx = t185;

    // 0x141b06bdf: mov rsi, rax
    rsi = v5543;

    // 0x141b06be2: shr rsi, 0x20
    rsi = t186;

    // 0x141b06be6: shr rsi, cl
    rsi = t187;

    // 0x141b06bed: mov rdi, qword ptr [rsp + 0x48]
    rdi = v4117;

    // 0x141b06bf4: xor rsi, rax
    rsi = t188;

    // 0x141b06bf7: imul rsi, r15
    rsi = t189;

    // 0x141b06bfb: xor rsi, r13
    rsi = t190;

    // 0x141b06bfe: sub rsi, rdx
    rsi = t191;

    // 0x141b06c01: sub rsi, r8
    rsi = v5601;

    // 0x141b06c0e: add rax, rsi
    rax = t192;

    // 0x141b06c1b: mov r15, r14
    r15 = v4130;

    // 0x141b06c1e: xor r15, rsi
    r15 = t193;

    // 0x141b06c21: imul r15, rsi
    r15 = t194;

    // 0x141b06c25: mov rcx, r15
    rcx = v5638;

    // 0x141b06c28: shr rcx, 0x3c
    rcx = t195;

    // 0x141b06c2c: mov r13, r15
    r13 = v5638;

    // 0x141b06c2f: shr r13, 0x20
    r13 = t196;

    // 0x141b06c33: shr r13, cl
    r13 = t197;

    // 0x141b06c36: xor r13, r15
    r13 = t198;

    // 0x141b06c39: imul r13, rsi
    r13 = t199;

    // 0x141b06c3d: xor r13, rbp
    r13 = t200;

    // 0x141b06c44: mov r15, rdi
    r15 = v5576;

    // 0x141b06c4b: add rcx, rdx
    rcx = v5418;

    // 0x141b06c4e: mov rsi, r13
    rsi = v5678;

    // 0x141b06c51: sub rsi, rdx
    rsi = t201;

    // 0x141b06c54: sub rsi, r8
    rsi = v5703;

    // 0x141b06c57: sub rsi, rax
    rsi = v5711;

    // 0x141b06c64: sub rax, rcx
    rax = t202;

    // 0x141b06c67: mov rdi, qword ptr [rsp + 0x60]
    rdi = v4431;

    // 0x141b06c70: sub rsi, rax
    rsi = v5719;

    // 0x141b06c7d: add rdx, rsi
    rdx = t203;

    // 0x141b06c80: add rcx, qword ptr [rsp + 0x28]
    rcx = t204;

    // 0x141b06c85: add rcx, rax
    rcx = v5761;

    // 0x141b06c92: add rax, rcx
    rax = t205;

    // 0x141b06c95: mov r10, qword ptr [rsp + 0x68]
    r10 = v4413;

    // 0x141b06c9e: add rax, rdx
    rax = v5779;

    // 0x141b06cb0: sub r8, r11
    r8 = t206;

    // 0x141b06cb3: mov rsi, qword ptr [rsp + 0x88]
    rsi = v5288;

    // 0x141b06cbf: add r8, r11
    r8 = v4876;

    // 0x141b06cc2: sub r9, r8
    r9 = t207;

    // 0x141b06ccf: add rax, r9
    rax = t208;

    // 0x141b06cdb: mov rax, qword ptr [rsp + 0x38]
    rax = v4982;

    // 0x141b06ce0: or rax, rsi
    rax = v5869;

    // 0x141b06cf4: imul rdx, rax
    rdx = t209;

    // 0x141b06cfd: mov rcx, rax
    rcx = v5871;

    // 0x141b06d0a: add rax, rdx
    rax = t210;

    // 0x141b06d16: mov r11, rbx
    r11 = v5361;

    // 0x141b06d19: or r11, rsi
    r11 = v5822;

    // 0x141b06d1c: mov rdx, qword ptr [rsp + 0x40]
    rdx = v4575;

    // 0x141b06d21: sub rdx, r14
    rdx = t211;

    // 0x141b06d31: imul rax, r14
    rax = t212;

    // 0x141b06d3a: mov rax, qword ptr [rsp + 0x10]
    rax = v4509;

    // 0x141b06d3f: or rax, rdi
    rax = v5973;

    // 0x141b06d42: imul rax, r14
    rax = t213;

    // 0x141b06d55: imul rbp, r14
    rbp = t214;

    // 0x141b06d59: mov rax, r11
    rax = v5932;

    // 0x141b06d60: add r14, rax
    r14 = v4130;

    // 0x141b06d63: mov rsi, qword ptr [rsp + 0x90]
    rsi = v4614;

    // 0x141b06d6b: sub rsi, r14
    rsi = t215;

    // 0x141b06d73: add rax, rsi
    rax = v6027;

    // 0x141b06d76: sub rdx, rax
    rdx = v5941;

    // 0x141b06d83: imul r9, rcx
    r9 = t216;

    // 0x141b06d91: mov rbx, r12
    rbx = v5269;

    // 0x141b06da1: mov rax, qword ptr [rsp + 0x70]
    rax = v2792;

    // 0x141b06daa: add r9, rax
    r9 = t217;

    // 0x141b06dad: sub rax, r14
    rax = t218;

    // 0x141b06db0: add rax, rcx
    rax = t219;

    // 0x141b06db7: sub rax, rsi
    rax = v6088;

    // 0x141b06dba: sub rax, rdx
    rax = v6100;

    // 0x141b06dc7: add rcx, rax
    rcx = t220;

    // 0x141b06dce: sub r12, r14
    r12 = t221;

    // 0x141b06dd1: sub r12, rsi
    r12 = v6130;

    // 0x141b06dd4: sub r12, rdx
    r12 = v6138;

    // 0x141b06dd7: sub r12, rcx
    r12 = v6146;

    // 0x141b06de4: add rax, r12
    rax = t222;

    // 0x141b06de7: add rsi, r14
    rsi = v6009;

    // 0x141b06dea: add rsi, rdx
    rsi = v6172;

    // 0x141b06ded: add rsi, rcx
    rsi = v6180;

    // 0x141b06df4: add rsi, rax
    rsi = v6188;

    // 0x141b06df7: mov rax, rsi
    rax = v6200;

    // 0x141b06dfa: mov rsi, qword ptr [rsp + 0x58]
    rsi = v2673;

    // 0x141b06dff: mov rcx, qword ptr [rsp + 8]
    rcx = v5793;

    // 0x141b06e18: mov rbx, qword ptr [rsp + 0x98]
    rbx = v4588;

    // 0x141b06e20: sub rax, rbx
    rax = t223;

    // 0x141b06e2d: add rcx, rax
    rcx = t224;

    // 0x141b06e30: mov rdx, qword ptr [rsp + 0x20]
    rdx = v4446;

    // 0x141b06e39: add rcx, rbx
    rcx = v6245;

    // 0x141b06e4a: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5982;

    // 0x141b06e4f: imul rax, rcx
    rax = t225;

    // 0x141b06e53: add rax, qword ptr [rsp + 0x40]
    rax = t226;

    // 0x141b06e62: imul rcx, rdi
    rcx = t227;

    // 0x141b06e66: add rcx, rbp
    rcx = t228;

    // 0x141b06e6d: add rcx, rax
    rcx = v6298;

    // 0x141b06e74: mov rax, qword ptr [rsp + 0xa0]
    rax = v4547;

    // 0x141b06e83: mov r10, rsi
    r10 = v6210;

    // 0x141b06e86: mov rcx, qword ptr [rsp + 0x38]
    rcx = v5888;

    // 0x141b06e8b: sub rcx, qword ptr [rsp + 0x18]
    rcx = v6358;

    // 0x141b06e9a: add rsi, rcx
    rsi = t229;

    // 0x141b06e9d: mov rdi, qword ptr [rsp]
    rdi = v5447;

    // 0x141b06ea5: sub rcx, rsi
    rcx = v6360;

    // 0x141b06eb2: add rbx, rcx
    rbx = t230;

    // 0x141b06eb9: or r15, rdi
    r15 = v6378;

    // 0x141b06ec6: mov r12, qword ptr [rsp + 0x78]
    r12 = v2846;

    // 0x141b06edd: mov rbp, qword ptr [rsp + 0xb0]
    rbp = v3658;

    // 0x141b06eec: add rbp, r11
    rbp = v6427;

    // 0x141b06ef6: add r11, rdi
    r11 = v6457;

    // 0x141b06ef9: sub r12, r11
    r12 = v6429;

    // 0x141b06eff: lea rax, [rdi + rbp]
    rax = v6441;

    // 0x141b06f03: sub r14, rdi
    r14 = v6477;

    // 0x141b06f06: mov rbp, qword ptr [rsp + 0x60]
    rbp = v4431;

    // 0x141b06f0f: add rax, r12
    rax = v6485;

    // 0x141b06f12: sub r14, r12
    r14 = v6487;

    // 0x141b06f15: mov r11, qword ptr [rsp + 0x68]
    r11 = v4413;

    // 0x141b06f1e: add r14, rax
    r14 = v6501;

    // 0x141b06f32: mov rdi, qword ptr [rsp + 0xa8]
    rdi = v4601;

    // 0x141b06f3a: imul rax, rdi
    rax = t231;

    // 0x141b06f42: add rax, rdi
    rax = v6544;

    // 0x141b06f4c: mov rax, qword ptr [rsp + 0x30]
    rax = v5515;

    // 0x141b06f58: sub r13, r8
    r13 = t232;

    // 0x141b06f5b: mov rdx, qword ptr [rsp + 0x48]
    rdx = v5854;

    // 0x141b06f60: sub r13, rdx
    r13 = v6586;

    // 0x141b06f6d: add rax, r13
    rax = t233;

    // 0x141b06f70: add r8, qword ptr [rsp + 0x28]
    r8 = t234;

    // 0x141b06f75: add r8, rdx
    r8 = v6614;

    // 0x141b06f82: add rdi, r8
    rdi = t235;

    // 0x141b06f89: add rdi, rax
    rdi = v6632;

    // 0x141b06f93: sub rcx, rbx
    rcx = v6384;

    // 0x141b06fa0: add rax, rcx
    rax = t236;

    // 0x141b06fa7: sub rcx, rax
    rcx = v6663;

    // 0x141b06fb4: add rdx, rcx
    rdx = t237;

    // 0x141b06fbb: add r9, qword ptr [rsp + 0x18]
    r9 = v6072;

    // 0x141b06fc0: add r9, rsi
    r9 = v6707;

    // 0x141b06fc3: add r9, rbx
    r9 = v6715;

    // 0x141b06fc6: add r9, rax
    r9 = v6723;

    // 0x141b06fc9: add r9, rdx
    r9 = v6731;

    // 0x141b06fd6: add rax, r9
    rax = t238;

    // 0x141b06fd9: add rax, qword ptr [rsp + 8]
    rax = t239;

    // 0x141b06fde: mov r12, r10
    r12 = v6356;

    // 0x141b06fe8: pop rbp
    rbp = v2057;

    // 0x14041a9cc: mov rsp, r12
    rsp = v6765;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6208;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6271;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6324;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6343;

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
    rax = v6523;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6554;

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
    rdx = v6573;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041a9dc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x140436905: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420ba7f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420ba804: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b062f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b06308: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141b0632e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf4f5793d5e00cf48;

    // 0x141b06335: mov qword ptr [rsp], rsi
    *(uint64_t*)0x7fff001fed78 = v2833;

    // 0x141b06372: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x83b020ebeefecb1d;

    // 0x141b06386: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x83b020ebeefecb1e;

    // 0x141b0638d: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fed80 = v2926;

    // 0x141b063a2: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fedcf = 0x13;
    *(uint8_t*)0x7fff001fedce = 0xed;
    *(uint8_t*)0x7fff001fedcd = 0x97;
    *(uint8_t*)0x7fff001fedcc = 0x93;
    *(uint8_t*)0x7fff001fedcb = 0x19;
    *(uint8_t*)0x7fff001fedca = 0x1d;
    *(uint8_t*)0x7fff001fedc9 = 0xc1;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x141b063ca: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x62566ff172ca6ce8;

    // 0x141b063d4: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001feda0 = v3008;

    // 0x141b0640b: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141b06410: mov qword ptr [rsp + 0x78], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x141b06422: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed98 = v3119;

    // 0x141b0649a: cmp ebp, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064a3: cmp esi, ebp
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064c8: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b064dc: cmp ebp, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0651e: cmp qword ptr [rsp + 0x20], r11
    *(bytes<0>*)<sym> = v3119;

    // 0x141b06527: cmp rdx, r11
    *(bytes<0>*)<sym> = v3199;

    // 0x141b06547: cmp ebx, ebp
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b065bb: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0xb7;
    *(uint8_t*)0x7fff001fee2e = 0xb7;
    *(uint8_t*)0x7fff001fee2d = 0x88;
    *(uint8_t*)0x7fff001fee2c = 0x6b;
    *(uint8_t*)0x7fff001fee2b = 0x87;
    *(uint8_t*)0x7fff001fee2a = 0xac;
    *(uint8_t*)0x7fff001fee29 = 0x83;
    *(uint64_t*)0x7fff001fee28 = v3658;

    // 0x141b0667a: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v3936;

    // 0x141b06689: mov qword ptr [rsp + 0x18], r11
    *(uint8_t*)0x7fff001fed97 = t331;
    *(uint8_t*)0x7fff001fed96 = t332;
    *(uint8_t*)0x7fff001fed95 = t333;
    *(uint8_t*)0x7fff001fed94 = t334;
    *(uint8_t*)0x7fff001fed93 = t335;
    *(uint8_t*)0x7fff001fed92 = t336;
    *(uint8_t*)0x7fff001fed91 = t337;
    *(uint64_t*)0x7fff001fed90 = v3614;

    // 0x141b066c0: mov qword ptr [rsp + 0x80], r15
    *(uint8_t*)0x7fff001fedff = t338;
    *(uint8_t*)0x7fff001fedfe = t339;
    *(uint8_t*)0x7fff001fedfd = t340;
    *(uint8_t*)0x7fff001fedfc = t341;
    *(uint8_t*)0x7fff001fedfb = t342;
    *(uint8_t*)0x7fff001fedfa = t343;
    *(uint8_t*)0x7fff001fedf9 = t344;
    *(uint64_t*)0x7fff001fedf8 = v4025;

    // 0x141b06709: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fedc0 = v4117;

    // 0x141b0680c: mov qword ptr [rsp + 0x68], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4413;

    // 0x141b06814: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4431;

    // 0x141b0681f: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4446;

    // 0x141b0683c: movzx eax, cl
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x141b0683f: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v4509;

    // 0x141b0686f: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v4547;

    // 0x141b0687a: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x99;
    *(uint8_t*)0x7fff001feda5 = 0xe2;
    *(uint8_t*)0x7fff001feda4 = 0xe9;
    *(uint8_t*)0x7fff001feda3 = 0x82;
    *(uint8_t*)0x7fff001feda2 = 0x20;
    *(uint8_t*)0x7fff001feda1 = 0x8;
    *(uint64_t*)0x7fff001feda0 = v4562;

    // 0x141b06883: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fedbf = t361;
    *(uint8_t*)0x7fff001fedbe = t362;
    *(uint8_t*)0x7fff001fedbd = t363;
    *(uint8_t*)0x7fff001fedbc = t364;
    *(uint8_t*)0x7fff001fedbb = t365;
    *(uint8_t*)0x7fff001fedba = t366;
    *(uint8_t*)0x7fff001fedb9 = t367;
    *(uint64_t*)0x7fff001fedb8 = v4575;

    // 0x141b0688c: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fee17 = t368;
    *(uint8_t*)0x7fff001fee16 = t369;
    *(uint8_t*)0x7fff001fee15 = t370;
    *(uint8_t*)0x7fff001fee14 = t371;
    *(uint8_t*)0x7fff001fee13 = t372;
    *(uint8_t*)0x7fff001fee12 = t373;
    *(uint8_t*)0x7fff001fee11 = t374;
    *(uint64_t*)0x7fff001fee10 = v4588;

    // 0x141b0689b: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v4601;

    // 0x141b068aa: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v4614;

    // 0x141b068bc: mov qword ptr [rax + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0xb7;
    *(uint8_t*)0x7fff001ff00d = 0x88;
    *(uint8_t*)0x7fff001ff00c = 0x6b;
    *(uint8_t*)0x7fff001ff00b = 0x87;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0x83;
    *(uint64_t*)0x7fff001ff008 = v3817;

    // 0x141b069e2: cmp r10, rax
    *(bytes<0>*)<sym> = t389;

    // 0x141b069ed: and eax, esi
    *(bytes<0>*)<sym> = t390;

    // 0x141b069f2: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fedb7 = t391;
    *(uint8_t*)0x7fff001fedb6 = t392;
    *(uint8_t*)0x7fff001fedb5 = t393;
    *(uint8_t*)0x7fff001fedb4 = t394;
    *(uint8_t*)0x7fff001fedb3 = t395;
    *(uint8_t*)0x7fff001fedb2 = t396;
    *(uint8_t*)0x7fff001fedb1 = t397;
    *(uint64_t*)0x7fff001fedb0 = v4982;

    // 0x141b06afe: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5288;

    // 0x141b06b7b: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5447;

    // 0x141b06bc2: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fedaf = t398;
    *(uint8_t*)0x7fff001fedae = t399;
    *(uint8_t*)0x7fff001fedad = t400;
    *(uint8_t*)0x7fff001fedac = t401;
    *(uint8_t*)0x7fff001fedab = t402;
    *(uint8_t*)0x7fff001fedaa = t403;
    *(uint8_t*)0x7fff001feda9 = t404;
    *(uint64_t*)0x7fff001feda8 = v5515;

    // 0x141b06ca1: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed87 = t405;
    *(uint8_t*)0x7fff001fed86 = t406;
    *(uint8_t*)0x7fff001fed85 = t407;
    *(uint8_t*)0x7fff001fed84 = t408;
    *(uint8_t*)0x7fff001fed83 = t409;
    *(uint8_t*)0x7fff001fed82 = t410;
    *(uint8_t*)0x7fff001fed81 = t411;
    *(uint64_t*)0x7fff001fed80 = v5793;

    // 0x141b06cd6: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5854;

    // 0x141b06cf8: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fedb7 = t412;
    *(uint8_t*)0x7fff001fedb6 = t413;
    *(uint8_t*)0x7fff001fedb5 = t414;
    *(uint8_t*)0x7fff001fedb4 = t415;
    *(uint8_t*)0x7fff001fedb3 = t416;
    *(uint8_t*)0x7fff001fedb2 = t417;
    *(uint8_t*)0x7fff001fedb1 = t418;
    *(uint64_t*)0x7fff001fedb0 = v5888;

    // 0x141b06d11: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5915;

    // 0x141b06d35: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v5958;

    // 0x141b06d46: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed8f = t426;
    *(uint8_t*)0x7fff001fed8e = t427;
    *(uint8_t*)0x7fff001fed8d = t428;
    *(uint8_t*)0x7fff001fed8c = t429;
    *(uint8_t*)0x7fff001fed8b = t430;
    *(uint8_t*)0x7fff001fed8a = t431;
    *(uint8_t*)0x7fff001fed89 = t432;
    *(uint64_t*)0x7fff001fed88 = v5982;

    // 0x141b06e04: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v6212;

    // 0x141b06e07: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v6208;

    // 0x141b06e3c: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v6271;

    // 0x141b06e70: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t454;
    *(uint8_t*)0x7fff001fee96 = t455;
    *(uint8_t*)0x7fff001fee95 = t456;
    *(uint8_t*)0x7fff001fee94 = t457;
    *(uint8_t*)0x7fff001fee93 = t458;
    *(uint8_t*)0x7fff001fee92 = t459;
    *(uint8_t*)0x7fff001fee91 = t460;
    *(uint64_t*)0x7fff001fee90 = v6324;

    // 0x141b06e7c: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
    *(uint64_t*)0x7fff001feec8 = v6343;

    // 0x141b06f21: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xb7;
    *(uint8_t*)0x7fff001fef36 = 0xb7;
    *(uint8_t*)0x7fff001fef35 = 0x88;
    *(uint8_t*)0x7fff001fef34 = 0x6b;
    *(uint8_t*)0x7fff001fef33 = 0x87;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0x83;
    *(uint64_t*)0x7fff001fef30 = v6523;

    // 0x141b06f45: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v6554;

    // 0x141b06f51: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v6573;

    // 0x141b06f8c: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v6644;

    // 0x14041a9cf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x14041a9d4;

    // 0x14041a9dc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x14041a9e0;

    // 0xb7b7886b87ac9c72: add byte ptr [rax], al
    *(uint8_t*)0xb7b7886b87ac83ea = 0x12;
```
