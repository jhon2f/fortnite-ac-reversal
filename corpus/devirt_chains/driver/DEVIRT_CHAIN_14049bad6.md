# Devirtualized pseudocode — chain driver_14049bad6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049bad6` |
| seed | `0xe30e2b89516ce363` |
| insns_emulated | `3600` |
| expected_insns | `731` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x746691f3c4e21c2f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 731 |
| raw mem_writes | 6502 |
| stmts after lifting | 1757 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0xf0a29daaeafaa550
   rcx = 0x3b993a4730f6dac5
   rdx = 0x746691f3c4e20677
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x746691f3c4e21c31
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2794)
    t2 = (v2928 ^ v2403)
    t3 = (v2975 + v2956)
    t4 = (v3986 ^ v3984)
    t5 = (v3988 * v3984)
    t6 = (v3999 >> 0x3c)
    t7 = (v4008 >> 0x20)
    t8 = (v4010 >> (zext<64>(extract<7:0>(v4001)) & 0x3f))
    t9 = (v4026 ^ v4024)
   t10 = (v4028 * v4024)
   t11 = (v4039 >> 0x3c)
   t12 = (v4048 >> 0x20)
   t13 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
   t14 = (v4017 ^ v3995)
   t15 = (v4064 * v3984)
   t16 = (v4057 ^ v4035)
   t17 = (v4075 * v4024)
   t18 = (v4088 ^ v4086)
   t19 = (v4090 * v4086)
   t20 = (v4101 >> 0x3c)
   t21 = (v4110 >> 0x20)
   t22 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t23 = (v4119 ^ v4097)
   t24 = (v4126 * v4086)
   t25 = (v4133 ^ v4082)
   t26 = (v4146 ^ v4144)
   t27 = (v4148 * v4144)
   t28 = (v4159 >> 0x3c)
   t29 = (v4168 >> 0x20)
   t30 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t31 = (v4184 ^ v4137)
   t32 = (v4177 ^ v4155)
   t33 = (v4193 * v4144)
   t34 = (v4200 ^ v4082)
   t35 = (v4211 ^ v4204)
   t36 = (v4071 ^ v4082)
   t37 = (v4238 + v4220)
   t38 = (v4213 | v4186)
   t39 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t40 = (v4266 ^ v4264)
   t41 = (v4268 * v4264)
   t42 = (v4279 >> 0x3c)
   t43 = (v4288 >> 0x20)
   t44 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t45 = (v4297 ^ v4275)
   t46 = (v4304 * v4264)
   t47 = (v4311 ^ v4082)
   t48 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4336)
   t50 = (v4359 ^ v4357)
   t51 = (v4361 * v4357)
   t52 = (v4372 >> 0x3c)
   t53 = (v4381 >> 0x20)
   t54 = (v4383 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t55 = (v4399 ^ v4397)
   t56 = (v4401 * v4397)
   t57 = (v4412 >> 0x3c)
   t58 = (v4421 >> 0x20)
   t59 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t60 = (v4390 ^ v4368)
   t61 = (v4437 * v4357)
   t62 = (v4430 ^ v4408)
   t63 = (v4448 * v4397)
   t64 = (v4444 ^ v4455)
   t65 = (v4466 ^ v4459)
   t66 = (v4477 ^ v4475)
   t67 = (v4479 * v4475)
   t68 = (v4490 >> 0x3c)
   t69 = (v4499 >> 0x20)
   t70 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t71 = (v4508 ^ v4486)
   t72 = (v4515 * v4475)
   t73 = (v4522 ^ v4455)
   t74 = (v4533 ^ v4526)
   t75 = (v4240 * v4344)
   t76 = (v4568 - v4542)
   t77 = (v4535 | v4468)
   t78 = concat(extract<63:8>(v4408), ((v4587 == 1) ? 0x1 : 0x0))
   t79 = (v4593 ^ v4591)
   t80 = (v4595 * v4591)
   t81 = (v4606 >> 0x3c)
   t82 = (v4615 >> 0x20)
   t83 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t84 = (v4624 ^ v4602)
   t85 = (v4631 * v4591)
   t86 = concat(0x0, (0x1 & ((v4587 == 1) ? 0x1 : 0x0)))
   t87 = (v4638 ^ v4455)
   t88 = concat(0x0, ((v4671 == 1) ? 0x1 : 0x0))
   t89 = (v3815 ^ v4677)
   t90 = (v4679 * v4677)
   t91 = (v4690 >> 0x3c)
   t92 = (v4699 >> 0x20)
   t93 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
   t94 = zext<?>(v4716)
   t95 = zext<?>(v4719)
   t96 = (v4708 ^ v4686)
   t97 = (v4738 * v4677)
   t98 = (v4745 ^ v4455)
   t99 = (v4578 + v4542)
  t100 = (v4749 - v4756)
  t101 = (v4772 + v4764)
  t102 = (v4774 * v4720)
  t103 = (v4782 + v4756)
  t104 = (v4992 - v4786)
  t105 = (v5196 - v4786)
  t106 = (v5198 - v5015)
  t107 = (v5214 + v5206)
  t108 = (v5226 ^ v5224)
  t109 = (v5228 * v5224)
  t110 = (v5239 >> 0x3c)
  t111 = (v5248 >> 0x20)
  t112 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
  t113 = (v5257 ^ v5235)
  t114 = (v5273 ^ v5271)
  t115 = (v5275 * v5271)
  t116 = (v5286 >> 0x3c)
  t117 = (v5295 >> 0x20)
  t118 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
  t119 = (v5264 * v5224)
  t120 = (v5304 ^ v5282)
  t121 = (v5315 * v5271)
  t122 = (v5322 ^ v5311)
  t123 = (v5335 ^ v5333)
  t124 = (v5337 * v5333)
  t125 = (v5348 >> 0x3c)
  t126 = (v5357 >> 0x20)
  t127 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t128 = (v5373 ^ v5326)
  t129 = (v5366 ^ v5344)
  t130 = (v5382 * v5333)
  t131 = (v5389 ^ v5311)
  t132 = (v5400 ^ v5393)
  t133 = (v5402 | v5375)
  t134 = (v5418 ^ v5416)
  t135 = (v5420 * v5416)
  t136 = (v5431 >> 0x3c)
  t137 = (v5440 >> 0x20)
  t138 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
  t139 = (v5449 ^ v5427)
  t140 = (v5456 * v5416)
  t141 = (v5463 ^ v5311)
  t142 = (v5474 ^ v5467)
  t143 = (v5498 + v4786)
  t144 = (v5508 - v5500)
  t145 = (v5476 | v5409)
  t146 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
  t147 = (v5551 - v3800)
  t148 = (v5561 | v4550)
  t149 = (v5563 | v4720)
  t150 = (v5553 * v5570)
  t151 = (v5588 + v3800)
  t152 = (v5628 ^ v5630)
  t153 = (v5632 * v5630)
  t154 = (v5643 >> 0x3c)
  t155 = (v5652 >> 0x20)
  t156 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
  t157 = zext<?>(v5668)
  t158 = (v5661 ^ v5639)
  t159 = (v5676 * v5630)
  t160 = (v5683 ^ v5311)
  t161 = (v5687 - v4786)
  t162 = (v5694 - v5015)
  t163 = (v5710 - v5531)
  t164 = (v5726 + v5718)
  t165 = (v5500 + v3774)
  t166 = (v5736 + v5531)
  t167 = (v5752 + v5744)
  t168 = (v5728 * v5669)
  t169 = (v5754 + v5762)
  t170 = (v5797 * v4337)
  t171 = (v5814 + v5799)
  t172 = (v5799 - v5818)
  t173 = (v5872 + v5864)
  t174 = (v5874 * v4720)
  t175 = (v5864 - v5882)
  t176 = (v5894 + v5886)
  t177 = (v5886 - v5904)
  t178 = (v5814 + v5908)
  t179 = (v5941 - v5948)
  t180 = (v5958 + v5950)
  t181 = (v5976 + v5968)
  t182 = (v5968 - v5988)
  t183 = (v6000 + v5992)
  t184 = (v6002 * v5669)
  t185 = (v6014 | v5986)
  t186 = (v6027 - v5948)
  t187 = (v6029 - v6023)
  t188 = (v6023 + v5948)
  t189 = (v6037 * v6016)
  t190 = (v6045 + v6053)
  t191 = (v6091 * v6093)
  t192 = (v6093 | v4720)
  t193 = (v5842 | v6016)
  t194 = (v6099 | v6106)
  t195 = (v6124 * v6113)
  t196 = (v6132 + v6122)
  t197 = (v6164 - v6157)
  t198 = (v6166 * v5570)
  t199 = (v2956 + v3800)
  t200 = (v6178 - v6157)
  t201 = (v6180 - v6174)
  t202 = (v6202 - v6174)
  t203 = (v6210 - v6196)
  t204 = (v6218 * v6016)
  t205 = (v6232 + v6174)
  t206 = (v6240 + v6196)
  t207 = (v6256 + v6248)
  t208 = (v6258 + v6230)
  t209 = (v6287 + v6285)
  t210 = (v6297 - v6289)
  t211 = (v6311 + v6289)
  t212 = (v6313 + v6307)
  t213 = (v6095 + v3802)
  t214 = (v6369 + v5818)
  t215 = (v6377 + v5882)
  t216 = (v6385 + v5904)
  t217 = (v6401 + v5988)
  t218 = (v6409 + v6010)
  t219 = (v6425 + v6417)
  t220 = (v6427 + v5766)
  t221 = (v6585 * v6583)
  t222 = (v6591 >> 0x20)
  t223 = (v6600 >> 0x3c)
  t224 = (v6593 >> (zext<64>(extract<7:0>(v6602)) & 0x3f))
  t225 = (v6609 ^ v6587)
  t226 = (v6616 * v6583)
  t227 = (v6623 ^ v6581)
  t228 = concat(extract<63:8>(v6521), vip_ctx_208)
  t229 = (v6638 * v6627)
  t230 = (v6644 ^ v6581)
  t231 = (v6646 ^ v6640)
  t232 = (v6660 * v6627)
  t233 = (v6666 - v6662)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2050)
  t242 = extract<55:48>(v2050)
  t243 = extract<47:40>(v2050)
  t244 = extract<39:32>(v2050)
  t245 = extract<31:24>(v2050)
  t246 = extract<23:16>(v2050)
  t247 = extract<15:8>(v2050)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2058)
  t256 = extract<55:48>(v2058)
  t257 = extract<47:40>(v2058)
  t258 = extract<39:32>(v2058)
  t259 = extract<31:24>(v2058)
  t260 = extract<23:16>(v2058)
  t261 = extract<15:8>(v2058)
  t262 = extract<63:56>(v2056)
  t263 = extract<55:48>(v2056)
  t264 = extract<47:40>(v2056)
  t265 = extract<39:32>(v2056)
  t266 = extract<31:24>(v2056)
  t267 = extract<23:16>(v2056)
  t268 = extract<15:8>(v2056)
  t269 = extract<63:56>(v2051)
  t270 = extract<55:48>(v2051)
  t271 = extract<47:40>(v2051)
  t272 = extract<39:32>(v2051)
  t273 = extract<31:24>(v2051)
  t274 = extract<23:16>(v2051)
  t275 = extract<15:8>(v2051)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2055)
  t284 = extract<55:48>(v2055)
  t285 = extract<47:40>(v2055)
  t286 = extract<39:32>(v2055)
  t287 = extract<31:24>(v2055)
  t288 = extract<23:16>(v2055)
  t289 = extract<15:8>(v2055)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2403)
  t298 = extract<55:48>(v2403)
  t299 = extract<47:40>(v2403)
  t300 = extract<39:32>(v2403)
  t301 = extract<31:24>(v2403)
  t302 = extract<23:16>(v2403)
  t303 = extract<15:8>(v2403)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v2794)
  t319 = extract<55:48>(v2794)
  t320 = extract<47:40>(v2794)
  t321 = extract<39:32>(v2794)
  t322 = extract<31:24>(v2794)
  t323 = extract<23:16>(v2794)
  t324 = extract<15:8>(v2794)
  t325 = extract<63:56>(v2902)
  t326 = extract<55:48>(v2902)
  t327 = extract<47:40>(v2902)
  t328 = extract<39:32>(v2902)
  t329 = extract<31:24>(v2902)
  t330 = extract<23:16>(v2902)
  t331 = extract<15:8>(v2902)
  t332 = extract<63:56>(v2936)
  t333 = extract<55:48>(v2936)
  t334 = extract<47:40>(v2936)
  t335 = extract<39:32>(v2936)
  t336 = extract<31:24>(v2936)
  t337 = extract<23:16>(v2936)
  t338 = extract<15:8>(v2936)
  t339 = extract<63:56>(v2977)
  t340 = extract<55:48>(v2977)
  t341 = extract<47:40>(v2977)
  t342 = extract<39:32>(v2977)
  t343 = extract<31:24>(v2977)
  t344 = extract<23:16>(v2977)
  t345 = extract<15:8>(v2977)
  t346 = extract<63:56>(v3787)
  t347 = extract<55:48>(v3787)
  t348 = extract<47:40>(v3787)
  t349 = extract<39:32>(v3787)
  t350 = extract<31:24>(v3787)
  t351 = extract<23:16>(v3787)
  t352 = extract<15:8>(v3787)
  t353 = extract<63:56>(v4220)
  t354 = extract<55:48>(v4220)
  t355 = extract<47:40>(v4220)
  t356 = extract<39:32>(v4220)
  t357 = extract<31:24>(v4220)
  t358 = extract<23:16>(v4220)
  t359 = extract<15:8>(v4220)
  t360 = (v4315 - v4322)
  t361 = (extract<31:0>(v4334) & extract<31:0>(v4262))
  t362 = extract<63:56>(v4337)
  t363 = extract<55:48>(v4337)
  t364 = extract<47:40>(v4337)
  t365 = extract<39:32>(v4337)
  t366 = extract<31:24>(v4336)
  t367 = extract<23:16>(v4336)
  t368 = extract<15:8>(v4336)
  t369 = (v4649 - v4656)
  t370 = (0x1 & ((v4587 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v4715)
  t372 = (extract<31:0>(v4675) & v4716)
  t373 = extract<63:56>(v4720)
  t374 = extract<55:48>(v4720)
  t375 = extract<47:40>(v4720)
  t376 = extract<39:32>(v4720)
  t377 = extract<31:24>(v4719)
  t378 = extract<23:16>(v4719)
  t379 = extract<15:8>(v4719)
  t380 = extract<63:56>(v5570)
  t381 = extract<55:48>(v5570)
  t382 = extract<47:40>(v5570)
  t383 = extract<39:32>(v5570)
  t384 = extract<31:24>(v5570)
  t385 = extract<23:16>(v5570)
  t386 = extract<15:8>(v5570)
  t387 = extract<63:56>(v5592)
  t388 = extract<55:48>(v5592)
  t389 = extract<47:40>(v5592)
  t390 = extract<39:32>(v5592)
  t391 = extract<31:24>(v5592)
  t392 = extract<23:16>(v5592)
  t393 = extract<15:8>(v5592)
  t394 = extract<63:56>((v2956 + v3800))
  t395 = extract<55:48>((v2956 + v3800))
  t396 = extract<47:40>((v2956 + v3800))
  t397 = extract<39:32>((v2956 + v3800))
  t398 = extract<31:24>((v2956 + v3800))
  t399 = extract<23:16>((v2956 + v3800))
  t400 = extract<15:8>((v2956 + v3800))
  t401 = (extract<31:0>(v5549) & 0x1)
  t402 = extract<63:56>(v5766)
  t403 = extract<55:48>(v5766)
  t404 = extract<47:40>(v5766)
  t405 = extract<39:32>(v5766)
  t406 = extract<31:24>(v5766)
  t407 = extract<23:16>(v5766)
  t408 = extract<15:8>(v5766)
  t409 = extract<63:56>(v5818)
  t410 = extract<55:48>(v5818)
  t411 = extract<47:40>(v5818)
  t412 = extract<39:32>(v5818)
  t413 = extract<31:24>(v5818)
  t414 = extract<23:16>(v5818)
  t415 = extract<15:8>(v5818)
  t416 = extract<63:56>(v6067)
  t417 = extract<55:48>(v6067)
  t418 = extract<47:40>(v6067)
  t419 = extract<39:32>(v6067)
  t420 = extract<31:24>(v6067)
  t421 = extract<23:16>(v6067)
  t422 = extract<15:8>(v6067)
  t423 = extract<63:56>(v6057)
  t424 = extract<55:48>(v6057)
  t425 = extract<47:40>(v6057)
  t426 = extract<39:32>(v6057)
  t427 = extract<31:24>(v6057)
  t428 = extract<23:16>(v6057)
  t429 = extract<15:8>(v6057)
  t430 = extract<63:56>(v6136)
  t431 = extract<55:48>(v6136)
  t432 = extract<47:40>(v6136)
  t433 = extract<39:32>(v6136)
  t434 = extract<31:24>(v6136)
  t435 = extract<23:16>(v6136)
  t436 = extract<15:8>(v6136)
  t437 = extract<63:56>(v6266)
  t438 = extract<55:48>(v6266)
  t439 = extract<47:40>(v6266)
  t440 = extract<39:32>(v6266)
  t441 = extract<31:24>(v6266)
  t442 = extract<23:16>(v6266)
  t443 = extract<15:8>(v6266)
  t444 = extract<63:56>(v6321)
  t445 = extract<55:48>(v6321)
  t446 = extract<47:40>(v6321)
  t447 = extract<39:32>(v6321)
  t448 = extract<31:24>(v6321)
  t449 = extract<23:16>(v6321)
  t450 = extract<15:8>(v6321)
  t451 = extract<63:56>(v6491)
  t452 = extract<55:48>(v6491)
  t453 = extract<47:40>(v6491)
  t454 = extract<39:32>(v6491)
  t455 = extract<31:24>(v6491)
  t456 = extract<23:16>(v6491)
  t457 = extract<15:8>(v6491)
  t458 = extract<63:56>(v6521)
  t459 = extract<55:48>(v6521)
  t460 = extract<47:40>(v6521)
  t461 = extract<39:32>(v6521)
  t462 = extract<31:24>(v6521)
  t463 = extract<23:16>(v6521)
  t464 = extract<15:8>(v6521)
  t465 = extract<7:0>(v6662)
  t466 = (0x2 * extract<7:0>(v6662))
  t467 = (0x3 * extract<7:0>(v6662))
  t468 = (0x4 * extract<7:0>(v6662))
  t469 = (0x5 * extract<7:0>(v6662))
  t470 = (0x6 * extract<7:0>(v6662))
  t471 = (0x7 * extract<7:0>(v6662))
  t472 = (0x8 * extract<7:0>(v6662))
  t473 = (0x9 * extract<7:0>(v6662))
  t474 = (0xa * extract<7:0>(v6662))
  t475 = (0xb * extract<7:0>(v6662))
  t476 = (0xc * extract<7:0>(v6662))
  t477 = (0xd * extract<7:0>(v6662))
  t478 = (0xe * extract<7:0>(v6662))
  t479 = (0xf * extract<7:0>(v6662))
  t480 = (0x10 * extract<7:0>(v6662))
  t481 = (0x11 * extract<7:0>(v6662))
  t482 = (0x12 * extract<7:0>(v6662))
  t483 = (0x13 * extract<7:0>(v6662))
  t484 = (0x14 * extract<7:0>(v6662))
  t485 = (0x15 * extract<7:0>(v6662))
  t486 = (0x16 * extract<7:0>(v6662))
  t487 = (0x17 * extract<7:0>(v6662))
  t488 = (0x18 * extract<7:0>(v6662))
  t489 = (0x19 * extract<7:0>(v6662))
  t490 = (0x1a * extract<7:0>(v6662))
  t491 = (0x1b * extract<7:0>(v6662))
  t492 = (0x1c * extract<7:0>(v6662))
  t493 = (0x1d * extract<7:0>(v6662))
  t494 = (0x1e * extract<7:0>(v6662))
  t495 = (0x1f * extract<7:0>(v6662))
  t496 = (0x20 * extract<7:0>(v6662))
  t497 = (0x21 * extract<7:0>(v6662))
  t498 = (0x22 * extract<7:0>(v6662))
  t499 = (0x23 * extract<7:0>(v6662))
  t500 = (0x24 * extract<7:0>(v6662))
  t501 = (0x25 * extract<7:0>(v6662))
  t502 = (0x26 * extract<7:0>(v6662))
  t503 = (0x27 * extract<7:0>(v6662))
  t504 = (0x28 * extract<7:0>(v6662))
  t505 = (0x29 * extract<7:0>(v6662))
  t506 = (0x2a * extract<7:0>(v6662))
  t507 = (0x2b * extract<7:0>(v6662))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423357d5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14160caad: mov rbp, rsp
    rbp = v2770;

    // 0x14160cab7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14160cabf: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14160cacb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14160cada: mov rcx, rax
    rcx = v2809;

    // 0x14160cadd: sub rcx, rdx
    rcx = t1;

    // 0x14160cb26: imul rdx, rcx
    rdx = v2813;

    // 0x14160cb48: xor rdx, qword ptr [r12 + 0x150]
    rdx = t2;

    // 0x14160cb68: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14160cb70: add rdx, rcx
    rdx = t3;

    // 0x14160cbae: mov rdx, r10
    rdx = v3054;

    // 0x14160cbcf: imul r10, rdx
    r10 = v3098;

    // 0x14160cbf3: imul rcx, r9
    rcx = v3137;

    // 0x14160cc1d: imul rdx, r8
    rdx = v3176;

    // 0x14160cc28: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14160cc35: mov r15, r13
    r15 = v3223;

    // 0x14160cc4d: mov r14, r9
    r14 = v3261;

    // 0x14160cc5f: add r14, rax
    r14 = v3274;

    // 0x14160cc69: mov rsi, r8
    rsi = v3297;

    // 0x14160cc70: add rsi, r14
    rsi = v3289;

    // 0x14160cc77: mov r12, r14
    r12 = v3289;

    // 0x14160ccb6: mov rcx, rsi
    rcx = v3310;

    // 0x14160cd27: mov rax, qword ptr [rbp - 0x40]
    rax = v3223;

    // 0x14160cd3f: mov rdx, rdi
    rdx = v3340;

    // 0x14160cd84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x14160cd88: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x14160cd8f: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x14160cd97: mov r13, qword ptr [rsi + 0x50]
    r13 = v2054;

    // 0x14160cd9b: mov r10, qword ptr [rsi + 0xc0]
    r10 = v2390;

    // 0x14160cda9: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x14160cdb0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x14160cdb4: mov r11, qword ptr [rbp - 8]
    r11 = v2902;

    // 0x14160cde8: mov rdi, rcx
    rdi = v3887;

    // 0x14160cdef: imul rsi, qword ptr [rbp - 0x30]
    rsi = v3894;

    // 0x14160cdfe: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x14160ce1e: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3956;

    // 0x14160ce23: add rdx, rsi
    rdx = v3972;

    // 0x14160ce30: mov r8, rax
    r8 = v3815;

    // 0x14160ce33: xor r8, rdi
    r8 = t4;

    // 0x14160ce36: imul r8, rdi
    r8 = t5;

    // 0x14160ce3a: mov rcx, r8
    rcx = v3995;

    // 0x14160ce3d: shr rcx, 0x3c
    rcx = t6;

    // 0x14160ce41: mov r11, r8
    r11 = v3995;

    // 0x14160ce44: shr r11, 0x20
    r11 = t7;

    // 0x14160ce48: shr r11, cl
    r11 = t8;

    // 0x14160ce55: mov r10, rax
    r10 = v3815;

    // 0x14160ce58: xor r10, r9
    r10 = t9;

    // 0x14160ce5b: imul r10, r9
    r10 = t10;

    // 0x14160ce5f: mov rcx, r10
    rcx = v4035;

    // 0x14160ce62: shr rcx, 0x3c
    rcx = t11;

    // 0x14160ce66: mov rsi, r10
    rsi = v4035;

    // 0x14160ce69: shr rsi, 0x20
    rsi = t12;

    // 0x14160ce6d: shr rsi, cl
    rsi = t13;

    // 0x14160ce70: xor r11, r8
    r11 = t14;

    // 0x14160ce73: imul r11, rdi
    r11 = t15;

    // 0x14160ce77: xor rsi, r10
    rsi = t16;

    // 0x14160ce7a: imul rsi, r9
    rsi = t17;

    // 0x14160ce88: mov r9, rax
    r9 = v3815;

    // 0x14160ce8b: xor r9, r8
    r9 = t18;

    // 0x14160ce8e: imul r9, r8
    r9 = t19;

    // 0x14160ce92: mov rcx, r9
    rcx = v4097;

    // 0x14160ce95: shr rcx, 0x3c
    rcx = t20;

    // 0x14160ce99: mov rdi, r9
    rdi = v4097;

    // 0x14160ce9c: shr rdi, 0x20
    rdi = t21;

    // 0x14160cea0: shr rdi, cl
    rdi = t22;

    // 0x14160cea3: xor rdi, r9
    rdi = t23;

    // 0x14160cea6: imul rdi, r8
    rdi = t24;

    // 0x14160ceaa: xor rdi, rsi
    rdi = t25;

    // 0x14160ceb7: mov r9, rax
    r9 = v3815;

    // 0x14160ceba: xor r9, r8
    r9 = t26;

    // 0x14160cebd: imul r9, r8
    r9 = t27;

    // 0x14160cec1: mov rcx, r9
    rcx = v4155;

    // 0x14160cec4: shr rcx, 0x3c
    rcx = t28;

    // 0x14160cec8: mov r10, r9
    r10 = v4155;

    // 0x14160cecb: shr r10, 0x20
    r10 = t29;

    // 0x14160cecf: shr r10, cl
    r10 = t30;

    // 0x14160cedc: xor rcx, rdi
    rcx = t31;

    // 0x14160cedf: xor r10, r9
    r10 = t32;

    // 0x14160cee2: imul r10, r8
    r10 = t33;

    // 0x14160cee6: xor r10, rsi
    r10 = t34;

    // 0x14160cef3: xor r8, r10
    r8 = t35;

    // 0x14160cef6: xor r11, rsi
    r11 = t36;

    // 0x14160cf07: add rdi, r11
    rdi = t37;

    // 0x14160cf0c: or r8, rcx
    r8 = t38;

    // 0x14160cf0f: sete bl
    rbx = t39;

    // 0x14160cf1c: mov r9, rax
    r9 = v3815;

    // 0x14160cf1f: xor r9, r8
    r9 = t40;

    // 0x14160cf22: imul r9, r8
    r9 = t41;

    // 0x14160cf26: mov rcx, r9
    rcx = v4275;

    // 0x14160cf29: shr rcx, 0x3c
    rcx = t42;

    // 0x14160cf2d: mov r10, r9
    r10 = v4275;

    // 0x14160cf30: shr r10, 0x20
    r10 = t43;

    // 0x14160cf34: shr r10, cl
    r10 = t44;

    // 0x14160cf37: xor r10, r9
    r10 = t45;

    // 0x14160cf3a: imul r10, r8
    r10 = t46;

    // 0x14160cf3e: xor r10, rsi
    r10 = t47;

    // 0x14160cf53: sete cl
    rcx = t48;

    // 0x14160cf56: and ecx, ebx
    rcx = t49;

    // 0x14160cf58: mov r15, rcx
    r15 = v4337;

    // 0x14160cf69: mov r10, rax
    r10 = v3815;

    // 0x14160cf6c: xor r10, r9
    r10 = t50;

    // 0x14160cf6f: imul r10, r9
    r10 = t51;

    // 0x14160cf73: mov rcx, r10
    rcx = v4368;

    // 0x14160cf76: shr rcx, 0x3c
    rcx = t52;

    // 0x14160cf7a: mov rsi, r10
    rsi = v4368;

    // 0x14160cf7d: shr rsi, 0x20
    rsi = t53;

    // 0x14160cf81: shr rsi, cl
    rsi = t54;

    // 0x14160cf8e: mov rbx, rax
    rbx = v3815;

    // 0x14160cf91: xor rbx, r11
    rbx = t55;

    // 0x14160cf94: imul rbx, r11
    rbx = t56;

    // 0x14160cf98: mov rcx, rbx
    rcx = v4408;

    // 0x14160cf9b: shr rcx, 0x3c
    rcx = t57;

    // 0x14160cf9f: mov r8, rbx
    r8 = v4408;

    // 0x14160cfa2: shr r8, 0x20
    r8 = t58;

    // 0x14160cfa6: shr r8, cl
    r8 = t59;

    // 0x14160cfa9: xor rsi, r10
    rsi = t60;

    // 0x14160cfac: imul rsi, r9
    rsi = t61;

    // 0x14160cfb0: xor r8, rbx
    r8 = t62;

    // 0x14160cfb3: imul r8, r11
    r8 = t63;

    // 0x14160cfb7: xor rsi, r8
    rsi = t64;

    // 0x14160cfc4: xor r9, rsi
    r9 = t65;

    // 0x14160cfd1: mov r10, rax
    r10 = v3815;

    // 0x14160cfd4: xor r10, rsi
    r10 = t66;

    // 0x14160cfd7: imul r10, rsi
    r10 = t67;

    // 0x14160cfdb: mov rcx, r10
    rcx = v4486;

    // 0x14160cfde: shr rcx, 0x3c
    rcx = t68;

    // 0x14160cfe2: mov r11, r10
    r11 = v4486;

    // 0x14160cfe5: shr r11, 0x20
    r11 = t69;

    // 0x14160cfe9: shr r11, cl
    r11 = t70;

    // 0x14160cfec: xor r11, r10
    r11 = t71;

    // 0x14160cfef: imul r11, rsi
    r11 = t72;

    // 0x14160cff3: xor r11, r8
    r11 = t73;

    // 0x14160d000: xor rcx, r11
    rcx = t74;

    // 0x14160d003: imul rdi, r15
    rdi = t75;

    // 0x14160d00a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3054;

    // 0x14160d01f: sub rsi, rdi
    rsi = t76;

    // 0x14160d022: imul rsi, r10
    rsi = v4570;

    // 0x14160d026: or rcx, r9
    rcx = t77;

    // 0x14160d029: sete bl
    rbx = t78;

    // 0x14160d036: mov r10, rax
    r10 = v3815;

    // 0x14160d039: xor r10, r9
    r10 = t79;

    // 0x14160d03c: imul r10, r9
    r10 = t80;

    // 0x14160d040: mov rcx, r10
    rcx = v4602;

    // 0x14160d043: shr rcx, 0x3c
    rcx = t81;

    // 0x14160d047: mov r11, r10
    r11 = v4602;

    // 0x14160d04a: shr r11, 0x20
    r11 = t82;

    // 0x14160d04e: shr r11, cl
    r11 = t83;

    // 0x14160d051: xor r11, r10
    r11 = t84;

    // 0x14160d054: imul r11, r9
    r11 = t85;

    // 0x14160d058: and r15b, bl
    r15 = t86;

    // 0x14160d05b: xor r11, r8
    r11 = t87;

    // 0x14160d06e: sete r9b
    r9 = t88;

    // 0x14160d072: mov rbx, r9
    rbx = v4673;

    // 0x14160d07f: xor rax, r9
    rax = t89;

    // 0x14160d082: imul rax, r9
    rax = t90;

    // 0x14160d086: mov rcx, rax
    rcx = v4686;

    // 0x14160d089: shr rcx, 0x3c
    rcx = t91;

    // 0x14160d08d: mov r11, rax
    r11 = v4686;

    // 0x14160d090: shr r11, 0x20
    r11 = t92;

    // 0x14160d094: shr r11, cl
    r11 = t93;

    // 0x14160d097: movzx ecx, r15b
    rcx = t94;

    // 0x14160d09b: and ebx, ecx
    rbx = t95;

    // 0x14160d0a1: xor r11, rax
    r11 = t96;

    // 0x14160d0a4: imul r11, r9
    r11 = t97;

    // 0x14160d0a8: xor r11, r8
    r11 = t98;

    // 0x14160d0ab: add rsi, rdi
    rsi = t99;

    // 0x14160d0ae: sub r11, rsi
    r11 = t100;

    // 0x14160d0bb: add r10, r11
    r10 = t101;

    // 0x14160d0be: imul r10, rbx
    r10 = t102;

    // 0x14160d0c2: add r10, rsi
    r10 = t103;

    // 0x14160d0cf: mov r11, qword ptr [rbp - 0x40]
    r11 = v3223;

    // 0x14160d0d3: mov rax, r11
    rax = v4796;

    // 0x14160d0d6: xor rax, rdi
    rax = v4794;

    // 0x14160d0dd: mov rcx, rax
    rcx = v4807;

    // 0x14160d0e4: mov rsi, rax
    rsi = v4807;

    // 0x14160d0eb: shr rsi, cl
    rsi = v4822;

    // 0x14160d0fb: mov r9, r11
    r9 = v4796;

    // 0x14160d0fe: xor r9, r8
    r9 = v4843;

    // 0x14160d105: mov rcx, r9
    rcx = v4854;

    // 0x14160d10c: mov rax, r9
    rax = v4854;

    // 0x14160d12e: mov r8, r11
    r8 = v4796;

    // 0x14160d131: xor r8, rdi
    r8 = v4905;

    // 0x14160d138: mov rcx, r8
    rcx = v4916;

    // 0x14160d13f: mov r9, r8
    r9 = v4916;

    // 0x14160d170: mov r9, qword ptr [rbp - 0x30]
    r9 = v2857;

    // 0x14160d181: sub rbx, r10
    rbx = t104;

    // 0x14160d18c: imul rbx, rdi
    rbx = v4994;

    // 0x14160d1a1: mov r8, r11
    r8 = v4796;

    // 0x14160d1a4: mov r15, r11
    r15 = v4796;

    // 0x14160d1a7: xor r8, rdi
    r8 = v5028;

    // 0x14160d1ae: mov rcx, r8
    rcx = v5041;

    // 0x14160d1b5: mov r11, r8
    r11 = v5041;

    // 0x14160d1c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v3204;

    // 0x14160d203: mov rsi, r15
    rsi = v5032;

    // 0x14160d206: xor rsi, rdx
    rsi = v5138;

    // 0x14160d20d: mov rcx, rsi
    rcx = v5149;

    // 0x14160d214: mov rdi, rsi
    rdi = v5149;

    // 0x14160d228: mov rax, rdi
    rax = v5189;

    // 0x14160d22b: sub rax, r10
    rax = t105;

    // 0x14160d22e: sub rax, rbx
    rax = t106;

    // 0x14160d23b: add r11, rax
    r11 = t107;

    // 0x14160d248: mov rsi, r13
    rsi = v3800;

    // 0x14160d24b: xor rsi, rdx
    rsi = t108;

    // 0x14160d24e: imul rsi, rdx
    rsi = t109;

    // 0x14160d252: mov rcx, rsi
    rcx = v5235;

    // 0x14160d255: shr rcx, 0x3c
    rcx = t110;

    // 0x14160d259: mov rax, rsi
    rax = v5235;

    // 0x14160d25c: shr rax, 0x20
    rax = t111;

    // 0x14160d260: shr rax, cl
    rax = t112;

    // 0x14160d263: xor rax, rsi
    rax = t113;

    // 0x14160d270: mov r14, r13
    r14 = v3800;

    // 0x14160d273: xor r14, r8
    r14 = t114;

    // 0x14160d276: imul r14, r8
    r14 = t115;

    // 0x14160d27a: mov rcx, r14
    rcx = v5282;

    // 0x14160d27d: shr rcx, 0x3c
    rcx = t116;

    // 0x14160d281: mov rsi, r14
    rsi = v5282;

    // 0x14160d284: shr rsi, 0x20
    rsi = t117;

    // 0x14160d288: shr rsi, cl
    rsi = t118;

    // 0x14160d28b: imul rax, rdx
    rax = t119;

    // 0x14160d28f: xor rsi, r14
    rsi = t120;

    // 0x14160d292: imul rsi, r8
    rsi = t121;

    // 0x14160d296: xor rsi, rax
    rsi = t122;

    // 0x14160d2a3: mov r8, r13
    r8 = v3800;

    // 0x14160d2a6: xor r8, rdx
    r8 = t123;

    // 0x14160d2a9: imul r8, rdx
    r8 = t124;

    // 0x14160d2ad: mov rcx, r8
    rcx = v5344;

    // 0x14160d2b0: shr rcx, 0x3c
    rcx = t125;

    // 0x14160d2b4: mov r15, r8
    r15 = v5344;

    // 0x14160d2b7: shr r15, 0x20
    r15 = t126;

    // 0x14160d2bb: shr r15, cl
    r15 = t127;

    // 0x14160d2c8: xor rcx, rsi
    rcx = t128;

    // 0x14160d2cb: xor r15, r8
    r15 = t129;

    // 0x14160d2ce: imul r15, rdx
    r15 = t130;

    // 0x14160d2d2: xor r15, rax
    r15 = t131;

    // 0x14160d2df: xor r14, r15
    r14 = t132;

    // 0x14160d2e2: or r14, rcx
    r14 = t133;

    // 0x14160d2ef: mov rsi, r13
    rsi = v3800;

    // 0x14160d2f2: xor rsi, rdx
    rsi = t134;

    // 0x14160d2f5: imul rsi, rdx
    rsi = t135;

    // 0x14160d2f9: mov rcx, rsi
    rcx = v5427;

    // 0x14160d2fc: shr rcx, 0x3c
    rcx = t136;

    // 0x14160d300: mov r8, rsi
    r8 = v5427;

    // 0x14160d303: shr r8, 0x20
    r8 = t137;

    // 0x14160d307: shr r8, cl
    r8 = t138;

    // 0x14160d30a: xor r8, rsi
    r8 = t139;

    // 0x14160d30d: imul r8, rdx
    r8 = t140;

    // 0x14160d311: xor r8, rax
    r8 = t141;

    // 0x14160d31e: xor rcx, r8
    rcx = t142;

    // 0x14160d328: mov r15, qword ptr [rbp - 0x10]
    r15 = v2838;

    // 0x14160d32f: lea rdx, [rbx + r11]
    rdx = v5015;

    // 0x14160d333: add rdx, r10
    rdx = t143;

    // 0x14160d340: sub rsi, rdx
    rsi = t144;

    // 0x14160d34b: imul rsi, r8
    rsi = v5510;

    // 0x14160d352: or rcx, r14
    rcx = t145;

    // 0x14160d355: sete r8b
    r8 = t146;

    // 0x14160d359: mov r14, qword ptr [rbp - 0x28]
    r14 = v3787;

    // 0x14160d35d: sub r14, r13
    r14 = t147;

    // 0x14160d360: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4337;

    // 0x14160d364: or rcx, qword ptr [rbp - 8]
    rcx = t148;

    // 0x14160d368: or rcx, qword ptr [rbp - 0x18]
    rcx = t149;

    // 0x14160d370: imul r14, rcx
    r14 = t150;

    // 0x14160d374: add r14, r13
    r14 = t151;

    // 0x14160d37f: mov r14, r13
    r14 = v3800;

    // 0x14160d38c: xor r14, r12
    r14 = t152;

    // 0x14160d38f: imul r14, r12
    r14 = t153;

    // 0x14160d393: mov rcx, r14
    rcx = v5639;

    // 0x14160d396: shr rcx, 0x3c
    rcx = t154;

    // 0x14160d39a: mov r13, r14
    r13 = v5639;

    // 0x14160d39d: shr r13, 0x20
    r13 = t155;

    // 0x14160d3a1: shr r13, cl
    r13 = t156;

    // 0x14160d3a4: and r8d, r15d
    r8 = t157;

    // 0x14160d3a7: xor r13, r14
    r13 = t158;

    // 0x14160d3aa: imul r13, r12
    r13 = t159;

    // 0x14160d3ae: xor r13, rax
    r13 = t160;

    // 0x14160d3b1: sub r13, r10
    r13 = t161;

    // 0x14160d3b4: sub r13, rbx
    r13 = t162;

    // 0x14160d3b7: sub r13, r11
    r13 = v5702;

    // 0x14160d3ba: sub r13, rsi
    r13 = t163;

    // 0x14160d3c7: add rax, r13
    rax = t164;

    // 0x14160d3ca: add rdx, qword ptr [rbp - 0x58]
    rdx = t165;

    // 0x14160d3ce: add rdx, rsi
    rdx = t166;

    // 0x14160d3db: add rcx, rdx
    rcx = t167;

    // 0x14160d3de: imul rax, r8
    rax = t168;

    // 0x14160d3e2: add rcx, rax
    rcx = t169;

    // 0x14160d3f6: mov rcx, rax
    rcx = v5787;

    // 0x14160d403: imul r13, qword ptr [rbp - 0x20]
    r13 = t170;

    // 0x14160d408: mov r14, r9
    r14 = v5131;

    // 0x14160d40b: mov r12, qword ptr [rbp - 8]
    r12 = v4550;

    // 0x14160d40f: or r14, r12
    r14 = v5805;

    // 0x14160d41c: lea rdx, [rdi + r13]
    rdx = t171;

    // 0x14160d420: imul rdx, r12
    rdx = v5816;

    // 0x14160d428: mov rax, qword ptr [rbp - 0x70]
    rax = v5002;

    // 0x14160d42c: or r12, rax
    r12 = v5805;

    // 0x14160d42f: or r12, r9
    r12 = v5835;

    // 0x14160d43a: sub r13, rdx
    r13 = t172;

    // 0x14160d447: add r10, r13
    r10 = t173;

    // 0x14160d44a: imul r10, qword ptr [rbp - 0x18]
    r10 = t174;

    // 0x14160d44f: sub r13, r10
    r13 = t175;

    // 0x14160d45c: add r11, r13
    r11 = t176;

    // 0x14160d45f: imul r11, rax
    r11 = v5896;

    // 0x14160d463: sub r13, r11
    r13 = t177;

    // 0x14160d466: add rdi, r13
    rdi = t178;

    // 0x14160d46d: mov rcx, r9
    rcx = v5131;

    // 0x14160d470: or rcx, rax
    rcx = v5833;

    // 0x14160d47d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x14160d484: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5592;

    // 0x14160d488: sub r9, rsi
    r9 = t179;

    // 0x14160d495: add rax, r9
    rax = t180;

    // 0x14160d498: sub r13, rdi
    r13 = v5908;

    // 0x14160d4a5: add r9, r13
    r9 = t181;

    // 0x14160d4a8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5518;

    // 0x14160d4ac: imul r9, rdx
    r9 = v5978;

    // 0x14160d4b0: sub r13, r9
    r13 = t182;

    // 0x14160d4bd: add rbx, r13
    rbx = t183;

    // 0x14160d4c0: imul rbx, r8
    rbx = t184;

    // 0x14160d4c4: mov r13, r8
    r13 = v5669;

    // 0x14160d4c7: or r13, rdx
    r13 = t185;

    // 0x14160d4ca: imul rax, rcx
    rax = v5960;

    // 0x14160d4ce: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2936;

    // 0x14160d4d5: sub rdx, rsi
    rdx = t186;

    // 0x14160d4d8: sub rdx, rax
    rdx = t187;

    // 0x14160d4db: add rax, rsi
    rax = t188;

    // 0x14160d4de: imul rdx, r13
    rdx = t189;

    // 0x14160d4e2: add rax, rdx
    rax = t190;

    // 0x14160d4e5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x14160d4e9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5766;

    // 0x14160d4fe: mov rax, qword ptr [rbp - 0x20]
    rax = v4337;

    // 0x14160d502: imul r8, rax
    r8 = t191;

    // 0x14160d506: or rax, qword ptr [rbp - 0x18]
    rax = t192;

    // 0x14160d50a: or r12, r13
    r12 = t193;

    // 0x14160d50d: or rax, r12
    rax = t194;

    // 0x14160d510: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3223;

    // 0x14160d514: mov r12, qword ptr [rbp - 0x80]
    r12 = v3887;

    // 0x14160d51b: imul rdx, rax
    rdx = t195;

    // 0x14160d51f: add rdx, r12
    rdx = t196;

    // 0x14160d536: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2977;

    // 0x14160d53d: sub rdx, rax
    rdx = t197;

    // 0x14160d540: imul rdx, qword ptr [rbp - 0x38]
    rdx = t198;

    // 0x14160d545: mov r12, qword ptr [rbp - 0x60]
    r12 = t199;

    // 0x14160d549: sub r12, rax
    r12 = t200;

    // 0x14160d54c: sub r12, rdx
    r12 = t201;

    // 0x14160d54f: imul r12, rcx
    r12 = v6188;

    // 0x14160d553: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2998;

    // 0x14160d55d: sub rcx, rdx
    rcx = t202;

    // 0x14160d560: sub rcx, r12
    rcx = t203;

    // 0x14160d563: imul rcx, r13
    rcx = t204;

    // 0x14160d567: mov r13, rcx
    r13 = v6226;

    // 0x14160d571: add rax, rdx
    rax = t205;

    // 0x14160d574: add rax, r12
    rax = t206;

    // 0x14160d581: add rcx, rax
    rcx = t207;

    // 0x14160d584: add rcx, r13
    rcx = t208;

    // 0x14160d58e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3774;

    // 0x14160d592: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4220;

    // 0x14160d596: add rdx, rcx
    rdx = t209;

    // 0x14160d5a3: sub rax, rdx
    rax = t210;

    // 0x14160d5a6: imul r14, rax
    r14 = v6299;

    // 0x14160d5b4: add rax, rdx
    rax = t211;

    // 0x14160d5b7: add rax, r14
    rax = t212;

    // 0x14160d5ce: add rax, qword ptr [rbp - 8]
    rax = v6342;

    // 0x14160d5d9: add r8, qword ptr [rbp - 0x88]
    r8 = t213;

    // 0x14160d5e0: add r8, qword ptr [rbp - 0x68]
    r8 = t214;

    // 0x14160d5e4: add r8, r10
    r8 = t215;

    // 0x14160d5e7: add r8, r11
    r8 = t216;

    // 0x14160d5ea: add r8, rdi
    r8 = v6393;

    // 0x14160d5ed: add r8, r9
    r8 = t217;

    // 0x14160d5f0: add r8, rbx
    r8 = t218;

    // 0x14160d5fd: add rax, r8
    rax = t219;

    // 0x14160d600: add rax, qword ptr [rbp - 0x10]
    rax = t220;

    // 0x14160d604: mov r12, rsi
    r12 = v6065;

    // 0x14160d60e: pop rbp
    rbp = v2057;

    // 0x140456ee3: mov rsp, r12
    rsp = v6443;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6057;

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
    rax = v6136;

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
    rdx = v6266;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14018a68a: mov rax, rcx
    rax = v6471;

    // 0x14018a68d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14018a697: mov r9, rcx
    r9 = v6471;

    // 0x14018a69a: imul r9, r8
    r9 = t221;

    // 0x14018a69e: mov r10, r9
    r10 = v6587;

    // 0x14018a6a1: shr r10, 0x20
    r10 = t222;

    // 0x14018a6a5: mov rcx, r9
    rcx = v6587;

    // 0x14018a6a8: shr rcx, 0x3c
    rcx = t223;

    // 0x14018a6ac: shr r10, cl
    r10 = t224;

    // 0x14018a6af: xor r10, r9
    r10 = t225;

    // 0x14018a6b2: imul r10, r8
    r10 = t226;

    // 0x14018a6b6: xor r10, rax
    r10 = t227;

    // 0x14018a6b9: mov bl, byte ptr [rdx + 8]
    rbx = t228;

    // 0x14018a6bc: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14018a6cf: imul rdx, r10
    rdx = t229;

    // 0x14018a6dd: xor rcx, rax
    rcx = t230;

    // 0x14018a6e0: xor rcx, rdx
    rcx = t231;

    // 0x14018a6ed: imul rax, r10
    rax = t232;

    // 0x14018a6f8: sub rdx, rax
    rdx = t233;

    // 0x14018a6fb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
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
    *(uint8_t*)0x7fff001fee77 = t241;
    *(uint8_t*)0x7fff001fee76 = t242;
    *(uint8_t*)0x7fff001fee75 = t243;
    *(uint8_t*)0x7fff001fee74 = t244;
    *(uint8_t*)0x7fff001fee73 = t245;
    *(uint8_t*)0x7fff001fee72 = t246;
    *(uint8_t*)0x7fff001fee71 = t247;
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
    *(uint8_t*)0x7fff001fee97 = t248;
    *(uint8_t*)0x7fff001fee96 = t249;
    *(uint8_t*)0x7fff001fee95 = t250;
    *(uint8_t*)0x7fff001fee94 = t251;
    *(uint8_t*)0x7fff001fee93 = t252;
    *(uint8_t*)0x7fff001fee92 = t253;
    *(uint8_t*)0x7fff001fee91 = t254;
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
    *(uint8_t*)0x7fff001feecf = t255;
    *(uint8_t*)0x7fff001feece = t256;
    *(uint8_t*)0x7fff001feecd = t257;
    *(uint8_t*)0x7fff001feecc = t258;
    *(uint8_t*)0x7fff001feecb = t259;
    *(uint8_t*)0x7fff001feeca = t260;
    *(uint8_t*)0x7fff001feec9 = t261;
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
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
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
    *(uint8_t*)0x7fff001fef2f = t269;
    *(uint8_t*)0x7fff001fef2e = t270;
    *(uint8_t*)0x7fff001fef2d = t271;
    *(uint8_t*)0x7fff001fef2c = t272;
    *(uint8_t*)0x7fff001fef2b = t273;
    *(uint8_t*)0x7fff001fef2a = t274;
    *(uint8_t*)0x7fff001fef29 = t275;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t276;
    *(uint8_t*)0x7fff001fef3e = t277;
    *(uint8_t*)0x7fff001fef3d = t278;
    *(uint8_t*)0x7fff001fef3c = t279;
    *(uint8_t*)0x7fff001fef3b = t280;
    *(uint8_t*)0x7fff001fef3a = t281;
    *(uint8_t*)0x7fff001fef39 = t282;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t283;
    *(uint8_t*)0x7fff001fef46 = t284;
    *(uint8_t*)0x7fff001fef45 = t285;
    *(uint8_t*)0x7fff001fef44 = t286;
    *(uint8_t*)0x7fff001fef43 = t287;
    *(uint8_t*)0x7fff001fef42 = t288;
    *(uint8_t*)0x7fff001fef41 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef97 = t297;
    *(uint8_t*)0x7fff001fef96 = t298;
    *(uint8_t*)0x7fff001fef95 = t299;
    *(uint8_t*)0x7fff001fef94 = t300;
    *(uint8_t*)0x7fff001fef93 = t301;
    *(uint8_t*)0x7fff001fef92 = t302;
    *(uint8_t*)0x7fff001fef91 = t303;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t304;
    *(uint8_t*)0x7fff001fef9e = t305;
    *(uint8_t*)0x7fff001fef9d = t306;
    *(uint8_t*)0x7fff001fef9c = t307;
    *(uint8_t*)0x7fff001fef9b = t308;
    *(uint8_t*)0x7fff001fef9a = t309;
    *(uint8_t*)0x7fff001fef99 = t310;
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
    *(uint8_t*)0x7fff001fefb7 = t311;
    *(uint8_t*)0x7fff001fefb6 = t312;
    *(uint8_t*)0x7fff001fefb5 = t313;
    *(uint8_t*)0x7fff001fefb4 = t314;
    *(uint8_t*)0x7fff001fefb3 = t315;
    *(uint8_t*)0x7fff001fefb2 = t316;
    *(uint8_t*)0x7fff001fefb1 = t317;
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

    // 0x14049baed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423357e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423357f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14160caac: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14160cac7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t318;
    *(uint8_t*)0x7fff001fee16 = t319;
    *(uint8_t*)0x7fff001fee15 = t320;
    *(uint8_t*)0x7fff001fee14 = t321;
    *(uint8_t*)0x7fff001fee13 = t322;
    *(uint8_t*)0x7fff001fee12 = t323;
    *(uint8_t*)0x7fff001fee11 = t324;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14160caed: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf2cddc2a1990f0;

    // 0x14160cb01: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x443b09d9bf6da406;

    // 0x14160cb08: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x14160cb16: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x443b09d9bf6da405;

    // 0x14160cb1f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x14160cb2a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t325;
    *(uint8_t*)0x7fff001fee2e = t326;
    *(uint8_t*)0x7fff001fee2d = t327;
    *(uint8_t*)0x7fff001fee2c = t328;
    *(uint8_t*)0x7fff001fee2b = t329;
    *(uint8_t*)0x7fff001fee2a = t330;
    *(uint8_t*)0x7fff001fee29 = t331;
    *(uint64_t*)0x7fff001fee28 = v2902;

    // 0x14160cb50: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t332;
    *(uint8_t*)0x7fff001fed9e = t333;
    *(uint8_t*)0x7fff001fed9d = t334;
    *(uint8_t*)0x7fff001fed9c = t335;
    *(uint8_t*)0x7fff001fed9b = t336;
    *(uint8_t*)0x7fff001fed9a = t337;
    *(uint8_t*)0x7fff001fed99 = t338;
    *(uint64_t*)0x7fff001fed98 = v2936;

    // 0x14160cb64: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2956;

    // 0x14160cb73: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t339;
    *(uint8_t*)0x7fff001fed96 = t340;
    *(uint8_t*)0x7fff001fed95 = t341;
    *(uint8_t*)0x7fff001fed94 = t342;
    *(uint8_t*)0x7fff001fed93 = t343;
    *(uint8_t*)0x7fff001fed92 = t344;
    *(uint8_t*)0x7fff001fed91 = t345;
    *(uint64_t*)0x7fff001fed90 = v2977;

    // 0x14160cb82: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xbb;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x5d;
    *(uint8_t*)0x7fff001fed8c = 0xe3;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x92;
    *(uint8_t*)0x7fff001fed89 = 0xe2;
    *(uint64_t*)0x7fff001fed88 = v2998;

    // 0x14160cba3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7bde60c1c951a8b0;

    // 0x14160cba6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xfc;
    *(uint8_t*)0x7fff001fedee = 0x24;
    *(uint8_t*)0x7fff001feded = 0xc8;
    *(uint8_t*)0x7fff001fedec = 0xf3;
    *(uint8_t*)0x7fff001fedeb = 0xe1;
    *(uint8_t*)0x7fff001fedea = 0x6c;
    *(uint8_t*)0x7fff001fede9 = 0x8e;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x14160cbb1: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3054;

    // 0x14160cbb8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14160cc24: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3204;

    // 0x14160cc38: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3223;

    // 0x14160cc5b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3274;

    // 0x14160cc73: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14160ccc9: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160ccd1: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160ccf6: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd08: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd48: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v3274;

    // 0x14160cd4f: cmp rdi, r12
    *(bytes<0>*)<sym> = v3340;

    // 0x14160cd72: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd81: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd8b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x7f;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0xe5;
    *(uint8_t*)0x7fff001feddc = 0x1f;
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0x56;
    *(uint8_t*)0x7fff001fedd9 = 0x40;
    *(uint64_t*)0x7fff001fedd8 = v3774;

    // 0x14160cd93: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t346;
    *(uint8_t*)0x7fff001fee0e = t347;
    *(uint8_t*)0x7fff001fee0d = t348;
    *(uint8_t*)0x7fff001fee0c = t349;
    *(uint8_t*)0x7fff001fee0b = t350;
    *(uint8_t*)0x7fff001fee0a = t351;
    *(uint8_t*)0x7fff001fee09 = t352;
    *(uint64_t*)0x7fff001fee08 = v3787;

    // 0x14160cda2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3802;

    // 0x14160cdeb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x88;
    *(uint8_t*)0x7fff001fedb6 = 0xfe;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0x78;
    *(uint8_t*)0x7fff001fedb3 = 0x2c;
    *(uint8_t*)0x7fff001fedb2 = 0xac;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v3887;

    // 0x14160cef9: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t353;
    *(uint8_t*)0x7fff001fedbe = t354;
    *(uint8_t*)0x7fff001fedbd = t355;
    *(uint8_t*)0x7fff001fedbc = t356;
    *(uint8_t*)0x7fff001fedbb = t357;
    *(uint8_t*)0x7fff001fedba = t358;
    *(uint8_t*)0x7fff001fedb9 = t359;
    *(uint64_t*)0x7fff001fedb8 = v4220;

    // 0x14160cf4b: cmp r10, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x14160cf56: and ecx, ebx
    *(bytes<0>*)<sym> = t361;

    // 0x14160cf5b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t362;
    *(uint8_t*)0x7fff001fee16 = t363;
    *(uint8_t*)0x7fff001fee15 = t364;
    *(uint8_t*)0x7fff001fee14 = t365;
    *(uint8_t*)0x7fff001fee13 = t366;
    *(uint8_t*)0x7fff001fee12 = t367;
    *(uint8_t*)0x7fff001fee11 = t368;
    *(uint64_t*)0x7fff001fee10 = v4337;

    // 0x14160d011: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4550;

    // 0x14160d06b: cmp r11, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x14160d097: movzx ecx, r15b
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x14160d09b: and ebx, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x14160d09d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v4720;

    // 0x14160d188: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5002;

    // 0x14160d1cd: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0xa6;
    *(uint64_t*)0x7fff001ff008 = v3976;

    // 0x14160d1eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xace4b4ba710021cb;

    // 0x14160d347: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5518;

    // 0x14160d36c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v5570;

    // 0x14160d377: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v5592;

    // 0x14160d37b: add qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t394;
    *(uint8_t*)0x7fff001fedd6 = t395;
    *(uint8_t*)0x7fff001fedd5 = t396;
    *(uint8_t*)0x7fff001fedd4 = t397;
    *(uint8_t*)0x7fff001fedd3 = t398;
    *(uint8_t*)0x7fff001fedd2 = t399;
    *(uint8_t*)0x7fff001fedd1 = t400;
    *(uint64_t*)0x7fff001fedd0 = t199;

    // 0x14160d3a4: and r8d, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x14160d3e5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v5766;

    // 0x14160d424: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t409;
    *(uint8_t*)0x7fff001fedce = t410;
    *(uint8_t*)0x7fff001fedcd = t411;
    *(uint8_t*)0x7fff001fedcc = t412;
    *(uint8_t*)0x7fff001fedcb = t413;
    *(uint8_t*)0x7fff001fedca = t414;
    *(uint8_t*)0x7fff001fedc9 = t415;
    *(uint64_t*)0x7fff001fedc8 = v5818;

    // 0x14160d436: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5849;

    // 0x14160d4ed: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t416;
    *(uint8_t*)0x7fff001fee46 = t417;
    *(uint8_t*)0x7fff001fee45 = t418;
    *(uint8_t*)0x7fff001fee44 = t419;
    *(uint8_t*)0x7fff001fee43 = t420;
    *(uint8_t*)0x7fff001fee42 = t421;
    *(uint8_t*)0x7fff001fee41 = t422;
    *(uint64_t*)0x7fff001fee40 = v6067;

    // 0x14160d4f0: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v6057;

    // 0x14160d522: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v6136;

    // 0x14160d587: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v6266;

    // 0x14160d5ba: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v6321;

    // 0x14160d5d2: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa0;
    *(uint8_t*)0x7fff001fefe6 = 0xdb;
    *(uint8_t*)0x7fff001fefe5 = 0x5e;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0x3a;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0xa1;
    *(uint64_t*)0x7fff001fefe0 = v6350;

    // 0x140456ee6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x140456eeb;

    // 0x140456ef3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x140456ef7;

    // 0x14018a684: push rsi
    *(uint8_t*)0x7fff001feff7 = t451;
    *(uint8_t*)0x7fff001feff6 = t452;
    *(uint8_t*)0x7fff001feff5 = t453;
    *(uint8_t*)0x7fff001feff4 = t454;
    *(uint8_t*)0x7fff001feff3 = t455;
    *(uint8_t*)0x7fff001feff2 = t456;
    *(uint8_t*)0x7fff001feff1 = t457;
    *(uint64_t*)0x7fff001feff0 = v6491;

    // 0x14018a685: push rbx
    *(uint8_t*)0x7fff001fefef = t458;
    *(uint8_t*)0x7fff001fefee = t459;
    *(uint8_t*)0x7fff001fefed = t460;
    *(uint8_t*)0x7fff001fefec = t461;
    *(uint8_t*)0x7fff001fefeb = t462;
    *(uint8_t*)0x7fff001fefea = t463;
    *(uint8_t*)0x7fff001fefe9 = t464;
    *(uint64_t*)0x7fff001fefe8 = v6521;

    // 0x14018a6fb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x18;
    *(uint8_t*)0x7fff001fefb9 = 0xa6;
    *(uint64_t*)0x7fff001fefb8 = 0x14018a6fd;

    // 0x746691f3c4e20677: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t465;
    *(uint8_t*)0xf0a29daaeafaa550 = t465;

    // 0x746691f3c4e20679: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t466;
    *(uint8_t*)0xf0a29daaeafaa550 = t466;

    // 0x746691f3c4e2067b: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t467;
    *(uint8_t*)0xf0a29daaeafaa550 = t467;

    // 0x746691f3c4e2067d: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t468;
    *(uint8_t*)0xf0a29daaeafaa550 = t468;

    // 0x746691f3c4e2067f: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t469;
    *(uint8_t*)0xf0a29daaeafaa550 = t469;

    // 0x746691f3c4e20681: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t470;
    *(uint8_t*)0xf0a29daaeafaa550 = t470;

    // 0x746691f3c4e20683: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t471;
    *(uint8_t*)0xf0a29daaeafaa550 = t471;

    // 0x746691f3c4e20685: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t472;
    *(uint8_t*)0xf0a29daaeafaa550 = t472;

    // 0x746691f3c4e20687: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t473;
    *(uint8_t*)0xf0a29daaeafaa550 = t473;

    // 0x746691f3c4e20689: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t474;
    *(uint8_t*)0xf0a29daaeafaa550 = t474;

    // 0x746691f3c4e2068b: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t475;
    *(uint8_t*)0xf0a29daaeafaa550 = t475;

    // 0x746691f3c4e2068d: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t476;
    *(uint8_t*)0xf0a29daaeafaa550 = t476;

    // 0x746691f3c4e2068f: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t477;
    *(uint8_t*)0xf0a29daaeafaa550 = t477;

    // 0x746691f3c4e20691: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t478;
    *(uint8_t*)0xf0a29daaeafaa550 = t478;

    // 0x746691f3c4e20693: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t479;
    *(uint8_t*)0xf0a29daaeafaa550 = t479;

    // 0x746691f3c4e20695: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t480;
    *(uint8_t*)0xf0a29daaeafaa550 = t480;

    // 0x746691f3c4e20697: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t481;
    *(uint8_t*)0xf0a29daaeafaa550 = t481;

    // 0x746691f3c4e20699: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t482;
    *(uint8_t*)0xf0a29daaeafaa550 = t482;

    // 0x746691f3c4e2069b: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t483;
    *(uint8_t*)0xf0a29daaeafaa550 = t483;

    // 0x746691f3c4e2069d: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t484;
    *(uint8_t*)0xf0a29daaeafaa550 = t484;

    // 0x746691f3c4e2069f: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t485;
    *(uint8_t*)0xf0a29daaeafaa550 = t485;

    // 0x746691f3c4e206a1: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t486;
    *(uint8_t*)0xf0a29daaeafaa550 = t486;

    // 0x746691f3c4e206a3: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t487;
    *(uint8_t*)0xf0a29daaeafaa550 = t487;

    // 0x746691f3c4e206a5: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t488;
    *(uint8_t*)0xf0a29daaeafaa550 = t488;

    // 0x746691f3c4e206a7: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t489;
    *(uint8_t*)0xf0a29daaeafaa550 = t489;

    // 0x746691f3c4e206a9: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t490;
    *(uint8_t*)0xf0a29daaeafaa550 = t490;

    // 0x746691f3c4e206ab: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t491;
    *(uint8_t*)0xf0a29daaeafaa550 = t491;

    // 0x746691f3c4e206ad: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t492;
    *(uint8_t*)0xf0a29daaeafaa550 = t492;

    // 0x746691f3c4e206af: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t493;
    *(uint8_t*)0xf0a29daaeafaa550 = t493;

    // 0x746691f3c4e206b1: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t494;
    *(uint8_t*)0xf0a29daaeafaa550 = t494;

    // 0x746691f3c4e206b3: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t495;
    *(uint8_t*)0xf0a29daaeafaa550 = t495;

    // 0x746691f3c4e206b5: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t496;
    *(uint8_t*)0xf0a29daaeafaa550 = t496;

    // 0x746691f3c4e206b7: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t497;
    *(uint8_t*)0xf0a29daaeafaa550 = t497;

    // 0x746691f3c4e206b9: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t498;
    *(uint8_t*)0xf0a29daaeafaa550 = t498;

    // 0x746691f3c4e206bb: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t499;
    *(uint8_t*)0xf0a29daaeafaa550 = t499;

    // 0x746691f3c4e206bd: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t500;
    *(uint8_t*)0xf0a29daaeafaa550 = t500;

    // 0x746691f3c4e206bf: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t501;
    *(uint8_t*)0xf0a29daaeafaa550 = t501;

    // 0x746691f3c4e206c1: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t502;
    *(uint8_t*)0xf0a29daaeafaa550 = t502;

    // 0x746691f3c4e206c3: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t503;
    *(uint8_t*)0xf0a29daaeafaa550 = t503;

    // 0x746691f3c4e206c5: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t504;
    *(uint8_t*)0xf0a29daaeafaa550 = t504;

    // 0x746691f3c4e206c7: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t505;
    *(uint8_t*)0xf0a29daaeafaa550 = t505;

    // 0x746691f3c4e206c9: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t506;
    *(uint8_t*)0xf0a29daaeafaa550 = t506;

    // 0x746691f3c4e206cb: add byte ptr [rax], al
    *(uint8_t*)0xf0a29daaeafaa550 = t507;
    *(uint8_t*)0xf0a29daaeafaa550 = t507;
```
